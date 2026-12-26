"""Piezas comunes a todos los empaques: papel seda (pliego 50 x 70 cm + módulo) y stickers con CutContour."""
import math
from comun import *

# ============================== Papel seda ==============================
MOD = 100.0       # módulo cuadrado de 100 mm: 5 x 7 módulos llenan el pliego de 50 x 70 cm sin cortes raros


def modulo(c, ink, x=0, y=0):
    """Un módulo de 100 x 100 mm, una sola tinta. Ícono arriba-izquierda, HAZLO TUYO abajo-derecha
    y cuartos de cruz en las esquinas: al repetirse forman las cruces de la retícula del kit de redes."""
    iw = 27
    _, ih = svg_size("toclex-icon.svg", w=iw)
    draw_svg(c, "toclex-icon.svg", x + 25 - iw / 2, y + 75 - ih / 2, w=iw, one=ink)
    text(c, "HAZLO TUYO", x + 75, y + 25 - 1.4, SB, 11.5, ink, track=.34, align="center")
    c.saveState(); c.setStrokeColor(ink); c.setLineWidth(.35); c.setLineCap(0)
    a = 3.0
    for cx, cy, sx, sy in ((0, 0, 1, 1), (MOD, 0, -1, 1), (0, MOD, 1, -1), (MOD, MOD, -1, -1)):
        c.line(x + cx, y + cy, x + cx + sx * a, y + cy)
        c.line(x + cx, y + cy, x + cx, y + cy + sy * a)
    # cruz completa en el centro del módulo
    c.line(x + 50 - a, y + 50, x + 50 + a, y + 50); c.line(x + 50, y + 50 - a, x + 50, y + 50 + a)
    c.restoreState()


def papel_seda(path, ink, paper=None, title=""):
    W, H = 500.0, 700.0
    c = rlcanvas.Canvas(str(path), pagesize=(W * MM, H * MM), initialFontName="Inter-Regular")
    c.setTitle(title); c.setAuthor("TOCLEX"); c.setFont(R, 8)
    c.scale(MM, MM)
    if paper is not None:
        c.setFillColor(paper); c.rect(0, 0, W, H, stroke=0, fill=1)
    for i in range(5):
        for j in range(7):
            modulo(c, ink, i * MOD, j * MOD)
    c.showPage(); c.save()
    return path


def modulo_pdf(path, ink, paper=None):
    c = rlcanvas.Canvas(str(path), pagesize=(MOD * MM, MOD * MM), initialFontName="Inter-Regular")
    c.setTitle("TOCLEX - Papel seda - módulo de repetición 100 x 100 mm"); c.setAuthor("TOCLEX"); c.setFont(R, 8)
    c.scale(MM, MM)
    if paper is not None:
        c.setFillColor(paper); c.rect(0, 0, MOD, MOD, stroke=0, fill=1)
    modulo(c, ink)
    c.showPage(); c.save()
    return path


# ============================== Stickers ==============================
def _cut(c, path_fn):
    c.saveState(); c.setStrokeColor(CUT); c.setLineWidth(.25 * PT); c.setStrokeOverprint(True)
    path_fn(); c.restoreState()


def circle_text(c, s, cx, cy, r, font, pt, col, start_deg=90, track=.2, full=False):
    """Texto alrededor de un círculo, en el sentido de las agujas del reloj, empezando arriba al centro.
    full=True reparte el espaciado para que el texto dé la vuelta completa."""
    size = pt * PT
    if full:
        base = pdfmetrics.stringWidth(s, font, size)
        track = (2 * math.pi * r - base) / (len(s) * size)
    total = tw(s, font, pt, track)
    ang = math.radians(start_deg) + total / r / 2
    for ch in s:
        w = pdfmetrics.stringWidth(ch, font, size)
        a = ang - (w / 2) / r
        c.saveState(); c.translate(cx + r * math.cos(a), cy + r * math.sin(a)); c.rotate(math.degrees(a) - 90)
        text(c, ch, 0, 0, font, pt, col, align="center"); c.restoreState()
        ang -= (w + track * size) / r


def st_sello(d, P, cut=True):
    """Sello redondo de 50 mm para cerrar el papel seda."""
    c = d.c; r = 25; cx = cy = r
    c.setFillColor(P.CHF); c.circle(cx, cy, r + 2.5, stroke=0, fill=1)
    c.setStrokeColor(P.LINE_D); c.setLineWidth(.3 * PT); c.circle(cx, cy, 14.6, stroke=1, fill=0)
    circle_text(c, "HAZLO TUYO · MADE WITH INTENTION · ", cx, cy, 16.6, SB, 5.6, P.REV, full=True)
    iw = 14.5
    _, ih = svg_size("toclex-icon-light.svg", w=iw)
    draw_svg(c, "toclex-icon-light.svg", cx - iw / 2, cy - ih / 2 + .4, w=iw, cmap=logo_map(P, True))
    if cut: _cut(c, lambda: c.circle(cx, cy, r, stroke=1, fill=0))


def icon_contour(w=40, off=3.0):
    g = svg_polys("toclex-icon.svg", w)
    g = g.buffer(off, join_style=1).buffer(2.5, join_style=1).buffer(-2.5, join_style=1)
    from shapely.geometry import Polygon
    if g.geom_type != "Polygon":
        g = max(g.geoms, key=lambda q: q.area)
    return Polygon(g.exterior.coords)


def st_icono(d, P, cut=True):
    """El ícono troquelado a su forma, con borde blanco de 3 mm (vinilo blanco)."""
    c = d.c
    g = icon_contour()
    minx, miny, _, _ = g.bounds
    ox, oy = -minx, -miny
    if P.mode == "rgb":
        c.setFillColor(HexColor("#FFFFFF"))
        p = c.beginPath(); pts = list(g.exterior.coords); p.moveTo(pts[0][0] + ox, pts[0][1] + oy)
        for q in pts[1:]: p.lineTo(q[0] + ox, q[1] + oy)
        p.close(); c.drawPath(p, stroke=0, fill=1)
    draw_svg(c, "toclex-icon.svg", ox, oy, w=40, cmap=logo_map(P))
    if cut:
        def f():
            p = c.beginPath(); pts = list(g.exterior.coords); p.moveTo(pts[0][0] + ox, pts[0][1] + oy)
            for q in pts[1:]: p.lineTo(q[0] + ox, q[1] + oy)
            p.close(); c.drawPath(p, stroke=1, fill=0)
        _cut(c, f)


def st_hecho(d, P, cut=True):
    """Rectángulo 70 x 30 mm, esquinas de 4 mm: «Hecho para ti.» con la franja del brand board."""
    c = d.c; W, H, r = 70, 30, 4
    if P.mode == "rgb":
        c.setFillColor(P.PAPER); c.roundRect(-2, -2, W + 4, H + 4, r + 2, stroke=0, fill=1)
    c.saveState()
    p = c.beginPath(); p.roundRect(-2, -2, W + 4, H + 4, r + 2); c.clipPath(p, stroke=0, fill=0)
    stripe(c, W - 9, -2, 11, H + 4, [P.CH, P.GR, P.LI])
    c.restoreState()
    hairlines(c, [], [11], (-2, 0, W - 9, 0), P.LINE)
    w = text(c, "Hecho para ti", 6, 16, DSB, 15, P.CH, track=-.01)
    text(c, ".", 6 + w + .1, 16, DSB, 15, P.LI)
    text(c, "TOCLEX · HAZLO TUYO", 6, 6, SB, 5.4, P.GR, track=.28)
    if cut: _cut(c, lambda: c.roundRect(0, 0, W, H, r, stroke=1, fill=0))


def st_caja(d, P, cut=True):
    """Sello de caja 30 x 80 mm: se pega en el frente cruzando el borde de la tapa (la línea fina marca el doblez)."""
    c = d.c; W, H, r = 30, 80, 3
    c.setFillColor(P.CHF); c.rect(-2.5, -2.5, W + 5, H + 5, stroke=0, fill=1)
    hairlines(c, [], [40], (-2.5, 0, W + 2.5, 0), P.LINE_D)
    iw = 15
    _, ih = svg_size("toclex-icon-light.svg", w=iw)
    draw_svg(c, "toclex-icon-light.svg", W / 2 - iw / 2, 60 - ih / 2, w=iw, cmap=logo_map(P, True))
    text(c, "HAZLO", W / 2, 25, SB, 8, P.REV, track=.34, align="center")
    text(c, "TUYO", W / 2, 20.5, SB, 8, P.REV, track=.34, align="center")
    c.setFillColor(P.LI); c.rect(W / 2 - 4, 14.5, 8, .9, stroke=0, fill=1)
    text(c, "TOCLEX.COM", W / 2, 7, SB, 4.8, P.SOFT, track=.24, align="center")
    if cut: _cut(c, lambda: c.roundRect(0, 0, W, H, r, stroke=1, fill=0))


def st_fragil(d, P, cut=True):
    """Frágil 70 x 30 mm: va en el mug y el cuadro, así la caja sigue siendo la misma para todos."""
    c = d.c; W, H = 70, 30
    c.setFillColor(P.CHF); c.rect(-2.5, -2.5, W + 5, H + 5, stroke=0, fill=1)
    hairlines(c, [17], [], (0, -2.5, 0, H + 2.5), P.LINE_D)
    c.saveState(); c.setStrokeColor(P.LI); c.setLineWidth(.7); c.setLineCap(1); c.setLineJoin(1)
    for dx in (4.2, 9.2):
        c.line(dx + 1.8, 8, dx + 1.8, 21)
        p = c.beginPath(); p.moveTo(dx, 18); p.lineTo(dx + 1.8, 21.2); p.lineTo(dx + 3.6, 18)
        c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    text(c, "FRÁGIL", 22, 16.5, DSB, 15, P.REV, track=.12)
    text(c, "ESTE LADO ARRIBA", 22, 10.2, SB, 5.4, P.SOFT, track=.26)
    text(c, "MANIPULAR CON CUIDADO", 22, 6.6, SB, 5.4, P.SOFT, track=.26)
    if cut: _cut(c, lambda: c.roundRect(0, 0, W, H, 4, stroke=1, fill=0))


STICKERS = {
    "sticker-sello-redondo-50mm": (st_sello, 50, 50, "Sello redondo Ø 50 mm (cierra el papel seda)"),
    "sticker-icono-troquelado": (st_icono, None, None, "Ícono troquelado a su forma, borde blanco de 3 mm"),
    "sticker-hecho-para-ti-70x30": (st_hecho, 70, 30, "Hecho para ti · 70 x 30 mm"),
    "sticker-sello-de-caja-30x80": (st_caja, 30, 80, "Sello de caja · 30 x 80 mm"),
    "sticker-fragil-70x30": (st_fragil, 70, 30, "Frágil · 70 x 30 mm (mug y cuadro)"),
}


def sticker(name, path, P, preview=False):
    fn, w, h, label = STICKERS[name]
    if w is None:
        g = icon_contour(); minx, miny, maxx, maxy = g.bounds
        w, h = maxx - minx, maxy - miny
    d = Doc(path, w, h, bleed=0 if preview else 3, slug=0 if preview else 8, marks=False,
            title=f"TOCLEX - {label}")
    if not preview:
        text(d.c, f"{pathlib.Path(path).name} · {label} · CMYK · troquel: tinta directa «CutContour» (no imprime)",
             -3 - 8 + 1.5, -3 - 8 + 2, R, 5, REG)
    if preview:   # la vista previa se recorta a la forma del troquel
        c = d.c; p = c.beginPath()
        if name.startswith("sticker-sello-redondo"): p.circle(25, 25, 25)
        elif name.startswith("sticker-icono"):
            g = icon_contour(); minx, miny, _, _ = g.bounds; pts = list(g.exterior.coords)
            p.moveTo(pts[0][0] - minx, pts[0][1] - miny)
            for q in pts[1:]: p.lineTo(q[0] - minx, q[1] - miny)
            p.close()
        else: p.roundRect(0, 0, w, h, 4 if w > h else 3)
        c.clipPath(p, stroke=0, fill=0)
    fn(d, P, cut=not preview)
    d.finish_page(label)
    return d.save(), (w, h)
