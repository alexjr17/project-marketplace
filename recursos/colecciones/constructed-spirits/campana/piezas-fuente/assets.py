"""Recursos intermedios de la campaña CONSTRUCTED SPIRITS (0 créditos, todo local).

- Recortes de las fotos con modelo (cuadrado y 4:5) a partir de la cabeza detectada.
- Arte aprobado sobre tela negra real (textura sacada de la lámina) para detalles.
- Fondos de papel del set (sceneImage) en 4:5, 9:16 y 16:9.
Salida: piezas-fuente/img/
"""
import os, json
import numpy as np
from PIL import Image, ImageFilter

BASE = 'D:/laragon/www/project-marketplace'
DATA = BASE + '/api/database/seeders/data/toclex/colecciones/constructed-spirits/'
ART = BASE + '/api/public/uploads/designs/constructed-spirits-collection-01-%02d-%s-1798155117.png'
SCENE = BASE + '/api/public/uploads/designs/constructed-spirits-collection-01-escenario-1798155117.jpg'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'img')
os.makedirs(OUT, exist_ok=True)


def save(im, name, q=92):
    p = os.path.join(OUT, name)
    im.convert('RGB').save(p, quality=q)
    return p


# ---------------------------------------------------------------- tela
_patch = None


def fabric(w, h, seed=0):
    global _patch
    if _patch is None:
        _patch = np.asarray(Image.open(DATA + '08-prenda.jpg').convert('RGB').crop((1460, 885, 2060, 1320))).astype(float)
    p = _patch
    pim = Image.fromarray(p.astype('uint8'))
    low = np.asarray(pim.filter(ImageFilter.GaussianBlur(12))).astype(float)
    hf = p - low  # textura fina del tejido
    hfim = Image.fromarray(np.clip(hf + 128, 0, 255).astype('uint8')).resize((int(600 * 1.4), int(435 * 1.4)), Image.BICUBIC)
    hfa = np.asarray(hfim).astype(float) - 128
    th, tw = hfa.shape[:2]
    rows = []
    for ty in range(0, h + th, th):
        row = []
        for tx in range(0, w + tw, tw):
            t = hfa
            if (tx // tw) % 2:
                t = t[:, ::-1]
            if (ty // th) % 2:
                t = t[::-1]
            row.append(t)
        rows.append(np.concatenate(row, 1))
    tex = np.concatenate(rows, 0)[:h, :w]
    # variación grande de luz muy suave (la del parche, estirada)
    lowbig = np.asarray(Image.fromarray(low.astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float)
    lowbig = (lowbig - lowbig.mean()) * 0.5
    base = np.array([33.0, 32.0, 34.0])
    out = base + lowbig + tex * 0.9
    return Image.fromarray(np.clip(out, 0, 255).astype('uint8'))


def art_img(i, side='espalda', cut=True):
    im = Image.open(ART % (i, side)).convert('RGBA')
    if cut and side == 'espalda':
        a = np.asarray(im)[..., 3]
        rows = (a > 20).sum(1)
        H = len(rows)
        empty = rows < 3
        best = None
        y = int(H * 0.5)
        while y < H:
            if empty[y]:
                s = y
                while y < H and empty[y]:
                    y += 1
                if best is None or (y - s) > best[1] - best[0]:
                    best = (s, y)
            y += 1
        if best and best[1] - best[0] > H * 0.012:
            im = im.crop((0, 0, im.width, best[0]))
    bb = im.getbbox()
    return im.crop(bb)


def on_fabric(art, w, h, scale, cx, cy, fx=None, fy=None):
    """Pone el arte sobre tela. scale: ancho del arte en px finales.
    (cx, cy): punto del arte (0-1) que cae en (fx, fy) del cuadro (px)."""
    fx = w / 2 if fx is None else fx
    fy = h / 2 if fy is None else fy
    s = scale / art.width
    aw, ah = int(art.width * s), int(art.height * s)
    a = art.resize((aw, ah), Image.LANCZOS)
    ox = int(fx - cx * aw)
    oy = int(fy - cy * ah)
    fab = fabric(w, h)
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    layer.paste(a, (ox, oy), a)
    la = np.asarray(layer).astype(float)
    fb = np.asarray(fab).astype(float)
    hf = fb - np.asarray(fab.filter(ImageFilter.GaussianBlur(6))).astype(float)
    rgb = la[..., :3] * 0.93 * (1 + hf / 90.0)[..., :]  # la tinta toma la textura
    al = la[..., 3:4] / 255.0
    out = fb * (1 - al) + np.clip(rgb, 0, 255) * al
    im = Image.fromarray(np.clip(out, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.45))
    return im


# ---------------------------------------------------------------- fotos
def photo(i, side):
    return Image.open(DATA + '%02d-modelo-%s.jpg' % (i, side)).convert('RGB')


def head_top(im):
    a = np.asarray(im).astype(int)
    H, W = a.shape[:2]
    band = a[:, int(W * 0.08):int(W * 0.92)]
    dark = (band.max(-1) < 60)
    frac = dark.mean(1)
    for y in range(int(H * 0.02), H):
        if frac[y] > 0.012 and frac[y:y + 10].min() > 0.008:
            return y
    return 0


def crop_aspect(im, aspect, pad=0.035, top=None):
    """Recorte de todo el ancho con proporción aspect (ancho/alto) empezando sobre la cabeza."""
    W, H = im.size
    ch = int(round(W / aspect))
    if ch > H:
        cw = int(H * aspect)
        x0 = (W - cw) // 2
        return im.crop((x0, 0, x0 + cw, H))
    ht = head_top(im) if top is None else top
    y0 = max(0, int(ht - pad * H))
    y0 = min(y0, H - ch)
    return im.crop((0, y0, W, y0 + ch))


def fit(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


# ---------------------------------------------------------------- set
def scene():
    return Image.open(SCENE).convert('RGB')


def paper(w, h):
    """Papel del set sin objetos (zona alta del fondo), ampliado."""
    sc = scene()
    region = sc.crop((420, 20, 1620, 880))  # papel limpio
    rw, rh = region.size
    asp = w / h
    if rw / rh > asp:
        cw = int(rh * asp)
        region = region.crop(((rw - cw) // 2, 0, (rw - cw) // 2 + cw, rh))
    else:
        chh = int(rw / asp)
        region = region.crop((0, 0, rw, chh))
    return region.resize((w, h), Image.LANCZOS)


def set_with_blocks(w, h):
    """El set con los bloques de yeso, encuadre según proporción."""
    sc = scene()
    W, H = sc.size
    asp = w / h
    if asp >= W / H:
        return sc.resize((w, h), Image.LANCZOS)
    cw = int(H * asp)
    # centrado en los bloques (x ~ 1880 del original)
    cx = 1880
    x0 = int(min(max(cx - cw * 0.55, 0), W - cw))
    return sc.crop((x0, 0, x0 + cw, H)).resize((w, h), Image.LANCZOS)


def extras():
    pass


if __name__ == '__main__':
    meta = {}
    # papeles y sets
    save(paper(1080, 1350), 'paper-4x5.jpg')
    save(paper(1080, 1920), 'paper-9x16.jpg')
    save(paper(1080, 1080), 'paper-1x1.jpg')
    save(set_with_blocks(1080, 1350), 'set-4x5.jpg')
    save(set_with_blocks(1080, 1920), 'set-9x16.jpg')
    save(set_with_blocks(2560, 1440), 'set-16x9.jpg')
    for i in range(1, 13):
        for side in ('espalda', 'frente'):
            im = photo(i, side)
            ht = head_top(im)
            meta['%02d-%s' % (i, side)] = ht
            save(fit(im, 1080, 1350), '%02d-%s-4x5.jpg' % (i, side))
            save(fit(im, 880, 1100), '%02d-%s-win916.jpg' % (i, side))
            save(fit(crop_aspect(im, 920 / 880), 920, 880), '%02d-%s-win.jpg' % (i, side))
            save(fit(crop_aspect(im, 1.0, pad=0.04), 1080, 1080), '%02d-%s-1x1.jpg' % (i, side))
        # detalle: arte de la espalda sobre tela
        art = art_img(i)
        bw, bh = 900, 960
        sc = min(bw / art.width, bh / art.height)
        meta['%02d-art' % i] = [art.width, art.height]
        save(on_fabric(art, 1080, 1350, art.width * sc, 0.5, 0.5, 540, 80 + bh / 2), '%02d-detalle.jpg' % i)
        # lámina
        lam = Image.open(DATA + '%02d-prenda.jpg' % i).convert('RGB')
        save(fit(lam, 1080, 1350), '%02d-lamina-4x5.jpg' % i)
        save(lam.crop((100, 100, 1385, 2194)), '%02d-lam-espalda.jpg' % i)
        save(lam.crop((1447, 100, 2056, 816)), '%02d-lam-frente.jpg' % i)
    json.dump(meta, open(os.path.join(HERE, 'meta.json'), 'w'), indent=1)
    print(meta)
