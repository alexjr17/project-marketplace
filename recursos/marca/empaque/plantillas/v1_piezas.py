"""VERSIÓN 1 · Económica (EN USO). Lo único que se imprime: una tarjeta de 10 x 15 cm a 2 caras y 3 stickers de troquel estándar.
Todo en CMYK de proceso (sin tintas directas); la única tinta directa es «CutContour», que no se imprime:
es la línea que lee el plotter o la troqueladora para el medio corte.
Bolsas, cajas y papel seda se compran genéricos (ver LEEME)."""
import math, pathlib
from comun import *
import tarjetas, piezas

F1 = OUT1
TW, TH = 100.0, 150.0


# ============================== Tarjeta única 10 x 15 ==============================
def tarjeta_frente(d, P):
    """Frente: bloque Charcoal arriba con el titular; abajo, en el papel, el «Para ___» y el mensaje."""
    c = d.c; d.clip_bleed(); d.flood(P.PAPER)
    m, f = 10, 6
    yb = 80                                   # borde del bloque oscuro
    c.setFillColor(P.CHF); c.rect(-3, yb, TW + 6, TH - yb + 3, stroke=0, fill=1)
    hairlines(c, [f, TW - f], [], (0, yb, 0, TH + 3), P.LINE_D)
    hairlines(c, [f, TW - f], [], (0, -3, 0, yb), P.LINE)
    hairlines(c, [], [TH - 27], (-3, 0, TW + 3, 0), P.LINE_D)
    draw_svg(c, "toclex-icon-light.svg", m, TH - 22.6, w=15, cmap=logo_map(P, True))
    text(c, "MADE WITH", TW - m, TH - 13.4, SB, 5.8, P.SOFT, track=.3, align="right")
    text(c, "INTENTION", TW - m, TH - 16.7, SB, 5.8, P.SOFT, track=.3, align="right")
    pt, lead = 27, 9.9
    y0 = yb + 9
    lines = ["Gracias", "por hacerlo", "tuyo"]
    for i, s_ in enumerate(lines):
        w = text(c, s_, m - .5, y0 + (2 - i) * lead, DSB, pt, P.REV, track=-.015)
    text(c, ".", m - .5 + w + .1, y0, DSB, pt, P.LI)
    c.setFillColor(P.LI); c.rect(m, y0 + 3 * lead - 1.2, 10, 1, stroke=0, fill=1)
    # franja del brand board en la celda derecha de la zona clara
    stripe(c, TW - f, 22, f + 3, yb - 22, [P.CH, P.GR, P.LI])
    # Para (a mano)
    yp = yb - 17
    w = text(c, "Para", m, yp, SB, 10.5, P.CH)
    c.setStrokeColor(P.GR); c.setLineWidth(.35 * PT); c.line(m + w + 3, yp - .6, TW - m - 2, yp - .6)
    y = yp - 13
    msg = ("Preparamos tu pedido con intención y con cuidado, y nos alegra que por fin esté contigo. "
           "Ahora te toca a ti: úsalo, vívelo, hazlo tuyo.")
    for ln in wrap(msg, R, 9.4, TW - m - f - 6):
        text(c, ln, m, y, R, 9.4, P.CH); y -= 5.1
    hairlines(c, [], [22], (-3, 0, TW + 3, 0), P.LINE)
    draw_svg(c, "toclex-icon.svg", m, 10.6, w=6.5, cmap=logo_map(P))
    text(c, "Equipo TOCLEX", m + 9, 11.8, SB, 8, P.CH)
    text(c, "TOCLEX.COM", TW - m - 2, 11.8, SB, 5.6, P.GR, track=.22, align="right")


def tarjeta_reverso(d, P):
    """Reverso: cuidados de la prenda (DTF) + redes + QR."""
    c = d.c; d.clip_bleed(); d.flood(P.PAPER)
    m, f = 10, 6
    hairlines(c, [f, TW - f], [TH - 27, 52], (-3, -3, TW + 3, TH + 3), P.LINE)
    text(c, "CUIDA TU PRENDA", m, TH - 14.5, SB, 7, P.CH, track=.26)
    text(c, "Estampado DTF: así dura más.", m, TH - 19.6, R, 7, P.GR)
    draw_svg(c, "toclex-icon.svg", TW - m - 8, TH - 20.6, w=8, cmap=logo_map(P))
    colw = (TW - 2 * m) / 4
    for i, (fn, cap) in enumerate(tarjetas.PICTS):
        cx = m + colw * (i + .5)
        fn(c, cx - 6, 102, P.CH)
        text(c, cap[0], cx, 95.4, SB, 5.9, P.CH, align="center")
        text(c, cap[1], cx, 92.4, R, 5.9, P.GR, align="center")
    tips = ["Espera 24 horas antes del primer lavado.", "Sin blanqueador. Seca a la sombra.",
            "¿Hay que planchar? Al revés y en baja."]
    y = 80
    for t in tips:
        c.setFillColor(P.LI); c.rect(m, y + .9, 2.2, .45, stroke=0, fill=1)
        text(c, t, m + 4.2, y, R, 7.4, P.CH); y -= 5.2
    qs = 22
    qx, qy = TW - m - qs, 16
    tarjetas.draw_qr(c, tarjetas.WEB_QR, qx, qy, qs, P.CH)
    text(c, "TOCLEX.COM", qx + qs / 2, 10.4, SB, 5.6, P.GR, track=.22, align="center")
    text(c, "MUÉSTRANOS CÓMO", m, 42.2, SB, 6, P.GR, track=.24)
    text(c, "LO LLEVAS", m, 38.9, SB, 6, P.GR, track=.24)
    text(c, "Escanea el código:", m, 31.2, R, 9, P.CH)
    text(c, "redes y WhatsApp", m - .3, 24.2, DSB, 14, P.CH, track=-.01)
    c.setFillColor(P.LI); c.rect(m, 19.4, 10, 1, stroke=0, fill=1)
    wi = tarjetas.social_icons(c, m, 9.8, 4.2, P.CH)
    text(c, "toclex.com/redes", m + wi + 2.6, 11, R, 7.4, P.GR)


def tarjeta(path, P, marks=True, bleed=3, slug=10):
    d = Doc(path, TW, TH, bleed=bleed, slug=slug, marks=marks, title="TOCLEX - Tarjeta 10 x 15 cm (gracias + cuidados)",
            info="· CMYK · cartulina 300-350 g")
    tarjeta_frente(d, P); d.finish_page("FRENTE")
    tarjeta_reverso(d, P); d.finish_page("REVERSO")
    return d.save()


# ============================== Stickers (troquel estándar) ==============================
def st_logo(d, P, cut=True):
    """Logo grande 100 x 100 mm, esquinas de 8 mm, para la bolsa de mensajería. La portada de redes en cuadrado."""
    c = d.c; W = H = 100.0
    c.setFillColor(P.CHF); c.rect(-3, -3, W + 6, H + 6, stroke=0, fill=1)
    hairlines(c, [12, 86], [24, 76], (-3, -3, W + 3, H + 3), P.LINE_D)
    stripe(c, 86, 24, 17, 52, [None, P.GR, P.LI])
    lw_, lh_ = svg_size("toclex-logo-light.svg", w=56)
    draw_svg(c, "toclex-logo-light.svg", 49 - lw_ / 2, 52 - lh_ / 2 + 2, w=56, cmap=logo_map(P, True))
    c.setFillColor(P.LI); c.rect(49 - 5, 52 - lh_ / 2 - 3.4, 10, .9, stroke=0, fill=1)
    text(c, "HAZLO TUYO", 49, 33, SB, 7.5, P.REV, track=.34, align="center")
    text(c, "MADE WITH INTENTION", 15, 81, SB, 5.6, P.SOFT, track=.28)
    text(c, "TOCLEX.COM/REDES", 15, 16, SB, 5.6, P.SOFT, track=.28)
    if cut: piezas._cut(c, lambda: c.roundRect(0, 0, W, H, 8, stroke=1, fill=0))


STICKERS = {
    "sticker-sello-redondo-50mm": (piezas.st_sello, 50, 50, "Sello redondo Ø 50 mm (papel seda y caja)", "circle"),
    "sticker-logo-100x100": (st_logo, 100, 100, "Logo 100 x 100 mm, esquinas de 8 mm (bolsa)", 8),
    "sticker-fragil-70x30": (piezas.st_fragil, 70, 30, "Frágil 70 x 30 mm, esquinas de 4 mm (mug y cuadro)", 4),
}


def shape_path(c, kind, w, h, grow=0):
    p = c.beginPath()
    if kind == "circle": p.circle(w / 2, h / 2, w / 2 + grow)
    else: p.roundRect(-grow, -grow, w + 2 * grow, h + 2 * grow, kind + grow)
    return p


def sticker(name, path, P, preview=False):
    fn, w, h, label, kind = STICKERS[name]
    d = Doc(path, w, h, bleed=0 if preview else 3, slug=0 if preview else 8, marks=False, title=f"TOCLEX - {label}")
    if not preview:
        text(d.c, f"{pathlib.Path(path).name} · {label} · CMYK · corte: tinta directa «CutContour» (no imprime)", -9.5, -9, R, 5, REG)
    else:
        d.c.clipPath(shape_path(d.c, kind, w, h), stroke=0, fill=0)
    fn(d, P, cut=not preview)
    d.finish_page(label)
    return d.save()


class _Slot:
    """Doc falso para dibujar una pieza dentro de un pliego impuesto."""
    def __init__(self, c, w, h, bleed=3):
        self.c, self.w, self.h, self.bleed = c, w, h, bleed

    def clip_bleed(self):
        b = self.bleed; p = self.c.beginPath(); p.rect(-b, -b, self.w + 2 * b, self.h + 2 * b)
        self.c.clipPath(p, stroke=0, fill=0)

    def flood(self, col):
        if col is None: return
        b = self.bleed; self.c.setFillColor(col); self.c.rect(-b, -b, self.w + 2 * b, self.h + 2 * b, stroke=0, fill=1)


SHEETS = {"carta": (215.9, 279.4), "tabloide": (279.4, 431.8), "sra3": (320.0, 450.0)}


def _sheet_label(c, txt, SW, SH):
    text(c, txt, 8, 4, R, 5.5, REG)


def _crop_marks(c, x, y, w, h, gap=3, ln=5):
    c.saveState(); c.setStrokeColor(REG); c.setLineWidth(.25 * PT)
    for xx in (x, x + w):
        c.line(xx, y - gap, xx, y - gap - ln); c.line(xx, y + h + gap, xx, y + h + gap + ln)
    for yy in (y, y + h):
        c.line(x - gap, yy, x - gap - ln, yy); c.line(x + w + gap, yy, x + w + gap + ln, yy)
    c.restoreState()


def impose_tarjeta(path, sheet, P):
    """Tarjetas en pliego, frente y reverso, con marcas de corte. Cada tarjeta con su sangrado de 3 mm y 6 mm entre tarjetas.
    Reverso preparado para imprimir a doble cara volteando por el borde LARGO."""
    SW, SH = SHEETS[sheet]
    best = None
    for rot in (False, True):
        cw, ch = (TH, TW) if rot else (TW, TH)
        for gap in (6.0, 0.0):
            nx = int((SW - 2 * 8 + gap) // (cw + gap)); ny = int((SH - 2 * 8 + gap) // (ch + gap))
            # sin separación (corte compartido) solo si con separación caben menos
            n = nx * ny
            if best is None or n > best[0] or (n == best[0] and gap > best[3]):
                best = (n, nx, ny, gap, rot, cw, ch)
    n, nx, ny, gap, rot, cw, ch = best
    bw, bh = nx * cw + (nx - 1) * gap, ny * ch + (ny - 1) * gap
    x0, y0 = (SW - bw) / 2, (SH - bh) / 2
    c = rlcanvas.Canvas(str(path), pagesize=(SW * MM, SH * MM), initialFontName="Inter-Regular")
    c.setTitle(f"TOCLEX - Tarjeta 10 x 15 cm impuesta en pliego {sheet} ({n} por hoja)"); c.setAuthor("TOCLEX")
    for side, fn in (("FRENTE", tarjeta_frente), ("REVERSO", tarjeta_reverso)):
        c.scale(MM, MM)
        for i in range(nx):
            for j in range(ny):
                ii = i if side == "FRENTE" else nx - 1 - i          # reverso en espejo (volteo por el borde largo)
                x, y = x0 + ii * (cw + gap), y0 + j * (ch + gap)
                c.saveState()
                if rot:
                    ang = 90 if side == "FRENTE" else -90
                    if ang == 90: c.translate(x + cw, y); c.rotate(90)
                    else: c.translate(x, y + ch); c.rotate(-90)
                else:
                    c.translate(x, y)
                s = _Slot(c, TW, TH, bleed=3 if gap else 0)
                if not gap:
                    p = c.beginPath(); p.rect(0, 0, TW, TH); c.clipPath(p, stroke=0, fill=0)
                fn(s, P)
                c.restoreState()
        # marcas de corte en el borde del bloque
        xs = sorted({x0 + i * (cw + gap) for i in range(nx)} | {x0 + i * (cw + gap) + cw for i in range(nx)})
        ys = sorted({y0 + j * (ch + gap) for j in range(ny)} | {y0 + j * (ch + gap) + ch for j in range(ny)})
        c.saveState(); c.setStrokeColor(REG); c.setLineWidth(.25 * PT)
        for xx in xs:
            c.line(xx, y0 - 3 - (3 if gap else 0), xx, max(y0 - 9 - 3, 1)); c.line(xx, y0 + bh + 3 + (3 if gap else 0), xx, min(y0 + bh + 12, SH - 1))
        for yy in ys:
            c.line(x0 - 3 - (3 if gap else 0), yy, max(x0 - 12, 1), yy); c.line(x0 + bw + 3 + (3 if gap else 0), yy, min(x0 + bw + 12, SW - 1), yy)
        c.restoreState()
        _sheet_label(c, f"TOCLEX · tarjeta 10 x 15 cm · pliego {sheet} {fmt(SW)} x {fmt(SH)} mm · {n} por hoja · {side} · "
                        f"doble cara volteando por el borde largo · CMYK", SW, SH)
        c.showPage()
    c.save()
    return path, n


L_, S_, F_ = "sticker-logo-100x100", "sticker-sello-redondo-50mm", "sticker-fragil-70x30"
# Cada hoja: páginas; cada página: filas; cada fila: columnas; cada columna: stickers apilados.
STICKER_SHEETS = {
    "carta": ("carta", [("mixta", [[[L_], [S_, S_]], [[S_], [S_], [S_]], [[F_], [F_]]])]),
    "sra3": ("sra3", [("logos", [[[L_], [L_]]] * 4),
                      ("sellos y frágil", [[[S_]] * 5] * 6 + [[[F_]] * 3] * 2)]),
}


def impose_stickers(path, sheet, P):
    """Hoja de stickers con medio corte. Carta: hoja mixta. SRA3: hoja de logos + hoja de sellos y «Frágil».
    Marcas de registro en las esquinas para el plotter (la imprenta las cambia por las de su máquina si hace falta)."""
    fmt_, pages = STICKER_SHEETS[sheet]
    SW, SH = SHEETS[fmt_]
    m, g = 13.0, 6.0
    c = rlcanvas.Canvas(str(path), pagesize=(SW * MM, SH * MM), initialFontName="Inter-Regular")
    c.setTitle(f"TOCLEX - Hoja de stickers {sheet} (medio corte)"); c.setAuthor("TOCLEX")
    totals = []
    for name_pg, rows in pages:
        c.scale(MM, MM)
        y = SH - m
        count = {}
        for row in rows:
            x, rh = m, 0
            for col in row:
                cw = max(STICKERS[n][1] for n in col)
                yy = y
                for n in col:
                    fn, w, h, _, kind = STICKERS[n]
                    px, py = x, yy - h
                    assert px + w <= SW - m + .01 and py >= m - .01, (sheet, n, px, py)
                    c.saveState(); c.translate(px, py)
                    c.clipPath(shape_path(c, kind, w, h, grow=3), stroke=0, fill=0)
                    fn(_Slot(c, w, h), P, cut=False)
                    c.restoreState()
                    c.saveState(); c.translate(px, py)
                    c.setStrokeColor(CUT); c.setLineWidth(.25 * PT); c.setStrokeOverprint(True)
                    c.drawPath(shape_path(c, kind, w, h), stroke=1, fill=0)
                    c.restoreState()
                    count[n] = count.get(n, 0) + 1
                    yy -= h + g
                rh = max(rh, y - yy - g)
                x += cw + g
            y -= rh + g
        c.setFillColor(REG)
        for (rx, ry) in ((4, SH - 9), (SW - 9, SH - 9), (4, 4), (SW - 9, 4)):
            c.rect(rx, ry, 5, 5, stroke=0, fill=1)
        txt = " · ".join(f"{v} × {k.replace('sticker-', '')}" for k, v in count.items())
        text(c, f"TOCLEX · stickers {sheet} ({name_pg}) {fmt(SW)} x {fmt(SH)} mm · medio corte por «CutContour» · {txt}", 12, 5.5, R, 5.5, REG)
        c.showPage()
        totals.append((name_pg, count))
    c.save()
    return path, totals
