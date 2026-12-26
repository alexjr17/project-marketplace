"""Tarjeta de agradecimiento (10 x 15 cm) y tarjeta de cuidados (9 x 5,5 cm). Vector, sin imágenes."""
from comun import *

WEB = "https://toclex.com"
WEB_QR = "https://toclex.com/redes"   # página de la tienda con las redes configuradas y el WhatsApp


def draw_qr(c, data, x, y, size, col):
    """QR en vector (módulos como rectángulos). Sin zona de silencio: el diseño deja 4 módulos libres alrededor."""
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m); s = size / n
    c.setFillColor(col)
    for r, row in enumerate(m):
        start = None
        for k in range(n + 1):
            on = k < n and row[k]
            if on and start is None: start = k
            if not on and start is not None:
                c.rect(x + start * s, y + size - (r + 1) * s - .004, (k - start) * s, s + .008, stroke=0, fill=1)
                start = None
    return n


def social_icons(c, x, y, s, col, gap=None):
    """Íconos de Instagram, Facebook y WhatsApp en trazo simple, monocromo, de s mm de alto. Devuelve el ancho.
    Son las redes que muestra toclex.com/redes; no se imprime el número ni el enlace."""
    gap = s * .5 if gap is None else gap
    lw = max(s * .085, .22)
    c.saveState(); c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(lw); c.setLineCap(1); c.setLineJoin(1)
    h = lw / 2
    # Instagram: cuadrado redondeado, lente y punto
    c.roundRect(x + h, y + h, s - lw, s - lw, s * .27, stroke=1, fill=0)
    c.circle(x + s / 2, y + s / 2, s * .21, stroke=1, fill=0)
    c.circle(x + s * .75, y + s * .75, s * .055, stroke=0, fill=1)
    # Facebook: círculo con la f
    x2 = x + s + gap; cx, cy = x2 + s / 2, y + s / 2
    c.circle(cx, cy, s / 2 - h, stroke=1, fill=0)
    p = c.beginPath(); p.moveTo(cx + s * .03, y + s * .12); p.lineTo(cx + s * .03, cy + s * .1)
    p.curveTo(cx + s * .03, cy + s * .27, cx + s * .1, cy + s * .3, cx + s * .2, cy + s * .3)
    c.drawPath(p, stroke=1, fill=0)
    c.line(cx - s * .13, cy - s * .02, cx + s * .17, cy - s * .02)
    # WhatsApp: globo de diálogo con la cola abajo a la izquierda y el auricular
    x3 = x2 + s + gap; cx, cy = x3 + s * .53, y + s * .53
    import math
    r = s * .43
    a0, a1 = math.radians(212), math.radians(244)
    p = c.beginPath()
    p.moveTo(cx + r * math.cos(a1), cy + r * math.sin(a1))
    p.arc(cx - r, cy - r, cx + r, cy + r, startAng=244, extent=328)
    p.lineTo(x3 + s * .05, y + s * .05)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.setLineWidth(lw * 1.5)
    p = c.beginPath(); p.moveTo(cx - s * .15, cy + s * .14)
    p.curveTo(cx - s * .17, cy - s * .02, cx - s * .02, cy - s * .17, cx + s * .14, cy - s * .15)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    return 3 * s + 2 * gap


# ---------------- Tarjeta de agradecimiento ----------------
GW, GH = 100.0, 150.0


def gracias_frente(d, P):
    c = d.c; d.clip_bleed(); d.flood(P.CHF)
    m, f = 10, 6            # margen del texto y línea del marco (retícula del kit de redes)
    box = (-3, -3, GW + 3, GH + 3)
    hairlines(c, [f, GW - f], [GH - 28, 19], box, P.LINE_D)
    iw, ih = svg_size("toclex-icon-light.svg", w=16)
    draw_svg(c, "toclex-icon-light.svg", m, GH - 23 + .2, w=16, cmap=logo_map(P, True))
    text(c, "MADE WITH", GW - m, GH - 13.2, SB, 6, P.SOFT, track=.3, align="right")
    text(c, "INTENTION", GW - m, GH - 16.6, SB, 6, P.SOFT, track=.3, align="right")
    # titular: tres líneas, el punto en lima
    pt, lead = 36, 13.0
    y0 = 28.5
    lines = ["Gracias", "por hacerlo", "tuyo"]
    for i, s_ in enumerate(lines):
        y = y0 + (len(lines) - 1 - i) * lead
        w = text(c, s_, m - .7, y, DSB, pt, P.REV, track=-.015)
    text(c, ".", m - .7 + w + .1, y0, DSB, pt, P.LI)
    c.setFillColor(P.LI); c.rect(m, y0 + 3 * lead + 2, 12, 1.2, stroke=0, fill=1)
    text(c, "HAZLO TUYO", m, 10.4, SB, 6, P.SOFT, track=.24)
    text(c, "TOCLEX.COM/REDES", GW - m, 10.4, SB, 6, P.SOFT, track=.24, align="right")


def gracias_reverso(d, P):
    c = d.c; d.clip_bleed(); d.flood(P.PAPER)
    m, f = 10, 6
    box = (-3, -3, GW + 3, GH + 3)
    hairlines(c, [f, GW - f], [GH - 36, 52], box, P.LINE)
    stripe(c, GW - f, 52, f + 3, GH - 36 - 52, [P.CH, P.GR, P.LI])
    # Para: (espacio para escribir a mano)
    yb = GH - 25
    w = text(c, "Para", m, yb, SB, 10, P.CH)
    c.setStrokeColor(P.GR); c.setLineWidth(.35 * PT)
    c.line(m + w + 3, yb - .6, GW - m, yb - .6)
    # mensaje
    y = GH - 46
    paras = ["Gracias por elegirnos. Preparamos tu pedido con intención y con cuidado, y nos alegra que por fin esté contigo.",
             "Ahora te toca a ti: úsalo, vívelo, hazlo tuyo."]
    for p_ in paras:
        for ln in wrap(p_, R, 9.6, GW - m - f - 4):
            text(c, ln, m, y, R, 9.6, P.CH); y -= 5.1
        y -= 2.4
    y -= 1.5
    draw_svg(c, "toclex-icon.svg", m, y - .4, w=7, cmap=logo_map(P))
    text(c, "Equipo TOCLEX", m + 9.5, y + 1.2, SB, 8.5, P.CH)
    # invitación + QR
    qs = 22
    qx, qy = GW - m - qs, 16
    draw_qr(c, WEB_QR, qx, qy, qs, P.CH)
    text(c, "TOCLEX.COM", qx + qs / 2, 10.4, SB, 5.6, P.GR, track=.22, align="center")
    text(c, "MUÉSTRANOS CÓMO", m, 42.2, SB, 6, P.GR, track=.24)
    text(c, "LO LLEVAS", m, 38.9, SB, 6, P.GR, track=.24)
    text(c, "Escanea el código:", m, 31.2, R, 9, P.CH)
    text(c, "redes y WhatsApp", m - .3, 24.2, DSB, 14, P.CH, track=-.01)
    c.setFillColor(P.LI); c.rect(m, 19.4, 10, 1, stroke=0, fill=1)
    wi = social_icons(c, m, 9.8, 4.2, P.CH)
    text(c, "toclex.com/redes", m + wi + 2.6, 11, R, 7.4, P.GR)


def tarjeta_gracias(path, P, marks=True, bleed=3, slug=10):
    d = Doc(path, GW, GH, bleed=bleed, slug=slug, marks=marks, title="TOCLEX - Tarjeta de agradecimiento 10 x 15 cm",
            info="· CMYK · cartulina 350 g sin estucar, blanco natural")
    gracias_frente(d, P); d.finish_page("FRENTE")
    gracias_reverso(d, P); d.finish_page("REVERSO")
    return d.save()


# ---------------- Tarjeta de cuidados (9 x 5,5 cm) ----------------
CW, CHH = 90.0, 55.0


def _lw(c, col, w=.5):
    c.setStrokeColor(col); c.setLineWidth(w); c.setLineCap(1); c.setLineJoin(1)


def pict_camiseta_reves(c, x, y, col):
    """Camiseta con flecha de giro: lavar al revés. Caja 12 x 10 mm, origen abajo-izquierda."""
    _lw(c, col)
    p = c.beginPath()
    pts = [(4, 10), (0, 8), (1.4, 5.4), (3, 6.1), (3, 0), (9, 0), (9, 6.1), (10.6, 5.4), (12, 8), (8, 10)]
    p.moveTo(x + pts[0][0], y + pts[0][1])
    for px, py in pts[1:]: p.lineTo(x + px, y + py)
    p.curveTo(x + 7.4, y + 8.3, x + 4.6, y + 8.3, x + 4, y + 10)
    c.drawPath(p, stroke=1, fill=0)
    # flecha circular
    cx, cy, r = x + 6, y + 3.4, 1.7
    a = c.beginPath(); a.arc(cx - r, cy - r, cx + r, cy + r, startAng=110, extent=280)
    c.drawPath(a, stroke=1, fill=0)
    import math
    ex, ey = cx + r * math.cos(math.radians(30)), cy + r * math.sin(math.radians(30))
    c.line(ex, ey, ex - .2, ey + 1.1); c.line(ex, ey, ex - 1.1, ey + .25)


def pict_agua_fria(c, x, y, col):
    _lw(c, col)
    p = c.beginPath(); p.moveTo(x, y + 8.2); p.lineTo(x + 1.6, y); p.lineTo(x + 10.4, y); p.lineTo(x + 12, y + 8.2)
    c.drawPath(p, stroke=1, fill=0)
    w = c.beginPath(); w.moveTo(x + .5, y + 6)
    for k in range(4):
        x0 = x + .5 + k * 2.75
        w.curveTo(x0 + .7, y + 7, x0 + 1.4, y + 7, x0 + 1.37, y + 6)
        w.curveTo(x0 + 1.4 + .7, y + 5, x0 + 2.75 - .1, y + 5, x0 + 2.75, y + 6)
    c.drawPath(w, stroke=1, fill=0)
    text(c, "30°", x + 6.2, y + 1.6, SB, 7, col, align="center")


def pict_sin_secadora(c, x, y, col):
    _lw(c, col)
    c.rect(x + 1.5, y, 9, 9, stroke=1, fill=0)
    c.circle(x + 6, y + 4.5, 3.1, stroke=1, fill=0)
    c.line(x + .5, y - 1, x + 11.5, y + 10); c.line(x + .5, y + 10, x + 11.5, y - 1)


def pict_no_planchar(c, x, y, col):
    _lw(c, col)
    p = c.beginPath()
    p.moveTo(x + .3, y + 1); p.lineTo(x + 11.7, y + 1)
    p.curveTo(x + 11.4, y + 4.6, x + 9.2, y + 6.6, x + 6.2, y + 6.6)
    p.lineTo(x + 2.4, y + 6.6); p.lineTo(x + 2.4, y + 6.6)
    p.curveTo(x + 1.2, y + 5, x + .5, y + 3, x + .3, y + 1)
    c.drawPath(p, stroke=1, fill=0)
    h = c.beginPath(); h.moveTo(x + 3.2, y + 6.6); h.lineTo(x + 3.2, y + 8.6); h.lineTo(x + 8.8, y + 8.6)
    c.drawPath(h, stroke=1, fill=0)
    c.line(x + .8, y - 1, x + 11.2, y + 10); c.line(x + .8, y + 10, x + 11.2, y - 1)


PICTS = [(pict_camiseta_reves, ["Lava", "al revés"]), (pict_agua_fria, ["Agua fría", "ciclo suave"]),
         (pict_sin_secadora, ["Sin secadora", "o en baja"]), (pict_no_planchar, ["No planches", "el estampado"])]


def cuidados_frente(d, P):
    c = d.c; d.clip_bleed(); d.flood(P.PAPER)
    m = 7
    box = (-3, -3, CW + 3, CHH + 3)
    hairlines(c, [], [CHH - 17.5], box, P.LINE)
    colw = (CW - 2 * m) / 4
    hairlines(c, [m + colw * k for k in (1, 2, 3)], [], (0, 6, 0, CHH - 21), P.LINE)
    text(c, "CUIDA TU PRENDA", m, CHH - m - 2.2, SB, 7.2, P.CH, track=.24)
    text(c, "Estampado DTF: así dura más.", m, CHH - m - 6.9, R, 6.6, P.GR)
    iw, ih = svg_size("toclex-icon.svg", w=8)
    draw_svg(c, "toclex-icon.svg", CW - m - iw, CHH - m - ih + .2, w=8, cmap=logo_map(P))
    for i, (fn, cap) in enumerate(PICTS):
        cx = m + colw * (i + .5)
        fn(c, cx - 6, 20.5, P.CH)
        text(c, cap[0], cx, 13.6, SB, 6.1, P.CH, align="center")
        text(c, cap[1], cx, 10.6, R, 6.1, P.GR, align="center")


def cuidados_reverso(d, P):
    c = d.c; d.clip_bleed(); d.flood(P.CHF)
    m = 7
    box = (-3, -3, CW + 3, CHH + 3)
    hairlines(c, [CW - 9], [17], box, P.LINE_D)
    stripe(c, CW - 9, -3, 12, CHH + 6, [P.REV, P.GR, P.LI])
    text(c, "Para que dure", m, CHH - m - 3, DSB, 10, P.REV)
    tips = ["Espera 24 horas antes del primer lavado.", "Sin blanqueador.", "Seca a la sombra.",
            "¿Hay que planchar? Al revés y en baja."]
    y = CHH - m - 9.8
    for t in tips:
        c.setFillColor(P.LI); c.rect(m, y + .9, 2.2, .45, stroke=0, fill=1)
        text(c, t, m + 4, y, R, 6.6, P.REV); y -= 3.95
    draw_svg(c, "toclex-logo-light.svg", m, 7.2, w=24, cmap=logo_map(P, True))
    text(c, "TOCLEX.COM", CW - 9 - 4, 8, SB, 5.4, P.SOFT, track=.22, align="right")


def tarjeta_cuidados(path, P, marks=True, bleed=3, slug=10):
    d = Doc(path, CW, CHH, bleed=bleed, slug=slug, marks=marks, title="TOCLEX - Tarjeta de cuidados 9 x 5,5 cm",
            info="· CMYK · cartulina 350 g")
    cuidados_frente(d, P); d.finish_page("FRENTE")
    cuidados_reverso(d, P); d.finish_page("REVERSO")
    return d.save()
