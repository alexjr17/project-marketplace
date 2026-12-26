"""Lámina "Prenda · diseño completo" (4:5, 2160×2700) de cada diseño de CONSTRUCTED SPIRITS, sin créditos.

  python -I laminas_prenda.py [NN ...]      (sin números: todos)

Espalda grande y frente arriba a la derecha: Mateo de pie (pose A, la aprobada), estampado aquí mismo con la
ubicación aprobada, para que las 12 láminas tengan el mismo encuadre. Debajo, el escudo ampliado, estampado en
alta sobre tela negra real, para que se lea. Abajo, el nombre, la frase en español y TOCLEX · HAZLO TUYO.
Diseño de la lámina: director-coleccion-toclex (propuesta-prenda/), aprobado gratis por el dueño.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import lote_pareja as L  # noqa: E402

OUT = L.COL / 'laminas-prenda'
TMP = TOOL / '_tmp_laminas'

FRASES = {
    1: 'Nadie firma por ti.', 2: 'La disciplina te eleva.', 3: 'Mira más allá de la superficie.',
    4: 'La fuerza que no grita.', 5: 'Soy de aquí.', 6: 'En proceso, y está bien.', 7: 'Mi línea, mi decisión.',
    8: 'Más fuerte por la cicatriz.', 9: 'Nadie se construye solo.', 10: 'Una decisión clara.',
    11: 'Salta antes de sentirte listo.', 12: 'Mira lejos.',
}
TITULOS = {1: 'THE SIGNATURE', 2: 'ASCEND', 3: 'THE WATCHER', 4: 'THE GUARDIAN', 5: 'ROOTED', 6: 'UNFINISHED',
           7: 'BOUNDARY', 8: 'MENDED', 9: 'KINDRED', 10: 'SIGNAL', 11: 'LEAP', 12: 'HORIZON'}

# Recortes de Mateo por pose (en px de la foto 2K), medidos sobre su cuerpo:
#   espalda: centro x, borde de arriba y ancho del recorte (el alto sale del panel), sin la mano de Valentina
#   frente:  centro del torso, borde de arriba y ancho, sin su brazo
RECORTE_ESPALDA = (610, 560, 640)
RECORTE_FRENTE = (637, 486, 520)

W, H, M = 2160, 2700, 100
BW, BH = 1290, 2100            # panel de la espalda
CX = M + BW + 60               # columna derecha
CW = W - M - CX
FH = int(CW * 1.18)            # panel del frente
MY = M + FH + 60
MH = M + BH - MY               # panel del escudo ampliado
CH, GR = (29, 29, 29), (92, 88, 83)


def bah(sz, var='Bold Condensed'):
    f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', sz)
    f.set_variation_by_name(var)
    return f


def fondo():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W * 0.45) / W) ** 2 + ((y - H * 0.35) / H) ** 2)
    img = np.array([178, 170, 160], np.float32) * (1 - 0.33 * d)[..., None] + np.random.default_rng(1).normal(0, 1.6, (H, W, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def sombra(c, x, y, w, h, r=30, o=20, a=105):
    s = Image.new('L', c.size, 0)
    ImageDraw.Draw(s).rectangle([x + o // 3, y + o, x + w + o // 3, y + h + o], fill=a)
    c.paste(Image.new('RGB', c.size, (66, 60, 54)), (0, 0), s.filter(ImageFilter.GaussianBlur(r)))


def spaced(d, xy, t, f, fill, tr=4):
    x, y = xy
    for ch in t:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tr
    return x


def wordmark(h):
    w = Image.open(L.RAIZ / 'web/public/brand/toclex-logo.png').convert('RGBA')
    w = w.crop(w.getbbox())
    return w.resize((int(w.width * h / w.height), h), Image.LANCZOS)


def recorte(foto, cx, top, ancho, w, h):
    alto = int(ancho * h / w)
    return foto.crop((cx - ancho // 2, top, cx + ancho // 2, top + alto)).resize((w, h), Image.LANCZOS)


def tela_lisa():
    """Tela negra real (la espalda lisa de Mateo, pose C) llevada al tamaño del panel, con grano fino."""
    base = Image.open(L.POSES / 'espalda-c-2k.jpg').convert('RGB').crop((520, 1010, 740, 1190))
    t = base.resize((CW * 2, MH * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(t).astype(np.float32) + np.random.default_rng(7).normal(0, 2.2, (t.height, t.width, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def escudo_ampliado(frente, n):
    """El escudo estampado en alta sobre la tela (con su sombra y grano), al 70 % del ancho del panel."""
    TMP.mkdir(exist_ok=True)
    tela, out = TMP / 'tela.jpg', TMP / f'escudo-{n}.jpg'
    t = tela_lisa()
    t.save(tela, quality=95)
    caja = int(t.width * 0.7)
    art = Image.open(frente)
    art = art.crop(art.getchannel('A').getbbox())
    alto = caja * art.height / art.width if art.width >= art.height else caja
    top = int((t.height - min(alto, caja)) / 2)
    subprocess.run([sys.executable, '-I', str(TOOL / 'estampar.py'), str(tela), str(frente), str(out), 'caja',
                    str(t.width // 2), str(top), str(caja), str(caja), '--k', '1', '--nitidez', '0.8', '--pliegues', '0.6'],
                   check=True, stdout=subprocess.DEVNULL)
    return Image.open(out).convert('RGB').resize((CW, MH), Image.LANCZOS)


def hacer(n):
    slug = f'{n:02d}-{L.NOMBRES[n]}'
    frente, espalda = (L.RAIZ / 'api/public' / x.lstrip('/') for x in L.arte_bd(n))
    # Mateo de pie (pose A) con el arte de este diseño, en la ubicación aprobada de esa pose.
    datos = L.cargar()
    TMP.mkdir(exist_ok=True)
    L.TMP = TMP
    f_out, e_out = TMP / 'frente.jpg', TMP / 'espalda.jpg'
    L.estampar_ubic(L.POSES / 'frente-a-2k.jpg', frente, f_out, L.ubic(datos, n, 'frente-a', 'm'), 0.55, ('--pliegues', 1.2))
    L.estampar_ubic(L.POSES / 'espalda-a-2k.jpg', espalda, e_out, L.ubic(datos, n, 'espalda-a', 'm'), 0.6, ('--tinta', 0.78))
    esp = Image.open(e_out).convert('RGB')
    fre = Image.open(f_out).convert('RGB')

    c = fondo()
    d = ImageDraw.Draw(c)
    sombra(c, M, M, BW, BH)
    c.paste(recorte(esp, *RECORTE_ESPALDA, BW, BH), (M, M))
    sombra(c, CX, M, CW, FH)
    c.paste(recorte(fre, *RECORTE_FRENTE, CW, FH), (CX, M))
    sombra(c, CX, MY, CW, MH)
    c.paste(escudo_ampliado(frente, n), (CX, MY))

    fl = bah(30, 'SemiBold SemiCondensed')
    spaced(d, (M, M + BH + 24), 'ESPALDA  ·  30 × 38 CM', fl, GR)
    spaced(d, (CX, MY + MH + 24), 'FRENTE · ESCUDO  9 × 9 CM', fl, GR)
    ty = M + BH + 100
    wm = wordmark(92)
    max_w = W - 2 * M - wm.width - 80
    sz = 190
    while d.textlength(TITULOS[n], font=bah(sz)) > max_w:
        sz -= 6
    d.text((M - 4, ty + (190 - sz) // 2), TITULOS[n], font=bah(sz), fill=CH)
    d.text((M, ty + 210), FRASES[n], font=bah(46, 'Regular'), fill=GR)
    c.paste(wm, (W - M - wm.width, ty + 42), wm)
    fh2 = bah(30, 'SemiBold SemiCondensed')
    tw = d.textlength('HAZLO TUYO', font=fh2) + 4 * 9
    spaced(d, (W - M - tw, ty + 146), 'HAZLO TUYO', fh2, GR)

    OUT.mkdir(exist_ok=True)
    c.save(OUT / f'{slug}-prenda-4x5.jpg', quality=92)
    print('listo', slug)


if __name__ == '__main__':
    import shutil
    for n in [int(x) for x in sys.argv[1:]] or list(L.NOMBRES):
        hacer(n)
    shutil.rmtree(TMP, ignore_errors=True)
