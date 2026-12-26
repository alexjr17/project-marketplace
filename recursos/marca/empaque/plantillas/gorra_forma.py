"""Cartón de forma de la gorra: va por dentro de la copa delantera y la mantiene armada en el envío.

Geometría (mm, origen abajo a la izquierda; la misma que dibuja la app con el dieline "carton-gorra"):
  ancho L = 230, alto H = 110.
  Borde de abajo: arco que sube al centro con flecha 18 (pasa por (0,0), (115,18), (230,0)).
  Lados verticales hasta y = 30; arriba, media elipse con centro (115, 30) y semiejes 115 x 80 (cumbre en y = 110).
  Doblez vertical al centro (x = 115) desde el borde de abajo hasta la cumbre.
  2 cortes de alivio de 8 mm hacia arriba desde el borde de abajo, en x = 57,5 y x = 172,5.

V1 Económica: cartulina blanca 300 g sin impresión (o el cartón que trae la gorra). Solo previa; el molde lo da la app.
V2 Caja premium: cartulina 300-350 g impresa por la cara visible (Charcoal, logo, regla lima, HAZLO TUYO),
troquel y doblez en capa aparte.
"""
import math, pathlib
from shapely.geometry import Polygon
from comun import *

FW, FH = 230.0, 110.0
CURVE = 18.0
SIDE = 30.0
CUTS_X = (57.5, 172.5)
CUT_L = 8.0
DIELINE = {"style": "carton-gorra", "length": 230, "width": 110, "height": 110, "extra": {"curve": 18}}


def bottom_y(x):
    return CURVE * (1 - ((x - FW / 2) / (FW / 2)) ** 2)


def outline():
    """Contorno de corte, con las 2 ranuras de alivio de 1 x 8 mm como muescas del borde de abajo (igual que la app)."""
    xs = sorted(set([i * FW / 92 for i in range(93)] + [x + d for x in CUTS_X for d in (-.5, .5)]))
    bot = []
    for x in xs:
        if any(abs(x - cx) < .5 - 1e-9 for cx in CUTS_X):
            continue
        bot.append((x, bottom_y(x)))
        for cx in CUTS_X:
            if abs(x - (cx - .5)) < 1e-9:
                top = bottom_y(cx) + CUT_L
                bot += [(cx - .5, top), (cx + .5, top)]
    top = [(FW / 2 + FW / 2 * math.cos(math.radians(t)), SIDE + (FH - SIDE) * math.sin(math.radians(t))) for t in range(0, 181, 2)]
    return bot + [(FW, SIDE)] + top + [(0, SIDE)]


def shape():
    return Polygon(outline()).buffer(0)


def cuts():
    """Ranuras de alivio (ya incluidas en el contorno)."""
    return [((x, bottom_y(x)), (x, bottom_y(x) + CUT_L)) for x in CUTS_X]


def fold():
    return (FW / 2, CURVE), (FW / 2, FH)


def _path(c, pts):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p


def arte(d, P):
    """Cara visible (la que mira hacia adentro de la gorra)."""
    c = d.c
    c.saveState(); c.clipPath(_path(c, list(shape().buffer(3, join_style=2).exterior.coords)), stroke=0, fill=0)
    c.setFillColor(P.CHF); c.rect(-3, -3, FW + 6, FH + 6, stroke=0, fill=1)
    hairlines(c, [26, FW - 26], [SIDE], (-3, -3, FW + 3, FH + 3), P.LINE_D)
    # nada sobre el doblez del centro: logo en la mitad izquierda, HAZLO TUYO en la derecha
    lw, lh = svg_size("toclex-logo-light.svg", w=60)
    draw_svg(c, "toclex-logo-light.svg", 60 - lw / 2, 50, w=60, cmap=logo_map(P, True))
    text(c, "HAZLO TUYO", 170, 60, SB, 9, P.REV, track=.36, align="center")
    c.setFillColor(P.LI); c.rect(164, 54.4, 12, 1.1, stroke=0, fill=1)
    text(c, "MADE WITH INTENTION", 170, 46.6, SB, 6, P.SOFT, track=.3, align="center")
    c.restoreState()


def troquel(c):
    c.saveState(); c.setLineWidth(.25 * PT); c.setStrokeOverprint(True)
    c.setStrokeColor(DIE_CUT)
    c.drawPath(_path(c, outline()), stroke=1, fill=0)
    c.setStrokeColor(DIE_FOLD); c.setDash(3, 2)
    a, b = fold(); c.line(*a, *b)
    c.restoreState()


def pdf(path, P=None, marks=True):
    P = P or Pal("print")
    path = pathlib.Path(path)
    (TMP / "arte").mkdir(exist_ok=True)
    a = Doc(TMP / "arte" / path.name, FW, FH, bleed=3, slug=12, marks=marks,
            title="TOCLEX - Carton de forma de la gorra", info="· CMYK · cartulina 300-350 g · doblez al centro · 2 cortes de alivio")
    arte(a, P); a.finish_page("CARA VISIBLE (hacia adentro de la gorra)")
    a.save()
    if not marks:
        return a.path
    t = Doc(TMP / (path.stem + "-troquel.pdf"), FW, FH, bleed=3, slug=12, marks=False)
    troquel(t.c); t.finish_page(); t.save()
    return compose_layers(path, [("Arte", a.path, True), ("Troquel y doblez (no imprime)", t.path, True)],
                          title="TOCLEX - Cartón de forma de la gorra (23 x 11 cm)", boxes=(15, 12))


# ---------------- Vistas previas ----------------
def flat_png(printed, px=6.0):
    """La pieza plana recortada a su forma (PNG transparente). printed=False: cartulina blanca sin imprimir."""
    from PIL import Image, ImageDraw
    import numpy as np
    W, H = int(FW * px) + 2, int(FH * px) + 2
    if printed:
        import pymupdf
        src = pdf(TMP / "forma-gorra-rgb.pdf", Pal("rgb"), marks=False)
        pg = pymupdf.open(str(src))[0]
        clip = pymupdf.Rect(15 * MM, 15 * MM, (15 + FW) * MM, (15 + FH) * MM)
        p = TMP / "forma-gorra-flat-src.png"; pg.get_pixmap(dpi=round(px * 25.4), clip=clip, alpha=False).save(str(p))
        im = Image.open(p).convert("RGBA").resize((W, H), Image.LANCZOS)
    else:
        rng = np.random.default_rng(4)
        n = rng.normal(0, 1, (H, W)).astype(np.float32)
        im = Image.fromarray(np.uint8(np.stack([np.clip(v + n * 3.5, 0, 255) for v in (246, 245, 240)], -1))).convert("RGBA")
    d = ImageDraw.Draw(im)
    a, b = fold()                                     # doblez marcado (hendido)
    d.line([(a[0] * px, H - a[1] * px), (b[0] * px, H - b[1] * px)], fill=(0, 0, 0, 22) if not printed else (255, 255, 255, 30), width=2)
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.polygon([(x * px, H - y * px) for x, y in outline()], fill=255)
    im.putalpha(m)
    p = TMP / f"forma-gorra-flat-{int(printed)}.png"; im.save(p)
    return p


def prev(out_png, printed):
    """Gorra vista desde abajo (por dentro) con el cartón en la copa delantera, y la pieza plana al lado."""
    import numpy as np
    from previas import page_css
    W, H = 1600, 1000
    flat = flat_png(printed)
    cap = "#C9C4B8" if printed else "#2B292A"          # V2: gorra clara para que se lea el cartón Charcoal
    cap_in = "#B3AD9F" if printed else "#1A1819"
    band = "#A39C8E" if printed else "#3D3B3C"
    visor = "#9A9385" if printed else "#1F1D1E"
    cx, cy, rx, ry = 430, 330, 270, 205
    outer = [(cx + (rx - 20) * math.cos(math.radians(a)), cy + (ry - 18) * math.sin(math.radians(a))) for a in np.linspace(14, 166, 40)]
    inner = [(cx + (rx - 70) * math.cos(math.radians(a)), cy + 40 + (ry - 130) * math.sin(math.radians(a))) for a in np.linspace(166, 14, 40)]
    cres = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in outer + inner) + " Z"
    fill = "#1F1D1E" if printed else "#F4F3EE"
    logo = (BRAND / "toclex-logo-light.svg").as_uri()
    seams = "".join(f'<line x1="{cx}" y1="{cy - 20}" x2="{cx + (rx - 25) * math.cos(math.radians(a)):.0f}" y2="{cy + (ry - 25) * math.sin(math.radians(a)):.0f}" '
                    f'stroke="{band}" stroke-width="3" opacity=".8"/>' for a in (-150, -90, -30, 30, 90, 150))
    svg = f"""<svg width="900" height="1000" style="position:absolute;left:0;top:0">
      <defs><radialGradient id="g" cx="50%" cy="40%" r="62%"><stop offset="0" stop-color="{cap_in}"/><stop offset="1" stop-color="{cap}"/></radialGradient>
      <filter id="s"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-opacity=".28"/></filter></defs>
      <g filter="url(#s)">
        <path d="M{cx - 236} {cy + 115} C {cx - 300} {cy + 300}, {cx - 160} {cy + 400}, {cx} {cy + 405} C {cx + 160} {cy + 400}, {cx + 300} {cy + 300}, {cx + 236} {cy + 115} Z" fill="{visor}"/>
        <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#g)"/>
      </g>
      <path d="M{cx - 236} {cy + 150} C {cx - 290} {cy + 300}, {cx - 160} {cy + 392}, {cx} {cy + 397} C {cx + 160} {cy + 392}, {cx + 290} {cy + 300}, {cx + 236} {cy + 150}" fill="none" stroke="{band}" stroke-width="2" stroke-dasharray="5 5" opacity=".9"/><path d="M{cx - 226} {cy + 156} C {cx - 276} {cy + 296}, {cx - 154} {cy + 379}, {cx} {cy + 384} C {cx + 154} {cy + 379}, {cx + 276} {cy + 296}, {cx + 226} {cy + 156}" fill="none" stroke="{band}" stroke-width="2" stroke-dasharray="5 5" opacity=".9"/><path d="M{cx - 216} {cy + 162} C {cx - 262} {cy + 292}, {cx - 148} {cy + 366}, {cx} {cy + 371} C {cx + 148} {cy + 366}, {cx + 262} {cy + 292}, {cx + 216} {cy + 162}" fill="none" stroke="{band}" stroke-width="2" stroke-dasharray="5 5" opacity=".9"/><path d="M{cx - 206} {cy + 168} C {cx - 248} {cy + 288}, {cx - 142} {cy + 353}, {cx} {cy + 358} C {cx + 142} {cy + 353}, {cx + 248} {cy + 288}, {cx + 206} {cy + 168}" fill="none" stroke="{band}" stroke-width="2" stroke-dasharray="5 5" opacity=".9"/>
      {seams}
      <path d="{cres}" fill="{fill}" stroke="rgba(0,0,0,.22)" stroke-width="1.5"/>
      <line x1="{cx}" y1="{cy + 105}" x2="{cx}" y2="{cy + ry - 18}" stroke="{'#ffffff' if printed else '#000000'}" stroke-opacity=".14" stroke-width="2"/>
      <ellipse cx="{cx}" cy="{cy}" rx="{rx - 9}" ry="{ry - 8}" fill="none" stroke="{band}" stroke-width="18"/>
      {f'<image href="{logo}" x="{cx - 168}" y="{cy + 112}" width="122" height="24"/><text x="{cx + 100}" y="{cy + 126}" text-anchor="middle" font-family="I" font-size="10" letter-spacing="3" fill="#F3F3EE">HAZLO TUYO</text><rect x="{cx + 92}" y="{cy + 137}" width="16" height="2" fill="#ABD04C"/>' if printed else ''}
    </svg>"""
    fw = FW * 3.0
    body = (svg + f'<img src="{flat.as_uri()}" style="position:absolute;left:{1190 - fw / 2:.0f}px;top:300px;width:{fw:.0f}px;'
                  f'filter:drop-shadow(0 14px 14px rgba(0,0,0,.25)) drop-shadow(0 2px 2px rgba(0,0,0,.15));">')
    body += ('<div style="position:absolute;left:150px;top:790px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">LA GORRA POR DENTRO · EL CARTÓN VA EN LA COPA DELANTERA</div>'
             f'<div style="position:absolute;left:{1190 - fw / 2:.0f}px;top:720px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">'
             'PLANO · 23 × 11 CM · DOBLEZ AL CENTRO · 2 CORTES DE ALIVIO</div>')
    sub = ("Cartulina 300–350 g impresa por la cara visible (CMYK) · troquel y doblez en capa aparte · mantiene la copa armada en el envío"
           if printed else "Cartulina blanca 300 g sin impresión, cortada con el molde · si la gorra trae su cartón de forma, se reutiliza")
    body += ('<div style="position:absolute;left:150px;top:880px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">CARTÓN DE FORMA DE LA GORRA</div>'
             f'<div style="position:absolute;left:150px;top:916px;font-family:IR;font-size:19px;color:#747474">{sub}</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"
    chrome_shot(html, out_png, W, H)
    web_png(out_png)
    return out_png


def build():
    out = dict(pdf2=pdf(OUT2 / "cajas/03-gorra/carton-forma-gorra-23x11cm.pdf"))
    out["prev2"] = prev(OUT2 / "previas/carton-forma-gorra.png", True)
    out["prev1"] = prev(OUT1 / "previas/carton-forma-gorra.png", False)
    return out


if __name__ == "__main__":
    print(build())
