"""Prepara para DTF una imagen v5 (espalda + pecho en una sola imagen 16:9 sobre negro).

1. Separa espalda y pecho por la franja negra vacia.
2. Escala cada uno a su medida a 300 ppp (espalda dentro de 30 x 40 cm, pecho 10 cm de ancho).
3. Separa las tintas de la coleccion: crema #F4F3EE, cobalto #3A62F0, lima #ACCF4D. El negro es tela (transparente).
4. Rehace el semitono: zonas casi solidas -> solidas; tonos medios -> puntos redondos a 20 lpi
   con punto y hueco minimos de 0,4 mm. Lima siempre solido.
5. Exporta PNG RGBA con alfa binario (sin semitransparencias) + vistas previas sobre negro y sobre gris.

Uso:
  python tools/dtf_v5.py <imagen> <salida_dir> [--espalda-cm 30x40] [--pecho-cm 10]
"""
import argparse
import os

import cv2
import numpy as np
from PIL import Image

DPI = 300
CREAM = np.array([0xF4, 0xF3, 0xEE], np.uint8)
COBALT = np.array([0x3A, 0x62, 0xF0], np.uint8)
LIME = np.array([0xAC, 0xCF, 0x4D], np.uint8)


def px(cm):
    return int(round(cm / 2.54 * DPI))


def split(img):
    """Devuelve (espalda, pecho) cortando por la columna vacia mas ancha del centro."""
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    used = (g > 40).sum(axis=0) > 2
    w = img.shape[1]
    best, run, start, bs = 0, 0, 0, 0
    for x in range(int(w * 0.35), int(w * 0.9)):
        if not used[x]:
            if run == 0:
                start = x
            run += 1
            if run > best:
                best, bs = run, start
        else:
            run = 0
    cut = bs + best // 2
    return img[:, :cut], img[:, cut:]


def trim(img, pad=4):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    ys, xs = np.where(g > 40)
    y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, img.shape[0])
    x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, img.shape[1])
    return img[y0:y1, x0:x1]


def screen(shape, cell_px, angle):
    """Umbral de punto redondo: area de un circulo centrado en la celda (0..1)."""
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle)
    u = (xx * np.cos(a) + yy * np.sin(a)) / cell_px
    v = (-xx * np.sin(a) + yy * np.cos(a)) / cell_px
    du = u - np.floor(u) - 0.5
    dv = v - np.floor(v) - 0.5
    r2 = du * du + dv * dv
    t = np.pi * r2  # fraccion de area del circulo con ese radio
    # mas alla del circulo inscrito los puntos se unen: rellena las esquinas al final
    return np.clip(t, 0, 1)


def halftone(cov, cell_px, angle, min_frac, solid_from):
    th = screen(cov.shape, cell_px, angle)
    out = cov > th
    out |= cov >= solid_from
    out &= cov >= min_frac
    return out


def clean(mask, min_px):
    """Quita motas y tapa huecos menores al minimo."""
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= min_px
    m = keep[lab]
    n, lab, st, _ = cv2.connectedComponentsWithStats((~m).astype(np.uint8), 4)
    fill = np.zeros(n, bool)
    fill[1:] = st[1:, cv2.CC_STAT_AREA] < min_px
    m |= fill[lab]
    return m


def process(part, target_w, target_h, name, out):
    part = trim(part)
    h, w = part.shape[:2]
    s = min(target_w / w, target_h / h) if target_h else target_w / w
    W, H = int(w * s), int(h * s)
    big = cv2.resize(part, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)

    cell = 1.27 / 25.4 * DPI          # 20 lpi
    dot_min = 0.4 / 25.4 * DPI        # 0,4 mm
    min_frac = np.pi * (dot_min / 2) ** 2 / cell ** 2
    min_px = int(np.pi * (dot_min / 2) ** 2)

    hsv = cv2.cvtColor(np.clip(big, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    hue, sat, val = hsv[..., 0] * 2, hsv[..., 1], hsv[..., 2]
    blue = (hue > 200) & (hue < 250) & (sat > 70)
    lime = (hue > 55) & (hue < 110) & (sat > 70) & (val > 90)
    neutral = ~blue & ~lime

    # cobertura suavizada (para que los puntos de la IA se lean como tono)
    k = max(3, int(cell * 0.9) | 1)
    lum = cv2.cvtColor(np.clip(big, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    cov_cream = np.clip((lum - 45) / (215 - 45), 0, 1) * neutral
    cov_blue = np.clip((val - 50) / (200 - 50), 0, 1) * blue
    # solidos (texto, contornos, luces): lo que sobrevive a una apertura de ~1 mm.
    # Los puntos de la IA son mas pequenos y desaparecen; se rehacen con la trama.
    ko = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(cell * 0.85), int(cell * 0.85)))
    kd = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

    big_area = int(cell * cell * 2.2)   # mas que dos puntos de trama juntos: texto o forma

    def solid(cov):
        raw = (cov > 0.5).astype(np.uint8)
        m = cv2.morphologyEx(raw, cv2.MORPH_OPEN, ko).astype(bool)
        n, lab, st, _ = cv2.connectedComponentsWithStats(raw, 8)
        keep = np.zeros(n, bool)
        keep[1:] = st[1:, cv2.CC_STAT_AREA] >= big_area
        m |= keep[lab]
        m8 = m.astype(np.uint8)
        return m, cv2.dilate(m8, kd).astype(bool)

    sharp_cream, near_cream = solid(cov_cream)
    sharp_blue, near_blue = solid(cov_blue)
    kb = max(3, int(cell * 1.6) | 1)
    cc = cv2.GaussianBlur(cov_cream * ~sharp_cream, (kb, kb), 0)
    cb = cv2.GaussianBlur(cov_blue * ~sharp_blue, (kb, kb), 0)
    # compensa el blur: el tono medio de la IA queda en ~50 %; se reescala suave
    cc = np.clip(cc * 1.25, 0, 1)
    cb = np.clip(cb * 1.25, 0, 1)

    m_cream = (halftone(cc, cell, 45, min_frac, 0.95) & ~near_cream) | sharp_cream
    m_blue = ((halftone(cb, cell, 15, min_frac, 0.95) & ~near_blue) | sharp_blue) & ~m_cream
    m_lime = cv2.morphologyEx(lime.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    m_cream &= ~m_lime
    m_blue &= ~m_lime
    m_cream, m_blue, m_lime = clean(m_cream, min_px), clean(m_blue, min_px), clean(m_lime, min_px)
    m_blue &= ~m_cream
    m_lime &= ~(m_cream | m_blue)

    rgba = np.zeros((H, W, 4), np.uint8)
    for m, c in ((m_cream, CREAM), (m_blue, COBALT), (m_lime, LIME)):
        rgba[m, :3] = c
        rgba[m, 3] = 255
    os.makedirs(out, exist_ok=True)
    Image.fromarray(rgba).save(os.path.join(out, f"{name}.png"), dpi=(DPI, DPI))
    for bgname, bg in (("negro", (0, 0, 0)), ("gris", (90, 90, 90))):
        prev = Image.new("RGB", (W, H), bg)
        prev.paste(Image.fromarray(rgba), (0, 0), Image.fromarray(rgba))
        prev.thumbnail((1400, 1400))
        prev.save(os.path.join(out, f"{name}-vista-{bgname}.png"))
    tinta = rgba[..., 3].mean() / 255
    print(f"{name}: {W}x{H}px = {W / DPI * 2.54:.1f} x {H / DPI * 2.54:.1f} cm, tinta {tinta:.0%}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("img")
    p.add_argument("out")
    p.add_argument("--espalda-cm", default="30x40")
    p.add_argument("--pecho-cm", type=float, default=10)
    p.add_argument("--pecho-alto-cm", type=float, default=12)
    a = p.parse_args()
    img = np.asarray(Image.open(a.img).convert("RGB"))
    back, chest = split(img)
    bw, bh = (float(x) for x in a.espalda_cm.split("x"))
    process(back, px(bw), px(bh), "espalda", a.out)
    process(chest, px(a.pecho_cm), px(a.pecho_alto_cm), "pecho", a.out)


if __name__ == "__main__":
    main()
