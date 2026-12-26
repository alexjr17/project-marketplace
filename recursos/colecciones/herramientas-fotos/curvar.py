"""Curva el arte como si envolviera una espalda (cilindro vertical), para torsos girados o camisetas holgadas.

  python -I curvar.py arte.png salida.png --alfa 0.85 --giro 0

  --alfa  medio ángulo que abarca el arte sobre el cuerpo, en radianes (0 = plano, 0.6 suave, 0.9 envuelve).
  --giro  rota el cilindro (radianes): negativo = el lado izquierdo de la foto se aleja, positivo = el derecho.
  Imprime el ancho proyectado relativo al original: úsalo para la caja en estampar.py (quad con las esquinas).
"""
import argparse
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('arte'); ap.add_argument('salida')
ap.add_argument('--alfa', type=float, default=0.85)
ap.add_argument('--giro', type=float, default=0.0)
a = ap.parse_args()

im = np.asarray(Image.open(a.arte).convert('RGBA')).astype(np.float32)
h, w = im.shape[:2]
half = w / 2
R = half / a.alfa
t0, t1 = -a.alfa + a.giro, a.alfa + a.giro           # ángulos de los bordes del arte
x0, x1 = R * np.sin(t0), R * np.sin(t1)              # bordes proyectados
wp = int(round(x1 - x0))
xs = x0 + np.arange(wp) + 0.5
theta = np.arcsin(np.clip(xs / R, -1, 1))
u = (theta - t0) / (t1 - t0) * w - 0.5               # columna del arte original
u = np.clip(u, 0, w - 1)
i0 = np.floor(u).astype(int); i1 = np.minimum(i0 + 1, w - 1); f = (u - i0)[None, :, None]
# premultiplicado para no dejar bordes oscuros
pm = im.copy(); pm[..., :3] *= pm[..., 3:4] / 255
out = pm[:, i0] * (1 - f) + pm[:, i1] * f
al = out[..., 3:4]
out[..., :3] = np.where(al > 0, out[..., :3] * 255 / np.maximum(al, 1e-3), 0)
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA').save(a.salida)
print('listo', a.salida, 'ancho_rel', round(wp / w, 4), 'tam', wp, h)
