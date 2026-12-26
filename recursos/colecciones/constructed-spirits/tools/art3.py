"""Utilidades de ilustracion v3 (escenas con volumen) sobre lamina.py.

Todo en mm del campo de la lamina (300 x 290 en adulto). Perspectiva real con
una camara simple (verticales verticales), curvas Bezier, rayado recortado y
trazos de grosor variable. Sin degradados: cada valor es una tinta plana.
"""
from __future__ import annotations

import math

from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Polygon, box, Point
from shapely.ops import unary_union


# ---------------------------------------------------------------- camara
class Cam:
    """Camara con eje vertical fijo (2 puntos de fuga, verticales rectas).

    pos: (x, y, z) en metros, y hacia arriba. yaw en grados: 0 mira hacia -z.
    f: focal. shift: (u0, v0) en mm, desplazamiento de lente. scale: mm por unidad.
    """

    def __init__(self, pos, yaw, f=1.0, scale=100.0, shift=(150.0, 145.0), pitch=0.0):
        self.c = pos
        a = math.radians(yaw)
        self.r = (math.cos(a), 0.0, math.sin(a))
        self.d = (math.sin(a), 0.0, -math.cos(a))
        p = math.radians(pitch)
        # pitch opcional (3 puntos de fuga): rota up/forward
        up = (0.0, 1.0, 0.0)
        self.up = tuple(math.cos(p) * u + math.sin(p) * dd for u, dd in zip(up, self.d))
        self.d = tuple(-math.sin(p) * u + math.cos(p) * dd for u, dd in zip(up, self.d))
        self.f = f
        self.s = scale
        self.shift = shift

    def __call__(self, p):
        v = (p[0] - self.c[0], p[1] - self.c[1], p[2] - self.c[2])
        X = sum(a * b for a, b in zip(v, self.r))
        Y = sum(a * b for a, b in zip(v, self.up))
        Z = sum(a * b for a, b in zip(v, self.d))
        Z = max(Z, 1e-6)
        return (self.shift[0] + self.s * self.f * X / Z, self.shift[1] - self.s * self.f * Y / Z)

    def quad(self, pts):
        return Polygon([self(p) for p in pts]).buffer(0)


# ---------------------------------------------------------------- curvas
def bez(p0, p1, p2, p3, n=32):
    out = []
    for i in range(n + 1):
        t = i / n
        m = 1 - t
        out.append((m ** 3 * p0[0] + 3 * m * m * t * p1[0] + 3 * m * t * t * p2[0] + t ** 3 * p3[0],
                    m ** 3 * p0[1] + 3 * m * m * t * p1[1] + 3 * m * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def path(start, segs, n=32):
    """segs: lista de ('L', p) o ('C', c1, c2, p). Devuelve puntos."""
    pts = [start]
    cur = start
    for s in segs:
        if s[0] == "L":
            pts.append(s[1])
            cur = s[1]
        else:
            pts += bez(cur, s[1], s[2], s[3], n)[1:]
            cur = s[3]
    return pts


def shape(start, segs, n=32):
    return Polygon(path(start, segs, n)).buffer(0)


def smooth_closed(pts, n=16, tension=0.5):
    """Catmull-Rom cerrado -> poligono suave."""
    out = []
    N = len(pts)
    for i in range(N):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % N], pts[(i + 2) % N]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        out += bez(p1, c1, c2, p2, n)[:-1]
    return Polygon(out).buffer(0)


def smooth_open(pts, n=16, tension=0.5):
    out = []
    N = len(pts)
    for i in range(N - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < N else pts[i + 1]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        out += bez(p1, c1, c2, p2, n)[:-1]
    out.append(pts[-1])
    return out


def taper(pts, w0, w1, cap0=True, cap1=True):
    """Trazo de grosor variable a lo largo de una polilinea (w0 -> w1)."""
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] or 1
    left, right = [], []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = (w0 + (w1 - w0) * L[i] / tot) / 2
        left.append((p[0] + nx * w, p[1] + ny * w))
        right.append((p[0] - nx * w, p[1] - ny * w))
    g = Polygon(left + right[::-1]).buffer(0)
    parts = [g]
    if cap0:
        parts.append(Point(pts[0]).buffer(w0 / 2, 32))
    if cap1:
        parts.append(Point(pts[-1]).buffer(w1 / 2, 32))
    return unary_union(parts)


def densify(pts, step=0.8):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        n = max(1, int(d / step))
        for i in range(1, n + 1):
            t = i / n
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def nib_widths(pts, wmin, wmax, nib_deg=35.0, end0=None, end1=None, ramp=0.10, scale=None):
    """Grosor de pluma ancha: depende del angulo del trazo respecto a la pluma.
    end0/end1: grosor minimo de los extremos (romos). scale: funcion t->factor."""
    n = len(pts)
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] or 1
    nib = math.radians(nib_deg)
    ws = []
    for i in range(n):
        a = pts[max(0, i - 2)]
        b = pts[min(n - 1, i + 2)]
        th = math.atan2(b[1] - a[1], b[0] - a[0])
        w = wmin + (wmax - wmin) * abs(math.sin(th - nib))
        t = L[i] / tot
        if scale:
            w *= scale(t)
        if end0 is not None and t < ramp:
            w = end0 + (w - end0) * (t / ramp)
        if end1 is not None and t > 1 - ramp:
            w = end1 + (w - end1) * ((1 - t) / ramp)
        ws.append(w)
    # suavizado de grosores
    sm = ws[:]
    for _ in range(6):
        sm = [sm[0]] + [(sm[i - 1] + 2 * sm[i] + sm[i + 1]) / 4 for i in range(1, n - 1)] + [sm[-1]]
    return sm


def ribbon(pts, ws, cap=True):
    """Cinta rellena de grosor variable ws[i] (contorno relleno, no stroke)."""
    n = len(pts)
    left, right = [], []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = ws[i] / 2
        left.append((p[0] + nx * w, p[1] + ny * w))
        right.append((p[0] - nx * w, p[1] - ny * w))
    # cada tramo por separado y unidos: evita autointersecciones invalidas
    quads = []
    for i in range(n - 1):
        q = Polygon([left[i], left[i + 1], right[i + 1], right[i]])
        if not q.is_valid:
            q = q.buffer(0)
        quads.append(q.buffer(0.05))
    g = unary_union(quads)
    if cap:
        g = unary_union([g, Point(pts[0]).buffer(ws[0] / 2, 24), Point(pts[-1]).buffer(ws[-1] / 2, 24)])
    return g


def ribbon_crossed(pts, ws, overs, gap=1.6):
    """Cinta con cruces: overs = [(i0, i1)] tramos que pasan por encima.
    Devuelve (debajo, junta_tela, encima)."""
    whole = ribbon(pts, ws)
    over = unary_union([ribbon(pts[a:b + 1], ws[a:b + 1], cap=False) for a, b in overs])
    k = 6
    ends = unary_union([ribbon(pts[max(0, a - k):a + k], ws[max(0, a - k):a + k], cap=False) for a, b in overs] +
                       [ribbon(pts[b - k:b + k], ws[b - k:b + k], cap=False) for a, b in overs])
    joint = over.buffer(gap).difference(over).difference(ends.buffer(0.3))
    return whole, joint, over


def line(pts, t, cap="flat"):
    return LineString(pts).buffer(t / 2, cap_style={"flat": 2, "round": 1, "square": 3}[cap], join_style=2,
                                  mitre_limit=3)


# ---------------------------------------------------------------- textura
def hatch(region, angle_deg, spacing, width, offset=0.0):
    """Rayado de lineas paralelas (width de tinta, spacing = paso) recortado a region."""
    if region.is_empty:
        return Polygon()
    minx, miny, maxx, maxy = region.bounds
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    R = math.hypot(maxx - minx, maxy - miny)
    lines = []
    n = int(R * 2 / spacing) + 2
    for i in range(n):
        y = cy - R + i * spacing + offset
        lines.append(box(cx - R, y - width / 2, cx + R, y + width / 2))
    g = unary_union(lines)
    g = affinity.rotate(g, angle_deg, origin=(cx, cy))
    return g.intersection(region)


def hatch_lines(region, lines_pts, width):
    """Rayado siguiendo polilineas dadas (p. ej. surcos en perspectiva)."""
    g = unary_union([line(p, width) for p in lines_pts])
    return g.intersection(region)


def clean(g, r=0.6):
    """Quita astillas por debajo de 2r mm (apertura morfologica)."""
    if g.is_empty:
        return g
    return g.buffer(-r, join_style=2).buffer(r, join_style=2)


def ellipse(cx, cy, rx, ry, rot=0.0):
    e = affinity.scale(Point(0, 0).buffer(1, 128), rx, ry)
    e = affinity.rotate(e, rot, origin=(0, 0))
    return affinity.translate(e, cx, cy)
