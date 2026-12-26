"""Arma las piezas estáticas de la campaña NO GRAVITY en HTML y escribe jobs.json (para render.mjs) y
manifest.json (títulos exactos del plan; el seeder empareja por título).

Sistema visual propio (ver ng.py): planetas con el arte, fotos suspendidas con la sombra lejos en el piso,
titulares que se levantan del renglón, órbitas violetas. No usa ninguna maqueta de CONSTRUCTED SPIRITS
ni la plantilla de la lámina de la prenda (de la lámina solo se toman sus fotos de acercamiento).
Textos: TEXTOS-Y-GUIONES.md. Archivos por slide: MANIFIESTO-PIEZAS.md. Los reels (1 a 4) no van aquí.

Orden:  python assets.py  →  python build.py  →  node <browser.mjs> about:blank --script render.mjs  →  python post.py
"""
import os, json, unicodedata, re
from ng import doc, head, micro, body, bg, sombra, orbit_full, planet, foto, sello, logo

HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
ROOT = 'D:/laragon/www/project-marketplace/'
U = lambda p: 'file:///' + p
IMG, FONTS, BRAND = U(HERE + '/img/'), U(HERE + '/fonts/'), U(ROOT + 'web/public/brand/')
NG = ROOT + 'api/database/seeders/data/toclex/colecciones/no-gravity/'
REC = ROOT + 'recursos/colecciones/no-gravity/'
HTML_DIR, PNG_DIR = HERE + '/html', HERE + '/png'

C = {'blanco': 'Blanco', 'azul-marino': 'Azul Marino', 'vinotinto': 'Vinotinto', 'verde-militar': 'Verde Militar',
     'beige': 'Beige', 'verde-botella': 'Verde Botella', 'gris-oxford': 'Gris Oxford'}
# n, nombre, titular, acento, línea del detalle, colores además de negro (PLAN-CAMPANA.md, tabla de las 12 frases)
DESIGNS = [
    (1, 'LET IT FLOAT', 'SUELTA LO QUE', 'te pesa.', 'De una mano abierta suben un yunque, una cadena y un ladrillo, y arriba se vuelven planetas.', ['blanco', 'azul-marino', 'vinotinto']),
    (2, 'SPACE SIESTA', 'HOY NO', 'me molesten.', 'Una luna dormida en su hamaca, colgada entre dos estrellas. Descansar también es parte del plan.', ['blanco', 'azul-marino', 'verde-militar']),
    (3, 'FROM HERE', 'DE AQUÍ', 'para el mundo.', 'Un cohete despega del patio de una casa de techo de zinc, entre palmas.', ['blanco', 'beige', 'azul-marino']),
    (4, 'FLOATING TOWN', 'ARMA TU', 'propio mundo.', 'Un pueblo entero sobre una isla que flota, con cascadas que caen al vacío.', ['blanco', 'azul-marino', 'vinotinto']),
    (5, 'THE VISITOR', 'SER DISTINTO', 'está bien.', 'Un alien con maleta espera el bus de noche y dejó el platillo mal parqueado.', ['azul-marino', 'vinotinto', 'verde-botella']),
    (6, 'LONG DISTANCE', 'LEJOS, PERO', 'conectados.', 'Un astronauta habla con la Tierra por un teléfono de latas.', ['blanco', 'gris-oxford', 'azul-marino']),
    (7, 'GOLAZO', 'UN GOLAZO', 'de otro planeta.', 'Un guayo patea un planeta con anillos y el planeta rompe la última O.', ['blanco', 'azul-marino', 'vinotinto']),
    (8, 'STAR FISHER', 'PESCA TU', 'propia estrella.', 'Desde un cayuco, alguien lanza la atarraya al cielo y recoge estrellas.', ['blanco', 'azul-marino', 'vinotinto']),
    (9, 'RIDE THE RING', 'TE CAES,', 'te paras, sigues.', 'Un robot de juguete patina el anillo de un planeta, con una curita en la rodilla.', ['blanco', 'azul-marino', 'vinotinto']),
    (10, 'TINTO', 'PRIMERO EL TINTO,', 'después todo.', 'El vapor de un pocillo de tinto se enrosca hasta volverse una galaxia.', ['blanco', 'beige', 'azul-marino']),
    (11, 'MADE IT WORK', 'CON CINTA Y GANAS,', 'funciona.', 'Un satélite viejo arreglado con cinta, alambre y una chancleta, que vuelve a dar señal.', ['blanco', 'azul-marino', 'verde-militar']),
    (12, 'WINDOWS DOWN', 'VENTANA ABAJO', 'y a disfrutar.', 'Un perro con casco saca la cabeza por la ventana de un carro que vuela entre planetas.', ['blanco', 'azul-marino', 'vinotinto']),
]
D = {d[0]: d for d in DESIGNS}


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def frase(n):
    t = (D[n][2] + ' ' + D[n][3]).lower()
    return t[0].upper() + t[1:]


def first_color(n):  # el primer color no blanco (en 05, vinotinto, como dice el manifiesto)
    return 'vinotinto' if n == 5 else next(c for c in D[n][5] if c != 'blanco')


SL = {n: f'{n:02d}-{slug(D[n][1])}' for n in D}
MOD = lambda n, lado: U(NG + f'{n:02d}-modelo-{lado}.jpg')
COLOR = lambda n, c, lado='espalda': U(NG + f'productos/{n:02d}-{c}-{lado}.jpg')
V916 = lambda n, f='02-espalda': U(REC + f'fotos-pareja/{SL[n]}/{f}-9x16.jpg')
P = lambda n, k='': IMG + f'{n:02d}-planeta{k}.jpg'          # planeta: detalle, -alt, -todo, -escudo
LE = lambda n, k: IMG + f'{n:02d}-lam-{k}.jpg'                # fotos de acercamiento: espalda, frente, escudo
HERO45 = U(NG + 'imagen-principal-4x5.jpg')

jobs, manifest, copies = [], [], []
_cur = None


def piece(title):
    global _cur
    _cur = {'title': title, 'assets': []}
    manifest.append(_cur)
    return slug(title.replace('·', ' '))


def page(sdir, name, label, w, h, b):
    os.makedirs(f'{HTML_DIR}/{sdir}', exist_ok=True)
    os.makedirs(f'{PNG_DIR}/{sdir}', exist_ok=True)
    hp = f'{HTML_DIR}/{sdir}/{name}.html'
    open(hp, 'w', encoding='utf-8').write(doc(w, h, FONTS, b))
    jobs.append({'html': hp, 'out': f'{PNG_DIR}/{sdir}/{name}.png', 'w': w, 'h': h})
    _cur['assets'].append({'file': f'{sdir}/{name}.jpg', 'label': label})


def copy(sdir, name, label, src):
    copies.append({'src': src, 'file': f'{sdir}/{name}.jpg'})
    _cur['assets'].append({'file': f'{sdir}/{name}.jpg', 'label': label})


def firma(n, top, W=1080, light=False):
    col = 'var(--crema)' if light else 'var(--tinta)'
    return (f"<div class='abs row' data-chk style='left:0;width:{W}px;top:{top}px'>{sello(n, 40, light)}"
            f"<span class='micro' style='color:{col}'>{D[n][1]}</span></div>")


LG = lambda **k: logo(BRAND, **k)
NOTA_E, NOTA_F = 'ESPALDA · 30 × 38 CM', 'FRENTE · ESCUDO 9 × 9 CM'
CHEST = (0.73, 0.42)   # dónde queda el escudo en la foto de frente de cerca (fracción de ancho y alto)


def nota(text, x, y, w, rot=0, align='left'):
    """Rótulo pequeño de una toma, como en las láminas."""
    return (f"<div class='abs micro' data-chk style='left:{x}px;top:{y}px;width:{w}px;text-align:{align};font-size:{12.5 if w > 200 else 11.5}px;"
            f"letter-spacing:.2em;transform:rotate({rot}deg)'>{text}</div>")


def hilo(W, H, x1, y1, x2, y2, bend=0.22):
    """Trayectoria curva (como la de un satélite) que sale del escudo del pecho y llega a su planeta."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    return (f"<svg class='orb' width='{W}' height='{H}'><path d='M {x1:.0f} {y1:.0f} Q {cx:.0f} {cy:.0f} {x2:.0f} {y2:.0f}' "
            f"fill='none' stroke='#6B4EF0' stroke-width='2' stroke-linecap='round' opacity='.9'/>"
            f"<circle cx='{x1:.0f}' cy='{y1:.0f}' r='7' fill='none' stroke='#6B4EF0' stroke-width='2.5'/></svg>")


def frente_escudo(n, W, H, fx, fy, fw, fh, frot, cx, cy, d, label_y=None, m=1):
    """Foto real del frente + el escudo completo en su planeta (órbita y satélite), unidos por una
    trayectoria curva que sale del pecho."""
    import math
    px, py = fx + CHEST[0] * fw, fy + CHEST[1] * fh
    ang = math.atan2(py - cy, px - cx)
    ex, ey = cx + d / 2 * 1.02 * math.cos(ang), cy + d / 2 * 1.02 * math.sin(ang)
    out = foto(LE(n, 'frente'), fx, fy, fw, fh, rot=frot, pos='center center')
    out += hilo(W, H, px, py, ex, ey, bend=0.2 if cx > px else -0.2)
    out += planet(P(n, '-escudo'), cx, cy, d, W, H, orx=1.42, orot=-18 if cx > W / 2 else 18, dot=40 if cx > W / 2 else 140)
    return out


def estela(W, H, pts, color='#6B4EF0', sw=2.2, op=0.9):
    """Estela curva (vapor, humo, cola del arte) que se vuelve órbita: spline suave por los puntos."""
    d = f"M {pts[0][0]} {pts[0][1]} " + ' '.join(f"C {a[0]} {a[1]} {b[0]} {b[1]} {c[0]} {c[1]}" for a, b, c in zip(pts[1::3], pts[2::3], pts[3::3]))
    return (f"<svg class='orb' width='{W}' height='{H}'><path d='{d}' fill='none' stroke='{color}' stroke-width='{sw}' "
            f"stroke-linecap='round' opacity='{op}'/></svg>")


def slide_v4b(n, m):
    """El escudo es una luna que orbita la espalda: órbita grande alrededor de la foto (detrás y delante)."""
    W, H = 1080, 1350
    from ng import orbit_back, orbit_front
    ex, ew, eh, ey = 150, 780, 900, 300
    cx, cy = ex + ew / 2, ey + eh / 2 + 40
    rx, ry, rot = 520, 150, -16 * m
    import math
    a = math.radians(30 if m > 0 else 150)
    mx = cx + rx * math.cos(a) * math.cos(math.radians(rot)) - ry * math.sin(a) * math.sin(math.radians(rot))
    my = cy + rx * math.cos(a) * math.sin(math.radians(rot)) + ry * math.sin(a) * math.cos(math.radians(rot))
    return (bg(P45) + f"<div class='abs' style='left:516px;top:58px'>{sello(n, 48)}</div>"
            + head(D[n][1], frase(n), 122, 78, 72, acc_rot=-3 * m, seed=n)
            + orbit_back(W, H, cx, cy, rx, ry, rot, sw=2.4, op=.85)
            + foto(LE(n, 'espalda'), ex, ey, ew, eh, rot=-2 * m, pos='center 30%', floor=1228)
            + orbit_front(W, H, cx, cy, rx, ry, rot, sw=2.4, op=.95, dot=None)
            + planet(P(n, '-escudo'), mx, my, 250, W, H, orbit=False)
            + foto(LE(n, 'frente'), 40 if m > 0 else W - 40 - 250, 760, 250, 294, rot=4 * m)
            + LG(bottom=46))


def slide_v4c(n, m):
    """El vapor de la taza se prolonga en una estela que sube y se vuelve la órbita del escudo."""
    W, H = 1080, 1350
    ex, ey, ew, eh = 60, 330, 680, 860
    # punto del arte en la foto (arriba del diseño, donde termina el vapor): ~ (0.52, 0.30) de la foto
    sx, sy = ex + ew * 0.52, ey + eh * 0.22
    pcx, pcy, d = 830, 560, 300
    pts = [(sx, sy), (sx + 60, sy - 160), (pcx - 260, pcy - 260), (pcx - 120, pcy - 190),
           (pcx + 40, pcy - 120), (pcx + 220, pcy - 60), (pcx + 160, pcy + 60)]
    return (bg(P45) + f"<div class='abs' style='left:516px;top:58px'>{sello(n, 48)}</div>"
            + head(D[n][1], frase(n), 122, 78, 72, acc_rot=-3, seed=n)
            + foto(LE(n, 'espalda'), ex, ey, ew, eh, rot=-2.5, pos='center 30%', floor=1214)
            + estela(W, H, pts)
            + planet(P(n, '-escudo'), pcx, pcy, d, W, H, orx=1.45, orot=-18, dot=40)
            + foto(LE(n, 'frente'), 720, 820, 300, 353, rot=4)
            + LG(bottom=46))


def slide_diseno(n, m):
    """Revelación de un diseño: la espalda (foto real, ~63 % del ancho) manda; el frente real se cruza con ella
    y el escudo va completo en su círculo, unido al pecho. Cada toma con su rótulo. Espejo según m."""
    W, H = 1080, 1350
    ex = 50 if m > 0 else W - 50 - 680
    fx = 690 if m > 0 else W - 690 - 340
    cx = 860 if m > 0 else W - 860
    return (bg(P45) + f"<div class='abs' style='left:516px;top:58px'>{sello(n, 48)}</div>"
            + head(D[n][1], frase(n), 122, 78, 72, acc_rot=-3 * m, seed=n)
            + foto(LE(n, 'espalda'), ex, 320, 680, 840, rot=-2.5 * m, pos='center 30%', floor=1186)
            + frente_escudo(n, W, H, fx, 330, 340, 400, 3 * m, cx, 950, 280)
            + LG(bottom=46))


L916 = dict(bottom=360)                                   # historias: el logo sale de la zona de la interfaz
CIERRE = 'NO GRAVITY · TOCLEX · HAZLO TUYO'
P45 = IMG + 'set-4x5-pared.jpg'
P916 = IMG + 'set-9x16-pared.jpg'
LUNA916 = dict(cx=300, cy=1217, rx=380, ry=86)            # la luna del set en 9:16 (para su órbita)


def luna_orbit(W, H, cx, cy, rx, ry):
    return orbit_full(W, H, cx, cy, rx, ry, rot=-12, op=0.55, dot=300)


MODC = lambda n, lado, tag: IMG + f'{n:02d}-mod-{lado}-{tag}.jpg'   # recorte cerrado de la pareja (recortes.py)
COLC = lambda n, c: IMG + f'{n:02d}-col-{c}.jpg'                       # producto por color, recorte cerrado
ESC = lambda k: IMG + f'{k}.png'                                   # elemento del arte recortado (escapan.py)


def escapa(k, cx, cy, h, rot=0):
    """Un elemento del arte (planeta, estrella) que se escapó y flota suelto, con su sombra suave."""
    return (f"<img class='abs' data-box src='{ESC(k)}' alt='' style='left:{cx}px;top:{cy}px;height:{h}px;"
            f"transform:translate(-50%,-50%) rotate({rot}deg);filter:drop-shadow(0 16px 14px rgba(35,28,24,.30))'>")


def marco(src, x, y, w, h, rot=0, pos='center 30%', hueco=None):
    """Marco de foto flotante (borde crema ancho, como una foto impresa); `hueco` deja el espacio vacío."""
    inner = (f"<img src='{src}' style='width:100%;height:100%;object-fit:cover;object-position:{pos};display:block' alt=''>"
             if src else
             "<div style='width:100%;height:100%;border:3px dashed rgba(107,78,240,.70);box-sizing:border-box;"
             "display:flex;align-items:center;justify-content:center;background:rgba(216,195,165,.35)'>"
             f"<span class='micro' style='font-size:16px'><span class='ring'></span>{hueco}</span></div>")
    return (f"<div class='abs' data-box style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:26px 26px 92px;"
            f"background:var(--crema);transform:rotate({rot}deg);box-shadow:0 40px 70px -26px rgba(35,28,24,.50),0 2px 6px rgba(35,28,24,.12)'>"
            f"<div style='width:100%;height:100%;overflow:hidden'>{inner}</div></div>")


def colores_orbita(n, cols, main, W, top, mw, mh, sw, sh, m=1, label_top=None):
    """Una camiseta de color al frente (60–70 % del ancho) y las otras dos detrás, más pequeñas, en órbita."""
    rest = [c for c in cols if c != main]
    mx = (W - mw) // 2 + 30 * m
    cy = top + mh // 2
    out = orbit_full(W, top + mh + 400, W // 2, cy, W * 0.50, 120, rot=-14 * m, op=0.55, dot=40)
    lx, rx_ = 34, W - 34 - sw
    a, b = (lx, top + 40), (rx_, top + mh - sh - 10)
    if m < 0:
        a, b = (rx_, top + 40), (lx, top + mh - sh - 10)
    out += foto(COLC(n, rest[0]), a[0], a[1], sw, sh, rot=-6 * m, pos='center 40%')
    out += foto(COLC(n, rest[1]), b[0], b[1], sw, sh, rot=5 * m, pos='center 40%')
    out += foto(COLC(n, main), mx, top, mw, mh, rot=-1.5 * m, pos='center 40%', floor=top + mh + 26)
    names = ' · '.join(C[c].upper() for c in [main] + rest)
    return out + micro(names, label_top or top + mh + 44, fs=14, width=W - 120)


# =============================================================== EXPECTATIVA
s = piece('Teaser 1 · El tinto')
page(s, '01-teaser', 'Post 4:5 · LO DE TODOS LOS DÍAS, de otro planeta.', 1080, 1350,
     bg(P45)
     + head(['LO DE TODOS', 'LOS DÍAS,'], 'de otro planeta.', 92, 80, 112)
     + planet(P(10), 540, 786, 730, 1080, 1350, floor=1172, orx=1.3, orot=-14, dot=40)
     + micro('NO GRAVITY · FALTAN 7 DÍAS', 1196) + LG(bottom=50))

s = piece('Teaser 2 · La hamaca')
page(s, '01-teaser', 'Post 4:5 · HOY NO me molesten.', 1080, 1350,
     bg(P45)
     + head('HOY NO', 'me molesten.', 96, 118, 136, acc_rot=-3)
     + planet(P(2), 540, 776, 740, 1080, 1350, floor=1172, orx=1.3, orot=12, dot=150)
     + micro('NO GRAVITY · FALTAN 3 DÍAS', 1196) + LG(bottom=50))
page(s, '02-estado-whatsapp', 'Estado de WhatsApp 9:16 · FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS', 1080, 1920,
     bg(P916)
     + head('HOY NO', 'me molesten.', 290, 112, 128, width=840, acc_rot=-3)
     + planet(P(2), 540, 1000, 820, 1080, 1920, floor=1438, orx=1.22, orot=12, dot=150)
     + micro('FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS', 1462, fs=14, width=840) + LG(**L916))

s = piece('Historias de cuenta regresiva · El despegue')
page(s, '01-manana', 'Historia 1 · MAÑANA. (espacio para el sticker de cuenta regresiva entre el titular y el planeta)', 1080, 1920,
     bg(P916)
     + micro('NO GRAVITY', 300) + head('MAÑANA.', None, 350, 150, 0, width=840)
     + planet(P(1, '-todo'), 540, 1090, 640, 1080, 1920, floor=1450, orx=1.32, orot=-16, dot=200)
     + escapa('10-esc-0', 170, 760, 150, -10) + escapa('01-esc-1', 930, 700, 110, 12)
     + escapa('10-esc-13', 940, 880, 120, 0) + escapa('02-esc-0', 120, 950, 80, -8)
     + escapa('08-esc-2', 960, 1330, 90, 14) + escapa('10-esc-6', 110, 1290, 76)
     + LG(**L916))
page(s, '02-las-12', 'Historia 2 · MAÑANA SALEN las 12.', 1080, 1920,
     bg(P916) + head('MAÑANA SALEN', 'las 12.', 290, 76, 132, width=840)
     + planet(P(3, '-alt'), 540, 1010, 840, 1080, 1920, floor=1460, orx=1.22, orot=-18, dot=30) + LG(**L916))
page(s, '03-encuesta', 'Historia 3 · ¿ERES DE TINTO, de siesta o de golazo? (espacio para la encuesta Tinto / Siesta / Golazo, debajo de los planetas)', 1080, 1920,
     bg(P916)
     + head(['¿ERES DE', 'TINTO,'], 'de siesta o de golazo?', 290, 112, 96, width=840)
     + sombra(540, 1290, 700)
     + planet(P(10, '-todo'), 250, 1010, 400, 1080, 1920, orbit=False)
     + planet(P(7, '-todo'), 830, 1050, 400, 1080, 1920, orbit=False)
     + planet(P(2, '-todo'), 540, 980, 480, 1080, 1920, orx=1.3, orot=-14, dot=20)
     + escapa('08-esc-7', 110, 780, 80, -12) + escapa('01-esc-10', 970, 790, 90, 10)
     + escapa('03-esc-5', 980, 1310, 70, 8)
     + LG(**L916))
page(s, '04-estado-whatsapp', 'Estado de WhatsApp D-1 · MAÑANA sale.', 1080, 1920,
     bg(P916)
     + planet(P(12, '-todo'), 540, 1190, 540, 1080, 1920, floor=1462, orx=1.34, orot=14, dot=-20)
     + escapa('10-esc-7', 150, 1020, 130, 0) + escapa('10-esc-1', 940, 1050, 90)
     + escapa('08-esc-12', 945, 1360, 80, -10) + escapa('01-esc-5', 120, 1350, 80, 6)
     + micro('NO GRAVITY', 290) + head('MAÑANA', 'sale.', 340, 140, 170, width=840)
     + body('Mañana sale NO GRAVITY: 12 camisetas donde lo de todos los días se va al espacio. Escríbenos y te mandamos los 12 diseños apenas salgan.', 730, 780, 32)
     + LG(**L916))

# =============================================================== LANZAMIENTO
s = piece('Portada web de la colección')
copy(s, '01-portada-16x9', 'Portada web 16:9 · la imagen principal (sin texto: la tienda pone nombre y botón)', NG + 'imagen-principal-16x9.jpg')
copy(s, '02-portada-movil-4x5', 'Portada en el celular 4:5 · la imagen principal', NG + 'imagen-principal-4x5.jpg')


s = piece('Carrusel Los 12')
W, H = 1080, 1350
page(s, '01-portada', 'Slide 1 · ¿ERES DE TINTO, de siesta o de golazo?', W, H,
     bg(P45) + micro('NO GRAVITY', 92)
     + head(['¿ERES DE', 'TINTO,'], 'de siesta o de golazo?', 140, 104, 92)
     + sombra(540, 1040, 560)
     + planet(P(10, '-todo'), 290, 760, 390, W, H, orbit=False)
     + planet(P(7, '-todo'), 795, 790, 390, W, H, orbit=False)
     + planet(P(2, '-todo'), 540, 730, 460, W, H, orx=1.25, orot=-14, dot=20)
     + micro('DESLIZA Y ESCOGE LA TUYA', 1196) + LG(bottom=50))
for n in D:
    page(s, f'{n + 1:02d}-{slug(D[n][1])}', f'Slide {n + 1} · {n:02d} {D[n][1]} · {frase(n)}', W, H, slide_diseno(n, 1 if n % 2 else -1))

s = piece('Historias del lanzamiento')
W, H = 1080, 1920


def historia_foto(n, m, lines, acc, size, label, y=600, h=890):
    """Historia: recorte cerrado de la espalda (de la cadera a la cabeza, foto de acercamiento) que llena el
    centro (la espalda estampada ocupa ~60 % del ancho); su planeta la cruza abajo; sombra pegada."""
    fx = 140 if m > 0 else W - 140 - 800
    return (bg(P916)
            + head(lines, acc, 280, size, 112, width=840, acc_rot=-4 * m, seed=n)
            + foto(LE(n, 'espalda'), fx, y, 800, h, rot=2 * m, pos='center 22%', floor=y + h + 22)
            + planet(P(n, '-todo'), 860 if m > 0 else W - 860, y + h - 130, 300, W, H, orx=1.3, orot=-22 * m, dot=200 if m > 0 else -20)
            + LG(**L916))


page(s, '01-hoy', 'Historia 1 · HOY. NO GRAVITY · YA DISPONIBLE', W, H,
     historia_foto(3, -1, 'HOY.', None, 170, '', y=570).replace("<div class='blk' style='left:120px;top:280px", "<div class='blk' style='left:120px;top:330px", 1)
     + micro('NO GRAVITY · YA DISPONIBLE', 284))
page(s, '02-tinto', 'Historia 3 · PRIMERO EL TINTO, después todo. (espacio para la encuesta Tinto / Siesta)', W, H,
     historia_foto(10, 1, ['PRIMERO', 'EL TINTO,'], 'después todo.', 96, '', y=680, h=820))
page(s, '03-golazo', 'Historia 4 · UN GOLAZO de otro planeta. (espacio para la mención: etiqueta a tu compañero de partido)', W, H,
     historia_foto(7, -1, 'UN GOLAZO', 'de otro planeta.', 100, '', y=580))
flo = (orbit_full(W, H, 540, 1020, 560, 130, rot=-14, op=0.55, dot=40)
       + foto(COLC(10, 'beige'), 24, 600, 330, 410, rot=-7, pos='center 40%')
       + foto(COLC(2, 'verde-militar'), 726, 1040, 330, 410, rot=6, pos='center 40%')
       + foto(COLC(7, 'vinotinto'), 220, 680, 640, 790, rot=-1.5, pos='center 40%'))
page(s, '04-colores', 'Historia 5 · EN NEGRO y tres colores más. (10 beige, 07 vinotinto, 02 verde militar)', W, H,
     bg(P916)
     + head('EN NEGRO', 'y tres colores más.', 280, 112, 104, width=840)
     + micro('CADA DISEÑO TIENE LOS SUYOS', 548) + flo + LG(**L916))
steps = [('1', 'Escoge el número.'), ('2', 'Escoge color y talla (S a XL) en <b style="font-weight:600">toclex.com</b>.'),
         ('3', '¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.')]
lis = ''.join(f"<div style='display:flex;gap:24px;align-items:flex-start;margin-bottom:22px;text-align:left'>{sello(int(a), 52)}"
              f"<span class='body' style='font-size:34px;padding-top:2px'>{b}</span></div>" for a, b in steps)
page(s, '05-como-comprar', 'Historia 6 · CÓMO COMPRAR (espacio para el sticker de enlace; fijar en destacadas COMPRAR)', W, H,
     bg(P916)
     + head('CÓMO', 'comprar.', 236, 124, 140, width=840)
     + foto(LE(4, 'espalda'), 130, 588, 400, 470, rot=-3, pos='center 30%')
     + planet(P(4, '-todo'), 730, 830, 400, W, H, orx=1.32, orot=-16, dot=200)
     + f"<div class='abs' data-chk style='left:140px;top:1090px;width:800px'>{lis}</div>"
     + LG(**L916))


def ficha(n):
    W, H = 1080, 1080
    cols = ' · '.join(['NEGRO'] + [C[c].upper() for c in D[n][5]])
    return (bg(IMG + 'set-1x1-pared.jpg')
            + head(D[n][1], frase(n), 48, 64, 56, W=W, width=940, acc_rot=-3, seed=n)
            + foto(LE(n, 'espalda'), 70, 222, 490, 616, rot=-2.5, pos='center 30%', floor=868)
            + frente_escudo(n, W, H, 572, 232, 300, 352, 3, 820, 742, 230)
            + micro(cols, 904, fs=14, width=940)
            + micro('CAMISETA UNISEX · TALLAS S A XL', 938, ring=False, fs=13)
            + f"<div class='abs' style='left:60px;bottom:48px'>{sello(n, 46)}</div>" + LG(bottom=40))


s = piece('Catálogo de WhatsApp')
for n in D:
    c = first_color(n)
    page(s, f'{SL[n]}-1-ficha', f'{n:02d} {D[n][1]} · foto 1: ficha (espalda, detalle, escudo, colores)', 1080, 1080, ficha(n))
    page(s, f'{SL[n]}-2-espalda', f'{n:02d} {D[n][1]} · foto 2: espalda con modelo', 1080, 1080, bg(MODC(n, 'espalda', '11')))
    page(s, f'{SL[n]}-3-{c}', f'{n:02d} {D[n][1]} · foto 3: camiseta {C[c].lower()}', 1080, 1080, bg(COLOR(n, c), 'center 40%'))

s = piece('Marketplace y grupos de Facebook')
for n in D:
    c = first_color(n)
    page(s, f'{SL[n]}-1-ficha', f'{n:02d} {D[n][1]} · 1 ficha 1:1', 1080, 1080, ficha(n))
    page(s, f'{SL[n]}-2-espalda', f'{n:02d} {D[n][1]} · 2 espalda con modelo 1:1', 1080, 1080, bg(MODC(n, 'espalda', '11')) + LG(right=56, bottom=48))
    page(s, f'{SL[n]}-3-frente', f'{n:02d} {D[n][1]} · 3 frente con modelo 1:1', 1080, 1080, bg(MODC(n, 'frente', '11')) + LG(right=56, bottom=48))
    page(s, f'{SL[n]}-4-{c}', f'{n:02d} {D[n][1]} · 4 camiseta {C[c].lower()} 1:1', 1080, 1080, bg(COLOR(n, c), 'center 40%') + LG(right=56, bottom=48))

s = piece('Lookbook de la sesión')
W, H = 1080, 1350
page(s, '00-portada', 'Portada en redes · 12 CAMISETAS, cero gravedad. (reemplaza la foto 1 en Instagram y Facebook)', W, H,
     bg(P45) + micro('LOOKBOOK · NO GRAVITY', 58)
     + head('12 CAMISETAS,', 'cero gravedad.', 100, 86, 112)
     + orbit_full(W, H, 540, 760, 520, 120, rot=-12, op=0.5, dot=340)
     + foto(HERO45, 188, 350, 704, 880, rot=-2.5, pos='center 30%', floor=1236)
     + LG(bottom=46))
order = [(3, 'espalda'), (1, 'frente'), (10, 'espalda'), (6, 'frente'), (8, 'espalda'), (2, 'frente'),
         (7, 'espalda'), (4, 'frente'), (9, 'espalda'), (12, 'espalda'), (5, 'espalda'), (11, 'espalda')]
for k, (n, lado) in enumerate(order, 1):
    extra = ' · solo en la página' if k > 10 else ''
    page(s, f'{k:02d}-{slug(D[n][1])}-{lado}', f'Foto {k} · {n:02d} {D[n][1]} {lado}{extra}', W, H, bg(MODC(n, lado, '45')))

# =============================================================== SOSTENIMIENTO
s = piece('Carrusel por diseño (plantilla x12)')
for n in [10, 7, 5, 3, 2, 12, 6, 9, 11, 8, 1, 4]:
    _, name, hd, ac, story, cols = D[n]
    sd = f'{s}/{SL[n]}'
    m = 1 if n % 2 else -1
    page(sd, '01-espalda', f'{n:02d} {name} · 1 espalda · {hd} {ac}', W, H,
         bg(P45) + head(hd, ac, 76, 92, 108, acc_rot=-3 * m, seed=n)
         + foto(LE(n, 'espalda'), 150 if m > 0 else 310, 346, 620, 826, rot=-2.5 * m, pos='center 32%', floor=1184)
         + planet(P(n, '-todo'), 830 if m > 0 else 250, 900, 340, W, H, orx=1.3, orot=-20 * m, dot=210 if m > 0 else -30)
         + firma(n, 1186) + LG(bottom=50))
    page(sd, '02-frente', f'{n:02d} {name} · 2 frente · ESCUDO EN el pecho.', W, H,
         bg(P45) + head('ESCUDO EN', 'el pecho.', 76, 92, 108, acc_rot=-3 * m, seed=n + 3)
         + sombra(540, 1150, 700)
         + frente_escudo(n, W, H, 90 if m > 0 else 350, 346, 640, 753, 2 * m, 820 if m > 0 else 230, 950 if m > 0 else 520, 330 if m > 0 else 300, label_y=1118)
         + firma(n, 1186) + LG(bottom=50))
    page(sd, '03-detalle', f'{n:02d} {name} · 3 detalle de la espalda', W, H,
         bg(P45) + micro('DETALLE', 66)
         + planet(P(n), 540, 560, 840, W, H, orx=1.18, ory=0.22, orot=-12 * m, dot=30 if m > 0 else 150)
         + body(story, 1024, 880, 31)
         + firma(n, 1186) + LG(bottom=50))
    page(sd, '04-colores', f'{n:02d} {name} · 4 colores · EN NEGRO Y tres colores más. ({", ".join(C[c] for c in cols)})', W, H,
         bg(P45) + head('EN NEGRO Y', 'tres colores más.', 76, 92, 108, acc_rot=-3 * m, seed=n + 1)
         + colores_orbita(n, cols, first_color(n), W, 326, 680, 810, 300, 375, m, label_top=1150)
         + firma(n, 1186) + LG(bottom=50))
    page(sd, '05-cierre', f'{n:02d} {name} · 5 cierre · CÓMPRALA EN toclex.com', W, H,
         bg(P45) + head('CÓMPRALA EN', 'toclex.com', 96, 92, 132, seed=n + 2)
         + body('o escríbenos por WhatsApp.', 380, 860, 32)
         + planet(P(n, '-todo'), 620 if m > 0 else 460, 800, 640, W, H, floor=1160, orx=1.3, orot=-16 * m, dot=200)
         + foto(COLOR(n, first_color(n)), 70 if m > 0 else 730, 830, 280, 350, rot=-5 * m, pos='center 40%')
         + micro(CIERRE, 1196, fs=13) + LG(bottom=50))

s = piece('Los primeros en llevarla')
page(s, '01-tarjeta-entrega', 'Tarjeta de entrega 1:1 · Gracias por tu compra.', 1080, 1080,
     bg(IMG + 'set-1x1-pared.jpg')
     + head('GRACIAS POR', 'tu compra.', 84, 84, 112)
     + foto(LE(3, 'espalda'), 150, 480, 330, 410, rot=-4, pos='center 30%')
     + planet(P(3, '-todo'), 690, 690, 400, 1080, 1080, orx=1.32, orot=-14, dot=200)
     + body('Si te tomas una foto con tu camiseta y nos etiquetas en Instagram, TikTok o Facebook, te compartimos.', 338, 800, 29)
     + micro(CIERRE, 948, fs=12, width=600) + LG(bottom=40))
page(s, '02-historia-invitacion', 'Historia 9:16 · ¿YA TIENES LA TUYA? Muéstranos.', 1080, 1920,
     bg(P916)
     + head(['¿YA TIENES', 'LA TUYA?'], 'Muéstranos.', 280, 104, 150, width=840)
     + micro('ETIQUÉTANOS Y TE COMPARTIMOS', 712)
     + orbit_full(1080, 1920, 540, 1110, 520, 120, rot=-14, op=0.6, dot=330)
     + marco(MODC(1, 'frente', '45'), 200, 780, 640, 690, rot=-3, pos='center 20%')
     + planet(P(1, '-escudo'), 880, 1350, 230, 1080, 1920, orbit=False)
     + LG(**L916))
page(s, '03-post-invitacion', 'Post 4:5 · ¿YA TIENES LA TUYA? Muéstranos.', 1080, 1350,
     bg(P45)
     + head(['¿YA TIENES', 'LA TUYA?'], 'Muéstranos.', 72, 96, 132)
     + orbit_full(1080, 1350, 540, 830, 520, 110, rot=-14, op=0.6, dot=330)
     + marco(MODC(6, 'frente', '45'), 250, 500, 560, 640, rot=2.5, pos='center 20%')
     + planet(P(6, '-escudo'), 860, 1050, 210, 1080, 1350, orbit=False)
     + micro('ETIQUÉTANOS Y TE COMPARTIMOS', 1196) + LG(bottom=50))
hueco = (orbit_full(1080, 1920, 540, 1020, 540, 130, rot=-14, op=0.6, dot=330)
         + marco(None, 170, 600, 740, 860, rot=-2, hueco='FOTO REAL DEL CLIENTE')
         + escapa('10-esc-0', 930, 640, 130, -8) + escapa('01-esc-1', 130, 1380, 90, 12)
         + escapa('08-esc-2', 150, 640, 70, 10))
page(s, '04-plantilla-foto-cliente', 'Plantilla 9:16 · YA TIENE la suya. (poner encima la foto real del cliente, con su permiso, y su mención)', 1080, 1920,
     bg(P916) + head('YA TIENE', 'la suya.', 290, 120, 150, width=840) + hueco + LG(**L916))

s = piece('Del boceto a la prenda')
W, H = 1080, 1350
page(s, '01-asi-nace', 'Slide 1 · ASÍ NACE un diseño.', W, H,
     bg(P45) + micro('FROM HERE · DE LA IDEA A LA PRENDA', 76)
     + planet(P(3, '-alt'), 540, 500, 760, W, H, floor=912, orx=1.25, orot=-16, dot=30)
     + head('ASÍ NACE', 'un diseño.', 944, 104, 118) + LG(bottom=50))
page(s, '02-la-idea', 'Slide 2 · La idea', W, H,
     bg(P45) + micro('LA IDEA', 96)
     + body('Un cohete que despega del patio de una casa de techo de zinc, como las de los pueblos de Sucre.', 160, 880, 46, weight=400)
     + head(None, 'De aquí para el mundo.', 520, 0, 92)
     + planet(P(3, '-escudo'), 540, 925, 440, W, H, floor=1176, orx=1.3, orot=14, dot=200) + LG(bottom=50))
arco = (sombra(540, 1208, 560)
        + "<div class='planet' data-box style='left:140px;top:96px;width:800px;height:1090px;border-radius:400px 400px 28px 28px'>"
        f"<img src='{IMG}boceto-arco.jpg' alt=''></div>")
page(s, '03-el-arte', 'Slide 3 · El arte completo de la espalda', W, H,
     bg(P45) + arco + orbit_full(W, H, 540, 430, 560, 110, rot=-14, op=0.6, dot=20) + LG(bottom=50))
page(s, '04-la-prenda', 'Slide 4 · La prenda: espalda, frente y escudo', W, H,
     bg(P45) + sombra(520, 1170, 760)
     + foto(LE(3, 'espalda'), 80, 150, 580, 920, rot=-3, pos='center 32%')
     + foto(LE(3, 'frente'), 590, 220, 410, 482, rot=3.5, pos='center 40%')
     + foto(LE(3, 'escudo'), 610, 690, 350, 440, rot=-2, pos='center 50%') + LG(bottom=50))
page(s, '05-idea-propia', 'Slide 5 · ¿TIENES UNA idea propia? HAZLO TUYO.', W, H,
     bg(P45) + head('¿TIENES UNA', 'idea propia?', 64, 92, 112)
     + body('La diseñamos contigo. Escríbenos por WhatsApp. <b style="font-weight:600">HAZLO TUYO.</b>', 316, 760, 27)
     + foto(MODC(9, 'frente', '45'), 196, 424, 688, 790, rot=2, pos='center 20%', floor=1232)
     + LG(bottom=50))

json.dump(jobs, open(HERE + '/jobs.json', 'w'), indent=0)
json.dump({'pieces': manifest, 'copies': copies}, open(HERE + '/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(jobs), 'páginas +', len(copies), 'copias')
for p in manifest:
    print(' ', len(p['assets']), p['title'])
