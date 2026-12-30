"""Silueta de la camiseta con borde suave: alisa el contorno (sin escalones ni puntos sueltos), deja una
sola pieza sin huecos y un borde antialias de ~1,5 px un poco por fuera del filo; el pintor de la app mezcla ese borde con el fondo.
Uso: python -I silueta_suave.py <foto.jpg> <silueta.png> <salida.png>"""
import sys, cv2, numpy as np
from PIL import Image

def box(x, r):
    return cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1), borderType=cv2.BORDER_REFLECT)

def _guided(I, p, r, eps):
    mI, mp = box(I, r), box(p, r)
    a = (box(I * p, r) - mI * mp) / (box(I * I, r) - mI * mI + eps)
    b = mp - a * mI
    return box(a, r) * I + box(b, r)

def run(img_p, mask_p, out_p):
    im = Image.open(img_p).convert('RGB')
    rgba = np.asarray(Image.open(mask_p).convert('RGBA')).copy()
    if im.size != (rgba.shape[1], rgba.shape[0]):
        im = im.resize((rgba.shape[1], rgba.shape[0]), Image.LANCZOS)
    I = np.asarray(im.convert('L')).astype(np.float32) / 255
    m = (rgba[..., 3] > 127).astype(np.uint8)
    # Huecos y puntos sueltos fuera: solo la pieza más grande, sin agujeros.
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == keep).astype(np.uint8)
    inv = (1 - m).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] < 400:
            m[lab == k] = 1
    # Contorno liso (sin escalones) y un poco por fuera del filo para cubrir el canto claro de la tela;
    # borde antialias de ~1,5 px. El pintor mezcla ese borde con el fondo del set, no con la tela blanca.
    sg = 2.2
    sm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), sg)
    slope = 1 / (np.sqrt(2 * np.pi) * sg)
    a = np.clip((sm - (0.5 - slope)) / (slope * 1.5) + 0.5, 0, 1)
    rgba[..., 3] = np.round(a * 255).astype(np.uint8)
    Image.fromarray(rgba).save(out_p)
    return int((a == 1).sum()), int(((a > 0) & (a < 1)).sum())

if __name__ == "__main__":
    print(run(*sys.argv[1:4]))
