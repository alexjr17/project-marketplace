"""Mármol real de la imagen principal de CS (sin créditos) -> public/cs/v2/:
  bloque-alto.png  el bloque alto partido a mano (derecha de la imagen), con alfa
  bloque-bajo.png  el bloque bajo del frente, con alfa (pedestal)
  marmol.jpg       textura de la cara lisa del bloque alto (para las mitades que se parten, lascas y fragmentos)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = Path('D:/Remotion/toclex/public/cs/v2')
im = Image.open(OUT / 'hero-16x9.jpg').convert('RGB')

def alfa_lum(rgb, lo=168, hi=192):
    a = np.asarray(rgb.convert('L'), np.float32)
    m = np.clip((a - lo) / (hi - lo), 0, 1)
    return Image.fromarray((m * 255).astype(np.uint8))

# bloque alto: a la derecha del brazo de ella; la pared es gris medio y el mármol claro
x0, y0, x1, y1 = 1990, 556, 2300, 1300
b = im.crop((x0, y0, x1, y1))
m = alfa_lum(b).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
# huecos de sombra dentro del bloque: rellenar por columnas entre el primer y último píxel claro
a = np.asarray(m).copy()
for xx in range(a.shape[1]):
    c = np.where(a[:, xx] > 128)[0]
    if len(c): a[c[0]:c[-1], xx] = np.maximum(a[c[0]:c[-1], xx], 255)
for yy in range(a.shape[0]):
    c = np.where(a[yy] > 128)[0]
    if len(c): a[yy, c[0]:c[-1]] = 255
# el borde izquierdo lo corta el cuerpo de ella: corte recto como cara partida
a[:, :18] = 0
m = Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.8))
bb = b.convert('RGBA'); bb.putalpha(m); bb = bb.crop(m.getbbox())
bb.resize((bb.width * 2, bb.height * 2), Image.LANCZOS).save(OUT / 'bloque-alto.png')

# bloque bajo del frente: polígono a mano (detrás está el cubo de la izquierda)
ox, oy = 1000, 1020
pol = [(200, 196), (252, 184), (418, 156), (466, 170), (540, 190), (556, 232), (561, 300), (548, 332), (470, 346), (360, 359), (240, 347), (206, 322), (198, 262)]
c = im.crop((ox + 190, oy + 140, ox + 570, oy + 368))
k = 4
mk = Image.new('L', (c.width * k, c.height * k), 0)
ImageDraw.Draw(mk).polygon([((x - 190) * k, (y - 140) * k) for x, y in pol], fill=255)
mk = mk.resize(c.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
cc = c.convert('RGBA'); cc.putalpha(mk)
cc.resize((cc.width * 3, cc.height * 3), Image.LANCZOS).save(OUT / 'bloque-bajo.png')

# textura: cara lisa del bloque alto (sin espejo: el espejo deja una mariposa visible)
t = im.crop((2105, 640, 2280, 1250))
tex = t.resize((t.width * 3, t.height * 3), Image.LANCZOS)
tex = tex.filter(ImageFilter.UnsharpMask(1.5, 40, 2))
tex.save(OUT / 'marmol.jpg', quality=90)
print('ok', bb.size, cc.size, tex.size)
