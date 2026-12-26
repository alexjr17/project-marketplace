"""Simulaciones: recorte circular, 110 px, destacadas en círculo, franja segura de Facebook. Arma la hoja kit-redes.jpg."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(r"D:/laragon/www/project-marketplace/recursos/marca/redes")
NG = pathlib.Path(r"C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/ng")
FONT = r"D:/laragon/www/project-marketplace/recursos/colecciones/constructed-spirits/tools/fonts/Inter-Variable.ttf"
INK, PAPER, GRAPH = (31, 29, 30), (243, 243, 238), (116, 116, 116)
KEYS = ["colecciones", "como-comprar", "tallas", "envios", "clientes", "personaliza"]
NAMES = ["Colecciones", "Cómo comprar", "Tallas", "Envíos", "Clientes", "Personaliza"]


def circ(im, d, bg):
    im = im.resize((d, d), Image.LANCZOS)
    m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    m = m.resize((d, d), Image.LANCZOS)
    c = Image.new("RGB", (d, d), bg)
    c.paste(im, (0, 0), m)
    return c


def f(sz, w=500):
    ft = ImageFont.truetype(FONT, sz)
    try:
        ft.set_variation_by_axes([14, w])
    except Exception:
        pass
    return ft


W = 2400
sheet = Image.new("RGB", (W, 3000), (232, 232, 226))
d = ImageDraw.Draw(sheet)
y = 60
d.text((80, y), "TOCLEX · Kit de perfiles de redes", fill=INK, font=f(54, 700)); y += 110

# Perfiles: original, círculo 400, círculo 110
d.text((80, y), "Foto de perfil — original, recorte circular y a 110 px", fill=GRAPH, font=f(30)); y += 60
x = 80
for v in ("oscura", "clara"):
    im = Image.open(OUT / f"perfil-toclex-{v}.png").convert("RGB")
    sheet.paste(im.resize((400, 400), Image.LANCZOS), (x, y)); x += 430
    sheet.paste(circ(im, 400, (232, 232, 226)), (x, y)); x += 430
    sheet.paste(circ(im, 110, (232, 232, 226)), (x, y + 145)); x += 200
y += 460

# Destacadas
for v in ("oscura", "clara"):
    d.text((80, y), f"Destacadas de Instagram ({v}) — portada 9:16 y como se ve en el círculo", fill=GRAPH, font=f(30)); y += 60
    x = 80
    for k, n in zip(KEYS, NAMES):
        im = Image.open(OUT / f"destacada-{k}-{v}.png").convert("RGB")
        sheet.paste(im.resize((135, 240), Image.LANCZOS), (x, y))
        sq = im.crop((0, 420, 1080, 1500))
        sheet.paste(circ(sq, 160, (232, 232, 226)), (x + 150, y + 20))
        d.text((x + 150 + 80, y + 205), n, fill=INK, font=f(24), anchor="mt")
        x += 375
    y += 290

# Facebook con franjas
d.text((80, y), "Portada de Facebook 1640×624 — líneas: franja central de celular y zona de la foto de perfil", fill=GRAPH, font=f(30)); y += 60
fbp_ = OUT / "portada-facebook-toclex.png"
fb = Image.open(fbp_ if fbp_.exists() else OUT / "portada-facebook-toclex.jpg").convert("RGB")
fbp = fb.resize((1230, 468), Image.LANCZOS)
dd = ImageDraw.Draw(fbp)
s = 1230 / 1640
dd.rectangle((265 * s, 132 * s, 1375 * s, 492 * s), outline=(220, 40, 40), width=2)
dd.ellipse((40 * s, 380 * s, 400 * s, 740 * s), outline=(40, 90, 220), width=2)
sheet.paste(fbp, (80, y))
# simulación celular: recorte central 1250x624 (a 640x360 de 16:9 aprox)
mob = fb.crop((265, 0, 1375, 624)).resize((555, 312), Image.LANCZOS)
d.text((1380, y - 4), "Celular (recorte de los lados)", fill=GRAPH, font=f(24))
sheet.paste(mob, (1380, y + 34))
y += 500

d.text((80, y), "Portada de WhatsApp Business 1920×1080", fill=GRAPH, font=f(30)); y += 60
wa = Image.open(OUT / "portada-whatsapp-business-toclex.jpg").convert("RGB")
sheet.paste(wa.resize((960, 540), Image.LANCZOS), (80, y))
# simulación con foto de perfil encima, abajo al centro
wap = wa.resize((560, 315), Image.LANCZOS)
pr = circ(Image.open(OUT / "perfil-toclex-oscura.png").convert("RGB"), 110, (31, 29, 30))
ph = Image.new("RGB", (560, 420), (255, 255, 255)); ph.paste(wap, (0, 0)); mk = Image.new('L', (440, 440), 0); ImageDraw.Draw(mk).ellipse((0, 0, 439, 439), fill=255); ph.paste(pr, (225, 260), mk.resize((110, 110), Image.LANCZOS))
dph = ImageDraw.Draw(ph); dph.ellipse((223, 258, 337, 372), outline=(255, 255, 255), width=4)
d.text((1100, y - 4), "Simulación en el perfil (foto encima)", fill=GRAPH, font=f(24))
sheet.paste(ph, (1100, y + 34))
y += 600
sheet = sheet.crop((0, 0, W, y))
sheet.save(NG / "kit-redes.jpg", quality=88)
print(sheet.size)
