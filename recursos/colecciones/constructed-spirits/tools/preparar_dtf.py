"""Prepara para DTF una ilustracion generada con IA (paquetes-generacion/).

Pasos (GUIA-DTF.md §8):
 1. Reduce la imagen a las tintas de la paleta de la coleccion (color mas cercano en Lab).
 2. Limpia motas y detalles por debajo del minimo (positivo 1,2 mm, huecos 1,4 mm, al tamano adulto).
 3. Vectoriza y suaviza las formas, y las lleva a la medida.
 4. Espalda: compone la lamina (cabecera, NN / 12, titulo Oswald, frase Inter; marco si es formato A).
    Frente: emblema recortado a 20 cm, 10 cm (pecho) y 5,5 cm (gorra).
 5. Exporta SVG + PNG a 300 ppp (alfa binario), la version para prenda clara y el control DTF.

Ejemplos (desde constructed-spirits/):
  python tools/preparar_dtf.py espalda --num 04 --img 04-the-guardian/salida/generado/espalda.png --titulo "THE GUARDIAN" --frase "QUIET STRENGTH & EQUILIBRIUM" --formato A
  python tools/preparar_dtf.py frente --num 04 --img 04-the-guardian/salida/generado/frente.png
  (anadir --sin-lima en 02 y 11)

Dependencias: pillow numpy shapely fonttools uharfbuzz opencv-python
"""
import argparse
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import (CHARCOAL, OFFWHITE, GRAPHITE, LIME, TELA, Layout, Scene, export, frame,  # noqa
                    lamina_base)
from build_01 import mask_to_geom  # noqa
from build_lote1 import trim, scale_scene  # noqa

ROOT = os.path.dirname(HERE)
LIGHT = {OFFWHITE: CHARCOAL}
FOLDERS = {"01": "01-the-signature", "02": "02-ascend", "03": "03-the-watcher", "04": "04-the-guardian",
           "05": "05-rooted", "06": "06-unfinished", "07": "07-boundary", "08": "08-mended", "09": "09-kindred",
           "10": "10-signal", "11": "11-leap", "12": "12-horizon"}


def hex_rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


MODE = {"modo": "luz", "umbrales": (55, 160), "suave": 5, "lima_v": 80}


def classify(path, inks, bg=CHARCOAL):
    """Etiqueta cada pixel: 0 = fondo/tela, 1.. = tinta.

    modo "luz" (por defecto, para ilustraciones de IA con muchos tonos): separa por luminosidad
    (oscuro -> tela, medio -> Grafito, claro -> Off White) y manda a Lima los verde-amarillos saturados.
    modo "cercano": color mas cercano en Lab (para arte que ya viene en la paleta)."""
    img = np.asarray(Image.open(path).convert("RGB"))
    if MODE["suave"]:
        img = cv2.medianBlur(img, MODE["suave"])
    if MODE["modo"] == "luz":
        L = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)[:, :, 0].astype(np.int32)
        hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV).astype(np.int32)
        t1, t2 = MODE["umbrales"]
        lab = np.zeros(L.shape, np.int32)
        lab[(L >= t1) & (L < t2)] = inks.index(GRAPHITE) + 1
        lab[L >= t2] = inks.index(OFFWHITE) + 1
        if LIME in inks:
            lime = (hsv[:, :, 0] >= 22) & (hsv[:, :, 0] <= 50) & (hsv[:, :, 1] >= 90) & (hsv[:, :, 2] >= MODE["lima_v"])
            if MODE.get("semillas"):
                n, comp = cv2.connectedComponents(lime.astype(np.uint8))
                keep = np.zeros(n, bool)
                for (x0, y0, x1, y1) in MODE["semillas"]:
                    keep[np.unique(comp[y0:y1, x0:x1])] = True
                keep[0] = False
                lime = keep[comp]
            lab[lime] = inks.index(LIME) + 1
        return lab
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float32)
    pal = np.array([hex_rgb(bg)] + [hex_rgb(i) for i in inks], dtype=np.uint8)[None]
    pal_lab = cv2.cvtColor(pal, cv2.COLOR_RGB2LAB).astype(np.float32)[0]
    d = ((lab[:, :, None, :] - pal_lab[None, None]) ** 2).sum(3)
    return d.argmin(2)


def clean_layers(lab, inks, mmpp, pos_min=1.2, gap_min=1.4, min_area=6.0):
    from shapely.geometry import MultiPolygon, Polygon
    geoms = []
    for i, ink in enumerate(inks, start=1):
        g = mask_to_geom(lab == i, mmpp)
        g = g.buffer(-pos_min / 2).buffer(pos_min / 2)      # quita lo que mide menos que pos_min
        g = g.buffer(gap_min / 2).buffer(-gap_min / 2)      # cierra huecos menores que gap_min
        parts = [p for p in getattr(g, "geoms", [g]) if isinstance(p, Polygon) and p.area >= min_area]
        geoms.append((ink, unary_union(parts) if parts else Polygon()))  # sin islas < detalle minimo
    return geoms


NAMES = {"BG": None, "OW": OFFWHITE, "GR": GRAPHITE, "LI": LIME}


def recolor(lab, rules, inks):
    """rules: x0,y0,x1,y1,DE,A (DE/A en BG, OW, GR, LI). Cambia la tinta de una zona."""
    idx = lambda n: 0 if NAMES[n] is None else inks.index(NAMES[n]) + 1
    for r in rules:
        x0, y0, x1, y1, de, a_ = r.split(",")
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        sub = lab[y0:y1, x0:x1]
        sub[sub == idx(de)] = idx(a_)
    return lab


def trim_content(lab, pad=6):
    ys, xs = np.where(lab > 0)
    return lab[max(0, ys.min() - pad): ys.max() + pad + 1, max(0, xs.min() - pad): xs.max() + pad + 1]


def crop_to_aspect(lab, aspect):
    """Recorta el centro de la imagen a ancho/alto = aspect."""
    h, w = lab.shape
    if w / h > aspect:
        nw = round(h * aspect)
        x0 = (w - nw) // 2
        return lab[:, x0:x0 + nw]
    nh = round(w / aspect)
    y0 = (h - nh) // 2
    return lab[y0:y0 + nh, :]


def espalda(a, inks, out, rep):
    for tag, L in (("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))):
        fx, fy, fw, fh = L.field
        lab = classify(a.img, inks)
        lab = recolor(lab, a.recolor, inks)
        for (x0, y0, x1, y1) in a.borrar:  # zonas a vaciar (p. ej. firmas o numeros que invento la IA)
            lab[y0:y1, x0:x1] = 0
        if a.encaje == "recorte":
            lab = crop_to_aspect(lab, fw / fh)
            mmpp = fw / lab.shape[1]
            ox = oy = 0.0
        else:  # "contener": la escena entera, centrada en el campo, sin cortar nada
            lab = trim_content(lab)
            mmpp = min(fw / lab.shape[1], fh / lab.shape[0])
            ox = (fw - lab.shape[1] * mmpp) / 2
            oy = (fh - lab.shape[0] * mmpp) / 2
        # limpieza calculada en adulto: en infantil los minimos escalan con el arte
        layers = clean_layers(lab, inks, mmpp, 1.2 * L.k, 1.4 * L.k, 6.0 * L.k * L.k)
        sc = Scene(L.W, 10)
        fbox = box(0, 0, fw, fh)
        for ink, g in layers:
            sc.add(ink, affinity.translate(affinity.translate(g, ox, oy).intersection(fbox), fx, fy))
        if a.formato == "A":
            sc.add(GRAPHITE, frame(fx, fy, fw, fh, 1.5 if L.k >= 0.99 else 1.2))
        lamina_base(sc, L, a.num, a.titulo, a.frase)
        export(sc, out, f"espalda-{tag}", None, rep, LIGHT)


def frente(a, inks, out, rep):
    lab = classify(a.img, inks)
    ys, xs = np.where(lab > 0)
    lab = lab[max(0, ys.min() - 4): ys.max() + 5, max(0, xs.min() - 4): xs.max() + 5]
    mmpp = 200.0 / max(lab.shape)
    sc = Scene(1, 1)
    for ink, g in clean_layers(lab, inks, mmpp, 2.0, 2.0):  # minimos pensados para que aguante la reduccion
        sc.add(ink, g)
    base = trim(sc)
    for mm, name in ((200, "frente-20cm"), (100, "pecho-10cm"), (55, "gorra-5_5cm")):
        k = mm / max(base.w, base.h)
        export(scale_scene(base, base.w * k), out, name, None, rep, LIGHT)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("parte", choices=["espalda", "frente"])
    p.add_argument("--num", required=True)
    p.add_argument("--img", required=True)
    p.add_argument("--titulo")
    p.add_argument("--frase")
    p.add_argument("--formato", choices=["A", "B", "C"], default="A")
    p.add_argument("--sin-lima", action="store_true")
    p.add_argument("--encaje", choices=["contener", "recorte"], default="contener")
    p.add_argument("--borrar", action="append", default=[], help="x0,y0,x1,y1 en px de la imagen original")
    p.add_argument("--recolor", action="append", default=[], help="x0,y0,x1,y1,DE,A con DE/A en BG OW GR LI")
    p.add_argument("--modo", choices=["luz", "cercano"], default="luz")
    p.add_argument("--umbrales", default="55,160", help="luminosidad L (0-255) tela|grafito|offwhite")
    p.add_argument("--lima-v", type=int, default=80, help="brillo minimo (0-255) para mandar un verde a Lima")
    p.add_argument("--lima-semilla", action="append", default=[], help="x0,y0,x1,y1: solo es Lima la mancha verde que toca esta zona")
    p.add_argument("--version", default="dtf", help="subcarpeta de salida (p. ej. v4)")
    # modo TRAMA (semitono solido, GUIA-DTF.md §3): solo espalda
    p.add_argument("--trama", action="store_true", help="reconstruye la ilustracion con semitono imprimible (PNG)")
    p.add_argument("--trama-gr", default="38,95", help="L lo,hi de la banda Grafito (0,0 = sin Grafito)")
    p.add_argument("--trama-ow", default="120,205", help="L lo,hi de la banda Off White")
    p.add_argument("--celda", type=float, default=1.27, help="celda de la trama en mm (1,27 = 20 lpi)")
    p.add_argument("--punto-min", type=float, default=0.4, help="punto y hueco minimos en mm")
    p.add_argument("--aire", type=float, default=0.88, help="fraccion del campo que ocupa la escena")
    p.add_argument("--fundido", type=float, default=6.0, help="mm de fundido del borde de la imagen a tela")
    p.add_argument("--suave", type=float, default=0.7, help="mm de suavizado de la luz antes de tramar")
    p.add_argument("--base", help="hex de la tinta de sombras medias en modo trama (por defecto Grafito)")
    p.add_argument("--acento", help="hex de la tinta solida de acento en modo trama (por defecto Lima)")
    p.add_argument("--lima-s", type=int, default=90, help="saturacion minima (0-255) para Lima")
    a = p.parse_args()
    a.borrar = [tuple(int(v) for v in b.split(",")) for b in a.borrar]
    MODE["modo"] = a.modo
    MODE["lima_v"] = a.lima_v
    MODE["semillas"] = [tuple(int(v) for v in b.split(",")) for b in a.lima_semilla]
    MODE["umbrales"] = tuple(int(v) for v in a.umbrales.split(","))
    inks = [OFFWHITE, GRAPHITE] + ([] if a.sin_lima else [LIME])
    out = os.path.join(ROOT, FOLDERS[a.num], "salida", a.version)
    rep = {}
    if a.trama:
        from trama import espalda_trama
        g = tuple(float(v) for v in a.trama_gr.split(","))
        w = tuple(float(v) for v in a.trama_ow.split(","))
        cfg = {"gr": g[1] > 0, "g_lo": g[0] if g[1] > 0 else w[0] * 0.5, "g_hi": g[1], "w_lo": w[0], "w_hi": w[1],
               "celda_mm": a.celda, "punto_min_mm": a.punto_min, "aire": a.aire, "fundido_mm": a.fundido,
               "suave_mm": a.suave, "lima": not a.sin_lima, "lima_s": a.lima_s, "lima_v": a.lima_v,
               "semillas": MODE["semillas"], "base": a.base, "acento": a.acento}
        espalda_trama(a, inks, out, rep, cfg)
    else:
        (espalda if a.parte == "espalda" else frente)(a, inks, out, rep)
    path = os.path.join(out, f"qa-{a.parte}.json")
    json.dump(rep, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
    for k, v in rep.items():
        if "clara" in k:
            continue
        lime = v["tintas_%"].get(LIME, 0)
        aviso = "  <-- lima por encima del 15 %: revisar" if lime > 15 else ""
        print(f"{k}: {v['px']} px · semitransparentes {v['semitransparentes']} · tintas {v['tintas_%']}{aviso}")
    print("Salida:", out)
    print("Revisa las vistas previas -preview-oscura.jpg y -clara-preview-blanco.jpg antes de enviar al proveedor.")


if __name__ == "__main__":
    main()
