"""Kit de perfiles de redes de TOCLEX (marca). HTML + Chrome headless, sin IA."""
import re, subprocess, sys, pathlib
from PIL import Image, ImageDraw, ImageOps

ROOT = pathlib.Path(r"D:/laragon/www/project-marketplace")
BRAND = ROOT / "web/public/brand"
OUT = ROOT / "recursos/marca/redes"
TMP = pathlib.Path(r"C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/ng/html")
FONT = (ROOT / "recursos/colecciones/constructed-spirits/tools/fonts/Inter-Variable.ttf").as_uri()
CHROME = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
TMP.mkdir(parents=True, exist_ok=True)

INK, PAPER, GRAPH, LIME = "#1F1D1E", "#F3F3EE", "#747474", "#ABD04C"


def svg(name, cls=""):
    s = (BRAND / name).read_text(encoding="utf-8")
    s = re.sub(r'<title>.*?</title>', '', s)
    s = re.sub(r'width="[^"]+" height="[^"]+"', f'class="{cls}"', s, count=1)
    return s


BASE_CSS = f"""
@font-face {{ font-family: Inter; src: url('{FONT}'); font-weight: 100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ overflow:hidden; font-family: Inter, sans-serif; }}
.lbl {{ font-weight:500; text-transform:uppercase; letter-spacing:.22em; }}
"""


def render(name, w, h, body, css, fmt="png"):
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{BASE_CSS}body{{width:{w}px;height:{h}px;}}{css}</style></head><body>{body}</body></html>"
    hp = TMP / f"{name}.html"
    hp.write_text(html, encoding="utf-8")
    png = TMP / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", f"--window-size={w},{h}",
                    "--default-background-color=00000000",
                    "--virtual-time-budget=3000",
                    f"--screenshot={png}", hp.as_uri()], check=True, capture_output=True)
    im = Image.open(png).convert("RGB")
    assert im.size == (w, h), (name, im.size)
    dest = OUT / f"{name}.{fmt}"
    if fmt == "jpg":
        im.save(dest, quality=90, subsampling=0)
    else:
        im.save(dest, optimize=True)
    return dest


# ---------- 1. Foto de perfil ----------
def perfil(variant):
    dark = variant == "oscura"
    bg = INK if dark else PAPER
    icon = svg("toclex-icon-light.svg" if dark else "toclex-icon.svg", "ic")
    # El ícono mide 299.2x240: a 600 px de ancho su diagonal (770 px) cabe holgada en el círculo de 1080.
    # Se sube 8 px para compensar el peso visual del arco verde abajo.
    css = f"body{{background:{bg};display:flex;align-items:center;justify-content:center;}} .ic{{width:600px;height:auto;transform:translateY(-8px);}}"
    return render(f"perfil-toclex-{variant}", 1080, 1080, icon, css)


# ---------- 2. Destacadas de Instagram ----------
S = 'fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    # percha; el gancho en verde
    "colecciones": [
        ("fg", 'M200 168 L74 262 Q62 274 80 274 H320 Q338 274 326 262 Z'),
        ("ac", 'M174 118 a26 26 0 1 1 26 26 v24'),
    ],
    # bolsa de compra; las asas en verde
    "como-comprar": [
        ("fg", 'M108 156 H292 L280 318 Q279 330 266 330 H134 Q121 330 120 318 Z'),
        ("ac", 'M158 156 V128 a42 42 0 0 1 84 0 V156'),
    ],
    # cinta métrica; las marcas largas en verde
    "tallas": [
        ("fg", 'M70 150 H330 Q342 150 342 162 V238 Q342 250 330 250 H70 Q58 250 58 238 V162 Q58 150 70 150 Z'),
        ("fg", 'M132 150 V180 M244 150 V180'),
        ("ac", 'M104 150 V200 M188 150 V200 M272 150 V200'),
    ],
    # caja; la cinta en verde
    "envios": [
        ("fg", 'M200 84 L320 138 V262 L200 316 L80 262 V138 Z'),
        ("fg", 'M80 138 L200 192 L320 138 M200 192 V316'),
        ("ac", 'M140 111 L260 165'),
    ],
    # globo de chat; el corazón en verde
    "clientes": [
        ("fg", 'M100 100 H300 Q332 100 332 132 V246 Q332 278 300 278 H196 L138 322 V278 H100 Q68 278 68 246 V132 Q68 100 100 100 Z'),
        ("acf", 'M200 242 C160 216 146 192 146 172 C146 152 160 140 176 140 C188 140 196 147 200 156 C204 147 212 140 224 140 C240 140 254 152 254 172 C254 192 240 216 200 242 Z'),
    ],
    # camiseta; destello en verde
    "personaliza": [
        ("fg", 'M152 96 L96 120 L62 196 L110 216 L126 186 V318 H274 V186 L290 216 L338 196 L304 120 L248 96 Q200 136 152 96 Z'),
        ("acf", 'M200 196 L211 228 L243 240 L211 252 L200 284 L189 252 L157 240 L189 228 Z'),
    ],
}


ARGS = None


def icon_file(key, variant):
    """Busca el ícono ilustrado en --iconos: <clave>-<variante>.png o <clave>.png."""
    if not ARGS or not ARGS.iconos:
        return None
    d = pathlib.Path(ARGS.iconos)
    for n in (f"{key}-{variant}", key):
        for ext in (".png", ".webp", ".jpg"):
            if (d / (n + ext)).exists():
                return d / (n + ext)
    return None


def destacada(key, variant):
    dark = variant == "oscura"
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    parts = []
    for kind, d in ICONS[key]:
        if kind == "fg":
            parts.append(f'<path d="{d}" {S.format(c=fg)}/>')
        elif kind == "ac":
            parts.append(f'<path d="{d}" {S.format(c=LIME)}/>')
        else:
            parts.append(f'<path d="{d}" fill="{LIME}"/>')
    body = f'<svg class="ic" viewBox="0 0 400 400">{"".join(parts)}</svg>'
    ext = icon_file(key, variant)
    if ext:
        # Hueco del ícono: cuadro de 640 px centrado (cabe en el círculo de la destacada con margen).
        body = f'<img class="ic" src="{ext.resolve().as_uri()}">'
    css = f"body{{background:{bg};display:flex;align-items:center;justify-content:center;}} .ic{{width:640px;height:640px;object-fit:contain;}}"
    return render(f"destacada-{key}-{variant}", 1080, 1920, body, css)


# ---------- 3. Portada de Facebook (1640x624) ----------
# Zonas (px): franja segura central x 280-1360, y 132-492 (se ve en computador y en celular);
# esquina inferior izquierda (x<420, y>380) libre: ahí cae la foto de perfil en computador.
def facebook(fondo=None, foco="50% 50%"):
    if fondo:
        logo = svg("toclex-logo-light.svg", "logo")
        body = f"""
        <img class="bg" src="{pathlib.Path(fondo).resolve().as_uri()}"><div class="scrim"></div>
        <div class="panel"><div class="center">{logo}<div class="rule"></div><div class="slogan">Hazlo tuyo</div>
        <div class="web">toclex.com</div></div></div>"""
        css = f"""
        body{{background:{INK};position:relative;}}
        .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{foco};}}
        .scrim{{position:absolute;inset:0;background:radial-gradient(ellipse 700px 300px at 50% 50%, rgba(31,29,30,.86), rgba(31,29,30,.55) 70%, rgba(31,29,30,.25));}}
        .panel{{position:absolute;left:280px;top:132px;width:1080px;height:360px;}}
        .center{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;}}
        .logo{{width:580px;height:auto;}}
        .rule{{width:64px;height:5px;background:{LIME};margin:30px 0 20px;}}
        .slogan{{font-weight:600;font-size:34px;letter-spacing:.34em;text-transform:uppercase;color:{PAPER};padding-left:.34em;}}
        .web{{margin-top:16px;font-weight:500;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:#CFCFC9;padding-left:.22em;}}
        """
        return render("portada-facebook-toclex", 1640, 624, body, css, fmt="jpg")
    logo = svg("toclex-logo.svg", "logo")
    sw = "".join(f'<i style="background:{c}"></i>' for c in (INK, GRAPH, LIME))
    body = f"""
    <div class="v v1"></div><div class="v v2"></div><div class="h h1"></div><div class="h h2"></div>
    <div class="sw">{sw}</div>
    <div class="panel">
      <span class="lbl tl">Prendas personalizadas</span>
      <span class="lbl tr">toclex.com</span>
      <div class="center">{logo}<div class="rule"></div><div class="slogan">Hazlo tuyo</div></div>
      <span class="lbl br">@toclex.brand</span>
    </div>"""
    css = f"""
    body{{background:{PAPER};position:relative;}}
    .v,.h{{position:absolute;background:#C9C9C2;}}
    .v{{top:0;bottom:0;width:2px;}} .v1{{left:280px}} .v2{{left:1358px}}
    .h{{left:0;right:0;height:2px;}} .h1{{top:132px}} .h2{{top:490px}}
    .sw{{position:absolute;left:1360px;top:134px;width:280px;height:356px;display:flex;flex-direction:column;}}
    .sw i{{flex:1;display:block;}}
    .panel{{position:absolute;left:282px;top:134px;width:1076px;height:356px;}}
    .lbl{{position:absolute;font-size:21px;color:{GRAPH};}}
    .tl{{left:30px;top:28px}} .tr{{right:30px;top:28px}} .br{{right:30px;bottom:26px}}
    .center{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:34px;}}
    .logo{{width:580px;height:auto;}}
    .rule{{width:64px;height:5px;background:{LIME};margin:30px 0 20px;}}
    .slogan{{font-weight:600;font-size:34px;letter-spacing:.34em;text-transform:uppercase;color:{INK};padding-left:.34em;}}
    """
    return render("portada-facebook-toclex", 1640, 624, body, css)


# ---------- 4. Portada de WhatsApp Business (16:9, 1920x1080) ----------
# Contenido en la mitad superior-central (y 200-700); el tercio inferior queda libre por si la app
# pone la foto de perfil encima.
def whatsapp(fondo=None, foco="50% 50%"):
    logo = svg("toclex-logo-light.svg", "logo")
    bg = ""
    extra = ""
    if fondo:
        bg = f'<img class="bg" src="{pathlib.Path(fondo).resolve().as_uri()}"><div class="scrim"></div>'
        extra = f""".bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{foco};}}
        .scrim{{position:absolute;inset:0;background:radial-gradient(ellipse 900px 420px at 50% 42%, rgba(31,29,30,.86), rgba(31,29,30,.55) 70%, rgba(31,29,30,.3));}}"""
    body = f"""{bg}
    <div class="center">{logo}<div class="rule"></div><div class="slogan">Hazlo tuyo</div>
      <div class="sub">Escríbenos y armamos tu prenda</div></div>"""
    css = f"""
    body{{background:{INK};position:relative;}}
    {extra}
    .center{{position:absolute;left:0;right:0;top:0;height:880px;display:flex;flex-direction:column;align-items:center;justify-content:center;}}
    .logo{{width:900px;height:auto;}}
    .rule{{width:90px;height:7px;background:{LIME};margin:52px 0 32px;}}
    .slogan{{font-weight:600;font-size:50px;letter-spacing:.34em;text-transform:uppercase;color:{PAPER};padding-left:.34em;}}
    .sub{{margin-top:26px;font-weight:400;font-size:38px;color:#C4C4BF;}}
    """
    return render("portada-whatsapp-business-toclex", 1920, 1080, body, css, fmt="jpg")


# ---------- 5. Guías de plantilla (zonas marcadas) ----------
def guias():
    from PIL import ImageFont
    g = OUT / "plantillas"; g.mkdir(exist_ok=True)
    ft = ImageFont.truetype(str(pathlib.Path(FONT.replace("file:///", ""))), 26)
    red, blue, green = (230, 50, 50), (50, 110, 230), (60, 170, 60)

    # Facebook
    im = Image.new("RGB", (1640, 624), (60, 60, 60)); dr = ImageDraw.Draw(im)
    dr.text((20, 16), "FONDO IA 1640x624 a sangre: detalle hacia los bordes, centro calmo y oscuro", fill=green, font=ft)
    dr.rectangle((280, 132, 1360, 492), outline=red, width=4)
    dr.text((292, 140), "Franja segura (computador y celular): aquí va logo + HAZLO TUYO", fill=red, font=ft)
    dr.rectangle((265, 0, 1375, 623), outline=(240, 180, 40), width=2)
    dr.text((1100, 590), "Lo que muestra el celular", fill=(240, 180, 40), font=ft)
    dr.ellipse((40, 380, 400, 740), outline=blue, width=4)
    dr.text((30, 330), "Foto de perfil (libre)", fill=blue, font=ft)
    im.save(g / "guia-portada-facebook-1640x624.png")

    # WhatsApp
    im = Image.new("RGB", (1920, 1080), (60, 60, 60)); dr = ImageDraw.Draw(im)
    dr.text((24, 20), "FONDO IA 1920x1080 (16:9) a sangre: centro superior calmo y oscuro", fill=green, font=ft)
    dr.rectangle((420, 200, 1500, 700), outline=red, width=4)
    dr.text((432, 208), "Logo + HAZLO TUYO + frase", fill=red, font=ft)
    dr.rectangle((0, 760, 1919, 1079), outline=blue, width=3)
    dr.text((24, 770), "Tercio inferior: puede quedar tapado por la foto de perfil", fill=blue, font=ft)
    im.save(g / "guia-portada-whatsapp-1920x1080.png")

    # Destacada
    im = Image.new("RGB", (1080, 1920), (60, 60, 60)); dr = ImageDraw.Draw(im)
    dr.ellipse((0, 420, 1079, 1499), outline=blue, width=4)
    dr.text((24, 380), "Círculo que muestra el perfil", fill=blue, font=ft)
    dr.rectangle((220, 640, 860, 1280), outline=red, width=4)
    dr.text((232, 648), "Hueco del ícono 640x640", fill=red, font=ft)
    dr.text((24, 24), "Fondo liso #1F1D1E (oscura) o #F3F3EE (clara)", fill=green, font=ft)
    dr.text((24, 64), "Ícono IA: PNG cuadrado, fondo transparente", fill=green, font=ft)
    im.save(g / "guia-destacada-1080x1920.png")
    return [g / "guia-portada-facebook-1640x624.png", g / "guia-portada-whatsapp-1920x1080.png", g / "guia-destacada-1080x1920.png"]


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Kit de perfiles de redes de TOCLEX")
    ap.add_argument("--solo", choices=["perfil", "destacadas", "facebook", "whatsapp", "guias"], help="genera solo esa parte")
    ap.add_argument("--fondo-facebook", help="imagen de fondo para la portada de Facebook")
    ap.add_argument("--foco-facebook", default="50% 50%", help="punto de recorte CSS del fondo, ej. '50%% 30%%'")
    ap.add_argument("--fondo-whatsapp", help="imagen de fondo para la portada de WhatsApp Business")
    ap.add_argument("--foco-whatsapp", default="50% 50%")
    ap.add_argument("--iconos", help="carpeta con los íconos ilustrados: colecciones.png, como-comprar.png, tallas.png, envios.png, clientes.png, personaliza.png (o <clave>-oscura.png / <clave>-clara.png)")
    ARGS = ap.parse_args()
    run = lambda part: ARGS.solo in (None, part)
    files = []
    for v in ("oscura", "clara"):
        if run("perfil"):
            files.append(perfil(v))
        if run("destacadas"):
            for k in ICONS:
                files.append(destacada(k, v))
    if run("facebook"):
        old = OUT / "portada-facebook-toclex.png"
        if ARGS.fondo_facebook and old.exists():
            old.unlink()  # con foto se entrega en JPG
        elif not ARGS.fondo_facebook:
            (OUT / "portada-facebook-toclex.jpg").unlink(missing_ok=True)  # sin foto se entrega en PNG
        files.append(facebook(ARGS.fondo_facebook, ARGS.foco_facebook))
    if run("whatsapp"):
        files.append(whatsapp(ARGS.fondo_whatsapp, ARGS.foco_whatsapp))
    if run("guias"):
        files += guias()
    for f in files:
        print(f)
