"""Lámina «Prenda · sin persona» v2 de NO GRAVITY (4:5, 2160×2700), sin créditos.

  python -I laminas_tela_v2.py [NN ...]      (sin números: los 12 y la hoja de contacto)
  python -I laminas_tela_v2.py hoja          (solo la hoja de contacto)

No sustituye a laminas_tela.py (v1, sigue igual). Sale en no-gravity/laminas-prenda-v2/.

Qué cambia frente a la v1 (pedido del dueño, coherente con CONSTRUCTED SPIRITS v2):
- Sin título grande ni frase: solo NO GRAVITY arriba, los rótulos de ficha, COLLECTION 02 y TOCLEX · HAZLO TUYO.
- La espalda, que es lo que se vende, pasa del 62 % al 68 % del ancho y baja a ocupar el sitio del título.
- Pliegues propios para láminas: la espalda se estampa con --pliegues 0.5 y el frente con 0.6 (las fotos en pareja usan 3 y 1.5), porque el
  corrido de 3 mm partía las letras pequeñas (01, 03, 06, 09, 11). La tela sigue leyendo luz, grano y caída.
- Estampado en alta: la frase pequeña de la espalda medía ~8 px de alto en la foto 2K y se rompía con cualquier
  corrido o sombra fina (y la lámina la amplía ~3×). Se estampa sobre la pose ampliada ×2 (puntos escalados igual;
  los ajustes del editor van en cm de tela y no cambian), así que la letra llega entera.
- Igual que la v1: el set de la sesión, las tomas flotando con su sombra en el piso, el escudo como planeta de tela
  y la órbita violeta por detrás que enlaza las tres tomas, más grande para abrazar la espalda mayor.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import colecciones_tela as ct  # noqa: E402
import laminas_tela as LT  # noqa: E402

COL = 'ng'
OUT = ct.carpeta(COL) / 'laminas-prenda-v2'
LT.TMP = TOOL / '_tmp_laminas_tela_v2'      # caché propia: no reusar tomas estampadas con los pliegues de las fotos
PLIEGUES = {'frente': '0.6', 'espalda': '0.5'}
ALTA = 2                                    # la pose se amplía ×ALTA antes de estampar
POSES_ALTA = TOOL / '_tmp_poses_alta_ng'


def poses_en_alta():
    """Copia ampliada de las poses de la lámina, con puntos.json escalado y ajustes.json tal cual."""
    import json
    origen = ct.poses(COL)
    POSES_ALTA.mkdir(exist_ok=True)
    lam = ct.COLECCIONES[COL]['lamina']
    for pose in {f"frente-{lam['frente']}", f"espalda-{lam['espalda']}"}:
        im = Image.open(origen / f'{pose}-2k.jpg')
        im.resize((im.width * ALTA, im.height * ALTA), Image.LANCZOS).save(POSES_ALTA / f'{pose}-2k.jpg', quality=96)

    def esc(v):
        if isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
            return [x * ALTA for x in v]
        if isinstance(v, dict):
            return {k: esc(x) for k, x in v.items()}
        return v
    pts = json.loads((origen / 'puntos.json').read_text(encoding='utf-8'))
    (POSES_ALTA / 'puntos.json').write_text(json.dumps(esc(pts)), encoding='utf-8')
    shutil.copy(origen / 'ajustes.json', POSES_ALTA / 'ajustes.json')
    ct.poses = lambda col: POSES_ALTA


def opciones_lamina():
    for lado, v in PLIEGUES.items():
        o = list(ct.OPCIONES[lado])
        o[o.index('--pliegues') + 1] = v
        ct.OPCIONES[lado] = o


def componer(n, t):
    W = LT.W
    lienzo = LT.fondo_set()
    d = ImageDraw.Draw(lienzo)
    LT.micro(d, (W / 2, 140), 'NO GRAVITY', sz=30, centro=True)

    esp, fre, planeta = LT.piezas_ng(COL, n, t, (1430, 1773), (500, 610), 720)
    piso = 2330
    orb = LT.Orbita(1090, 1330, 1080, 270, -12, ancho=6)
    orb.dibujar(lienzo, adelante=False, satelite=3.1416 + 0.05)
    orb.dibujar(lienzo, adelante=True)
    bf = LT.flotar(lienzo, fre, 1800, 640, 4.0, piso - 90, 0.5)
    be = LT.flotar(lienzo, esp, 800, 1290, -1.6, piso)
    bp = LT.flotar(lienzo, planeta, 1760, 1640, 0, piso + 6, 0.8, mascara=LT.circulo(planeta.width))

    LT.nota(d, bf[2] - 20, bf[3] + 14, 'FRENTE', 'PECHO IZQUIERDO', alinear='der')
    LT.nota(d, be[0] + 40, be[3] + 16, 'ESPALDA', '30 × 38 CM')
    LT.nota(d, bp[2] - 10, bp[3] + 24, 'ESCUDO', '9 × 9 CM', alinear='der')
    LT.pie(lienzo, d)
    return lienzo, be, bf, bp


def hacer(n):
    slug = f"{n:02d}-{ct.COLECCIONES[COL]['nombres'][n]}"
    lienzo, be, bf, bp = componer(n, LT.tomas(COL, n))
    OUT.mkdir(exist_ok=True)
    lienzo.save(OUT / f'{slug}-prenda-4x5.jpg', quality=92)
    print('listo', slug, 'espalda', be, f'{(be[2] - be[0]) / LT.W:.0%}', 'frente', bf, 'escudo', bp)


def hoja():
    fs = sorted(OUT.glob('[0-9][0-9]-*-prenda-4x5.jpg'))
    w, h, g = 432, 540, 16
    s = Image.new('RGB', (6 * w + 7 * g, 2 * h + 3 * g), (238, 235, 230))
    for i, f in enumerate(fs):
        s.paste(Image.open(f).resize((w, h), Image.LANCZOS), (g + (i % 6) * (w + g), g + (i // 6) * (h + g)))
    s.save(OUT / '_hoja-contacto.jpg', quality=88)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['hoja']:
        hoja()
        raise SystemExit
    opciones_lamina()
    poses_en_alta()
    for n in [int(x) for x in args] or list(ct.COLECCIONES[COL]['nombres']):
        hacer(n)
    shutil.rmtree(LT.TMP, ignore_errors=True)
    shutil.rmtree(POSES_ALTA, ignore_errors=True)
    if not args:
        hoja()
