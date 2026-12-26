"""Etapa 3 · v3 ilustrada: 10 SIGNAL, 11 LEAP y 12 HORIZON.

Escenas dibujadas por codigo (perspectiva calculada, Bezier, rayado) sobre el
sistema de lamina comun. Tintas: Off White, Grafito, Lima (no en 11) y tela.

Uso (desde cualquier carpeta):
  python tools/build_10_12_v3.py --quick OUTDIR 10 11 12   -> previews rapidos
  python tools/build_10_12_v3.py 10 11 12                  -> exporta a NN/salida/v3/
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lamina import *  # noqa
from art3 import *  # noqa
from shapely.geometry import Polygon, box, Point, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity

ROOT = os.path.dirname(HERE)
FW, FH = 300.0, 290.0  # campo local en mm (adulto)


class Art:
    """Lista de capas en mm locales del campo; se transforma a la lamina."""

    def __init__(self):
        self.items = []

    def add(self, ink, g):
        if g is not None and not g.is_empty:
            self.items.append((ink, g))
        return g

    def place(self, sc, fx, fy, fw, fh, clip=True):
        k = fw / FW
        field = box(0, 0, FW, FH)
        for ink, g in self.items:
            if clip:
                g = g.intersection(field)
            g = affinity.scale(g, k, k, origin=(0, 0))
            g = affinity.translate(g, fx, fy)
            sc.add(ink, g)


# ======================================================== 10 SIGNAL
OV0, OV1 = 0.50, 0.66


def signal_scene(cam_pos=(-1.05, 1.40, 2.75), yaw=24.0, width_mm=206.0, x_off=6.0, y_off=24.0):
    A = Art()
    # --- camara: archivador de fichas en tres cuartos desde la izquierda, algo por encima de los ojos
    cam = Cam(pos=cam_pos, yaw=yaw, f=1.0, scale=1.0, shift=(0, 0))
    probe = [cam(p) for p in [(0, 0, 0), (1.2, 0, 0), (0, 1.47, -0.45), (1.23, 1.47, 0.03), (0, 0, -0.45),
                              (1.23, 1.47, -0.46), (-0.03, 1.47, 0.03)]]
    minx = min(p[0] for p in probe); maxx = max(p[0] for p in probe)
    miny = min(p[1] for p in probe)
    s = width_mm / (maxx - minx)
    cam.s = s
    cam.shift = (x_off - minx * s, y_off - miny * s)
    P = cam

    X0, X1 = 0.0, 1.2
    Y0, Y1 = 0.30, 1.42  # cuerpo
    Z0, ZB = 0.0, -0.45   # frente y fondo
    WALL = -0.47
    L = (0.85, -0.78, -0.42)  # luz de arriba a la izquierda, hacia la pared

    def on_plane_z(p, z=0.0):
        t = (z - p[2]) / L[2]
        return (p[0] + L[0] * t, p[1] + L[1] * t, z)

    def on_floor(p):
        t = (0.0 - p[1]) / L[1]
        return (p[0] + L[0] * t, 0.0, p[2] + L[2] * t)

    def on_wall(p):
        return on_plane_z(p, WALL)

    field = box(0, 0, FW, FH)
    floor_line = [P((-3, 0, WALL)), P((6, 0, WALL))]
    floor_reg = Polygon([floor_line[0], floor_line[1], (FW + 80, FH + 80), (-80, FH + 80)]).buffer(0).intersection(field)
    wall_reg = Polygon([(-80, -80), (FW + 80, -80), floor_line[1], floor_line[0]]).buffer(0).intersection(field)
    boards = []
    for i in range(-20, 30):
        x = -1.6 + i * 0.14
        boards.append([P((x, 0, WALL)), P((x, 0, 4.0))])
    floor_hatch = hatch_lines(floor_reg, boards, 1.5)
    top_pts = [(X0, 1.46, Z0 + 0.02), (X1 + 0.02, 1.46, Z0 + 0.02), (X1 + 0.02, 1.46, ZB), (X0, 1.46, ZB)]
    base_pts = [(X0, 0, Z0), (X1, 0, Z0), (X1, 0, ZB), (X0, 0, ZB)]
    floor_shadow = Polygon([P(on_floor(p)) for p in top_pts] + [P(p) for p in base_pts]).convex_hull
    shadow_wall = Polygon([P((X1, 0, WALL)), P(on_wall((X1 + 0.02, 1.46, Z0 + 0.02))),
                           P(on_wall((X0, 1.46, Z0 + 0.02))), P((X0, 1.46, WALL)), P((X0, 0, WALL))]).buffer(0)
    # luz de una ventana fuera de cuadro (a la izquierda) que cae en el suelo
    win3 = [(-1.7, 2.2, 2.2), (-1.7, 2.2, 0.35), (-1.7, 0.9, 0.35), (-1.7, 0.9, 2.2)]
    patch = Polygon([P(on_floor(p)) for p in win3]).buffer(0)
    patch = patch.difference(floor_shadow).intersection(floor_reg)
    joints = hatch_lines(patch, boards, 1.7)
    pass  # sin tablado: el suelo es tela, solo la luz de la ventana
    cross = [[P(on_floor((-1.7, 2.2, 1.28))), P(on_floor((-1.7, 0.9, 1.28)))],
             [P(on_floor((-1.7, 1.55, 2.2))), P(on_floor((-1.7, 1.55, 0.35)))]]
    A.add(GRAPHITE, patch.difference(joints).difference(unary_union([line(c, 4.5) for c in cross])))
    A.add(GRAPHITE, line(floor_line, 1.6))
    A.add(TELA, floor_shadow.intersection(floor_reg))
    A.add(TELA, shadow_wall.intersection(wall_reg))
    ctx = dict(P=P, on_plane_z=on_plane_z, on_floor=on_floor, wall_reg=wall_reg)

    # --- archivador
    # patas (art deco, ahusadas) y zocalo
    legs = []
    for (x, z) in [(0.05, -0.04), (1.15, -0.04), (0.05, -0.41)]:
        legs.append(P.quad([(x - 0.035, 0.30, z), (x + 0.035, 0.30, z), (x + 0.018, 0.0, z), (x - 0.018, 0.0, z)]))
    A.add(GRAPHITE, unary_union(legs))
    apron_front = P.quad([(X0, 0.24, Z0), (X1, 0.24, Z0), (X1, 0.30, Z0), (X0, 0.30, Z0)])
    apron_side = P.quad([(X0, 0.24, Z0), (X0, 0.24, ZB), (X0, 0.30, ZB), (X0, 0.30, Z0)])
    A.add(GRAPHITE, apron_front)
    A.add(OFFWHITE, apron_side)

    side = P.quad([(X0, Y0, Z0), (X0, Y0, ZB), (X0, Y1, ZB), (X0, Y1, Z0)])
    front = P.quad([(X0, Y0, Z0), (X1, Y0, Z0), (X1, Y1, Z0), (X0, Y1, Z0)])
    # costado iluminado: Off White en rayado vertical (luz partida, no es un plano macizo)
    A.add(TELA, side)
    side_j = []
    for i in range(1, 7):
        yy = Y0 + i * (Y1 - Y0) / 7
        side_j.append([P((X0, yy, Z0 + 0.01)), P((X0, yy, ZB - 0.01))])
    A.add(OFFWHITE, side.difference(hatch_lines(side, side_j, 1.6)))
    A.add(GRAPHITE, P.quad([(X0, Y1 - 0.06, Z0), (X0, Y1 - 0.06, ZB), (X0, Y1, ZB), (X0, Y1, Z0)]))
    A.add(OFFWHITE, line([P((X0, Y0, Z0)), P((X0, Y1, Z0))], 2.4))  # canto vivo
    # frente del mueble (marco) en grafito
    A.add(GRAPHITE, front)
    # tapa: losa con vuelo, cara superior en Off White y canto en grafito
    T0, T1 = 1.42, 1.47
    top_face = P.quad([(X0 - 0.03, T1, Z0 + 0.03), (X1 + 0.03, T1, Z0 + 0.03), (X1 + 0.03, T1, ZB - 0.01), (X0 - 0.03, T1, ZB - 0.01)])
    top_edge_f = P.quad([(X0 - 0.03, T0, Z0 + 0.03), (X1 + 0.03, T0, Z0 + 0.03), (X1 + 0.03, T1, Z0 + 0.03), (X0 - 0.03, T1, Z0 + 0.03)])
    top_edge_s = P.quad([(X0 - 0.03, T0, Z0 + 0.03), (X0 - 0.03, T0, ZB - 0.01), (X0 - 0.03, T1, ZB - 0.01), (X0 - 0.03, T1, Z0 + 0.03)])
    A.add(GRAPHITE, top_edge_f)
    A.add(OFFWHITE, top_edge_s)
    A.add(OFFWHITE, top_face)
    A.add(TELA, line([P((X0 - 0.03, T1, Z0 + 0.03)), P((X1 + 0.03, T1, Z0 + 0.03))], 1.6))

    # cajones 6 x 7
    cols, rows = 4, 5
    m = 0.035
    cw = (X1 - X0 - 2 * m) / cols
    rh = (Y1 - Y0 - 2 * m) / rows
    g = 0.0115  # media junta
    chosen = (2, 1)  # (col, fila desde arriba)
    openings, plates, labels, pulls, lips = [], [], [], [], []
    drawer = {}
    for r in range(rows):
        for c in range(cols):
            x0 = X0 + m + c * cw
            y1 = Y1 - m - r * rh
            y0 = y1 - rh
            op = P.quad([(x0 + g, y0 + g, Z0), (x0 + cw - g, y0 + g, Z0), (x0 + cw - g, y1 - g, Z0), (x0 + g, y1 - g, Z0)])
            openings.append(op)
            if (c, r) == chosen:
                drawer = dict(x0=x0 + g, x1=x0 + cw - g, y0=y0 + g, y1=y1 - g)
                continue
            pl = P.quad([(x0 + g, y0 + g, Z0 + 0.004), (x0 + cw - g, y0 + g, Z0 + 0.004), (x0 + cw - g, y1 - g, Z0 + 0.004), (x0 + g, y1 - g, Z0 + 0.004)])
            plates.append(pl)
            # labio iluminado arriba e izquierda del frente (bisel)
            lip = P.quad([(x0 + g, y1 - g - 0.016, Z0 + 0.004), (x0 + cw - g, y1 - g - 0.016, Z0 + 0.004), (x0 + cw - g, y1 - g, Z0 + 0.004), (x0 + g, y1 - g, Z0 + 0.004)])
            lips.append(lip)
            xc = x0 + cw / 2
            lab = P.quad([(xc - 0.05, y0 + rh * 0.50, Z0 + 0.006), (xc + 0.05, y0 + rh * 0.50, Z0 + 0.006),
                          (xc + 0.05, y0 + rh * 0.70, Z0 + 0.006), (xc - 0.05, y0 + rh * 0.70, Z0 + 0.006)])
            labels.append(lab)
            # tirador empotrado: ranura horizontal en tela bajo la etiqueta
            pulls.append(P.quad([(xc - 0.036, y0 + rh * 0.27, Z0 + 0.006), (xc + 0.036, y0 + rh * 0.27, Z0 + 0.006),
                                 (xc + 0.036, y0 + rh * 0.37, Z0 + 0.006), (xc - 0.036, y0 + rh * 0.37, Z0 + 0.006)]))
    A.add(TELA, unary_union(openings))  # juntas en tela
    A.add(GRAPHITE, unary_union(plates))
    pass  # sin labios repetidos
    A.add(OFFWHITE, unary_union(labels))
    A.add(TELA, unary_union(pulls))

    # --- el cajon elegido: sale hacia quien mira
    d = drawer
    ccx, ccy = P(((d["x0"] + d["x1"]) / 2, (d["y0"] + d["y1"]) / 2, 0.46))
    pass
    pass
    pass
    ext = 0.46
    zf = Z0 + ext
    box_pts = [(d["x0"], d["y0"], Z0), (d["x1"], d["y0"], Z0), (d["x1"], d["y1"], Z0), (d["x0"], d["y1"], Z0),
               (d["x0"], d["y0"], zf), (d["x1"], d["y0"], zf), (d["x1"], d["y1"], zf), (d["x0"], d["y1"], zf)]
    # sombra larga del cajon sobre el frente del mueble
    sh = Polygon([P(on_plane_z(p, Z0 + 0.005)) for p in box_pts]).convex_hull
    sh = sh.intersection(front).difference(P.quad([(d["x0"], d["y0"], Z0), (d["x1"], d["y0"], Z0), (d["x1"], d["y1"], Z0), (d["x0"], d["y1"], Z0)]))
    A.add(TELA, sh)
    # dentro de la sombra los cajones siguen leyendose en rayado
    A.add(GRAPHITE, hatch(sh.intersection(unary_union(plates)), -38, 3.4, 1.5))
    A.add(GRAPHITE, hatch(sh.difference(unary_union(openings)), -38, 3.4, 1.5))
    # cuerpo del cajon
    wall_t = 0.014
    side_l = P.quad([(d["x0"], d["y0"], Z0), (d["x0"], d["y0"], zf), (d["x0"], d["y1"] - 0.02, zf), (d["x0"], d["y1"] - 0.02, Z0)])
    inner = P.quad([(d["x0"] + wall_t, d["y1"] - 0.02, Z0), (d["x1"] - wall_t, d["y1"] - 0.02, Z0),
                    (d["x1"] - wall_t, d["y1"] - 0.02, zf - wall_t), (d["x0"] + wall_t, d["y1"] - 0.02, zf - wall_t)])
    rim_l = P.quad([(d["x0"], d["y1"] - 0.02, Z0), (d["x0"] + wall_t, d["y1"] - 0.02, Z0),
                    (d["x0"] + wall_t, d["y1"] - 0.02, zf), (d["x0"], d["y1"] - 0.02, zf)])
    A.add(OFFWHITE, side_l)
    A.add(TELA, inner)
    # fichas dentro del cajon (Off White, de canto), la del frente mas alta
    cards = []
    for i in range(6):
        zc = Z0 + 0.04 + i * 0.045
        hi = 0.03 if i != 3 else 0.06
        cards.append(P.quad([(d["x0"] + wall_t + 0.006, d["y1"] - 0.02, zc), (d["x1"] - wall_t - 0.006, d["y1"] - 0.02, zc),
                             (d["x1"] - wall_t - 0.006, d["y1"] - 0.02 + hi, zc), (d["x0"] + wall_t + 0.006, d["y1"] - 0.02 + hi, zc)]))
    # cada ficha tapa a la anterior: dibujar de atras hacia delante con junta de tela
    for cd in cards:
        A.add(TELA, cd.buffer(0.9))
        A.add(OFFWHITE, cd)
    A.add(OFFWHITE, rim_l)
    # frente del cajon en lima, con su portaetiquetas y tirador
    ff = P.quad([(d["x0"] - 0.006, d["y0"] - 0.006, zf), (d["x1"] + 0.006, d["y0"] - 0.006, zf),
                 (d["x1"] + 0.006, d["y1"] + 0.004, zf), (d["x0"] - 0.006, d["y1"] + 0.004, zf)])
    ff_side = P.quad([(d["x0"] - 0.006, d["y0"] - 0.006, zf), (d["x0"] - 0.006, d["y0"] - 0.006, zf - 0.02),
                      (d["x0"] - 0.006, d["y1"] + 0.004, zf - 0.02), (d["x0"] - 0.006, d["y1"] + 0.004, zf)])
    ff_top = P.quad([(d["x0"] - 0.006, d["y1"] + 0.004, zf - 0.02), (d["x1"] + 0.006, d["y1"] + 0.004, zf - 0.02),
                     (d["x1"] + 0.006, d["y1"] + 0.004, zf), (d["x0"] - 0.006, d["y1"] + 0.004, zf)])
    A.add(TELA, ff.buffer(1.0).union(ff_side.buffer(1.0)))
    A.add(OFFWHITE, ff_side)
    A.add(OFFWHITE, ff_top)
    A.add(LIME, ff)
    rhh = d["y1"] - d["y0"]
    xc = (d["x0"] + d["x1"]) / 2
    labf = P.quad([(xc - 0.053, d["y0"] + rhh * 0.50, zf), (xc + 0.053, d["y0"] + rhh * 0.50, zf),
                   (xc + 0.053, d["y0"] + rhh * 0.72, zf), (xc - 0.053, d["y0"] + rhh * 0.72, zf)])
    A.add(TELA, labf.buffer(0.9))
    A.add(OFFWHITE, labf)
    slot = P.quad([(xc - 0.038, d["y0"] + rhh * 0.26, zf), (xc + 0.038, d["y0"] + rhh * 0.26, zf),
                   (xc + 0.038, d["y0"] + rhh * 0.37, zf), (xc - 0.038, d["y0"] + rhh * 0.37, zf)])
    A.add(TELA, slot)

    # --- la senal: una cinta lima sale del cajon y barre la lamina (gesto fluido, como el trazo de 01)
    ox, oy = P((xc, d["y1"], zf - 0.10))
    ctrl = [(ox, oy + 6), (ox + 2, oy - 26), (ox + 18, oy - 56), (ox + 52, oy - 66), (ox + 84, oy - 48),
            (ox + 90, oy - 12), (ox + 72, oy + 20), (ox + 44, oy + 24), (ox + 30, oy + 4), (ox + 42, oy - 22),
            (ox + 70, oy - 26), (ox + 92, oy + 6), (ox + 98, oy + 66), (ox + 84, oy + 122), (ox + 48, oy + 158),
            (ox - 8, oy + 176), (ox - 70, oy + 180), (ox - 112, oy + 172)]
    cpts = densify(smooth_open(ctrl, n=40), 0.6)
    ws = nib_widths(cpts, 2.0, 13.0, nib_deg=-40, end0=2.6, end1=2.0, ramp=0.06,
                    scale=lambda t: 1.0 - 0.25 * t)
    n = len(cpts)
    over_rng = [(int(n * OV0), int(n * OV1))]
    under, joint, over = ribbon_crossed(cpts, ws, over_rng, gap=1.7)
    A.add(TELA, under.buffer(1.8))
    A.add(LIME, under)
    A.add(TELA, joint)
    A.add(LIME, over)
    # el cajon tapa el arranque de la cinta (sale de dentro)
    A.add(TELA, ff.buffer(1.2))
    A.add(LIME, ff)
    A.add(TELA, labf.buffer(0.9))
    A.add(OFFWHITE, labf)
    A.add(TELA, slot)
    return A


def signal_art(sc, fx, fy, fw, fh, k):
    A = signal_scene()
    A.place(sc, fx, fy, fw, fh)
    t = 1.5 * k if k >= 0.99 else 1.2
    sc.add(GRAPHITE, frame(fx, fy, fw, fh, t))


# ======================================================== 11 LEAP
def jumper(ox, oy, s=1.0, rot=0.0):
    """Silueta plana sin rostro en pleno salto (grand jete) hacia la derecha. Cadera en el origen, mm."""
    J = dict(hip=(0, 0), sh=(29, -25), head=(39, -37),
             f_elb=(47, -30), f_hand=(64, -28), b_elb=(13, -38), b_hand=(-1, -49),
             f_knee=(25, 7), f_ankle=(47, 12), b_knee=(-24, 9), b_ankle=(-46, 5))
    parts = []
    # torso: espalda curva y pecho, de la pelvis a los hombros
    parts.append(shape((-8, -2), [("C", (0, -14), (14, -28), (27, -31)), ("C", (33, -32), (37, -27), (35, -21)),
                                  ("C", (29, -10), (17, 3), (6, 8)), ("C", (-1, 10), (-9, 6), (-8, -2))]))
    parts.append(taper([(31, -27), (36, -32)], 7.5, 6.5))
    parts.append(ellipse(J["head"][0], J["head"][1], 6.0, 7.0, -30))
    parts.append(taper(smooth_open([(30, -25), J["f_elb"], J["f_hand"]]), 7.0, 4.0))
    parts.append(ellipse(J["f_hand"][0] + 2.0, J["f_hand"][1], 3.6, 2.8, 5))
    parts.append(taper(smooth_open([(26, -25), J["b_elb"], J["b_hand"]]), 6.8, 3.9))
    parts.append(ellipse(J["b_hand"][0] - 1.0, J["b_hand"][1] - 1.6, 3.2, 2.8, 55))
    parts.append(taper(smooth_open([(4, 1), (14, 5), J["f_knee"]]), 16.0, 10.0))
    parts.append(taper(smooth_open([J["f_knee"], (36, 10), J["f_ankle"]]), 10.0, 5.6))
    fa = J["f_ankle"]
    parts.append(shape((fa[0] - 3, fa[1] - 3.4), [("L", (fa[0] + 8.5, fa[1] - 1.8)),
                                                ("C", (fa[0] + 11, fa[1] - 1.2), (fa[0] + 11, fa[1] + 3.2), (fa[0] + 8, fa[1] + 3.4)),
                                                ("L", (fa[0] - 3, fa[1] + 2.8))]))
    parts.append(taper(smooth_open([(-4, 1), (-14, 6), J["b_knee"]]), 15.0, 9.6))
    parts.append(taper(smooth_open([J["b_knee"], (-35, 8), J["b_ankle"]]), 9.6, 5.4))
    ba = J["b_ankle"]
    parts.append(ellipse(ba[0] - 3.5, ba[1] - 0.6, 5.2, 2.9, -8))
    g = unary_union(parts)
    g = g.buffer(1.6, join_style=1).buffer(-1.6, join_style=1)
    T = lambda geom: affinity.translate(affinity.scale(affinity.rotate(geom, rot, origin=(0, 0)), s, s, origin=(0, 0)), ox, oy)
    return T(g), T(Point(ba[0] - 4, ba[1] - 1))


LEAP_CAM = dict(cam_pos=(3.6, 1.4, 30.0), pitch=7.0, scale=380.0, shift=(150.0, 196.0))
LEAP_FIG = dict(x=186.0, y=84.0, s=1.30, rot=-3.0)
LEAP_DISC = dict(cx=166.0, cy=118.0, r=98.0)


def leap_scene():
    A = Art()
    c = LEAP_CAM
    P = Cam(pos=c["cam_pos"], yaw=0.0, f=1.0, scale=c["scale"], shift=c["shift"], pitch=c["pitch"])
    Q = P.quad
    GAP0, GAP1 = 0.0, 7.4
    RA, RB = 0.0, -2.6
    ZF, ZK = 0.0, -60.0
    DEEP = -90.0

    # --- disco art deco en grafito detras de la figura, partido con franjas de tela
    d = LEAP_DISC
    disc = Point(d["cx"], d["cy"]).buffer(d["r"], 256)
    stripes = []
    y = d["cy"] + 4
    gap = 1.8
    while y < d["cy"] + d["r"]:
        stripes.append(box(0, y, 300, y + gap))
        y += gap + max(2.6, 13 - (y - d["cy"]) * 0.12)
        gap += 0.55
    A.add(GRAPHITE, disc.difference(unary_union(stripes)))

    # --- ciudad lejana abajo, en el fondo del vacio (siluetas con perfil y rayado)
    import random
    rnd = random.Random(5)
    far = []
    x = -60.0
    while x < 70:
        w = rnd.uniform(3.0, 7.0)
        h = rnd.uniform(-62, -48)
        far.append(Q([(x, DEEP, -140), (x + w, DEEP, -140), (x + w, h, -140), (x, h, -140)]))
        x += w + rnd.uniform(0.6, 2.0)
    farg = unary_union(far).intersection(box(-50, 0, 350, 400))
    A.add(TELA, farg.buffer(1.6))
    A.add(GRAPHITE, hatch(farg, 0, 3.0, 1.5))
    A.add(GRAPHITE, farg.difference(farg.buffer(-1.6)))

    # --- edificio B (destino, mas bajo, a la derecha)
    wallB = Q([(GAP1, RB, ZF), (GAP1, RB, ZK), (GAP1, DEEP, ZK), (GAP1, DEEP, ZF)])
    frontB = Q([(GAP1, RB, ZF), (GAP1 + 30, RB, ZF), (GAP1 + 30, DEEP, ZF), (GAP1, DEEP, ZF)])
    roofB = Q([(GAP1, RB, ZF), (GAP1 + 30, RB, ZF), (GAP1 + 30, RB, ZK), (GAP1, RB, ZK)])
    A.add(TELA, unary_union([wallB, frontB, roofB]).buffer(1.6))
    A.add(GRAPHITE, wallB)
    A.add(TELA, hatch_lines(wallB, [[P((GAP1, RB - 0.9 - 3.1 * i, ZF)), P((GAP1, RB - 0.9 - 3.1 * i, ZK))] for i in range(30)], 2.4))
    A.add(GRAPHITE, roofB)
    # fachada B: tela con ventanas corridas (franjas de grafito)
    A.add(TELA, frontB)
    A.add(GRAPHITE, frontB.difference(frontB.buffer(-1.6)))
    for i in range(30):
        yy = RB - 1.0 - 3.1 * i
        A.add(GRAPHITE, Q([(GAP1 + 0.5, yy, ZF), (GAP1 + 30, yy, ZF), (GAP1 + 30, yy - 0.75, ZF), (GAP1 + 0.5, yy - 0.75, ZF)]))
    A.add(OFFWHITE, line([P((GAP1, RB, ZF)), P((GAP1 + 30, RB, ZF))], 1.8))  # canto de luz del destino

    # --- edificio A (despegue, a la izquierda): su muro al hueco en sombra
    wallA = Q([(GAP0, RA, ZF), (GAP0, RA, ZK), (GAP0, DEEP, ZK), (GAP0, DEEP, ZF)])
    frontA = Q([(GAP0 - 30, RA, ZF), (GAP0, RA, ZF), (GAP0, DEEP, ZF), (GAP0 - 30, DEEP, ZF)])
    roofA = Q([(GAP0 - 30, RA, ZF), (GAP0, RA, ZF), (GAP0, RA, ZK), (GAP0 - 30, RA, ZK)])
    A.add(TELA, unary_union([frontA, roofA]).buffer(1.6))
    A.add(TELA, wallA.buffer(1.6))
    A.add(TELA, wallA)
    A.add(GRAPHITE, hatch_lines(wallA, [[P((GAP0, RA - 0.6 - 3.1 * i, ZF)), P((GAP0, RA - 0.6 - 3.1 * i, ZK))] for i in range(30)], 1.6))
    A.add(GRAPHITE, roofA)
    A.add(GRAPHITE, frontA)
    for i in range(30):
        yy = RA - 1.0 - 3.1 * i
        A.add(TELA, Q([(GAP0 - 30, yy, ZF), (GAP0 - 0.5, yy, ZF), (GAP0 - 0.5, yy - 0.75, ZF), (GAP0 - 30, yy - 0.75, ZF)]))
    A.add(OFFWHITE, line([P((GAP0 - 30, RA, ZF)), P((GAP0, RA, ZF))], 1.8))  # canto de despegue
    # antepecho: el borde exacto del que salta
    A.add(OFFWHITE, Q([(GAP0 - 0.35, RA, ZF), (GAP0, RA, ZF), (GAP0, RA - 0.9, ZF), (GAP0 - 0.35, RA - 0.9, ZF)]))

    # --- figura y estela caligrafica
    f = LEAP_FIG
    fig, foot = jumper(f["x"], f["y"], s=f["s"], rot=f["rot"])
    ex, ey = P((GAP0 - 0.1, RA, ZF))
    ctrl = TRAIL(ex, ey, foot.x, foot.y)
    cpts = densify(smooth_open(ctrl, n=40), 0.6)
    ws = nib_widths(cpts, 3.0, 13.0, nib_deg=-20, end0=2.4, end1=2.0, ramp=0.10,
                    scale=lambda t: (0.55 + 0.45 * t / 0.25) if t < 0.25 else max(0.22, 1.0 - 0.95 * (t - 0.25) / 0.75))
    tr = ribbon(cpts, ws)
    # eco: segundo trazo mas fino, por debajo, que se queda antes (la doble curva de la pluma)
    e_ctrl = [(x + 9 + i * 1.5, y + 9 - i * 0.5) for i, (x, y) in enumerate(ctrl)]
    e_pts = densify(smooth_open(e_ctrl, n=40), 0.6)
    e_pts = e_pts[: int(len(e_pts) * 0.78)]
    e_ws = nib_widths(e_pts, 1.8, 5.2, nib_deg=-20, end0=1.8, end1=1.8, ramp=0.2)
    echo = ribbon(e_pts, e_ws)
    A.add(TELA, echo.buffer(1.8))
    A.add(OFFWHITE, echo)
    A.add(TELA, tr.buffer(1.8))
    A.add(OFFWHITE, tr)
    A.add(TELA, fig.buffer(2.2))
    A.add(OFFWHITE, fig)

    return A


def TRAIL(ex, ey, fx, fy):
    """Estela: sale del borde como un latigazo y sube en arco hasta el pie trasero."""
    # arco completo del salto: del borde de despegue, por debajo de la figura, hasta quedar en el aire
    # antes del borde de aterrizaje (el salto aun no termina)
    return [(ex + 1, ey - 2), (ex + 4, ey - 22), (ex + 14, ey - 40), (ex + 30, ey - 50), (ex + 50, ey - 55)]


def leap_art(sc, fx, fy, fw, fh, k):
    A = leap_scene()
    A.place(sc, fx, fy, fw, fh)




# ======================================================== 12 HORIZON
H_DY = -20.0


def dome_top(cx, base, hw, h, skew=0.0, n=64):
    pts = []
    for i in range(n + 1):
        u = -1 + 2 * i / n
        uu = (u - skew * (1 - u * u) * 0.35)
        pts.append((cx + hw * u, base + H_DY - h * max(0.0, 1 - uu * uu) ** 0.62))
    return pts


def dome(cx, base, hw, h, skew=0.0, n=64):
    """Loma redondeada: casquete algo asimetrico (skew -1..1 desplaza la cima)."""
    pts = []
    for i in range(n + 1):
        u = -1 + 2 * i / n
        x = cx + hw * u
        uu = (u - skew * (1 - u * u) * 0.35)
        y = base + H_DY - h * max(0.0, 1 - uu * uu) ** 0.62
        pts.append((x, y))
    return Polygon(pts + [(cx + hw, 330), (cx - hw, 330)]).buffer(0)


# capas de atras hacia delante: (tinta cuerpo, tinta luz, lista de lomas (cx, base, semiancho, alto, skew))
H_LAYERS = [
    (OFFWHITE, None, [(-10, 156, 60, 9, 0.2), (70, 156, 55, 12, -0.2), (150, 156, 60, 8, 0.3), (230, 156, 60, 13, 0), (310, 156, 50, 9, 0)]),
    (GRAPHITE, OFFWHITE, [(20, 176, 70, 22, 0.2), (120, 176, 62, 18, -0.3), (205, 176, 58, 24, 0.1), (290, 176, 60, 17, 0)]),
    (TELA, OFFWHITE, [(-10, 206, 85, 38, 0.3), (110, 206, 72, 30, -0.1), (230, 206, 92, 40, 0.2)]),
    (GRAPHITE, OFFWHITE, [(40, 246, 120, 52, 0.25), (262, 246, 105, 44, -0.2)]),
    (TELA, GRAPHITE, [(150, 300, 210, 46, 0.1)]),
]

LIT = {1: (0.07, 0.03), 2: (0.11, 0.05), 3: (0.20, 0.08), 4: (0.24, 0.12)}
# sendero por tramos: (capa, [(x, y, ancho)]) ; cada tramo nace escondido tras la cresta de delante
# sendero (coordenadas ya en el campo): tramo cercano continuo que muere en la cresta de la loma media,
# y tramo lejano que reaparece pequeno
H_PATH_NEAR = [(204, 302, 60), (178, 288, 50), (150, 275, 40), (134, 262, 32), (140, 248, 25), (160, 236, 20),
               (184, 226, 16), (200, 214, 12.5), (198, 202, 10.5), (186, 192, 9)]
H_PATH_FAR = [(148, 170, 4.4), (154, 158, 3.6), (164, 150, 2.9), (176, 145, 2.2)]
H_PATH_SEGS = []

H_CLOUDS = [
    [(26, 96), (110, 80), (206, 76), (252, 80)],
    [(132, 112), (200, 101), (268, 100), (292, 104)],
]


def horizon_scene(debug=False):
    A = Art()
    regions = []
    for i, c in enumerate(H_CLOUDS):
        pts = densify(smooth_open(c, n=30), 0.6)
        ws = nib_widths(pts, 2.0, 2.0, nib_deg=80, end0=1.8, end1=1.8, ramp=0.45, scale=lambda t: 1 + (3.2 - i * 0.9) * math.sin(math.pi * t) ** 1.5)
        A.add(GRAPHITE, ribbon(pts, ws))
    for k, (body, lit, domes) in enumerate(H_LAYERS):
        layer = []
        for (cx, base, hw, h, sk) in domes:
            d = dome(cx, base, hw, h, sk)
            layer.append(d)
            top = dome_top(cx, base, hw, h, sk)
            A.add(TELA, d.intersection(line(top, 3.2)).union(line(top, 3.2).difference(box(-999, base + H_DY - 0.5, 999, 999))))
            if body is not TELA:
                A.add(body, d)
            else:
                A.add(TELA, d)
            if lit is not None:
                ext = d.union(box(cx - hw - 400, base + H_DY - 2, cx + hw, 340))
                lg = d.difference(affinity.translate(ext, hw * LIT[k][0], h * LIT[k][1]))
                A.add(lit, clean(lg, 1.0))
        regions.append(unary_union(layer))
        # sendero: tramos de esta capa
        for seg in H_PATH_SEGS:
            if seg[0] != k:
                continue
            pts = smooth_open([(x, y + H_DY) for x, y, w in seg[1]], n=30)
            pts = densify(pts, 0.5)
            ws = _interp_w(seg[1], pts)
            g = ribbon(pts, ws).intersection(regions[k])
            A.add(TELA, g.buffer(1.0).intersection(regions[k]))
            A.add(LIME, g)
    def path_geom(keys):
        pts = densify(smooth_open([(x, y) for x, y, w in keys], n=30), 0.5)
        return ribbon(pts, _interp_w(keys, pts))
    # tramo lejano: sobre la capa 1, tapado por lo que tiene delante
    far = path_geom(H_PATH_FAR).intersection(regions[1]).difference(unary_union(regions[2:]))
    A.add(LIME, clean(far, 0.6))
    # tramo cercano: por encima de todo, hasta la cresta de la loma media derecha
    cxm, bm, hwm, hm, skm = H_LAYERS[3][2][1]
    hill_m = unary_union([dome(cxm, bm, hwm, hm, skm), box(-10, bm + H_DY - 0.5, 310, 330)])
    near = path_geom(H_PATH_NEAR).buffer(5, join_style=1).buffer(-5, join_style=1).intersection(unary_union([hill_m, regions[4]]))
    A.add(TELA, near.buffer(1.6).intersection(unary_union([hill_m, regions[4]])))
    A.add(LIME, near)
    if debug:
        for y in range(0, 290, 10):
            A.add(GRAPHITE, box(0, y, 4 if y % 50 else 10, y + 0.6))
        for x in range(0, 300, 10):
            A.add(GRAPHITE, box(x, 0, x + 0.6, 4 if x % 50 else 10))
    return A


def _interp_w(keys, pts):
    import bisect
    Lc = [0.0]
    for p0, p1 in zip(pts, pts[1:]):
        Lc.append(Lc[-1] + math.dist(p0, p1))
    Lk = [0.0]
    for (x0, y0, _), (x1, y1, _) in zip(keys, keys[1:]):
        Lk.append(Lk[-1] + math.dist((x0, y0), (x1, y1)))
    ws = []
    for l in Lc:
        t = l / max(1e-6, Lc[-1]) * Lk[-1]
        i = min(len(Lk) - 2, max(0, bisect.bisect_right(Lk, t) - 1))
        u = (t - Lk[i]) / max(1e-6, Lk[i + 1] - Lk[i])
        ws.append(keys[i][2] + (keys[i + 1][2] - keys[i][2]) * u)
    return ws


def horizon_art(sc, fx, fy, fw, fh, k):
    A = horizon_scene()
    A.place(sc, fx, fy, fw, fh)
    t = 1.5 * k if k >= 0.99 else 1.2
    sc.add(GRAPHITE, frame(fx, fy, fw, fh, t))


# ======================================================== util comun
def raster(scene, dpi=DPI, background=None):
    """Como lamina.rasterize, pero cada poligono se pinta en su propia mascara:
    las islas dentro de huecos de otro poligono no se borran."""
    import numpy as np
    from PIL import Image, ImageDraw
    px = dpi / MM_PER_IN
    W, H = round(scene.w * px), round(scene.h * px)
    out = np.zeros((H, W, 4), np.uint8)
    if background:
        c = tuple(int(background[i:i + 2], 16) for i in (1, 3, 5))
        out[:, :, :3] = c
        out[:, :, 3] = 255
    from lamina import _polys
    for ink, g in scene.resolve().items():
        c = tuple(int(ink[i:i + 2], 16) for i in (1, 3, 5))
        acc = np.zeros((H, W), bool)
        for p in _polys(g):
            minx, miny, maxx, maxy = p.bounds
            x0, y0 = max(0, int(minx * px) - 2), max(0, int(miny * px) - 2)
            x1, y1 = min(W, int(maxx * px) + 3), min(H, int(maxy * px) + 3)
            if x1 <= x0 or y1 <= y0:
                continue
            m = Image.new("1", (x1 - x0, y1 - y0), 0)
            dr = ImageDraw.Draw(m)
            dr.polygon([(x * px - x0, y * px - y0) for x, y in p.exterior.coords], fill=1)
            for r in p.interiors:
                dr.polygon([(x * px - x0, y * px - y0) for x, y in r.coords], fill=0)
            acc[y0:y1, x0:x1] |= np.asarray(m, bool)
        out[acc, :3] = c
        out[acc, 3] = 255
    return Image.fromarray(out, "RGBA")


def sizes():
    return [("adulto-M", Layout(300)), ("infantil-14", Layout(250, kids=True)), ("infantil-12", Layout(220, kids=True))]


PIECES = {
    "10": ("10-signal", "SIGNAL", "ONE CLEAR CHOICE"),
    "11": ("11-leap", "LEAP", "BEFORE YOU FEEL READY"),
    "12": ("12-horizon", "HORIZON", "THE LONG VIEW"),
}


def back(num, L):
    folder, title, cap = PIECES[num]
    sc = Scene(L.W, 10)
    fx, fy, fw, fh = L.field
    ART[num](sc, fx, fy, fw, fh, L.k)
    lamina_base(sc, L, num, title, cap)
    return sc


ART = {"10": signal_art, "11": leap_art, "12": horizon_art}


def quick(num, outdir, dpi=60):
    sc = back(num, Layout(300))
    p = os.path.join(outdir, f"q{num}.png")
    raster(sc, dpi=dpi, background=CHARCOAL).convert("RGB").save(p)
    return p


LIGHT = {OFFWHITE: CHARCOAL}


def export(sc, folder, stem, report):
    os.makedirs(folder, exist_ok=True)
    write_svg(sc, os.path.join(folder, stem + ".svg"))
    img = raster(sc)
    img.save(os.path.join(folder, stem + ".png"), dpi=(DPI, DPI))
    report[stem] = qa(img)
    raster(sc, dpi=72, background=CHARCOAL).convert("RGB").save(os.path.join(folder, stem + "-preview-oscura.jpg"), quality=92)
    ls = sc.recolor(LIGHT)
    write_svg(ls, os.path.join(folder, stem + "-clara.svg"))
    limg = raster(ls)
    limg.save(os.path.join(folder, stem + "-clara.png"), dpi=(DPI, DPI))
    report[stem + "-clara"] = qa(limg)
    raster(ls, dpi=72, background="#FFFFFF").convert("RGB").save(os.path.join(folder, stem + "-clara-preview-blanco.jpg"), quality=92)


def build(num, report):
    folder = PIECES[num][0]
    out = os.path.join(ROOT, folder, "salida", "v3")
    for tag, L in sizes():
        sc = back(num, L)
        export(sc, out, f"1-espalda-{tag}", report)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--quick"]:
        for n in sys.argv[3:]:
            print(quick(n, sys.argv[2], 90))
        sys.exit(0)
    rep = {}
    for n in sys.argv[1:] or list(PIECES):
        r = {}
        build(n, r)
        rep[n] = r
        print(n, json.dumps(r, ensure_ascii=False))
    with open(os.path.join(ROOT, "tools", "qa-10-12-v3.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
