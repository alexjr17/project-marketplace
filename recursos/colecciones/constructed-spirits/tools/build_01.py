"""01 THE SIGNATURE · v2 provisional en la paleta de la coleccion.

Vectoriza la referencia `salida/1-arte-espalda-toclex-lima-quirurgica-preview.png`
(864 px, solo sirve de guia de composicion) y la reasigna a 3 tintas:
  trazo -> Lima, plumilla/canto -> Off White, planos superiores -> Grafito,
  caras oscuras (#4B4B4B) -> Grafito, separadas de los planos por una junta de tela de 1,5 mm.
Textos y marco se rehacen en vector con el sistema de la coleccion.
El frente (lazo) se vectoriza de `salida/2-arte-frente.jpg` con el tramo en Lima.

Es PROVISIONAL: la resolucion de origen (≈0,53 mm por pixel) no da detalle
de imprenta. El archivo final sale del prompt `1-arte-espalda-v2.txt` (Recraft, SVG).
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import *  # noqa
from build_lote1 import trim, scale_scene, LIGHT  # noqa

ROOT = os.path.dirname(HERE)
SAL = os.path.join(ROOT, "01-the-signature", "salida")
OUT = os.path.join(SAL, "v2")


def label_image(path, palette):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.int32)
    pal = np.array(palette, dtype=np.int32)
    d = ((a[:, :, None, :] - pal[None, None]) ** 2).sum(3)
    return d.argmin(2)


def mask_to_geom(mask, mm_per_px, up=12, blur=5.0):
    """Mascara binaria -> poligonos suaves en mm."""
    h, w = mask.shape
    big = cv2.resize(mask.astype(np.float32), (w * up, h * up), interpolation=cv2.INTER_LINEAR)
    big = cv2.GaussianBlur(big, (0, 0), blur)
    b = (big >= 0.5).astype(np.uint8)
    contours, hier = cv2.findContours(b, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is None:
        return Polygon()
    hier = hier[0]
    s = mm_per_px / up
    polys = []
    for i, c in enumerate(contours):
        if hier[i][3] != -1 or len(c) < 3:
            continue
        ext = [(p[0][0] * s, p[0][1] * s) for p in c]
        holes = []
        j = hier[i][2]
        while j != -1:
            hc = contours[j]
            if len(hc) >= 3:
                holes.append([(p[0][0] * s, p[0][1] * s) for p in hc])
            j = hier[j][0]
        pg = Polygon(ext, holes).buffer(0)
        if not pg.is_empty:
            polys.append(pg.simplify(0.06))
    return unary_union(polys)


def back(L):
    lab = label_image(os.path.join(SAL, "1-arte-espalda-toclex-lima-quirurgica-preview.png"),
                      [[0x1D] * 3, [0x4B] * 3, [0x7A] * 3, [0xF4, 0xF3, 0xEE], [0xAC, 0xCF, 0x4D]])
    # campo interior del marco original: x 149..714, y 149..880. Se recorta al formato del campo comun.
    fx, fy, fw, fh = L.field
    x0, x1 = 150, 714
    src_w = x1 - x0
    src_h = round(src_w * fh / fw)
    top = 250  # conserva plumilla, trazo C-L y cilindro-sello
    crop = lab[top:top + src_h, x0:x1]
    mmpp = fw / src_w
    t = 1.5 * L.k if L.k >= 0.99 else 1.2
    sc = Scene(L.W, 10)
    field_box = box(0, 0, fw, fh)
    g_dark = mask_to_geom(crop == 1, mmpp)
    g_gray = mask_to_geom(crop == 2, mmpp)
    g_ow = mask_to_geom(crop == 3, mmpp)
    g_lime = mask_to_geom(crop == 4, mmpp)
    g_bg = field_box.difference(unary_union([g_dark, g_gray, g_ow, g_lime]))
    # caras oscuras y planos superiores -> Grafito; el volumen se marca con una junta de tela de 1,5 mm
    sep = g_dark.buffer(0.75).intersection(g_gray.buffer(0.75))
    g_gray = unary_union([g_gray, g_dark]).buffer(0.35, join_style=2).buffer(-0.7).buffer(0.7)
    g_lime = g_lime.buffer(-0.7).buffer(0.7)
    g_ow = g_ow.buffer(-0.6).buffer(0.6)
    for g, ink in ((g_gray, GRAPHITE), (sep, TELA), (g_ow, OFFWHITE), (g_lime, LIME)):
        g = affinity.translate(g.intersection(field_box), fx, fy)
        sc.add(ink, g)
    sc.add(GRAPHITE, frame(fx, fy, fw, fh, t))
    lamina_base(sc, L, "01", "THE SIGNATURE", "IDENTITY BUILT WITH INTENTION")
    return sc


def front(height_mm):
    lab = label_image(os.path.join(SAL, "2-arte-frente.jpg"), [[0, 0, 0], [0xEA, 0xE8, 0xE1], [0x5E, 0x8C, 0x75]])
    ys, xs = np.where(lab > 0)
    crop = lab[ys.min() - 4: ys.max() + 5, xs.min() - 4: xs.max() + 5]
    mmpp = height_mm / crop.shape[0]
    sc = Scene(1, 1)
    sc.add(OFFWHITE, mask_to_geom(crop == 1, mmpp, up=6, blur=3).buffer(-0.3).buffer(0.3))
    sc.add(LIME, mask_to_geom(crop == 2, mmpp, up=6, blur=3))
    return trim(sc)


if __name__ == "__main__":
    import json
    rep = {}
    for tag, L in (("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))):
        export(back(L), OUT, f"1-espalda-{tag}-PROVISIONAL", None, rep, LIGHT)
    f = front(200)
    export(f, OUT, "2-frente-20cm-alto", None, rep, LIGHT)
    export(scale_scene(f, f.w * 100 / f.h), OUT, "3-emblema-pecho-10cm-alto", None, rep, LIGHT)
    export(scale_scene(f, f.w * 55 / f.h), OUT, "4-emblema-gorra-5_5cm-alto", None, rep, LIGHT)
    for k, v in rep.items():
        print(k, v)
    with open(os.path.join(ROOT, "tools", "qa-01.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
