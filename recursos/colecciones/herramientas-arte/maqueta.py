"""Maqueta rápida: pone el arte de una pieza sobre una camiseta de un tablero generado (borra el estampado viejo con inpaint).
Solo para mirar; las fotos y mockups de venta los hace el fotógrafo (herramientas-fotos/).
Uso: python maqueta.py pieza tablero.jpg   (las coordenadas de la camiseta se ajustan abajo)"""
import sys, numpy as np, cv2
from PIL import Image, ImageChops
pieza = sys.argv[1] if len(sys.argv) > 1 else 'los-de-siempre'
tab = cv2.imread(sys.argv[2] if len(sys.argv) > 2 else '../coleccion-03-oversize/pruebas/17-siete-nano-banana-3.jpg')
x0, y0, x1, y1 = 1240, 150, 1860, 820
t = tab[y0:y1, x0:x1].copy()
o = lambda x, y: (x - x0, y - y0)
mx = t.max(axis=2).astype(int); sat = mx - t.min(axis=2)
viejo = ((mx > 55) | (sat > 18)).astype(np.uint8)
zona = np.zeros_like(viejo)
cv2.rectangle(zona, o(1380, 245), o(1715, 695), 1, -1)   # espalda
cv2.rectangle(zona, o(1595, 720), o(1740, 805), 1, -1)   # frase del frente
masc = cv2.dilate(viejo * zona, np.ones((7, 7), np.uint8))
t = cv2.inpaint(t, masc * 255, 9, cv2.INPAINT_TELEA)
base = Image.fromarray(cv2.cvtColor(t, cv2.COLOR_BGR2RGB))
# camiseta de frente: lo que no es tela clara de fondo y está abajo a la derecha
fx, fy = o(1550, 528)
def poner(arte, x, y, ancho, tapar_frente=False):
    arte = arte.copy(); arte.thumbnail((ancho, 10000), Image.LANCZOS)
    reg = base.crop((x, y, x + arte.width, y + arte.height))
    mezcla = ImageChops.lighter(reg, arte)
    m = Image.new('L', arte.size, 255)
    if tapar_frente:
        r = np.asarray(t[y:y + arte.height, x:x + arte.width])
        # en la zona de la camiseta de frente, no se estampa la espalda
        mm = np.full(r.shape[:2], 255, np.uint8)
        mm[max(0, fy - y):, max(0, fx - x):] = 0
        m = Image.fromarray(mm)
    base.paste(mezcla, (x, y), m)
poner(Image.open(f'{pieza}-oscura.png'), *o(1392, 258), 312, True)
poner(Image.open(f'{pieza}-frente-oscura.png'), *o(1603, 730), 125)
base = base.resize((base.width * 2, base.height * 2), Image.LANCZOS)
base.save(f'{pieza}-maqueta.png')
