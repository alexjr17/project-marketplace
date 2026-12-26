"""Vistas previas del kit de empaque: render 3D de cada caja (CSS 3D en Chrome headless, con las caras sacadas
del arte real), las tarjetas, los stickers, el papel seda y la hoja general. Todo local, sin IA."""
import json, pathlib, shutil
from PIL import Image, ImageFilter, ImageDraw
import pymupdf
from comun import *
import tarjetas, piezas, mailer

PREV = OUT2 / "previas"
FAM_H = 1000
PX = 5.0                     # px por mm de las texturas
FONT_URI = (PL / "fonts" / "Inter-SemiBold.ttf").as_uri()
FONT_R_URI = (PL / "fonts" / "Inter-Regular.ttf").as_uri()
FONT_D_URI = (PL / "fonts" / "InterDisplay-SemiBold.ttf").as_uri()
BG = "#E9E8E3"


def raster_pages(pdf, px=PX):
    doc = pymupdf.open(str(pdf))
    out = []
    for i, pg in enumerate(doc):
        p = TMP / f"{pathlib.Path(pdf).stem}-p{i}.png"
        pg.get_pixmap(dpi=round(px * 25.4), alpha=False).save(str(p))
        out.append(Image.open(p).convert("RGB"))
    return out


def crop(im, meta, rect, px=PX, mirror=False):
    x0, y0, x1, y1 = rect
    if mirror:
        x0, x1 = meta["cx2"] - x1, meta["cx2"] - x0
    ox, oy, PH = meta["ox"], meta["oy"], meta["PH"]
    box = (round((ox + x0) * px), round((PH - (oy + y1)) * px), round((ox + x1) * px), round((PH - (oy + y0)) * px))
    return im.crop(box)


def save_tex(im, name):
    p = TMP / f"tex-{name}.png"
    im.save(p)
    return p.as_uri()


def tissue_texture(w_mm, h_mm, px=4):
    """Papel seda doblado sobre la prenda: dos mitades que se cruzan en el centro, con el sello redondo."""
    mod = piezas.modulo_pdf(TMP / "mod-prev.pdf", HexColor("#1F1D1E"))
    tile = pymupdf.open(mod)[0].get_pixmap(dpi=round(px * 25.4), alpha=True)
    tp = TMP / "tile.png"; tile.save(str(tp))
    t = Image.open(tp)
    W, H = int(w_mm * px), int(h_mm * px)
    sheet = Image.new("RGBA", (W, H), (250, 250, 248, 255))
    for x in range(-t.width, W + t.width, t.width):
        for y in range(-t.height, H + t.height, t.height):
            sheet.alpha_composite(t, (x + int(30 * px) % t.width, y))
    # transparencia de la seda: la tinta se ve más suave
    sheet = Image.blend(Image.new("RGBA", (W, H), (250, 250, 248, 255)), sheet, .82)
    # pliegues: sombras suaves en diagonal y la línea del cruce al centro
    sh = Image.new("L", (W, H), 0); d = ImageDraw.Draw(sh)
    for k in range(7):
        x = int(W * (.12 + .13 * k))
        d.line([(x, 0), (x + int(W * .08), H)], fill=26, width=int(10 * px))
    d.rectangle([W // 2 - int(2 * px), 0, W // 2 + int(5 * px), H], fill=60)
    sh = sh.filter(ImageFilter.GaussianBlur(6 * px))
    dark = Image.new("RGBA", (W, H), (60, 58, 55, 255))
    sheet = Image.composite(dark, sheet, sh.point(lambda v: int(v * .55)))
    seam = ImageDraw.Draw(sheet); seam.line([(W // 2, 0), (W // 2, H)], fill=(205, 203, 198, 255), width=max(1, int(.5 * px)))
    # sello redondo
    pr, _ = piezas.sticker("sticker-sello-redondo-50mm", TMP / "sello-prev.pdf", Pal("rgb"), preview=True)
    s = pymupdf.open(pr)[0].get_pixmap(dpi=round(px * 25.4), alpha=True); sp = TMP / "sello-prev.png"; s.save(str(sp))
    si = Image.open(sp)
    if min(w_mm, h_mm) < 120:
        si = si.resize((int(si.width * .7), int(si.height * .7)), Image.LANCZOS)
    shadow = Image.new("RGBA", si.size, (0, 0, 0, 0)); shadow.putalpha(si.split()[3].point(lambda v: int(v * .35)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(2 * px))
    cx, cy = W // 2 - si.width // 2, H // 2 - si.height // 2
    sheet.alpha_composite(shadow, (cx + int(1 * px), cy + int(1.5 * px)))
    sheet.alpha_composite(si, (cx, cy))
    p = TMP / f"tex-seda-{int(w_mm)}x{int(h_mm)}.png"; sheet.convert("RGB").save(p)
    return p.as_uri()


def box_html(tex, X, Y, Z, sc, opened, ry=-32, rx=-24, lid_open=196, insert=None, sticker=None):
    """Caja en CSS 3D. X = largo, Y = fondo, Z = alto (mm). sc = px por mm en pantalla."""
    x, y, z = X * sc, Y * sc, Z * sc
    th = 3 * sc
    rim = "#D8D4CB"

    def face(w, h, tf, bg, cls=""):
        return (f'<div class="f {cls}" style="width:{w:.1f}px;height:{h:.1f}px;margin:{-h/2:.1f}px 0 0 {-w/2:.1f}px;'
                f'transform:{tf};background:{bg};background-size:100% 100%;"></div>')

    def img(u, shade):
        return f"linear-gradient({shade}),url('{u}')"
    F = []
    # sombra en el piso
    F.append(face(x * 1.5, y * 1.5, f"translateY({z/2 + .5:.1f}px) rotateX(90deg)",
                  "radial-gradient(closest-side, rgba(0,0,0,.42), rgba(0,0,0,.18) 55%, rgba(0,0,0,0))", "nb"))
    F.append(face(x, z, f"translateZ({y/2:.1f}px)", img(tex["fo"], "rgba(0,0,0,.10),rgba(0,0,0,.18)")))
    F.append(face(x, z, f"rotateY(180deg) translateZ({y/2:.1f}px)", img(tex["bw"], "rgba(0,0,0,.2),rgba(0,0,0,.2)")))
    F.append(face(y, z, f"rotateY(90deg) translateZ({x/2:.1f}px)", img(tex["so_r"], "rgba(0,0,0,.30),rgba(0,0,0,.40)")))
    F.append(face(y, z, f"rotateY(-90deg) translateZ({x/2:.1f}px)", img(tex["so_l"], "rgba(0,0,0,.3),rgba(0,0,0,.3)")))
    if opened:
        cin = "#1F1D1E"
        F.append(face(x - 2 * th, y - 2 * th, f"rotateX(90deg) translateZ({-(z/2 - th):.1f}px)", img(tex["base_i"], "rgba(0,0,0,.18),rgba(0,0,0,.05)")))
        F.append(face(x - 2 * th, z - th, f"translateY({th/2:.1f}px) translateZ({-y/2 + th:.1f}px)", img(tex["bw_i"], "rgba(0,0,0,.02),rgba(0,0,0,.22)")))
        F.append(face(y - 2 * th, z - th, f"translateY({th/2:.1f}px) rotateY(90deg) translateZ({-x/2 + th:.1f}px)", f"linear-gradient(90deg,#2a2829,{cin})"))
        F.append(face(y - 2 * th, z - th, f"translateY({th/2:.1f}px) rotateY(-90deg) translateZ({-x/2 + th:.1f}px)", f"linear-gradient(90deg,{cin},#151415)"))
        F.append(face(x - 2 * th, z - th, f"translateY({th/2:.1f}px) rotateY(180deg) translateZ({-y/2 + th:.1f}px)", cin))
        # bordes superiores de las paredes dobles
        F.append(face(x, th, f"translate3d(0,{-z/2:.1f}px,{y/2 - th/2:.1f}px) rotateX(90deg)", rim))
        F.append(face(th, y, f"translate3d({x/2 - th/2:.1f}px,{-z/2:.1f}px,0) rotateX(90deg)", rim))
        F.append(face(th, y, f"translate3d({-x/2 + th/2:.1f}px,{-z/2:.1f}px,0) rotateX(90deg)", rim))
        F.append(face(x, th, f"translate3d(0,{-z/2:.1f}px,{-y/2 + th/2:.1f}px) rotateX(90deg)", rim))
        if insert == "mug":     # plataforma del inserto con el agujero del mug
            hole = f"radial-gradient(circle at 40% 50%, #0d0c0c 0, #1a1919 {y*.40:.0f}px, #8c8577 {y*.41:.0f}px, #B9B2A3 {y*.43:.0f}px, #C9C2B2 {y*.6:.0f}px)"
            F.append(face(x - 2 * th - 2, y - 2 * th - 2, f"rotateX(90deg) translateZ({-(z/2) + 45 * sc:.1f}px)", hole))
        # papel seda sobre la prenda
        if tex.get("seda"):
            F.append(face(x - 2 * th - 4, y - 2 * th - 4, f"rotateX(90deg) translateZ({-(z/2) + z * .62:.1f}px)",
                          img(tex["seda"], "rgba(255,255,255,0),rgba(0,0,0,.10)")))
        # tapa abierta: grupo con bisagra en el borde trasero superior
        lid = (f'<div class="g" style="transform:translate3d(0,{-z/2:.1f}px,{-y/2:.1f}px) rotateX({lid_open}deg);">'
               + face(x, y, f"translateY({y/2:.1f}px)", img(tex["lid"], "rgba(0,0,0,.25),rgba(0,0,0,.35)"))
               + face(x, y, f"translateY({y/2:.1f}px) rotateY(180deg) rotateZ(180deg) translateZ(0.5px)", img(tex["lid_i"], "rgba(0,0,0,.0),rgba(0,0,0,.12)"))
               + '</div>')
        F.append(lid)
    else:
        F.append(face(x, y, f"rotateX(90deg) translateZ({z/2:.1f}px)", img(tex["lid"], "rgba(255,255,255,.06),rgba(0,0,0,.12)")))
        if sticker:   # sticker Frágil pegado en el frente
            sw, sh_ = 70 * sc, 30 * sc
            F.append(face(sw, sh_, f"translate3d({-x*.18:.1f}px,{z*.08:.1f}px,{y/2 + .8:.1f}px)",
                          f"url('{sticker}')"))
    return (f'<div class="box" style="transform:rotateX({rx}deg) rotateY({ry}deg);">' + "".join(F) + "</div>")


CSS3D = """
.stage{position:absolute;perspective:2600px;perspective-origin:50% 30%;}
.box,.g{position:absolute;left:0;top:0;transform-style:preserve-3d;}
.g{transform-origin:0 0;}
.f{position:absolute;left:0;top:0;backface-visibility:hidden;}
.f.nb{backface-visibility:visible;}
"""


def box_textures(meta, rgb_pdf, tipo):
    ext, inn = raster_pages(rgb_pdf)
    Pn = meta["panels"]
    t = {}
    t["lid"] = save_tex(crop(ext, meta, Pn["lid"]).rotate(180), f"{tipo}-lid")
    t["fo"] = save_tex(crop(ext, meta, Pn["fo"]).rotate(180), f"{tipo}-fo")
    t["bw"] = save_tex(crop(ext, meta, Pn["bw"]), f"{tipo}-bw")
    t["so_r"] = save_tex(crop(ext, meta, Pn["so_r"]).rotate(90, expand=True), f"{tipo}-sor")
    t["so_l"] = save_tex(crop(ext, meta, Pn["so_l"]).rotate(-90, expand=True), f"{tipo}-sol")
    t["lid_i"] = save_tex(crop(inn, meta, Pn["lid"], mirror=True), f"{tipo}-lidi")
    t["bw_i"] = save_tex(crop(inn, meta, Pn["bw"], mirror=True), f"{tipo}-bwi")
    t["base_i"] = save_tex(crop(inn, meta, Pn["base"], mirror=True), f"{tipo}-basei")
    return t


def caption_html(num, nombre, medida, lleva, x, y, color="#1F1D1E", sub="#747474"):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:I;color:{color};">'
            f'<div style="font-weight:600;font-size:20px;letter-spacing:.28em;">{num} — {nombre}</div>'
            f'<div style="margin-top:10px;font-family:IR;font-size:19px;color:{sub};">{medida} · {lleva}</div></div>')


def page_css(w, h, bg=BG):
    return (f"@font-face{{font-family:I;src:url('{FONT_URI}');}}@font-face{{font-family:IR;src:url('{FONT_R_URI}');}}"
            f"@font-face{{font-family:ID;src:url('{FONT_D_URI}');}}"
            f"*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{w}px;height:{h}px;overflow:hidden;"
            f"background:radial-gradient(ellipse at 50% 35%, #F3F3EE, {bg} 70%);}}" + CSS3D)


def render_box(tipo, meta, rgb_pdf, info, out_png, w=1800, h=1050):
    tex = box_textures(meta, rgb_pdf, tipo)
    Lb, Wb, H = meta["Lb"], meta["Wb"], meta["H"]
    tex["seda"] = tissue_texture(Lb - 12, Wb - 12) if tipo not in ("mug",) else None
    big = max(Lb, Wb, H * 1.6)
    sc = 520 / big
    fr = None
    if tipo in ("mug", "cuadro"):
        pr, _ = piezas.sticker("sticker-fragil-70x30", TMP / "fragil-prev.pdf", Pal("rgb"), preview=True)
        fp = TMP / "fragil-prev.png"; pymupdf.open(pr)[0].get_pixmap(dpi=254, alpha=True).save(str(fp)); fr = fp.as_uri()
    html_open = box_html(tex, Lb, Wb, H, sc, True, ry=-28, rx=-30, insert=tipo)
    html_closed = box_html(tex, Lb, Wb, H, sc * .82, False, ry=-36, rx=-24, sticker=fr)
    body = (f'<div class="stage" style="left:560px;top:600px;">{html_open}</div>'
            f'<div class="stage" style="left:1380px;top:640px;">{html_closed}</div>'
            + caption_html(info["num"], info["nombre"], info["medida"], info["lleva"], 70, h - 120))
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(w, h)}</style></head><body>{body}</body></html>"
    chrome_shot(html, out_png, w, h)
    return out_png


def flat_cards(out_png):
    """Tarjetas sobre fondo de estudio con sombra suave."""
    P = Pal("rgb")
    g = tarjetas.tarjeta_gracias(TMP / "g-prev.pdf", P, marks=False, bleed=0, slug=0)
    cpdf = tarjetas.tarjeta_cuidados(TMP / "c-prev.pdf", P, marks=False, bleed=0, slug=0)
    gp = raster_pages(g, 6); cp = raster_pages(cpdf, 6)
    uris = []
    for i, im in enumerate(gp + cp):
        uris.append(save_tex(im, f"card{i}"))
    w, h = 1800, 1100
    sh = "box-shadow:0 30px 50px -20px rgba(0,0,0,.35),0 4px 10px rgba(0,0,0,.12);"
    body = (f'<img src="{uris[0]}" style="position:absolute;left:150px;top:120px;width:500px;transform:rotate(-4deg);{sh}">'
            f'<img src="{uris[1]}" style="position:absolute;left:640px;top:150px;width:500px;transform:rotate(3deg);{sh}">'
            f'<img src="{uris[2]}" style="position:absolute;left:1190px;top:200px;width:450px;transform:rotate(-2deg);{sh}">'
            f'<img src="{uris[3]}" style="position:absolute;left:1220px;top:520px;width:450px;transform:rotate(4deg);{sh}">'
            '<div style="position:absolute;left:150px;top:960px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">TARJETAS · COMUNES A TODOS LOS EMPAQUES</div>'
            '<div style="position:absolute;left:150px;top:996px;font-family:IR;font-size:19px;color:#747474">Agradecimiento 10 × 15 cm (frente y reverso) · Cuidados 9 × 5,5 cm (frente y reverso)</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(w, h)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, w, h)


def stickers_prev(out_png):
    P = Pal("rgb")
    items = []
    for n in piezas.STICKERS:
        pr, (sw, shh) = piezas.sticker(n, TMP / f"{n}-prev.pdf", P, preview=True)
        im = pymupdf.open(pr)[0].get_pixmap(dpi=254, alpha=True)
        p = TMP / f"{n}-prev.png"; im.save(str(p))
        items.append((p.as_uri(), sw, shh))
    w, h = 1800, 1000
    sc = 8.0
    pos = [(130, 210, -6), (580, 160, 5), (1000, 150, -3), (1530, 110, 4), (900, 480, 3)]
    sh = "filter:drop-shadow(0 14px 14px rgba(0,0,0,.28)) drop-shadow(0 2px 2px rgba(0,0,0,.18));"
    body = "".join(f'<img src="{u}" style="position:absolute;left:{x}px;top:{y}px;width:{sw*sc:.0f}px;transform:rotate({r}deg);{sh}">'
                   for (u, sw, shh), (x, y, r) in zip(items, pos))
    body += ('<div style="position:absolute;left:170px;top:860px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">STICKERS</div>'
             '<div style="position:absolute;left:170px;top:896px;font-family:IR;font-size:19px;color:#747474">Sello redondo Ø 5 cm · Ícono troquelado · Hecho para ti 7 × 3 cm · Sello de caja 3 × 8 cm · Frágil 7 × 3 cm</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(w, h)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, w, h)


def seda_prev(out_png):
    """Pliego blanco con tinta Charcoal y pliego negro con tinta blanca, con caída suave."""
    a = piezas.papel_seda(TMP / "seda-w.pdf", HexColor("#1F1D1E"), HexColor("#FAFAF8"))
    b = piezas.papel_seda(TMP / "seda-b.pdf", HexColor("#EDEDE8"), HexColor("#1C1B1C"))
    ua = save_tex(raster_pages(a, 2.2)[0], "seda-w"); ub = save_tex(raster_pages(b, 2.2)[0], "seda-b")
    w, h = 1800, 1100
    folds = ("linear-gradient(100deg, rgba(0,0,0,0) 0%, rgba(0,0,0,.10) 18%, rgba(255,255,255,.08) 30%, rgba(0,0,0,.12) 46%,"
             " rgba(255,255,255,.06) 60%, rgba(0,0,0,.10) 78%, rgba(0,0,0,0) 100%)")
    sh = "box-shadow:0 30px 60px -25px rgba(0,0,0,.35);"
    body = (f'<div style="position:absolute;left:180px;top:90px;width:640px;height:896px;transform:rotate(-5deg);background:{folds},url({ua});background-size:100% 100%;{sh}"></div>'
            f'<div style="position:absolute;left:960px;top:110px;width:640px;height:896px;transform:rotate(4deg);background:{folds},url({ub});background-size:100% 100%;{sh}"></div>'
            '<div style="position:absolute;left:180px;top:1010px;font-family:I;font-size:20px;letter-spacing:.28em;color:#1F1D1E">PAPEL SEDA · PLIEGO 50 × 70 CM · 1 TINTA</div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(w, h)}</style></head><body>{body}</body></html>"
    return chrome_shot(html, out_png, w, h)


def family_render(res, out_png):
    """La familia: la misma caja cerrada en todos sus tamaños, a escala real entre ellas."""
    import build_empaque as be
    W, H = 2240, FAM_H
    sc = 1.12
    pos = {"abrigo": (430, 330), "gorra": (1080, 290), "cuadro": (1760, 330),
           "prendas": (560, 700), "tote": (1180, 730), "mug": (1700, 700)}
    stages = ""
    for tipo, (x, y) in pos.items():
        meta, rgb = res[tipo]["meta"], res[tipo]["rgb"]
        tex = box_textures(meta, rgb, tipo)
        stages += f'<div class="stage" style="left:{x}px;top:{y}px;">{box_html(tex, meta["Lb"], meta["Wb"], meta["H"], sc, False, ry=-34, rx=-22)}</div>'
        f = meta; t = mailer.TIPOS[tipo]
        stages += (f'<div style="position:absolute;left:{x - 150}px;top:{y + 150 + meta["H"] * sc * .5:.0f}px;width:300px;text-align:center;font-family:I;'
                   f'font-size:15px;letter-spacing:.26em;color:#1F1D1E">{t["num"]} — {t["nombre"]}<div style="font-family:IR;letter-spacing:0;'
                   f'font-size:15px;color:#747474;margin-top:6px">{fmt(f["L"]/10)} × {fmt(f["W"]/10)} × {fmt(f["H"]/10)} cm</div></div>')
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H)}</style></head><body>{stages}</body></html>"
    return chrome_shot(html, out_png, W, H)


def build_all(res):
    PREV.mkdir(exist_ok=True)
    import build_empaque as be
    outs = {}
    for tipo in be.FAMILIA:
        meta, rgb = res[tipo]["meta"], res[tipo]["rgb"]
        f = meta
        t = mailer.TIPOS[tipo]
        info = dict(num=t["num"], nombre=t["nombre"], lleva=t["lleva"],
                    medida=f"Mailer {fmt(f['L']/10)} × {fmt(f['W']/10)} × {fmt(f['H']/10)} cm (interno)")
        if tipo == "cuadro":
            info["medida"] += " · medida de ejemplo"
        p = PREV / f"caja-{t['num']}-{tipo}.png"
        render_box(tipo, meta, rgb, info, p)
        outs[tipo] = p; print(p)
    outs["familia"] = family_render(res, PREV / "familia-cajas.png"); print(outs["familia"])
    outs["tarjetas"] = flat_cards(PREV / "tarjetas.png")
    outs["stickers"] = stickers_prev(PREV / "stickers.png")
    outs["seda"] = seda_prev(PREV / "papel-seda.png")
    import gorra_forma
    outs["carton"] = gorra_forma.prev(PREV / "carton-forma-gorra.png", True)
    hoja = kit_sheet(outs, PREV / "kit-empaque-v2.jpg")
    dst = SCRATCH / "kit-empaque-v2.jpg"
    shutil.copy(hoja, dst)
    for f in PREV.glob("*.*"):
        web_png(f)
    print(hoja, dst)
    return outs


def kit_sheet(outs, out_jpg):
    """Hoja general: la familia (una misma caja en varios tamaños), cada tamaño abierto y las piezas comunes."""
    W = 2400
    logo = (BRAND / "toclex-logo.svg").as_uri()
    u = lambda k: pathlib.Path(outs[k]).as_uri()
    y_f = 300
    hero_h = int(2240 * 1240 / 2240 * (2240 / 2240))
    y_g = y_f + FAM_H + 70
    cw, chh = 733, 428
    cells = ""
    for i, k in enumerate(["prendas", "abrigo", "gorra", "mug", "cuadro", "tote"]):
        x = 80 + (i % 3) * (cw + 20); y = y_g + 50 + (i // 3) * (chh + 20)
        cells += f'<img src="{u(k)}" style="position:absolute;left:{x}px;top:{y}px;width:{cw}px;height:{chh}px;object-fit:cover;">'
    y_c = y_g + 50 + 2 * (chh + 20) + 80
    c4 = (2240 - 60) // 4
    for i, k in enumerate(["seda", "tarjetas", "stickers", "carton"]):
        x = 80 + i * (c4 + 20)
        cells += f'<img src="{u(k)}" style="position:absolute;left:{x}px;top:{y_c + 50}px;width:{c4}px;height:{int(c4 * 1000 / 1600)}px;object-fit:contain;background:#E9E8E3;">'
    H = y_c + 50 + int(c4 * 1000 / 1600) + 110
    line = "background:#C9C9C2"
    body = f"""
    <div style="position:absolute;left:0;right:0;top:250px;height:2px;{line}"></div>
    <div style="position:absolute;left:0;right:0;top:{y_g}px;height:2px;{line}"></div>
    <div style="position:absolute;left:0;right:0;top:{y_c}px;height:2px;{line}"></div>
    <div style="position:absolute;left:60px;top:0;bottom:0;width:2px;{line}"></div>
    <div style="position:absolute;right:60px;top:0;bottom:0;width:2px;{line}"></div>
    <img src="{logo}" style="position:absolute;left:80px;top:84px;height:84px;">
    <div style="position:absolute;right:300px;top:84px;text-align:right;font-family:I;color:#1F1D1E">
      <div style="font-size:22px;letter-spacing:.3em;color:#747474">KIT DE EMPAQUE</div>
      <div style="margin-top:14px;font-size:30px;letter-spacing:.3em">VERSIÓN 2 · CAJA PREMIUM</div>
      <div style="margin-top:14px;display:inline-block;border:2px solid #747474;color:#747474;font-size:18px;letter-spacing:.3em;padding:6px 12px 6px 16px">NO SE USA TODAVÍA</div></div>
    <div style="position:absolute;right:62px;top:0;width:200px;height:250px;display:flex;flex-direction:column">
      <i style="flex:1;background:#1F1D1E"></i><i style="flex:1;background:#747474"></i><i style="flex:1;background:#ABD04C"></i></div>
    <div style="position:absolute;left:80px;top:272px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">UNA SOLA CAJA · EL MISMO MOLDE Y EL MISMO DISEÑO EN SEIS TAMAÑOS</div>
    <img src="{u('familia')}" style="position:absolute;left:80px;top:{y_f + 20}px;width:2240px;height:{FAM_H}px;">
    <div style="position:absolute;left:80px;top:{y_g + 22}px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">AL ABRIR · LO QUE CAMBIA ES EL TAMAÑO Y EL INSERTO</div>
    <div style="position:absolute;left:80px;top:{y_c + 22}px;font-family:I;font-size:20px;letter-spacing:.3em;color:#747474">COMUNES A TODOS · PAPEL SEDA · TARJETAS · STICKERS &nbsp;·&nbsp; Y PARA LA GORRA · CARTÓN DE FORMA</div>
    {cells}
    <div style="position:absolute;left:80px;top:{H - 70}px;font-family:IR;font-size:20px;color:#747474">TOCLEX · toclex.com · toclex.com/redes · #madewithintention</div>
    """
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{page_css(W, H, '#F3F3EE')}html,body{{background:#F3F3EE}}</style></head><body>{body}</body></html>"
    png = TMP / "kit-empaque.png"
    chrome_shot(html, png, W, H)
    Image.open(png).convert("RGB").save(out_jpg, quality=90, subsampling=0)
    return out_jpg
