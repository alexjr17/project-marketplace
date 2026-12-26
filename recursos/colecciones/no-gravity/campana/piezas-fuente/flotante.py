"""La camiseta recortada de su foto (sin marco): se queda solo la prenda negra con su estampado, como si
flotara sola. Máscara por la tela oscura + el estampado (huecos rellenos); se quita la cabeza por encima del cuello.
Es una propuesta (v5b), no entra en el lote."""
import os, sys
import cv2, numpy as np
from PIL import Image, ImageFilter
from assets import IMG


def recorte(n):
    im = Image.open(os.path.join(IMG, f'{n:02d}-lam-espalda.jpg')).convert('RGB')
    A = np.asarray(im).astype(int)
    hsv = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2HSV)
    m = ((A.max(-1) < 70) & (hsv[..., 1] < 90)).astype('uint8')  # tela negra (el jean y la piel tienen color)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), 'uint8'))
    num, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype('uint8')
    h, w = m.shape
    ff = (1 - m).copy(); mask = np.zeros((h + 2, w + 2), 'uint8')
    border = [(x, 0) for x in range(0, w, 7)] + [(x, h - 1) for x in range(0, w, 7)] + \
             [(0, y) for y in range(0, h, 7)] + [(w - 1, y) for y in range(0, h, 7)]
    for sx, sy in border:   # todo lo que toca el borde es fondo (así no se rellena el jean)
        if ff[sy, sx] == 1:
            cv2.floodFill(ff, mask, (sx, sy), 2)
    m = np.where(ff == 1, 1, m).astype('uint8')
    widths = m.sum(1); mx = widths.max()
    top = next(y for y in range(h) if widths[y] > 0.55 * mx)
    m[:max(0, top - int(h * 0.02))] = 0
    num, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype('uint8')
    # cortar bajo el ruedo: desde abajo, filas cuyo ancho de tela cae bajo el 45 % del máximo
    widths = m.sum(1); mx = widths.max()
    rows = [y for y in range(h) if widths[y] > 0.45 * mx]
    m[rows[-1] + 1:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((15, 15), 'uint8'))
    al = Image.fromarray(m * 255).filter(ImageFilter.GaussianBlur(1.2))
    out = im.copy(); out.putalpha(al)
    out = out.crop(al.getbbox())
    f = f'{n:02d}-camiseta-flota.png'
    out.save(os.path.join(IMG, f))
    return f, out.size


if __name__ == '__main__':
    for n in [int(x) for x in sys.argv[1:]] or range(1, 13):
        print(n, recorte(n))
