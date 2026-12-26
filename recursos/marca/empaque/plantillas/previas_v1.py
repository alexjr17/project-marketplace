"""Vistas previas de la VERSIÓN 1 · Económica: bolsa de mensajería con el sticker, cajas kraft genéricas con el sello,
papel seda blanco cerrado con el sello, la tarjeta y los stickers. Todo local (PIL + Chrome headless)."""
import pathlib, shutil, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import pymupdf
from comun import *
import v1_piezas as v1
from previas import page_css, box_html, save_tex, raster_pages, BG

PREV = OUT1 / "previas"


def sticker_png(name, dpi=254):
    pr = v1.sticker(name, TMP / f"{name}-v1prev.pdf", Pal("rgb"), preview=True)
    p = TMP / f"{name}-v1prev.png"
    pymupdf.open(pr)[0].get_pixmap(dpi=dpi, alpha=True).save(str(p))
    return p


def kraft(w, h, seed=1, base=(184, 146, 100)):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h // 2 + 1, w // 2 + 1)).astype(np.float32)
    im = Image.fromarray(np.uint8(np.clip(128 + n * 30, 0, 255))).resize((w, h), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(im, dtype=np.float32) / 255 - .5
    fib = rng.normal(0, 1, (h, w // 6 + 1)).astype(np.float32)
    fib = np.asarray(Image.fromarray(np.uint8(np.clip(128 + fib * 25, 0, 255))).resize((w, h), Image.BILINEAR), dtype=np.float32) / 255 - .5
    arr = np.stack([np.clip(cb + a * 26 + fib * 12, 0, 255) for cb in base], -1)
    return Image.fromarray(np.uint8(arr))


def paste_center(img, st, cx, cy, width_px, rot=0, shadow=True):
    s = Image.open(st).convert("RGBA")
    s = s.resize((int(width_px), int(s.height * width_px / s.width)), Image.LANCZOS)
    if rot: s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if shadow:
        sh = Image.new("RGBA", s.size, (0, 0, 0, 0)); sh.putalpha(s.split()[3].point(lambda v: int(v * .35)))
        sh = sh.filter(ImageFilter.GaussianBlur(3))
        img.alpha_composite(sh, (int(cx - s.width / 2 + 2), int(cy - s.height / 2 + 3)))
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def kraft_box_textures(name, X, Y, Z, px=5, fragil=False):
    """Caja kraft genérica (RSC): solapas que se juntan al centro, cinta kraft y el sello cruzando la unión."""
    sello, frag = sticker_png("sticker-sello-redondo-50mm"), sticker_png("sticker-fragil-70x30")
    t = {}
    lid = kraft(int(X * px), int(Y * px), 3).convert("RGBA")
    d = ImageDraw.Draw(lid)
    cy = lid.height // 2
    d.rectangle([0, cy - int(24 * px), lid.width, cy + int(24 * px)], fill=(170, 132, 88, 255))      # cinta kraft
    d.line([(0, cy), (lid.width, cy)], fill=(120, 90, 58, 255), width=max(1, int(.6 * px)))          # unión de solapas
    paste_center(lid, sello, lid.width / 2, cy, 50 * px)
    t["lid"] = save_tex(lid.convert("RGB"), f"{name}-klid")
    fo = kraft(int(X * px), int(Z * px), 4).convert("RGBA")
    d = ImageDraw.Draw(fo); d.rectangle([fo.width // 2 - int(24 * px), 0, fo.width // 2 + int(24 * px), int(Z * px * .22)], fill=(170, 132, 88, 255))
    if fragil:
        paste_center(fo, frag, fo.width * .5, fo.height * .58, min(70 * px, fo.width * .6))
    t["fo"] = save_tex(fo.convert("RGB"), f"{name}-kfo")
    t["bw"] = t["fo"]
    so = kraft(int(Y * px), int(Z * px), 5)
    t["so_r"] = save_tex(so, f"{name}-kso"); t["so_l"] = t["so_r"]
    return t


def kraft_boxes(out_png):
    items = [("gorra", 30, 20, 15, False, "GORRA", "Caja kraft 30 × 20 × 15 cm"),
             ("mug", 15, 15, 15, True, "MUG", "Caja kraft 15 × 15 × 15 cm"),
             ("cuadro", 50, 40, 8, True, "CUADRO", "Caja plana 50 × 40 × 8 cm (ejemplo)")]
    W, H = 1800, 1000
    sc = 1.12   # px por mm
    pos = {"gorra": (400, 420), "mug": (860, 450), "cuadro": (1360, 420)}
    body = ""
    for n, X, Y, Z, fr, label, sub in items:
        tex = kraft_box_textures(n, X * 10, Y * 10, Z * 10, fragil=fr)
        x, y = pos[n]
        body += f'<div class="stage" style="left:{x}px;top:{y}px;">{box_html(tex, X*10, Y*10, Z*10, sc, False, ry=-34, rx=-22)}</div>'
        body += (f'<div style="position:absolute;left:{x-170}px;top:{y + 260}px;width:340px;text-align:center;font-family:I;font-size:17px;'
                 f'letter-spacing:.26em;color:#1F1D1E">{label}<div style="font-family:IR;letter-spacing:0;font-size:16px;color:#747474;margin-top:6px">{sub}</div></div>')
    body += ('<div style="position:absolute;left:80px;top:880px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">CAJAS GENÉRICAS DE PROVEEDOR</div>'
             '<div style="position:absolute;left:80px;top:916px;font-family:IR;font-size:19px;color:#747474">Kraft sin imprimir · cerradas con cinta kraft y el sello redondo · «Frágil» en mug y cuadro</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, W, H)


def mailer_bag(w_cm, h_cm, px, seed, gray=False):
    """Bolsa de mensajería genérica (coextruida, negra o gris) con su solapa adhesiva."""
    W, Hh, flap = int(w_cm * px), int(h_cm * px), int(5 * px)
    base = np.full((Hh, W, 3), (58, 58, 60) if gray else (24, 23, 24), np.float32)
    yy, xx = np.mgrid[0:Hh, 0:W].astype(np.float32)
    rng = np.random.default_rng(seed)
    sheen = np.zeros((Hh, W), np.float32)
    for k in range(6):   # arrugas suaves del plástico
        ang = rng.uniform(-.6, .6); off = rng.uniform(0, W); wid = rng.uniform(.03, .09) * W
        sheen += np.exp(-((xx * np.cos(ang) + yy * np.sin(ang) - off) ** 2) / (2 * wid ** 2)) * rng.uniform(.10, .25)
    sheen += np.exp(-((xx - W * .25) ** 2 + (yy - Hh * .3) ** 2) / (2 * (W * .45) ** 2)) * .18
    img = np.clip(base + sheen[..., None] * 120, 0, 255)
    im = Image.fromarray(np.uint8(img)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, flap], fill=(34, 33, 34, 255) if not gray else (70, 70, 72, 255))
    d.line([(0, flap), (W, flap)], fill=(12, 12, 12, 255), width=3)
    d.line([(0, int(flap * .45)), (W, int(flap * .45))], fill=(50, 50, 50, 255), width=1)
    # bordes sellados
    d.rectangle([0, 0, W - 1, Hh - 1], outline=(10, 10, 10, 255), width=4)
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, Hh - 1], radius=int(.6 * px), fill=255)
    im.putalpha(mask)
    return im


def bags(out_png):
    px = 17.0
    logo = sticker_png("sticker-logo-100x100")
    W, H = 1800, 1100
    out = []
    for (wc, hc, seed) in ((30, 40, 3), (40, 50, 7)):
        b = mailer_bag(wc, hc, px, seed)
        paste_center(b, logo, b.width / 2, b.height * .52, 10 * px)
        p = TMP / f"bag-{wc}x{hc}.png"; b.save(p); out.append((p.as_uri(), b.width, b.height))
    sh = "filter:drop-shadow(0 30px 30px rgba(0,0,0,.30)) drop-shadow(0 4px 6px rgba(0,0,0,.2));"
    body = (f'<img src="{out[0][0]}" style="position:absolute;left:250px;top:{int(150 + (out[1][2]-out[0][2])/2)}px;transform:rotate(-4deg);{sh}">'
            f'<img src="{out[1][0]}" style="position:absolute;left:880px;top:90px;transform:rotate(3deg);{sh}">'
            '<div style="position:absolute;left:80px;top:990px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">BOLSA DE MENSAJERÍA GENÉRICA + STICKER LOGO 10 × 10 CM</div>'
            '<div style="position:absolute;left:80px;top:1026px;font-family:IR;font-size:19px;color:#747474">30 × 40 cm: prendas y tote · 40 × 50 cm: hoodie y buso</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H + 0)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, W, H)


def tissue_plain(w_mm, h_mm, px=4):
    W, H = int(w_mm * px), int(h_mm * px)
    sheet = Image.new("RGBA", (W, H), (250, 250, 248, 255))
    sh = Image.new("L", (W, H), 0); d = ImageDraw.Draw(sh)
    rng = random.Random(4)
    for k in range(9):
        x = int(W * (.06 + .11 * k + rng.uniform(-.02, .02)))
        d.line([(x, 0), (x + int(W * rng.uniform(.04, .12)), H)], fill=30, width=int(8 * px))
    d.rectangle([W // 2 - int(2 * px), 0, W // 2 + int(6 * px), H], fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(7 * px))
    sheet = Image.composite(Image.new("RGBA", (W, H), (70, 68, 64, 255)), sheet, sh.point(lambda v: int(v * .5)))
    ImageDraw.Draw(sheet).line([(W // 2, 0), (W // 2, H)], fill=(215, 213, 208, 255), width=2)
    paste_center(sheet, sticker_png("sticker-sello-redondo-50mm"), W / 2, H / 2, 50 * px)
    return sheet


def unboxing(out_png):
    """Papel seda blanco genérico cerrado con el sello, y la tarjeta encima."""
    t = tissue_plain(280, 210); tp = TMP / "tissue-v1.png"; t.convert("RGB").save(tp)
    card = v1.tarjeta(TMP / "t-v1-prev.pdf", Pal("rgb"), marks=False, bleed=0, slug=0)
    fr, bk = raster_pages(card, 6)
    uf, ub = save_tex(fr, "v1-card-f"), save_tex(bk, "v1-card-b")
    W, H = 1800, 1100
    s_ = "box-shadow:0 30px 50px -20px rgba(0,0,0,.35),0 4px 10px rgba(0,0,0,.12);"
    body = (f'<img src="{tp.as_uri()}" style="position:absolute;left:110px;top:120px;width:1120px;transform:rotate(-2deg);{s_}">'
            f'<img src="{uf}" style="position:absolute;left:1130px;top:150px;width:400px;transform:rotate(6deg);{s_}">'
            f'<img src="{ub}" style="position:absolute;left:1330px;top:330px;width:400px;transform:rotate(-5deg);{s_}">'
            '<div style="position:absolute;left:110px;top:990px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">PAPEL SEDA BLANCO SIN IMPRIMIR + SELLO · TARJETA 10 × 15 CM</div>'
            '<div style="position:absolute;left:110px;top:1026px;font-family:IR;font-size:19px;color:#747474">Frente: gracias y nombre a mano · Reverso: cuidados DTF y QR a redes y WhatsApp</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, W, H)


def card_prev(out_png):
    card = v1.tarjeta(TMP / "t-v1-prev2.pdf", Pal("rgb"), marks=False, bleed=0, slug=0)
    fr, bk = raster_pages(card, 6)
    uf, ub = save_tex(fr, "v1-card-f2"), save_tex(bk, "v1-card-b2")
    W, H = 1600, 1100
    s_ = "box-shadow:0 30px 50px -20px rgba(0,0,0,.35),0 4px 10px rgba(0,0,0,.12);"
    body = (f'<img src="{uf}" style="position:absolute;left:200px;top:90px;width:560px;transform:rotate(-3deg);{s_}">'
            f'<img src="{ub}" style="position:absolute;left:840px;top:110px;width:560px;transform:rotate(2.5deg);{s_}">')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, W, H)


def stickers_prev(out_png):
    W, H = 1600, 1000
    sc = 6.2  # px por mm
    sh = "filter:drop-shadow(0 14px 14px rgba(0,0,0,.28)) drop-shadow(0 2px 2px rgba(0,0,0,.18));"
    items = [("sticker-logo-100x100", 150, 170, -4), ("sticker-sello-redondo-50mm", 900, 160, 6), ("sticker-fragil-70x30", 860, 560, -3)]
    body = ""
    for n, x, y, r in items:
        w = v1.STICKERS[n][1]
        body += f'<img src="{sticker_png(n).as_uri()}" style="position:absolute;left:{x}px;top:{y}px;width:{w*sc:.0f}px;transform:rotate({r}deg);{sh}">'
    body += ('<div style="position:absolute;left:150px;top:870px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">3 STICKERS · TROQUEL ESTÁNDAR</div>'
             '<div style="position:absolute;left:150px;top:906px;font-family:IR;font-size:19px;color:#747474">Logo 10 × 10 cm (bolsa) · Sello Ø 5 cm (papel seda y caja) · Frágil 7 × 3 cm (mug y cuadro)</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, W, H)


def sheet(outs, out_jpg):
    W = 2400
    logo = (BRAND / "toclex-logo.svg").as_uri()
    u = lambda k: pathlib.Path(outs[k]).as_uri()
    line = "background:#C9C9C2"
    y1 = 300; hb = int(2240 * 1100 / 1800)
    y2 = y1 + 50 + hb + 60
    cw = 1110; c3 = 733; ch = int(c3 * 1000 / 1600)
    y3 = y2 + 50 + ch + 60
    ch3 = int(cw * 1100 / 1800)
    Hh = y3 + 50 + ch3 + 130
    steps = "1 · Bolsa o caja genérica &nbsp;&nbsp; 2 · Papel seda blanco &nbsp;&nbsp; 3 · Prenda o producto &nbsp;&nbsp; 4 · Tarjeta &nbsp;&nbsp; 5 · Sticker"
    body = f"""
    <div style="position:absolute;left:0;right:0;top:250px;height:2px;{line}"></div>
    <div style="position:absolute;left:0;right:0;top:{y2}px;height:2px;{line}"></div>
    <div style="position:absolute;left:0;right:0;top:{y3}px;height:2px;{line}"></div>
    <div style="position:absolute;left:60px;top:0;bottom:0;width:2px;{line}"></div>
    <div style="position:absolute;right:60px;top:0;bottom:0;width:2px;{line}"></div>
    <img src="{logo}" style="position:absolute;left:80px;top:84px;height:84px;">
    <div style="position:absolute;right:300px;top:84px;text-align:right;font-family:I;color:#1F1D1E">
      <div style="font-size:22px;letter-spacing:.3em;color:#747474">KIT DE EMPAQUE</div>
      <div style="margin-top:14px;font-size:30px;letter-spacing:.3em">VERSIÓN 1 · ECONÓMICA</div>
      <div style="margin-top:14px;display:inline-block;background:#ABD04C;color:#1F1D1E;font-size:18px;letter-spacing:.3em;padding:8px 14px 8px 18px">EN USO</div></div>
    <div style="position:absolute;right:62px;top:0;width:200px;height:250px;display:flex;flex-direction:column">
      <i style="flex:1;background:#1F1D1E"></i><i style="flex:1;background:#747474"></i><i style="flex:1;background:#ABD04C"></i></div>
    <div style="position:absolute;left:80px;top:272px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">AL ABRIR · PAPEL SEDA GENÉRICO CON EL SELLO Y LA TARJETA</div>
    <img src="{u('unboxing')}" style="position:absolute;left:80px;top:{y1 + 20}px;width:2240px;height:{hb}px;">
    <div style="position:absolute;left:80px;top:{y2 + 22}px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">SE COMPRA GENÉRICO · LA MARCA LA PONE EL STICKER &nbsp;·&nbsp; LA GORRA LLEVA SU CARTÓN DE FORMA</div>
    <img src="{u('bolsas')}" style="position:absolute;left:80px;top:{y2 + 60}px;width:{c3}px;height:{ch}px;object-fit:contain;background:#E9E8E3;">
    <img src="{u('cajas')}" style="position:absolute;left:{80 + c3 + 20}px;top:{y2 + 60}px;width:{c3}px;height:{ch}px;object-fit:contain;background:#E9E8E3;">
    <img src="{u('carton')}" style="position:absolute;left:{80 + 2 * (c3 + 20)}px;top:{y2 + 60}px;width:{c3}px;height:{ch}px;object-fit:contain;background:#E9E8E3;">
    <div style="position:absolute;left:80px;top:{y3 + 22}px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">LO ÚNICO QUE SE IMPRIME · 1 TARJETA Y 3 STICKERS · CMYK DIGITAL</div>
    <img src="{u('tarjeta')}" style="position:absolute;left:80px;top:{y3 + 60}px;width:{cw}px;height:{ch3}px;object-fit:cover;">
    <img src="{u('stickers')}" style="position:absolute;left:{80 + cw + 20}px;top:{y3 + 60}px;width:{cw}px;height:{ch3}px;object-fit:cover;">
    <div style="position:absolute;left:80px;top:{Hh - 76}px;font-family:I;font-size:18px;letter-spacing:.2em;color:#1F1D1E">ARMADO &nbsp;·&nbsp; {steps}</div>
    """
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, Hh, '#F3F3EE')}html,body{{background:#F3F3EE}}</style></head><body>{body}</body></html>"
    png = TMP / "kit-empaque-v1.png"
    chrome_shot(html, png, W, Hh)
    Image.open(png).convert("RGB").save(out_jpg, quality=90, subsampling=0)
    return out_jpg


def build_all():
    PREV.mkdir(parents=True, exist_ok=True)
    outs = dict(bolsas=bags(PREV / "bolsa-mensajeria-con-sticker.png"),
                cajas=kraft_boxes(PREV / "cajas-kraft-con-sello.png"),
                unboxing=unboxing(PREV / "papel-seda-y-tarjeta.png"),
                tarjeta=card_prev(PREV / "tarjeta.png"),
                stickers=stickers_prev(PREV / "stickers.png"))
    import gorra_forma
    outs["carton"] = gorra_forma.prev(PREV / "carton-forma-gorra.png", False)
    hoja = sheet(outs, PREV / "kit-empaque-v1.jpg")
    shutil.copy(hoja, SCRATCH / "kit-empaque.jpg")
    for f in PREV.glob("*.*"):
        web_png(f)
    print("\n".join(str(v) for v in outs.values()), hoja, SCRATCH / "kit-empaque.jpg")
    return outs
