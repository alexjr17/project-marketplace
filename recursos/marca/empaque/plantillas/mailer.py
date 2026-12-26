"""Generador paramétrico de cajas mailer TOCLEX (estilo FEFCO 0427: autoarmable, paredes dobles con
pestañas de anclaje, tapa con lengüeta y orejas). Recibe la medida INTERNA (largo x ancho x alto, en mm)
y dibuja el troquel completo, la cara exterior y la cara interior con el sistema gráfico de la marca.

Uso suelto:
    python mailer.py --largo 300 --ancho 230 --alto 70 --nombre prueba
    (o con --tipo prendas|abrigo|gorra|mug|cuadro para usar los textos de esa caja)
"""
import json, math, pathlib
from shapely.geometry import Polygon, box as sbox, Point, LineString
from shapely.ops import unary_union
from shapely import affinity
from comun import *

T = 1.5          # espesor del microcorrugado flauta E (mm)
BLEED = 3.0


# ============================== Geometría ==============================
def geometry(L, W, H, t=T):
    Lb, Wb = L + 2 * t, W + t
    FI, BWh, LID = H - t, H + t, Wb + 2 * t
    TUCK = round(min(.8 * H, 55), 1)
    SI = H - t
    y1 = FI; y2 = y1 + H; y3 = y2 + Wb; y4 = y3 + BWh; y5 = y4 + LID; y6 = y5 + TUCK
    E = round(min(55, Wb / 2 - 8, H * 1.1), 1)          # orejas de las paredes delantera y trasera
    D = round(min(H - 8, 60), 1)                          # aletas de la tapa
    notch_r = round(min(12, H * .22), 1)

    P = {}
    P["base"] = (0, y2, Lb, y3)
    P["fi"] = (0, 0, Lb, y1)
    P["fo"] = (0, y1, Lb, y2)
    P["bw"] = (0, y3, Lb, y4)
    P["lid"] = (0, y4, Lb, y5)
    P["tuck"] = (2, y5, Lb - 2, y6)
    P["so_l"] = (-H, y2, 0, y3)
    P["so_r"] = (Lb, y2, Lb + H, y3)
    P["si_l"] = (-H - SI, y2 + 2, -H, y3 - 2)
    P["si_r"] = (Lb + H, y2 + 2, Lb + H + SI, y3 - 2)

    shapes = [sbox(*P[k]) for k in ("base", "fi", "fo", "bw", "lid", "so_l", "so_r")]
    # paredes laterales interiores con chaflán en las puntas
    ch = min(8, SI * .2)
    for k, sgn in (("si_l", -1), ("si_r", 1)):
        x0, ya, x1, yb = P[k]
        free = x0 if sgn < 0 else x1
        hinge = x1 if sgn < 0 else x0
        shapes.append(Polygon([(hinge, ya), (free, ya + ch), (free, yb - ch), (hinge, yb)]))
    # lengüeta con esquinas redondeadas
    tx0, ty0, tx1, ty1 = P["tuck"]
    r = min(10, TUCK * .3)
    tuck = sbox(tx0, ty0, tx1, ty1 - r).union(sbox(tx0 + r, ty0, tx1 - r, ty1)) \
        .union(Point(tx0 + r, ty1 - r).buffer(r, 32)).union(Point(tx1 - r, ty1 - r).buffer(r, 32))
    shapes.append(tuck)
    # pestañas de anclaje
    tabs, slots = [], []
    tw_ = min(40, Lb * .16)
    for cx in (Lb * .25, Lb * .75):
        tabs.append(Polygon([(cx - tw_ / 2, 0), (cx - tw_ / 2 + 2, -5), (cx + tw_ / 2 - 2, -5), (cx + tw_ / 2, 0)]))
        slots.append(sbox(cx - tw_ / 2 - .5, y2 + .75, cx + tw_ / 2 + .5, y2 + 3.75))
    th = min(40, Wb * .2)
    ym = (y2 + y3) / 2
    for cy in (ym - Wb * .22, ym + Wb * .22):
        x = -H - SI
        tabs.append(Polygon([(x, cy - th / 2), (x - 5, cy - th / 2 + 2), (x - 5, cy + th / 2 - 2), (x, cy + th / 2)]))
        x = Lb + H + SI
        tabs.append(Polygon([(x, cy - th / 2), (x + 5, cy - th / 2 + 2), (x + 5, cy + th / 2 - 2), (x, cy + th / 2)]))
        slots.append(sbox(.75, cy - th / 2 - .5, 3.75, cy + th / 2 + .5))
        slots.append(sbox(Lb - 3.75, cy - th / 2 - .5, Lb - .75, cy + th / 2 + .5))
    shapes += tabs
    # orejas
    ef, eb = min(8, H * .15), min(5, H * .1)
    for sgn, x0 in ((-1, 0), (1, Lb)):
        xe = x0 + sgn * E
        shapes.append(Polygon([(x0, y1 + 2), (xe, y1 + 2 + ef), (xe, y2 - 1.5 - eb), (x0, y2 - 1.5)]))
        shapes.append(Polygon([(x0, y3 + 1.5), (xe, y3 + 1.5 + eb), (xe, y4 - 2 - ef), (x0, y4 - 2)]))
        tp = min(D * .6, 20, (y5 - y4) * .2)
        xd = x0 + sgn * D
        shapes.append(Polygon([(x0, y4 + 6), (xd, y4 + 6 + tp), (xd, y5 - 10 - tp), (x0, y5 - 10)]))
    notch = Point(Lb / 2, y1).buffer(notch_r, 48)
    cut = unary_union(shapes).difference(unary_union(slots + [notch]))

    folds = []
    nx0, nx1 = Lb / 2 - notch_r, Lb / 2 + notch_r
    folds += [((0, y1), (nx0, y1)), ((nx1, y1), (Lb, y1))]
    for y in (y2, y3, y4):
        folds.append(((0, y), (Lb, y)))
    folds.append(((2, y5), (Lb - 2, y5)))
    for x in (0, Lb):
        folds += [((x, y2), (x, y3)), ((x, y1 + 2), (x, y2 - 1.5)), ((x, y3 + 1.5), (x, y4 - 2)), ((x, y4 + 6), (x, y5 - 10))]
    for x in (-H, Lb + H):
        folds.append(((x, y2 + 2), (x, y3 - 2)))
    minx, miny, maxx, maxy = cut.bounds
    return dict(L=L, W=W, H=H, t=t, Lb=Lb, Wb=Wb, panels=P, cut=cut, folds=folds, bounds=(minx, miny, maxx, maxy),
                tuck=TUCK, notch=(Lb / 2, y1, notch_r), ys=(y1, y2, y3, y4, y5, y6))


# ============================== Dibujo de líneas ==============================
def path_from_geom(c, g):
    p = c.beginPath()
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    for poly in polys:
        for ring in [poly.exterior] + list(poly.interiors):
            pts = list(ring.coords)
            p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            p.close()
    return p


def draw_cut(c, G):
    c.saveState(); c.setStrokeColor(DIE_CUT); c.setLineWidth(.5 * PT); c.setStrokeOverprint(True)
    c.drawPath(path_from_geom(c, G["cut"]), stroke=1, fill=0)
    c.restoreState()


def draw_folds(c, G):
    c.saveState(); c.setStrokeColor(DIE_FOLD); c.setLineWidth(.5 * PT); c.setDash([3, 1.5]); c.setStrokeOverprint(True)
    for a, b in G["folds"]:
        c.line(*a, *b)
    c.restoreState()


# ============================== Textos por tipo ==============================
TIPOS = {   # solo para el cajetín (capa Notas): el arte es el mismo en todos los tamaños
    "prendas": dict(num="01", nombre="PRENDAS", lleva="Suéter básico · Camiseta · Blusón · Suéter oversize"),
    "abrigo": dict(num="02", nombre="ABRIGO", lleva="Hoodie · Buso"),
    "gorra": dict(num="03", nombre="GORRA", lleva="Gorra (con inserto de copa)"),
    "mug": dict(num="04", nombre="MUG", lleva="Mug 11 oz (con inserto plataforma + sticker Frágil)"),
    "cuadro": dict(num="05", nombre="CUADRO", lleva="Cuadro vertical u horizontal (con 4 esquineros + sticker Frágil)"),
    "tote": dict(num="06", nombre="TOTE", lleva="Tote bag doblada"),
}


def clamp(v, a, b):
    return max(a, min(b, v))


# ============================== Arte exterior ==============================
# Un solo diseño para toda la familia. Todo se ubica en fracciones del panel y se escala con el tamaño del
# panel respecto a la caja de referencia (la de prendas); los textos nunca bajan de MIN_PT.
REF_L, REF_W, REF_H = 303.0, 234.5, 60.0
MIN_PT = 5.5


def pt_(base, k):
    return max(base * k, MIN_PT)


def lid_exterior(c, P, w, h):
    """Tapa por fuera, en su marco de lectura (0,0 abajo-izquierda). Es la portada de redes llevada a la caja."""
    k = min(w / REF_L, h / REF_W)
    fx0, fx1 = w * .16, w * .84
    fy0, fy1 = h * .22, h * .78
    hairlines(c, [fx0, fx1], [fy0, fy1], (0, 0, w, h), P.S_LINE_D, w=max(.5 * k, .35))
    stripe(c, fx1, fy0, w - fx1 + BLEED, fy1 - fy0, [None, P.S_GR, P.S_LI])
    lw = (fx1 - fx0) * .62
    lw_, lh_ = svg_size("toclex-logo-light.svg", w=lw)
    cx, cy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
    draw_svg(c, "toclex-logo-light.svg", cx - lw_ / 2, cy - lh_ / 2 + 3 * k, w=lw, cmap={"#F3F3EE": P.REV, "#ABD04C": P.S_LI})
    c.setFillColor(P.S_LI); c.rect(cx - 7 * k, cy - lh_ / 2 - 5 * k, 14 * k, 1.1 * k, stroke=0, fill=1)
    pt = pt_(7.5, k); ins = 5 * k
    ytop = fy1 - ins - pt * PT * .75
    text(c, "PRENDAS CON IDENTIDAD", fx0 + ins, ytop, SB, pt, P.REV, track=.28)
    text(c, "TOCLEX.COM", fx1 - ins, ytop, SB, pt, P.REV, track=.28, align="right")
    text(c, "HAZLO TUYO", cx, fy0 + ins + .2 * pt * PT, SB, pt, P.REV, track=.34, align="center")
    text(c, "MADE WITH INTENTION", fx0 + ins, fy0 + ins + .2 * pt * PT, SB, pt_(6.4, k), P.S_GR, track=.28)
    text(c, "TOCLEX.COM/REDES", fx1 - ins, fy0 + ins + .2 * pt * PT, SB, pt_(6.4, k), P.S_GR, track=.28, align="right")


def wall_label(c, P, w, h, left, right):
    k = min(w / REF_W, h / REF_H)
    pt = pt_(6.5, k)
    yb = h * .42
    text(c, left, w * .06, yb, SB, pt, P.REV, track=.28)
    text(c, right, w * .94, yb, SB, pt, P.S_GR, track=.28, align="right")


def in_frame(c, rect, rot):
    """Marco local de un panel. rot: 0 (arriba = +y), 180, 90 (arriba = -x) o -90 (arriba = +x)."""
    x0, y0, x1, y1 = rect
    c.saveState()
    if rot == 0: c.translate(x0, y0); return x1 - x0, y1 - y0
    if rot == 180: c.translate(x1, y1); c.rotate(180); return x1 - x0, y1 - y0
    if rot == 90: c.translate(x1, y0); c.rotate(90); return y1 - y0, x1 - x0       # arriba hacia -x
    if rot == -90: c.translate(x0, y1); c.rotate(-90); return y1 - y0, x1 - x0     # arriba hacia +x


def exterior_art(c, P, G, tipo=None):
    Pn = G["panels"]
    bleed = G["cut"].buffer(BLEED, join_style=2, mitre_limit=3)
    c.saveState()
    c.clipPath(path_from_geom(c, bleed), stroke=0, fill=0)
    c.setFillColor(P.S_CH)
    x0, y0, x1, y1 = bleed.bounds
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=0, fill=1)
    # Tapa (se lee desde el frente con la caja cerrada: arriba = bisagra, girada 180°)
    w, h = in_frame(c, Pn["lid"], 180)
    lid_exterior(c, P, w, h); c.restoreState()
    # Pared delantera (girada 180°): HAZLO TUYO; la muesca para el pulgar queda arriba al centro
    w, h = in_frame(c, Pn["fo"], 180)
    k = min(w / REF_L, h / REF_H)
    text(c, "HAZLO TUYO", w / 2, h * .36, SB, pt_(8, k), P.REV, track=.36, align="center")
    c.restoreState()
    # Paredes laterales y trasera
    w, h = in_frame(c, Pn["so_r"], -90); wall_label(c, P, w, h, "TOCLEX", "HAZLO TUYO"); c.restoreState()
    w, h = in_frame(c, Pn["so_l"], 90); wall_label(c, P, w, h, "TOCLEX.COM/REDES", "REDES Y WHATSAPP"); c.restoreState()
    w, h = in_frame(c, Pn["bw"], 0); wall_label(c, P, w, h, "HECHO EN COLOMBIA", "MADE WITH INTENTION"); c.restoreState()
    # Base (fondo): ícono y descripción, discreto
    w, h = in_frame(c, Pn["base"], 180)
    k = min(w / REF_L, h / (REF_W - 3))
    iw = max(22 * k, 10)
    draw_svg(c, "toclex-icon-light.svg", w / 2 - iw / 2, h / 2 + 2 * k, w=iw, cmap={"#F3F3EE": P.REV, "#ABD04C": P.S_LI})
    pt = pt_(6.5, k)
    y = h / 2 - 5 * k - 1
    text(c, "Ropa con temáticas que te representan", w / 2, y, R, pt, P.REV, align="center")
    text(c, "y prendas personalizadas.", w / 2, y - pt * PT * 1.5, R, pt, P.REV, align="center")
    c.restoreState()
    c.restoreState()


# ============================== Arte interior ==============================
def lid_interior(c, P, w, h):
    k = min(w / REF_L, h / REF_W)
    m = w * .057
    top_band, bot_band = h * .1, h * .12
    fy, by = h - top_band, bot_band
    hairlines(c, [m * .62], [fy, by], (0, 0, w, h), P.S_LINE, w=max(.5 * k, .35))
    stripe(c, -BLEED, by, m * .62 + BLEED, fy - by, [P.S_CH, P.S_GR, P.S_LI])
    pt = pt_(7, k)
    text(c, "MADE WITH INTENTION", m, fy + top_band / 2 - pt * PT * .35, SB, pt, P.S_GR, track=.3)
    iw = max(13 * k, 7)
    _, ih = svg_size("toclex-icon.svg", w=iw)
    draw_svg(c, "toclex-icon.svg", w - m - iw, fy + top_band / 2 - ih / 2, w=iw, cmap={"#1F1D1E": P.S_CH, "#ABD04C": P.S_LI})
    big = max(92 * k, 22)
    yb = by + (fy - by) * .44
    wy = text(c, "Ya es tuyo", m - big * PT * .05, yb, DSB, big, P.S_CH, track=-.02)
    text(c, ".", m - big * PT * .05 + wy + .3 * k, yb, DSB, big, P.S_LI)
    sub = pt_(13, k)
    y = yb - big * PT * .36
    for ln in ["Las mejores ideas no se quedan en la mente.", "Se crean. Se usan. Se viven."]:
        text(c, ln, m, y, R, sub, P.S_CH); y -= sub * PT * 1.45
    text(c, "MUÉSTRANOS CÓMO LO LLEVAS", m, by / 2 - pt * PT * .35, SB, pt, P.S_GR, track=.3)
    text(c, "toclex.com/redes", w - m, by / 2 - pt * PT * .35, SB, pt * 1.25, P.S_CH, align="right")


def interior_art(c, P, G, tipo, cx2):
    """Cara interior vista desde dentro: el plano va en espejo (x -> cx2 - x); los textos se leen normal."""
    Pn = G["panels"]

    def mr(r):
        x0, y0, x1, y1 = r
        return (cx2 - x1, y0, cx2 - x0, y1)
    bleed = affinity.scale(G["cut"].buffer(BLEED, join_style=2, mitre_limit=3), xfact=-1, origin=(cx2 / 2, 0))
    c.saveState()
    c.clipPath(path_from_geom(c, bleed), stroke=0, fill=0)
    w, h = in_frame(c, mr(Pn["lid"]), 0)
    lid_interior(c, P, w, h); c.restoreState()
    # pared trasera por dentro (se ve al abrir, encima del papel seda)
    w, h = in_frame(c, mr(Pn["bw"]), 0)
    k = min(w / REF_L, h / REF_H)
    text(c, "SE CREAN · SE USAN · SE VIVEN", w / 2, h * .5, SB, pt_(6.5, k), P.S_GR, track=.32, align="center")
    c.restoreState()
    # base por dentro (aparece al sacar la prenda)
    w, h = in_frame(c, mr(Pn["base"]), 0)
    k = min(w / REF_L, h / (REF_W - 3))
    iw = max(16 * k, 9)
    draw_svg(c, "toclex-icon.svg", w / 2 - iw / 2, h / 2 + 1, w=iw, cmap={"#1F1D1E": P.S_CH, "#ABD04C": P.S_LI})
    text(c, "HECHO EN COLOMBIA", w / 2, h / 2 - 5 * k - 1, SB, pt_(6.5, k), P.S_CH, track=.3, align="center")
    c.restoreState()
    c.restoreState()


# ============================== Documento ==============================
MARGIN, FOOT = 30.0, 52.0


def page_geom(G):
    minx, miny, maxx, maxy = G["bounds"]
    PW = (maxx - minx) + 2 * MARGIN
    PH = (maxy - miny) + MARGIN + FOOT
    ox, oy = MARGIN - minx, FOOT - miny
    return PW, PH, ox, oy


def notes(c, G, PW, ox, oy, tipo, cara, spec):
    """Cotas, leyenda y cajetín (capa que no se imprime)."""
    L, W, H = G["L"], G["W"], G["H"]
    minx, miny, maxx, maxy = G["bounds"]
    c.saveState(); c.translate(-ox, -oy)
    x, y = MARGIN, 10
    t = TIPOS.get(tipo, dict(num="--", nombre=tipo.upper(), lleva=""))
    text(c, f"TOCLEX · EMPAQUE {t['num']} {t['nombre']} · CAJA MAILER AUTOARMABLE (TIPO FEFCO 0427) · {cara}", x, y + 30, SB, 11, NOTE)
    text(c, f"Medida interna {fmt(L / 10)} × {fmt(W / 10)} × {fmt(H / 10)} cm (largo × ancho × alto)  ·  "
            f"plano abierto {fmt(maxx - minx)} × {fmt(maxy - miny)} mm  ·  escala 1:1  ·  sangrado {fmt(BLEED)} mm  ·  "
            f"microcorrugado flauta E (t = {fmt(G['t'])} mm)", x, y + 22, R, 8.5, NOTE)
    text(c, "Capas: «Arte» (imprime) · «Troquel-Corte» (rojo, línea continua) · «Troquel-Doblez» (cian, discontinua) · "
            "«Notas» (no imprime). Las líneas del troquel van en tintas directas con sobreimpresión: no se imprimen.", x, y + 15, R, 8.5, NOTE)
    text(c, ("Vista desde la cara EXTERIOR." if cara == "CARA EXTERIOR" else
             "Vista desde la cara INTERIOR: el plano está en espejo respecto a la cara exterior.") +
         f"  Lleva: {t['lleva']}.  {spec}", x, y + 8, R, 8.5, NOTE)
    # leyenda
    lx = PW - MARGIN - 70
    c.setStrokeColor(DIE_CUT); c.setLineWidth(.8 * PT); c.line(lx, y + 31, lx + 12, y + 31)
    text(c, "Corte", lx + 15, y + 30, R, 8, NOTE)
    c.setStrokeColor(DIE_FOLD); c.setDash([3, 1.5]); c.line(lx, y + 25, lx + 12, y + 25); c.setDash([])
    text(c, "Doblez (hendido)", lx + 15, y + 24, R, 8, NOTE)
    c.restoreState()
    # cotas principales
    Lb, Wb = G["Lb"], G["Wb"]
    y1, y2, y3, y4, y5, y6 = G["ys"]
    c.saveState(); c.setStrokeColor(NOTE); c.setLineWidth(.3 * PT)

    def dim(xa, ya, xb, yb, label, off=(0, 0)):
        c.line(xa, ya, xb, yb)
        for px, py in ((xa, ya), (xb, yb)):
            c.circle(px, py, .6, stroke=1, fill=0)
        mx, my = (xa + xb) / 2 + off[0], (ya + yb) / 2 + off[1]
        text(c, label, mx, my, R, 7, NOTE, align="center")
    dim(0, y5 + 5, Lb, y5 + 5, f"{fmt(Lb)}", (0, 1.2))
    xr = maxx + 8
    for (a, b) in ((0, y1), (y1, y2), (y2, y3), (y3, y4), (y4, y5), (y5, y6)):
        c.line(xr, a, xr, b); c.line(xr - 1.5, a, xr + 1.5, a); c.line(xr - 1.5, b, xr + 1.5, b)
        c.saveState(); c.translate(xr + 3.5, (a + b) / 2); c.rotate(90); text(c, fmt(b - a), 0, 0, R, 7, NOTE, align="center"); c.restoreState()
    c.restoreState()


def build(tipo, L, W, H, out_pdf, spec="", label=None):
    G = geometry(L, W, H)
    PW, PH, ox, oy = page_geom(G)
    minx, miny, maxx, maxy = G["bounds"]
    cx2 = minx + maxx                      # eje de espejo para la cara interior
    tmp = TMP / f"mailer-{pathlib.Path(out_pdf).stem}"
    layers = {}
    for name in ("arte", "corte", "doblez", "notas"):
        cv = rlcanvas.Canvas(str(tmp) + f"-{name}.pdf", pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular")
        for page, cara in ((0, "CARA EXTERIOR"), (1, "CARA INTERIOR")):
            cv.setFont(R, 8); cv.scale(MM, MM); cv.translate(ox, oy)
            if page == 1:
                pass
            if name == "arte":
                P = Pal("print")
                if page == 0: exterior_art(cv, P, G)
                else: interior_art(cv, P, G, tipo, cx2)
            elif name in ("corte", "doblez"):
                cv.saveState()
                if page == 1:
                    cv.translate(cx2, 0); cv.scale(-1, 1)
                (draw_cut if name == "corte" else draw_folds)(cv, G)
                cv.restoreState()
            else:
                notes(cv, G, PW, ox, oy, tipo, cara, spec)
            cv.showPage()
        cv.save()
        layers[name] = pathlib.Path(str(tmp) + f"-{name}.pdf")
    compose_layers(out_pdf, [("Arte", layers["arte"], True), ("Troquel-Corte", layers["corte"], True),
                             ("Troquel-Doblez", layers["doblez"], True), ("Notas", layers["notas"], True)],
                   title=f"TOCLEX - Empaque {TIPOS.get(tipo, {}).get('num', '')} {tipo} - mailer {fmt(L/10)}x{fmt(W/10)}x{fmt(H/10)} cm")
    # versión RGB del arte (solo para las vistas previas) + geometría
    cv = rlcanvas.Canvas(str(tmp) + "-rgb.pdf", pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular")
    for page in (0, 1):
        cv.scale(MM, MM); cv.translate(ox, oy)
        P = Pal("rgb")
        if page == 0:
            exterior_art(cv, P, G)
        else:
            # el interior se imprime sobre cartón blanco: se pinta el papel para la vista previa
            b = affinity.scale(G["cut"].buffer(BLEED, join_style=2, mitre_limit=3), xfact=-1, origin=(cx2 / 2, 0))
            cv.setFillColor(HexColor("#F6F5F1")); cv.drawPath(path_from_geom(cv, b), stroke=0, fill=1)
            interior_art(cv, P, G, tipo, cx2)
        cv.showPage()
    cv.save()
    meta = dict(L=L, W=W, H=H, Lb=G["Lb"], Wb=G["Wb"], PW=PW, PH=PH, ox=ox, oy=oy, cx2=cx2,
                panels=G["panels"], ys=G["ys"], bounds=G["bounds"], tipo=tipo)
    (pathlib.Path(str(tmp) + "-meta.json")).write_text(json.dumps(meta), encoding="utf-8")
    return pathlib.Path(out_pdf), pathlib.Path(str(tmp) + "-rgb.pdf"), meta


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Troquel paramétrico de caja mailer TOCLEX (medida interna en mm)")
    ap.add_argument("--largo", type=float, required=True)
    ap.add_argument("--ancho", type=float, required=True)
    ap.add_argument("--alto", type=float, required=True)
    ap.add_argument("--tipo", default="prendas", choices=list(TIPOS))
    ap.add_argument("--nombre", default=None, help="nombre del PDF (sin extensión)")
    a = ap.parse_args()
    name = a.nombre or f"caja-{a.tipo}-{int(a.largo/10)}x{int(a.ancho/10)}x{int(a.alto/10)}cm"
    out = OUT2 / "cajas" / f"{name}.pdf"
    out.parent.mkdir(exist_ok=True)
    print(build(a.tipo, a.largo, a.ancho, a.alto, out)[0])
