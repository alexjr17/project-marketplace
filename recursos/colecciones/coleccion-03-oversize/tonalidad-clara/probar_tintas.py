"""Colección 03 oversize: prueba local GRATIS de tintas planas y tonalidad clara.
Lleva una imagen (tablero o arte) a las 5 tintas de la colección + la tela, y la remapea a la
versión para prenda blanca con la misma lógica que remap() de la app (artProcess.ts).
Sirve para ver, antes de gastar créditos, si el cromo, el aerógrafo y los brillos sobreviven.
Uso: python probar_tintas.py imagen.png [x0 y0 x1 y1]   -> imagen-tintas.jpg al lado
"""
import sys, os, numpy as np
from PIL import Image
INKS = [  # (nombre, oscura, clara)
    ('Violeta (protagonista)', '#9D5CFF', '#6A2BE0'),
    ('Lima TOCLEX (acento)',   '#B7E33A', '#5A7A10'),
    ('Cromo luz',              '#EEF0F7', '#7C8398'),
    ('Cromo medio',            '#A3A9BE', '#4F5569'),
    ('Acero violeta (sombra)', '#4A3D78', '#231B3D'),
]
FABRIC_DARK, FABRIC_LIGHT = '#000000', '#FFFFFF'
h = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float)

def quantize(rgb):
    """Cada píxel a la tinta más cercana; lo que está más cerca del negro que de cualquier tinta es tela."""
    pal = np.array([h(FABRIC_DARK)] + [h(d) for _, d, _ in INKS])
    p = rgb.reshape(-1, 3).astype(float)
    idx = ((p[:, None, :] - pal[None]) ** 2).sum(-1).argmin(1)
    return idx.reshape(rgb.shape[:2])

def render(idx, light):
    pal = np.array([h(FABRIC_LIGHT if light else FABRIC_DARK)] + [h(l if light else d) for _, d, l in INKS])
    return Image.fromarray(pal[idx].astype(np.uint8), 'RGB')

if __name__ == '__main__':
    src = sys.argv[1]
    im = Image.open(src).convert('RGB')
    if len(sys.argv) == 6: im = im.crop(tuple(int(v) for v in sys.argv[2:6]))
    idx = quantize(np.array(im))
    a, b = render(idx, False), render(idx, True)
    out = Image.new('RGB', (im.width * 3 + 40, im.height), (128, 128, 128))
    out.paste(im, (0, 0)); out.paste(a, (im.width + 20, 0)); out.paste(b, (im.width * 2 + 40, 0))
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.path.splitext(os.path.basename(src))[0] + '-tintas.jpg')
    out.save(dst, quality=90)
    share = np.bincount(idx.ravel(), minlength=len(INKS) + 1) / idx.size
    print(dst); print('tela %.1f%%' % (share[0] * 100), ' '.join('%s %.1f%%' % (n.split(' ')[0], s * 100) for (n, _, _), s in zip(INKS, share[1:])))
