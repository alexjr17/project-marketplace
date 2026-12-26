"""Vistas previas de las etiquetas de producto (versión 1): etiqueta de cuello estampada dentro de la nuca,
etiqueta colgante con su cordón, sticker en la base del mug, contraetiqueta en la espalda del cuadro y la hoja general.
Todo local (PIL + Chrome headless), mismo lienzo 1600 x 1000 y misma escala que las previas del empaque."""
import pathlib, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import pymupdf
from comun import *
import etiquetas as E
import v1_piezas as v1
from previas import page_css, BG
from previas_v1 import kraft, sticker_png

PREV = E.ETQ1 / "previas"
SC = 6.2                     # px por mm (la misma escala de la previa de stickers del empaque)
SHADOW = "filter:drop-shadow(0 14px 14px rgba(0,0,0,.28)) drop-shadow(0 2px 2px rgba(0,0,0,.18));"


def _html(W, H, body):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"


def _caption(x, y, title, sub):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">{title}</div>'
            f'<div style="position:absolute;left:{x}px;top:{y + 36}px;font-family:IR;font-size:19px;color:#747474">{sub}</div>')


# ---------------- 1. Cuello ----------------
def jersey(w, h, base, seed=1, amp=10):
    """Tejido de punto: columnas finas verticales + ruido suave."""
    rng = np.random.default_rng(seed)
    x = np.arange(w)
    col = (np.sin(x * 2 * np.pi / 3.2) * .5 + .5)[None, :].repeat(h, 0)
    n = rng.normal(0, 1, (h // 3 + 1, w // 3 + 1)).astype(np.float32)
    n = np.asarray(Image.fromarray(np.uint8(np.clip(128 + n * 40, 0, 255))).resize((w, h), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.5)),
                   dtype=np.float32) / 255 - .5
    v = col * .35 + n * .9
    arr = np.stack([np.clip(cb + (v - .2) * amp, 0, 255) for cb in base], -1)
    return Image.fromarray(np.uint8(arr))


def nuca(talla, clara, W=700, H=760, px=6.0):
    """La espalda de la prenda por dentro, con el cuello acanalado arriba y la etiqueta estampada a 2 cm de la costura."""
    base = (44, 42, 43) if clara else (238, 238, 235)
    img = jersey(W, H, base, seed=3 if clara else 5, amp=14 if clara else 9).convert("RGBA")
    d = ImageDraw.Draw(img)
    # dentro de la prenda (delantero, en sombra) por encima del escote
    sag = 40
    cy0 = int(22 * px)
    rb = 18 * px                    # alto del cuello acanalado
    tp = 9 * px                     # cinta de refuerzo

    def arc_y(x, off=0):
        t = (x - W / 2) / (W / 2)
        return cy0 + off + sag * (1 - t * t)
    shade = tuple(int(v * (.62 if clara else .86)) for v in base)
    poly = [(0, 0), (W, 0)] + [(x, arc_y(x, -rb)) for x in range(W, -1, -10)]
    d.polygon(poly, fill=shade + (255,))
    # cuello acanalado (rib): banda de 1,8 cm con costillas verticales
    rib = tuple(int(v * (.9 if clara else .97)) for v in base)
    band = [(x, arc_y(x, -rb)) for x in range(0, W + 1, 10)] + [(x, arc_y(x)) for x in range(W, -1, -10)]
    d.polygon(band, fill=rib + (255,))
    for x in range(0, W, 6):
        d.line([(x, arc_y(x, -rb)), (x, arc_y(x))], fill=tuple(int(v * (.8 if clara else .92)) for v in base) + (255,), width=2)
    # cinta de refuerzo del cuello (1 cm) y la costura
    tape = [(x, arc_y(x)) for x in range(0, W + 1, 10)] + [(x, arc_y(x, tp)) for x in range(W, -1, -10)]
    d.polygon(tape, fill=tuple(int(v * (.93 if clara else .95)) for v in base) + (255,))
    for off in (3, tp - 3):
        pts = [(x, arc_y(x, off)) for x in range(0, W + 1, 4)]
        for i in range(0, len(pts) - 1, 2):
            d.line([pts[i], pts[i + 1]], fill=tuple(int(v * (.7 if clara else .82)) for v in base) + (255,), width=1)
    # costuras de los hombros
    for x0, x1 in ((40, -30), (W - 40, W + 30)):
        d.line([(x0, arc_y(x0)), (x1, H * .55)], fill=tuple(int(v * (.75 if clara else .88)) for v in base) + (255,), width=2)
    # etiqueta: borde de arriba a 2 cm de la costura del cuello
    lab = Image.open(E.ETQ1 / "cuello/png-300ppp" / f"etiqueta-cuello-talla-{talla}-tinta-{'clara' if clara else 'oscura'}.png").convert("RGBA")
    lw = int(E.NW * px); lab = lab.resize((lw, int(lab.height * lw / lab.width)), Image.LANCZOS)
    # la tinta se asienta en el tejido: sigue la textura y pierde un poco de filo
    tex = jersey(lab.width, lab.height, (128, 128, 128), seed=9, amp=40).convert("L")
    a = np.asarray(lab.split()[3], dtype=np.float32) * (.88 + (np.asarray(tex, dtype=np.float32) - 128) / 900)
    lab.putalpha(Image.fromarray(np.uint8(np.clip(a, 0, 255))))
    lab = lab.filter(ImageFilter.GaussianBlur(.45))
    top = int(arc_y(W / 2, 0) + 20 * px)
    img.alpha_composite(lab, (int(W / 2 - lw / 2), top))
    # luz suave: viñeta
    vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse([-W * .3, -H * .2, W * 1.3, H * 1.25], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(ImageChops.invert(vig).point(lambda v: int(v * .35)))
    img.alpha_composite(dark)
    p = TMP / f"nuca-{talla}-{int(clara)}.png"; img.save(p)
    return p


def cuello_prev(out_png):
    W, H = 1600, 1000
    a, b = nuca("M", True), nuca("L", False)
    s_ = "box-shadow:0 30px 50px -20px rgba(0,0,0,.35),0 4px 10px rgba(0,0,0,.12);border-radius:6px;"
    body = (f'<img src="{a.as_uri()}" style="position:absolute;left:90px;top:60px;width:690px;{s_}">'
            f'<img src="{b.as_uri()}" style="position:absolute;left:820px;top:60px;width:690px;{s_}">'
            '<div style="position:absolute;left:90px;top:832px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">PRENDA OSCURA · TINTA CLARA</div>'
            '<div style="position:absolute;left:820px;top:832px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">PRENDA BLANCA · TINTA OSCURA</div>')
    body += _caption(90, 880, "ETIQUETA DE CUELLO ESTAMPADA · DTF, SIN TELA",
                     "70 × 50 mm · tallas XS a XXL · va en la misma lámina DTF del diseño, a 2 cm de la costura del cuello")
    return chrome_shot(_html(W, H, body), out_png, W, H)


# ---------------- 2. Colgante ----------------
def colgante_pngs(px=8):
    pdf = E.colgante(TMP / "colg-prev.pdf", Pal("rgb"), marks=False, bleed=0, slug=0)
    out = []
    for i in range(2):
        pix = pymupdf.open(str(pdf))[i].get_pixmap(dpi=round(px * 25.4), alpha=False)
        p = TMP / f"colg-prev-{i}.png"; pix.save(str(p))
        im = Image.open(p).convert("RGBA")
        k = im.width / E.HW
        m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
        d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=3 * k, fill=255)
        cx, cy, r = E.HW / 2 * k, (E.HH - E.HOLE_Y) * k, E.HOLE_R * k
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
        im.putalpha(m); im.save(p); out.append(p)
    return out


def colgante_prev(out_png):
    W, H = 1600, 1000
    f, b = colgante_pngs()
    k = 6.6                          # px por mm
    tw_, th_ = E.HW * k, E.HH * k
    hy = (E.HH - E.HOLE_Y) * k
    cord = 150
    body = ""
    for p, x, y, r in ((f, 400, 205, -5), (b, 900, 225, 4)):
        cx = tw_ / 2
        svg = (f'<svg width="{tw_:.0f}" height="{th_ + cord:.0f}" style="position:absolute;left:0;top:0;overflow:visible">'
               f'<path d="M{cx - 4} {cord + hy} C {cx - 26} {cord + hy - 60}, {cx - 10} {cord * .35}, {cx} {cord * .12}" stroke="#1F1D1E" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
               f'<path d="M{cx + 4} {cord + hy} C {cx + 26} {cord + hy - 60}, {cx + 10} {cord * .35}, {cx} {cord * .12}" stroke="#1F1D1E" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
               f'<circle cx="{cx}" cy="{cord * .12}" r="4.5" fill="#1F1D1E"/>'
               f'<path d="M{cx} {cord * .12} C {cx + 8} {-cord * .2}, {cx - 12} {-cord * .45}, {cx + 6} {-cord * .8}" stroke="#1F1D1E" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>')
        body += (f'<div style="position:absolute;left:{x}px;top:{y - cord}px;width:{tw_:.0f}px;height:{th_ + cord:.0f}px;transform:rotate({r}deg);transform-origin:50% 0">'
                 f'<img src="{p.as_uri()}" style="position:absolute;left:0;top:{cord}px;width:{tw_:.0f}px;{SHADOW}">{svg}</div>')
    body += _caption(150, 880, "ETIQUETA COLGANTE · 5 × 9 CM · 2 CARAS",
                     "Cartulina 300–350 g, CMYK digital, esquinas redondeadas y perforación Ø 5 mm · con cordón o pin plástico genérico")
    return chrome_shot(_html(W, H, body), out_png, W, H)


# ---------------- 3. Mug ----------------
def base_mug(px, d_mm=82):
    """La base de un mug blanco boca arriba: esmalte blanco y el aro sin esmaltar donde apoya."""
    s = int(d_mm * px) + 40
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c, R = s / 2, d_mm * px / 2
    d.ellipse([c - R, c - R, c + R, c + R], fill=(246, 246, 243, 255))
    r1, r2 = R * .93, R * .84
    d.ellipse([c - r1, c - r1, c + r1, c + r1], fill=(222, 214, 200, 255))      # aro sin esmaltar
    d.ellipse([c - r2, c - r2, c + r2, c + r2], fill=(240, 240, 236, 255))
    hl = Image.new("L", (s, s), 0); ImageDraw.Draw(hl).ellipse([c - R * .9, c - R * .95, c + R * .2, c - R * .1], fill=90)
    hl = hl.filter(ImageFilter.GaussianBlur(30))
    w = Image.new("RGBA", (s, s), (255, 255, 255, 0)); w.putalpha(hl)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse([c - R, c - R, c + R, c + R], fill=255)
    w.putalpha(ImageChops.multiply(hl, m))
    im.alpha_composite(w)
    p = TMP / "base-mug.png"; im.save(p)
    return p, s


def mug_prev(out_png):
    W, H = 1600, 1000
    st = sticker_png("sticker-base-mug-40mm")
    base, s = base_mug(SC)
    body = (f'<img src="{base.as_uri()}" style="position:absolute;left:{330 - s / 2:.0f}px;top:{430 - s / 2:.0f}px;width:{s}px;'
            f'filter:drop-shadow(0 22px 26px rgba(0,0,0,.25)) drop-shadow(0 3px 4px rgba(0,0,0,.15));">'
            f'<img src="{st.as_uri()}" style="position:absolute;left:{330 - 20 * SC:.0f}px;top:{430 - 20 * SC:.0f}px;width:{40 * SC:.0f}px;transform:rotate(-8deg);'
            f'filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.3));">'
            f'<img src="{st.as_uri()}" style="position:absolute;left:830px;top:150px;width:{40 * SC * 2:.0f}px;transform:rotate(4deg);{SHADOW}">'
            '<div style="position:absolute;left:830px;top:680px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">AMPLIADO × 2</div>'
            '<div style="position:absolute;left:150px;top:720px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">EN LA BASE DEL MUG · TAMAÑO REAL A ESCALA</div>')
    body += _caption(150, 880, "STICKER DE BASE DEL MUG · Ø 4 CM",
                     "Vinilo blanco, CMYK digital, corte redondo estándar · «Lavar a mano para cuidar el diseño»")
    return chrome_shot(_html(W, H, body), out_png, W, H)


# ---------------- 4. Cuadro ----------------
def espalda_cuadro(px, w_mm=300, h_mm=400):
    """Espalda de un cuadro de 30 x 40 cm: marco negro, fondo de MDF y alambre para colgar."""
    W, H = int(w_mm * px), int(h_mm * px)
    im = Image.new("RGBA", (W, H), (30, 29, 30, 255))
    fb = int(18 * px)
    mdf = kraft(W - 2 * fb, H - 2 * fb, seed=8, base=(170, 140, 104)).convert("RGBA")
    im.alpha_composite(mdf, (fb, fb))
    d = ImageDraw.Draw(im)
    for (x, y) in ((fb + 6, fb + 6), (W - fb - 18, fb + 6), (fb + 6, H - fb - 18), (W - fb - 18, H - fb - 18)):
        d.rectangle([x, y, x + 12, y + 12], fill=(120, 120, 118, 255))            # grapas del fondo
    y = int(H * .26)
    for x in (int(W * .18), int(W * .82)):
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(150, 150, 148, 255), outline=(90, 90, 88, 255))
    d.line([(int(W * .18), y), (W // 2, int(H * .2)), (int(W * .82), y)], fill=(160, 160, 158, 255), width=2)
    p = TMP / "espalda-cuadro.png"; im.save(p)
    return p, W, H


def cuadro_prev(out_png):
    W, H = 1600, 1000
    px = 2.05
    st = sticker_png("contraetiqueta-cuadro-60x60")
    back, bw, bh = espalda_cuadro(px)
    x0, y0 = 180, 50
    sx, sy = x0 + bw - int(18 * px) - 60 * px - 14 * px, y0 + bh - int(18 * px) - 60 * px - 14 * px
    body = (f'<img src="{back.as_uri()}" style="position:absolute;left:{x0}px;top:{y0}px;width:{bw}px;'
            f'filter:drop-shadow(0 26px 30px rgba(0,0,0,.28)) drop-shadow(0 3px 4px rgba(0,0,0,.18));">'
            f'<img src="{st.as_uri()}" style="position:absolute;left:{sx:.0f}px;top:{sy:.0f}px;width:{60 * px:.0f}px;filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.3));">'
            f'<img src="{st.as_uri()}" style="position:absolute;left:930px;top:200px;width:{60 * SC * 1.3:.0f}px;transform:rotate(3deg);{SHADOW}">'
            '<div style="position:absolute;left:930px;top:720px;font-family:I;font-size:15px;letter-spacing:.28em;color:#747474">AMPLIADO × 1,3</div>')
    body += _caption(930, 860, "CONTRAETIQUETA DEL CUADRO · 6 × 6 CM",
                     "Vinilo blanco, CMYK digital · atrás, en la esquina · QR a redes y WhatsApp")
    return chrome_shot(_html(W, H, body), out_png, W, H)


# ---------------- Hoja general ----------------
def sheet(outs, out_jpg):
    W = 2400
    logo = (BRAND / "toclex-logo.svg").as_uri()
    u = lambda k: pathlib.Path(outs[k]).as_uri()
    line = "background:#C9C9C2"
    cw = 1110; ch = int(cw * 1000 / 1600)
    y1 = 300; y2 = y1 + 60 + ch + 60
    Hh = y2 + 60 + ch + 110
    body = f"""
    <div style="position:absolute;left:0;right:0;top:250px;height:2px;{line}"></div>
    <div style="position:absolute;left:0;right:0;top:{y2}px;height:2px;{line}"></div>
    <div style="position:absolute;left:60px;top:0;bottom:0;width:2px;{line}"></div>
    <div style="position:absolute;right:60px;top:0;bottom:0;width:2px;{line}"></div>
    <img src="{logo}" style="position:absolute;left:80px;top:84px;height:84px;">
    <div style="position:absolute;right:300px;top:84px;text-align:right;font-family:I;color:#1F1D1E">
      <div style="font-size:22px;letter-spacing:.3em;color:#747474">ETIQUETAS DE PRODUCTO</div>
      <div style="margin-top:14px;font-size:30px;letter-spacing:.3em">VERSIÓN 1 · ECONÓMICA</div>
      <div style="margin-top:14px;display:inline-block;background:#ABD04C;color:#1F1D1E;font-size:18px;letter-spacing:.3em;padding:8px 14px 8px 18px">EN USO</div></div>
    <div style="position:absolute;right:62px;top:0;width:200px;height:250px;display:flex;flex-direction:column">
      <i style="flex:1;background:#1F1D1E"></i><i style="flex:1;background:#747474"></i><i style="flex:1;background:#ABD04C"></i></div>
    <div style="position:absolute;left:80px;top:272px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">PRENDAS · CUELLO ESTAMPADO EN DTF Y ETIQUETA COLGANTE (TAMBIÉN GORRA Y TOTE)</div>
    <img src="{u('cuello')}" style="position:absolute;left:80px;top:{y1 + 20}px;width:{cw}px;height:{ch}px;">
    <img src="{u('colgante')}" style="position:absolute;left:{80 + cw + 20}px;top:{y1 + 20}px;width:{cw}px;height:{ch}px;">
    <div style="position:absolute;left:80px;top:{y2 + 22}px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">MUG Y CUADRO · STICKERS DE VINILO</div>
    <img src="{u('mug')}" style="position:absolute;left:80px;top:{y2 + 60}px;width:{cw}px;height:{ch}px;">
    <img src="{u('cuadro')}" style="position:absolute;left:{80 + cw + 20}px;top:{y2 + 60}px;width:{cw}px;height:{ch}px;">
    """
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, Hh, '#F3F3EE')}html,body{{background:#F3F3EE}}</style></head><body>{body}</body></html>"
    png = TMP / "kit-etiquetas-v1.png"
    chrome_shot(html, png, W, Hh)
    Image.open(png).convert("RGB").save(out_jpg, quality=90, subsampling=0)
    return out_jpg


def build_all():
    PREV.mkdir(parents=True, exist_ok=True)
    outs = dict(cuello=cuello_prev(PREV / "etiqueta-cuello.png"),
                colgante=colgante_prev(PREV / "etiqueta-colgante.png"),
                mug=mug_prev(PREV / "sticker-base-mug.png"),
                cuadro=cuadro_prev(PREV / "contraetiqueta-cuadro.png"))
    hoja = sheet(outs, PREV / "kit-etiquetas-v1.jpg")
    shutil.copy(hoja, SCRATCH / "kit-etiquetas.jpg")
    for f in PREV.glob("*.*"):
        web_png(f)
    print("\n".join(str(v) for v in outs.values()), hoja)
    return outs


if __name__ == "__main__":
    build_all()
