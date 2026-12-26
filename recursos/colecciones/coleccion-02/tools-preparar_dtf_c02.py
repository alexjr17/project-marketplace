"""Prepara para DTF las imágenes de NO GRAVITY (Colección 02) generadas en ElevenLabs.

Cada imagen 16:9 trae la espalda a la izquierda y el pecho a la derecha sobre negro. Para cada una:
 1. Separa espalda y pecho por la franja negra vacía entre los dos.
 2. Quita el fondo: el negro pasa a transparente (la tela negra hace ese papel).
 3. Semitono: lo que queda a medio camino entre el diseño y el negro (brillos, bordes suaves, sombras
    oscuras) se convierte en puntos de trama a 45°, porque el DTF no imprime transparencias a medias.
    Los bordes finos (antialias) se cortan limpios, sin trama.
 4. Quita el filo oscuro del contorno (mezcla con el fondo negro).
 5. Limpia motas y huecos por debajo del mínimo imprimible.
 6. Lleva cada parte a su tamaño real a 300 ppp: espalda dentro de 30 x 40 cm, pecho dentro de 10 x 12 cm.
 7. Exporta PNG RGBA (alfa binario) y una vista sobre tela negra para revisar.

Uso: python tools-preparar_dtf_c02.py <carpeta de imágenes> <carpeta de salida> [--sin-trama]
"""
import glob
import os
import sys

import cv2
import numpy as np
from PIL import Image

PPI = 300
CM = PPI / 2.54
BACK_MAX = (30 * CM, 40 * CM)
CHEST_MAX = (10 * CM, 12 * CM)
CELL_MM = 1.27          # trama de 20 lpi
MIN_MM = 0.45           # punto y hueco mínimos
ALPHA_LO, ALPHA_HI = 22, 70   # brillo (máx. de canales) que pasa de negro a tinta

# Orden de las imágenes en la carpeta (por hora de generación) -> pieza.
PIECES = {
    1: "05-the-visitor", 2: "10-tinto", 3: "01-let-it-float", 4: "02-space-siesta",
    5: "03-from-here", 6: "04-floating-town", 7: "06-long-distance", 8: "08-star-fisher",
    9: "07-golazo", 10: "09-ride-the-ring", 11: "11-made-it-work", 12: "12-windows-down",
}


def split(img):
    v = img.max(axis=2)
    cols = (v > 40).sum(axis=0)
    w = img.shape[1]
    lo, hi = int(w * 0.45), int(w * 0.85)
    best, start = (0, 0, 0), None
    for x in range(lo, hi):
        if cols[x] <= 2:
            start = x if start is None else start
            if x - start > best[0]:
                best = (x - start, start, x)
        else:
            start = None
    gap = (best[1] + best[2]) // 2
    return img[:, :gap], img[:, gap:]


def crop(part, pad=8):
    v = part.max(axis=2)
    ys, xs = np.where(v > 40)
    y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, part.shape[0])
    x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, part.shape[1])
    return part[y0:y1, x0:x1]


def fit(part, box):
    h, w = part.shape[:2]
    s = min(box[0] / w, box[1] / h)
    size = (int(round(w * s)), int(round(h * s)))
    return cv2.resize(part, size, interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)


def screen(shape, cell):
    """Umbral de trama de puntos redondos a 45°."""
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    u = (xx + yy) / np.sqrt(2) * (2 * np.pi / cell)
    v = (xx - yy) / np.sqrt(2) * (2 * np.pi / cell)
    return ((np.cos(u) + np.cos(v)) / 4 + 0.5).astype(np.float32)


def clean(mask, min_px):
    area = int(np.pi * (min_px / 2) ** 2)
    out = mask.copy()
    for target in (1, 0):  # primero motas de tinta, luego huecos
        m = (out == target).astype(np.uint8)
        n, lab, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        small = np.where(stats[:, cv2.CC_STAT_AREA] < area)[0]
        small = small[small != 0]
        if len(small):
            out[np.isin(lab, small)] = 1 - target
    return out


def prepare(part, box, halftone=True):
    part = fit(crop(part), box).astype(np.float32)
    v = part.max(axis=2)
    a = np.clip((v - ALPHA_LO) / (ALPHA_HI - ALPHA_LO), 0, 1)
    cell = CELL_MM / 25.4 * PPI
    mid = ((a > 0.08) & (a < 0.92)).astype(np.float32)
    k = int(cell * 2) | 1
    soft = cv2.blur(mid, (k, k)) > 0.45  # zonas anchas de tono medio (no un borde fino)
    hard = a >= 0.5
    if halftone:
        dots = a > screen(a.shape, cell)
        mask = np.where(soft, dots, hard)
    else:
        mask = hard
    min_px = MIN_MM / 25.4 * PPI
    mask = clean(mask.astype(np.uint8), min_px)
    # Color sin el oscurecimiento del fondo negro (des-premultiplicar), y tinta llena donde hay punto.
    safe = np.maximum(a, 0.35)[..., None]
    rgb = np.clip(part / safe, 0, 255)
    rgb = np.where((a >= 0.92)[..., None], part, rgb)
    out = defringe(np.dstack([rgb, mask * 255]).astype(np.uint8))
    out = defringe_clean(out, min_px)
    return out, float(soft.mean())


def defringe(rgba, band=6):
    """Quita el filo oscuro que deja el fondo negro en el contorno: lo que es casi todo fondo pasa a
    transparente y el resto del filo toma el color lleno más cercano (si no, se ve una línea negra
    alrededor del diseño en prendas que no son negras y en los mockups)."""
    m = rgba[..., 3] > 0
    rgb = rgba[..., :3].astype(np.float32)
    v = rgb.max(2)
    k = np.ones((11, 11), np.uint8)
    for _ in range(3):
        d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)
        loc = cv2.dilate(np.where(m, v, 0).astype(np.float32), k)
        dark = m & (d <= band) & (v < 0.8 * loc)
        m = m & ~(dark & (v / np.maximum(loc, 1) < 0.5))
    d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)
    loc = cv2.dilate(np.where(m, v, 0).astype(np.float32), k)
    dark = m & (d <= band) & (v < 0.8 * loc)
    good = (m & ~dark).astype(np.uint8)
    _, lab = cv2.distanceTransformWithLabels(1 - good, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.nonzero(good)
    lut = np.zeros((lab.max() + 1, 3), np.float32)
    lut[lab[ys, xs]] = rgb[ys, xs]
    out_rgb = np.where(dark[..., None], lut[lab], rgb)
    out = np.dstack([out_rgb, m * 255]).astype(np.uint8)
    out[~m] = 0
    return out


def defringe_clean(rgba, min_px):
    m = clean((rgba[..., 3] > 0).astype(np.uint8), min_px).astype(bool)
    rgba = rgba.copy()
    rgba[~m] = 0
    return rgba


def preview(rgba, path, bg=(17, 17, 17)):
    im = Image.fromarray(rgba, "RGBA")
    base = Image.new("RGBA", im.size, bg + (255,))
    base.alpha_composite(im)
    base.convert("RGB").thumbnail((1200, 1200))
    small = base.convert("RGB")
    small.thumbnail((1200, 1200))
    small.save(path, quality=88)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    halftone = "--sin-trama" not in sys.argv
    os.makedirs(os.path.join(dst, "vista"), exist_ok=True)
    files = sorted(glob.glob(os.path.join(src, "*.jpg")) + glob.glob(os.path.join(src, "*.png")))
    for i, f in enumerate(files, 1):
        slug = PIECES[i]
        img = np.array(Image.open(f).convert("RGB"))
        back, chest = split(img)
        for name, part, box in (("espalda", back, BACK_MAX), ("pecho", chest, CHEST_MAX)):
            rgba, soft = prepare(part, box, halftone)
            out = os.path.join(dst, f"{slug}-{name}.png")
            Image.fromarray(rgba, "RGBA").save(out, dpi=(PPI, PPI), optimize=True)
            preview(rgba, os.path.join(dst, "vista", f"{slug}-{name}.jpg"))
            w, h = rgba.shape[1] / CM, rgba.shape[0] / CM
            print(f"{slug}-{name}: {rgba.shape[1]}x{rgba.shape[0]} px = {w:.1f} x {h:.1f} cm · trama en {soft*100:.1f} %")


if __name__ == "__main__":
    main()
