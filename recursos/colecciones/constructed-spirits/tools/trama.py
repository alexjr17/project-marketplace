"""Modo TRAMA de preparar_dtf.py: ilustracion con semitono y textura, imprimible en DTF.

Idea (GUIA-DTF.md §3): la IA entrega tonos continuos o puntos sucios. Aqui se reconstruye
una trama propia y controlada, igual en todas las tallas (la celda se mide en mm, no escala):

 1. Se encaja la escena en el campo con aire alrededor y se amplia a 300 ppp.
 2. Se suaviza la luz (~0,7 mm) para borrar los puntos de la IA y evitar moire.
 3. Dos bandas de tono:
      Grafito  = base de las sombras medias (solido arriba de su banda, en puntos abajo);
      Off White = luces (solidas en lo mas claro, en puntos sobre el Grafito en los medios).
    Los bordes oscuros de la escena se disuelven en puntos de Grafito sobre la tela.
 4. Trama AM redonda a 45 grados, celda 1,27 mm (20 lpi). Cobertura recortada para que
    ningun punto mida menos de 0,4 mm ni ningun hueco entre puntos menos de 0,4 mm.
 5. Lima: siempre solido (mancha por tono, opcional semilla), sin trama.
 6. Limpieza final: fuera islas menores que un punto minimo. Alfa binario.
Salida: PNG (no SVG: una trama vectorial pesaria decenas de MB y no aporta).
"""
import os

import cv2
import numpy as np
from PIL import Image

from lamina import CHARCOAL, OFFWHITE, GRAPHITE, LIME, Layout, Scene, frame, lamina_base, qa, rasterize, DPI

PX = DPI / 25.4  # px por mm


def _rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)


def _ramp(L, lo, hi):
    return np.clip((L - lo) / max(1e-6, hi - lo), 0.0, 1.0)


def _screen(shape, cell_mm, angle_deg, off=(0.0, 0.0)):
    """Funcion de umbral de punto redondo en [0,1]: con cobertura c, hay tinta donde c > T."""
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle_deg)
    cell = cell_mm * PX
    u = (xx * np.cos(a) + yy * np.sin(a)) / cell + off[0]
    v = (-xx * np.sin(a) + yy * np.cos(a)) / cell + off[1]
    # distancia al centro de la celda (punto redondo que crece hasta tocarse en el 50 %)
    fu = u - np.floor(u) - 0.5
    fv = v - np.floor(v) - 0.5
    d = np.sqrt(fu * fu + fv * fv) / 0.7071  # 0 en el centro, 1 en la esquina
    # por encima del 50 % se invierte: el hueco tambien es redondo (punto "euclidiano")
    T_low = np.pi * (d * 0.7071) ** 2  # area del circulo de radio d en celda unidad
    # esquina: hueco redondo centrado en la esquina
    cu = np.abs(fu) - 0.5
    cv_ = np.abs(fv) - 0.5
    dc = np.sqrt(cu * cu + cv_ * cv_)
    T_high = 1.0 - np.pi * dc ** 2
    T = np.where(T_low <= 0.5, T_low, np.maximum(T_high, 0.5))
    return np.clip(T, 0, 1).astype(np.float32)


def _clamp_cov(c, cell_mm, min_mm):
    cmin = np.pi / 4 * (min_mm / cell_mm) ** 2
    c = c.copy()
    c[c < cmin] = 0.0
    c[c > 1 - cmin] = 1.0
    return c


def _drop_small(mask, min_px):
    n, comp, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    keep = stats[:, cv2.CC_STAT_AREA] >= min_px
    keep[0] = False
    return keep[comp]


def _open(mask, mm):
    k = max(1, int(round(mm * PX))) | 1
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    return cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, ker) > 0


def render_art(img_rgb, fw_mm, fh_mm, cfg, borrar=(), semillas=()):
    """Devuelve una matriz de etiquetas (0 tela, 1 OW, 2 GR, 3 LI) del tamano del campo."""
    img = img_rgb.copy()
    for (x0, y0, x1, y1) in borrar:
        img[y0:y1, x0:x1] = 0
    Ls = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)[:, :, 0].astype(np.float32)
    # recorte al contenido
    ys, xs = np.where(Ls > cfg["g_lo"])
    pad = 6
    y0, y1 = max(0, ys.min() - pad), min(img.shape[0], ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(img.shape[1], xs.max() + pad + 1)
    img = img[y0:y1, x0:x1]
    semillas = [(a - x0, b - y0, c - x0, d - y0) for (a, b, c, d) in semillas]
    # encaje con aire
    W, H = int(round(fw_mm * PX)), int(round(fh_mm * PX))
    s = min(W * cfg["aire"] / img.shape[1], H * cfg["aire"] / img.shape[0])
    w, h = int(round(img.shape[1] * s)), int(round(img.shape[0] * s))
    big = cv2.resize(img, (w, h), interpolation=cv2.INTER_CUBIC)
    ox, oy = (W - w) // 2, (H - h) // 2
    canvas = np.zeros((H, W, 3), np.uint8)
    canvas[oy:oy + h, ox:ox + w] = big
    # luz suave (borra los puntos de la IA) y luz nitida (para lineas y solidos)
    soft = cv2.GaussianBlur(canvas, (0, 0), cfg["suave_mm"] * PX)
    sharp = cv2.GaussianBlur(canvas, (0, 0), 0.25 * PX)
    Lsoft = cv2.cvtColor(soft, cv2.COLOR_RGB2LAB)[:, :, 0].astype(np.float32)
    Lsharp = cv2.cvtColor(sharp, cv2.COLOR_RGB2LAB)[:, :, 0].astype(np.float32)
    # degradado a negro en el borde del recuadro de la IA: la escena se disuelve, nunca un corte recto
    ring = np.zeros((H, W), np.float32)
    ring[oy:oy + h, ox:ox + w] = 1.0
    ring = cv2.GaussianBlur(ring, (0, 0), cfg["fundido_mm"] * PX)
    ring = np.clip((ring - 0.5) * 2.0, 0, 1)
    Lsoft *= ring
    Lsharp *= ring

    cell, mind = cfg["celda_mm"], cfg["punto_min_mm"]
    T = _screen((H, W), cell, 45.0)
    lab = np.zeros((H, W), np.uint8)
    # Grafito: base
    if cfg["gr"]:
        cG = _clamp_cov(_ramp(Lsoft, cfg["g_lo"], cfg["g_hi"]), cell, mind)
        gr = (cG > T) | _open(Lsharp >= cfg["g_hi"] + 10, 1.4)
        lab[gr] = 2
    # Off White: luces
    cW = _clamp_cov(_ramp(Lsoft, cfg["w_lo"], cfg["w_hi"]), cell, mind)
    ow = (cW > T) | _open(Lsharp >= cfg["w_hi"], 1.4)
    lab[ow] = 1
    # Lima: solido
    if cfg["lima"]:
        hsv = cv2.cvtColor(sharp, cv2.COLOR_RGB2HSV).astype(np.int32)
        lime = (hsv[:, :, 0] >= 22) & (hsv[:, :, 0] <= 50) & (hsv[:, :, 1] >= cfg["lima_s"]) & (hsv[:, :, 2] >= cfg["lima_v"])
        lime = _open(lime, 1.4)
        if semillas:
            n, comp = cv2.connectedComponents(lime.astype(np.uint8))
            keep = np.zeros(n, bool)
            for (a, b, c, d) in semillas:
                a2, b2 = int(a * s + ox), int(b * s + oy)
                c2, d2 = int(c * s + ox), int(d * s + oy)
                keep[np.unique(comp[max(0, b2):d2, max(0, a2):c2])] = True
            keep[0] = False
            lime = keep[comp]
        lime = _drop_small(lime, (2.8 * PX) ** 2)
        lab[lime] = 3
    # limpieza: islas menores que un punto minimo
    minpx = np.pi / 4 * (mind * PX) ** 2 * 0.8
    for v in (1, 2, 3):
        m = lab == v
        lab[m & ~_drop_small(m, minpx)] = 0
    return lab


def espalda_trama(a, inks, out, rep, cfg):
    os.makedirs(out, exist_ok=True)
    src = np.asarray(Image.open(a.img).convert("RGB"))
    cols = {1: _rgb(cfg.get("luz") or OFFWHITE), 2: _rgb(cfg.get("base") or GRAPHITE), 3: _rgb(cfg.get("acento") or LIME)}
    for tag, L in (("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))):
        fx, fy, fw, fh = L.field
        sc = Scene(L.W, 10)
        if a.formato == "A":
            sc.add(cfg.get("base") or GRAPHITE, frame(fx, fy, fw, fh, 1.5 if L.k >= 0.99 else 1.2))
        lamina_base(sc, L, a.num, a.titulo, a.frase, meta_ink=cfg.get("base") or GRAPHITE)
        base = np.asarray(rasterize(sc)).copy()
        lab = render_art(src, fw, fh, cfg, a.borrar, cfg["semillas"])
        X, Y = int(round(fx * PX)), int(round(fy * PX))
        hh = min(lab.shape[0], base.shape[0] - Y)
        ww = min(lab.shape[1], base.shape[1] - X)
        sub = base[Y:Y + hh, X:X + ww]
        lb = lab[:hh, :ww]
        for v, c in cols.items():
            m = lb == v
            sub[m, :3] = c
            sub[m, 3] = 255
        img = Image.fromarray(base, "RGBA")
        stem = f"espalda-{tag}"
        img.save(os.path.join(out, stem + ".png"), dpi=(DPI, DPI))
        rep[stem] = qa(img)
        _preview(base, CHARCOAL, os.path.join(out, stem + "-preview-oscura.jpg"))
        # prenda clara: Off White -> Charcoal
        light = base.copy()
        m = (light[:, :, 3] == 255) & np.all(light[:, :, :3] == cols[1], axis=2)
        # la cabecera y el titulo usan Off White / Grafito del sistema: tambien pasan a Charcoal si son Off White
        m |= (light[:, :, 3] == 255) & np.all(light[:, :, :3] == _rgb(OFFWHITE), axis=2)
        light[m, :3] = _rgb(CHARCOAL)
        limg = Image.fromarray(light, "RGBA")
        limg.save(os.path.join(out, stem + "-clara.png"), dpi=(DPI, DPI))
        rep[stem + "-clara"] = qa(limg)
        _preview(light, "#FFFFFF", os.path.join(out, stem + "-clara-preview-blanco.jpg"))


def _preview(rgba, bg, path, width=900):
    im = Image.fromarray(rgba, "RGBA")
    back = Image.new("RGBA", im.size, bg)
    back.alpha_composite(im)
    h = round(im.height * width / im.width)
    back.convert("RGB").resize((width, h), Image.LANCZOS).save(path, quality=92)
