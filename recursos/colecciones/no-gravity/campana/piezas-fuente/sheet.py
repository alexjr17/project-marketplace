"""Hoja de contacto: python sheet.py salida.jpg patron1 patron2 ... (rutas relativas a png/ o a la carpeta final)"""
import sys, glob, os, math
from PIL import Image, ImageDraw
out, pats = sys.argv[1], sys.argv[2:]
base = os.environ.get('BASE', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'png'))
fs = []
for p in pats: fs += sorted(glob.glob(os.path.join(base, p), recursive=True))
cols = int(os.environ.get('COLS', 6)); TH = int(os.environ.get('TH', 420))
TW = int(TH * 0.8)
rows = math.ceil(len(fs) / cols)
sh = Image.new('RGB', (cols * TW, rows * (TH + 22)), (60, 60, 60))
d = ImageDraw.Draw(sh)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.thumbnail((TW - 8, TH - 8))
    x, y = (i % cols) * TW, (i // cols) * (TH + 22)
    sh.paste(im, (x + (TW - im.width) // 2, y + 4))
    d.text((x + 6, y + TH + 4), os.path.relpath(f, base)[-48:], fill=(230, 230, 230))
sh.save(out, quality=86)
print(len(fs), 'en', out)
