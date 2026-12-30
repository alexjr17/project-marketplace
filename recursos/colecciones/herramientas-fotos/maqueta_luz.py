"""Maqueta de luz (sin créditos): pone a la pareja de una foto con flash dentro del set
con la física de una sesión real: encuadre cerrado, flash que cae con la distancia,
sombra dura del flash en la cortina, luz de arriba del bombillo, filo violeta del
lado de la calle, negros con el mismo tinte, desenfoque leve del fondo y grano parejo.
Uso: python maqueta_luz.py pose.jpg set.jpg salida.jpg [mascara_cache.png]
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter

pose_f, set_f, out_f = sys.argv[1:4]
cache = sys.argv[4] if len(sys.argv) > 4 else None

pose = Image.open(pose_f).convert('RGB')
W, H = pose.size

# 1. máscara de la pareja (rembg, con caché)
if cache and os.path.exists(cache):
    m = Image.open(cache).convert('L')
else:
    from rembg import remove
    m = remove(pose).split()[-1]
    if cache:
        m.save(cache)
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
al = np.asarray(m).astype(np.float32)[..., None] / 255

# 2. fondo: la cámara se acercó -> recorte 4:5 alrededor de la cortina
s = Image.open(set_f).convert('RGB')
sw, sh = s.size
x0, y0, cw = int(sw * 0.13), int(sh * 0.145), int(sw * 0.52)
ch = int(cw * 5 / 4)
bg = s.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(2.6))          # f/5.6 a 1 m detrás: un poco más suave
b = np.asarray(bg).astype(np.float32) / 255

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# 3. flash: luz blanca que cae con la distancia, centrada en los pechos
cx, cy = W * 0.50, H * 0.55
d = np.sqrt(((xx - cx) / (W * 0.55)) ** 2 + ((yy - cy) / (H * 0.55)) ** 2)
flash = np.clip(1.0 - d, 0, 1) ** 1.6
lum_b = b.mean(2, keepdims=True)
b = b * (0.70 + 0.55 * flash[..., None]) + flash[..., None] * 0.05 * (1 - lum_b)
# neutralizar el marrón de la cortina donde pega el flash (el flash es blanco)
gris = b.mean(2, keepdims=True)
b = b * (1 - 0.35 * flash[..., None]) + gris * 0.35 * flash[..., None]

# 4. sombra dura del flash en la cortina (flash un poco arriba e izquierda del lente)
dx, dy = int(W * 0.03), int(H * 0.02)
sm = np.roll(np.roll(al[..., 0], dy, 0), dx, 1)
sm = np.asarray(Image.fromarray((sm * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
b = b * (1 - 0.75 * sm[..., None] * (0.4 + 0.6 * flash[..., None]))

# 5. la pareja: negros con el mismo tinte nocturno del set
p = np.asarray(pose).astype(np.float32) / 255
negro_set = np.percentile(b.reshape(-1, 3), 3, axis=0)
lp = p.mean(2, keepdims=True)
p = p + np.clip(0.18 - lp, 0, 0.18)[...] / 0.18 * (negro_set - p.min(axis=(0, 1))) * 0.5

# 6. luz de arriba del bombillo: filo blanco fino en cabezas y hombros
top = np.clip(al[..., 0] - np.roll(al[..., 0], 7, 0), 0, 1)
top = np.asarray(Image.fromarray((top * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(np.float32) / 255
top *= np.clip(1.25 - yy / (H * 0.55), 0, 1)           # solo la parte alta
p = p + top[..., None] * np.array([0.95, 0.96, 1.0]) * 0.28

# 7. filo violeta del lado de la calle (izquierda), solo en el borde, nunca en el pecho
izq = np.clip(al[..., 0] - np.roll(al[..., 0], 10, 1), 0, 1)
izq = np.asarray(Image.fromarray((izq * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
izq *= np.clip(1.4 - xx / (W * 0.5), 0, 1)
p = p + izq[..., None] * np.array([0.42, 0.16, 0.85]) * 0.45

o = p * al + b * (1 - al)
# 8. grano parejo en toda la foto (ISO 800) y viñeta suave
rng = np.random.default_rng(7)
g = rng.normal(0, 0.018, (H, W, 1)).astype(np.float32)
o = o + g * (0.6 + 0.4 * (1 - o.mean(2, keepdims=True)))
vig = 1 - 0.22 * np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) - 0.5, 0, 1)
o = o * vig[..., None]
Image.fromarray((np.clip(o, 0, 1) * 255).astype('uint8')).save(out_f, quality=92)
print('ok', out_f)
