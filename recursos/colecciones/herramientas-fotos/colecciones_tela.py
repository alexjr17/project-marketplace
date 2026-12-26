"""Colecciones que se estampan siguiendo la tela (estampar_tela.py): poses, puntos de la camiseta, ajustes manuales.

Por colección, en <colección>/poses-pareja/:
  frente-a-2k.jpg ... espalda-c-2k.jpg   las 6 poses en pareja con la camiseta lisa
  puntos.json                            puntos de la camiseta de cada persona en cada pose (m = él, v = ella)
  ajustes.json                           lo que el dueño mueve en el editor: {"combo": {"NN": "ab"},
                                         "NN": {"frente": {"m": [dx, dy, escala], "v": [...]}, "espalda": {...}}}
Las fotos salen en <colección>/fotos-pareja/NN-slug/ (01-principal, 02-espalda y sus 9x16).
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

TOOL = Path(__file__).resolve().parent
RAIZ = TOOL.parents[2]
TMP = TOOL / '_tmp_tela'

COLECCIONES = {
    'ng': {
        'titulo': 'COLLECTION 02 · NO GRAVITY', 'bd': 'NO GRAVITY', 'dir': 'no-gravity',
        'modelos': {'m': 'Samuel', 'v': 'Sara'},
        'nombres': {1: 'let-it-float', 2: 'space-siesta', 3: 'from-here', 4: 'floating-town', 5: 'the-visitor',
                    6: 'long-distance', 7: 'golazo', 8: 'star-fisher', 9: 'ride-the-ring', 10: 'tinto',
                    11: 'made-it-work', 12: 'windows-down'},
        'combo': {1: 'aa', 2: 'bb', 3: 'cc', 4: 'ab', 5: 'bc', 6: 'ca', 7: 'ac', 8: 'ba', 9: 'cb', 10: 'ab', 11: 'bc', 12: 'ca'},
        # láminas de la prenda (laminas_tela.py): él de pie y derecho en la pose B; la frase de cada diseño en español.
        # diseno: la composición propia de la colección ('orbita' = las tomas flotando en el set; 'cs' = la de CS)
        'lamina': {'frente': 'b', 'espalda': 'b', 'diseno': 'orbita'},
        'frases': {1: 'Lo que allá abajo pesa, aquí arriba flota.', 2: 'No molestar.', 3: 'Hacia todas partes.',
                   4: 'Construye tu propio mundo.', 5: 'No soy de por aquí.', 6: 'Seguimos conectados.',
                   7: 'De otro planeta.', 8: 'Atrapa tu propia estrella.', 9: 'Caer. Levantarse. Rodar.',
                   10: 'Combustible para soñar.', 11: 'Ingeniería de cinta pegante.', 12: 'Disfruta el camino.'},
    },
    'cs': {
        'titulo': 'COLLECTION 01 · CONSTRUCTED SPIRITS', 'bd': 'CONSTRUCTED SPIRITS', 'dir': 'constructed-spirits',
        'modelos': {'m': 'Mateo', 'v': 'Valentina'},
        'nombres': {1: 'the-signature', 2: 'ascend', 3: 'the-watcher', 4: 'the-guardian', 5: 'rooted', 6: 'unfinished',
                    7: 'boundary', 8: 'mended', 9: 'kindred', 10: 'signal', 11: 'leap', 12: 'horizon'},
        'combo': {1: 'aa', 2: 'bb', 3: 'cc', 4: 'ab', 5: 'bc', 6: 'ca', 7: 'ac', 8: 'ba', 9: 'cb', 10: 'ab', 11: 'bc', 12: 'ca'},
    },
}
# profundidad de la tela en el pecho (estampar_tela.py --busto): busto de ella con la tela en puente y cayendo recta
# por debajo; pectoral leve de él. cm del patrón: sep, alto del pezón bajo el cuello, ancho, arriba, caída, profundidad
BUSTO = {'v': '9,21,8.5,12,9,4.8', 'm': '9,16,9,10,7,1.2'}
# --pliegues: mm de tela que se corre el arte en un pliegue fuerte (estampar_tela.py)
OPCIONES = {'frente': ['--pliegues', '1.5', '--nitidez', '0.55', '--tinta', '0.84'],
            'espalda': ['--pliegues', '3', '--nitidez', '0.6', '--tinta', '0.78']}


def carpeta(col):
    return RAIZ / 'recursos/colecciones' / COLECCIONES[col]['dir']


def poses(col):
    return carpeta(col) / 'poses-pareja'


def _leer(p, defecto):
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else defecto


def puntos(col):
    return _leer(poses(col) / 'puntos.json', {})


def guardar_puntos(col, pose, modelo, pts):
    d = puntos(col)
    d.setdefault(pose, {})[modelo] = pts
    (poses(col) / 'puntos.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')


def ajustes(col):
    return _leer(poses(col) / 'ajustes.json', {})


def guardar_ajustes(col, cambios):
    """cambios: {"combo": {"NN": "ab"}} y/o {"NN": {"frente": {"m": [dx, dy, esc]}}} (se mezclan con lo guardado)."""
    d = ajustes(col)
    for k, v in cambios.items():
        if k == 'combo':
            d.setdefault('combo', {}).update(v)
        else:
            for lado, mv in v.items():
                d.setdefault(k, {}).setdefault(lado, {}).update(mv)
    (poses(col) / 'ajustes.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')


def combo(col, n):
    return ajustes(col).get('combo', {}).get(f'{n:02d}', COLECCIONES[col]['combo'][n])


def ajuste(col, n, lado, modelo):
    return ajustes(col).get(f'{n:02d}', {}).get(lado, {}).get(modelo, [0, 0, 1])


_arte = {}


def arte(col, n):
    """El arte APROBADO de la BD (frontImage, backImage): nunca las versiones de las carpetas."""
    if (col, n) not in _arte:
        q = ("select p.frontImage, p.backImage from design_collection_pieces p join design_collections c on c.id=p.collectionId "
             f"where c.isActive=1 and c.name like '{COLECCIONES[col]['bd']}%' and p.sortOrder>=0 and p.name like '{n:02d} %' "
             "order by c.id, p.id limit 1")
        r = subprocess.run(['docker', 'exec', 'vexa-db', 'sh', '-c',
                            f'mariadb -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE" -N -e "{q}"'],
                           check=True, capture_output=True, text=True).stdout.split()
        if len(r) != 2:
            raise SystemExit(f'{col} diseño {n}: no encontré su arte en la BD')
        _arte[(col, n)] = {'frente': RAIZ / 'api/public' / r[0].lstrip('/'), 'espalda': RAIZ / 'api/public' / r[1].lstrip('/')}
    return _arte[(col, n)]


def _correr(args, en_proceso):
    """Corre estampar_tela.py. En proceso (editor) no se vuelven a cargar numpy/cv2 en cada vista previa."""
    if not en_proceso:
        r = subprocess.run([sys.executable, '-I', str(TOOL / 'estampar_tela.py'), *args], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr else 'falló estampar_tela.py')
        return
    import contextlib, io, runpy
    viejo = sys.argv
    sys.argv = [str(TOOL / 'estampar_tela.py'), *args]
    err = io.StringIO()
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            runpy.run_path(str(TOOL / 'estampar_tela.py'), run_name='__main__')
    except SystemExit as e:
        if e.code:
            raise RuntimeError((err.getvalue().strip().splitlines() or ['falló estampar_tela.py'])[-1])
    finally:
        sys.argv = viejo


def estampar(col, n, lado, salida, pts=None, ajs=None, contornos=None, solo=None, capas=False, en_proceso=False):
    """Estampa el diseño n de un lado (frente/espalda) en los dos modelos de su pose. pts/ajs: {m, v} sin guardar
    (editor); si faltan, se usan los guardados. contornos: dict que se llena con el borde del arte de cada uno."""
    TMP.mkdir(exist_ok=True)
    pose = f"{lado}-{combo(col, n)[0 if lado == 'frente' else 1]}"
    todos = puntos(col).get(pose, {})
    foto = poses(col) / f'{pose}-2k.jpg'
    for modelo in (solo or ('m', 'v')):
        p = (pts or {}).get(modelo) or todos.get(modelo)
        if not p:
            continue
        aj = (ajs or {}).get(modelo) or ajuste(col, n, lado, modelo)
        fp = TMP / f'{col}-{pose}-{modelo}.json'
        fp.write_text(json.dumps(p), encoding='utf-8')
        fc = TMP / f'{col}-{pose}-{modelo}-c.json'
        extra = list(OPCIONES[lado]) + (['--busto', BUSTO[modelo]] if lado == 'frente' else [])
        if capas:
            extra += ['--capa', str(TMP / f'{col}-{pose}-{modelo}-capa.png')]
        _correr([str(foto), str(arte(col, n)[lado]), str(salida), str(fp), '--zona', lado,
                 '--ajuste=' + ','.join(map(str, aj)), '--contorno', str(fc), *extra], en_proceso)
        foto = salida
        if contornos is not None:
            contornos[modelo] = json.loads(fc.read_text(encoding='utf-8'))
    if foto != salida:  # nadie con puntos: la foto lisa
        Image.open(foto).save(salida, quality=93)
    return pose


def vertical(img, salida):
    im = Image.open(img)
    w, h = im.size
    cw = int(h * 9 / 16)
    x = (w - cw) // 2
    im.crop((x, 0, x + cw, h)).save(salida, quality=92)


def hacer(col, n):
    slug = f"{n:02d}-{COLECCIONES[col]['nombres'][n]}"
    out = carpeta(col) / 'fotos-pareja' / slug
    out.mkdir(parents=True, exist_ok=True)
    estampar(col, n, 'frente', out / '01-principal.jpg')
    estampar(col, n, 'espalda', out / '02-espalda.jpg')
    for f in ('01-principal', '02-espalda'):
        vertical(out / f'{f}.jpg', out / f'{f}-9x16.jpg')
    return out
