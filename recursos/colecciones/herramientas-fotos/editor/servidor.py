"""Editor de ubicación de los estampados en las fotos en pareja (solo en este computador).

  python -I servidor.py        y abrir http://127.0.0.1:8765

Lo que se guarda va a ../ubicaciones.json, que es lo que usa lote_pareja.py para estampar.
"""
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

AQUI = Path(__file__).resolve().parent
TOOL = AQUI.parent
sys.path.insert(0, str(TOOL))
import lote_pareja as lote  # noqa: E402

PUERTO = 8765
_arte = {}


def arte(n):
    if n not in _arte:
        f, e = lote.arte_bd(n)
        _arte[n] = {'frente': lote.RAIZ / 'api/public' / f.lstrip('/'), 'espalda': lote.RAIZ / 'api/public' / e.lstrip('/')}
    return _arte[n]


def estado():
    d = lote.cargar()
    return {
        'disenos': [{'n': n, 'nombre': lote.NOMBRES[n].replace('-', ' ').upper(), 'combo': d['combo'][n]} for n in lote.NOMBRES],
        'poses': d['poses'],
        'propias': d['disenos'],
    }


def guardar(cuerpo):
    """cuerpo: {n, clave, alcance: 'diseno'|'pose', m, v, combo}"""
    d = json.loads(lote.UBI.read_text(encoding='utf-8')) if lote.UBI.exists() else {}
    d.setdefault('poses', {}); d.setdefault('disenos', {}); d.setdefault('combo', {})
    nn = f"{int(cuerpo['n']):02d}"
    clave = cuerpo['clave']
    if nn == '01':
        raise ValueError('El 01 ya está aprobado: no se cambia desde el editor')
    if cuerpo.get('combo'):
        d['combo'][nn] = cuerpo['combo']
    if cuerpo.get('alcance') in ('combo', 'quitar'):
        if cuerpo['alcance'] == 'quitar':
            d['disenos'].get(nn, {}).pop(clave, None)
        lote.UBI.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
        return
    mv = {k: {c: round(float(cuerpo[k][c]), 3) for c in ('cx', 'top', 'w', 'h', 'rot', 'alfa', 'giro')} for k in ('m', 'v')}
    if cuerpo.get('alcance') == 'pose':
        # el 01 está aprobado: antes de cambiar una pose que usa, se le fija su ubicación actual
        actual = lote.cargar()
        pf, pe = actual['combo'][1]
        if clave in (f'frente-{pf}', f'espalda-{pe}') and clave not in d['disenos'].get('01', {}):
            d['disenos'].setdefault('01', {})[clave] = {k: lote.ubic(actual, 1, clave, k) for k in ('m', 'v')}
        d['poses'][clave] = mv
        for k, propio in d['disenos'].items():  # la pose manda: se quitan los ajustes sueltos de esa pose
            if k != '01':
                propio.pop(clave, None)
    else:
        d['disenos'].setdefault(nn, {})[clave] = mv
    lote.UBI.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')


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

    def _file(self, p, tipo):
        if not p.is_file():
            return self._send(404, {'error': 'no existe'})
        self._send(200, p.read_bytes(), tipo)

    def do_GET(self):
        partes = [x for x in urlparse(self.path).path.split('/') if x]
        try:
            if not partes:
                return self._file(AQUI / 'index.html', 'text/html; charset=utf-8')
            if partes == ['api', 'estado']:
                return self._send(200, estado())
            if partes[0] == 'base' and len(partes) == 2:  # base/frente-a
                nombre = partes[1]
                if nombre not in {f'{v}-{p}' for v in ('frente', 'espalda') for p in 'abc'}:
                    return self._send(404, {'error': 'pose'})
                return self._file(lote.POSES / f'{nombre}-2k.jpg', 'image/jpeg')
            if partes[0] == 'arte' and len(partes) == 3:  # arte/4/frente
                return self._file(arte(int(partes[1]))[partes[2]], 'image/png')
            if partes[0] == 'salida' and len(partes) == 3:  # salida/4/01-principal
                n = int(partes[1])
                if partes[2] not in ('01-principal', '02-espalda'):
                    return self._send(404, {'error': 'foto'})
                return self._file(lote.COL / f'{n:02d}-{lote.NOMBRES[n]}' / 'salida/fotos-pareja' / f'{partes[2]}.jpg', 'image/jpeg')
        except (KeyError, ValueError) as e:
            return self._send(400, {'error': str(e)})
        self._send(404, {'error': 'ruta'})

    def do_POST(self):
        ruta = urlparse(self.path).path
        largo = int(self.headers.get('Content-Length') or 0)
        cuerpo = json.loads(self.rfile.read(largo) or b'{}')
        try:
            if ruta == '/api/guardar':
                guardar(cuerpo)
                return self._send(200, {'ok': True})
            if ruta == '/api/estampar':
                ns = [str(int(x)) for x in cuerpo.get('n', [])]
                r = subprocess.run([sys.executable, '-I', str(TOOL / 'lote_pareja.py'), *ns],
                                   cwd=AQUI, capture_output=True, text=True)
                if r.returncode:
                    return self._send(500, {'error': r.stderr[-800:]})
                return self._send(200, {'ok': True, 'log': r.stdout})
        except (KeyError, ValueError, TypeError) as e:
            return self._send(400, {'error': str(e)})
        self._send(404, {'error': 'ruta'})


if __name__ == '__main__':
    print(f'Editor en http://127.0.0.1:{PUERTO}')
    ThreadingHTTPServer(('127.0.0.1', PUERTO), H).serve_forever()
