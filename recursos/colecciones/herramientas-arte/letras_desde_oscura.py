"""Clara: rehace las letras (y su sombra) tomando la forma de la mitad oscura de la hoja, donde la letra hueso/violeta
se separa limpia de la foto. Sirve cuando la noche de la foto, en la clara, es tan plana como la letra y se funde con ella.

Uso: python letras_desde_oscura.py hoja.jpg caja_oscura caja_clara png_clara alto_letras
     cajas como x0,y0,x1,y1 (del mismo tamaño); alto_letras = fracción de arriba donde están las letras.
"""
import sys
import numpy as np, cv2
from PIL import Image
PX = 300 / 25.4; celda = 2 * PX
hoja = Image.open(sys.argv[1]).convert('RGB')
co = tuple(map(int, sys.argv[2].split(','))); cc = tuple(map(int, sys.argv[3].split(',')))
png = sys.argv[4]; alto = float(sys.argv[5])
out = np.asarray(Image.open(png).convert('RGBA')).copy(); h, w = out.shape[:2]
osc = np.asarray(hoja.crop(co).resize((w, h), Image.LANCZOS)).astype(np.float32)
cla = np.asarray(hoja.crop(cc).resize((w, h), Image.LANCZOS)).astype(np.float32)
lab = cv2.cvtColor(osc.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
def cerca(hx, t):
    c = cv2.cvtColor(np.uint8([[[int(hx[i:i + 2], 16) for i in (1, 3, 5)]]]), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
    return np.sqrt(((lab - c) ** 2).sum(-1)) < t
g = cv2.cvtColor(osc.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32); r = int(celda * 0.6) | 1
std = np.sqrt(np.maximum(cv2.blur(g * g, (r, r)) - cv2.blur(g, (r, r)) ** 2, 0))
L = (cerca('#EEE8DC', 24) | cerca('#AA72FF', 32)) & (std < 16)
L[int(alto * h):] = False
L = cv2.morphologyEx(L.astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(celda * 1.2),) * 2, np.uint8))
L = cv2.morphologyEx(L, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
# tapa huecos chicos dentro de la letra (motas del papel)
inv = (1 - L).astype(np.uint8); n, lab2, st, _ = cv2.connectedComponentsWithStats(inv, 4)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] < (1.5 * celda) ** 2: L[lab2 == i] = 1
L = L > 0
ring = (cv2.dilate(L.astype(np.uint8), np.ones((int(celda * 1.5),) * 2, np.uint8)) > 0) & ~L
ring[int(alto * h):] = False
noche, medio = np.array([0x3B, 0x1A, 0x78]), np.array([0x7C, 0x4D, 0xDB])
col = np.where((((cla - noche) ** 2).sum(-1) < ((cla - medio) ** 2).sum(-1))[..., None], noche, medio)
zona = np.zeros((h, w), bool); zona[:int(alto * h)] = True
# lo que había de letra en la zona (forma de la clara) se quita y se pone la forma buena
viejo = zona & (out[..., 3] > 0) & (cv2.morphologyEx((out[..., 3] > 0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(celda * 1.2),) * 2, np.uint8)) > 0)
out[viejo & ~L] = 0
out[ring] = 0
out[L, :3] = col[L]; out[L, 3] = 255
Image.fromarray(out).save(png, dpi=(300, 300))
print(png, 'tinta', round((out[..., 3] > 0).mean() * 100, 1))
