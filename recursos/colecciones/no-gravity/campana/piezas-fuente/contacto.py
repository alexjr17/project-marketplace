"""Hoja de contacto de todas las imágenes finales (lee recursos.json): una fila por pieza.
python contacto.py <salida.jpg>"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

DEST = 'D:/laragon/www/project-marketplace/api/database/seeders/data/toclex/colecciones/no-gravity/campana'
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
pieces = json.load(open(os.path.join(DEST, 'recursos.json'), encoding='utf-8'))['pieces']
TH, COLS, PAD = 300, 16, 10
try:
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Unbounded.ttf'), 22)
except Exception:
    f = ImageFont.load_default()
rows = []
for p in pieces:
    ims = []
    for a in p['assets']:
        im = Image.open(os.path.join(DEST, a['file'])).convert('RGB')
        im.thumbnail((int(TH * 16 / 9), TH))
        ims.append(im)
    rows.append((p['title'], ims))
W = PAD + COLS * (int(TH * 0.8) + PAD)
lines = []
for t, ims in rows:
    line, x = [], PAD
    for im in ims:
        if x + im.width + PAD > W and line:
            lines.append((t, line)); t = None; line, x = [], PAD
        line.append(im); x += im.width + PAD
    lines.append((t, line))
H = sum(TH + PAD + (40 if t else 0) for t, _ in lines) + PAD
sh = Image.new('RGB', (W, H), (34, 30, 40))
d = ImageDraw.Draw(sh)
y = PAD
for t, line in lines:
    if t:
        n = next(len(ims) for tt, ims in rows if tt == t)
        d.text((PAD, y + 6), f'{t}  ({n})', fill=(244, 238, 223), font=f); y += 40
    x = PAD
    for im in line:
        sh.paste(im, (x, y)); x += im.width + PAD
    y += TH + PAD
sh.save(out, quality=82)
print(out, sh.size)
