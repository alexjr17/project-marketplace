"""Etapa 3 · v3 · ilustracion a mano (en codigo) de las espaldas 06, 07, 08 y 09.

Escenas de poster editorial de tintas planas al nivel de 01 THE SIGNATURE:
objetos con volumen (cara iluminada / media / sombra), tres planos de
profundidad, perspectiva calculada y rayado grueso como unica textura.

Todo se dibuja en mm en el campo de la lamina (300 x 290) con shapely y se
compone con el sistema comun de tools/lamina.py.

Uso (desde cualquier carpeta):
    python tools/ilustra_06_09.py preview 09 [salida.png]   # campo solo, rapido
    python tools/ilustra_06_09.py build 06 07 08 09          # laminas v3
"""
from __future__ import annotations

import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import (CHARCOAL, OFFWHITE, GRAPHITE, LIME, TELA, Scene, Layout,  # noqa: E402
                    lamina_base, rasterize, write_svg, qa, text_geom, DPI)
from shapely import affinity  # noqa: E402
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

ROOT = os.path.dirname(HERE)
OW, G, L = OFFWHITE, GRAPHITE, LIME
FW, FH = 300.0, 290.0  # campo


# ================================================================ primitivas
def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        m = 1 - t
        out.append((m ** 3 * p0[0] + 3 * m * m * t * p1[0] + 3 * m * t * t * p2[0] + t ** 3 * p3[0],
                    m ** 3 * p0[1] + 3 * m * m * t * p1[1] + 3 * m * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def path(d, n=24):
    """Mini parser de path SVG absoluto: M L C Q Z (separado por espacios/comas).
    Devuelve lista de puntos (un solo contorno)."""
    tok = d.replace(",", " ").split()
    pts, i, cmd = [], 0, None
    while i < len(tok):
        t = tok[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd == "Z":
                continue
        f = lambda j: float(tok[i + j])  # noqa: E731
        if cmd in ("M", "L"):
            pts.append((f(0), f(1)))
            i += 2
        elif cmd == "C":
            p0 = pts[-1]
            pts += bez(p0, (f(0), f(1)), (f(2), f(3)), (f(4), f(5)), n)[1:]
            i += 6
        elif cmd == "Q":
            p0 = pts[-1]
            q = (f(0), f(1))
            c1 = (p0[0] + 2 / 3 * (q[0] - p0[0]), p0[1] + 2 / 3 * (q[1] - p0[1]))
            e = (f(2), f(3))
            c2 = (e[0] + 2 / 3 * (q[0] - e[0]), e[1] + 2 / 3 * (q[1] - e[1]))
            pts += bez(p0, c1, c2, e, n)[1:]
            i += 4
        else:
            i += 1
    return pts


def P(pts):
    g = Polygon(pts)
    return g if g.is_valid else g.buffer(0)


def shape(d):
    return P(path(d))


def ell(cx, cy, rx, ry, a0=0, a1=360, n=180):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return pts


def ellipse(cx, cy, rx, ry):
    return P(ell(cx, cy, rx, ry, 0, 360, 240)[:-1])


def line(pts, w, cap="flat"):
    return LineString(pts).buffer(w / 2, cap_style={"flat": 2, "round": 1, "square": 3}[cap],
                                  join_style=1)


def arc_line(cx, cy, rx, ry, a0, a1, w):
    return line(ell(cx, cy, rx, ry, a0, a1, 160), w, "round")


def hatch(region, angle=0.0, w=1.6, gap=2.2, phase=0.0):
    """Rayado de lineas paralelas (grosor w, hueco gap) recortado a region."""
    if region.is_empty:
        return region
    minx, miny, maxx, maxy = region.bounds
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    R = math.hypot(maxx - minx, maxy - miny) / 2 + w + gap
    step = w + gap
    lines = []
    y = -R + phase % step
    while y < R:
        lines.append(box(-R, y, R, y + w))
        y += step
    g = affinity.rotate(unary_union(lines), angle, origin=(0, 0))
    g = affinity.translate(g, cx, cy)
    return g.intersection(region)


def hatch_y(region, ys, w=1.6):
    """Rayado horizontal en posiciones dadas (perspectiva)."""
    minx, miny, maxx, maxy = region.bounds
    return unary_union([box(minx - 1, y - w / 2, maxx + 1, y + w / 2) for y in ys]).intersection(region)


def dashed(pts, w, dash, gap):
    ls = LineString(pts)
    out, s = [], 0.0
    while s < ls.length:
        e = min(s + dash, ls.length)
        seg = [ls.interpolate(s)]
        k = s
        while k + 1 < e:
            k += 1
            seg.append(ls.interpolate(k))
        seg.append(ls.interpolate(e))
        if len(seg) >= 2 and e - s > w:
            out.append(LineString([(p.x, p.y) for p in seg]).buffer(w / 2, cap_style=2, join_style=1))
        s += dash + gap
    return unary_union(out)


def ring(g, w):
    """Contorno de grosor w hacia dentro."""
    return g.difference(g.buffer(-w))


def sweep(poly_pts, dx, dy):
    """Area barrida por un poligono trasladado (extrusion oblicua)."""
    a = P(poly_pts)
    b = affinity.translate(a, dx, dy)
    quads = []
    n = len(poly_pts)
    for i in range(n):
        p, q = poly_pts[i], poly_pts[(i + 1) % n]
        quads.append(P([p, q, (q[0] + dx, q[1] + dy), (p[0] + dx, p[1] + dy)]).buffer(0))
    return unary_union([a, b] + quads)


def toward(p, vp, f):
    return (p[0] + (vp[0] - p[0]) * f, p[1] + (vp[1] - p[1]) * f)


def solid(front_pts, vp, f, face_ink, side_ink_fn, add):
    """Prisma en perspectiva de un punto: la cara trasera es la delantera
    escalada hacia el punto de fuga. side_ink_fn(normal, mid) -> tinta o None.
    Dibuja caras laterales visibles y luego la delantera."""
    pts = list(front_pts)
    if Polygon(pts).exterior.is_ccw:  # en pantalla (y abajo) queremos sentido horario
        pts = pts[::-1]
    n = len(pts)
    quads = []
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        ex, ey = q[0] - p[0], q[1] - p[1]
        ln = math.hypot(ex, ey)
        if ln < 1e-6:
            continue
        # normal exterior para contorno horario en pantalla (y abajo)
        nx, ny = -ey / ln, ex / ln
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        to_vp = (vp[0] - mid[0], vp[1] - mid[1])
        if nx * to_vp[0] + ny * to_vp[1] <= 0:
            continue
        ink = side_ink_fn((nx, ny), mid)
        if ink is None:
            continue
        quad = P([p, q, toward(q, vp, f), toward(p, vp, f)]).buffer(0)
        # las caras mas alejadas del frente primero
        quads.append((-(abs(to_vp[0]) + abs(to_vp[1])), ink, quad))
    for _, ink, quad in sorted(quads, key=lambda t: t[0]):
        add(ink, quad)
    front = P(pts)
    if face_ink is not None:
        add(face_ink, front)
    return front



def smooth(ctrl, n=40):
    """Curva Catmull-Rom suave que pasa por los puntos de control."""
    pts = [ctrl[0]] + list(ctrl) + [ctrl[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        seg = bez(p1, c1, c2, p2, n)
        out += seg if not out else seg[1:]
    return out


def nib(pts, angle=35.0, wmax=9.0, wmin=1.6, taper=0.18, end_taper=None):
    """Trazo de plumilla de canto: area barrida por un segmento (la plumilla)
    que recorre la curva. Da grueso y fino naturales. Extremos romos (wmin)."""
    a = math.radians(angle)
    n = len(pts)
    et = taper if end_taper is None else end_taper
    quads = []
    for i in range(n - 1):
        t = i / max(1, n - 2)
        f = 1.0
        if taper and t < taper:
            f = 0.25 + 0.75 * math.sin(t / taper * math.pi / 2)
        if et and t > 1 - et:
            f = min(f, 0.25 + 0.75 * math.sin((1 - t) / et * math.pi / 2))
        hx, hy = math.cos(a) * wmax / 2 * f, math.sin(a) * wmax / 2 * f
        p, q = pts[i], pts[i + 1]
        quads.append(Polygon([(p[0] - hx, p[1] - hy), (p[0] + hx, p[1] + hy),
                              (q[0] + hx, q[1] + hy), (q[0] - hx, q[1] - hy)]).buffer(0.02))
    g = unary_union(quads)
    return g.buffer(wmin / 2, join_style=1).buffer(0)


def cylinder(add, cut, cx, ytop, rx, h, E=0.24, top_ink=None, bands=None):
    """Tambor art deco: tapa elipse, cuerpo en bandas de luz verticales curvas."""
    ry = rx * E
    body = unary_union([box(cx - rx, ytop, cx + rx, ytop + h), ellipse(cx, ytop + h, rx, ry)])
    sil = unary_union([body, ellipse(cx, ytop, rx, ry)])
    cut(sil.buffer(2.4))
    bands = bands or [(-1.0, -0.32, OW), (-0.32, 0.42, G), (0.42, 0.86, TELA), (0.86, 1.0, G)]
    for s0, s1, ink in bands:
        def edge(s):
            yy = ry * math.sqrt(max(0.0, 1 - s * s))
            return (cx + s * rx, yy)
        x0, d0 = edge(s0)
        x1, d1 = edge(s1)
        poly = P([(x0, ytop + d0), (x1, ytop + d1)] +
                 [(cx + rx * math.cos(math.radians(a)), ytop + h + ry * math.sin(math.radians(a)))
                  for a in [math.degrees(math.acos(max(-1, min(1, s1)))) + (math.degrees(math.acos(max(-1, min(1, s0)))) - math.degrees(math.acos(max(-1, min(1, s1))))) * i / 30 for i in range(31)]])
        poly = poly.intersection(body)
        if ink is TELA:
            cut(poly)
        else:
            add(ink, poly)
    topf = ellipse(cx, ytop, rx, ry)
    add(top_ink or G, topf)
    add(OW, line(ell(cx, ytop, rx, ry, 8, 172, 90), 1.8))     # canto delantero con luz
    return sil



def raster(scene, dpi=DPI, background=None):
    """Rasterizado correcto (lamina.rasterize vacia los huecos de un poligono
    sobre toda la mascara de su tinta y borra lo que hay dentro de un marco).
    Cada poligono se pinta en su propio recorte. Alfa binario, sin antialias."""
    from PIL import Image, ImageDraw
    import numpy as np
    px = dpi / 25.4
    W, H = round(scene.w * px), round(scene.h * px)
    img = Image.new("RGBA", (W, H), background if background else (0, 0, 0, 0))
    for ink, g in scene.resolve().items():
        layer = np.zeros((H, W), dtype=bool)
        for p in _polys_any(g):
            minx, miny, maxx, maxy = p.bounds
            x0, y0 = max(0, int(minx * px) - 1), max(0, int(miny * px) - 1)
            x1, y1 = min(W, int(maxx * px) + 2), min(H, int(maxy * px) + 2)
            if x1 <= x0 or y1 <= y0:
                continue
            m = Image.new("1", (x1 - x0, y1 - y0), 0)
            d = ImageDraw.Draw(m)
            d.polygon([(x * px - x0, y * px - y0) for x, y in p.exterior.coords], fill=1)
            for r in p.interiors:
                d.polygon([(x * px - x0, y * px - y0) for x, y in r.coords], fill=0)
            layer[y0:y1, x0:x1] |= np.asarray(m, dtype=bool)
        solid = Image.new("RGBA", (W, H), ink)
        img.paste(solid, (0, 0), Image.fromarray((layer * 255).astype("uint8"), "L").point(lambda v: 255 if v else 0).convert("1"))
    return img


def _polys_any(g):
    if isinstance(g, Polygon):
        return [g]
    if hasattr(g, "geoms"):
        out = []
        for x in g.geoms:
            out += _polys_any(x)
        return out
    return []

# ================================================================ escena local
class Art:
    """Escena en coordenadas del campo (0..300, 0..290)."""

    def __init__(self):
        self.items = []

    def add(self, ink, g):
        if g is not None and not g.is_empty:
            self.items.append((ink, g))
        return g

    def cut(self, g):  # junta de tela
        return self.add(TELA, g)

    def place(self, sc, fx, fy, k, min_w=1.4):
        """Resuelve capas, limpia lo que no llega al minimo DTF y lo coloca."""
        tmp = Scene(FW, FH)
        tmp.items = self.items
        layers = tmp.resolve()
        r = min_w / 2
        for ink, g in layers.items():
            g = g.buffer(-r, join_style=1).buffer(r, join_style=1)
            g = g.buffer(0)
            g = affinity.scale(g, k, k, origin=(0, 0))
            g = affinity.translate(g, fx, fy)
            sc.add(ink, g)


# ================================================================ 09 KINDRED
def oblique(front_pts, d, face_ink, side_fn, add):
    """Prisma oblicuo: extrusion por el vector d. side_fn(normal, mid) -> tinta."""
    pts = list(front_pts)
    if Polygon(pts).exterior.is_ccw:
        pts = pts[::-1]
    n = len(pts)
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        ex, ey = q[0] - p[0], q[1] - p[1]
        ln = math.hypot(ex, ey)
        if ln < 1e-6:
            continue
        nx, ny = -ey / ln, ex / ln
        if nx * d[0] + ny * d[1] <= 0:
            continue
        ink = side_fn((nx, ny), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))
        if ink is None:
            continue
        add(ink, P([p, q, (q[0] + d[0], q[1] + d[1]), (p[0] + d[0], p[1] + d[1])]).buffer(0.01))
    front = P(pts)
    if face_ink is not None:
        add(face_ink, front)
    return front


def art_09():
    """Dos mitades de una ficha de piedra sobre dos tambores; detras, el circulo
    entero que solo forman juntas; una cinta lima (el vinculo) las enlaza."""
    A = Art()
    add, cut = A.add, A.cut

    # --- plano 3: el circulo completo que solo existe juntos: un sol de franjas
    C = (150.0, 112.0)
    add(G, arc_line(C[0], C[1], 112, 112, 200, 340, 1.6))
    add(G, arc_line(C[0], C[1], 103, 103, 160, 196, 1.6))
    add(G, arc_line(C[0], C[1], 103, 103, 344, 380, 1.6))
    disc = Point(C).buffer(84, resolution=180)
    add(G, disc)
    # franjas: juntas de tela que se abren hacia abajo (rompen la masa, ritmo de poster)
    y, gap, k = C[1] - 30, 1.8, 0
    while y < C[1] + 86:
        cut(box(0, y, 300, y + gap))
        y += max(6.0, 12.0 - k * 1.1)
        gap += 0.9
        k += 1
    cut(box(0, C[1] - 18 - 1.8, 300, C[1] - 18))

    # --- plano 2: suelo (una elipse) y dos tambores de altura distinta
    add(G, ring(ellipse(150, 252, 140, 20), 1.6).difference(box(118, 0, 182, 300)))
    silL = cylinder(add, cut, 96, 214, 42, 36)
    silR = cylinder(add, cut, 206, 186, 42, 64)

    # --- plano 1: las dos mitades (piedra gruesa, corte escalonado de 3 escalones)
    Rh = 43.0
    steps = [-12.0, -4.0, 4.0, 12.0]

    def stepped_region(cx, cy, Rr, side):
        band = 2 * Rr / len(steps)
        cutp = []
        for i, s in enumerate(steps):
            y0, y1 = cy - Rr + i * band, cy - Rr + (i + 1) * band
            cutp += [(cx + s, y0 - (12 if i == 0 else 0)), (cx + s, y1 + (12 if i == 3 else 0))]
        far = -1 if side == "L" else 1
        return P([(cx + far * (Rr + 20), cutp[0][1])] + cutp + [(cx + far * (Rr + 20), cutp[-1][1])])

    def half_pts(cx, cy, side):
        h = Point(cx, cy).buffer(Rh, resolution=96).intersection(stepped_region(cx, cy, Rh, side))
        return list(h.exterior.coords)[:-1]

    T = 8.0
    cxL, cyL = 92.0, 214.0 - Rh + 2
    cxR, cyR = 210.0, 186.0 - Rh + 2
    ptsL, ptsR = half_pts(cxL, cyL, "L"), half_pts(cxR, cyR, "R")
    halfL, halfR = [], []

    def stone(pts, d, face, edge, cutface, store):
        def put(ink, g):
            store.append((ink, g))
        cutfn = lambda n, m: cutface if (abs(n[0]) > 0.99 or abs(n[1]) > 0.99) else edge
        put(TELA, sweep(pts, *d).buffer(3.0))
        oblique(pts, d, None, cutfn, put)
        put(face, P(pts))

    stone(ptsL, (T, -T * 0.6), OW, G, G, halfL)
    stone(ptsR, (-T, -T * 0.6), G, OW, OW, halfR)
    # la cara del corte de cada mitad lleva una veta en tela: se ve que es piedra partida
    for ink, g in halfL + halfR:
        add(ink, g)

    # --- el vinculo: una cinta de plumilla lima, pocas curvas largas y seguras.
    #     Nace abajo a la izquierda, pasa por detras de la mitad clara, cae
    #     por delante de la oscura y remata en un bucle sobre el circulo.
    path_pts = smooth([(22, 240), (32, 150), (92, 102), (150, 150), (194, 228),
                       (262, 220), (282, 150), (252, 100), (206, 96), (176, 70), (184, 40)], 40)
    rib = nib(path_pts, angle=-50, wmax=21.0, wmin=1.8, taper=0.12, end_taper=0.12)
    add(L, rib)
    for ink, g in halfL:            # la mitad clara queda delante de la cinta
        add(ink, g)
    # en el bucle alto la cinta pasa por detras de la mitad oscura: la abraza
    for ink, g in halfR:
        add(ink, g.intersection(box(150, 0, 300, 128)))
    return A



# ================================================================ 06 UNFINISHED
def profile_fn(ctrl, n=200):
    pts = []
    for seg in ctrl:
        pts += bez(*seg, n=n)
    pts.sort(key=lambda p: p[1])
    ys = [p[1] for p in pts]
    rs = [p[0] for p in pts]

    def r(y):
        if y <= ys[0]:
            return rs[0]
        if y >= ys[-1]:
            return rs[-1]
        lo, hi = 0, len(ys) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if ys[m] <= y:
                lo = m
            else:
                hi = m
        t = (y - ys[lo]) / max(1e-9, ys[hi] - ys[lo])
        return rs[lo] + t * (rs[hi] - rs[lo])
    return r


def art_06():
    """Vasija al torno: base torneada y terminada (luz), arriba aun en bloques.
    El gesto: la espiral del giro, que sube abrazando lo terminado y se
    deshace al llegar a lo que falta. El marco tambien esta sin terminar."""
    A = Art()
    add, cut = A.add, A.cut
    CX, E = 150.0, 0.2

    # ---------------- plano 3: el giro (elipses amplias) y el marco incompleto
    for rx, ry, a0, a1 in ((138, 44, 190, 250), (138, 44, 292, 350), (124, 38, 160, 186), (124, 38, 354, 380)):
        add(G, arc_line(CX, 214, rx, ry, a0, a1, 1.6))
    t, ysplit = 1.6, 140.0
    add(G, box(0, ysplit, t, FH))
    add(G, box(FW - t, ysplit, FW, FH))
    add(G, box(0, FH - t, FW, FH))
    add(G, dashed([(t / 2, ysplit - 4), (t / 2, t / 2)], t, 6, 4))
    add(G, dashed([(FW - t / 2, ysplit - 4), (FW - t / 2, t / 2)], t, 6, 4))
    add(G, dashed([(t / 2, t / 2), (FW - t / 2, t / 2)], t, 6, 4))

    # ---------------- plano 2: el torno (cabezal en tambor y peana)
    add(G, P([(CX - 22, 236), (CX + 22, 236), (CX + 30, 268), (CX - 30, 268)]))
    cut(box(CX - 40, 252, CX + 40, 253.8))
    add(G, ellipse(CX, 272, 74, 9))
    add(OW, line(ell(CX, 272, 74, 9, 8, 172, 80), 1.8))
    cut(ellipse(CX, 268, 60, 5.5).difference(box(0, 0, 300, 266)))
    cylinder(add, cut, CX, 220, 82, 12, E=0.2)

    # ---------------- plano 1: la vasija (se dibuja aparte para poder tejer la espiral)
    V = Art()
    vadd, vcut = V.add, V.cut
    rF = profile_fn([((26, 218), (60, 212), (66, 172), (50, 140)), ((50, 140), (42, 126), (38, 118), (38, 110))])
    Y0, Y1 = 218.0, 110.0
    ys = [Y1 + (Y0 - Y1) * i / 160 for i in range(161)]

    def band_poly(s0, s1):
        left = [(CX + s0 * rF(y), y + E * rF(y) * math.sqrt(max(0, 1 - s0 * s0))) for y in ys]
        right = [(CX + s1 * rF(y), y + E * rF(y) * math.sqrt(max(0, 1 - s1 * s1))) for y in ys][::-1]
        return P(left + right)

    body = unary_union([band_poly(-1, 1), P(ell(CX, Y0, rF(Y0), E * rF(Y0), 0, 180, 80))]).buffer(0)
    vcut(body.buffer(2.6))
    vadd(OW, body)
    mid = band_poly(-0.18, 0.36)
    shd = band_poly(0.36, 0.84)
    vadd(G, mid.intersection(body))
    vcut(shd.intersection(body))
    vadd(G, band_poly(0.84, 1.0).intersection(body))
    lit = band_poly(-1.0, -0.18)
    yr = Y0 - 16
    while False:        # anillos de torneado: surco en la luz, linea en la sombra
        r = rF(yr)
        arc = line(ell(CX, yr, r, E * r, 4, 176, 120), 1.6)
        vcut(arc.intersection(lit.union(mid)).intersection(body.buffer(-2.0)))
        vadd(G, arc.intersection(shd).intersection(body.buffer(-2.0)))
        yr -= 19.0
    rr = rF(Y1)
    vadd(OW, ellipse(CX, Y1, rr, E * rr).difference(ellipse(CX, Y1, rr - 4.5, E * rr - 1.8)))

    # la parte de arriba: tres hiladas de bloques en bruto, la ultima incompleta
    courses = [(Y1, 17.0, 42.0, 8, 6.0, None), (Y1 - 17, 16.0, 37.0, 7, 20.0, None),
               (Y1 - 33, 15.0, 41.0, 7, 2.0, {1, 2})]
    blocks = []
    for yb, h, R, N, rot, keep in courses:
        yt = yb - h
        angs = [math.radians(rot + j * 360.0 / N) for j in range(N + 1)]
        vb = [(CX + R * math.cos(a), yb + E * R * math.sin(a)) for a in angs]
        vt = [(CX + R * math.cos(a), yt + E * R * math.sin(a)) for a in angs]
        if keep is None:
            tf = P(vt[:-1])
            vadd(G, tf.intersection(box(CX - R + 4, 0, CX + R - 12, 300)))
        else:
            pass
        for j in range(N):
            am = (angs[j] + angs[j + 1]) / 2
            if math.sin(am) <= 0.05 or (keep is not None and j not in keep):
                continue
            q = P([vt[j], vt[j + 1], vb[j + 1], vb[j]])
            if abs(vt[j + 1][0] - vt[j][0]) < 9.0:
                vadd(G, q)          # caras de canto estrechas: grafito liso, sin junta
                continue
            blocks.append(q)
            c = math.cos(am)
            if c < 0.4:
                vadd(G, q)
            else:
                vadd(G, ring(q, 1.8))
            vcut(ring(q, 0.9))
            if keep is not None:   # tapa de cada bloque suelto
                inner = [(CX + (R - 10) * math.cos(angs[k]), yt + E * (R - 10) * math.sin(angs[k])) for k in (j + 1, j)]
                tq = P([vt[j], vt[j + 1]] + inner).buffer(0)
                vadd(OW if c < -0.3 else G, tq)
                vcut(ring(tq, 0.9))
    vessel_items = V.items

    # la forma que viene: silueta futura en discontinuo, sobre la tela
    rT = profile_fn([((38, 110), (30, 96), (26, 82), (28, 70)), ((28, 70), (30, 58), (38, 46), (46, 38))])
    yy = [110 - i * 72 / 60 for i in range(61)]
    ghost = unary_union([dashed([(CX - rT(y) - 8, y) for y in yy], 1.6, 6, 4),
                         dashed([(CX + rT(y) + 8, y) for y in yy], 1.6, 6, 4),
                         dashed(ell(CX, 38, 54, E * 54, 0, 360, 220), 1.6, 6, 4)])
    add(G, ghost.difference(unary_union(blocks + [body]).buffer(2.8)).difference(box(0, 62, 300, 300)))

    # ---------------- el gesto: la cinta helicoidal del giro
    turns, a0 = 2.3, math.radians(150)
    n = 900
    samples = []
    for i in range(n + 1):
        tt = i / n
        y = 212 - 142 * tt
        th = a0 + 2 * math.pi * turns * tt
        yb_ = min(max(y, Y1), Y0)
        r = (rF(yb_) if y >= Y1 else 42.0) + 22 - 4 * tt
        w = 2.4 + 10.5 * math.sin(min(1.0, tt / 0.16) * math.pi / 2) * (1 - max(0.0, (tt - 0.55) / 0.45) ** 1.6)
        samples.append((CX + r * math.cos(th), y + 0.2 * r * math.sin(th), w, math.sin(th) > 0))
    runs, cur, cf = [], [], None
    for s in samples:
        if cf is None or s[3] == cf:
            cur.append(s)
        else:
            runs.append((cf, cur + [s]))
            cur = [s]
        cf = s[3]
    runs.append((cf, cur))

    def bandpoly(run):
        top = [(x, y - w / 2) for x, y, w, _ in run]
        bot = [(x, y + w / 2) for x, y, w, _ in run][::-1]
        return P(top + bot).buffer(0.9, join_style=1)
    for f, run in runs:          # cara interior, por detras de la vasija
        if not f:
            add(G, bandpoly(run))
    for ink, g in vessel_items:
        add(ink, g)
    for f, run in runs:          # cara exterior, por delante (con aire de tela)
        if f:
            bp = bandpoly(run)
            cut(bp.buffer(2.2))
            add(OW, bp)
    return A


# ================================================================ 07 BOUNDARY
def art_07():
    """Relieve de curvas de nivel en perspectiva: territorio propio (Off White)
    y entorno (Grafito), separados por un canal vacio en S. El gesto: la orilla
    propia trazada como una sola linea caligrafica. Dos mojones enfrentados."""
    A = Art()
    add, cut = A.add, A.cut
    Y0, SQ = 78.0, 0.56          # horizonte y aplastamiento del plano

    def proj(u, v, z=0.0):
        return (u, Y0 + v * SQ - z)

    def uc(v):                   # eje del canal
        return 152 + 26 * math.sin(v / 300 * 2 * math.pi * 0.85 + 0.5)
    HALF = 9.0

    # ---------------- plano 3: el mar al fondo (el canal llega al horizonte)
    for i, y in enumerate((Y0 + 2, Y0 + 7, Y0 + 13)):
        for x0, x1 in ((22 + i * 9, 120 - i * 6), (182 + i * 6, 278 - i * 9)):
            add(G, line([(x0, y), (x1, y)], 1.6, "round"))
    add(G, line([(14, Y0 - 3), (286, Y0 - 3)], 1.6, "round"))

    side_own = P([proj(-40, -40)] + [proj(uc(v) - HALF, v) for v in range(-40, 400, 4)] + [proj(-40, 400)])
    side_ext = P([proj(340, -40)] + [proj(uc(v) + HALF, v) for v in range(-40, 400, 4)] + [proj(340, 400)])

    def blob(cu, cv, R, ph):
        pts = []
        for k in range(221):
            th = -math.pi / 2 + 2 * math.pi * k / 220
            rr = R * (1 + 0.13 * math.sin(2 * th + ph) + 0.07 * math.sin(3 * th + 2 * ph))
            pts.append((cu + rr * math.cos(th), cv + rr * 0.92 * math.sin(th)))
        return pts

    def hill(cu, cv, R, n, dz, ink, side_plan, wmax, ph, shade=None):
        """Curvas de nivel elevadas; cada meseta tapa lo de atras (lineas ocultas)."""
        for i in range(n):
            r = R * (1 - i / n) ** 0.85
            z = i * dz
            plan = blob(cu, cv, r, ph + i * 0.18)
            scr = [proj(u, v, z) for u, v in plan]
            mesa = P(scr).intersection(side_plan)
            if mesa.is_empty:
                continue
            cut(mesa)
            if i == n - 1 and ink == OW:
                add(OW, mesa)                         # la cima, en luz plena
                continue
            if shade and i < n - 1:
                # ladera en sombra (cara media): la franja hasta la curva de arriba, al este
                r2 = R * (1 - (i + 1) / n) ** 0.85
                up = P([proj(u, v, (i + 1) * dz) for u, v in blob(cu, cv, r2, ph + (i + 1) * 0.18)])
                sx, sy = proj(cu, cv, n * dz)
                wedge = P([(sx, sy)] + [(sx + 400 * math.cos(math.radians(a)), sy + 400 * math.sin(math.radians(a)))
                                         for a in range(-35, 80, 4)])
                add(shade, mesa.difference(up.buffer(1.0)).intersection(wedge).buffer(-1.7).buffer(0))
            clipped = LineString(scr).intersection(side_plan.buffer(-3.0))
            parts = [clipped] if clipped.geom_type == "LineString" else list(getattr(clipped, "geoms", []))
            for prt in parts:
                if prt.geom_type == "LineString" and prt.length > 6:
                    add(ink, nib(list(prt.coords), angle=28, wmax=wmax, wmin=1.6, taper=0, end_taper=0))
        return

    own_plan = side_own
    ext_plan = side_ext
    # el entorno (detras, a la derecha) y luego lo propio (delante, a la izquierda)
    hill(240, 150, 108, 8, 8.6, G, ext_plan.buffer(-1.0), 3.2, 1.1)
    hill(70, 252, 128, 9, 9.0, OW, own_plan.buffer(-1.0), 3.6, 0.2)

    # ---------------- el canal: vacio (tela). Se garantiza el hueco
    chan = P([proj(uc(v) - HALF + 0.5, v) for v in range(-40, 400, 4)] +
             [proj(uc(v) + HALF - 0.5, v) for v in range(396, -44, -4)])
    cut(chan.intersection(box(0, Y0 + 14, 300, 300)))

    # ---------------- el gesto: la orilla propia, una linea caligrafica en S
    bank = [proj(uc(v) - HALF - 3.0, v) for v in range(30, 392, 3)]
    stroke_ = nib(bank, angle=-52, wmax=12.0, wmin=1.8, taper=0.22, end_taper=0.10)
    cut(stroke_.buffer(2.2))
    add(OW, stroke_)

    # ---------------- dos faros de bocana enfrentados, donde el canal llega al mar
    def beacon(v, side):
        s = -1 if side == "L" else 1
        x, y = proj(uc(v) + s * (HALF + 9), v)
        main, other = (OW, G) if side == "L" else (G, OW)
        body = P([(x - 6.5, y), (x + 6.5, y), (x + 4.2, y - 30), (x - 4.2, y - 30)])
        lamp = box(x - 3.6, y - 37, x + 3.6, y - 30)
        roof = P([(x - 5.8, y - 37), (x + 5.8, y - 37), (x, y - 44)])
        cut(unary_union([body, lamp, roof]).buffer(2.4))
        add(main, body)
        for yy in (y - 9, y - 20):                      # franjas del faro
            cut(box(x - 8, yy - 2.2, x + 8, yy + 2.2).intersection(body))
        sh = P([(x + s * 0.0, y), (x + s * 6.5, y), (x + s * 4.2, y - 30), (x + s * 0.0, y - 30)])
        add(other if side == "L" else main, sh.intersection(body).difference(unary_union(
            [box(x - 8, yy - 2.2, x + 8, yy + 2.2) for yy in (y - 9, y - 20)])))
        add(OW, lamp)
        cut(box(x - 1.0, y - 36, x + 1.0, y - 31))
        add(main, roof)
        # el haz de cada faro apunta al otro lado: dos trazos que no se tocan
        hx = x + s * 7
        beam = nib(smooth([(hx, y - 34), (hx + s * 14, y - 39), (hx + s * 30, y - 36)], 20),
                   angle=80, wmax=5.0, wmin=1.6, taper=0.0, end_taper=0.7)
        cut(ellipse(x, y + 0.6, 11, 2.4))
    beacon(46, "L")
    beacon(46, "R")

    # ---------------- marco A
    add(G, ring(box(0, 0, FW, FH), 1.6))
    return A


# ================================================================ 08 MENDED
THREAD = "#ACCF4E"  # marca interna del hilo: Lima en oscura, Charcoal en clara (se mapea al exportar)


def homography(src_pts, dst_pts):
    import numpy as np
    A_, b_ = [], []
    for (x, y), (u, v) in zip(src_pts, dst_pts):
        A_.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b_.append(u)
        A_.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b_.append(v)
    h = np.linalg.solve(np.array(A_, float), np.array(b_, float))
    H = list(h) + [1.0]

    def f(x, y):
        w = H[6] * x + H[7] * y + H[8]
        return ((H[0] * x + H[1] * y + H[2]) / w, (H[3] * x + H[4] * y + H[5]) / w)
    return f


def map_geom(g, f):
    from shapely.ops import transform
    return transform(lambda x, y, z=None: tuple(zip(*[f(a, b) for a, b in zip(x, y)])) if hasattr(x, "__len__") else f(x, y), g)


def art_08():
    """Patron de papel (delantero de camiseta) cortado y cosido con puntadas
    lima; el hilo sigue en un bucle amplio hasta la aguja. Mas fuerte en la costura."""
    A = Art()
    add, cut = A.add, A.cut
    PW, PH = 160.0, 190.0
    f = homography([(0, 0), (PW, 0), (PW, PH), (0, PH)],
                   [(84, 34), (236, 50), (250, 250), (44, 236)])
    M = lambda g: map_geom(g, f)  # noqa: E731

    # ---------------- plano 3: el carrete al fondo y la cinta metrica que cruza
    cylinder(add, cut, 46, 86, 25, 6, E=0.3, top_ink=G)                   # pestana de abajo
    cylinder(add, cut, 46, 62, 18, 26, E=0.3, top_ink=G)                  # hilo enrollado
    cut(line(ell(46, 75, 18, 5.4, 12, 168, 40), 1.6))
    cylinder(add, cut, 46, 56, 25, 6, E=0.3, top_ink=G)                   # pestana de arriba
    cut(ellipse(46, 56, 6, 1.8))
    tape_c = smooth([(-6, 168), (40, 150), (90, 178), (150, 262), (214, 276), (262, 246), (306, 226)], 30)
    tape = LineString(tape_c).buffer(7.0, cap_style=2, join_style=1)
    cut(tape.buffer(2.0))
    add(G, tape)
    L_ = LineString(tape_c)
    d = 4.0
    while d < L_.length - 4:   # marcas de la cinta: cortes de tela alternos largo/corto
        p0 = L_.interpolate(d)
        p1 = L_.interpolate(d + 0.5)
        tx, ty = p1.x - p0.x, p1.y - p0.y
        ln = math.hypot(tx, ty) or 1
        nx, ny = -ty / ln, tx / ln
        k = 4.6 if int(d / 6) % 5 == 0 else 2.6
        cut(line([(p0.x + nx * 7.2, p0.y + ny * 7.2), (p0.x + nx * (7.2 - k), p0.y + ny * (7.2 - k))], 1.6))
        d += 6.0

    # ---------------- plano 2: el patron (en plano: x 0..160, y 0..190)
    outline = shape("M 52 4 C 60 20 100 20 108 4 L 150 14 C 140 34 142 56 156 68 L 152 190 L 8 190 "
                    "L 4 68 C 18 56 20 34 10 14 Z")
    # corte diagonal recto con las dos partes desplazadas
    c0, c1 = (0, 104), (PW, 132)
    up = outline.intersection(P([(-10, -10), (PW + 10, -10), (PW + 10, c1[1] - 1.8), (-10, c0[1] - 1.8)]))
    lo = outline.intersection(P([(-10, c0[1] + 1.8), (PW + 10, c1[1] + 1.8), (PW + 10, PH + 10), (-10, PH + 10)]))
    # esquina del bajo doblada (se ve el reves)
    fold_a, fold_b = (122, 190), (152, 160)
    corner = P([fold_a, (170, 200), fold_b])
    lo = lo.difference(corner.buffer(0.01))
    lo_cut = affinity.translate(affinity.rotate(lo, -2.0, origin=(80, 150)), 2.5, 3.5)
    flap = affinity.affine_transform(corner.intersection(outline), [0, -1, -1, 0, 312, 312])  # reflejo sobre x+y=312
    flap = affinity.translate(affinity.rotate(flap, -2.0, origin=(80, 150)), 2.5, 3.5)
    fold_a2 = f(*affinity.translate(affinity.rotate(Point(fold_a), -2.0, origin=(80, 150)), 2.5, 3.5).coords[0])
    paper = unary_union([up, lo_cut])
    cut(M(paper.buffer(3.0)))
    # el papel esta levantado: su canto en sombra asoma abajo a la derecha
    for piece in (up, lo_cut):
        add(G, affinity.translate(M(piece), 2.4, 3.2))
    add(OW, M(up))
    add(OW, M(lo_cut))
    # linea de costura (margen) en discontinuo, y piquetes
    for piece in (up, lo_cut):
        inner = piece.buffer(-8.0, join_style=2)
        if not inner.is_empty:
            for pg in _polys_any(inner):
                cut(M(dashed(list(pg.exterior.coords), 1.6, 5, 3.5)))
    for (x, y, ang) in ((4, 80, 0), (156, 82, 180), (6, 160, 0), (154, 166, 180), (80, 190, 90)):
        slot = affinity.rotate(box(x - 0.1, y - 1.5, x + 6.5, y + 1.5), ang, origin=(x, y))
        cut(M(slot.intersection(outline.buffer(0.5)).buffer(0.01)))
    # pinza (dart) de patronaje en la pieza de abajo
    dart = unary_union([line([(46, 150), (56, 196)], 1.6), line([(66, 150), (56, 196)], 1.6)])
    dart = affinity.translate(affinity.rotate(dart, -2.0, origin=(80, 150)), 2.5, 3.5).intersection(lo_cut.buffer(-3))
    cut(M(dart))
    # sombra y reves de la esquina doblada
    add(TELA, M(affinity.translate(flap, 2.0, 2.5)))
    add(G, M(flap))

    # hilo de la tela (flecha) y rotulos
    gl = unary_union([line([(80, 36), (80, 98)], 1.8), P([(80, 30), (75.5, 40), (84.5, 40)]),
                      line([(80, 140), (80, 176)], 1.8), P([(80, 182), (75.5, 172), (84.5, 172)])])
    add(G, M(affinity.translate(gl, 0, 0)).difference(M(lo_cut.buffer(-0.01)).symmetric_difference(M(lo_cut))))
    t1 = text_geom("FRONT", "text", 6.0, 96, 62, 0.12)
    t2 = text_geom("CUT 1", "text", 6.0, 96, 76, 0.12)
    add(G, M(unary_union([t1, t2])))

    # ---------------- plano 1: las puntadas (gesto) y el hilo que sigue hasta la aguja
    stitches = []
    for i in range(7):
        t = (i + 0.7) / 7.6
        cx_, cy_ = c0[0] + (c1[0] - c0[0]) * t + 1.2, c0[1] + (c1[1] - c0[1]) * t + 1.6
        ang = math.degrees(math.atan2(c1[1] - c0[1], c1[0] - c0[0]))
        s = affinity.rotate(box(cx_ - 2.0, cy_ - 8.0, cx_ + 2.0, cy_ + 8.0), ang, origin=(cx_, cy_))
        stitches.append(s)
    st = M(unary_union(stitches))
    cut(st.buffer(1.8))
    add(L, st)
    # el hilo: nace en la ultima puntada, sube en un bucle amplio y entra por el ojo de la aguja
    end = f(c1[0] - 8, c1[1] - 6)
    thread = smooth([end, (262, 128), (282, 74), (252, 26), (198, 28), (172, 58), (196, 86), (236, 78), (268, 46)], 34)
    th = nib(thread, angle=-40, wmax=7.0, wmin=1.8, taper=0.0, end_taper=0.25)
    cut(th.buffer(1.8).difference(M(paper)))
    add(THREAD, th)
    # aguja (Off White con su cara en sombra) y su ojo
    # aguja grande: cuerpo afinado con punta roma, cara en sombra y ojo alargado
    ax, ay, bx, by = 232.0, 70.0, 286.0, 6.0
    ux, uy = (bx - ax), (by - ay)
    ln = math.hypot(ux, uy); ux, uy = ux / ln, uy / ln
    nx, ny = -uy, ux
    W0 = 3.2
    nd = P([(ax + nx * 0.8, ay + ny * 0.8), (bx + nx * W0, by + ny * W0), (bx - nx * W0, by - ny * W0),
            (ax - nx * 0.8, ay - ny * 0.8)]).buffer(0.9, join_style=1)
    eye = LineString([(bx - ux * 16, by - uy * 16), (bx - ux * 5, by - uy * 5)]).buffer(1.1)
    cut(nd.buffer(2.2))
    add(OW, nd)
    add(G, P([(ax, ay), (bx, by), (bx - nx * W0 * 1.2, by - ny * W0 * 1.2), (ax - nx, ay - ny)]).intersection(nd.buffer(-0.0)).difference(
        LineString([(ax, ay), (bx, by)]).buffer(0.9)))
    cut(eye)
    # el hilo pasa por el ojo: un tramo por delante y la cola al otro lado
    ex, ey = bx - ux * 10, by - uy * 10
    tail = nib(smooth([(ex, ey), (ex + 12, ey + 10), (ex + 9, ey + 30)], 20), angle=-40, wmax=5.0, wmin=1.8,
               taper=0.0, end_taper=0.6)
    cut(tail.buffer(1.6).difference(eye))
    add(THREAD, tail)
    return A

ARTS = {"06": art_06, "07": art_07, "08": art_08, "09": art_09}



# ================================================================ laminas v3
PIECES = {
    "06": ("06-unfinished", "UNFINISHED", "STILL TAKING SHAPE"),
    "07": ("07-boundary", "BOUNDARY", "THE LINE I DRAW"),
    "08": ("08-mended", "MENDED", "STRONGER AT THE SEAM"),
    "09": ("09-kindred", "KINDRED", "NO ONE IS BUILT ALONE"),
}
DARK = {THREAD: LIME}
LIGHT = {OW: CHARCOAL, THREAD: CHARCOAL}


def lamina(num, L):
    folder, title, cap = PIECES[num]
    sc = Scene(L.W, 10)
    fx, fy, fw, fh = L.field
    ARTS[num]().place(sc, fx, fy, L.k)
    lamina_base(sc, L, num, title, cap)
    return sc


def qa_inks(img, allowed):
    import numpy as np
    a = np.asarray(img)
    op = a[:, :, 3] == 255
    rgb = a[:, :, :3][op].reshape(-1, 3)
    u = {"#%02X%02X%02X" % tuple(x) for x in np.unique(rgb, axis=0)}
    return sorted(u - set(allowed))


def build(num, report):
    folder, title, cap = PIECES[num]
    out = os.path.join(ROOT, folder, "salida", "v3")
    os.makedirs(out, exist_ok=True)
    for tag, L in (("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))):
        base = lamina(num, L)
        for variant, mapping, allowed, bg in (("oscura", DARK, [OW, G, L_INK], CHARCOAL),
                                               ("clara", LIGHT, [CHARCOAL, G, L_INK], "#FFFFFF")):
            sc = base.recolor(mapping)
            stem = f"{folder}_espalda_{tag}_{variant}"
            write_svg(sc, os.path.join(out, stem + ".svg"))
            img = raster(sc)
            img.save(os.path.join(out, stem + ".png"), dpi=(DPI, DPI))
            r = qa(img)
            r["tintas_fuera_de_paleta"] = qa_inks(img, allowed)
            report[stem] = r
            if tag == "adulto-M":
                raster(sc, dpi=72, background=bg).convert("RGB").save(
                    os.path.join(out, stem + "-vista-previa.jpg"), quality=92)
        print(num, tag, "ok", flush=True)
    with open(os.path.join(out, "qa-v3.json"), "w", encoding="utf-8") as fh:
        json.dump({k: v for k, v in report.items() if k.startswith(folder)}, fh, indent=1, ensure_ascii=False)


L_INK = LIME

# ================================================================ salida
def preview(num, out, dpi=110):
    sc = Scene(FW, FH)
    ARTS[num]().place(sc, 0, 0, 1.0)
    img = raster(sc, dpi=dpi, background=CHARCOAL)
    img.convert("RGB").save(out, quality=92)
    print(out)


if __name__ == "__main__":
    if sys.argv[1] == "preview":
        num = sys.argv[2]
        out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ.get("TEMP", "."), f"prev-{num}.png")
        preview(num, out)
    elif sys.argv[1] == "build":
        rep = {}
        for num in sys.argv[2:]:
            build(num, rep)
