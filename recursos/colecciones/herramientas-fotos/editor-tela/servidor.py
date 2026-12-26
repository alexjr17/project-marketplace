"""Editor para ubicar a mano los estampados en las fotos en pareja, siguiendo la tela (solo en este computador).

  python -I servidor.py        y abrir http://127.0.0.1:8766

Dos cosas se ajustan:
  - Puntos de la camiseta de cada persona en cada pose (cuello, hombros, axilas, ruedo y el giro del torso).
  - Dónde va cada diseño: moverlo y agrandarlo/achicarlo. La vista previa ya aplica la tela (brazo levantado, giro,
    busto, pliegues, luz) con estampar_tela.py.
Todo se guarda al momento en <colección>/poses-pareja/{puntos,ajustes}.json. "Generar" escribe las fotos en
<colección>/fotos-pareja/NN-slug/ (no toca las fotos ya aprobadas de la base ni del seeder).
"""
import base64
import io
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import colecciones_tela as ct  # noqa: E402

PUERTO = 8766
ALTO = 1300          # alto de las imágenes que se mandan al navegador
_cerrojo = threading.Lock()   # una estampada a la vez (comparten archivos temporales)


def jpeg_b64(img):
    im = img if isinstance(img, Image.Image) else Image.open(img)
    w, h = im.size
    im = im.convert('RGB').resize((round(w * ALTO / h), ALTO), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def coleccion(col):
    c = ct.COLECCIONES[col]
    tam = Image.open(ct.poses(col) / 'frente-a-2k.jpg').size
    return {
        'col': col, 'titulo': c['titulo'], 'modelos': c['modelos'], 'tam': tam,
        'disenos': [{'n': n, 'nombre': s.replace('-', ' ').upper(), 'combo': ct.combo(col, n)} for n, s in c['nombres'].items()],
        'puntos': {k: v for k, v in ct.puntos(col).items() if not k.startswith('_')},
        'ajustes': ct.ajustes(col),
    }


def png_b64(ruta, f):
    im = Image.open(ruta)
    im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'PNG', optimize=False, compress_level=1)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def preview(d):
    """El arte de cada persona como capa aparte (sobre la foto lisa), para moverlo en vivo en el navegador.
    d.ajustes: {m: [dx,dy,esc]} sin guardar (mientras se arrastra); d.solo: ['m'] para rehacer solo a uno."""
    col, n, lado = d['col'], int(d['n']), d['lado']
    salida = ct.TMP / f'prev-{col}.jpg'
    contornos = {}
    with _cerrojo:
        pose = ct.estampar(col, n, lado, salida, d.get('puntos'), d.get('ajustes'), contornos,
                           solo=d.get('solo'), capas=True, en_proceso=True)
        f = ALTO / Image.open(ct.poses(col) / f'{pose}-2k.jpg').height
        for m, c in contornos.items():
            c['src'] = png_b64(ct.TMP / f'{col}-{pose}-{m}-capa.png', f)
    return {'pose': pose, 'contornos': contornos}


_bases = {}


def base(col, pose):
    if (col, pose) not in _bases:
        _bases[(col, pose)] = {'img': jpeg_b64(ct.poses(col) / f'{pose}-2k.jpg')}
    return _bases[(col, pose)]


def generar(d):
    col = d['col']
    nums = [int(d['n'])] if d.get('n') else list(ct.COLECCIONES[col]['nombres'])
    hechas = []
    with _cerrojo:
        for n in nums:
            hechas.append(str(ct.hacer(col, n).relative_to(ct.RAIZ)).replace('\\', '/'))
    return {'hechas': hechas}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, tipo='application/json; charset=utf-8'):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', tipo)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path).path.strip('/').split('/')
        try:
            if u == ['']:
                return self._send(200, (AQUI / 'index.html').read_bytes(), 'text/html; charset=utf-8')
            if u[0] == 'api' and u[1] == 'colecciones':
                return self._send(200, [{'col': k, 'titulo': v['titulo']} for k, v in ct.COLECCIONES.items()])
            if u[0] == 'api' and u[1] == 'col' and u[2] in ct.COLECCIONES:
                return self._send(200, coleccion(u[2]))
            if u[0] == 'api' and u[1] == 'base' and u[2] in ct.COLECCIONES:
                return self._send(200, base(u[2], u[3]))
            self._send(404, {'error': 'no existe'})
        except Exception as e:  # noqa: BLE001
            self._send(500, {'error': str(e)})

    def do_POST(self):
        u = urlparse(self.path).path.strip('/').split('/')
        try:
            d = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}')
            if d.get('col') not in ct.COLECCIONES:
                return self._send(400, {'error': 'colección no válida'})
            if u == ['api', 'preview']:
                return self._send(200, preview(d))
            if u == ['api', 'puntos']:
                ct.guardar_puntos(d['col'], d['pose'], d['modelo'], d['pts'])
                return self._send(200, {'ok': True})
            if u == ['api', 'ajustes']:
                ct.guardar_ajustes(d['col'], d['cambios'])
                return self._send(200, {'ok': True})
            if u == ['api', 'generar']:
                return self._send(200, generar(d))
            self._send(404, {'error': 'no existe'})
        except Exception as e:  # noqa: BLE001
            self._send(500, {'error': str(e)})


if __name__ == '__main__':
    print(f'Editor de estampado: http://127.0.0.1:{PUERTO}')
    ThreadingHTTPServer(('127.0.0.1', PUERTO), H).serve_forever()
