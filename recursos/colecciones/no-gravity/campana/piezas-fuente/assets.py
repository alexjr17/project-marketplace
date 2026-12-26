"""Prepara los fondos y recortes de la campaña NO GRAVITY (cero IA: solo el set, el arte aprobado y fotos reales).

- Fondos del set recortados a cada formato (con la luna y la plataforma, o la pared limpia).
- Recortes de detalle del arte de la espalda sobre el panel noche #17132B, con las cajas en % de
  MANIFIESTO-PIEZAS.md. El arte se compone sobre el panel a resolución completa y después se escala
  (así no queda filo de los píxeles transparentes). La caja se encaja con 6 % de aire y el arte sigue
  hasta los bordes del panel, como una ventana sobre la tela.
Salida en img/. Se corre con:  python assets.py
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = 'D:/laragon/www/project-marketplace/'
IMG = os.path.join(HERE, 'img')
os.makedirs(IMG, exist_ok=True)

SET = ROOT + 'api/public/uploads/designs/no-gravity-collection-02-escenario-1798155120.jpg'
ARTE = ROOT + 'api/public/uploads/designs/no-gravity-collection-02-{n:02d}-{lado}-1798155120.png'
PANEL = (0x17, 0x13, 0x2B)

# Cajas del manifiesto (x0, y0, x1, y1 en % del PNG de la espalda)
BOX = {
    1: (14, 45, 85, 82), 2: (15, 0, 85, 62), 3: (5, 62, 95, 97), 4: (15, 8, 85, 58),
    5: (0, 30, 82, 85), 6: (5, 25, 60, 72), 7: (55, 0, 100, 45), 8: (35, 0, 97, 52),
    9: (15, 22, 62, 68), 10: (5, 0, 95, 52), 11: (70, 40, 100, 82), 12: (22, 0, 62, 60),
}
ALT = {3: (30, 0, 72, 58), 7: (0, 35, 90, 88), 10: (10, 45, 88, 82), 11: (0, 15, 42, 48)}

_cache = {}


def arte(n, lado='espalda'):
    k = (n, lado)
    if k not in _cache:
        _cache[k] = Image.open(ARTE.format(n=n, lado=lado)).convert('RGBA')
    return _cache[k]


def panel(n, box, W, H, out, region=None, air=0.06, lado='espalda', fade=None, circle=False):
    """Pinta en un lienzo W×H color noche la caja `box` (en %; None = todo el arte) del PNG,
    encajada en `region` (x0, y0, x1, y1 en px del lienzo; por defecto todo) con `air` de aire."""
    src = arte(n, lado)
    sw, sh = src.size
    if box is None:
        bx0, by0, bx1, by1 = src.getbbox()
    else:
        bx0, by0, bx1, by1 = box[0] * sw / 100, box[1] * sh / 100, box[2] * sw / 100, box[3] * sh / 100
    rx0, ry0, rx1, ry1 = region or (0, 0, W, H)
    rw, rh = rx1 - rx0, ry1 - ry0
    s = min(rw * (1 - 2 * air) / (bx1 - bx0), rh * (1 - 2 * air) / (by1 - by0))
    if circle:  # el arte completo cabe en el círculo inscrito: manda la diagonal de su caja
        s = min(rw, rh) * (1 - 2 * air) / ((bx1 - bx0) ** 2 + (by1 - by0) ** 2) ** 0.5
    # dónde cae el centro de la caja en el lienzo
    cx_src, cy_src = (bx0 + bx1) / 2, (by0 + by1) / 2
    cx_dst, cy_dst = (rx0 + rx1) / 2, (ry0 + ry1) / 2
    # zona del PNG que se ve en todo el lienzo
    sx0, sy0 = cx_src - cx_dst / s, cy_src - cy_dst / s
    sx1, sy1 = sx0 + W / s, sy0 + H / s
    cx0, cy0, cx1, cy1 = max(0, int(sx0)), max(0, int(sy0)), min(sw, int(sx1 + 1)), min(sh, int(sy1 + 1))
    crop = src.crop((cx0, cy0, cx1, cy1))
    base = Image.new('RGBA', crop.size, PANEL + (255,))
    base.alpha_composite(crop)
    base = base.convert('RGB')
    dw, dh = max(1, round((cx1 - cx0) * s)), max(1, round((cy1 - cy0) * s))
    base = base.resize((dw, dh), Image.LANCZOS)
    canvas = Image.new('RGB', (W, H), PANEL)
    canvas.paste(base, (round((cx0 - sx0) * s), round((cy0 - sy0) * s)))
    if fade:  # funde el arte con el panel desde y0 hasta y1 (para que el texto de abajo quede limpio)
        f0, f1 = fade
        mask = Image.new('L', (W, H), 0)
        for y in range(f0, H):
            t = min(1.0, (y - f0) / max(1, f1 - f0))
            mask.paste(round(255 * (t * t * (3 - 2 * t))), (0, y, W, y + 1))
        canvas.paste(Image.new('RGB', (W, H), PANEL), (0, 0), mask)
    canvas.save(os.path.join(IMG, out), quality=94)
    return out


def set_crop(x0, w, W, H, out, y0=0, h=None):
    im = Image.open(SET).convert('RGB')
    h = h or round(w * H / W)
    im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS).save(os.path.join(IMG, out), quality=92)


if __name__ == '__main__':
    # La luna (x 430–840) y la plataforma (x 700–1220) quedan centradas en x≈825.
    set_crop(213, 1224, 1080, 1350, 'set-4x5.jpg')            # con luna y plataforma
    set_crop(1440, 1224, 1080, 1350, 'set-4x5-pared.jpg')     # pared limpia
    set_crop(395, 861, 1080, 1920, 'set-9x16.jpg')
    set_crop(1600, 861, 1080, 1920, 'set-9x16-pared.jpg')
    set_crop(60, 1530, 1080, 1080, 'set-1x1.jpg')
    set_crop(1190, 1530, 1080, 1080, 'set-1x1-pared.jpg')

    # Teasers y cuenta regresiva
    panel(10, BOX[10], 928, 700, 'teaser1-tinto.jpg')
    panel(2, (15, 0, 85, 56), 928, 700, 'teaser2-hamaca.jpg')
    panel(2, (6, 0, 94, 80), 840, 840, 'teaser2-hamaca-916.jpg')
    panel(3, ALT[3], 840, 900, 'cuenta-cohete.jpg')
    # Carrusel por diseño, slide 3: detalle a sangre, con el texto abajo
    for n in range(1, 13):
        panel(n, BOX[n], 1080, 1350, f'{n:02d}-detalle.jpg', region=(76, 96, 1004, 1000), fade=(930, 1050))
    # Del boceto a la prenda (03 FROM HERE)
    panel(3, ALT[3], 928, 700, 'boceto-cohete.jpg')
    panel(3, None, 1080, 1350, 'boceto-arte-completo.jpg', region=(140, 110, 940, 1200), air=0.0)
    panel(3, None, 360, 360, 'boceto-escudo.jpg', air=0.12, lado='frente')
    # Acercamientos de la lámina aprobada (solo las fotos; la maqueta de la lámina no se usa)
    LAMS = ['01-let-it-float', '02-space-siesta', '03-from-here', '04-floating-town', '05-the-visitor', '06-long-distance',
            '07-golazo', '08-star-fisher', '09-ride-the-ring', '10-tinto', '11-made-it-work', '12-windows-down']
    for i, sl in enumerate(LAMS, 1):
        # las láminas de la versión anterior (en git) tienen las fotos de acercamiento en paneles rectos y fijos;
        # las fotos son las mismas que usan las láminas nuevas
        import subprocess, io
        raw = subprocess.run(['git', '-C', ROOT, 'show', f'db48368:recursos/colecciones/no-gravity/laminas-prenda/{sl}-prenda-4x5.jpg'],
                             capture_output=True, check=True).stdout
        lam = Image.open(io.BytesIO(raw)).convert('RGB')
        lam.crop((104, 104, 1386, 2182)).save(os.path.join(IMG, f'{i:02d}-lam-espalda.jpg'), quality=94)
        lam.crop((1454, 104, 2066, 824)).save(os.path.join(IMG, f'{i:02d}-lam-frente.jpg'), quality=94)
        lam.crop((1454, 883, 2066, 2182)).save(os.path.join(IMG, f'{i:02d}-lam-escudo.jpg'), quality=94)
    # Planetas: el detalle de cada diseño en un cuadrado (se muestra en círculo; más aire por las esquinas)
    # En el círculo, sin trozos de letras del título asomando por el borde (01, 06, 09)
    PBOX = {**BOX, 1: (14, 50, 85, 86), 6: (3, 31, 62, 79), 9: (12, 29, 64, 75)}
    for n in range(1, 13):
        panel(n, PBOX[n], 900, 900, f'{n:02d}-planeta.jpg', air=0.13)
        panel(n, None, 900, 900, f'{n:02d}-planeta-todo.jpg', air=0.07, circle=True)
    for n, b in ALT.items():
        panel(n, b, 900, 900, f'{n:02d}-planeta-alt.jpg', air=0.13)
    for n in range(1, 13):
        panel(n, None, 900, 900, f'{n:02d}-planeta-escudo.jpg', air=0.08, lado='frente', circle=True)
    panel(3, None, 720, 1000, 'boceto-arco.jpg', region=(0, 150, 720, 1000), air=0.07)
    print('listo:', sorted(os.listdir(IMG)))


def elementos(n, maxn=6):
    """Elementos sueltos del arte aprobado (planetas, estrellas, objetos que no tocan el resto), recortados
    tal cual del PNG (sin recolorear ni deformar), para que 'se escapen' de la camiseta en las piezas."""
    import cv2, numpy as np
    src = arte(n)
    a = np.asarray(src)[..., 3]
    H, W = a.shape
    k = max(3, W // 300)
    m = cv2.dilate((a > 0).astype('uint8'), np.ones((k, k), 'uint8'))
    num, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    tot = (a > 0).sum()
    cands = []
    for i in range(1, num):
        x, y, w, h, area = st[i]
        real = ((lab[y:y + h, x:x + w] == i) & (a[y:y + h, x:x + w] > 0)).sum()
        if not (tot * 0.0015 < real < tot * 0.06):
            continue
        if not (0.4 < w / h < 2.6) or min(w, h) < W * 0.03:
            continue
        cands.append((real, i, x, y, w, h))
    cands.sort(reverse=True)
    out = []
    for j, (real, i, x, y, w, h) in enumerate(cands[:maxn]):
        crop = src.crop((x, y, x + w, y + h))
        mask = Image.fromarray(((lab[y:y + h, x:x + w] == i) * 255).astype('uint8'))
        al = Image.fromarray(np.minimum(np.asarray(crop)[..., 3], np.asarray(mask)))
        crop.putalpha(al)
        crop.thumbnail((420, 420), Image.LANCZOS)
        name = f'{n:02d}-el-{j}.png'
        crop.save(os.path.join(IMG, name))
        out.append({'file': name, 'w': crop.width, 'h': crop.height, 'area': int(real)})
    return out


if __name__ == '__main__':
    import json as _j
    els = {n: elementos(n) for n in range(1, 13)}
    _j.dump(els, open(os.path.join(HERE, 'elementos.json'), 'w'), indent=1)
    print({n: len(v) for n, v in els.items()})
