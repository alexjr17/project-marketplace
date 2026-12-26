"""Recortes cerrados de las fotos de la pareja (de la cadera a la cabeza) para que la prenda se lea a 360 px.
Detecta las camisetas negras y el pelo (píxeles oscuros), toma su caja y recorta con la proporción pedida.
Salida: img/NN-mod-<lado>-<45|11>.jpg (1080 de ancho) y recortes.json con las cajas."""
import json, os
import numpy as np
from PIL import Image
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
NG = 'D:/laragon/www/project-marketplace/api/database/seeders/data/toclex/colecciones/no-gravity/'
OUT = os.path.join(HERE, 'img')
boxes = {}
ABIERTAS = {2, 3, 4, 5, 7, 9, 10, 11}   # espaldas con la pareja separada
ABIERTAS_F = {2, 3, 5, 6, 8, 9, 11, 12}  # frentes con uno sentado o saltando: manda la persona de pie más cercana


def caja(im, solo=False):
    """Caja (x0, cabeza, x1, cadera) de la pareja; con solo=True, de la persona con la camiseta más grande."""
    a = np.asarray(im.convert('RGB')).astype(int)
    H, W, _ = a.shape
    m = (a.max(axis=2) < 62).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = [i for i in range(1, k) if st[i, cv2.CC_STAT_AREA] > m.size * 0.004]
    if solo:
        big = max(keep, key=lambda i: st[i, cv2.CC_STAT_AREA])
        keep = [big]
    d = np.isin(lab, keep)
    ys, xs = np.nonzero(d)
    x0, x1 = xs.min(), xs.max()
    if solo:
        e = int((x1 - x0) * 0.22)
        x0, x1 = max(0, x0 - e), min(W - 1, x1 + e)
    # fila del fondo: mediana de los bordes de cada fila; la cabeza es lo primero que se aparta del fondo
    ref = np.median(np.concatenate([a[:, :int(W * .04)], a[:, -int(W * .04):]], axis=1), axis=1)
    diff = np.abs(a[:, x0:x1 + 1] - ref[:, None, :]).sum(axis=2)
    rows = (diff > 90).sum(axis=1)
    head = int(np.argmax(rows > 30))
    if solo:   # con una sola persona: buscar la cabeza en una franja angosta sobre el centro de la camiseta
        cx = (xs.min() + xs.max()) // 2
        hw = max(40, int((xs.max() - xs.min()) * 0.12))
        band = np.abs(a[:, cx - hw:cx + hw] - ref[:, None, :]).sum(axis=2)
        hit = np.nonzero((band > 120).sum(axis=1) > hw * 0.5)[0]
        head = max(0, int(hit.min() - 0.02 * H)) if len(hit) else int(ys.min())
    # bajo de las camisetas: última fila con bastante negro
    dr = d.sum(axis=1)
    shirt_bot = int(np.nonzero(dr > dr.max() * 0.22)[0].max())
    hip = shirt_bot + 0.16 * (shirt_bot - head)
    return x0, head, x1, min(H, hip)


def recorte(im, b, ratio, pad_top=0.04, pad_x=0.06):
    W, H = im.size
    x0, y0, x1, y1 = b
    h = y1 - y0
    top, bot = y0 - pad_top * h, y1
    w = (x1 - x0) * (1 + 2 * pad_x)
    ch = bot - top
    cw = ch * ratio
    if cw < w:
        cw = w
        ch = cw / ratio
    cw, ch = min(cw, W), min(ch, H)
    cx = (x0 + x1) / 2
    L = max(0, min(W - cw, cx - cw / 2))
    T = max(0, min(H - ch, top))
    return tuple(int(round(v)) for v in (L, T, L + cw, T + ch))


for n in range(1, 13):
    for lado in ('espalda', 'frente'):
        im = Image.open(f'{NG}{n:02d}-modelo-{lado}.jpg')
        b = caja(im)
        for tag, r in (('45', 4 / 5), ('11', 1.0)):
            if lado == 'espalda' and n in ABIERTAS:
                # pareja muy abierta (uno sentado o saltando): la espalda sola, de la foto de acercamiento
                lam = Image.open(os.path.join(OUT, f'{n:02d}-lam-espalda.jpg'))
                ch = int(lam.width / r)
                y = {45: 40, 11: 110}[int(tag)]
                c = (0, y, lam.width, y + ch)
                boxes[f'{n:02d}-{lado}-{tag}'] = {'acercamiento': c}
                lam.crop(c).resize((1080, int(round(1080 / r))), Image.LANCZOS).save(
                    os.path.join(OUT, f'{n:02d}-mod-{lado}-{tag}.jpg'), quality=93)
                continue
            c = recorte(im, caja(im, solo=True) if (lado == 'frente' and n in ABIERTAS_F) else b, r)
            boxes[f'{n:02d}-{lado}-{tag}'] = {'caja': [int(v) for v in b], 'recorte': c}
            out = im.crop(c)
            out = out.resize((1080, int(round(1080 / r))), Image.LANCZOS)
            out.save(os.path.join(OUT, f'{n:02d}-mod-{lado}-{tag}.jpg'), quality=93)
json.dump(boxes, open(os.path.join(HERE, 'recortes.json'), 'w'), indent=1)
print('listo', len(boxes))

# Productos por color: recorte más cerrado (la camiseta ocupa ~90 % del ancho del recorte) → img/NN-col-<color>.jpg
import glob
for f in glob.glob(NG + 'productos/*-espalda.jpg'):
    name = os.path.basename(f).replace('-espalda.jpg', '')
    im = Image.open(f)
    W, H = im.size
    c = (int(W * .11), int(H * .128), int(W * .89), int(H * .908))
    im.crop(c).save(os.path.join(OUT, name.replace('-', '-col-', 1) + '.jpg'), quality=93)
print('productos listos')
