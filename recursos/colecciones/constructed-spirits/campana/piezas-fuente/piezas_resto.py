"""El resto de las piezas del lote v2 de CONSTRUCTED SPIRITS (ver piezas_v2.py y base_v2.py)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from base_v2 import *  # noqa: F401,F403
import base_v2 as B
from piezas_v2 import T, W45, H45, W916, H916, pie, color_zoom

R1 = 1580   # último y útil en 9:16 (abajo quedan ~340 px libres)


def pie916(lz, d, n=None, texto_izq=None):
    pie(lz, d, n, y=1500, texto_izq=texto_izq)


# ======================================================================== lámina v2 con texto (4:5)

def lamina_texto(n, yin=2250, yout=2250, colores=False, semilla=None):
    """La estructura de la lámina v2 aprobada a 4:5, sin rótulos técnicos, con sello + nombre + frase.
    La veta entra por la izquierda a yin y sale por la derecha a yout (a escala 2160): así los slides encadenan."""
    S = 2
    w, h = W45 * S, H45 * S
    V.W, V.H = w, h
    lz = V.fondo()
    d = ImageDraw.Draw(lz)
    fre, esp = tomas(n)
    ecx, ecy, ed = 1750, 1830, 680
    V.halo(lz, ecx, ecy, ed * 0.36, ed * 0.60)
    v = Veta(w, h, semilla or 11)
    v.trazo([(-60, yin), (60, yin - 160), (160, 1500), (420, 1000), (900, 760), (1300, 1000), (1470, 1180)], 7.5, amp=9, ramas=3)
    v.lima_a([(1460, 1170), (1520, 1300), (ecx - ed * 0.31, ecy - ed * 0.40)], 13.0, amp=3.0)
    v.trazo([(ecx + ed * 0.05, ecy + ed * 0.49), (1900, 2300), (2060, yout + 20), (2240, yout)], 6.0, amp=8, ramas=1)
    v.pintar(lz)
    ex, ey, ew, eh, ea = 780, 1520, 1300, 1690, -1.4
    e = V.recorte(esp, *V.RECORTE_ESPALDA, ew, eh).filter(ImageFilter.UnsharpMask(radius=1.2, percent=28, threshold=3))
    V.pegar(lz, e, ex, ey, ea)
    V.pegar(lz, V.recorte(fre, *V.RECORTE_FRENTE, 500, 602), 1790, 880, 3.0, sombra=0.8)
    V.pegar(lz, escudo_img(n, ed), ecx, ecy, 0, mascara=circulo(ed), sombra=0.9)
    # titular
    d.ellipse([120, 150, 232, 262], fill=LIMA)
    f = bah(48, 'Bold')
    t = f'{n:02d}'
    d.text((176 - d.textlength(t, font=f) / 2, 178), t, font=f, fill=GRAFITO)
    fn = bah(190, 'Bold Condensed')
    d.text((280, 96), NOMBRE[n], font=fn, fill=GRAFITO)
    fs = sitka(120)
    while d.textlength(FRASE1[n], font=fs) > 1800:
        fs = sitka(fs.size - 6)
    d.text((282, 316), FRASE1[n], font=fs, fill=COBALTO)
    # pie
    if colores:
        cols = ' · '.join(['NEGRO'] + [c.upper() for c in COLORES[n]])
        d.ellipse([120, 2480, 148, 2508], fill=LIMA)
        V.espaciado(d, 172, 2470, cols, bah(40, 'Bold'), GRAFITO, 7)
    else:
        d.ellipse([120, 2480, 148, 2508], fill=LIMA)
        V.espaciado(d, 172, 2470, 'CONSTRUCTED SPIRITS', bah(40, 'Bold'), GRAFITO, 9)
    V.espaciado(d, 172, 2536, 'CAMISETA UNISEX · TALLAS S A XL', bah(34, 'SemiBold'), NOTA, 7)
    out = lz.resize((W45, H45), Image.LANCZOS)
    logo(out, W45 - 60, 1236, h=40)
    return out


# ======================================================================== Carrusel Los 12

Y12 = [2250, 2180, 2290, 2210, 2140, 2270, 2200, 2300, 2160, 2240, 2190, 2280, 2230, 2250]


def los12():
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 7)
    v.trazo([(-40, 330), (300, 360), (700, 330), (1120, 380)], 5, amp=7, ramas=2)
    v.trazo([(980, 1060), (1060, Y12[0] / 2 - 10), (1120, Y12[0] / 2)], 4, amp=4)
    v.pintar(lz)
    cajas, lado = muro(lz, 64, 380, 952)
    titular(d, 64, 64, '¿QUÉ TE', 'construye a ti?', s1=110, s2=96)
    micro(d, 64, 1250, 'DESLIZA Y ESCOGE LA TUYA', 28)
    logo(lz, W45 - 64, 1232, h=40)
    guardar(lz, 'carrusel-los-12/01-portada.jpg', T['l12'], 'Slide 1 · Portada: los 12 escudos + ¿QUÉ TE construye a ti?')
    for n in range(1, 13):
        im = lamina_texto(n, Y12[n - 1], Y12[n], semilla=11 + n)
        guardar(im, f'carrusel-los-12/{n + 1:02d}-{SLUG[n]}.jpg', T['l12'], f'Slide {n + 1} · {n:02d} {NOMBRE[n]} · {FRASE1[n]}')


# ======================================================================== teasers

def teaser(n, box, l1, l2, micro45, micro916, carpeta, titulo, label45, luz=False):
    for fmt in ('45', '916'):
        w, h = (W45, H45) if fmt == '45' else (W916, H916)
        lz = papel(w, h)
        d = ImageDraw.Draw(lz)
        cw = 860 if fmt == '45' else 960
        ch = 720 if fmt == '45' else 960
        cont = arte_en_tela(n, cw, ch, box, margen=0.04)
        frag, q = fragmento(cont, seed=30 + n, quebrado='abajo' if not luz else 'izquierda', prof=0.12)
        fx = (w - frag.width) // 2
        fy = 90 if fmt == '45' else 280
        if luz:   # la luz del farol se sale de la piedra: el halo se derrama hacia afuera
            halo(lz, fx + frag.width - 40, fy + frag.height * 0.42, 120, 420, dx=0, dy=0, paso=11)
        v = Veta(w, h, 50 + n)
        ty = fy + frag.height + (90 if fmt == '45' else 70)
        v.trazo([(w + 40, fy + 120), (w - 40, fy + 260), (w - 70, fy + 420)], 4.5, amp=5, ramas=1)
        if not luz:   # la costura lima del arte sale de la piedra y baja por la derecha hasta la marca
            yl = 1200 if fmt == '45' else 1470
            v.lima_a([(fx + frag.width * 0.80, fy + frag.height - 50), (fx + frag.width * 0.83, ty + 40),
                      (w - 150, ty + 160), (w - 175, yl)], 7, amp=4)
        v.pintar(lz)
        pegar_rgba(lz, frag, fx, fy, sombra=0.9)
        if not luz:
            lascas(lz, fx, fy, q, cuantas=4, seed=n, tam=(18, 42), salto=(0, 14))
        yb = titular(d, 64, ty, l1, l2, s1=118, s2=104, maxw=720)
        if fmt == '45':
            micro(d, 64, 1250, micro45, 26)
            logo(lz, w - 64, 1232, h=40)
            guardar(lz, f'{carpeta}/01-teaser.jpg', titulo, label45)
        else:
            micro(d, 64, yb + 30, micro916, 26)
            logo(lz, w - 64, 1500, h=40)
            guardar(lz, f'{carpeta}/02-estado-whatsapp.jpg', titulo, 'Estado de WhatsApp 9:16 · ' + micro916)


def teasers():
    teaser(8, DETALLE[8][1], '¿QUÉ TE', 'construye a ti?', 'CONSTRUCTED SPIRITS · FALTAN 2 DÍAS',
           'FALTAN 2 DÍAS · ESCRÍBENOS Y TE AVISAMOS', 'teaser-1-la-grieta', T['t1'],
           'Post 4:5 · ¿QUÉ TE construye a ti? (rostro de MENDED; la costura lima sale de la piedra)')
    teaser(3, DETALLE[3][1], 'VES LO QUE', 'otros no ven.', 'CONSTRUCTED SPIRITS · FALTAN 3 DÍAS',
           'FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS', 'teaser-2-la-luz', T['t2'],
           'Post 4:5 · VES LO QUE otros no ven. (el farol de THE WATCHER; su luz se sale de la piedra)', luz=True)


# ======================================================================== cuenta regresiva (9:16)

def cuenta():
    c = 'historias-de-cuenta-regresiva'
    # 1 · MAÑANA: el bloque con la veta que sube al hueco del sticker
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    b = bloque(900)
    bx, by = 40, 1200                    # el borde de abajo corta el bloque (no se ve la esquina partida)
    v = Veta(W916, H916, 61)
    v.lima_a([(bx + 600, by + 60), (bx + 560, 1050), (bx + 650, 900), (bx + 600, 760)], 8, amp=4)
    v.trazo([(W916 + 40, 900), (900, 980), (820, 1100)], 4.5, amp=5, ramas=1)
    v.pintar(lz)
    pegar_rgba(lz, b, bx, by, sombra=0.9)
    titular(d, 64, 262, 'MAÑANA.', '', s1=170)
    micro(d, 64, 446, 'CONSTRUCTED SPIRITS', 26)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/01-manana.jpg', T['cr'], 'Historia 1 · MAÑANA. (el recuadro marca dónde va el sticker de cuenta regresiva)')
    # 2 · el muro de los 12
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    v = Veta(W916, H916, 62)
    v.trazo([(-40, 600), (200, 560), (500, 620), (1120, 540)], 5, amp=7, ramas=2)
    v.lima_a([(40, 1300), (80, 1360), (150, 1440)], 6)
    v.pintar(lz)
    muro(lz, 64, 560, 952)
    titular(d, 64, 270, 'MAÑANA SALEN', 'las 12.', s1=120, s2=104)
    pie916(lz, d, texto_izq='CONSTRUCTED SPIRITS')
    guardar(lz, f'{c}/02-pedestal.jpg', T['cr'], 'Historia 2 · MAÑANA SALEN las 12. (los 12 escudos en su muro)')
    # 3 · encuesta: tu gente, tu tierra, tus ganas
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    D = 400
    pos = [(9, 320, 750, 'MI GENTE'), (5, 750, 850, 'MI TIERRA'), (11, 500, 1130, 'MIS GANAS')]
    v = Veta(W916, H916, 63)
    v.trazo([(-40, 560), (120, 600), (260, 700)], 5, amp=6, ramas=1)
    v.trazo([(W916 + 40, 1100), (900, 1150), (760, 1240)], 4, amp=5)
    v.pintar(lz)
    for n, x, y, _ in pos:
        escudo_circulo(lz, n, x, y, D)
    for n, x, y, lab in pos:
        f = bah(30, 'Bold')
        tw = d.textlength(lab, font=f) + 40
        d.rounded_rectangle([x - tw / 2, y + D / 2 - 30, x + tw / 2, y + D / 2 + 22], 26, fill=LIMA)
        d.text((x - d.textlength(lab, font=f) / 2, y + D / 2 - 24), lab, font=f, fill=GRAFITO)
    titular(d, 64, 270, '¿QUÉ TE', 'construye a ti?', s1=120, s2=104)
    logo(lz, W916 - 64, 282, h=40)
    guardar(lz, f'{c}/03-preguntas.jpg', T['cr'], 'Historia 3 · ¿QUÉ TE construye a ti? (KINDRED, ROOTED, LEAP; el recuadro es para la encuesta Mi gente · Mi tierra · Mis ganas)')
    # 4 · estado de WhatsApp
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    v = Veta(W916, H916, 64)
    v.trazo([(-40, 560), (300, 530), (1120, 600)], 5, amp=7, ramas=2)
    v.pintar(lz)
    muro(lz, 64, 560, 952)
    titular(d, 64, 270, 'MAÑANA', 'sale.', s1=130, s2=110)
    texto(d, 64, 1300, 'Mañana salen las 12 camisetas de CONSTRUCTED SPIRITS. Escríbenos y te las mandamos primero.', 40, GRAFITO, 'SemiBold', maxw=950)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/04-estado-whatsapp.jpg', T['cr'], 'Estado de WhatsApp · MAÑANA sale.')


# ======================================================================== portada web (la imagen principal, sin texto)

def portada():
    a = Image.open(SEED / 'imagen-principal-16x9.jpg').convert('RGB')
    guardar(a, 'portada-web-de-la-coleccion/01-portada-16x9.jpg', T['web'], 'Banner web 16:9 · imagen principal sin texto (la tienda pone nombre y botón)', q=93)
    b = cover(Image.open(SEED / 'imagen-principal-4x5.jpg').convert('RGB'), W45, H45)
    guardar(b, 'portada-web-de-la-coleccion/02-portada-movil-4x5.jpg', T['web'], 'Recorte móvil 4:5 · 1080×1350, sin texto', q=93)


# ======================================================================== historias del lanzamiento (9:16)

def historia_diseno(n, l1, l2):
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    cw, ch = 860, 1000
    x0, y0 = (W916 - cw) // 2, 500
    v = Veta(W916, H916, 70 + n)
    v.trazo([(1120, 560), (1020, 640), (1000, 900)], 5, amp=6, ramas=1)
    v.lima_a([(30, 1000), (50, 1110), (90, 1200)], 7)
    v.pintar(lz)
    pedestal(lz, W916 / 2, y0 + ch - 70, 980)
    pegar(lz, nitida(cover(foto(n, 'zoom-e'), cw, ch, 0.5, 0.2)), x0 + cw / 2, y0 + ch / 2, 1.0 if n % 2 else -1.0)
    escudo_circulo(lz, n, x0 + 70, y0 + ch - 160, 260)   # abajo, sobre el pantalón: no tapa ningún estampado
    titular(d, 64, 270, l1, l2, s1=110, s2=96, maxw=950)
    pie916(lz, d, n)
    return lz


def hoy():
    c = 'historias-del-lanzamiento'
    # 1 · HOY: el bloque se parte y sale la espalda de 01
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    b = bloque(760)
    m = Image.new('L', b.size, 0)
    rng = np.random.default_rng(3)
    xs = [b.width * 0.5 + rng.uniform(-30, 30) for _ in range(9)]
    pts = [(xs[i], b.height * i / 8) for i in range(9)]
    ImageDraw.Draw(m).polygon([(0, 0)] + pts + [(0, b.height)], fill=255)
    izq = b.copy(); izq.putalpha(ImageChops.multiply(b.getchannel('A'), m))
    der = b.copy(); der.putalpha(ImageChops.multiply(b.getchannel('A'), ImageChops.invert(m)))
    izq = izq.crop(izq.getbbox()).rotate(5, resample=Image.BICUBIC, expand=True)
    der = der.crop(der.getbbox()).rotate(-5, resample=Image.BICUBIC, expand=True)
    pegar_rgba(lz, izq, -150, 1060, sombra=0.9)
    pegar_rgba(lz, der, W916 - der.width + 150, 1080, sombra=0.9)
    cw, ch = 820, 1000
    v = Veta(W916, H916, 81)
    v.lima_a([(W916 / 2 + 20, 1560), (W916 / 2 - 10, 1640), (W916 / 2 + 30, 1760)], 8)
    v.pintar(lz)
    pegar(lz, nitida(cover(foto(1, 'zoom-e'), cw, ch, 0.5, 0.2)), W916 / 2, 450 + ch / 2, -1.0)
    lascas(lz, W916 / 2 - 420, 1100, [(0, 0), (40, 60), (800, 10), (840, 90), (60, 200), (780, 240)], cuantas=6, seed=5,
           tam=(22, 50), salto=(0, 20))
    titular(d, 64, 262, 'HOY.', '', s1=180)
    micro(d, 360, 330, 'CONSTRUCTED SPIRITS · YA DISPONIBLE', 26)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/01-hoy.jpg', T['hoy'], 'Historia 1 · HOY. (el bloque se parte y sale THE SIGNATURE)')
    guardar(historia_diseno(8, 'MÁS FUERTE POR', 'la cicatriz.'), f'{c}/02-mended.jpg', T['hoy'],
            'Historia 3 · MENDED de espalda (espacio arriba de la foto para la encuesta ¿La llevarías?)')
    guardar(historia_diseno(5, 'SOY DE', 'aquí.'), f'{c}/03-rooted.jpg', T['hoy'], 'Historia 4 · ROOTED de espalda')
    guardar(historia_diseno(11, 'SALTA SIN', 'esperar permiso.'), f'{c}/04-leap.jpg', T['hoy'],
            'Historia 5 · LEAP de espalda (mención: etiqueta a quien salta sin esperar permiso)')
    # 6 · colores
    n = 8
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    cs = colores_orden(n)
    v = Veta(W916, H916, 86)
    v.trazo([(-40, 560), (300, 600), (700, 560), (1120, 620)], 5, amp=7, ramas=2)
    v.pintar(lz)
    pegar(lz, nitida(cover(color_zoom(n, cs[1]), 430, 540)), 235, 760, 2.0, sombra=0.8)
    pegar(lz, nitida(cover(color_zoom(n, cs[2]), 430, 540)), W916 - 235, 1240, -2.0, sombra=0.8)
    pegar(lz, nitida(cover(color_zoom(n, cs[0]), 720, 900)), W916 / 2, 1010, -0.8)
    titular(d, 64, 270, 'EN NEGRO', 'y tres colores más.', s1=120, s2=100)
    micro(d, 64, 1500, 'CADA DISEÑO TIENE LOS SUYOS', 24)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/05-colores.jpg', T['hoy'], 'Historia 6 · EN NEGRO y tres colores más (MENDED en azul marino, blanco y beige)')
    # 7 · cómo comprar
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    v = Veta(W916, H916, 87)
    v.trazo([(W916 + 40, 420), (900, 470), (860, 600)], 5, amp=6, ramas=1)
    v.lima_a([(40, 1060), (50, 1150), (80, 1190)], 6)
    v.pintar(lz)
    pegar(lz, ficha(2).resize((640, 640), Image.LANCZOS), 64 + 320 + 140, 480 + 320, 1.5)
    titular(d, 64, 262, 'CÓMO', 'comprar.', s1=120, s2=100)
    pasos = ['Escoge el número.', 'Escoge color y talla (S a XL) en toclex.com.',
             '¿Prefieres el chat? Escríbenos por WhatsApp y te mandamos el link de pago.']
    y = 1170
    for i, p in enumerate(pasos, 1):
        sello(d, 64, y - 4, i, dia=56)
        y = texto(d, 150, y, p, 40, GRAFITO, 'SemiBold', maxw=860) + 26
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/06-como-comprar.jpg', T['hoy'], 'Historia 7 · CÓMO comprar (sticker de enlace a toclex.com; fijar en destacadas COMPRAR)')


# ======================================================================== catálogo y Marketplace (1:1)

def personas(img, hasta=0.62):
    """Caja de la pareja en una foto de la sesión (ropa y piel oscuras sobre la pared gris), arriba de `hasta`."""
    a = np.asarray(img.convert('L')).astype(np.int16)
    h = int(img.height * hasta)
    m = (a[:h] < 75).astype(np.uint8) * 255
    mi = Image.fromarray(m).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(7))
    col = np.asarray(mi).mean(0)
    xs = np.where(col > 6)[0]
    row = np.asarray(mi).mean(1)
    ys = np.where(row > 4)[0]
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def espalda_11(n):
    """Las dos espaldas de la sesión de la cintura a la cabeza, 1:1, con aire a los lados: nadie cortado en el borde."""
    im = foto(n, 'mod-e')
    x0, y0, x1, y1 = personas(im)
    lado = int(min(im.width, max((x1 - x0) * 1.30, 1100)))
    cx = (x0 + x1) / 2
    left = int(max(0, min(im.width - lado, cx - lado / 2)))
    top = int(max(0, y0 - lado * 0.05))
    return nitida(im.crop((left, top, left + lado, top + lado)).resize((1080, 1080), Image.LANCZOS), 26)


def color_11(n):
    return nitida(cover(foto(n, color_principal(n)), 1080, 1080, 0.5, 0.4), 34)


def frente_11(n):
    fre, _ = tomas(n)
    px0, py0, px1, py1 = pecho(n)
    cx = 580
    lado = 600                            # de la cabeza al pecho, sin el brazo de Valentina en el borde
    top = 215
    im = fre.crop((cx - lado // 2, top, cx + lado // 2, top + lado)).resize((1080, 1080), Image.LANCZOS)
    return nitida(im, 40)


def logo_foto(im, izquierda=False):
    """Logo abajo: claro si el fondo es oscuro, oscuro si es claro (nunca oscuro sobre tela negra). En el frente va a
    la izquierda, lejos del escudo (pecho izquierdo de quien la lleva = derecha de la foto)."""
    x0 = 40 if izquierda else im.width - 300
    zona = im.crop((x0, im.height - 120, x0 + 260, im.height - 40)).convert('L')
    claro = np.asarray(zona).mean() < 120
    if izquierda:
        wm = Image.open(RAIZ / 'web/public/brand' / ('toclex-logo-light.png' if claro else 'toclex-logo.png')).convert('RGBA')
        wm = wm.crop(wm.getbbox())
        wm = wm.resize((int(wm.width * 38 / wm.height), 38), Image.LANCZOS)
        im.paste(wm, (48, im.height - 100), wm)
    else:
        logo(im, im.width - 48, im.height - 100, h=38, claro=claro, slogan=False)
    return im


def catalogo():
    for n in range(1, 13):
        base = f'catalogo-de-whatsapp/{n:02d}-{SLUG[n]}'
        guardar(ficha(n), f'{base}-1-ficha.jpg', T['cat'], f'{NOMBRE[n]} · 1 ficha 1:1 (lámina con texto)')
        guardar(espalda_11(n), f'{base}-2-espalda.jpg', T['cat'], f'{NOMBRE[n]} · 2 espalda con modelo 1:1')
        c = color_principal(n)
        guardar(color_11(n), f'{base}-3-{c}.jpg', T['cat'], f'{NOMBRE[n]} · 3 camiseta {c.replace("-", " ")} 1:1')


def marketplace():
    for n in range(1, 13):
        base = f'marketplace-y-grupos-de-facebook/{n:02d}-{SLUG[n]}'
        guardar(ficha(n), f'{base}-1-ficha.jpg', T['mk'], f'{NOMBRE[n]} · 1 ficha 1:1 (foto principal)')
        guardar(logo_foto(espalda_11(n)), f'{base}-2-espalda.jpg', T['mk'], f'{NOMBRE[n]} · 2 espalda con modelo 1:1')
        guardar(logo_foto(frente_11(n), izquierda=True), f'{base}-3-frente.jpg', T['mk'], f'{NOMBRE[n]} · 3 frente de cerca 1:1 (escudo en el pecho)')
        c = color_principal(n)
        guardar(color_11(n), f'{base}-4-{c}.jpg', T['mk'], f'{NOMBRE[n]} · 4 camiseta {c.replace("-", " ")} 1:1')


# ======================================================================== lookbook

ORDEN_LB = [(1, 'e', 'entero'), (1, 'e', 'cerca'), (2, 'f', 'entero'), (11, 'e', 'cerca'), (5, 'f', 'cerca'),
            (8, 'e', 'entero'), (6, 'f', 'entero'), (9, 'e', 'cerca'), (4, 'f', 'entero'), (12, 'e', 'entero'),
            (7, 'e', 'cerca'), (3, 'e', 'cerca'), (10, 'e', 'cerca')]


def pared(im):
    """Máscara de la pared gris del set (sin personas ni bloques): la veta pasa por detrás."""
    a = np.asarray(im.convert('RGB')).astype(np.int16)
    L_ = a.mean(2)
    sat = a.max(2) - a.min(2)
    m = ((L_ > 120) & (L_ < 205) & (sat < 26)).astype(np.uint8) * 255
    return Image.fromarray(m).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))


def lookbook():
    c = 'lookbook-de-la-sesion'
    lz = cover(Image.open(SEED / 'imagen-principal-4x5.jpg').convert('RGB'), W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 91)
    v.trazo([(1120, 250), (1000, 270), (900, 300)], 6, amp=5, ramas=1)
    v.lima_a([(905, 300), (840, 330), (770, 352)], 8, amp=2)
    v.pintar(lz, mascara=pared(lz))
    titular(d, 470, 40, 'LO QUE TE CONSTRUYE,', 'llévalo puesto.', s1=66, s2=58, maxw=580)
    micro(d, 48, 1290, 'LOOKBOOK · CONSTRUCTED SPIRITS', 22)
    logo(lz, W45 - 48, 1262, h=36)
    guardar(lz, f'{c}/00-portada.jpg', T['lb'], 'Portada en redes · LO QUE TE CONSTRUYE, llévalo puesto. (reemplaza la foto 1 en Instagram y Facebook)')
    for i, (n, cara, plano) in enumerate(ORDEN_LB, 1):
        k = ('zoom-' if plano == 'cerca' else 'mod-') + cara
        im = cover(foto(n, k), W45, H45)
        lado = 'espalda' if cara == 'e' else 'frente'
        nota = ' (solo en la página)' if i >= 11 else (' (cierre en redes)' if i == 10 else '')
        guardar(im, f'{c}/{i:02d}-{SLUG[n]}-{lado}-{plano}.jpg', T['lb'], f'Foto {i} · {NOMBRE[n]} {lado}, {"de cerca" if plano == "cerca" else "entero"}{nota}', q=93)


# ======================================================================== los primeros en llevarla

def marco(foto_rgb, canto=26):
    w, h = foto_rgb.size
    out = marmol(w + 2 * canto, h + 2 * canto)
    out.paste(foto_rgb, (canto, canto))
    dd = ImageDraw.Draw(out)
    dd.rectangle([canto - 2, canto - 2, canto + w + 1, canto + h + 1], outline=(96, 90, 84), width=2)
    return out


def primeros():
    c = 'los-primeros-en-llevarla'
    # tarjeta de entrega 1:1
    lz = papel(1080, 1080)
    d = ImageDraw.Draw(lz)
    v = Veta(1080, 1080, 95)
    v.trazo([(-40, 330), (60, 420), (90, 600)], 5, amp=6, ramas=1)
    v.lima_a([(1040, 300), (1000, 420), (930, 520)], 7)
    v.pintar(lz)
    pedestal(lz, 540, 790, 860)
    pegar(lz, nitida(cover(foto(1, 'zoom-e'), 760, 560, 0.5, 0.22)), 500, 260 + 280, -1.0)
    escudo_circulo(lz, 1, 870, 700, 230)
    titular(d, 64, 48, 'GRACIAS POR', 'tu compra.', s1=96, s2=84)
    texto(d, 64, 880, 'Si te tomas una foto con tu camiseta y nos etiquetas en Instagram, TikTok o Facebook, te compartimos.', 32, GRAFITO, 'SemiBold', maxw=680)
    logo(lz, 1080 - 56, 960, h=40)
    guardar(lz, f'{c}/01-tarjeta-entrega.jpg', T['pr'], 'Tarjeta para la entrega 1:1 (WhatsApp y dentro del paquete)')
    # historia de invitación 9:16
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    v = Veta(W916, H916, 96)
    v.trazo([(-40, 600), (60, 700), (60, 1000)], 5, amp=6, ramas=1)
    v.lima_a([(1040, 1380), (980, 1450), (900, 1520)], 7)
    v.pintar(lz)
    pegar(lz, marco(nitida(cover(foto(9, 'zoom-e'), 820, 940, 0.5, 0.2))), W916 / 2, 520 + 496, 1.2)
    titular(d, 64, 270, '¿YA TIENES LA TUYA?', 'Muéstranos.', s1=104, s2=96, maxw=950)
    micro(d, 64, 1520, 'ETIQUÉTANOS Y TE COMPARTIMOS', 24)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/02-historia-invitacion.jpg', T['pr'], 'Historia de invitación 9:16 · ¿YA TIENES LA TUYA? Muéstranos.')
    # post 4:5
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 97)
    v.trazo([(1120, 400), (1020, 460), (1000, 700)], 5, amp=6, ramas=1)
    v.pintar(lz)
    pedestal(lz, 540, 1140, 920)
    pegar(lz, marco(nitida(cover(foto(9, 'zoom-e'), 760, 820, 0.5, 0.2))), 540, 300 + 436, -1.0)
    titular(d, 64, 56, '¿YA TIENES LA TUYA?', 'Muéstranos.', s1=100, s2=90, maxw=950)
    micro(d, 64, 1276, 'ETIQUÉTANOS Y TE COMPARTIMOS', 24)
    logo(lz, W45 - 64, 1262, h=40)
    guardar(lz, f'{c}/03-post-invitacion.jpg', T['pr'], 'Post de invitación 4:5 · ¿YA TIENES LA TUYA? Muéstranos.')
    # plantilla para la foto del cliente
    lz = papel(W916, H916)
    d = ImageDraw.Draw(lz)
    v = Veta(W916, H916, 98)
    v.trazo([(-40, 560), (80, 640), (70, 900)], 5, amp=6, ramas=1)
    v.lima_a([(1040, 600), (1000, 700), (960, 760)], 7)
    v.pintar(lz)
    pedestal(lz, W916 / 2, 1430, 1000)
    hueco = Image.new('RGB', (820, 960), (150, 144, 137))
    dh = ImageDraw.Draw(hueco)
    for y in range(0, 960, 6):
        dh.line([(0, y), (820, y)], fill=(146, 140, 133))
    micro(dh, 410, 460, 'FOTO REAL DEL CLIENTE', 30, color=(70, 66, 62), centro=True)
    pegar(lz, marco(hueco), W916 / 2, 500 + 506, 0.8)
    titular(d, 64, 270, 'YA TIENE', 'la suya.', s1=120, s2=104)
    logo(lz, W916 - 64, 1500, h=40)
    guardar(lz, f'{c}/04-plantilla-foto-cliente.jpg', T['pr'], 'Plantilla 9:16 para la foto real del cliente · YA TIENE la suya. (se pone la foto dentro del marco)')


# ======================================================================== del boceto a la prenda (06 UNFINISHED)

def boceto():
    c = 'del-boceto-a-la-prenda'
    n = 6
    # 1 · así nace: el arte sale del bloque
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 101)
    v.trazo([(-40, 420), (100, 480), (150, 700)], 5, amp=6, ramas=1)
    v.pintar(lz)
    b = bloque(900)
    pegar_rgba(lz, b, (W45 - b.width) / 2, 980, sombra=0.9)
    cont = arte_en_tela(n, 700, 800, None, margen=0.05)
    frag, q = fragmento(cont, seed=61, quebrado='abajo', prof=0.10)
    fx, fy = (W45 - frag.width) // 2, 300
    pegar_rgba(lz, frag, fx, fy, sombra=0.9)
    lascas(lz, fx, fy, q, cuantas=6, seed=6, tam=(22, 52), salto=(0, 30))
    titular(d, 64, 56, 'ASÍ NACE', 'un diseño.', s1=104, s2=92)
    micro(d, 640, 92, 'UNFINISHED', 24)
    micro(d, 640, 132, 'DE LA IDEA A LA PRENDA', 24, punto=False)
    guardar(lz, f'{c}/01-asi-nace.jpg', T['bo'], 'Slide 1 · ASÍ NACE un diseño. (UNFINISHED sale del bloque)')
    # 2 · la idea
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 102)
    v.trazo([(1120, 560), (1000, 600), (900, 700)], 5, amp=6, ramas=1)
    v.lima_a([(80, 760), (180, 820), (300, 870)], 7)
    v.pintar(lz)
    escudo_circulo(lz, n, 600, 900, 560)
    titular(d, 64, 64, 'LA IDEA', '', s1=104)
    y = texto(d, 64, 200, 'Una figura que todavía está saliendo del bloque, con las últimas letras sin terminar.', 44, GRAFITO, 'SemiBold', maxw=940)
    d.text((64, y + 10), FRASE1[n], font=sitka(72), fill=COBALTO)
    pie(lz, d, n)
    guardar(lz, f'{c}/02-la-idea.jpg', T['bo'], 'Slide 2 · La idea + el escudo')
    # 3 · el arte completo
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    halo(lz, 860, 260, 80, 240)
    a = arte_rgba(n)
    cw = 880
    ch = int(min(1000, cw * a.height / a.width * 0.98))
    frag, q = fragmento(arte_en_tela(n, cw, ch, None, margen=0.05), seed=63, quebrado='derecha', prof=0.08)
    pegar_rgba(lz, frag, (W45 - frag.width) // 2 - 10, 150, sombra=0.9)
    lascas(lz, (W45 - frag.width) // 2 - 10, 150, q, cuantas=4, seed=63, tam=(18, 40), salto=(0, 10), dir_=(1, 0))
    micro(d, 64, 82, 'EL ARTE · ESPALDA', 26)
    pie(lz, d, n)
    guardar(lz, f'{c}/03-el-arte.jpg', T['bo'], 'Slide 3 · El arte de la espalda completo')
    # 4 · la prenda: lámina v2 con texto
    guardar(lamina_texto(n, colores=True, semilla=66), f'{c}/04-la-prenda.jpg', T['bo'], 'Slide 4 · La prenda: espalda, frente y escudo')
    # 5 · hazlo tuyo
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    fre, _ = tomas(n)
    v = Veta(W45, H45, 105)
    v.trazo([(-40, 900), (120, 960), (200, 1100)], 5, amp=6, ramas=1)
    v.pintar(lz)
    pedestal(lz, 560, 1110, 860)
    card = V.recorte(fre, 600, 300, 556, 640, 780)   # sin el brazo de Valentina en el borde
    pegar(lz, nitida(card), 560, 375 + 390, -1.2)
    titular(d, 64, 56, '¿TIENES UNA', 'idea propia?', s1=104, s2=92)
    d.text((64, 268), 'La diseñamos contigo. Escríbenos por WhatsApp.', font=bah(40, 'SemiBold'), fill=GRAFITO)
    logo(lz, W45 - 64, 1232, h=40)
    guardar(lz, f'{c}/05-hazlo-tuyo.jpg', T['bo'], 'Slide 5 · ¿TIENES UNA idea propia? La diseñamos contigo.')


# ======================================================================== reel 4: las portadas se quedan

def reel4():
    src = SEED / 'campana/reel-4-una-virtud-plantilla-x12'
    for n in range(1, 13):
        p = src / f'{n:02d}-{SLUG[n]}-portada.jpg'
        im = Image.open(p).convert('RGB')
        guardar(im, f'reel-4-una-virtud-plantilla-x12/{n:02d}-{SLUG[n]}-portada.jpg', T['r4'], f'{n:02d} {NOMBRE[n]} · portada 4:5', q=95)
