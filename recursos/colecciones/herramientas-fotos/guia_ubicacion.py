"""Guía de ubicación del estampado sobre la foto lisa: área máxima, arte tenue, cotas en cm.
uso: guia_ubicacion.py foto arte salida cx top box_w box_h px_por_cm cuello_y titulo"""
import sys
from PIL import Image, ImageDraw, ImageFont

photo_p, art_p, out_p = sys.argv[1:4]
cx, top, bw, bh, pxcm, neck = (float(v) for v in sys.argv[4:10])
title = sys.argv[10]
K = 2
img = Image.open(photo_p).convert('RGB')
img = img.resize((img.width * K, img.height * K), Image.LANCZOS).convert('RGBA')
cx, top, bw, bh, neck = cx * K, top * K, bw * K, bh * K, neck * K
over = Image.new('RGBA', img.size, (0, 0, 0, 0))
d = ImageDraw.Draw(over)
try:
    f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 30)
    fs = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 24)
except OSError:
    f = fs = ImageFont.load_default()
LIME, CYAN = (172, 207, 77, 255), (90, 200, 255, 255)

x0, y0, x1, y1 = cx - bw / 2, top, cx + bw / 2, top + bh
# arte tenue dentro del área
art = Image.open(art_p).convert('RGBA')
art = art.crop(art.getbbox())
s = min(bw / art.width, bh / art.height)
art = art.resize((round(art.width * s), round(art.height * s)), Image.LANCZOS)
a = art.split()[3].point(lambda v: v * 0.55)
art.putalpha(a)
over.alpha_composite(art, (round(cx - art.width / 2), round(top)))

# área máxima punteada
def dashed(p0, p1, col, w=3, dash=14):
    import math
    (ax, ay), (bx, by) = p0, p1
    L = math.hypot(bx - ax, by - ay)
    n = int(L // dash)
    for i in range(0, n, 2):
        t0, t1 = i / n, min(1, (i + 1) / n)
        d.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0), (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=col, width=w)
for p0, p1 in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
    dashed(p0, p1, LIME)
# línea del cuello y cota de distancia
dashed((x0 - 60, neck), (x1 + 60, neck), CYAN, 2, 10)
d.text((x1 + 66, neck - 16), 'cuello', font=fs, fill=CYAN)
gx = x0 - 30
d.line([(gx, neck), (gx, y0)], fill=CYAN, width=3)
for yy in (neck, y0):
    d.line([(gx - 10, yy), (gx + 10, yy)], fill=CYAN, width=3)
dist = (top - neck) / K / pxcm
lbl = f'{dist:.0f} cm'
tw = d.textlength(lbl, font=fs)
d.text((gx - tw - 14, (neck + y0) / 2 - 14), lbl, font=fs, fill=CYAN)
# cotas del área
wcm, hcm = bw / K / pxcm, bh / K / pxcm
lbl = f'{wcm:.0f} cm'
d.line([(x0, y1 + 24), (x1, y1 + 24)], fill=LIME, width=3)
d.text((cx - d.textlength(lbl, font=fs) / 2, y1 + 30), lbl, font=fs, fill=LIME)
lbl = f'{hcm:.0f} cm'
d.line([(x1 + 24, y0), (x1 + 24, y1)], fill=LIME, width=3)
d.text((x1 + 32, (y0 + y1) / 2 - 14), lbl, font=fs, fill=LIME)
# título
d.rounded_rectangle([30, 30, 60 + d.textlength(title, font=f), 86], 12, fill=(20, 20, 20, 210))
d.text((45, 38), title, font=f, fill=(244, 243, 238, 255))

img.alpha_composite(over)
img.convert('RGB').save(out_p, quality=92)
print('listo', out_p)
