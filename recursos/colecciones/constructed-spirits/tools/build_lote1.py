"""Etapa 3 · primer lote (02, 04, 09, 10, 11) en vector.

Uso (desde constructed-spirits/):  python tools/build_lote1.py [02 04 09 10 11]
Salida en NN-nombre/salida/ con sufijo -v2. No toca archivos existentes sin -v2.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import *  # noqa
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity

ROOT = os.path.dirname(HERE)
LIGHT = {OFFWHITE: CHARCOAL}  # prenda clara: el protagonista pasa a Charcoal; grafito y lima se quedan


def sizes():
    return [("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))]


# ======================================================== 02 ASCEND
def ascend_art(sc, fx, fy, fw, fh, k, with_frame=True):
    """Escalera en zigzag de tres tramos (losas), terrazas sobre columnas y el
    umbral sin techo arriba: el marco se abre entre sus dos jambas.
    Gesto unico: las huellas de los peldanos en Off White (2 tintas)."""
    t = 1.5 if k >= 0.99 else 1.2
    ground = fy + fh - t
    rise, run = 15 * k, 22 * k
    T = 9 * k          # canto de losa
    tread = 3.2 * k    # huella (gesto)
    col = 7 * k
    X = lambda v: fx + v * k
    flights = []       # (x_inicio, y_inicio, direccion, peldanos)
    terraces = []      # (x0, x1, y)

    def flight(xa, ya, d, n):
        pts = [(xa, ya)]
        for i in range(n):
            pts.append((xa + d * i * run, ya - (i + 1) * rise))
            pts.append((xa + d * (i + 1) * run, ya - (i + 1) * rise))
        xe, ye = xa + d * n * run, ya - n * rise
        pts += [(xe, ye + T), (xa + d * run * 0.6, ya + T * 0.2)]
        slab = Polygon(pts).buffer(0)
        treads = []
        for i in range(n):
            x0 = min(xa + d * i * run, xa + d * (i + 1) * run)
            treads.append(rect(x0, ya - (i + 1) * rise, run, tread))
        return slab, treads, xe, ye

    # columnas primero (quedan detras)
    y1 = ground - 5 * rise
    y2 = ground - 10 * rise
    y3 = ground - 14 * rise
    for cx, ytop in ((X(206), y1), (X(36), y2), (X(262), y3)):
        sc.add(GRAPHITE, rect(cx, ytop, col, ground - ytop))
    # tramo 1: izquierda -> derecha desde el suelo
    s1, t1, xe, ye = flight(X(28), ground, 1, 5)
    # terraza 1
    L1 = rect(xe, ye, X(222) - xe, T)
    # tramo 2: derecha -> izquierda
    s2, t2, xe2, ye2 = flight(X(222), ye, -1, 5)
    L2 = rect(X(28), ye2, xe2 - X(28), T)
    # tramo 3: izquierda -> derecha hacia el umbral
    s3, t3, xe3, ye3 = flight(xe2, ye2, 1, 4)
    L3 = rect(xe3, ye3, X(272) - xe3, T)
    for g in (s1, s2, s3, L1, L2, L3):
        sc.add(GRAPHITE, g)
    # el umbral: dos jambas desde la terraza alta hasta el marco, sin dintel
    jx0, jx1 = X(210), X(262)
    for jx in (jx0, jx1):
        sc.add(GRAPHITE, rect(jx, fy, col, ye3 - fy))
    if with_frame:
        fr = frame(fx, fy, fw, fh, t)
        sc.add(GRAPHITE, fr.difference(rect(jx0 + col, fy - 1, jx1 - jx0 - col, t + 2)))
    # huellas y bordes de terraza: el recorrido en blanco
    for tr in t1 + t2 + t3:
        sc.add(OFFWHITE, tr)
    for L in (L1, L2, L3):
        x0, y0, x1, _ = L.bounds
        sc.add(OFFWHITE, rect(x0, y0, x1 - x0, tread))


def ascend_front(W=200.0):
    """Un tramo de escalera (losa) con sus huellas en blanco: el mismo gesto de la espalda."""
    sc = Scene(W, W)
    k = W / 200
    n, rise, run, T, tread = 4, 26 * k, 34 * k, 16 * k, 6 * k
    xa, ya = 20 * k, 150 * k
    pts = [(xa, ya)]
    for i in range(n):
        pts.append((xa + i * run, ya - (i + 1) * rise))
        pts.append((xa + (i + 1) * run, ya - (i + 1) * rise))
    xe, ye = xa + n * run, ya - n * rise
    pts += [(xe, ye + T), (xa + run * 0.6, ya + T * 0.2)]
    sc.add(GRAPHITE, Polygon(pts).buffer(0))
    for i in range(n):
        sc.add(OFFWHITE, rect(xa + i * run, ya - (i + 1) * rise, run, tread))
    return trim(sc)


# ======================================================== 04 THE GUARDIAN
def guardian_art(sc, fx, fy, fw, fh, k, with_frame=True, nucleus=True, buttress=True):
    t = 1.5
    if with_frame:
        sc.add(GRAPHITE, frame(fx, fy, fw, fh, t))
    cx = fx + fw / 2
    ground = fy + fh - 14 * k
    sc.add(GRAPHITE, hline(fx + 10 * k, fx + fw - 10 * k, ground + 1 * k, 2 * k))
    r_in, r_out = 64 * k, 108 * k
    spring = ground - 100 * k  # arranque del arco
    gap = 2.6 * k
    n = 7
    # dovelas
    for i in range(n):
        a0 = math.pi + i * math.pi / n
        a1 = math.pi + (i + 1) * math.pi / n
        ro = r_out + (10 * k if i == n // 2 else 0)
        pts = []
        steps = 24
        for j in range(steps + 1):
            a = a0 + (a1 - a0) * j / steps
            pts.append((cx + ro * math.cos(a), spring + ro * math.sin(a)))
        for j in range(steps, -1, -1):
            a = a0 + (a1 - a0) * j / steps
            pts.append((cx + r_in * math.cos(a), spring + r_in * math.sin(a)))
        v = Polygon(pts)
        if i == n // 2:
            # piedra clave: trapecio limpio y algo mas alto
            am = (a0 + a1) / 2
            half = (a1 - a0) / 2
            def P(r, a):
                return (cx + r * math.cos(a), spring + r * math.sin(a))
            v = Polygon([P(r_in, am - half), P(r_in, am + half), P(r_out + 10 * k, am + half), P(r_out + 10 * k, am - half)])
            sc.add(LIME, v)
        else:
            sc.add(OFFWHITE, v)
    # cortes radiales entre dovelas (tela)
    for i in range(1, n):
        a = math.pi + i * math.pi / n
        p0 = (cx + (r_in - 2) * math.cos(a), spring + (r_in - 2) * math.sin(a))
        p1 = (cx + (r_out + 16 * k) * math.cos(a), spring + (r_out + 16 * k) * math.sin(a))
        sc.add(TELA, stroke([p0, p1], gap))
    # jambas en hiladas
    jw = r_out - r_in
    courses = 3
    ch = (ground - spring) / courses
    for side in (-1, 1):
        x = cx - r_out if side < 0 else cx + r_in
        for c in range(courses):
            y = spring + c * ch
            sc.add(OFFWHITE, rect(x, y + gap / 2, jw, ch - gap))
    # contrafuertes (apoyo que reparte el peso): escalonados, grafito, por fuera de las jambas
    if buttress:
        for s in (-1, 1):
            inner = cx + s * r_out + s * 3 * k
            bw1, bw2 = 22 * k, 12 * k
            h1, h2 = 60 * k, 32 * k
            pts = [(inner, ground), (inner, ground - h1), (inner + s * bw2, ground - h1), (inner + s * bw2, ground - h2),
                   (inner + s * bw1, ground - h2), (inner + s * bw1, ground)]
            sc.add(GRAPHITE, Polygon(pts).buffer(0))
    # nucleo resguardado
    if nucleus:
        pw, ph = 40 * k, 9 * k
        sc.add(GRAPHITE, rect(cx - pw / 2, ground - ph, pw, ph))
        sc.add(OFFWHITE, circle(cx, ground - ph - 3 * k - 13 * k, 13 * k))


def guardian_front(W=200.0, nucleus=True):
    sc = Scene(W, W)
    k = W / 200
    cx, cy = 100 * k, 120 * k
    r_in, r_out = 40 * k, 74 * k
    # dos hombros curvos (mitades del arco sin la clave)
    half = math.pi / 7 / 2
    for a0, a1 in ((math.pi, 1.5 * math.pi - half), (1.5 * math.pi + half, 2 * math.pi)):
        pts = []
        for j in range(41):
            a = a0 + (a1 - a0) * j / 40
            pts.append((cx + r_out * math.cos(a), cy + r_out * math.sin(a)))
        for j in range(40, -1, -1):
            a = a0 + (a1 - a0) * j / 40
            pts.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
        g = Polygon(pts)
        sc.add(OFFWHITE, g)
    am = 1.5 * math.pi
    def P(r, a):
        return (cx + r * math.cos(a), cy + r * math.sin(a))
    g = 3 * k
    key = Polygon([P(r_in, am - half), P(r_in, am + half), P(r_out + 10 * k, am + half), P(r_out + 10 * k, am - half)])
    sc.add(LIME, key)
    for a in (am - half, am + half):
        sc.add(TELA, stroke([P(r_in - 2, a), P(r_out + 14 * k, a)], g))
    # pies del arco
    sc.add(OFFWHITE, rect(cx - r_out, cy, r_out - r_in, 26 * k))
    sc.add(OFFWHITE, rect(cx + r_in, cy, r_out - r_in, 26 * k))
    if nucleus:
        sc.add(OFFWHITE, circle(cx, cy + 12 * k, 11 * k))
    return trim(sc)


# ======================================================== 09 KINDRED
def kindred_cut(cx, cy, R, k):
    """Corte recto escalonado (3 escalones), monotono: nunca una S."""
    s = 13 * k
    ys = [cy - R - 5, cy - R * 0.42, cy + R * 0.0, cy + R * 0.42, cy + R + 5]
    xs = [cx - 1.5 * s, cx - 0.5 * s, cx + 0.5 * s, cx + 1.5 * s]
    pts = [(xs[0], ys[0]), (xs[0], ys[1]), (xs[1], ys[1]), (xs[1], ys[2]), (xs[2], ys[2]), (xs[2], ys[3]), (xs[3], ys[3]), (xs[3], ys[4])]
    return pts


def kindred_parts(cx, cy, R, k, joint):
    disc = circle(cx, cy, R)
    cut = kindred_cut(cx, cy, R, k)
    left_region = Polygon([(cx - R - 10, cy - R - 10)] + cut + [(cx - R - 10, cy + R + 10)])
    j = stroke(cut, joint).intersection(disc)
    left = disc.intersection(left_region).difference(j)
    right = disc.difference(left_region).difference(j)
    return left, right, j


def kindred_art(sc, fx, fy, fw, fh, k):
    cx, cy = fx + fw / 2, fy + fh / 2
    R = 95 * k
    left, right, j = kindred_parts(cx, cy, R, k, 4.2 * k if k >= 0.99 else max(3.2, 4.2 * k))
    sc.add(OFFWHITE, left)
    sc.add(GRAPHITE, right)
    sc.add(LIME, j)


def kindred_front(side="A", W=100.0, joint=2.6):
    sc = Scene(W, W)
    k = W / 200
    cx, cy, R = 100 * k, 100 * k, 95 * k
    left, right, j = kindred_parts(cx, cy, R, k, joint)
    # canto lima solo del lado que se lleva
    if side == "A":
        sc.add(OFFWHITE, left)
        jj = j.intersection(Polygon([(0, 0)] + kindred_cut(cx, cy, R, k) + [(0, W)]).buffer(joint / 2 + 0.01))
        sc.add(LIME, j)
    else:
        sc.add(GRAPHITE, right)
        sc.add(LIME, j)
    return trim(sc)


def kindred_cap(W=55.0):
    sc = Scene(W, W)
    k = W / 200
    left, right, j = kindred_parts(100 * k, 100 * k, 95 * k, k, 1.6)
    sc.add(OFFWHITE, left)
    sc.add(GRAPHITE, right)
    sc.add(LIME, j)
    return trim(sc)


# ======================================================== 10 SIGNAL
def signal_art(sc, fx, fy, fw, fh, k, cols=8, rows=8, chosen=(4, 5)):
    bw, bh = 12 * k, 20 * k
    gx = (fw - cols * bw) / (cols - 1)
    gy = (fh - rows * bh) / (rows - 1)
    for r in range(rows):
        for c in range(cols):
            x = fx + c * (bw + gx)
            y = fy + r * (bh + gy)
            if (r, c) == chosen:
                sc.add(LIME, rect(x + (bw + gx) / 2, y, bw, bh))
            else:
                sc.add(GRAPHITE, rect(x, y, bw, bh))


def signal_front(W=200.0, n=3):
    sc = Scene(W, W)
    k = W / 200
    bw, bh = 20 * k, 34 * k
    gx, gy = 40 * k, 16 * k
    for r in range(n):
        for c in range(n):
            x = c * (bw + gx)
            y = r * (bh + gy)
            if (r, c) == (1, 1):
                sc.add(LIME, rect(x + (bw + gx) / 2, y, bw, bh))
            else:
                sc.add(GRAPHITE, rect(x, y, bw, bh))
    return trim(sc)


# ======================================================== 11 LEAP
def leap_word(W, baseline, ground_t, gap_extra_em=-0.012):
    """LEAP a todo el ancho y el suelo cortado bajo el espacio E-A."""
    f = font("title")
    parts = []
    # componer letra a letra para controlar el espacio E-A
    glyphs = []
    x = 0.0
    for i, ch in enumerate("LEAP"):
        g = text_geom(ch, "title", 10, 0, 0)
        gx0, _, gx1, _ = g.bounds
        g = affinity.translate(g, x - gx0, 0)
        glyphs.append(g)
        adv = (gx1 - gx0)
        x += adv + (10 / f.cap) * (0.045 if i != 1 else 0.045 + gap_extra_em)
    word = unary_union(glyphs)
    minx, miny, maxx, maxy = word.bounds
    s = W / (maxx - minx)
    word = affinity.scale(word, s, s, origin=(minx, 0))
    glyphs = [affinity.scale(g, s, s, origin=(minx, 0)) for g in glyphs]
    dx = -word.bounds[0]
    word = affinity.translate(word, dx, baseline)
    glyphs = [affinity.translate(g, dx, baseline) for g in glyphs]
    e_right = glyphs[1].bounds[2]
    a_left = glyphs[2].bounds[0]
    return word, e_right, a_left


def leap_back(L):
    sc = Scene(L.W, 10)
    W = L.W
    k = L.k
    fx, fy, fw, fh = L.field
    # cabecera
    if not L.kids:
        sc.add(GRAPHITE, text_geom("CONSTRUCTED SPIRITS", "text", L.cap_small, 0, L.header_base, 0.12))
    sc.add(GRAPHITE, text_geom("11 / 12", "text", L.cap_small, W, L.header_base, 0.08, align="right"))
    sc.add(GRAPHITE, hline(0, W, L.header_rule_y, L.rule))
    # la palabra se apoya en el filete del titulo, que hace de suelo
    ground_y = fy + fh + 8 * k
    word, e_r, a_l = leap_word(W, 0, 3)
    h = word.bounds[3] - word.bounds[1]
    word = affinity.translate(word, 0, ground_y - 4.0 * k - word.bounds[3])
    sc.add(OFFWHITE, word)
    gt = 3.0 * k if k >= 0.99 else 2.2
    mid, gw = (e_r + a_l) / 2, 22 * k
    floor = hline(0, W, ground_y + gt / 2, gt).difference(rect(mid - gw / 2, ground_y - 5, gw, 10 + gt))
    sc.add(GRAPHITE, floor)
    y = ground_y + gt
    if not L.kids:
        base = y + 8 * k + L.cap_small
        sc.add(GRAPHITE, text_geom("BEFORE YOU FEEL READY", "text", L.cap_small, 0, base, 0.22))
        y = base
    sc.h = round(y + 1.2, 2)
    return sc


def leap_front(W=100.0, ground=2.0):
    sc = Scene(W, W)
    word, e_r, a_l = leap_word(W, 0, ground)
    word = affinity.translate(word, 0, -word.bounds[1])
    hgt = word.bounds[3]
    sc.add(OFFWHITE, word)
    gy = hgt + 0.08 * W * 0.5
    mid, gw = (e_r + a_l) / 2, W * 22 / 300
    floor = hline(0, W, gy + ground / 2, ground).difference(rect(mid - gw / 2, gy - 5, gw, 10 + ground))
    sc.add(GRAPHITE, floor)
    return trim(sc)


# ======================================================== util
def trim(sc, pad=0.0):
    g = unary_union([g for i, g in sc.items])
    minx, miny, maxx, maxy = g.bounds
    out = Scene(round(maxx - minx + 2 * pad, 3), round(maxy - miny + 2 * pad, 3))
    out.items = [(i, affinity.translate(gg, pad - minx, pad - miny)) for i, gg in sc.items]
    return out


def scale_scene(sc, W):
    k = W / sc.w
    out = Scene(round(sc.w * k, 3), round(sc.h * k, 3))
    out.items = [(i, affinity.scale(g, k, k, origin=(0, 0))) for i, g in sc.items]
    return out


def back(L, number, title, caption, art, **kw):
    sc = Scene(L.W, 10)
    fx, fy, fw, fh = L.field
    art(sc, fx, fy, fw, fh, L.k, **kw)
    lamina_base(sc, L, number, title, caption)
    return sc


PIECES = {
    "02": ("02-ascend", "ASCEND", "ELEVATION THROUGH DISCIPLINE"),
    "04": ("04-the-guardian", "THE GUARDIAN", "QUIET STRENGTH & EQUILIBRIUM"),
    "09": ("09-kindred", "KINDRED", "NO ONE IS BUILT ALONE"),
    "10": ("10-signal", "SIGNAL", "ONE CLEAR CHOICE"),
    "11": ("11-leap", "LEAP", "BEFORE YOU FEEL READY"),
}


def build(num, report):
    folder, title, cap = PIECES[num]
    out = os.path.join(ROOT, folder, "salida", "v2")
    for tag, L in sizes():
        if num == "02":
            sc = back(L, num, title, cap, ascend_art)
        elif num == "04":
            sc = back(L, num, title, cap, guardian_art)
        elif num == "09":
            sc = back(L, num, title, cap, kindred_art)
        elif num == "10":
            sc = back(L, num, title, cap, signal_art)
        elif num == "11":
            sc = leap_back(L)
        export(sc, out, f"1-espalda-{tag}", None, report, LIGHT)
    if num == "02":
        f = ascend_front(200)
        export(f, out, "2-frente-20cm", None, report, LIGHT)
        export(scale_scene(ascend_front(200), 100), out, "3-emblema-pecho-10cm", None, report, LIGHT)
        export(scale_scene(ascend_front(200), 55), out, "4-emblema-gorra-5_5cm", None, report, LIGHT)
    if num == "04":
        export(guardian_front(200), out, "2-frente-20cm", None, report, LIGHT)
        export(scale_scene(guardian_front(200), 100), out, "3-emblema-pecho-10cm", None, report, LIGHT)
        export(scale_scene(guardian_front(200, nucleus=True), 55), out, "4-emblema-gorra-5_5cm", None, report, LIGHT)
    if num == "09":
        export(kindred_front("A", 100), out, "2-frente-A-pecho-10cm", None, report, LIGHT)
        export(kindred_front("B", 100), out, "2-frente-B-pecho-10cm", None, report, LIGHT)
        export(kindred_cap(55), out, "4-emblema-gorra-5_5cm", None, report, LIGHT)
    if num == "10":
        export(signal_front(200), out, "2-frente-20cm", None, report, LIGHT)
        export(scale_scene(signal_front(200), 100), out, "3-emblema-pecho-10cm", None, report, LIGHT)
        export(scale_scene(signal_front(200), 55), out, "4-emblema-gorra-5_5cm", None, report, LIGHT)
    if num == "11":
        export(leap_front(100, 2.0), out, "3-emblema-pecho-10cm", None, report, LIGHT)
        export(leap_front(60, 1.6), out, "4-emblema-gorra-6cm", None, report, LIGHT)


def quick(num, outdir):
    folder, title, cap = PIECES[num]
    L = Layout(300)
    art = {"02": ascend_art, "04": guardian_art, "09": kindred_art, "10": signal_art}.get(num)
    sc = leap_back(L) if num == "11" else back(L, num, title, cap, art)
    rasterize(sc, dpi=60, background=CHARCOAL).convert("RGB").save(os.path.join(outdir, f"q{num}.jpg"))
    fr = {"02": lambda: ascend_front(200), "04": lambda: guardian_front(200), "09": lambda: kindred_front("A", 100),
          "10": lambda: signal_front(200), "11": lambda: leap_front(100)}[num]()
    rasterize(fr, dpi=60, background=CHARCOAL).convert("RGB").save(os.path.join(outdir, f"q{num}-frente.jpg"))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--quick"]:
        for n in sys.argv[3:]:
            quick(n, sys.argv[2])
        sys.exit(0)
    nums = sys.argv[1:] or list(PIECES)
    rep = {}
    for n in nums:
        r = {}
        build(n, r)
        rep[n] = r
        print(n, json.dumps(r, ensure_ascii=False)[:2000])
    with open(os.path.join(ROOT, "tools", "qa-lote1.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
