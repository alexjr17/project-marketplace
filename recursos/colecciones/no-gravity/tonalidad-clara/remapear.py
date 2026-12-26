"""Tonalidad clara de NO GRAVITY: prueba local GRATIS (sin servicios).
Réplica en numpy de remap() de web/src/components/admin/collections/artProcess.ts:
dos tintas más cercanas en RGB, mezcla en la línea entre ellas, textura conservada;
la tela (#000000 -> #FFFFFF) solo cuenta para píxeles semitransparentes (matte).
Uso: python remapear.py [01 02 ...]   (por defecto 01 02 05 06 08 09)
"""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
SRC = 'D:/laragon/www/project-marketplace/api/public/uploads/designs/no-gravity-collection-02-%s-%s-1798155120.png'
OUT = os.path.dirname(os.path.abspath(__file__))
NAMES_DB = ['Crema (contornos, luces y texto; va siempre)', 'Mandarina (fuego, café, motores)',
            'Violeta eléctrico (noche y planetas)', 'Amarillo sol (faroles y estrellas)',
            'Teal espacial (criaturas, agua, máquinas)', 'Negro (la tela)']
DARK = ['#F4EEDF', '#F07A2B', '#7A5CFF', '#F6C445', '#2EC4B6']   # tintas; la tela #000000 va aparte
OPTS = {
    'A-linoleo':  ['#2A2320', '#E04E1F', '#7552F5', '#C48600', '#1A9488'],
    'B-azul-imprenta': ['#1F2F6B', '#D0461E', '#8A4FE8', '#BF8300', '#0B7F74'],
    'C-sepia-tinto': ['#4A2C1E', '#C9401E', '#6A4BF0', '#B8800A', '#127A72'],
}
LABEL = {'A-linoleo': 'A · LINÓLEO', 'B-azul-imprenta': 'B · AZUL DE IMPRENTA', 'C-sepia-tinto': 'C · SEPIA TINTO'}
h2r = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

def remap(im, light, matte=('#000000', '#FFFFFF')):
    a = np.array(im.convert('RGBA')).astype(float)
    H, W = a.shape[:2]
    p = a[..., :3].reshape(-1, 3); al = a[..., 3].reshape(-1)
    frm = np.array([h2r(h) for h in DARK + [matte[0]]]); dst = np.array([h2r(h) for h in light + [matte[1]]])
    nIn = len(DARK)
    d = ((p[:, None, :] - frm[None]) ** 2).sum(-1)
    d[al >= 255, nIn:] = np.inf                       # la tela solo para bordes semitransparentes
    o = np.argsort(d, 1); k1, k2 = o[:, 0], o[:, 1]
    A, B, TA, TB = frm[k1], frm[k2], dst[k1], dst[k2]
    ab = B - A; ln = (ab ** 2).sum(1)
    tt = ((p - A) * ab).sum(1) / np.maximum(ln, 1e-9)
    q = A + tt[:, None] * ab
    perp = ((p - q) ** 2).sum(1)
    t = np.where((ln > 0) & (perp < ln * 0.09) & np.isfinite(d[np.arange(len(p)), k2]), np.clip(tt, 0, 1), 0)[:, None]
    out = TA + t * (TB - TA) + (p - (A + t * (B - A)))
    out = np.clip(out, 0, 255); out[al == 0] = 0
    return Image.fromarray(np.dstack([out.reshape(H, W, 3), al.reshape(H, W)]).astype(np.uint8), 'RGBA')

def on(im, bg, size):
    im = im.copy(); im.thumbnail((size, size), Image.LANCZOS)
    b = Image.new('RGBA', im.size, bg); b.alpha_composite(im); return b.convert('RGB')

def font(s):
    for f in ('C:/Windows/Fonts/arialbd.ttf', 'C:/Windows/Fonts/arial.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, s)
    return ImageFont.load_default()

def sheet(designs, side, name, cell=560):
    cols = [('ORIGINAL · camiseta negra', None)] + [(LABEL[o] + ' · blanca', o) for o in OPTS]
    W = cell * len(cols) + 20 * (len(cols) + 1); Hh = 70 + len(designs) * (cell + 20)
    S = Image.new('RGB', (W, Hh), (236, 236, 232)); D = ImageDraw.Draw(S)
    for c, (t, _) in enumerate(cols): D.text((20 + c * (cell + 20), 22), t, fill=(30, 30, 30), font=font(24))
    for r, n in enumerate(designs):
        im = Image.open(SRC % (n, side))
        y = 70 + r * (cell + 20)
        for c, (_, o) in enumerate(cols):
            x = 20 + c * (cell + 20)
            bg = (0, 0, 0, 255) if o is None else (255, 255, 255, 255)
            S.paste(Image.new('RGB', (cell, cell), bg[:3]), (x, y))
            src = im if o is None else Image.open(f'{OUT}/{n}-{side}-{o}.png')
            th = on(src, bg, cell - 30); S.paste(th, (x + (cell - th.width) // 2, y + (cell - th.height) // 2))
    S.save(f'{OUT}/{name}', quality=90)

if __name__ == '__main__':
    designs = sys.argv[1:] or ['01', '02', '05', '06', '08', '09']
    for n in designs:
        for side in ('espalda', 'frente'):
            im = Image.open(SRC % (n, side))
            im.thumbnail((1800, 1800), Image.LANCZOS) if side == 'espalda' else None
            for o, light in OPTS.items():
                remap(im, light).save(f'{OUT}/{n}-{side}-{o}.png', dpi=(300, 300))
    for side in ('espalda', 'frente'):
        sheet(designs[:3], side, f'hoja-comparativa-{side}-{"-".join(designs[:3])}.jpg')
        sheet(designs[3:], side, f'hoja-comparativa-{side}-{"-".join(designs[3:])}.jpg')
    json.dump({o: {'palette': [{'hex': h, 'name': nm, 'light': l} for h, nm, l in zip(DARK + ['#000000'], NAMES_DB, v + ['#FFFFFF'])]}
               for o, v in OPTS.items()}, open(f'{OUT}/opciones.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
