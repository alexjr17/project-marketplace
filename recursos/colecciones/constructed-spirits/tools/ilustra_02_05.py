"""Motor de ilustracion a mano para las laminas v3 (02-05) de CONSTRUCTED SPIRITS.

Todo en milimetros sobre el campo de la lamina (300 x 290 en adulto M).
- path("M x y C ... L ... Z"): curvas Bezier escritas a mano -> poligono.
- ribbon(): trazo de grosor variable con remates planos (>= 1,4 mm).
- hatch(): rayado paralelo grueso recortado a una forma (textura DTF).
- Cam: camara 3D con perspectiva real; prism/face proyectan volumenes.
Las tintas se resuelven con lamina.Scene (lo de arriba recorta lo de abajo).
"""
from __future__ import annotations

import math
import re

import numpy as np
from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union

MIN_POS = 1.4   # linea positiva minima (mm, adulto)
MIN_NEG = 1.5   # hueco minimo


# ------------------------------------------------------------------ 2D
def _bez3(p0, p1, p2, p3, n):
    out = []
    for i in range(1, n + 1):
        t = i / n
        mt = 1 - t
        out.append((mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
                    mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def _bez2(p0, p1, p2, n):
    out = []
    for i in range(1, n + 1):
        t = i / n
        mt = 1 - t
        out.append((mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0],
                    mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]))
    return out


def path_pts(d, n=28):
    """Puntos de un path absoluto (M L H V C S Q Z). Devuelve lista de subpaths."""
    toks = re.findall(r"[MLHVCSQZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    subs, cur, i, cmd = [], [], 0, None
    last_c = None

    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v

    while i < len(toks):
        t = toks[i]
        if re.match(r"[A-Z]", t):
            cmd = t; i += 1
            if cmd == "Z":
                if cur:
                    subs.append(cur)
                cur = []
                continue
        if cmd == "M":
            if cur:
                subs.append(cur)
            cur = [(num(), num())]; cmd = "L"; last_c = None
        elif cmd == "L":
            cur.append((num(), num())); last_c = None
        elif cmd == "H":
            cur.append((num(), cur[-1][1])); last_c = None
        elif cmd == "V":
            cur.append((cur[-1][0], num())); last_c = None
        elif cmd == "C":
            p1 = (num(), num()); p2 = (num(), num()); p3 = (num(), num())
            cur += _bez3(cur[-1], p1, p2, p3, n); last_c = p2
        elif cmd == "S":
            p0 = cur[-1]
            p1 = (2 * p0[0] - last_c[0], 2 * p0[1] - last_c[1]) if last_c else p0
            p2 = (num(), num()); p3 = (num(), num())
            cur += _bez3(p0, p1, p2, p3, n); last_c = p2
        elif cmd == "Q":
            p1 = (num(), num()); p2 = (num(), num())
            cur += _bez2(cur[-1], p1, p2, n); last_c = None
        else:
            raise ValueError(cmd)
    if cur:
        subs.append(cur)
    return subs


def path(d, n=28):
    """Path cerrado -> poligono (subpaths con regla par-impar)."""
    g = Polygon()
    for s in path_pts(d, n):
        if len(s) >= 3:
            p = Polygon(s)
            if not p.is_valid:
                p = p.buffer(0)
            g = g.symmetric_difference(p)
    return g


def polyline(d, n=40):
    """Path abierto -> lista de puntos (primer subpath)."""
    return path_pts(d, n)[0]


def resample(pts, step=0.6):
    ls = LineString(pts)
    L = ls.length
    k = max(2, int(L / step))
    return [ls.interpolate(L * i / k).coords[0] for i in range(k + 1)]


def ribbon(pts, w0, w1=None, wfun=None, step=0.6, minw=MIN_POS):
    """Trazo de grosor variable con remates planos. wfun(t)->ancho si se da."""
    pts = resample(pts, step)
    n = len(pts)
    if w1 is None:
        w1 = w0
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        t = i / (n - 1)
        w = wfun(t) if wfun else w0 + (w1 - w0) * t
        w = max(w, minw)
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        L.append((x + nx * w / 2, y + ny * w / 2))
        R.append((x - nx * w / 2, y - ny * w / 2))
    g = Polygon(L + R[::-1])
    return g if g.is_valid else g.buffer(0)


def line(pts, w):
    return LineString(pts).buffer(w / 2, cap_style=2, join_style=2, mitre_limit=3)


def arc_pts(cx, cy, r, a0, a1, n=120):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def ring(cx, cy, r, w, a0=0, a1=360):
    if abs(a1 - a0) >= 360:
        return Point(cx, cy).buffer(r + w / 2, 256).difference(Point(cx, cy).buffer(r - w / 2, 256))
    return line(arc_pts(cx, cy, r, a0, a1), w)


def hatch(shape, angle=0.0, w=1.6, gap=2.0, offset=0.0):
    """Rayado paralelo recortado a shape. angle en grados (0 = horizontal)."""
    if shape.is_empty:
        return Polygon()
    minx, miny, maxx, maxy = shape.bounds
    cx, cy = (minx + maxx) / 2, (miny + maxy) / 2
    R = math.hypot(maxx - minx, maxy - miny) / 2 + 5
    lines = []
    p = w + gap
    y = -R + (offset % p)
    while y < R:
        lines.append(box(-R, y, R, y + w))
        y += p
    g = unary_union(lines)
    g = affinity.rotate(g, angle, origin=(0, 0))
    g = affinity.translate(g, cx, cy)
    return clean(g.intersection(shape))


def clean(g, minw=MIN_POS):
    """Quita astillas por debajo del minimo (apertura morfologica)."""
    if g.is_empty:
        return g
    r = minw / 2 * 0.98
    return g.buffer(-r, join_style=2, mitre_limit=3).buffer(r, join_style=2, mitre_limit=3)


def gap_cut(g, w=MIN_NEG):
    """Contorno hueco (junta de tela) alrededor de g."""
    return g.buffer(w, join_style=2, mitre_limit=3)


def tx(g, dx=0, dy=0, s=1.0, ox=0, oy=0):
    if s != 1.0:
        g = affinity.scale(g, s, s, origin=(ox, oy))
    return affinity.translate(g, dx, dy)


# ------------------------------------------------------------------ 3D
def _v(a):
    return np.asarray(a, dtype=float)


def _norm(a):
    a = _v(a)
    return a / (np.linalg.norm(a) or 1)


class Cam:
    """Camara perspectiva. Mundo z arriba. Pantalla en mm, y hacia abajo."""

    def __init__(self, eye, target, focal, cx, cy):
        self.e = _v(eye)
        f = _norm(_v(target) - self.e)
        r = _norm(np.cross(f, (0, 0, 1)))
        u = np.cross(r, f)
        self.f, self.r, self.u = f, r, u
        self.F, self.cx, self.cy = focal, cx, cy

    def p(self, P):
        d = _v(P) - self.e
        z = d @ self.f
        return (self.cx + self.F * (d @ self.r) / z, self.cy - self.F * (d @ self.u) / z)

    def depth(self, P):
        return float(np.linalg.norm(_v(P) - self.e))

    def zc(self, P):
        return float((_v(P) - self.e) @ self.f)

    def poly(self, pts3, near=0.5):
        # recorte contra el plano cercano (Sutherland-Hodgman)
        pts = [_v(P) for P in pts3]
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            za, zb = self.zc(a) - near, self.zc(b) - near
            if za >= 0:
                out.append(a)
            if (za >= 0) != (zb >= 0):
                t = za / (za - zb)
                out.append(a + (b - a) * t)
        if len(out) < 3:
            return Polygon()
        g = Polygon([self.p(P) for P in out])
        return g if g.is_valid else g.buffer(0)

    def visible(self, pts3, normal):
        c = np.mean([_v(P) for P in pts3], axis=0)
        return float(_v(normal) @ (self.e - c)) > 1e-9


def face_normal(pts3):
    """Normal de Newell: robusta con poligonos curvos o concavos."""
    n = np.zeros(3)
    P = [_v(p) for p in pts3]
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        n += np.array([(a[1] - b[1]) * (a[2] + b[2]), (a[2] - b[2]) * (a[0] + b[0]), (a[0] - b[0]) * (a[1] + b[1])])
    return _norm(n)


def box3(x0, y0, z0, x1, y1, z1):
    """Caras de una caja con normales hacia fuera: dict nombre -> (pts, normal)."""
    P = lambda x, y, z: (x, y, z)
    return {
        "top": ([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], (0, 0, 1)),
        "bottom": ([P(x0, y0, z0), P(x0, y1, z0), P(x1, y1, z0), P(x1, y0, z0)], (0, 0, -1)),
        "front": ([P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1)], (0, -1, 0)),
        "back": ([P(x0, y1, z0), P(x0, y1, z1), P(x1, y1, z1), P(x1, y1, z0)], (0, 1, 0)),
        "left": ([P(x0, y0, z0), P(x0, y0, z1), P(x0, y1, z1), P(x0, y1, z0)], (-1, 0, 0)),
        "right": ([P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], (1, 0, 0)),
    }


def draw_box(sc, cam, b, inks, hatches=None):
    """Pinta las caras visibles de una caja. inks: nombre -> tinta (o None=tela).
    hatches: nombre -> (tinta, angulo, w, gap) rayado encima de la cara."""
    faces = box3(*b)
    out = {}
    for name, (pts, n) in faces.items():
        if not cam.visible(pts, n) or name not in inks:
            continue
        g = cam.poly(pts)
        sc.add(inks[name], g)
        out[name] = g
        if hatches and name in hatches:
            ink, ang, w, gp = hatches[name]
            sc.add(ink, hatch(g, ang, w, gp))
    return out


# ------------------------------------------------------------------ solidos genericos
def classify(n):
    n = _v(n)
    i = int(np.argmax(np.abs(n)))
    if i == 2:
        return "top" if n[2] > 0 else "bottom"
    if i == 1:
        return "back" if n[1] > 0 else "front"
    return "right" if n[0] > 0 else "left"


class Solid:
    """Solido como lista de caras (pts3). style: clase -> (tinta, rayado o None)."""

    def __init__(self, faces, style, order=None, extra=None):
        self.faces = faces
        self.style = style
        self.order = order
        self.extra = extra or []  # [(pts3, tinta)] calcos sobre caras (bordes de luz)


def prism_x(profile, x0, x1):
    """Perfil (y, z) antihorario visto desde +x, extruido de x0 a x1."""
    pr = list(profile)
    # orientar antihorario en (y,z)
    a = sum(y1 * z2 - y2 * z1 for (y1, z1), (y2, z2) in zip(pr, pr[1:] + pr[:1]))
    if a < 0:
        pr = pr[::-1]
    faces = [[(x1, y, z) for y, z in pr], [(x0, y, z) for y, z in pr[::-1]]]
    for (ya, za), (yb, zb) in zip(pr, pr[1:] + pr[:1]):
        faces.append([(x0, ya, za), (x0, yb, zb), (x1, yb, zb), (x1, ya, za)])
    return faces


def prism_y(profile, y0, y1):
    """Perfil (x, z) antihorario visto desde -y, extruido de y0 a y1."""
    pr = list(profile)
    a = sum(x1 * z2 - x2 * z1 for (x1, z1), (x2, z2) in zip(pr, pr[1:] + pr[:1]))
    if a < 0:
        pr = pr[::-1]
    faces = [[(x, y0, z) for x, z in pr], [(x, y1, z) for x, z in pr[::-1]]]
    for (xa, za), (xb, zb) in zip(pr, pr[1:] + pr[:1]):
        faces.append([(xa, y1, za), (xb, y1, zb), (xb, y0, zb), (xa, y0, za)])
    return faces


def box_faces(x0, y0, z0, x1, y1, z1):
    return [f for f, n in box3(x0, y0, z0, x1, y1, z1).values()]


def render(sc, cam, solids, key=None):
    """Pinta solidos de lejos a cerca; dentro de cada uno, caras de lejos a cerca."""
    def sdepth(so):
        if so.order is not None:
            return so.order
        pts = [P for f in so.faces for P in f]
        return -cam.depth(np.mean([_v(P) for P in pts], axis=0))

    out = []
    for so in sorted(solids, key=sdepth):
        fs = []
        for f in so.faces:
            n = face_normal(f)
            if not cam.visible(f, n):
                continue
            c = classify(n)
            if c not in so.style:
                continue
            fs.append((-cam.depth(np.mean([_v(P) for P in f], axis=0)), f, c))
        fs.sort(key=lambda t: t[0])
        for _, f, c in fs:
            ink, ht = so.style[c]
            g = cam.poly(f)
            if g.is_empty:
                continue
            sc.add(ink, g)
            if ht:
                hink, ang, w, gp = ht
                sc.add(hink, hatch(g, ang, w, gp))
        for f, ink in so.extra:
            sc.add(ink, cam.poly(f))
        out.append(so)
    return out


# ------------------------------------------------------------------ raster seguro
def rasterize_safe(scene, dpi=300, background=None):
    """Como lamina.rasterize, pero pinta los poligonos de mayor a menor area para
    que el hueco de un contenedor no borre las islas que hay dentro."""
    from PIL import Image, ImageDraw
    from lamina import _polys
    px = dpi / 25.4
    W, H = round(scene.w * px), round(scene.h * px)
    img = Image.new("RGBA", (W, H), background or (0, 0, 0, 0))
    for ink, g in scene.resolve().items():
        mask = Image.new("1", (W, H), 0)
        dr = ImageDraw.Draw(mask)
        for p in sorted(_polys(g), key=lambda p: -Polygon(p.exterior).area):
            dr.polygon([(x * px, y * px) for x, y in p.exterior.coords], fill=1)
            for r in p.interiors:
                dr.polygon([(x * px, y * px) for x, y in r.coords], fill=0)
        img.paste(Image.new("RGBA", (W, H), ink), (0, 0), mask)
    return img


# ------------------------------------------------------------------ gesto caligrafico
def catmull(pts, n=24, closed=False):
    """Curva suave (Catmull-Rom centripeta aproximada) que pasa por pts."""
    P = [np.asarray(p, float) for p in pts]
    if len(P) < 3:
        return [tuple(p) for p in P]
    P = [P[0] - (P[1] - P[0])] + P + [P[-1] + (P[-1] - P[-2])]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            q = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)
            out.append(tuple(q))
    out.append(tuple(P[-2]))
    return out


def nib(pts, angle=35.0, wmax=9.0, wmin=1.8, taper=(0.06, 0.08), end_w=1.8, step=0.5, power=1.0):
    """Trazo de plumilla ancha: el grosor depende de la direccion respecto al
    angulo de la plumilla (grueso-fino caligrafico). Remates romos >= end_w."""
    pts = resample(pts, step)
    n = len(pts)
    a = math.radians(angle)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        p = pts[max(0, i - 1)]; q = pts[min(n - 1, i + 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        ln = math.hypot(dx, dy) or 1
        th = math.atan2(dy, dx)
        w = wmin + (wmax - wmin) * abs(math.sin(th - a)) ** power
        t = i / (n - 1)
        if t < taper[0]:
            w = end_w + (w - end_w) * (t / taper[0])
        elif t > 1 - taper[1]:
            w = end_w + (w - end_w) * ((1 - t) / taper[1])
        w = max(w, MIN_POS)
        nx, ny = -dy / ln, dx / ln
        L.append((x + nx * w / 2, y + ny * w / 2))
        R.append((x - nx * w / 2, y - ny * w / 2))
    # union de cuadrilateros: robusto con bucles que se cruzan
    quads = [Polygon([L[i], L[i + 1], R[i + 1], R[i]]).buffer(0) for i in range(n - 1)]
    return clean(unary_union(quads).buffer(0.05).buffer(-0.05))


def paint(sc, cam, faces):
    """faces: [(pts3, tinta, rayado|None)]. Culling y orden por profundidad global."""
    fs = []
    for f, ink, ht in faces:
        n = face_normal(f)
        if not cam.visible(f, n):
            continue
        fs.append((-cam.depth(np.mean([_v(P) for P in f], axis=0)), f, ink, ht))
    fs.sort(key=lambda t: t[0])
    for _, f, ink, ht in fs:
        g = cam.poly(f)
        if g.is_empty:
            continue
        sc.add(ink, g)
        if ht:
            hink, ang, w, gp = ht
            sc.add(hink, hatch(g, ang, w, gp))
