"""Contenido de marca TOCLEX antes del lanzamiento (28-dic-2026 a 11-ene-2027).

Arma cada pieza en HTML con el sistema de la marca (no el de una colección) y escribe
jobs.json para render.mjs. Después `python build.py --final` pasa los PNG a JPG numerados
en la carpeta de entrega y escribe PLAN.md con los textos.

Estilo de marca: Inter (la letra de la tienda), Charcoal #1F1D1E, Off-White #F3F3EE,
Graphite #747474 y Elegant Lime #ABD04C (brand board). Firma: el punto lima al final
del titular, la etiqueta con raya lima y la píldora lima del botón, como en toclex.com.
El eslogan sale de BrandIdentityService::SLOGAN (Configuración → General → Slogan).
"""
import os, re, json, html, sys

HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
ROOT = 'D:/laragon/www/project-marketplace'
OUTDIR = os.path.dirname(HERE)
CAP = 'file:///' + HERE + '/capturas/'
FOTO = 'file:///' + HERE + '/fotos/'
BRAND = 'file:///' + ROOT + '/web/public/brand/'
FONT = 'file:///' + ROOT + '/recursos/colecciones/constructed-spirits/tools/fonts/Inter-Variable.ttf'
HTML_DIR, PNG_DIR = HERE + '/html', HERE + '/png'

src = open(ROOT + '/api/app/Services/Settings/BrandIdentityService.php', encoding='utf-8').read()
SLOGAN = re.search(r"const SLOGAN\s*=\s*'([^']+)'", src).group(1)
SLOGAN_UP = SLOGAN.upper()

WA = '324 859 2330'
WEB = 'toclex.com'
PERS = 'toclex.com/personaliza'

INK, PAPER, GRAPH, LIME, STUDIO = '#1F1D1E', '#F3F3EE', '#747474', '#ABD04C', '#EBEBE7'
STUDIO_BG = 'radial-gradient(ellipse 75% 55% at 50% 58%, #F0F0EC 0%, #E6E6E2 100%)'

CSS = """
@font-face{font-family:'Inter';src:url('%(font)s');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{position:relative;font-family:'Inter';-webkit-font-smoothing:antialiased;background:%(bg)s;color:%(fg)s}
.abs{position:absolute;z-index:2}
.h{font-weight:900;letter-spacing:-.025em;word-spacing:.06em;line-height:.98}
.h .dot,.dot{color:%(lime)s}
.lbl{font-weight:600;text-transform:uppercase;letter-spacing:.24em;font-size:24px;display:flex;align-items:center;gap:22px;white-space:nowrap}
.lbl:before{content:'';width:64px;height:6px;border-radius:3px;background:%(lime)s;display:block}
.lbl.ink:before{background:%(ink)s}
.body{font-weight:450;line-height:1.32;letter-spacing:-.01em}
.pill{display:inline-flex;align-items:center;gap:18px;background:%(lime)s;color:%(ink)s;font-weight:700;border-radius:999px;white-space:nowrap;letter-spacing:-.01em}
.pill.out{background:transparent;border:3px solid currentColor;color:inherit}
.card{position:absolute;z-index:1;overflow:hidden;border-radius:44px;background:%(studio)s}
.card img{width:100%%;height:100%%;object-fit:cover;display:block}
.feather{position:absolute;display:block;z-index:1;
  -webkit-mask-image:linear-gradient(to right,transparent 0,#000 9%%,#000 91%%,transparent 100%%),linear-gradient(to bottom,transparent 0,#000 7%%,#000 93%%,transparent 100%%);
  -webkit-mask-composite:source-in;mask-composite:intersect}
.foot{position:absolute;z-index:3;display:flex;align-items:center;justify-content:space-between}
.foot img{height:46px;display:block}
.foot span{font-weight:600;font-size:22px;letter-spacing:.28em;text-transform:uppercase}
.num{display:inline-flex;align-items:center;justify-content:center;border-radius:50%%;background:%(lime)s;color:%(ink)s;font-weight:800}
"""

FIT = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-fit]').forEach(el=>{
const max=parseFloat(el.dataset.fit);let s=parseFloat(getComputedStyle(el).fontSize);
while(el.scrollWidth>max&&s>20){s-=2;el.style.fontSize=s+'px'}})});</script>"""

jobs, pieces = [], []


def page(folder, name, w, h, body, dark=False, bg=None):
    os.makedirs(f'{HTML_DIR}/{folder}', exist_ok=True)
    os.makedirs(f'{PNG_DIR}/{folder}', exist_ok=True)
    b = bg or (INK if dark else PAPER)
    css = CSS % {'font': FONT, 'w': w, 'h': h, 'bg': b, 'fg': PAPER if dark else INK, 'lime': LIME, 'ink': INK, 'studio': STUDIO}
    hp = f'{HTML_DIR}/{folder}/{name}.html'
    open(hp, 'w', encoding='utf-8').write(
        f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}{FIT}</body></html>")
    jobs.append({'html': hp, 'out': f'{PNG_DIR}/{folder}/{name}.png', 'w': w, 'h': h})


def esc(s):
    return html.escape(s)


def H(text, x, y, size, width, dot=True, color=None, align='left', fit=True):
    """Titular; '|' parte la línea. El punto final va en lima."""
    lines = text.split('|')
    out = []
    for i, l in enumerate(lines):
        t = esc(l)
        if dot and i == len(lines) - 1 and t[-1:] in '.?':
            t = t[:-1] + f"<span class='dot'>{t[-1]}</span>"
        out.append(f"<div {'data-fit=%d' % width if fit else ''} style='white-space:nowrap'>{t}</div>")
    col = f'color:{color};' if color else ''
    al = f'text-align:{align};width:{width}px;' if align != 'left' else ''
    return f"<div class='abs h' data-chk style='left:{x}px;top:{y}px;font-size:{size}px;{col}{al}'>{''.join(out)}</div>"


def L(text, x, y, color=None, size=24):
    col = f'color:{color};' if color else ''
    ink = ' ink' if color == INK else ''
    return f"<div class='abs lbl{ink}' data-chk style='left:{x}px;top:{y}px;font-size:{size}px;{col}'>{esc(text)}</div>"


def B(text, x, y, width, size=38, color=None, weight=450):
    col = f'color:{color};' if color else ''
    return f"<div class='abs body' data-chk style='left:{x}px;top:{y}px;width:{width}px;font-size:{size}px;font-weight:{weight};{col}'>{text}</div>"


def pill(text, x, y, size=34, out=False, arrow=True):
    a = " <span style='font-weight:600'>&rarr;</span>" if arrow else ''
    return f"<div class='abs pill{' out' if out else ''}' data-chk style='left:{x}px;top:{y}px;font-size:{size}px;padding:{int(size*.62)}px {int(size*1.1)}px'>{esc(text)}{a}</div>"


def foot(x, y, w, dark=False, right=None):
    logo = 'toclex-logo-light.png' if dark else 'toclex-logo.png'
    col = PAPER if dark else INK
    r = esc(right if right is not None else SLOGAN_UP)
    return f"<div class='foot' style='left:{x}px;top:{y}px;width:{w}px'><img src='{BRAND}{logo}' alt=''><span style='color:{col}'>{r}</span></div>"


def img(file, x, y, w, h, feather=True, pos='center'):
    if feather:
        return f"<img class='feather' src='{CAP}{file}' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos}' alt=''>"
    return f"<div class='card' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'><img src='{CAP}{file}' style='object-position:{pos}' alt=''></div>"


# Prenda dentro del recorte del editor (medido con PIL en k-negro.png): x 10–90 %, y 9.3–90.8 %. Recorte 1600×1839.
# Capturas del 27-dic: diseño en el pecho (borde superior a 8 cm bajo el cuello, 22 cm de ancho = frente mediano, talla L).
GX0, GX1, GY0, GY1, CROP_AR = .100, .900, .093, .908, 1600 / 1839


def hero(file, gw, gtop, cx=540):
    """La prenda ocupa gw px de ancho (65–80 % del lienzo) con su cuello en gtop."""
    wel = gw / (GX1 - GX0)
    hel = wel / CROP_AR
    left = cx - (GX0 + GX1) / 2 * wel
    top = gtop - GY0 * hel
    return img(file, int(left), int(top), int(wel), int(hel)), int(top + GY1 * hel)


def phone(file, x, y, w, crop_h=None):
    """Captura del celular dentro de un marco simple (la tienda real)."""
    h = int(w * 2796 / 1290) if crop_h is None else crop_h
    return (f"<div class='abs' style='left:{x}px;top:{y}px;width:{w + 28}px;height:{h + 28}px;border-radius:64px;background:{INK};padding:14px;"
            f"box-shadow:0 40px 80px rgba(0,0,0,.28)'><div style='width:{w}px;height:{h}px;border-radius:52px;overflow:hidden'>"
            f"<img src='{CAP}{file}' style='width:100%;display:block' alt=''></div></div>")


def foto(file, x, y, w, h, pos='center', radius=0, shadow=False):
    """Foto de marca (fotos/, 4:5) en una caja: object-fit cover, sin deformar."""
    sh = ';box-shadow:0 30px 70px rgba(0,0,0,.28)' if shadow else ''
    return (f"<div style='position:absolute;z-index:0;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;border-radius:{radius}px{sh}'>"
            f"<img src='{FOTO}{file}' style='width:100%;height:100%;object-fit:cover;object-position:{pos};display:block' alt=''></div>")


REDES = 'toclex.com/redes'   # página de la tienda con las redes y el WhatsApp (la misma del QR de la tarjeta del empaque)
SVG_REDES = {
    'Instagram': "<rect x='3' y='3' width='18' height='18' rx='5.2' fill='none' stroke='C' stroke-width='1.9'/><circle cx='12' cy='12' r='4.3' fill='none' stroke='C' stroke-width='1.9'/><circle cx='17.3' cy='6.7' r='1.25' fill='C'/>",
    'Facebook': "<circle cx='12' cy='12' r='9.2' fill='none' stroke='C' stroke-width='1.9'/><path d='M13.1 20.8v-6.6h2.2l.35-2.6H13.1V9.9c0-.75.22-1.27 1.3-1.27h1.38V6.3a18 18 0 0 0-2-.1c-2 0-3.35 1.2-3.35 3.43v1.95H8.2v2.6h2.23v6.6' fill='C'/>",
    'WhatsApp': "<path d='M3.6 20.4l1.25-4.3A8.6 8.6 0 1 1 8 19.2z' fill='none' stroke='C' stroke-width='1.9' stroke-linejoin='round'/><path d='M9.3 7.9c.3 0 .5 0 .7.5l.7 1.6c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .5.4.7 1 1.4 1.7 1.9.5.4 1 .6 1.3.7.2.1.4 0 .5-.1l.6-.7c.2-.2.4-.2.6-.1l1.5.7c.3.1.4.3.4.5 0 .9-.7 1.7-1.6 1.8-1.4.2-3.3-.6-4.8-2.1-1.4-1.4-2.3-3.1-2.2-4.4.1-.9.7-1.6 1.2-1.6z' fill='C'/>",
}


def redes_row(y, color=INK, size=60, gap=34, x=None, label=True):
    """Fila de íconos de las redes que la marca tiene configuradas (con su nombre debajo si label)."""
    cells = []
    for k, v in SVG_REDES.items():
        svg = v.replace("'C'", "'%s'" % color)
        name = f"<span style='font-weight:600;font-size:20px;letter-spacing:.02em;color:{color}'>{k}</span>" if label else ''
        cells.append(f"<div style='display:flex;flex-direction:column;align-items:center;gap:8px'>"
                     f"<svg viewBox='0 0 24 24' width='{size}' height='{size}'>{svg}</svg>{name}</div>")
    pos = f'left:{x}px;' if x is not None else f'left:0;width:{W}px;justify-content:center;'
    return f"<div class='abs' data-chk style='{pos}top:{y}px;display:flex;gap:{gap}px'>{''.join(cells)}</div>"


def logo(x, y, w, light=False):
    f = 'toclex-logo-light.png' if light else 'toclex-logo.png'
    return f"<img class='abs' src='{BRAND}{f}' style='left:{x}px;top:{y}px;width:{w}px' alt='TOCLEX'>"


def prenda(file, x, y, w, z=1):
    """Camiseta real recortada sin fondo (fotos/prenda-*.png, 1305 × 1533) con sombra suave propia."""
    return (f"<img src='{FOTO}{file}' style='position:absolute;z-index:{z};left:{x}px;top:{y}px;width:{w}px;"
            f"filter:drop-shadow(0 26px 26px rgba(31,29,30,.28)) drop-shadow(0 4px 6px rgba(31,29,30,.18))' alt=''>")


def scrim(y, h, frm, to, z=1):
    """Degradado para leer texto sobre la foto (va donde no hay caras ni estampado)."""
    return f"<div style='position:absolute;z-index:{z};left:0;right:0;top:{y}px;height:{h}px;background:linear-gradient(to bottom,{frm},{to})'></div>"


def icon(x, y, h, light=False, opacity=1):
    f = 'toclex-icon-light.png' if light else 'toclex-icon.png'
    return f"<img class='abs' src='{BRAND}{f}' style='left:{x}px;top:{y}px;height:{h}px;opacity:{opacity}' alt=''>"


W, FH, SH = 1080, 1350, 1920
M = 72

# ---------------------------------------------------------------- diseños de ejemplo para la prenda (ejemplos/)
# El texto va como gráfico en la camiseta: interletrado abierto lo justo (+0.01em) para que no se monten
# H-A, L-O ni 2-0-2-7 (con -0.055em se pegaban). El eslogan sale de la configuración, una palabra por línea.
# Fondo transparente; render.mjs los saca con omitBackground y `python build.py --ejemplos` los recorta.
EJ_DIR = HERE + '/ejemplos'
EJ_LS = '0.01em'


def ejemplo(name, text_html, fg, size, w, h):
    hp = f'{EJ_DIR}/{name}.html'
    open(hp, 'w', encoding='utf-8').write(
        f"<!doctype html><html><head><meta charset='utf-8'><style>@font-face{{font-family:I;src:url('{FONT}');font-weight:100 900}}"
        f"html,body{{margin:0;background:transparent;width:{w}px;height:{h}px}}"
        f"div{{font-family:I;font-weight:900;color:{fg};font-size:{size}px;letter-spacing:{EJ_LS};line-height:.86;text-align:center;"
        f"position:absolute;left:0;right:0;top:50%;transform:translateY(-50%)}}span{{color:{LIME}}}</style></head>"
        f"<body><div>{text_html}</div></body></html>")
    jobs.append({'html': hp, 'out': f'{EJ_DIR}/{name}.png', 'w': w, 'h': h, 'transparent': True})


_words = SLOGAN_UP.rstrip('.').split()
SLOGAN_ART = '<br>'.join(esc(x) for x in _words) + '<span>.</span>'
ejemplo('dhazlo', SLOGAN_ART, PAPER, 400, 1700, 1100)
ejemplo('dhazlo-osc', SLOGAN_ART, INK, 400, 1700, 1100)
ejemplo('d2027', '2027<span>.</span>', PAPER, 560, 1900, 900)
ejemplo('d2027-osc', '2027<span>.</span>', INK, 560, 1900, 900)
# Un logo de grupo (el escudo de un parche de amigos) para la camiseta de «tu logo» de la 01/2.
open(f'{EJ_DIR}/dparche.html', 'w', encoding='utf-8').write(
    f"<!doctype html><html><head><meta charset='utf-8'><style>@font-face{{font-family:I;src:url('{FONT}');font-weight:100 900}}"
    f"html,body{{margin:0;background:transparent;width:1200px;height:1200px}}"
    f".s{{position:absolute;left:60px;top:60px;width:1080px;height:1080px;border-radius:50%;border:54px solid {INK};box-sizing:border-box;"
    f"display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:I;color:{INK};text-align:center}}"
    f".a{{font-weight:700;font-size:74px;letter-spacing:.22em;margin-left:.22em}}.b{{font-weight:900;font-size:250px;line-height:.84;letter-spacing:{EJ_LS};margin:34px 0 30px}}"
    f".b span{{color:{LIME}}}</style></head><body><div class='s'><div class='a'>LOS DE</div><div class='b'>SIEM<br>PRE<span>.</span></div>"
    f"<div class='a'>EL PARCHE</div></div></body></html>")
jobs.append({'html': f'{EJ_DIR}/dparche.html', 'out': f'{EJ_DIR}/dparche.png', 'w': 1200, 'h': 1200, 'transparent': True})


def recortar_ejemplos():
    """Recorta cada ejemplo a su tinta con un margen del 3 % (así su caja en la prenda es la del diseño)."""
    from PIL import Image
    for n in ('dhazlo', 'dhazlo-osc', 'd2027', 'd2027-osc', 'dparche'):
        im = Image.open(f'{EJ_DIR}/{n}.png').convert('RGBA')
        x0, y0, x1, y1 = im.getchannel('A').getbbox()
        m = int(max(x1 - x0, y1 - y0) * .03)
        im.crop((x0 - m, y0 - m, x1 + m, y1 + m)).save(f'{EJ_DIR}/{n}.png')
        print(n, im.size, '->', (x1 - x0 + 2 * m, y1 - y0 + 2 * m))


if '--ejemplos' in sys.argv:
    recortar_ejemplos()
    sys.exit()

# ---------------------------------------------------------------- 01 · Somos TOCLEX (carrusel)
f = '01-somos-toclex'
# Lámina 1 (portada del perfil): la marca manda. Arriba, en Off-White, «Hola, somos» y el logo oficial grande
# (isotipo con el arco lima + TOCLEX); abajo la pareja de la cabeza a la cadera, con «HAZLO TUYO.» en el pecho.
page(f, '1', W, FH, bg=PAPER, body=
     H('Hola, somos', M, 70, 76, 936, dot=False)
     + logo(M, 168, 936)
     + B('Suéteres y prendas con tu diseño.', M, 380, 936, 40, color=GRAPH, weight=500)
     + foto('01-somos-toclex.jpg', 0, 470, W, 880, pos='50% 40%'))
# Lámina 2: tres camisetas reales recortadas (blanca, negra y beige teñida como en la app), cada una con un ejemplo
# distinto estampado en local a su tamaño real (22 cm, borde a 8 cm del cuello): un logo, la frase y una fecha.
page(f, '2', W, FH, bg=STUDIO_BG, body=
     H('Tú traes|la idea.', M, 80, 112, 936)
     + B('Tu frase, tu foto o tu logo, en la prenda que elijas.', M, 318, 640, 38, color=GRAPH, weight=500)
     + prenda('prenda-blanca-parche.png', -150, 540, 540, z=1)
     + prenda('prenda-beige-2027.png', 690, 540, 540, z=1)
     + prenda('prenda-negra-hazlo.png', 190, 440, 700, z=2)
     + foot(M, 1270, 936))
page(f, '3', W, FH, bg=LIME, body=
     icon(470, 250, 860, opacity=.13)
     + L('Lo que viene', M, 96, color=INK)
     + H('Y viene|lo nuestro.', M, 156, 128, 936, dot=False)
     + B('Estamos terminando nuestra primera colección de diseños propios.', M, 440, 820, 48, weight=500)
     + B('Síguenos para verla primero.', M, 640, 820, 48, weight=800)
     + f"<div class='abs' style='left:{M}px;top:860px'><div class='pill' style='background:{INK};color:{PAPER};font-size:40px;padding:26px 46px'>{REDES}</div></div>"
     + redes_row(990, INK, 56, 40, x=M + 14)
     + foot(M, 1262, 936))

# ---------------------------------------------------------------- 03 · Año nuevo
f = '03-ano-nuevo'
# Valentina en la playa con la camiseta «2027.». El texto va en el cielo de la izquierda (la cara
# queda libre) y el botón sobre la arena y el jean, lejos del estampado.
page(f, 'post', W, FH, bg=INK, body=
     foto('03-ano-nuevo.jpg', 0, 0, W, FH)
     + L('Feliz año nuevo', 52, 56, color=INK, size=20)
     + H('Estrena|el año con|tu diseño.', 52, 104, 62, 360, color=INK)
     + scrim(1110, 240, 'rgba(31,29,30,0)', 'rgba(31,29,30,.55)')
     + f"<div class='abs' style='left:0;width:{W}px;top:1236px;text-align:center'><div class='pill' style='font-size:34px;padding:22px 40px'>{PERS} &rarr;</div></div>")
# Historia: no repite el post. Otro encuadre (el pecho con «2027.», sin la cara) y una pregunta para que respondan:
# el sticker de pregunta va sobre la parte baja de la foto (el jean y el ruedo, lejos del estampado).
page(f, 'historia', W, SH, bg=PAPER, body=
     L('Feliz año nuevo', M, 262)
     + H('¿Qué vas a|estrenar en 2027?', M, 314, 100, 936)
     + f"<div style='position:absolute;z-index:0;left:60px;top:560px;width:960px;height:900px;overflow:hidden;border-radius:44px;box-shadow:0 30px 70px rgba(0,0,0,.28)'>"
       f"<img src='{FOTO}03-ano-nuevo.jpg' style='position:absolute;left:-146px;top:-500px;width:1211px;display:block' alt=''></div>"
     + B('Cuéntanos aquí abajo y te ayudamos a hacerlo.', M, 1484, 936, 36, weight=600)
     + f"<div class='abs' style='left:{M}px;top:1556px'><div class='pill' style='font-size:32px;padding:20px 38px'>{PERS} &rarr;</div></div>")

# ---------------------------------------------------------------- 04 · Cómo pedir (carrusel)
f = '04-como-pedir'
page(f, '1', W, FH, dark=True, body=
     L('Cómo pedir', M, 84, color=LIME)
     + H('Pedir tu suéter|es así de fácil.', M, 140, 104, 936)
     + phone('personaliza.png', 590, 420, 400, 866)
     + B('<b>1.</b> En la web<br><b>2.</b> Por WhatsApp', M, 520, 470, 46, weight=500)
     + B('Desliza para ver cómo.', M, 720, 470, 34, color='#A9A9A2')
     + foot(M, 1262, 470, dark=True, right=''))
page(f, '2', W, FH, bg=PAPER, body=
     f"<div class='abs num' style='left:{M}px;top:84px;width:84px;height:84px;font-size:44px'>1</div>"
     + H('En la web.', M, 196, 112, 520)
     + B(f'Entra a <b>{WEB}</b>, elige la prenda y el color, sube tu diseño y mira el precio al momento.', M, 330, 470, 38)
     + phone('m-editor-listo.png', 590, 200, 400, 866)
     + foot(M, 1262, 470, right=''))
page(f, '3', W, FH, dark=True, body=
     f"<div class='abs num' style='left:{M}px;top:84px;width:84px;height:84px;font-size:44px'>2</div>"
     + H('Por|WhatsApp.', M, 196, 140, 936)
     + B('Mándanos tu idea, tu foto o tu logo y la armamos contigo.', M, 500, 820, 46, color='#DCDCD5')
     + f"<div class='abs' style='left:{M}px;top:740px'><div class='pill' style='font-size:64px;padding:34px 60px;letter-spacing:-.02em'>{WA}</div></div>"
     + B('Escríbenos con una foto de lo que quieres.', M, 930, 820, 34, color='#A9A9A2')
     + foot(M, 1262, 936, dark=True))
page(f, '4', W, FH, bg=LIME, body=
     f"<div class='abs num' style='left:{M}px;top:84px;width:84px;height:84px;font-size:44px;background:{INK};color:{LIME}'>3</div>"
     + H('Pagas en|dos partes.', M, 196, 140, 936, dot=False)
     + f"<div class='abs' style='left:{M}px;top:540px;display:flex;gap:24px'>"
       f"<div style='width:456px;height:470px;border-radius:44px;background:{INK};color:{PAPER};padding:48px;display:flex;flex-direction:column;justify-content:space-between'><div class='h' style='font-size:170px'>50<span style='font-size:110px'>%</span></div><div class='body' style='font-size:42px;font-weight:600'>para empezar<br>tu pedido</div></div>"
       f"<div style='width:456px;height:470px;border-radius:44px;background:{PAPER};color:{INK};padding:48px;display:flex;flex-direction:column;justify-content:space-between'><div class='h' style='font-size:170px'>50<span style='font-size:110px'>%</span></div><div class='body' style='font-size:42px;font-weight:600'>cuando lo<br>recibes</div></div></div>"
     + B('Guarda este post para cuando lo necesites.', M, 1080, 900, 36, weight=600)
     + foot(M, 1262, 936))
# Historia: la ficha de la destacada «Cómo comprar» (los tres pasos de un vistazo), sin repetir la captura del celular.
def paso(n, t, d, y):
    return (f"<div class='abs' style='left:{M}px;top:{y}px;width:936px;display:flex;gap:34px;align-items:flex-start'>"
            f"<div class='num' style='flex:none;width:96px;height:96px;font-size:50px'>{n}</div><div>"
            f"<div class='h' style='font-size:64px'>{t}</div><div class='body' style='font-size:38px;color:#CFCFC8;margin-top:12px'>{d}</div></div></div>")


page(f, 'historia', W, SH, dark=True, body=
     L('Cómo pedir', M, 260, color=LIME)
     + H('¿Cómo pido|mi suéter?', M, 316, 118, 936)
     + paso(1, 'En la web', f'Entra a <b style="color:{PAPER}">{PERS}</b>, sube tu diseño y mira el precio.', 640)
     + paso(2, 'Por WhatsApp', f'Escríbenos al <b style="color:{PAPER}">{WA}</b> con tu idea.', 900)
     + paso(3, 'Pagas en dos partes', '50 % para empezar y 50 % cuando lo recibes.', 1160)
     + B('¿Dudas? Pregúntanos aquí abajo.', M, 1450, 936, 40, weight=700)
     + foot(M, 1540, 936, dark=True))

# ---------------------------------------------------------------- 05 · La tela (carrusel)
f = '05-la-tela'
# Lámina 1: la camiseta blanca real recortada con «HAZLO TUYO.» estampado y, pegado a ella, el pecho ampliado
# (rotulado «Detalle») donde se ve la tinta sobre el tejido del algodón.
page(f, '1', W, FH, bg=STUDIO_BG, body=
     L('Lo que no se ve', M, 84)
     + H('¿De qué está|hecho tu suéter?', M, 140, 104, 936)
     + prenda('prenda-blanca-hazlo.png', 10, 410, 720, z=1)
     + f"<div style='position:absolute;z-index:2;left:620px;top:840px;width:400px;height:400px;border-radius:50%;overflow:hidden;"
       f"border:10px solid {PAPER};box-shadow:0 24px 50px rgba(31,29,30,.30)'><img src='{FOTO}detalle-tela.jpg' style='width:100%;height:100%;object-fit:cover;display:block' alt=''></div>"
     + f"<div class='abs' style='left:700px;top:1250px;z-index:3'><div class='pill' style='font-size:26px;padding:12px 26px;background:{INK};color:{PAPER}'>Detalle de la tela</div></div>"
     + icon(W - M - 70, 84, 56))
page(f, '2', W, FH, dark=True, body=
     H('100 %|algodón.', M, 96, 172, 936)
     + B('Tela hecha en Colombia, suave y fresca para el día a día.', M, 470, 820, 44, color='#DCDCD5')
     + f"<div class='abs' style='left:{M}px;top:650px;width:936px;display:grid;grid-template-columns:1fr 1fr;gap:24px'>"
       f"<div style='border-radius:40px;background:#2B292A;padding:48px 44px'><div class='lbl' style='font-size:22px;color:{LIME}'>Suéter básico</div><div class='h' style='font-size:84px;margin-top:30px'>100 %<br>algodón</div></div>"
       f"<div style='border-radius:40px;background:#2B292A;padding:48px 44px'><div class='lbl' style='font-size:22px;color:{LIME}'>Suéter oversize</div><div class='h' style='font-size:84px;margin-top:30px'>Algodón<br>de 230 g</div></div></div>"
     + B('Buzos e hoodies: 80 % algodón y 20 % poliéster.', M, 1118, 936, 32, color='#A9A9A2')
     + foot(M, 1262, 936, dark=True))
CARE = [
    ('Al revés', "<svg viewBox='0 0 100 100'><path d='M22 30 L36 18 L64 18 L78 30 L70 42 L64 38 L64 82 L36 82 L36 38 L30 42 Z' fill='none' stroke='%s' stroke-width='5' stroke-linejoin='round'/><path d='M50 46 v22 M40 58 l10 10 l10 -10' fill='none' stroke='%s' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/></svg>"),
    ('Agua a 30 °C', "<svg viewBox='0 0 100 100'><path d='M14 30 L22 80 L78 80 L86 30' fill='none' stroke='%s' stroke-width='5' stroke-linejoin='round'/><path d='M14 34 q9 -8 18 0 t18 0 t18 0 t18 0' fill='none' stroke='%s' stroke-width='5'/><text x='50' y='68' text-anchor='middle' font-family='Inter' font-weight='800' font-size='24' fill='%s'>30</text></svg>"),
    ('Sin blanqueador', "<svg viewBox='0 0 100 100'><path d='M50 16 L88 82 L12 82 Z' fill='none' stroke='%s' stroke-width='5' stroke-linejoin='round'/><path d='M22 22 L78 86 M78 22 L22 86' stroke='%s' stroke-width='5' stroke-linecap='round'/></svg>"),
    ('Sin secadora', "<svg viewBox='0 0 100 100'><rect x='16' y='16' width='68' height='68' rx='6' fill='none' stroke='%s' stroke-width='5'/><circle cx='50' cy='50' r='24' fill='none' stroke='%s' stroke-width='5'/><path d='M12 12 L88 88 M88 12 L12 88' stroke='%s' stroke-width='5' stroke-linecap='round'/></svg>"),
    ('No planches el estampado', "<svg viewBox='0 0 100 100'><path d='M20 70 L30 36 L76 36 Q86 36 86 50 L86 70 Z' fill='none' stroke='%s' stroke-width='5' stroke-linejoin='round'/><circle cx='56' cy='58' r='4' fill='%s'/><path d='M14 20 L88 86' stroke='%s' stroke-width='5' stroke-linecap='round'/></svg>"),
]


def care_grid(x, y, w, color, cols=2, size=40):
    cells = []
    for label, svg in CARE:
        s = svg.replace('%s', color)
        cells.append(f"<div style='display:flex;align-items:center;gap:26px'><div style='width:150px;height:150px;flex:none'>{s}</div>"
                     f"<div class='body' style='font-size:{size}px;font-weight:600;line-height:1.12'>{esc(label)}</div></div>")
    return f"<div class='abs' data-chk style='left:{x}px;top:{y}px;width:{w}px;display:grid;grid-template-columns:repeat({cols},1fr);gap:60px 30px'>{''.join(cells)}</div>"


page(f, '3', W, FH, bg=PAPER, body=
     H('Así te dura|más.', M, 96, 140, 936)
     + B('Cinco cuidados y tu suéter queda como nuevo por más tiempo.', M, 400, 820, 40, color=GRAPH)
     + care_grid(M, 560, 936, INK, size=44)
     + foot(M, 1262, 936))

# ---------------------------------------------------------------- 06 · Tallas (historias)
f = '06-tallas'
SIZES = [('S', 91, 70, 44, 20), ('M', 97, 72, 47, 21), ('L', 104, 74, 50, 22), ('XL', 112, 76, 53, 23)]
rows = ''.join(
    f"<tr><td class='t'>{s}</td><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for s, a, b, c, d in SIZES)
table = (f"<style>table{{border-collapse:separate;border-spacing:0 14px;width:100%}}th{{font-weight:600;font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:{GRAPH};text-align:center;padding-bottom:4px}}"
         f"td{{background:#FFFFFF;font-weight:700;font-size:54px;text-align:center;padding:26px 0;letter-spacing:-.02em}}td:first-child{{border-radius:28px 0 0 28px}}td:last-child{{border-radius:0 28px 28px 0}}"
         f"td.t{{background:{INK};color:{LIME};font-weight:900}}</style>"
         f"<table><tr><th>Talla</th><th>Pecho</th><th>Largo</th><th>Hombros</th><th>Manga</th></tr>{rows}</table>")
page(f, '1', W, SH, bg=PAPER, body=
     L('Guía de tallas · suéter básico', M, 260)
     + H('¿Qué talla|soy?', M, 320, 150, 936, dot=True)
     + f"<div class='abs' data-chk style='left:{M}px;top:690px;width:936px'>{table}</div>"
     + B('Medidas de la prenda en centímetros. <b>Truco:</b> mide un suéter que te quede bien y compara.', M, 1330, 936, 38)
     + foot(M, 1500, 936))
page(f, '2', W, SH, dark=True, body=
     H('¿Dudas con|tu talla?', M, 300, 140, 936)
     + B('Escríbenos tu estatura y cómo te gusta que te quede. Te ayudamos a elegir.', M, 620, 900, 46, color='#DCDCD5')
     + f"<div class='abs' style='left:{M}px;top:1290px'><div class='pill' style='font-size:44px;padding:28px 50px'>WhatsApp {WA}</div></div>")

# ---------------------------------------------------------------- 07 · Ya casi (insinuación)
f = '07-ya-casi'
# Las manos cerrando el empaque V1 Económica (papel seda blanco con el sello, bolsa negra con el sticker y la tarjeta; sin caras). La foto arriba, limpia; abajo una
# franja oscura con el titular, el texto y el botón (nada encima de la prenda).
page(f, 'post', W, FH, dark=True, body=
     foto('07-ya-casi.jpg', 0, 0, W, 880, pos='50% 46%')
     + L('Primera colección', M, 916, color=LIME)
     + H('Ya casi está.', M, 962, 112, 936)
     + B('Nuestra primera colección de diseños propios sale en unos días.', M, 1086, 760, 34, color='#E4E4DE', weight=500)
     + f"<div class='abs' style='left:{M}px;top:1196px'><div class='pill' style='font-size:34px;padding:22px 40px'>Escribe AVÍSAME al {WA}</div></div>"
     + icon(W - M - 52, 1210, 50, light=True))
page(f, 'historia', W, SH, dark=True, body=
     L('Primera colección', M, 262, color=LIME)
     + H('Ya casi está.', M, 312, 132, 936)
     + B('Sale en unos días. Escríbenos <b style="color:#F3F3EE">AVÍSAME</b> y te la mostramos primero.', M, 460, 936, 42, color='#C9C9C2', weight=500)
     + f"<div class='abs' style='left:{M}px;top:600px'><div class='pill' style='font-size:42px;padding:26px 48px'>WhatsApp {WA}</div></div>"
     + foto('07-ya-casi.jpg', 60, 760, 960, 1200, radius=44))

# ---------------------------------------------------------------- 08 · Esta semana (historia del domingo)
f = '08-esta-semana'
page(f, 'historia', W, SH, bg=LIME, body=
     icon(240, 560, 1100, opacity=.12)
     + L('Primera colección', M, 260, color=INK)
     + H('Esta|semana.', M, 320, 230, 936, dot=False)
     + B('Nuestra primera colección de diseños propios sale en los próximos días.', M, 840, 900, 52, weight=500)
     + B('¿Te avisamos? Vota aquí abajo.', M, 1040, 900, 44, weight=800)
     + foot(M, 1500, 936))

# ---------------------------------------------------------------- 01 historia (somos)
f = '01-somos-toclex'
# Historia: no repite la foto del post. La marca sola en grande sobre Charcoal (isotipo de fondo), qué hacemos,
# lo que viene y a dónde seguirnos.
page(f, 'historia', W, SH, dark=True, body=
     icon(300, 980, 900, light=True, opacity=.07)
     + H('Hola, somos', M, 262, 70, 936, dot=False, color=PAPER)
     + logo(M, 352, 936, light=True)
     + B('Hacemos suéteres y prendas con tu diseño.', M, 680, 900, 62, color=PAPER, weight=600)
     + B('Y estamos por sacar nuestra primera colección.', M, 900, 900, 62, color=LIME, weight=700)
     + f"<div class='abs' style='left:{M}px;top:1300px'><div class='pill' style='font-size:42px;padding:26px 48px'>Síguenos en {REDES}</div></div>"
     + redes_row(1440, PAPER, 64, 60, x=M + 10))

# ---------------------------------------------------------------- 02 · portada del reel
f = '02-reel-personaliza'
page(f, 'portada', W, FH, dark=True, body=
     L('En toclex.com', M, 84, color=LIME)
     + H('Diseña tu suéter|en 3 pasos.', M, 140, 104, 936)
     + img('k-negro-hazlo-guias.png', 90, 390, 900, 920, feather=False))

json.dump(jobs, open(HERE + '/jobs.json', 'w', encoding='utf-8'), indent=1)
print(len(jobs), 'páginas · eslogan:', SLOGAN_UP)

# ================================================================ entrega: JPG numerados + PLAN.md
FINAL = [
    # carpeta, fecha, día, D-n, hora, redes, formato, objetivo, archivos [(png, jpg)], caption, estado de WhatsApp
    ('01-mar-29-dic-somos-toclex', '29 dic 2026', 'martes', 'D-17', '18:30',
     'Instagram (feed + historia), Facebook (feed + historia), TikTok (fotos), WhatsApp (estado)',
     'Carrusel 4:5 de 3 láminas + historia 9:16',
     'Presentar la marca: quién es, qué hace, y dejar sembrado que viene algo propio. Es el primer post: el que verá cualquiera que llegue al perfil. La lámina 2 muestra tres camisetas reales (blanca, negra y beige) con tres ejemplos distintos: un logo, la frase y una fecha. La historia no repite el post: es la marca en grande sobre Charcoal, lo que viene y a dónde seguirnos (toclex.com/redes con los íconos).',
     [('01-somos-toclex/1.png', '1-carrusel.jpg'), ('01-somos-toclex/2.png', '2-carrusel.jpg'), ('01-somos-toclex/3.png', '3-carrusel.jpg'), ('01-somos-toclex/historia.png', '4-historia-y-estado.jpg')],
     f"""Hola, somos TOCLEX.
Hacemos suéteres y prendas con tu diseño: tu frase, tu foto o tu logo, en la prenda que elijas.
Y estamos terminando nuestra primera colección de diseños propios. Síguenos para verla primero.
Pide el tuyo en {PERS} o por WhatsApp al {WA}. {SLOGAN_UP}.

#TOCLEX #HazloTuyo #Sincelejo #Sucre #RopaPersonalizada""",
     f"Hola, somos TOCLEX. Suéteres y prendas con tu diseño. Escríbenos por aquí y te ayudamos con el tuyo. {SLOGAN_UP}."),
    ('02-mie-30-dic-reel-personaliza', '30 dic 2026', 'miércoles', 'D-16', '18:30',
     'Instagram (reel), TikTok, Facebook (reel), WhatsApp (estado)',
     'Reel 9:16 de 15 s (sin voz) + portada 4:5',
     'Mostrar lo que nadie más tiene en la zona: diseñas tu suéter en la web y lo ves en 3D antes de comprar. Es la pieza para TikTok y la que trae visitas a /personaliza.',
     [('02-reel-personaliza/portada.png', '2-portada-reel.jpg')],
     f"""¿Y si tu próximo suéter lo diseñas tú?
En {PERS} eliges la prenda y el color, subes tu imagen o tu frase y lo ves en 3D antes de comprar. El precio sale al momento.
Diseña el tuyo: el link está en el perfil.

#TOCLEX #HazloTuyo #SueterPersonalizado #Sincelejo""",
     f"Así diseñas tu suéter en toclex.com: eliges prenda y color, subes tu diseño y lo ves en 3D. Pruébalo en {PERS}"),
    ('03-vie-1-ene-ano-nuevo', '1 ene 2027 (festivo)', 'viernes', 'D-14', '17:00',
     'Instagram (feed + historia), Facebook (feed + historia), TikTok (foto), WhatsApp (estado)',
     'Post 4:5 + historia 9:16',
     'Saludo de año con producto: el propósito de año nuevo llevado a una prenda propia. Tarde del festivo, cuando la gente ya está en el celular. La historia no repite el post: otro encuadre (el pecho con «2027.», sin la cara) y el sticker de pregunta de Instagram «¿Qué vas a estrenar en 2027?» sobre la parte baja de la foto (jean y ruedo, lejos del estampado).',
     [('03-ano-nuevo/post.png', '1-post.jpg'), ('03-ano-nuevo/historia.png', '2-historia-y-estado.jpg')],
     f"""Feliz 2027 de parte de TOCLEX.
Si este año arrancas con algo nuevo, que se note también en lo que te pones: sube tu frase o tu imagen en {PERS} y mira en 3D cómo queda tu suéter.
Gracias por estar aquí desde el principio. {SLOGAN_UP}.

#TOCLEX #HazloTuyo #Feliz2027 #Sincelejo""",
     f"¡Feliz 2027! Que este año lo que te pongas diga algo de ti. Diseña tu suéter en {PERS}"),
    ('04-lun-4-ene-como-pedir', '4 ene 2027', 'lunes', 'D-11', '18:30',
     'Instagram (feed + historia), Facebook (feed + historia), TikTok (fotos), WhatsApp (estado)',
     'Carrusel 4:5 de 4 láminas + historia 9:16 (va a la destacada «Cómo comprar»)',
     'Quitar dudas antes del lanzamiento: cómo se pide por la web y por WhatsApp, y cómo se paga. Primer día hábil del año: contenido para guardar, sin empujar la compra en plena cuesta de enero. La historia es la ficha de la destacada: los tres pasos de un vistazo, sin repetir la captura del celular; en el espacio bajo «¿Dudas? Pregúntanos aquí abajo» va el sticker de pregunta.',
     [('04-como-pedir/1.png', '1-carrusel.jpg'), ('04-como-pedir/2.png', '2-carrusel.jpg'), ('04-como-pedir/3.png', '3-carrusel.jpg'), ('04-como-pedir/4.png', '4-carrusel.jpg'), ('04-como-pedir/historia.png', '5-historia-y-estado.jpg')],
     f"""¿Cómo pido mi suéter?
1. En {WEB}: eliges la prenda y el color, subes tu diseño y ves el precio al momento.
2. Por WhatsApp al {WA}: nos mandas tu idea, tu foto o tu logo y la armamos contigo.
Pagas 50 % para empezar tu pedido y 50 % cuando lo recibes.
Guárdalo para cuando lo necesites.

#TOCLEX #HazloTuyo #Sincelejo #Sampues""",
     f"¿Quieres un suéter con tu diseño? Mándanos por aquí tu idea, tu foto o tu logo y lo armamos contigo. También puedes hacerlo tú en {WEB}"),
    ('05-mie-6-ene-la-tela', '6 ene 2027', 'miércoles', 'D-9', '18:30',
     'Instagram (feed), Facebook (feed), TikTok (fotos), WhatsApp (estado)',
     'Carrusel 4:5 de 3 láminas',
     'Confianza: de qué está hecha la prenda y cómo se cuida. Responde la pregunta de quien nunca nos ha comprado («¿es buena la tela?»). La lámina 1 es la camiseta blanca real, recortada, con el estampado a su tamaño y el detalle ampliado del pecho donde se ve la tinta sobre el algodón.',
     [('05-la-tela/1.png', '1-carrusel.jpg'), ('05-la-tela/2.png', '2-carrusel.jpg'), ('05-la-tela/3.png', '3-carrusel.jpg')],
     f"""¿De qué está hecho tu suéter?
El suéter básico es 100 % algodón, de tela hecha en Colombia, y el oversize va en algodón pesado de 230 g. El estampado es DTF, a todo color.
Para que te dure: lávalo al revés a 30 °C y no planches sobre el estampado.
Diseña el tuyo en {PERS}.

#TOCLEX #HazloTuyo #AlgodonColombiano #Sincelejo""",
     "Nuestros suéteres son 100 % algodón, de tela colombiana. Tip: lávalo al revés y no planches sobre el estampado."),
    ('06-jue-7-ene-tallas', '7 ene 2027', 'jueves', 'D-8', '12:30',
     'Instagram (historias), Facebook (historias), WhatsApp (estado)',
     '2 historias 9:16 (van a la destacada «Tallas»)',
     'Que nadie deje de pedir por no saber su talla. Vive en la destacada «Tallas» para siempre. En la segunda historia se pone el sticker de pregunta de Instagram en el espacio libre entre el texto y el botón.',
     [('06-tallas/1.png', '1-historia-y-estado.jpg'), ('06-tallas/2.png', '2-historia-sticker-pregunta.jpg')],
     "(Historias: sin caption.) En la segunda historia, sticker de pregunta: «¿Qué talla eres? Te ayudamos».",
     f"¿Qué talla soy? Suéter básico, medidas de la prenda en cm: S pecho 91 · M 97 · L 104 · XL 112. ¿Dudas? Escríbenos tu estatura y te ayudamos."),
    ('07-vie-8-ene-ya-casi', '8 ene 2027', 'viernes', 'D-7', '18:30',
     'Instagram (feed + historia), Facebook (feed + historia), TikTok (foto), WhatsApp (estado)',
     'Post 4:5 + historia 9:16',
     'Insinuar la colección sin nombre ni diseños, y juntar contactos de WhatsApp antes del 12 con la palabra AVÍSAME (los que escriban van a una lista de difusión «Primera colección»). Viernes antes del puente: el último día de atención alta.',
     [('07-ya-casi/post.png', '1-post.jpg'), ('07-ya-casi/historia.png', '2-historia-y-estado.jpg')],
     f"""Ya casi está.
Nuestra primera colección de diseños propios sale en unos días. Si quieres verla antes que nadie, escríbenos AVÍSAME al WhatsApp {WA} y te mandamos el aviso.

#TOCLEX #HazloTuyo #Sincelejo #Sucre""",
     "Nuestra primera colección de diseños propios sale en unos días. Respóndenos AVÍSAME y te la mostramos primero."),
    ('08-dom-10-ene-esta-semana', '10 ene 2027 (puente de Reyes)', 'domingo', 'D-5', '11:00',
     'Instagram (historia), Facebook (historia), WhatsApp (estado)',
     'Historia 9:16 con encuesta',
     'Recordatorio liviano en pleno puente (sin post de feed, que se perdería): calienta el martes 12, cuando arranca sola la expectativa de la colección. En el espacio libre bajo el texto va la encuesta de Instagram «¿Te avisamos? · Sí, avísame».',
     [('08-esta-semana/historia.png', '1-historia-encuesta-y-estado.jpg')],
     "(Historia: sin caption.) Encuesta: «¿Te avisamos?» · «Sí, avísame» / «Claro». A quien vote, se le escribe por DM.",
     "Esta semana sale nuestra primera colección. ¿Te avisamos? Respóndenos AVÍSAME."),
]


def final():
    from PIL import Image
    import shutil
    for carpeta, *_rest in FINAL:
        files = _rest[7]
        os.makedirs(f'{OUTDIR}/{carpeta}', exist_ok=True)
        for png, jpg in files:
            Image.open(f'{PNG_DIR}/{png}').convert('RGB').save(f'{OUTDIR}/{carpeta}/{jpg}', quality=92, optimize=True)
    reel = 'D:/Remotion/toclex/out/marca/02-reel-personaliza.mp4'
    if os.path.exists(reel):
        shutil.copy(reel, f'{OUTDIR}/02-mie-30-dic-reel-personaliza/1-reel.mp4')
    print('JPG listos')


if '--final' in sys.argv:
    final()


HEAD_MD = f"""# Contenido de marca antes del lanzamiento · TOCLEX

28 de diciembre de 2026 a 11 de enero de 2027. Propuesta del director de campaña: **el dueño decide**.
Todo se armó en local, sin créditos de IA para este encargo: las prendas son capturas reales del personalizador 3D
de toclex.com con dos diseños de ejemplo («{SLOGAN_UP}» y «2027», hechos con la letra de la marca) y tres fotos de
marca ya revisadas (01 Mateo y Valentina, 03 Valentina en la playa, 07 las manos empacando). El eslogan
sale de Configuración → General → Slogan (`BrandIdentityService::SLOGAN`) y se escribe solo en piezas y textos.

## Estrategia en cuatro líneas

- **Objetivo:** que el 12 de enero, cuando arranca sola la expectativa de CONSTRUCTED SPIRITS, el perfil no esté vacío: 6 posts en la cuadrícula (dos filas completas), destacadas con «Cómo comprar» y «Tallas», y una lista de WhatsApp con la gente que escribió AVÍSAME.
- **Idea de fondo:** *Tu idea, hecha prenda.* Lo único que TOCLEX ya puede mostrar sin revelar la colección es que **tú diseñas tu suéter y lo ves en 3D antes de comprarlo**. Ninguna tienda de la zona lo tiene; por eso las prendas de las piezas de producto salen del editor real de la web, y las tres fotos de marca (01, 03 y 07) ponen la camiseta puesta y empacada.
- **Ritmo:** 6 publicaciones de feed y 3 días solo de historias en 14 días (unas 3 por semana). Todo queda hecho de antemano: el equipo solo programa y responde mensajes.
- **No se revela nada:** ni el nombre ni los diseños de la colección. Solo «primera colección de diseños propios», «ya casi» y «esta semana».

## Calendario real (hora de Colombia)

| Fecha | Día | D-n | Qué sale | Por qué ese día |
|---|---|---|---|---|
| 28 dic | lunes | D-18 | **Nada publicado.** Día para dejar listo el perfil: foto, bio con link a toclex.com/personaliza, portadas de las destacadas (`recursos/marca/redes`) | Día de los Inocentes: el primer post de una marca nueva se leería como broma |
| 29 dic | martes | D-17 | 01 · Carrusel «Hola, somos TOCLEX» + historia | Primer día normal después de Navidad; la gente de vacaciones está en el celular |
| 30 dic | miércoles | D-16 | 02 · Reel «Diseña tu suéter en 3 pasos» | Pegado al primero, para que quien llegue ayer vea ya el producto; el 31 nadie mira |
| 31 dic | jueves | — | Nada | Fin de año: no compite con nada |
| 1 ene | viernes (festivo) | D-14 | 03 · «Estrena el año con tu diseño» + historia | Saludo de año con producto, en la tarde (a las 17:00, no en la mañana después de la fiesta) |
| 2 y 3 ene | sáb y dom | — | Nada | Puente de Año Nuevo: poca atención y gente viajando |
| 4 ene | lunes | D-11 | 04 · Carrusel «Cómo pedir» + historia | Primer día hábil: contenido para guardar, sin pedir compra en plena cuesta de enero |
| 5 ene | martes | — | Nada | Respiro |
| 6 ene | miércoles | D-9 | 05 · Carrusel «La tela» | Confianza antes de vender. El festivo de Reyes no cae hoy: se corre al lunes 11 |
| 7 ene | jueves | D-8 | 06 · 2 historias «¿Qué talla soy?» | Solo historias (van a la destacada «Tallas»); al mediodía |
| 8 ene | viernes | D-7 | 07 · «Ya casi está» + historia (AVÍSAME) | Último día de atención alta antes del puente de Reyes; junta contactos de WhatsApp |
| 9 ene | sábado | — | Nada | Puente de Reyes |
| 10 ene | domingo | D-5 | 08 · Historia «Esta semana» con encuesta | Recordatorio liviano en el puente, al mediodía (no en la noche) |
| 11 ene | lunes (festivo de Reyes) | D-4 | Nada | Festivo y regreso de viaje. Se responde a los AVÍSAME con «el martes te contamos» |
| 12 ene | martes | D-3 | Arranca la expectativa de CONSTRUCTED SPIRITS (se programa sola desde la app) | — |

Cuadrícula de Instagram el 12 de enero (lo más nuevo arriba a la izquierda): **07 oscuro · 05 claro · 04 oscuro** / **03 claro · 02 oscuro · 01 claro**. Las portadas alternan claro y oscuro a propósito.

## Sistema visual de la marca (no es el de ninguna colección)

- Letra: **Inter** (la misma de toclex.com). Titulares en Inter Black con el interletrado apenas cerrado (-0.025em, sin que se monten letras); etiquetas en mayúsculas espaciadas con una raya lima.
- Colores del brand board: Charcoal `#1F1D1E`, Off-White `#F3F3EE`, Graphite `#747474`, Elegant Lime `#ABD04C`, y el gris del estudio del editor 3D de fondo.
- Presentación (01): el **logo oficial grande** (isotipo con el arco lima + TOCLEX) es el titular de la portada y de la historia; los llamados a seguir mandan a **toclex.com/redes** (la misma página del QR de la tarjeta del empaque) con los íconos de las redes que la marca tiene configuradas (Instagram, Facebook y WhatsApp).
- Firma: **punto lima al final del titular** (como «CONSTRUCTED SPIRITS.» en la portada de la tienda), píldora lima para el llamado a la acción y logo oficial abajo (`web/public/brand`).
- Diferente de las colecciones: no usa Barlow ni la serif cursiva, ni cobalto, ni piedra (CONSTRUCTED SPIRITS), ni el estilo de NO GRAVITY.
- Proporción: en las piezas con prenda, la camiseta ocupa entre el 68 y el 80 % del ancho; probado a 360 px (titular y prenda se leen).
- Fotos (01, 03, 07): van enteras y sin deformar (4:5 en el feed; la historia de 03 usa otro encuadre, el pecho sin la cara). Cada historia aporta algo que su post no tiene: otra composición, otro encuadre o un sticker.
- Prenda real (01 lámina 2 y 05 lámina 1): los mockups lisos de la camiseta básica, recortados sin fondo con su silueta (sin la utilería de la colección) y con sombra propia; la beige sale de teñir la blanca como lo hace la app (por luminancia, conserva los pliegues). Los ejemplos se estampan en local con `fuente/capturar/estampar_mockups.py` siguiendo la tela, a 22 cm de ancho y con el borde superior a 8 cm del cuello. La camiseta gris del editor 3D solo aparece en 02, que es la pieza del personalizador. Ningún texto toca caras ni estampado: el titular va en la pared o el cielo, el botón sobre piernas o arena, y en 07 el texto va en una franja aparte.
- Diseños de ejemplo (`fuente/ejemplos`): interletrado +0.01em para que no se monten H-A, L-O ni 2-0-2-7. En el personalizador van en el pecho según la pauta de impresión: borde superior a 8 cm bajo el cuello, centrados en el esternón, y 22 cm de ancho (frente mediano de la camiseta básica, talla L).

## Medición (qué mirar el 11 de enero)

| Qué | Dónde | Bueno si… | Si no funciona |
|---|---|---|---|
| Seguidores nuevos | Instagram, TikTok | Crece cada día de publicación | Compartir 01 y 02 en estados de WhatsApp personales del equipo y pedir a 10 conocidos que lo compartan |
| Visitas a /personaliza | Analítica de la tienda | Sube el 30 dic y el 4 ene | Fijar el reel 02 arriba del perfil |
| Mensajes AVÍSAME | WhatsApp Business | 20 o más antes del 12 | Repetir la historia 07 el sábado 9 |
| Guardados | 04 y 05 | Más guardados que «me gusta» | Pasar 04 a la destacada «Cómo comprar» y fijarlo |

## Piezas listas para publicar
"""

TAIL_MD = """
## Textos que dependen de la fecha

- **03 Año nuevo** («Feliz año nuevo», «2027»): solo sirve del 1 al 3 de enero.
- **07 Ya casi** («sale en unos días»): sirve si la colección sale antes del 20 de enero.
- **08 Esta semana**: solo sirve si el lanzamiento sigue en la semana del 11 al 17 de enero. Si el lanzamiento se mueve, 07 se publica en D-7 y 08 en D-5 de la fecha nueva.

## Plan B

- **Si la colección se atrasa una semana (22 ene):** 01 a 06 no cambian. 07 pasa al viernes 15 (quincena) y 08 al domingo 17. Entre el 11 y el 15 se repite el reel 02 en historias.
- **Si se adelanta:** no hay que rehacer nada; 07 y 08 se juntan en el viernes 8.

## Producción

- Fuente: `fuente/build.py` (piezas en HTML) y `fuente/render.mjs` (las pasa a PNG). `python build.py` arma, `node <browser.mjs> about:blank --script render.mjs` renderiza, `python build.py --ejemplos` recorta los diseños de ejemplo a su tinta, `python -I capturar/estampar_mockups.py` estampa las camisetas reales (después de recortar los ejemplos) y `python build.py --final` deja los JPG y este archivo.
- Fotos de marca en `fuente/fotos` (01, 03 y 07), hechas por el fotógrafo y revisadas.
- Prendas: capturas del personalizador local (`fuente/capturas`, 27-dic, con la resolución nueva del 3D): camiseta básica de frente con movimiento reducido (sin balanceo), fondo claro, diseño en el pecho (borde superior a 8 cm del cuello, centrado en el esternón, 22 cm de ancho), recorte 1600 × 1839. El giro del reel (`capturas/giro`, 120 cuadros) es el balanceo real del editor con el reloj controlado. Diseños de ejemplo en `fuente/ejemplos`.
- Reel: composición `MarcaPersonaliza` en `D:/Remotion/toclex` (`src/campana/marca/ReelPersonaliza.tsx`, recursos en `public/marca`). Sin voz ni música: **ponerle un audio en tendencia desde la app de Instagram o TikTok al publicar** (sube el alcance y no gasta nada).
- Para después, si vale la pena: un clip de 10–15 s grabado con el celular en el taller (la plancha bajando sobre un suéter y el estampado saliendo). Es el contenido que más confianza da y no cuesta nada, pero no hay ni una foto real del taller en el repo, así que no se inventó.
"""


def plan():
    out = [HEAD_MD]
    for carpeta, fecha, dia, dn, hora, redes, formato, objetivo, files, caption, estado in FINAL:
        n = carpeta[:2]
        archivos = ', '.join(f'`{carpeta}/{j}`' for _, j in files)
        if carpeta.startswith('02'):
            archivos = f'`{carpeta}/1-reel.mp4`, ' + archivos
        out.append(f"""### {n} · {fecha} · {dia} · {hora} · {dn}

- **Redes:** {redes}
- **Formato:** {formato}
- **Objetivo:** {objetivo}
- **Archivos:** {archivos}

**Caption (Instagram, Facebook y TikTok):**

```
{caption}
```

**Estado de WhatsApp (versión corta):**

```
{estado}
```
""")
    out.append(TAIL_MD)
    open(f'{OUTDIR}/PLAN.md', 'w', encoding='utf-8').write('\n'.join(out))
    print('PLAN.md listo')


if '--final' in sys.argv:
    plan()
