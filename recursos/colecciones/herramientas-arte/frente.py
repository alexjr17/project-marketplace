"""Frente: la frase en bloque, violeta, con un trazo lima. Uso: python frente.py "LINEA1|LINEA2" salida-prefijo"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from semitono import VIOLETA, VIOLETA_CLARA, LIMA, OLIVA, gastado
lineas = sys.argv[1].split('|'); pref = sys.argv[2]
tam = 150
from semitono import FUENTE
f = ImageFont.truetype(FUENTE, tam)
alto = int(tam * 0.95)
w = max(f.getbbox(l)[2] for l in lineas) + 40
h = alto * len(lineas) + 30
for oscura, nombre in ((True, 'oscura'), (False, 'clara')):
    fondo = (0, 0, 0) if oscura else (255, 255, 255)
    im = Image.new('L', (w + 200, h), 0); d = ImageDraw.Draw(im)
    for i, l in enumerate(lineas):
        d.text((10, 10 + i * alto - f.getbbox(l)[1] + 4), l, font=f, fill=255)
    m = gastado(np.asarray(im) > 127, 0.1)
    lazo = Image.new('L', im.size, 0); dl = ImageDraw.Draw(lazo)
    x0 = max(f.getbbox(l)[2] for l in lineas) + 40
    dl.ellipse((x0, h - 120, x0 + 150, h - 20), outline=255, width=14)
    ml = gastado(np.asarray(lazo) > 127, 0.15)
    out = np.zeros((h, w + 200, 3), np.uint8) + np.array(fondo, np.uint8)
    out[m] = VIOLETA if oscura else VIOLETA_CLARA
    out[ml] = LIMA if oscura else OLIVA
    Image.fromarray(out).save(f'{pref}-frente-{nombre}.png')
