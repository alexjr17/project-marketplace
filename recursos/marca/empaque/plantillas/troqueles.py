"""Insertos que van DENTRO de la caja mailer de la familia: plataforma del mug, base + puente de la gorra y esquineros del cuadro.
Mismo formato que las cajas: PDF 1:1 con capas Arte / Troquel-Corte / Troquel-Doblez / Notas."""
import json, pathlib
from shapely.geometry import Polygon, box as sbox, Point
from shapely.ops import unary_union
from shapely import affinity
from comun import *
from mailer import path_from_geom, draw_cut, draw_folds, BLEED

MARGIN, FOOT = 25.0, 40.0


def die_doc(out, G, title, lines, art_ext=None, art_int=None, legend_extra=None):
    """G: dict(cut=geom, folds=[((x,y),(x,y))]). art_ext(c, P) / art_int(c, P, cx2) dibujan el arte."""
    minx, miny, maxx, maxy = G["cut"].bounds
    PW, PH = (maxx - minx) + 2 * MARGIN, (maxy - miny) + MARGIN + FOOT
    ox, oy = MARGIN - minx, FOOT - miny
    cx2 = minx + maxx
    pages = [("CARA EXTERIOR", art_ext, False)] + ([("CARA INTERIOR", art_int, True)] if art_int else [])
    tmp = TMP / f"die-{pathlib.Path(out).stem}"
    paths = {}
    for name in ("arte", "corte", "doblez", "notas"):
        cv = rlcanvas.Canvas(str(tmp) + f"-{name}.pdf", pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular")
        for cara, art, mirror in pages:
            cv.setFont(R, 8); cv.scale(MM, MM); cv.translate(ox, oy)
            if name == "arte" and art:
                art(cv, Pal("print")) if not mirror else art(cv, Pal("print"), cx2)
            elif name in ("corte", "doblez"):
                cv.saveState()
                if mirror: cv.translate(cx2, 0); cv.scale(-1, 1)
                (draw_cut if name == "corte" else draw_folds)(cv, G)
                cv.restoreState()
            elif name == "notas":
                cv.translate(-ox, -oy)
                text(cv, f"{title} · {cara}" if len(pages) > 1 else title, MARGIN, 30, SB, 10, NOTE)
                for i, ln in enumerate(lines):
                    text(cv, ln, MARGIN, 23 - i * 6, R, 7.5, NOTE)
            cv.showPage()
        cv.save()
        paths[name] = pathlib.Path(str(tmp) + f"-{name}.pdf")
    compose_layers(out, [("Arte", paths["arte"], True), ("Troquel-Corte", paths["corte"], True),
                         ("Troquel-Doblez", paths["doblez"], True), ("Notas", paths["notas"], True)], title=title)
    rgb = None
    if art_ext:
        rgb = pathlib.Path(str(tmp) + "-rgb.pdf")
        cv = rlcanvas.Canvas(str(rgb), pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular")
        for cara, art, mirror in pages:
            cv.scale(MM, MM); cv.translate(ox, oy)
            if mirror:
                b = affinity.scale(G["cut"].buffer(BLEED, join_style=2), xfact=-1, origin=(cx2 / 2, 0))
                cv.setFillColor(HexColor("#F6F5F1")); cv.drawPath(path_from_geom(cv, b), stroke=0, fill=1)
                art(cv, Pal("rgb"), cx2)
            else:
                art(cv, Pal("rgb"))
            cv.showPage()
        cv.save()
    return pathlib.Path(out), rgb, dict(PW=PW, PH=PH, ox=ox, oy=oy, cx2=cx2)


def unprinted_lines(extra):
    return ["Pieza sin impresión: microcorrugado flauta E kraft o blanco (el mismo de la caja). Solo troquel.",
            "Capas: «Troquel-Corte» (rojo, continua) · «Troquel-Doblez» (cian, discontinua) · «Notas» (no imprime). Escala 1:1."] + extra


# ============================== Inserto del mug ==============================
def inserto_mug(out, L=135, W=100, H=120, d_mug=86, leg=45):
    """Plataforma con agujero para el cuerpo del mug, ranura para el asa y cuatro patas que se doblan hacia abajo.
    El mug queda de pie, sujeto por la mitad, sin tocar las paredes."""
    pl, pw = L - 3, W - 3
    plat = sbox(0, 0, pl, pw)
    legs = [sbox(0, -leg, pl, 0), sbox(0, pw, pl, pw + leg), sbox(-leg, 3, 0, pw - 3), sbox(pl, 3, pl + leg, pw - 3)]
    cxh = d_mug / 2 + 11                       # el cuerpo va hacia un lado y el asa hacia el otro
    hole = Point(cxh, pw / 2).buffer(d_mug / 2, 64)
    handle = sbox(cxh + d_mug / 2 - 4, pw / 2 - 8, min(cxh + d_mug / 2 + 30, pl - 4), pw / 2 + 8)
    cut = unary_union([plat] + legs).difference(unary_union([hole, handle]))
    folds = [((0, 0), (pl, 0)), ((0, pw), (pl, pw)), ((0, 3), (0, pw - 3)), ((pl, 3), (pl, pw - 3))]
    G = dict(cut=cut, folds=folds)
    return die_doc(out, G, f"TOCLEX · EMPAQUE 04 MUG · INSERTO PLATAFORMA (para caja {fmt(L/10)}×{fmt(W/10)}×{fmt(H/10)} cm)",
                   unprinted_lines([f"Agujero Ø {d_mug} mm para mug de 11 oz (Ø ~82 mm) + ranura de 16 × 34 mm para el asa. Patas de {leg} mm: "
                                    "se doblan hacia abajo y apoyan en el fondo de la caja. Confirmar Ø con el mug real antes del troquel."]))


# ============================== Inserto de la gorra ==============================
def inserto_gorra(out, L=280, W=210, arch=300, span=150, strip=34):
    """Base con dos ranuras + puente (arco) que sostiene la copa de la gorra por dentro para que no se aplaste."""
    bl, bw = L - 3, W - 3
    base = sbox(0, 0, bl, bw)
    sx = bl * .44
    slots = [sbox(sx - 1.5, bw / 2 - span / 2 - 1.5, sx + 1.5, bw / 2 - span / 2 + strip - 8 + 1.5),
             sbox(sx - 1.5, bw / 2 + span / 2 - strip + 8 - 1.5, sx + 1.5, bw / 2 + span / 2 + 1.5)]
    # las ranuras van en sentido del ancho: se giran 90° al centro de cada una
    slots = [affinity.rotate(s_, 90, origin="centroid") for s_ in slots]
    # puente: tira con pestañas en las puntas, al lado de la base
    ox = bl + 25
    tab = strip - 10
    band = sbox(ox, 0, ox + strip, arch)
    tabs = [sbox(ox + 5, -12, ox + 5 + tab, 0), sbox(ox + 5, arch, ox + 5 + tab, arch + 12)]
    cut = unary_union([base.difference(unary_union(slots)), band] + tabs)
    folds = [((ox + 5, 0), (ox + 5 + tab, 0)), ((ox + 5, arch), (ox + 5 + tab, arch))]
    for k in range(1, 6):        # hendidos suaves para que el arco tome forma redonda
        y = arch * k / 6
        folds.append(((ox, y), (ox + strip, y)))
    G = dict(cut=cut, folds=folds)
    return die_doc(out, G, f"TOCLEX · EMPAQUE 03 GORRA · INSERTO BASE + PUENTE (para caja {fmt(L/10)}×{fmt(W/10)} cm)",
                   unprinted_lines([f"El puente ({strip} × {arch} mm) se curva en arco y sus pestañas entran en las ranuras de la base, separadas {span} mm: "
                                    "queda dentro de la copa y la sostiene. La visera mira hacia el frente de la caja."]))


# ============================== Esquinero del cuadro ==============================
def esquinero(out, grosor_mm=25, a=70):
    """Esquinero tipo bolsillo: el cuadro entra en la esquina y queda separado de las paredes. Se piden 4."""
    g = grosor_mm + 2
    back = Polygon([(0, 0), (a, 0), (0, a)])
    wall1 = sbox(0, -g, a, 0)
    front = Polygon([(0, -g), (a, -g), (0, -g - a)])
    wall2 = sbox(-g, 0, 0, a)
    glue = Polygon([(-g, 4), (-g - 12, 10), (-g - 12, a - 16), (-g, a - 6)])
    cut = unary_union([back, wall1, front, wall2, glue])
    folds = [((0, 0), (a, 0)), ((0, -g), (a, -g)), ((0, 0), (0, a)), ((-g, 4), (-g, a - 6))]
    G = dict(cut=cut, folds=folds)
    return die_doc(out, G, f"TOCLEX · EMPAQUE 05 CUADRO · ESQUINERO (cuadro de {fmt(grosor_mm/10)} cm de grosor) · pedir 4 por caja",
                   unprinted_lines([f"Bolsillo de {a} mm de lado y {g} mm de fondo (grosor del cuadro + 2 mm). La pestaña se pega al triángulo delantero.",
                                    "Medida paramétrica: troqueles.esquinero(grosor_mm=...)."]))
