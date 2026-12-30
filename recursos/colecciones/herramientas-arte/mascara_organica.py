"""Deshace en puntos el borde de la escena de un PNG DTF ya separado (sin recuadro).

Uso: python mascara_organica.py entrada.png salida.png cx cy rx ry [suave] [alto_letras] [tinta_marcador_hex] [rampa_cm]
- cx, cy, rx, ry: centro y radios de la elipse en fracción del arte; dentro de ella todo queda igual.
- suave: ancho del desvanecido (fracción del radio). alto_letras: fracción de arriba donde la tinta sólida grande
  (las letras) no se toca. tinta_marcador_hex: el marcador nunca se borra.
  rampa_cm (opcional): bajo alto_letras la escena aparece en esa distancia, para que el borde de arriba de la foto
  no quede como una fila recta de puntos o bloques debajo del título.
El borde se vuelve a tramar con la misma celda de 2 mm a 45°, así que el desvanecido son puntos, nunca alfa parcial.
"""
import sys
import numpy as np, cv2
from PIL import Image

ent, sal = sys.argv[1], sys.argv[2]
cx, cy, rx, ry = map(float, sys.argv[3:7])
suave = float(sys.argv[7]) if len(sys.argv) > 7 else 0.35
alto_letras = float(sys.argv[8]) if len(sys.argv) > 8 else 0.4
marc = sys.argv[9] if len(sys.argv) > 9 else None
rampa_cm = float(sys.argv[10]) if len(sys.argv) > 10 else 0   # la foto nace en puntos bajo las letras
im = np.asarray(Image.open(ent).convert('RGBA')).copy()
h, w = im.shape[:2]; PX = 300 / 25.4; celda = 2.0 * PX
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
r = np.sqrt(((xx / w - cx) / rx) ** 2 + ((yy / h - cy) / ry) ** 2)
rng = np.random.default_rng(3); esc = max(4, int(w / (3.5 * 10 * PX)))
r += cv2.resize(rng.standard_normal((int(esc * h / w) + 2, esc + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * 0.09
m = np.clip((1 - r) / suave, 0, 1); m = m * m * (3 - 2 * m)
if rampa_cm > 0:   # bajo el título la escena entra desde cero en rampa_cm: sin línea recta ni bloques pegados a la letra
    rv = np.clip((yy - alto_letras * h) / (rampa_cm * 10 * PX), 0, 1); m = m * (rv * rv * (3 - 2 * rv))
alpha = im[..., 3] > 0
prot = np.zeros_like(alpha)
if marc:
    c = np.array([int(marc[i:i + 2], 16) for i in (1, 3, 5)])
    prot |= alpha & (np.abs(im[..., :3].astype(int) - c).sum(-1) < 40)
solido = cv2.morphologyEx(alpha.astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(celda * 1.2),) * 2, np.uint8)) > 0
zona = np.zeros_like(alpha); zona[:int(alto_letras * h)] = True
prot |= zona & solido
cov = cv2.GaussianBlur((alpha & ~prot).astype(np.float32), (0, 0), celda * 0.5)
t = np.deg2rad(45); u = (xx * np.cos(t) + yy * np.sin(t)) / celda; v = (-xx * np.sin(t) + yy * np.cos(t)) / celda
T = np.clip(np.pi * (((u % 1) - 0.5) ** 2 + ((v % 1) - 0.5) ** 2), 0, 1)
fade = (m < 0.999) & ~prot
keep = alpha.copy(); keep[fade] = ((T < cov * m) & alpha)[fade]
out = im.copy(); out[~keep] = 0
k = (out[..., 3] > 0).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(k, 8)
out[np.isin(lab, np.where(st[1:, cv2.CC_STAT_AREA] < int((0.4 * PX) ** 2))[0] + 1)] = 0
Image.fromarray(out).save(sal, dpi=(300, 300))
print(sal, 'tinta', round((out[..., 3] > 0).mean() * 100, 1), '% (antes', round(alpha.mean() * 100, 1), '%)')
