"""Etapa 3 · v3 ilustrada a mano: 02 ASCEND, 03 THE WATCHER, 04 THE GUARDIAN, 05 ROOTED.

Uso (desde cualquier sitio):
  python build_v3_02_05.py --quick OUTDIR 02 03 ...   (vista previa rapida)
  python build_v3_02_05.py 02 03 04 05                (exporta NN-nombre/salida/v3/)
No toca v2 ni otras piezas.
"""
import json
import math
import numpy as np
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import (CHARCOAL, GRAPHITE, LIME, OFFWHITE, TELA, Layout, Scene, export, frame,  # noqa
                    lamina_base, qa, rasterize, text_geom)
from ilustra_02_05 import *  # noqa
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from shapely import affinity
import shapely

ROOT = os.path.dirname(HERE)
OW, GR, LI = OFFWHITE, GRAPHITE, LIME
FW, FH = 300.0, 290.0  # campo de la obra (adulto)


# ====================================================================== 02 ASCEND
def stair_profile(flights, y0=0.0, z0=0.0, tail=8.0, base=-3.0):
    """Perfil (y, z) de una escalinata: [(n, huella, contrahuella, rellano)]."""
    y, z = y0, z0
    pts = [(y0, base), (y0, z0)]
    treads = []  # (y_a, y_b, z) de cada huella
    for n, r, h, land in flights:
        for i in range(n):
            z += h
            pts.append((y, z))
            treads.append((y, y + r, z))
            y += r
            pts.append((y, z))
        if land:
            treads[-1] = (treads[-1][0], y + land, z)
            y += land
            pts[-1] = (y, z)
    y += tail
    pts[-1] = (y, z)
    pts.append((y, base))
    return pts, treads, (y, z)


def edge_angle(cam, a, b):
    pa, pb = cam.p(a), cam.p(b)
    return math.degrees(math.atan2(pb[1] - pa[1], pb[0] - pa[0]))


def joints_front(cam, xa, xb, y, za, zb, step=1.7, w=1.6, hz=None):
    """Juntas de encofrado (tela) sobre una cara frontal y=const."""
    g = []
    x = xa + step
    while x < xb - 0.3:
        p0, p1 = cam.p((x, y, za)), cam.p((x, y, zb))
        g.append(line([p0, p1], w))
        x += step
    for z in (hz or []):
        g.append(line([cam.p((xa, y, z)), cam.p((xb, y, z))], w))
    return unary_union(g) if g else Polygon()


def art_02(s, cam_eye=(13.0, -9.5, 9.6), cam_t=(0.6, 12.5, 7.6), focal=232, ribbon=True):
    T = TELA
    cam = Cam(eye=cam_eye, target=cam_t, focal=focal, cx=150, cy=150)
    W = 4.6
    flights = [(6, 0.85, 0.55, 2.2), (6, 0.85, 0.55, 2.2), (5, 0.85, 0.55, 0.0)]
    prof, treads, (yend, ztop) = stair_profile(flights, y0=-3.0, tail=12.0, base=-6)
    mid = (T, None)                     # caras frontales: sombra (tela)
    dark = (T, (GR, 90, 1.6, 2.0))      # flancos: cara media en rayado
    solids = []
    yP = treads[-1][1] + 3.2
    hJ = 8.5

    # cielo: arcos de compas centrados en el hueco del umbral
    c = cam.p((W / 2, yP + 0.7, ztop + hJ))
    for R in (40, 66, 92):
        s.add(GR, ring(c[0], c[1], R, 1.6, 180, 360))

    # tercer plano: terrazas lejanas a la izquierda
    far = []
    for i, (ya, zt) in enumerate(((24.0, ztop - 0.6), (17.0, ztop - 2.6), (10.0, ztop - 4.6))):
        xa, xb = -9.0 - 2 * i, -3.2 - 1.6 * i
        so = Solid(box_faces(xa, ya, -6, xb, ya + 7.5, zt), {"top": (GR, None), "front": (T, None), "right": (T, None)})
        far.append(so)
    # (terrazas lejanas descartadas en la iteracion 7: flotaban sin sentido)

    yL1 = treads[5][1]; yL2 = treads[11][1]
    zl1 = treads[5][2]; zl2 = treads[11][2]
    for (ya, yb, zt) in ((-8.0, yL1 - 2.2, zl1 - 0.55), (yL1 - 2.2, yL2 - 2.2, zl2 - 0.55), (yL2 - 2.2, yend, ztop)):
        xa, xb = W + 0.7, W + 10.0
        ang = edge_angle(cam, (xa, ya, zt), (xb, ya, zt))
        so = Solid(box_faces(xa, ya, -6, xb, yb, zt), {"top": (T, (GR, ang, 1.6, 3.4)),
                                                      "front": (T, None), "right": (T, None)})
        so.extra = [([(xa, ya, zt), (xb, ya, zt), (xb, ya + 0.35, zt), (xa, ya + 0.35, zt)], GR)]
        solids.append(so)
    solids.append(Solid(prism_x(prof, 0.0, W), {"top": (GR, None), "front": mid, "right": dark, "left": (T, None)}))
    par = []
    for (ya, yb, z) in treads:
        par.append((ya, z + 0.8)); par.append((yb, z + 0.8))
    pprof = [(prof[0][0], -6)] + par + [(par[-1][0], -6)]
    solids.append(Solid(prism_x(pprof, W, W + 0.7), {"top": (GR, None), "front": mid, "right": dark}))
    blk = {"top": (GR, None), "front": mid, "right": (T, None), "left": (T, None)}
    yb = treads[-1][1] + 0.3
    b = 1.05
    for (x, y, z) in ((W + 1.4, yb, ztop), (W + 1.4 + b + 0.12, yb, ztop), (W + 1.4, yb, ztop + 0.62),
                      (W + 2.0, yb + b + 0.15, ztop)):
        solids.append(Solid(box_faces(x, y, z, x + b, y + b, z + 0.62), blk))
    jamb = {"top": (GR, None), "front": (GR, None), "right": dark, "left": (T, None)}
    for x in (-1.3, W - 0.1):
        solids.append(Solid(box_faces(x, yP, ztop, x + 1.4, yP + 1.4, ztop + hJ), jamb))
    render(s, cam, solids)
    # canto de luz de cada peldano: cada paso dado (el ultimo, a medio poner, no lo tiene)
    for (ya, yb_, z) in treads[:-1]:
        s.add(OW, cam.poly([(0.0, ya, z), (W, ya, z), (W, ya, z - 0.16), (0.0, ya, z - 0.16)]))

    # el ultimo peldano a medio poner
    ya, yb_, z = treads[-1]
    s.add(T, cam.poly([(W * 0.5, ya - 0.02, z + 0.01), (W + 0.71, ya - 0.02, z + 0.01),
                       (W + 0.71, yb_ + 0.6, z + 0.01), (W * 0.5, yb_ + 0.6, z + 0.01)]))
    s.add(T, cam.poly([(W * 0.5, ya, z), (W + 0.71, ya, z), (W + 0.71, ya, z - 0.55), (W * 0.5, ya, z - 0.55)]))
    s.add(GR, cam.poly([(W * 0.5, ya, z), (W * 0.5, yb_ + 0.6, z), (W * 0.5, yb_ + 0.6, z - 0.55),
                        (W * 0.5, ya, z - 0.55)]))

    if not ribbon:
        return
    # GESTO: la cinta del recorrido. Barre la subida, hace un solo bucle en el
    # rellano alto (la pausa), cruza el umbral y se abre en el cielo.
    a = [(-10, 236), (34, 214), (76, 186), (104, 152), (112, 118), (98, 96), (76, 104),
         (84, 132), (122, 140), (160, 128), (184, 108), (189, 80), (192, 52), (206, 30),
         (234, 22), (258, 34), (262, 54)]
    curve = catmull(a, 36)
    rib = nib(curve, angle=-95, wmax=14.0, wmin=1.8, end_w=2.4, taper=(0.04, 0.10), power=1.8)
    s.add(T, gap_cut(rib, 2.0))
    s.add(OW, rib)


# ====================================================================== 03 THE WATCHER
def art_03(s):
    T = TELA
    cam = Cam(eye=(-1.4, -16.0, 4.4), target=(-0.6, 0.0, 3.2), focal=265, cx=150, cy=150)
    gx0, gx1 = -1.25, -0.45                       # la rendija entre los dos monolitos (descentrada)
    Ld = np.array([0.16, -1.0, -0.40])
    Q = cam.poly

    def floor_hit(P):
        P = np.asarray(P, float)
        return tuple(P + Ld * (-P[2] / Ld[2]))

    # al fondo, tras la rendija: la luz (plano lejano)
    s.add(OW, Q([(gx0 - 0.5, 9.0, 0), (gx1 + 0.5, 9.0, 0), (gx1 + 0.5, 9.0, 20), (gx0 - 0.5, 9.0, 20)]))
    # camino de luz en el suelo: la proyeccion de la rendija (alto 16)
    kx = Ld[0] / -Ld[1]
    yn = -11.5
    # GESTO: la luz entra recta por la rendija y en el suelo se despliega como una cinta
    # que serpentea hacia quien mira y rodea el zocalo (cinta construida sobre el suelo, en 3D)
    wpath = catmull([((gx0 + gx1) / 2, 4.6), (-0.6, 2.6), (0.6, 1.0), (1.9, -0.6), (1.2, -2.2),
                     (-0.6, -2.4), (-1.6, -4.0), (-0.6, -6.6), (2.2, -8.6), (5.2, -10.2), (8.0, -11.6)], 40)
    wpath = resample(wpath, 0.05)
    n = len(wpath)
    Ls, Rs = [], []
    for i, (x, y) in enumerate(wpath):
        a_ = wpath[max(0, i - 1)]; b_ = wpath[min(n - 1, i + 1)]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]
        ln = math.hypot(dx, dy) or 1
        t = i / (n - 1)
        w = (gx1 - gx0) * (1.0 + 1.1 * t) * (0.16 + 0.84 * abs(math.cos(t * 2.2 * math.pi + 0.15)) ** 1.4)
        nx, ny = -dy / ln, dx / ln
        Ls.append((x + nx * w / 2, y + ny * w / 2, 0)); Rs.append((x - nx * w / 2, y - ny * w / 2, 0))
    road = unary_union([Q([Ls[i], Ls[i + 1], Rs[i + 1], Rs[i]]).buffer(0.02) for i in range(n - 1)])
    road = clean(road, 1.8)
    s.add(OW, road)

    # monolito izquierdo (mas cerca): cara en sombra media con estratos de tapia
    L = {"front": Q([(-16, 4.0, 0), (gx0, 4.0, 0), (gx0, 4.0, 22), (-16, 4.0, 22)]),
         "rev": Q([(gx0, 4.0, 0), (gx0, 7.5, 0), (gx0, 7.5, 22), (gx0, 4.0, 22)])}
    s.add(GR, L["front"])
    strata = []
    for k, z in enumerate((1.1, 2.6, 3.3, 4.9, 6.6, 7.2, 8.9, 10.6, 11.3)):
        pts = [cam.p((x, 4.0, z + 0.06 * math.sin(x * 0.5 + k * 1.9) + 0.05 * math.sin(x * 1.6 + k)))
               for x in np.linspace(-16, gx0, 60)]
        strata.append(ribbon(pts, 0, wfun=lambda t, k=k: 1.6 + 1.4 * abs(math.sin(math.pi * (t * 1.3 + 0.27 * k))) ** 2))
    s.add(T, unary_union(strata).intersection(L["front"]))
    # monolito derecho (mas atras): sombra profunda con rayado; su jamba recibe la luz
    Rf = Q([(gx1, 5.2, 0), (16, 5.2, 0), (16, 5.2, 22), (gx1, 5.2, 22)])
    s.add(T, Rf)
    s.add(GR, hatch(Rf, 90, 1.6, 2.6))
    s.add(OW, Q([(gx1, 5.2, 0), (gx1, 8.5, 0), (gx1, 8.5, 22), (gx1, 5.2, 22)]))   # jamba encendida
    # suelo entre muro y espectador: en tela; la sombra del monolito izquierdo corta el camino
    # zocalo en mitad del camino y su sombra larga hacia quien mira
    zw, zh = 1.1, 0.9
    zy = -1.9
    zx = 0.15
    corners = [(zx, zy, zh), (zx + zw, zy, zh), (zx + zw, zy + zw, zh), (zx, zy + zw, zh)]
    base = [(zx, zy, 0), (zx + zw, zy, 0), (zx + zw, zy + zw, 0), (zx, zy + zw, 0)]
    shadow = Polygon([cam.p(floor_hit(P)) for P in corners] + [cam.p(P) for P in base]).convex_hull
    s.add(T, shadow)
    faces = []
    for name, (pts, nn) in box3(zx, zy, 0, zx + zw, zy + zw, zh).items():
        if name in ("top", "front", "left", "right"):
            faces.append((pts, {"top": OW, "front": GR, "left": GR, "right": GR}[name],
                          (T, 90, 1.6, 2.0) if name == "front" else None))
    paint(s, cam, faces)
    st = cam.p((zx + zw / 2, zy + zw / 2, zh))
    r0 = 5.2
    stone = path(f"M {st[0]-r0} {st[1]} C {st[0]-r0} {st[1]-r0*1.3} {st[0]+r0} {st[1]-r0*1.4} {st[0]+r0*1.1} {st[1]-0.2} "
                 f"C {st[0]+r0} {st[1]+0.8} {st[0]-r0*0.8} {st[1]+0.8} {st[0]-r0} {st[1]} Z")
    s.add(T, stone.buffer(1.6)); s.add(OW, stone)
    s.add(GR, path(f"M {st[0]-r0*0.2} {st[1]+0.6} C {st[0]-r0*0.9} {st[1]-r0*0.5} {st[0]-r0*0.6} {st[1]-r0*1.0} {st[0]-r0*0.1} {st[1]-r0*1.05} "
                   f"C {st[0]-r0*1.05} {st[1]-r0*0.9} {st[0]-r0*1.0} {st[1]-0.2} {st[0]-r0*0.2} {st[1]+0.6} Z"))



# ====================================================================== 04 THE GUARDIAN
def orient(pts, want):
    n = face_normal(pts)
    return pts if float(np.dot(n, want)) >= 0 else pts[::-1]


def art_04(s):
    T = TELA
    cam = Cam(eye=(2.6, -15.0, 4.2), target=(0.0, 0.0, 4.0), focal=318, cx=150, cy=168)
    Ri, Ro, Hs, D = 3.0, 4.5, 3.4, 2.4
    faces = []

    def arcP(r, th, y):
        return (r * math.cos(th), y, Hs + r * math.sin(th))

    n = 7
    gap = math.radians(3.0)
    span = math.pi / n
    for i in range(n):
        a0 = math.pi - i * span - (gap / 2 if i > 0 else 0)
        a1 = math.pi - (i + 1) * span + (gap / 2 if i < n - 1 else 0)
        ro = Ro + (0.45 if i == 3 else 0.0)
        ri = Ri - (0.12 if i == 3 else 0.0)
        ink = LI if i == 3 else OW
        m = 10
        ths = [a0 + (a1 - a0) * k / m for k in range(m + 1)]
        front = [arcP(ro, t, 0) for t in ths] + [arcP(ri, t, 0) for t in ths[::-1]]
        faces.append((orient(front, (0, -1, 0)), ink, None))
        # bisel en sombra junto a la junta derecha (luz desde la izquierda)
        bev = math.radians(4.2)
        tb = [a1 + bev * k / 4 for k in range(5)]
        bf = [arcP(ro, t, -0.001) for t in tb] + [arcP(ri, t, -0.001) for t in tb[::-1]]
        faces.append((orient(bf, (0, -1, 0)), GR, None))
        for k in range(m):
            tm = (ths[k] + ths[k + 1]) / 2
            q = [arcP(ri, ths[k], 0), arcP(ri, ths[k + 1], 0), arcP(ri, ths[k + 1], D), arcP(ri, ths[k], D)]
            faces.append((orient(q, (-math.cos(tm), 0, -math.sin(tm))), GR, None))
            q = [arcP(ro, ths[k], 0), arcP(ro, ths[k + 1], 0), arcP(ro, ths[k + 1], D), arcP(ro, ths[k], D)]
            faces.append((orient(q, (math.cos(tm), 0, math.sin(tm))), T, (GR, 90, 1.6, 2.2)))
        for t, sg in ((ths[0], 1), (ths[-1], -1)):
            q = [arcP(ri, t, 0), arcP(ro, t, 0), arcP(ro, t, D), arcP(ri, t, D)]
            want = (-math.sin(t) * sg, 0, math.cos(t) * sg)
            faces.append((orient(q, want), T, None))
    courses = [0.0, 1.15, 2.3, Hs]
    for side in (-1, 1):
        xa, xb = min(side * Ri, side * Ro), max(side * Ri, side * Ro)
        for j in range(3):
            za, zb = courses[j] + (0.05 if j else 0), courses[j + 1] - 0.05
            for name, (pts, nn) in box3(xa, 0, za, xb, D, zb).items():
                ink = {"front": (OW, None), "top": (OW, None)}.get(name)
                if name in ("left", "right"):
                    inner = (name == "right" and side < 0) or (name == "left" and side > 0)
                    ink = (GR, None) if inner else (T, (GR, 90, 1.6, 2.2))
                if ink:
                    faces.append((pts, ink[0], ink[1]))
        acc = 0.0
        for (w, h) in ((1.0, 2.2), (0.8, 1.1)):
            x0 = side * (Ro + acc); x1 = x0 + side * w; acc += w
            for name, (pts, nn) in box3(min(x0, x1), -0.25, 0, max(x0, x1), D + 0.3, h).items():
                ink = {"front": (GR, None), "top": (OW, None), "left": (T, (GR, 90, 1.6, 2.2)),
                       "right": (T, (GR, 90, 1.6, 2.2))}.get(name)
                if ink:
                    faces.append((pts, ink[0], ink[1]))

    # VIENTO: lineas de corriente de un flujo que rodea el arco (no lo toca)
    C = cam.p((0, 0, Hs + 0.2)); Cr = cam.p((Ro + 0.45, 0, Hs + 0.2))
    Rs = abs(Cr[0] - C[0]) + 9.0
    pierL = cam.p((-Ro - 1.8, 0, Hs)); pierR = cam.p((Ro + 1.8, 0, Hs))
    def stream(psi, x0=-170, x1=170, k=170):
        pts = []
        for i in range(k + 1):
            x = x0 + (x1 - x0) * i / k
            lo, hi = 0.0, 400.0
            for _ in range(60):
                y = (lo + hi) / 2
                r2 = x * x + y * y
                v = y * (1 - Rs * Rs / r2) if r2 > Rs * Rs else -1
                if v > psi:
                    hi = y
                else:
                    lo = y
            pts.append((C[0] + x, C[1] - y))
        return pts
    wind = []
    for j, psi in enumerate((7, 19, 34, 52, 74)):
        pts = stream(psi)
        n = len(pts)
        wind.append(ribbon(pts, 0, wfun=lambda t, j=j: 1.8 + (2.6 - 0.25 * j) * math.sin(math.pi * t) ** 2))
    # bajo el arranque el viento choca y muere contra los pilares
    for j, zz in enumerate((Hs - 0.8, Hs - 2.0)):
        yl = cam.p((-Ro - 1.8, 0, zz))[1]
        wind.append(ribbon([(-5, yl - 3), (pierL[0] - 34, yl - 1), (pierL[0] - 8, yl)], 0,
                           wfun=lambda t: 1.8 + 2.2 * t))
        yr = cam.p((Ro + 1.8, 0, zz))[1]
        wind.append(ribbon([(305, yr - 3), (pierR[0] + 34, yr - 1), (pierR[0] + 8, yr)], 0,
                           wfun=lambda t: 1.8 + 2.2 * t))
    wind = unary_union(wind)
    # lluvia: trazos cortos diagonales solo fuera de la ultima corriente
    outer = Polygon(stream(74) + [(C[0] + 170, 400), (C[0] - 170, 400)]).buffer(0)
    rain = []
    for i in range(16):
        for j in range(9):
            x = -10 + i * 21 + (j % 2) * 10
            y = -8 + j * 26
            rain.append(line([(x, y), (x + 4.5, y + 15)], 2.0))
    rain = unary_union(rain).difference(outer.buffer(4)).difference(wind.buffer(3))
    s.add(GR, wind)

    paint(s, cam, faces)

    # suelo
    g0 = Polygon([cam.p((-12, -3, 0)), cam.p((12, -3, 0)), cam.p((12, -3, -0.5)), cam.p((-12, -3, -0.5))])
    s.add(GR, line([cam.p((-14, -0.2, 0)), cam.p((14, -0.2, 0))], 1.8))
    # primer plano: el umbral se prolonga hacia quien mira (dos lineas que fugan al arco)
    for xx, xf in ((-Ri, -Ri * 2.4), (Ri, Ri * 2.4)):
        s.add(GR, ribbon([cam.p((xf, -7.0, 0)), cam.p((xx, -0.3, 0))], 0, wfun=lambda t: 3.0 - 1.2 * t))

    # DENTRO: zocalo bajo (tambor), lampara de aceite y llama quieta
    cx, cy = 0.0, 1.0
    zr, zh = 1.0, 0.7
    top = [cam.p((cx + zr * math.cos(t), cy + zr * math.sin(t), zh)) for t in np.linspace(0, 2 * math.pi, 90)]
    side_pts = [cam.p((cx + zr * math.cos(t), cy + zr * math.sin(t), 0)) for t in np.linspace(math.pi, 2 * math.pi, 45)]
    side_top = [cam.p((cx + zr * math.cos(t), cy + zr * math.sin(t), zh)) for t in np.linspace(2 * math.pi, math.pi, 45)]
    drum = Polygon(side_pts + side_top)
    s.add(GR, drum.buffer(0))
    sh = Polygon([cam.p((cx + zr * math.cos(t), cy + zr * math.sin(t), 0)) for t in np.linspace(1.62 * math.pi, 2 * math.pi, 20)] +
                 [cam.p((cx + zr * math.cos(t), cy + zr * math.sin(t), zh)) for t in np.linspace(2 * math.pi, 1.62 * math.pi, 20)])
    s.add(T, sh.buffer(0)); s.add(GR, hatch(sh.buffer(0), 90, 1.6, 2.0))
    s.add(OW, Polygon(top).buffer(0))
    # lampara: cuenco de barro con pico, a mano
    bx, by = cam.p((cx, cy, zh))
    LK = 1.3
    _lamp_items_start = len(s.items)
    lamp = path(f"M {bx-15} {by-3} C {bx-15} {by-12} {bx+6} {by-13} {bx+12} {by-8} "
                f"L {bx+21} {by-12} C {bx+23} {by-12} {bx+23} {by-9} {bx+21} {by-8} "
                f"C {bx+16} {by-2} {bx+10} {by+1} {bx} {by+1} C {bx-9} {by+1} {bx-15} {by} {bx-15} {by-3} Z")
    s.add(GR, lamp)
    s.add(OW, path(f"M {bx-13} {by-6} C {bx-11} {by-11} {bx+4} {by-11.5} {bx+10} {by-8} "
                   f"C {bx+3} {by-6.5} {bx-6} {by-5.5} {bx-13} {by-6} Z"))
    s.add(GR, path(f"M {bx-15} {by-5} C {bx-22} {by-6} {bx-22} {by+0} {bx-14} {by-1} L {bx-14} {by-3} "
                   f"C {bx-18} {by-2.5} {bx-18} {by-4} {bx-15} {by-3.6} Z"))
    for ii in range(_lamp_items_start, len(s.items)):
        ink, g = s.items[ii]
        s.items[ii] = (ink, affinity.scale(g, LK, LK, origin=(bx, by)))
    fx, fy = bx + 19.5 * LK, by - 12 * LK
    flame = path(f"M {fx} {fy} C {fx-5.5} {fy-4} {fx-5} {fy-12} {fx-0.9} {fy-22} L {fx+0.9} {fy-22} "
                 f"C {fx+5} {fy-12} {fx+5.5} {fy-4} {fx} {fy} Z")
    s.add(T, flame.buffer(1.6))
    s.add(OW, flame)
    # GESTO interior: el humo sube calmo y vertical hasta casi tocar la clave
    kz = cam.p((0, 0, Hs + Ri))
    smoke = [(fx, fy - 27), (fx - 6, fy - 42), (fx + 5, fy - 62), (fx - 4, fy - 82), (fx + 1, kz[1] + 22)]
    sm = nib(catmull(smoke, 40), angle=0, wmax=5.0, wmin=1.7, end_w=1.8, power=1.2, taper=(0.12, 0.3))
    s.add(OW, sm)


# ====================================================================== 05 ROOTED
def taper_root(pts, w0, w1=2.2, wob=0.0):
    return ribbon(catmull(pts, 30), 0, wfun=lambda t: max(w1, w0 + (w1 - w0) * t ** 0.8 + wob * math.sin(t * 9)))


def leaflet(cx, cy, ang, L, W):
    """Foliolo lanceolado con punta roma, de (cx,cy) hacia ang."""
    g = path(f"M 0 0 C {L*0.25} {-W*0.62} {L*0.72} {-W*0.55} {L} {-0.9} L {L} 0.9 "
             f"C {L*0.72} {W*0.55} {L*0.25} {W*0.62} 0 0 Z")
    g = affinity.rotate(g, ang, origin=(0, 0))
    return affinity.translate(g, cx, cy)


def art_05(s):
    T = TELA
    G = 150.0   # linea de suelo
    # --- estratos bajo tierra: tres generaciones en bandas onduladas
    def wave(y, a, ph, k=0.035):
        return [(x, y + a * math.sin(x * k + ph) + a * 0.5 * math.sin(x * k * 2.7 + ph * 1.3)) for x in np.linspace(14, 286, 90)]
    b1 = wave(196, 4, 0.3); b2 = wave(240, 5, 1.7); b3 = wave(282, 3, 2.4)
    soil = path("M 14 153 L 286 153 C 292 190 290 236 280 262 C 270 284 240 288 200 286 "
                "C 150 284 110 290 70 286 C 34 282 16 268 12 240 C 8 210 10 180 14 153 Z")
    band1 = Polygon([(0, G + 3)] + [(300, G + 3)] + [(300, 0)] * 0 + b1[::-1]).intersection(soil)
    band2 = Polygon(b1 + b2[::-1]).intersection(soil)
    band3 = Polygon(b2 + [(300, 300), (0, 300)]).intersection(soil)
    def wavy_lines(region, y0, y1, step, wmax, ph):
        out = []
        y = y0
        k = 0
        while y < y1:
            pts = [(x, y + 1.6 * math.sin(x * 0.05 + ph + k) + 0.8 * math.sin(x * 0.13 + k)) for x in np.linspace(0, 300, 90)]
            out.append(ribbon(pts, 0, wfun=lambda t, k=k: 1.6 + wmax * abs(math.sin(math.pi * (t * 1.7 + 0.31 * k))) ** 2))
            y += step; k += 1
        return unary_union(out).intersection(region)
    s.add(GR, wavy_lines(band1, G + 9, 205, 7.0, 1.0, 0.4))
    s.add(GR, band2)
    s.add(GR, wavy_lines(band3, 238, 292, 5.6, 0.8, 1.9))

    # --- raices: el gesto. Salen de la base, bajan y se abren mucho mas que el arbol
    roots = [
        ([(132, 150), (112, 172), (70, 186), (36, 214), (18, 252)], 12, 2.4),
        ([(140, 152), (128, 196), (96, 230), (80, 270), (88, 288)], 10, 2.4),
        ([(152, 152), (156, 200), (146, 246), (154, 288)], 11, 2.4),
        ([(166, 152), (184, 196), (216, 222), (232, 262), (226, 288)], 10, 2.4),
        ([(176, 150), (206, 166), (250, 178), (276, 206), (288, 240)], 12, 2.4),
        ([(86, 182), (66, 204), (56, 232), (40, 248)], 5, 2.0),
        ([(108, 222), (126, 248), (120, 276)], 4.5, 2.0),
        ([(204, 214), (186, 244), (192, 272)], 4.5, 2.0),
        ([(248, 178), (262, 160), (282, 166)], 4.0, 2.0),
        ([(52, 196), (30, 194), (16, 206)], 3.6, 2.0),
        ([(150, 236), (172, 262), (174, 284)], 4.0, 2.0),
    ]
    rg = unary_union([taper_root(pts, w0, w1, 0.4) for pts, w0, w1 in roots])
    # raiz de la plantula que baja a buscar la red vieja
    sx = 238.0
    rg = rg.union(taper_root([(sx, 150), (240, 162), (234, 172), (238, 180)], 3.0, 1.8))
    s.add(T, gap_cut(rg, 1.8))
    s.add(OW, rg)

    # --- tronco: columna acanalada que baja hasta el suelo, cortada arriba por el borde
    tr = "M 120 0 L 186 0 C 186 40 186 80 196 150 L 110 150 C 120 80 120 40 120 0 Z"
    s.add(GR, path(tr))
    s.add(OW, path("M 120 0 L 140 0 C 139 40 138 80 142 150 L 110 150 C 120 80 120 40 120 0 Z"))
    sh = path("M 172 0 L 186 0 C 186 40 186 80 196 150 L 180 150 C 174 80 172 40 172 0 Z")
    s.add(T, sh); s.add(GR, hatch(sh, 90, 1.6, 2.0))
    for x0 in (151, 162):
        s.add(T, ribbon(catmull([(x0, 0), (x0 - 0.8, 50), (x0 + 0.8, 100), (x0 + 3, 150)], 20), 0,
                        wfun=lambda t: 1.6 + 1.4 * t))

    # --- raices tablares: aletas con canto curvo; cara en luz o en sombra y grieta en tela
    def fin(d, lit, edge_pts, ew=3.0):
        g = path(d)
        s.add(T, g.buffer(1.8))
        s.add(lit, g)
        s.add(GR if lit == OW else OW, ribbon(catmull(edge_pts, 24), 0, wfun=lambda t: ew - (ew - 1.8) * t))
    fin("M 186 64 C 196 104 238 136 284 148 L 284 151 L 186 151 Z", GR,
        [(186, 64), (198, 106), (238, 136), (284, 148)])
    fin("M 121 58 C 112 102 66 134 18 148 L 18 151 L 124 151 Z", OW,
        [(121, 58), (110, 104), (66, 134), (18, 148)])
    fin("M 134 86 C 132 118 118 146 96 162 C 112 160 130 158 150 158 C 148 132 146 108 142 90 Z", OW,
        [(134, 86), (131, 120), (116, 147), (96, 162)], 2.6)
    fin("M 172 88 C 176 118 192 144 214 160 C 198 158 182 157 162 158 C 164 132 166 110 168 92 Z", GR,
        [(172, 88), (177, 120), (193, 146), (214, 160)], 2.6)

    # --- suelo
    s.add(GR, line([(14, G + 1), (286, G + 1)], 2.0))

    # --- plantula de ceiba (lima): dos cotiledones anchos y la primera hoja nueva
    _ps = len(s.items)
    stem = ribbon(catmull([(sx, 151), (sx + 2, 138), (sx - 1, 124), (sx + 1, 114)], 20), 0, wfun=lambda t: 3.2 - 0.9 * t)
    hx, hy = sx + 1, 114
    cot = path(f"M {hx} {hy} C {hx-4} {hy-11} {hx-20} {hy-13} {hx-25} {hy-5} C {hx-20} {hy+1} {hx-8} {hy+2} {hx} {hy} Z").union(
        path(f"M {hx} {hy} C {hx+5} {hy-12} {hx+22} {hy-15} {hx+28} {hy-8} C {hx+23} {hy-1} {hx+9} {hy+2} {hx} {hy} Z"))
    new_leaf = path(f"M {hx} {hy-1} C {hx-5} {hy-10} {hx-3} {hy-20} {hx+2} {hy-27} "
                    f"C {hx+6} {hy-20} {hx+6} {hy-9} {hx} {hy-1} Z")
    s.add(LI, stem)
    s.add(T, gap_cut(new_leaf, 1.6).intersection(cot))
    s.add(LI, cot)
    s.add(LI, new_leaf)
    # nervio central de los cotiledones en tela
    s.add(T, ribbon([(hx - 3, hy - 2), (hx - 13, hy - 6), (hx - 20, hy - 6)], 0, wfun=lambda t: 1.6))
    s.add(T, ribbon([(hx + 3, hy - 2), (hx + 14, hy - 7), (hx + 22, hy - 8)], 0, wfun=lambda t: 1.6))
    for ii in range(_ps, len(s.items)):
        ink, g = s.items[ii]
        s.items[ii] = (ink, affinity.scale(g, 1.25, 1.25, origin=(sx, 151)))

    # --- etiqueta de herbario (esquina inferior derecha)
    lx, ly, lw, lh = 186, 246, 106, 38
    s.add(T, box(lx - 3, ly - 3, lx + lw + 3, ly + lh + 3))
    s.add(GR, frame(lx, ly, lw, lh, 1.5))
    s.post.append((GR, text_geom("CEIBA PENTANDRA", "text", 5.5, lx + 6, ly + 15, 0.06)))
    s.post.append((GR, text_geom("SUCRE \u00b7 COLOMBIA", "text", 5.5, lx + 6, ly + 29, 0.10)))


# ====================================================================== sistema
def compose(art, L, number, title, caption, framed=True):
    """Dibuja el arte en el campo local 300x290 y lo lleva a la lamina."""
    loc = Scene(FW, FH)
    loc.post = []
    art(loc)
    clip = box(0, 0, FW, FH)
    sc = Scene(L.W, 10)
    fx, fy, fw, fh = L.field
    k = L.k
    for ink, g in loc.items:
        g = shapely.set_precision(shapely.make_valid(g), 0.004)
        g = g.intersection(clip)
        g = shapely.set_precision(shapely.make_valid(g), 0.004)
        if g.is_empty:
            continue
        g = affinity.scale(g, k, k, origin=(0, 0))
        g = affinity.translate(g, fx, fy)
        sc.add(ink, g)
    # limpieza DTF del arte: fuera astillas por debajo de la linea minima
    lay = sc.resolve()
    sc.items = []
    for ink, g in lay.items():
        sc.add(ink, clean(g, MIN_POS * k))
    for ink, g in loc.post:
        g = affinity.translate(affinity.scale(g, k, k, origin=(0, 0)), fx, fy)
        sc.add(ink, g)
    if framed:
        sc.add(GR, frame(fx, fy, fw, fh, 1.5 * max(k, 0.94)))
    lamina_base(sc, L, number, title, caption)
    return sc


PIECES = {
    "02": ("02-ascend", "ASCEND", "ELEVATION THROUGH DISCIPLINE", art_02, True),
    "03": ("03-the-watcher", "THE WATCHER", "PERCEPTION BEYOND THE SURFACE", art_03, True),
    "05": ("05-rooted", "ROOTED", "FROM THIS GROUND", art_05, False),
    "04": ("04-the-guardian", "THE GUARDIAN", "QUIET STRENGTH & EQUILIBRIUM", art_04, True),
}


def quick(num, outdir, dpi=60):
    folder, title, cap, art, framed = PIECES[num]
    sc = compose(art, Layout(300), num, title, cap, framed)
    img = rasterize_safe(sc, dpi=dpi, background=CHARCOAL).convert("RGB")
    p = os.path.join(outdir, f"v3-{num}.png")
    img.save(p)
    return p


LIGHT = {OFFWHITE: CHARCOAL}
CLARA = {"02": True, "03": False, "04": True, "05": True}


def export_v3(num, report):
    from lamina import write_svg
    folder, title, cap, art, framed = PIECES[num]
    out = os.path.join(ROOT, folder, "salida", "v3")
    os.makedirs(out, exist_ok=True)
    sc = compose(art, Layout(300), num, title, cap, framed)
    stem = f"{folder}_espalda_adulto-M"
    variants = [("oscura", sc, CHARCOAL)]
    if CLARA[num]:
        variants.append(("clara", sc.recolor(LIGHT), "#FFFFFF"))
    for tag, scn, bg in variants:
        write_svg(scn, os.path.join(out, f"{stem}_{tag}.svg"))
        img = rasterize_safe(scn, dpi=300)
        img.save(os.path.join(out, f"{stem}_{tag}.png"), dpi=(300, 300))
        report[f"{stem}_{tag}"] = qa(img, min_line_mm=1.0)
        rasterize_safe(scn, dpi=90, background=bg).convert("RGB").save(
            os.path.join(out, f"{stem}_{tag}-preview.jpg"), quality=92)
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["--export"]:
        rep = {}
        for n in sys.argv[2:]:
            print(export_v3(n, rep))
        print(json.dumps(rep, ensure_ascii=False, indent=1))
        with open(os.path.join(HERE, "qa-v3-02-05.json"), "w", encoding="utf-8") as fh:
            json.dump(rep, fh, ensure_ascii=False, indent=1)
        sys.exit(0)
    if sys.argv[1:2] == ["--quick"]:
        for n in sys.argv[3:]:
            print(quick(n, sys.argv[2]))
        sys.exit(0)
