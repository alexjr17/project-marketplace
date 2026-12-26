"""Etiquetas de producto TOCLEX · versión 1 Económica. Sección aparte del empaque (recursos/marca/etiquetas).

1. Etiqueta de cuello estampada (DTF, sin tela): 70 x 50 mm, logo + TALLA + cuidado corto. Dos tintas:
   clara (para prenda oscura) y oscura (para prenda blanca). PNG transparente a 300 ppp por talla y un PDF
   transparente con las 12 montadas a tamaño real (va tal cual a la lámina DTF; rótulos en la capa Notas, apagada).
2. Etiqueta colgante (hang tag) 50 x 90 mm, cartulina 300-350 g, 2 caras CMYK, esquinas r 3 mm, perforación Ø 5 mm.
   PDF con sangrado de 3 mm, troquel en capa aparte y marcas; y el mismo montado en SRA3.
3. Sticker de base del mug, Ø 40 mm, vinilo, con CutContour.
4. Contraetiqueta del cuadro, sticker 60 x 60 mm (esquinas r 4), con CutContour.
"""
import pathlib
from comun import *
import tarjetas, piezas
import v1_piezas as v1

ETQ = OUT.parent / "etiquetas"
ETQ1 = ETQ / "v1-economica"
TALLAS = ["XS", "S", "M", "L", "XL", "XXL"]
NW, NH = 70.0, 50.0             # etiqueta de cuello
HW, HH = 50.0, 90.0             # etiqueta colgante
HOLE_Y, HOLE_R = HH - 7.5, 2.5  # centro de la perforación Ø 5 mm
CUIDADO_CUELLO = ("Lavar al revés en frío", "No planchar el estampado")


# ============================== 1. Etiqueta de cuello (DTF) ==============================
def tintas(clara):
    """Tinta clara = Off-White (prenda oscura); tinta oscura = Charcoal (prenda blanca). El lima es el acento en ambas."""
    return dict(ink=HexColor("#F3F3EE") if clara else HexColor("#1F1D1E"), li=HexColor("#ABD04C"),
                logo="toclex-logo-light.svg" if clara else "toclex-logo.svg")


def cuello(c, talla, clara):
    """Etiqueta de cuello con origen en la esquina inferior izquierda (70 x 50). Sin fondo: solo tinta.
    Trazos de 0,35 mm o más y textos de 6 pt o más, para que el DTF los transfiera limpios."""
    t = tintas(clara); ink, li = t["ink"], t["li"]
    m = 5.0
    draw_svg(c, t["logo"], m, 31.5, w=33, cmap={"#F3F3EE": ink, "#1F1D1E": ink, "#ABD04C": li})
    c.setFillColor(ink); c.rect(43.5, 27.5, .35, 17.5, stroke=0, fill=1)            # división vertical
    text(c, "TALLA", NW - m, 41.2, SB, 6, ink, track=.3, align="right")
    pt = 31 if len(talla) < 3 else 26
    text(c, talla, NW - m + .3, 29.2, DSB, pt, ink, track=-.02, align="right")
    c.setFillColor(ink); c.rect(m, 22.3, NW - 2 * m, .35, stroke=0, fill=1)        # regla con el tramo lima
    c.setFillColor(li); c.rect(m, 21.95, 10, 1.05, stroke=0, fill=1)
    text(c, CUIDADO_CUELLO[0] + "  ·  " + CUIDADO_CUELLO[1], m, 14.2, M, 6.6, ink)
    text(c, "HAZLO TUYO", m, 6.2, SB, 6, ink, track=.3)
    text(c, "TOCLEX.COM", NW - m, 6.2, SB, 6, ink, track=.3, align="right")


def cuello_pdf(path, talla, clara):
    from reportlab.pdfgen import canvas as rlc
    c = rlc.Canvas(str(path), pagesize=(NW * MM, NH * MM), initialFontName="Inter-Regular")
    c.setTitle(f"TOCLEX - Etiqueta de cuello DTF talla {talla} tinta {'clara' if clara else 'oscura'}"); c.setAuthor("TOCLEX")
    c.scale(MM, MM); cuello(c, talla, clara); c.showPage(); c.save()
    return path


def cuello_png(path, talla, clara, dpi=300):
    import pymupdf
    pdf = cuello_pdf(TMP / f"cuello-{talla}-{int(clara)}.pdf", talla, clara)
    pix = pymupdf.open(str(pdf))[0].get_pixmap(dpi=dpi, alpha=True)
    pix.set_dpi(dpi, dpi)
    pix.save(str(path))
    return path


def cuello_lamina(path):
    """PDF para DTF: fondo transparente, 6 tallas en tinta clara + 6 en tinta oscura a tamaño real.
    Capa «Arte DTF» (lo único que se imprime) y capa «Notas (no imprimir)», apagada, con los rótulos fuera del arte."""
    from reportlab.pdfgen import canvas as rlc
    mx, top, gx, gy = 15.0, 30.0, 25.0, 13.0
    PW = 2 * mx + 2 * NW + gx
    PH = top + 6 * NH + 5 * gy + 15.0
    pos = lambda col, i: (mx + col * (NW + gx), PH - top - NH - i * (NH + gy))
    art, notes = TMP / "cuello-arte.pdf", TMP / "cuello-notas.pdf"
    ca = rlc.Canvas(str(art), pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular"); ca.scale(MM, MM)
    cn = rlc.Canvas(str(notes), pagesize=(PW * MM, PH * MM), initialFontName="Inter-Regular"); cn.scale(MM, MM)
    nc = HexColor("#E0457B")
    x0, _ = pos(0, 0)
    # fondo de referencia detrás de la columna clara (solo en Notas: la tinta clara no se ve sobre blanco)
    cn.setFillColor(HexColor("#2A2829")); cn.rect(x0 - 6, pos(0, 5)[1] - 6, NW + 12, 6 * NH + 5 * gy + 15, stroke=0, fill=1)
    for col, clara in ((0, True), (1, False)):
        for i, t in enumerate(TALLAS):
            x, y = pos(col, i)
            ca.saveState(); ca.translate(x, y); cuello(ca, t, clara); ca.restoreState()
            cn.saveState(); cn.setStrokeColor(nc); cn.setLineWidth(.25 * PT); cn.setDash(1.2, 1.2)
            cn.rect(x, y, NW, NH, stroke=1, fill=0); cn.restoreState()
            text(cn, f"TALLA {t}  ·  tinta {'clara (prenda oscura)' if clara else 'oscura (prenda blanca)'}  ·  70 × 50 mm",
                 x, y + NH + 2.4, SB, 5.6, nc)
    text(cn, "TOCLEX · Etiqueta de cuello estampada (DTF, sin tela) · tamaño real 70 × 50 mm · fondo transparente", mx, PH - 10, SB, 7.5, nc)
    text(cn, "La capa Notas no se imprime. Va por dentro en la nuca, centrada, con el borde de arriba a 2 cm de la costura del cuello.",
         mx, PH - 15, R, 6.5, nc)
    text(cn, "El archivo va derecho: el RIP de DTF hace el espejo. Se plancha con los mismos parámetros del estampado.", mx, PH - 19.5, R, 6.5, nc)
    ca.showPage(); ca.save(); cn.showPage(); cn.save()
    return compose_layers(path, [("Arte DTF", art, True), ("Notas (no imprimir)", notes, False)],
                          title="TOCLEX - Etiquetas de cuello DTF (6 tallas x 2 tintas)")


# ============================== 2. Etiqueta colgante 50 x 90 ==============================
def colgante_frente(d, P):
    """Frente: la portada de redes en vertical. Charcoal, retícula de líneas finas, logo, HAZLO TUYO y la franja."""
    c = d.c; d.clip_bleed(); d.flood(P.CHF)
    f = 5.0
    hairlines(c, [f, HW - f], [HH - 17, 23], (-3, -3, HW + 3, HH + 3), P.LINE_D)
    stripe(c, HW - f, 23, f + 3, HH - 17 - 23, [None, P.GR, P.LI])
    lw, lh = svg_size("toclex-logo-light.svg", w=32)
    cx = HW / 2 - 1
    draw_svg(c, "toclex-logo-light.svg", cx - lw / 2, 47, w=32, cmap=logo_map(P, True))
    c.setFillColor(P.LI); c.rect(cx - 5, 43, 10, .9, stroke=0, fill=1)
    text(c, "HAZLO TUYO", cx, 35.4, SB, 7, P.REV, track=.34, align="center")
    text(c, "MADE WITH", 9, 14.2, SB, 5.8, P.SOFT, track=.3)
    text(c, "INTENTION", 9, 10.6, SB, 5.8, P.SOFT, track=.3)
    draw_svg(c, "toclex-icon-light.svg", HW - 9 - 7, 9.6, w=7, cmap=logo_map(P, True))


def colgante_reverso(d, P):
    """Reverso: Talla y Diseño para escribir a mano, cuidados cortos y el QR a toclex.com."""
    c = d.c; d.clip_bleed(); d.flood(P.PAPER)
    f, m = 5.0, 8.0
    hairlines(c, [f, HW - f], [HH - 17, 24], (-3, -3, HW + 3, HH + 3), P.LINE)
    for y, lab in ((63.5, "TALLA"), (54.5, "DISEÑO")):
        w = text(c, lab, m, y, SB, 6, P.CH, track=.28)
        c.setStrokeColor(P.GR); c.setLineWidth(.35 * PT); c.line(m + w + 2.5, y - .5, HW - m, y - .5)
    text(c, "CUIDADOS", m, 44.6, SB, 5.8, P.GR, track=.28)
    for i, s in enumerate(["Lava al revés, en frío.", "Sin secadora.", "No planches el estampado."]):
        y = 39.6 - i * 4.4
        c.setFillColor(P.LI); c.rect(m, y + .85, 2, .45, stroke=0, fill=1)
        text(c, s, m + 3.6, y, R, 6.6, P.CH)
    qs = 14.0
    qx, qy = HW - 7 - qs, 5.5
    tarjetas.draw_qr(c, tarjetas.WEB_QR, qx, qy, qs, P.CH)
    text(c, "ESCANEA", m, 16.6, SB, 5.2, P.GR, track=.2)
    tarjetas.social_icons(c, m, 10.2, 3.4, P.CH, gap=1.6)
    text(c, "toclex.com/redes", m, 5.8, R, 5.4, P.GR)


def colgante_troquel(c, x=0, y=0):
    c.saveState(); c.setStrokeColor(DIE_CUT); c.setLineWidth(.25 * PT); c.setStrokeOverprint(True)
    c.roundRect(x, y, HW, HH, 3, stroke=1, fill=0)
    c.circle(x + HW / 2, y + HOLE_Y, HOLE_R, stroke=1, fill=0)
    c.restoreState()


def colgante(path, P, marks=True, bleed=3, slug=10):
    """PDF de imprenta: 2 páginas (frente, reverso), capa «Arte» + capa «Troquel» (tinta directa Troquel-Corte)."""
    path = pathlib.Path(path)
    a = Doc(TMP / (path.stem + "-arte.pdf"), HW, HH, bleed=bleed, slug=slug, marks=marks,
            title="TOCLEX - Etiqueta colgante 5 x 9 cm", info="· CMYK · cartulina 300-350 g · perforación Ø 5 mm")
    colgante_frente(a, P); a.finish_page("FRENTE")
    colgante_reverso(a, P); a.finish_page("REVERSO")
    a.save()
    if not marks:
        return a.path
    t = Doc(TMP / (path.stem + "-troquel.pdf"), HW, HH, bleed=bleed, slug=slug, marks=False)
    for _ in range(2):
        colgante_troquel(t.c); t.finish_page()
    t.save()
    return compose_layers(path, [("Arte", a.path, True), ("Troquel (no imprime)", t.path, True)],
                          title="TOCLEX - Etiqueta colgante 5 x 9 cm", boxes=(bleed + slug, slug))


def colgante_sra3(path, P):
    """Etiqueta colgante montada en SRA3 (320 x 450): frente y reverso con volteo por el borde largo, troquel en capa aparte."""
    from reportlab.pdfgen import canvas as rlc
    SW, SH = v1.SHEETS["sra3"]
    gap, mg = 6.0, 12.0
    nx = int((SW - 2 * mg + gap) // (HW + gap)); ny = int((SH - 2 * mg + gap) // (HH + gap))
    bw, bh = nx * HW + (nx - 1) * gap, ny * HH + (ny - 1) * gap
    x0, y0 = (SW - bw) / 2, (SH - bh) / 2
    n = nx * ny
    art, die = TMP / "colg-sra3-arte.pdf", TMP / "colg-sra3-troquel.pdf"
    ca = rlc.Canvas(str(art), pagesize=(SW * MM, SH * MM), initialFontName="Inter-Regular")
    cd = rlc.Canvas(str(die), pagesize=(SW * MM, SH * MM), initialFontName="Inter-Regular")
    ca.setTitle("TOCLEX - Etiqueta colgante SRA3")
    for side, fn in (("FRENTE", colgante_frente), ("REVERSO", colgante_reverso)):
        ca.scale(MM, MM); cd.scale(MM, MM)
        for i in range(nx):
            for j in range(ny):
                ii = i if side == "FRENTE" else nx - 1 - i       # reverso en espejo (volteo por el borde largo)
                x, y = x0 + ii * (HW + gap), y0 + j * (HH + gap)
                ca.saveState(); ca.translate(x, y); fn(v1._Slot(ca, HW, HH), P); ca.restoreState()
                colgante_troquel(cd, x, y)
        xs = sorted({x0 + i * (HW + gap) + k for i in range(nx) for k in (0, HW)})
        ys = sorted({y0 + j * (HH + gap) + k for j in range(ny) for k in (0, HH)})
        ca.saveState(); ca.setStrokeColor(REG); ca.setLineWidth(.25 * PT)
        for xx in xs:
            ca.line(xx, y0 - 5, xx, y0 - 10); ca.line(xx, y0 + bh + 5, xx, y0 + bh + 10)
        for yy in ys:
            ca.line(x0 - 5, yy, x0 - 10, yy); ca.line(x0 + bw + 5, yy, x0 + bw + 10, yy)
        ca.restoreState()
        text(ca, f"TOCLEX · etiqueta colgante 5 x 9 cm · SRA3 320 x 450 mm · {n} por hoja · {side} · doble cara volteando por el borde largo "
                 f"· CMYK · troquel en capa aparte", 8, 3.2, R, 5.5, REG)
        ca.showPage(); cd.showPage()
    ca.save(); cd.save()
    return compose_layers(path, [("Arte", art, True), ("Troquel (no imprime)", die, True)],
                          title=f"TOCLEX - Etiqueta colgante 5 x 9 cm en SRA3 ({n} por hoja)"), n


# ============================== 3 y 4. Stickers de producto ==============================
def st_mug(d, P, cut=True):
    """Base del mug Ø 40 mm: logo al centro y el cuidado alrededor."""
    c = d.c; r = 20.0; cx = cy = r
    c.setFillColor(P.CHF); c.circle(cx, cy, r + 2.5, stroke=0, fill=1)
    c.setStrokeColor(P.LINE_D); c.setLineWidth(.3 * PT); c.circle(cx, cy, 13.2, stroke=1, fill=0)
    piezas.circle_text(c, "LAVAR A MANO PARA CUIDAR EL DISEÑO · HAZLO TUYO · ", cx, cy, 15.2, SB, 5.2, P.REV, full=True)
    lw, lh = svg_size("toclex-logo-light.svg", w=19)
    draw_svg(c, "toclex-logo-light.svg", cx - lw / 2, cy - lh / 2 + 1.1, w=19, cmap=logo_map(P, True))
    c.setFillColor(P.LI); c.rect(cx - 3.5, cy - lh / 2 - 1.7, 7, .7, stroke=0, fill=1)
    if cut: piezas._cut(c, lambda: c.circle(cx, cy, r, stroke=1, fill=0))


def st_cuadro(d, P, cut=True):
    """Contraetiqueta del cuadro 60 x 60 mm, esquinas r 4: logo, Hazlo tuyo, cuidado y QR."""
    c = d.c; W = H = 60.0
    if P.PAPER is not None:
        c.setFillColor(P.PAPER); c.rect(-3, -3, W + 6, H + 6, stroke=0, fill=1)
    f, m = 5.0, 8.0
    hairlines(c, [f, W - f], [H - 14, 21], (-3, -3, W + 3, H + 3), P.LINE)
    draw_svg(c, "toclex-logo.svg", m, H - 10.6, w=27, cmap=logo_map(P))
    c.setFillColor(P.LI); c.rect(m, 39.6, 10, .9, stroke=0, fill=1)
    w = text(c, "Hazlo tuyo", m - .3, 31.4, DSB, 15, P.CH, track=-.015)
    text(c, ".", m - .3 + w + .1, 31.4, DSB, 15, P.LI)
    c.setFillColor(P.LI); c.rect(m, 25.75, 2, .45, stroke=0, fill=1)
    text(c, "Evita el sol directo.", m + 3.6, 24.9, M, 7, P.CH)
    qs = 13.0
    qx, qy = W - m - qs, 4.0
    tarjetas.draw_qr(c, tarjetas.WEB_QR, qx, qy, qs, P.CH)
    text(c, "ESCANEA", m, 15.2, SB, 5.6, P.GR, track=.24)
    tarjetas.social_icons(c, m, 8.8, 3.6, P.CH, gap=1.8)
    text(c, "toclex.com/redes", m, 4.4, R, 5.6, P.GR)
    if cut: piezas._cut(c, lambda: c.roundRect(0, 0, W, H, 4, stroke=1, fill=0))


v1.STICKERS["sticker-base-mug-40mm"] = (st_mug, 40, 40, "Base del mug Ø 40 mm (vinilo)", "circle")
v1.STICKERS["contraetiqueta-cuadro-60x60"] = (st_cuadro, 60, 60, "Contraetiqueta del cuadro 60 x 60 mm, esquinas de 4 mm (vinilo)", 4)

FILES = dict(
    cuello="cuello/etiqueta-cuello-dtf-70x50-6-tallas-2-tintas.pdf",
    colgante="colgante/etiqueta-colgante-5x9cm.pdf",
    colgante_sra3="colgante/etiqueta-colgante-5x9cm-impuesta-sra3.pdf",
    mug="stickers/sticker-base-mug-40mm.pdf",
    cuadro="stickers/contraetiqueta-cuadro-60x60.pdf",
)


def build(dest=ETQ1):
    P = Pal("print")
    dest = pathlib.Path(dest)
    for sub in ("cuello/png-300ppp", "colgante", "stickers"):
        (dest / sub).mkdir(parents=True, exist_ok=True)
    for clara in (True, False):
        for t in TALLAS:
            cuello_png(dest / "cuello/png-300ppp" / f"etiqueta-cuello-talla-{t}-tinta-{'clara' if clara else 'oscura'}.png", t, clara)
    cuello_lamina(dest / FILES["cuello"])
    colgante(dest / FILES["colgante"], P)
    _, n = colgante_sra3(dest / FILES["colgante_sra3"], P)
    v1.sticker("sticker-base-mug-40mm", dest / FILES["mug"], P)
    v1.sticker("contraetiqueta-cuadro-60x60", dest / FILES["cuadro"], P)
    print("colgante SRA3:", n, "por hoja")
    return {k: dest / v for k, v in FILES.items()}


if __name__ == "__main__":
    print(build())
