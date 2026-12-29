"""Hoja de contacto de la salida v2: python hoja_v2.py <salida.jpg> <alto> <archivos...>"""
import sys
from PIL import Image, ImageDraw
out, H = sys.argv[1], int(sys.argv[2])
ims = [Image.open(f).convert('RGB') for f in sys.argv[3:]]
row = [i.resize((int(i.width * H / i.height), H), Image.LANCZOS) for i in ims]
c = Image.new('RGB', (sum(r.width + 8 for r in row), H), 'white')
x = 0
for r in row:
    c.paste(r, (x, 0)); x += r.width + 8
c.save(out, quality=90)
