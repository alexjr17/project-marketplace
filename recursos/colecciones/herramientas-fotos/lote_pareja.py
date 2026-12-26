"""Estampa los diseños de CONSTRUCTED SPIRITS sobre las 6 poses en pareja (2K) ya calibradas.

  python -I lote_pareja.py [NN ...]      (sin números: todos)

Cada pose tiene la ubicación medida a mano sobre el cuerpo de cada modelo (cuello, costuras, columna).
Las cajas son el área de impresión (escudo 9x9 / espalda 30x38) en px de la foto 2K; el arte se ajusta adentro.
"""
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[3]
COL = RAIZ / 'recursos/colecciones/constructed-spirits'
POSES = COL / 'poses-pareja'
ARTE = RAIZ / 'api/public/uploads/designs'
TOOL = Path(__file__).resolve().parent
TMP = Path(sys.argv[0]).resolve().parent / '_tmp_lote'

NOMBRES = {1: 'the-signature', 2: 'ascend', 3: 'the-watcher', 4: 'the-guardian', 5: 'rooted', 6: 'unfinished',
           7: 'boundary', 8: 'mended', 9: 'kindred', 10: 'signal', 11: 'leap', 12: 'horizon'}
# pose de frente / pose de espalda de cada diseño
COMBO = {1: 'aa', 2: 'bb', 3: 'cc', 4: 'ab', 5: 'bc', 6: 'ca', 7: 'ac', 8: 'ba', 9: 'cb', 10: 'ab', 11: 'bc', 12: 'ca'}
# Medida base: el ancho del cuello (siempre visible; las costuras en tela negra no). Proporciones sacadas
# del frente y la espalda de THE SIGNATURE aprobados (pose A):
#   escudo: caja 0.47 x cuello, arriba 0.53 x cuello bajo el borde del cuello, centro 0.6 x cuello hacia el pecho
#   espalda: caja 1.41 x cuello (30x38), arriba 0.47 x cuello bajo el cuello de atrás, centrada en el cuello
# Es la MISMA camiseta: si están a la misma distancia de la cámara, el estampado mide casi lo mismo en px en los dos
# (el cuello de Mateo se estira más, así que en Valentina no se usa solo su cuello).
ESCUDO = {  # (cx, top, caja) Mateo, Valentina
    'a': [(726, 682, 81), (1226, 766, 70)],
    'b': [(778, 1000, 71), (1262, 655, 64)],
    'c': [(803, 842, 108), (1278, 956, 100)],
}
# Mateo: caja plana (cx, top, ancho, alto). Valentina: la misma camiseta le queda holgada y envuelve el cuerpo,
# así que su espalda siempre va curvada (cilindro) con su giro e inclinación.
ESPALDA = {
    'a': [(622, 682, 338, 428), dict(cx=1269, top=798, ancho=306, alto=388, alfa=0.85, giro=-0.12, rot=-2.0)],
    'b': [(1200, 644, 282, 357), dict(cx=600, top=720, ancho=296, alto=375, alfa=0.85, giro=0.0, rot=0.0)],
    'c': [(629, 968, 310, 393), dict(cx=1157, top=1012, ancho=280, alto=355, alfa=0.85, giro=0.0, rot=0.0)],
}


def arte_bd(n):
    q = (f"select frontImage, backImage from design_collection_pieces where collectionId=1 and sortOrder>=0 "
         f"and name like '{n:02d} %'")
    r = subprocess.run(['docker', 'exec', 'vexa-db', 'sh', '-c',
                        f'mariadb -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE" -N -e "{q}"'],
                       check=True, capture_output=True, text=True).stdout.split()
    if len(r) != 2:
        raise SystemExit(f'diseño {n}: no encontré su arte en la BD')
    return r


def run(*a):
    subprocess.run([sys.executable, '-I', *map(str, a)], check=True, stdout=subprocess.DEVNULL)


def estampar(foto, arte, salida, *vals, nitidez, extra=()):
    run(TOOL / 'estampar.py', foto, arte, salida, *vals, '--k', 1, '--nitidez', nitidez, *extra)


# ---- Ubicaciones: las que se guardan desde el editor (editor/servidor.py) mandan sobre las de arriba ----
UBI = TOOL / 'ubicaciones.json'


def _u(cx, top, w, h, rot=0.0, alfa=0.0, giro=0.0):
    return dict(cx=cx, top=top, w=w, h=h, rot=rot, alfa=alfa, giro=giro)


def ubicaciones_base():
    """Las ubicaciones de cada pose, en el formato del editor: caja (cx, top, w, h) + giro, curva."""
    poses = {}
    for p, (m, v) in ESCUDO.items():
        poses[f'frente-{p}'] = {'m': _u(m[0], m[1], m[2], m[2]), 'v': _u(v[0], v[1], v[2], v[2])}
    for p, (m, v) in ESPALDA.items():
        poses[f'espalda-{p}'] = {'m': _u(*m), 'v': _u(v['cx'], v['top'], v['ancho'], v['alto'], v['rot'], v['alfa'], v['giro'])}
    return poses


def cargar():
    import json
    d = json.loads(UBI.read_text(encoding='utf-8')) if UBI.exists() else {}
    poses = ubicaciones_base()
    for k, mv in d.get('poses', {}).items():
        poses.setdefault(k, {}).update(mv)
    combo = {n: d.get('combo', {}).get(f'{n:02d}', c) for n, c in COMBO.items()}
    return {'poses': poses, 'disenos': d.get('disenos', {}), 'combo': combo}


def ubic(datos, n, clave, modelo):
    propia = datos['disenos'].get(f'{n:02d}', {}).get(clave, {}).get(modelo)
    return propia or datos['poses'][clave][modelo]


def estampar_ubic(foto, arte, salida, u, nitidez, extra):
    """Caja recta si no hay giro ni curva; si no, el arte (curvado si toca) va por sus 4 esquinas."""
    if not u.get('rot') and not u.get('alfa'):
        estampar(foto, arte, salida, 'caja', u['cx'], u['top'], u['w'], u['h'], nitidez=nitidez, extra=extra)
        return
    im = Image.open(arte).convert('RGBA')
    im = im.crop(im.getchannel('A').getbbox())
    aw, ah = im.size
    plano = TMP / 'plano.png'
    im.save(plano)
    s = min(u['w'] / aw, u['h'] / ah)
    fuente, W, H = plano, aw * s, ah * s
    if u.get('alfa'):
        curvo = TMP / 'curvo.png'
        # la curva es la del cuerpo: un arte más angosto que la caja abarca menos ángulo
        run(TOOL / 'curvar.py', plano, curvo, '--alfa', round(u['alfa'] * W / u['w'], 4), '--giro', u.get('giro', 0))
        fuente, W = curvo, Image.open(curvo).size[0] * s
    cx, cy, r = u['cx'], u['top'] + H / 2, math.radians(u.get('rot', 0))
    pts = []
    for dx, dy in [(-W / 2, -H / 2), (W / 2, -H / 2), (W / 2, H / 2), (-W / 2, H / 2)]:
        pts += [round(cx + dx * math.cos(r) - dy * math.sin(r), 1), round(cy + dx * math.sin(r) + dy * math.cos(r), 1)]
    estampar(foto, fuente, salida, 'quad', *pts, nitidez=nitidez, extra=extra)


def vertical(img, salida):
    im = Image.open(img)
    w, h = im.size
    cw = int(h * 9 / 16)
    x = (w - cw) // 2
    im.crop((x, 0, x + cw, h)).save(salida, quality=92)


def hacer(n):
    slug = f'{n:02d}-{NOMBRES[n]}'
    out = COL / slug / 'salida' / 'fotos-pareja'
    out.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(exist_ok=True)
    # SIEMPRE el arte aprobado que está en la BD (frontImage/backImage); en la carpeta hay versiones viejas.
    frente, espalda = (RAIZ / 'api/public' / x.lstrip('/') for x in arte_bd(n))
    datos = cargar()
    pf, pe = datos['combo'][n]
    t = TMP / 't.jpg'
    # frente: escudo en los dos
    estampar_ubic(POSES / f'frente-{pf}-2k.jpg', frente, t, ubic(datos, n, f'frente-{pf}', 'm'), 0.55, ('--pliegues', 1.2))
    estampar_ubic(t, frente, out / '01-principal.jpg', ubic(datos, n, f'frente-{pf}', 'v'), 0.55, ('--pliegues', 1.2))
    # espalda
    estampar_ubic(POSES / f'espalda-{pe}-2k.jpg', espalda, t, ubic(datos, n, f'espalda-{pe}', 'm'), 0.6, ('--tinta', 0.78))
    estampar_ubic(t, espalda, out / '02-espalda.jpg', ubic(datos, n, f'espalda-{pe}', 'v'), 0.6, ('--tinta', 0.76))
    for f in ('01-principal', '02-espalda'):
        vertical(out / f'{f}.jpg', out / f'{f}-9x16.jpg')
    print('listo', slug, 'poses', pf, pe)


if __name__ == '__main__':
    nums = [int(x) for x in sys.argv[1:]] or list(NOMBRES)
    for n in nums:
        hacer(n)
