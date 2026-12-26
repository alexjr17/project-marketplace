"""Estampa el arte aprobado sobre una foto con la camiseta lisa: ajusta la perspectiva y le pone la sombra y el grano de la tela.

Dos modos de uso:
  Caja recta (prenda de frente a la cámara):
    python -I estampar.py foto arte salida caja CX TOP ANCHO ALTO [--k 2]
      CX, TOP: centro horizontal y borde superior del área de impresión, en px de la foto original.
      ANCHO, ALTO: el área máxima en px (cm × px_por_cm). El arte se escala para caber y se centra arriba.
  Cuatro esquinas (pose en tres cuartos, torso girado o inclinado):
    python -I estampar.py foto arte salida quad x1 y1 x2 y2 x3 y3 x4 y4 [--k 2]
      Son las esquinas del ARTE ya escalado (sup-izq, sup-der, inf-der, inf-izq) en px de la foto original.
      Para calcularlas, ubica la caja recta y luego desplaza las esquinas según el giro del torso.

Opciones:
  --k        escala de salida (por defecto 2 si la foto es de 1K; usa 1 si ya es 2K).
  --pliegues fuerza del desplazamiento por los pliegues de la tela, en px (por defecto 2.5).

El arte NUNCA se redibuja: se usa el PNG aprobado (frontImage/backImage de design_collection_pieces).
"""
import argparse
import cv2
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('foto'); ap.add_argument('arte'); ap.add_argument('salida')
ap.add_argument('modo', choices=['caja', 'quad'])
ap.add_argument('vals', nargs='+', type=float)
ap.add_argument('--k', type=float, default=None)
ap.add_argument('--pliegues', type=float, default=2.5)
ap.add_argument('--nitidez', type=float, default=None,
                help='desenfoque del arte en px de salida para igualar la foto (por defecto 0.9*k si se amplía, 0.5 si no)')
ap.add_argument('--tinta', type=float, default=0.86, help='brillo de la tinta sobre la tela (1 = tal cual el archivo)')
a = ap.parse_args()

img = cv2.imread(a.foto)
k = a.k if a.k else (2.0 if max(img.shape[:2]) < 1500 else 1.0)
if k != 1:
    img = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
H, W = img.shape[:2]
base = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0

art = Image.open(a.arte).convert('RGBA')
art = art.crop(art.getbbox())
art = np.asarray(art).astype(np.float32) / 255.0
ah, aw = art.shape[:2]

if a.modo == 'caja':
    cx, top, bw, bh = (v * k for v in a.vals[:4])
    s = min(bw / aw, bh / ah)
    tw, th = aw * s, ah * s
    x0, y0 = cx - tw / 2, top
    dst = np.float32([[x0, y0], [x0 + tw, y0], [x0 + tw, y0 + th], [x0, y0 + th]])
else:
    v = [x * k for x in a.vals[:8]]
    dst = np.float32([[v[0], v[1]], [v[2], v[3]], [v[4], v[5]], [v[6], v[7]]])

src = np.float32([[0, 0], [aw, 0], [aw, ah], [0, ah]])
M = cv2.getPerspectiveTransform(src, dst)
# premultiplicado para que los bordes no se oscurezcan al reescalar
pm = art.copy(); pm[..., :3] *= pm[..., 3:4]
warped = cv2.warpPerspective(pm, M, (W, H), flags=cv2.INTER_AREA if np.linalg.det(M[:2, :2]) < 1 else cv2.INTER_CUBIC,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=0)

# pliegues: desplaza el arte siguiendo el relieve de la tela
gray = cv2.cvtColor((base * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
relief = cv2.GaussianBlur(gray, (0, 0), 6 * k)
gx = cv2.Sobel(relief, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(relief, cv2.CV_32F, 0, 1, ksize=5)
mag = np.percentile(np.abs(np.concatenate([gx.ravel(), gy.ravel()])), 99) or 1
dx, dy = gx / mag * a.pliegues * k, gy / mag * a.pliegues * k
mx, my = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
warped = cv2.remap(warped, mx + dx, my + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
# la misma nitidez que la foto: si la foto se amplió, el arte no puede quedar más nítido que la tela
sigma = a.nitidez if a.nitidez is not None else (0.9 * k if k > 1 else 0.5)
warped = cv2.GaussianBlur(warped, (0, 0), sigma)

alpha = np.clip(warped[..., 3:4], 0, 1)
rgb = np.where(alpha > 1e-4, warped[..., :3] / np.maximum(alpha, 1e-4), 0)

# sombra de la tela: luz local de la camiseta, normalizada en la zona del arte
mask = alpha[..., 0] > 0.05
lum = cv2.GaussianBlur(gray, (0, 0), 3 * k)
ref = float(np.median(lum[mask])) if mask.any() else 1.0
shade = np.clip(lum / max(ref, 1e-3), 0.5, 1.4)
shade = 1 + (shade - 1) * 0.85
# grano y trama del algodón: la tinta DTF copia la textura de la tela de abajo
grain = (cv2.GaussianBlur(gray, (0, 0), 0.6 * k) - cv2.GaussianBlur(gray, (0, 0), 3 * k)) / 255.0
# luz de la escena: la tinta no puede brillar más que lo que la luz deja (se aplana un poco el blanco)
luma = rgb @ np.float32([0.299, 0.587, 0.114])
rgb = rgb * 0.92 + luma[..., None] * 0.08
rgb = np.clip(rgb * shade[..., None] * a.tinta + grain[..., None] * 1.6, 0, 1)
# ruido fino de la foto, para que la tinta no se vea más limpia que la tela
rng = np.random.default_rng(7)
rgb = np.clip(rgb + rng.normal(0, 0.012, rgb.shape[:2])[..., None], 0, 1)
alpha = alpha * 0.95

out = rgb * alpha + base * (1 - alpha)
Image.fromarray((out * 255).astype(np.uint8)).save(a.salida, quality=93)
print('listo', a.salida, 'esquinas', dst.round().astype(int).tolist(), 'escala', k)
