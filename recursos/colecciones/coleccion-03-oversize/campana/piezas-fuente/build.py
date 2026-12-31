"""Arma las piezas de la fase 1 de la campaña de MARKED con lo que ya existe (fotos, arte aprobado, set).
0 créditos. Uso:  python build.py [nombre-de-pieza ...]   (sin argumentos arma todas)
Salida: ../salida/<slug-de-la-pieza>/NN-*.jpg  +  ../salida/recursos.json
"""
import json
import os
import shutil
import sys

from PIL import Image

import mk
from mk import HUESO, LIMA, NOCHE, PANEL, VIOLETA

R = mk.ROOT
DATA = R + '/api/database/seeders/data/toclex/colecciones/marked'
COL = R + '/recursos/colecciones/coleccion-03-oversize'
OUT = os.path.join(os.path.dirname(mk.HERE), 'salida')
SET_ESQUINA = COL + '/set/set-esquina-2k.jpg'
SET_CALLE = COL + '/set/set-calle-mojada-2k.jpg'

# Diseños: nombre, frase del frente, «lo tuyo» (palabra del reel), recorte del detalle en el PNG de la espalda
D = {
    1: dict(slug='01-pieza-unica', name='PIEZA ÚNICA', frase='NO NACÍ\nPARA SER COPIA', tuyo='TU ESTILO', dt='uno marcado entre todos.',
            det=(0.0, 0.33, 1.0, 1.0), linea='Una multitud igual y uno marcado con corona y llamas.'),
    2: dict(slug='02-a-mi-ritmo', name='A MI RITMO', frase='NADIE\nME APURA', tuyo='TU RITMO', dt='cruzando a su tiempo.',
            det=(0.0, 0.30, 1.0, 1.0), linea='Las 3 a. m., la calle vacía y alguien que cruza a su tiempo.'),
    3: dict(slug='03-los-de-siempre', name='LOS DE SIEMPRE', frase='LOS MISMOS\nDE LA FOTO', tuyo='TU GENTE', dt='los de siempre, con corona.',
            det=(0.0, 0.30, 1.0, 1.0), linea='Los cinco de siempre, con corona. Los de la foto, tachados.'),
    4: dict(slug='04-sin-ruido', name='SIN RUIDO', frase='UNA\nDE CIEN', tuyo='TU BRILLO', dt='una entre cien estrellas.',
            det=(0.0, 0.33, 1.0, 1.0), linea='Veinte estrellas tachadas y una sola con corona.'),
    5: dict(slug='05-sin-miedo', name='SIN MIEDO', frase='EL MIEDO\nSE QUEDÓ ATRÁS', tuyo='TU PASO', dt='la sombra se queda atrás.',
            det=(0.0, 0.33, 1.0, 1.0), linea='Alguien sigue caminando y su sombra se queda encerrada atrás.'),
    6: dict(slug='06-en-paz', name='EN PAZ', frase='DE LO QUE SE FUE,\nALGO NACE', tuyo='TU CALMA', dt='de la ceniza, un brote.',
            det=(0.0, 0.40, 1.0, 1.0), linea='Un papel quemado y, de la ceniza, un brote.'),
    7: dict(slug='07-la-promesa', name='LA PROMESA', frase='QUE NO\nFALTE NADA', tuyo='TU PALABRA', dt='dos meñiques, una promesa.',
            det=(0.0, 0.32, 1.0, 1.0), linea='Dos meñiques enganchados bajo el poste: una promesa.'),
}
# Orden de la serie por diseño: primero el que más se etiqueta (los amigos), luego el héroe y el de regalo
SERIE = [3, 1, 7, 2, 5, 4, 6]
COLORES = ['Negro', 'Azul Marino', 'Vinotinto', 'Blanco']
RECURSOS = {}


def foto(n, cara):            # espalda | frente  (4:5, 1817×2272)
    return f'{DATA}/{n:02d}-modelo-{cara}.jpg'


def foto916(n, cara):         # 01-principal (frente) | 02-espalda
    f = '01-principal-9x16.jpg' if cara == 'frente' else '02-espalda-9x16.jpg'
    return f"{COL}/fotos-pareja/{D[n]['slug']}/{f}"


def zoom(n, cara):
    return f'{DATA}/productos/{n:02d}-modelo-{cara}-zoom.jpg'


def color_foto(n, color, cara='espalda'):
    c = color.lower().replace(' ', '-')
    return f'{DATA}/productos/{n:02d}-{c}-{cara}.jpg'


def png(n, cara='espalda', ton='oscura'):
    return f"{COL}/final/dtf-final/{D[n]['slug']}/{cara}-{ton}.png"


def reg(title, rel, label):
    RECURSOS.setdefault(title, []).append({'file': rel, 'label': label})


def out(slug, name):
    return os.path.join(OUT, slug, name)


def firma(img, right=None, bottom=None):
    w, h = img.size
    if h > 1500:                                   # 9:16: zona segura (340 abajo, 120 a la derecha)
        mk.logo(img, w - 130, h - 345)
        return
    mk.logo(img, right or w - 72, bottom or h - 64)


# ====================================================================== plantillas

def placa_espalda(n, seed=0, top='num', headline=None, accent=None, micro_txt=None, w=1080, h=1350):
    """Foto de espalda de la pareja a sangre (la prenda ocupa ~75 % del ancho), con la trama arriba y abajo."""
    d = D[n]
    img = mk.cover(foto(n, 'espalda'), w, h, ay=0.35)
    mk.trama(img, (0, 0, w, 190), side='top', solid=0.35)
    mk.trama(img, (0, h - 330, w, h), side='bottom', solid=0.5)
    mano = mk.Mano(w, h, seed=n * 7 + seed)
    if top == 'num':
        mk.numero(img, mano, 92, 64, n, size=58)
        mk.micro(img, (262, 84), 'MARKED · TOCLEX', 24)
    y = h - 250
    if headline:
        bb = mk.anton(img, (72, y), headline, 92)
        if accent:
            mk.marker(img, (80, bb[3] + 6), accent, mk.marker_fit(accent, w - 72 - 330, 50), angle=-3)
    else:
        bb = mk.anton(img, (72, y - 20), d['name'], 96)
        fr = d['frase'].replace('\n', ' ').capitalize()
        fr = fr.replace('nací', 'nací').replace('atrás', 'atrás')
        mk.marker(img, (80, bb[3] + 8), '«' + fr + '»', mk.marker_fit('«' + fr + '»', w - 72 - 330, 38), angle=-2)
    if micro_txt:
        mk.micro(img, (72, h - 70), micro_txt, 22)
    mano.poner(img)
    firma(img, bottom=h - 56)
    return img


# ---------------------------------------------------------------- piezas

def fondo_noche(w, h, src=SET_CALLE, ay=0.6):
    img = mk.cover(src, w, h, ay=ay)
    mk.trama(img, (0, 0, w, h), side='bottom', solid=0.0, cell=22)   # la noche del set, pasada a trama
    return img


def placa_arte(w, h, n, box, head, accent, micro_top=None, micro_lines=(), story=False, seed=0, src=SET_CALLE,
               art_w=0.84, head_size=112, acc_size=80):
    """Titular + detalle del arte aprobado sobre la noche del set; el grupo se centra en el alto útil."""
    img = fondo_noche(w, h, src)
    if box and box[1] > 0:     # la escena empieza justo debajo del título
        box = (box[0], mk.title_bottom(png(n)) + (-0.03 if n == 3 else 0.015), box[2], box[3])
    a = mk.art(png(n), box)
    top, bot = (270, h - 520) if story else (90, h - 140)
    # medir el titular
    hs = head_size
    tmp = img.copy()
    hb = mk.anton(tmp, (72, 0), head, hs)
    mb = mk.marker(tmp, (84, hb[3] + 4), accent, acc_size, angle=-4) if accent else hb
    text_h = mb[3] + 30
    aw = int(w * art_w)
    ah = int(a.height * aw / a.width)
    ah = min(ah, bot - top - text_h)
    aw2 = int(a.width * ah / a.height)
    total = text_h + ah
    y0 = top + max(0, (bot - top - total) // 2)
    hb = mk.anton(img, (72, y0), head, hs)
    if accent:
        mk.marker(img, (84, hb[3] + 4), accent, acc_size, angle=-4)
    r = mk.paste_fit(img, a, ((w - aw2) // 2, y0 + text_h, (w + aw2) // 2, y0 + text_h + ah))
    yb = (h - 345 - 120 - 44 * (len(micro_lines) - 1)) if story else h - 80
    for i, (t, col, bar) in enumerate(micro_lines):
        mk.micro(img, (72, yb + i * 44), t, 26 if story else 24, fill=col, bar=bar)
    firma(img, bottom=(h - 262) if story else None)
    return img, r


def teaser():
    title = 'Teaser 1 · Todos iguales'
    slug = 'teaser-1-todos-iguales'
    box = (0.0, 0.33, 1.0, 1.0)
    img, r = placa_arte(1080, 1350, 1, box, 'TODOS IGUALES.', 'menos uno.',
                        micro_lines=[('MARKED · FALTAN 3 DÍAS', HUESO, True)])
    mk.save(img, out(slug, '01-teaser.jpg'))
    reg(title, f'{slug}/01-teaser.jpg', 'Post 4:5 · TODOS IGUALES. menos uno.')
    img, r2 = placa_arte(1080, 1920, 1, box, 'TODOS IGUALES.', 'menos uno.', story=True,
                         micro_lines=[('MARKED · FALTAN 3 DÍAS', HUESO, True), ('ESCRÍBENOS Y TE AVISAMOS', LIMA, False)])
    mk.save(img, out(slug, '02-estado-whatsapp.jpg'))
    reg(title, f'{slug}/02-estado-whatsapp.jpg', 'Estado de WhatsApp 9:16 · FALTAN 3 DÍAS · ESCRÍBENOS Y TE AVISAMOS')
    return [(1080, r), (1080, r2)]


def cuenta_regresiva():
    title = 'Historias de cuenta regresiva · La esquina'
    slug = 'historias-de-cuenta-regresiva-la-esquina'
    w, h = 1080, 1920
    # 1 · la esquina vacía: mañana alguien la marca
    img = mk.cover(SET_ESQUINA, w, h, ay=0.5, ax=0.42)
    mk.trama(img, (0, 0, w, 760), side='top', solid=0.45)
    mk.trama(img, (0, h - 520, w, h), side='bottom', solid=0.55)
    hb = mk.anton(img, (72, 270), 'MAÑANA.', 190)
    mk.marker(img, (84, hb[3] + 6), 'sale MARKED.', 86, angle=-4)
    mano = mk.Mano(w, h, seed=5)
    mano.circulo(w * 0.47, h * 0.705, 300, 92, width=13, rot=-3)        # el charco de luz bajo el poste
    mano.flecha(w * 0.86, h * 0.50, w * 0.66, h * 0.655, width=12, bend=-0.2)
    mano.poner(img)
    firma(img, bottom=h - 262)
    mk.save(img, out(slug, '01-manana.jpg'))
    reg(title, f'{slug}/01-manana.jpg', 'Historia 1 · MAÑANA. sale MARKED. (el sticker de cuenta regresiva va sobre la cortina, entre el titular y el círculo)')
    # 2 · los de siempre
    img, r = placa_arte(w, h, 3, (0.0, 0.33, 1.0, 1.0), 'MAÑANA SALEN', 'las 7.', story=True,
                        micro_lines=[('MARKED · 7 CAMISETAS OVERSIZE', HUESO, True)], src=SET_ESQUINA)
    mk.save(img, out(slug, '02-salen-las-7.jpg'))
    reg(title, f'{slug}/02-salen-las-7.jpg', 'Historia 2 · MAÑANA SALEN las 7.')
    # 3 · encuesta
    img, r2 = placa_arte(w, h, 2, (0.0, 0.30, 1.0, 1.0), '¿QUÉ MARCAS TÚ?', 'tu ritmo, tu gente\no tu palabra', story=True,
                         micro_lines=[('VOTA AQUÍ ABAJO', LIMA, False)], acc_size=64, art_w=0.74)
    mk.save(img, out(slug, '03-encuesta.jpg'))
    reg(title, f'{slug}/03-encuesta.jpg', 'Historia 3 · ¿QUÉ MARCAS TÚ? (encuesta Tu ritmo / Tu gente / Tu palabra sobre la foto, abajo)')
    # 4 · estado de WhatsApp
    img, r3 = placa_arte(w, h, 5, (0.0, 0.33, 1.0, 1.0), 'MAÑANA', 'sale.', story=True,
                         micro_lines=[('MARKED · NUEVA COLECCIÓN', HUESO, True), ('ESCRÍBENOS Y TE LA MANDAMOS', LIMA, False)])
    mk.save(img, out(slug, '04-estado-whatsapp.jpg'))
    reg(title, f'{slug}/04-estado-whatsapp.jpg', 'Estado de WhatsApp D-1 · MAÑANA sale.')
    return [(w, r), (w, r2), (w, r3)]


def portada_coleccion():
    """Slide de apertura con la idea: LOS DE SIEMPRE en la cortina."""
    w, h = 1080, 1350
    img = mk.cover(foto(3, 'espalda'), w, h, ay=0.35)
    mk.trama(img, (0, 0, w, 330), side='top', solid=0.45)
    mk.trama(img, (0, h - 250, w, h), side='bottom', solid=0.5)
    bb = mk.anton(img, (72, 70), 'MARCA', 150)
    mano = mk.Mano(w, h, seed=31)
    mb = mk.marker(img, (bb[2] + 30, 120), 'lo tuyo.', 110, angle=-6)
    mano.subrayado(mb[0], mb[3] + 6, mb[2], width=9)
    mk.micro(img, (72, h - 92), '7 CAMISETAS OVERSIZE · DESLIZA', 24)
    mano.poner(img)
    firma(img)
    return img


def colores(w, h, n, head, accent, lines, story=False, ask=False):
    """Los 4 colores del diseño en grupo: la pareja de negro grande y los otros 3 en columna, tocándose."""
    img = fondo_noche(w, h, SET_ESQUINA, ay=0.7)
    top = 270 if story else 72
    hb = mk.anton(img, (72, top), ('¿' if ask else '') + head, 100)
    mb = mk.marker(img, (84, hb[3] + 4), accent, 54, angle=-3)
    y0 = mb[3] + 34
    ybot = h - (560 if story else 180)
    H = ybot - y0
    gap = 10
    cw = (H - 2 * gap) // 3                  # alto de cada color
    rw = int(cw * 1.08)
    bw = min(int(H * 0.8), w - 2 * 72 - rw - gap)
    total = bw + gap + rw
    x0 = (w - total) // 2
    big = mk.cover(zoom(n, 'espalda'), bw, H, ay=0.4)
    img.paste(frame(big), (x0 - 5, y0 - 5))
    names = ['NEGRO'] + [c.upper() for c in COLORES[1:]]
    d = mk.ImageDraw.Draw(img)
    for i, c in enumerate(COLORES[1:]):
        t = mk.cover(color_foto(n, c), rw, cw, ay=0.5)
        img.paste(frame(t), (x0 + bw + gap - 5, y0 + i * (cw + gap) - 5))
        mk.micro(img, (x0 + bw + gap + 14, y0 + i * (cw + gap) + cw - 36), c.upper(), 18, bar=False, fill=(30, 28, 34) if c == 'Blanco' else HUESO)
    mk.micro(img, (x0 + 18, y0 + H - 40), 'NEGRO', 18, bar=False)
    yb = ybot + 34
    for i, (t, col, bar) in enumerate(lines):
        mk.micro(img, (72, yb + i * 42), t, 22, fill=col, bar=bar)
    firma(img, bottom=(h - 262) if story else h - 40)
    return img, (x0, y0, x0 + total, ybot)


def frame(t, pad=5):
    f = Image.new('RGB', (t.width + pad * 2, t.height + pad * 2), HUESO)
    f.paste(t, (pad, pad))
    return f


def las7():
    title = 'Carrusel Las 7'
    slug = 'carrusel-las-7'
    mk.save(portada_coleccion(), out(slug, '01-portada.jpg'))
    reg(title, f'{slug}/01-portada.jpg', 'Slide 1 · MARCA lo tuyo. · 7 CAMISETAS OVERSIZE · DESLIZA')
    for n in range(1, 8):
        name = f'{n + 1:02d}-{D[n]["slug"]}.jpg'
        mk.save(placa_espalda(n), out(slug, name))
        reg(title, f'{slug}/{name}', f'Slide {n + 1} · {n:02d} {D[n]["name"]} · espalda con la pareja')
    img, r = colores(1080, 1350, 3, 'CUÁL ES LA TUYA?', 'Comenta el número.', ask=True,
                     lines=[('OVERSIZE · S A XL · EN 4 COLORES', HUESO, True), ('TOCLEX.COM · O PÍDELA POR WHATSAPP', LIMA, False)])
    mk.save(img, out(slug, '09-cierre.jpg'))
    reg(title, f'{slug}/09-cierre.jpg', 'Slide 9 · ¿CUÁL ES LA TUYA? · los 4 colores y cómo pedir')
    return [(1080, r)]


def historias_lanzamiento():
    title = 'Historias del lanzamiento'
    slug = 'historias-del-lanzamiento'
    w, h = 1080, 1920
    res = []
    items = [(1, 'HOY SALE', 'MARKED.', 'Historia 1 · HOY SALE MARKED.'),
             (3, 'ETIQUETA A', 'los de siempre.', 'Historia 2 · ETIQUETA A los de siempre.'),
             (7, 'PARA QUIEN', 'cumple su palabra.', 'Historia 3 · PARA QUIEN cumple su palabra. (LA PROMESA)')]
    for i, (n, head, acc, lab) in enumerate(items):
        img = mk.cover(foto916(n, 'espalda'), w, h, ay=0.5)
        mk.trama(img, (0, 0, w, 430), side='top', solid=0.5)
        mk.trama(img, (0, h - 460, w, h), side='bottom', solid=0.55)
        hb = mk.anton(img, (72, 262), head, 130)
        mk.marker(img, (84, hb[3] + 4), acc, 72, angle=-4)
        mk.micro(img, (72, h - 465), f'{n:02d} {D[n]["name"]} · YA DISPONIBLE', 24)
        firma(img, bottom=h - 262)
        name = f'{i + 1:02d}-{D[n]["slug"]}.jpg'
        mk.save(img, out(slug, name))
        reg(title, f'{slug}/{name}', lab)
    img, r = colores(w, h, 1, 'EN 4 COLORES', 'y de S a XL.', story=True,
                     lines=[('NEGRO · AZUL MARINO · VINOTINTO · BLANCO', HUESO, True)])
    mk.save(img, out(slug, '04-colores.jpg'))
    reg(title, f'{slug}/04-colores.jpg', 'Historia 4 · EN 4 COLORES y de S a XL.')
    res.append((w, r))
    # cómo pedir
    img = fondo_noche(w, h, SET_ESQUINA, ay=0.5)
    hb = mk.anton(img, (72, 270), 'CÓMO PEDIR', 140)
    mano = mk.Mano(w, h, seed=77)
    y = hb[3] + 60
    pasos = [('1', 'Escoge tu diseño', 'en toclex.com'), ('2', 'Escoge color y talla', 'de S a XL'), ('3', 'Paga en la página', 'o pide el link por WhatsApp')]
    for num, a, b in pasos:
        bb = mk.marker(img, (110, y), num, 92, angle=-4)
        mano.circulo((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2, 58, 62, width=8, drip=False)
        mk.anton(img, (220, y - 8), a.upper(), 74, shadow=mk.VIOLETA)
        mk.micro(img, (224, y + 92), b.upper(), 24, bar=False, fill=LIMA)
        y += 175
    mano.poner(img)
    # la pareja abajo, entera dentro de la zona segura
    ph_h = h - 540 - (y + 10)
    ph = mk.cover(zoom(3, 'frente'), 860, ph_h, ay=0.32)
    img.paste(frame(ph), ((w - 870) // 2, y + 10))
    mk.micro(img, (72, h - 500), 'TOCA EL ENLACE', 24, fill=LIMA, bar=True)
    firma(img, bottom=h - 262)
    mk.save(img, out(slug, '05-como-pedir.jpg'))
    reg(title, f'{slug}/05-como-pedir.jpg', 'Historia 5 · CÓMO PEDIR (sticker de enlace a toclex.com debajo de TOCA EL ENLACE)')
    return res


def catalogo():
    title = 'Catálogo de WhatsApp'
    slug = 'catalogo-de-whatsapp'
    w, h = 1080, 1080
    res = []
    for n in range(1, 8):
        d = D[n]
        img = fondo_noche(w, h, SET_ESQUINA, ay=0.6)
        hb = mk.anton(img, (60, 48), d['name'], 92)
        mk.marker(img, (68, hb[3] + 2), '«' + d['frase'].replace('\n', ' ').capitalize() + '»', 36, angle=-2)
        y0, y1 = 250, h - 150
        H = y1 - y0
        gap = 10
        cw = (H - 2 * gap) // 3
        rw = int(cw * 1.1)
        bw = w - 120 - rw - gap
        big = mk.cover(zoom(n, 'espalda'), bw, H, ay=0.4)
        img.paste(frame(big), (60 - 5, y0 - 5))
        for i, c in enumerate(COLORES[1:]):
            t = mk.cover(color_foto(n, c), rw, cw, ay=0.5)
            img.paste(frame(t), (60 + bw + gap - 5, y0 + i * (cw + gap) - 5))
            mk.micro(img, (60 + bw + gap + 12, y0 + i * (cw + gap) + cw - 32), c.upper(), 16, bar=False, fill=(30, 28, 34) if c == 'Blanco' else HUESO)
        mk.micro(img, (78, y0 + H - 36), 'NEGRO', 16, bar=False)
        mk.micro(img, (60, h - 92), 'OVERSIZE · S A XL · 4 COLORES', 22)
        mk.logo(img, w - 60, h - 30, h=36)
        name = f'{n:02d}-{d["slug"]}-ficha.jpg'
        mk.save(img, out(slug, name))
        reg(title, f'{slug}/{name}', f'{n:02d} {d["name"]} · ficha 1:1 (espalda con la pareja y los 4 colores)')
        res.append((w, (60, y0, w - 60, y1)))
    return res


def por_diseno():
    title = 'Carrusel por diseño (plantilla x7)'
    slug = 'carrusel-por-diseno-plantilla-x7'
    w, h = 1080, 1350
    res = []
    for n in SERIE:          # el orden en que la app publica la serie (uno cada dos días)
        d = D[n]
        pre = f'{n:02d}-{d["slug"]}'
        # 1 · espalda
        img = placa_espalda(n, seed=3, headline=d['tuyo'] + '.', accent='«' + d['frase'].replace('\n', ' ').capitalize() + '»')
        mk.save(img, out(slug, f'{pre}-1-espalda.jpg'))
        reg(title, f'{slug}/{pre}-1-espalda.jpg', f'{n:02d} {d["name"]} · slide 1 · espalda con la pareja')
        # 2 · detalle del arte
        img, r = placa_arte(w, h, n, d['det'], d['name'], d['dt'], micro_lines=[('DETALLE DE LA ESPALDA', HUESO, True)],
                            head_size=96, acc_size=56, src=SET_CALLE if n % 2 else SET_ESQUINA)
        mk.save(img, out(slug, f'{pre}-2-detalle.jpg'))
        reg(title, f'{slug}/{pre}-2-detalle.jpg', f'{n:02d} {d["name"]} · slide 2 · detalle del arte de la espalda')
        res.append((w, r))
        # 3 · frente
        img = mk.cover(zoom(n, 'frente'), w, h, ay=0.3)
        mk.trama(img, (0, 0, w, 380), side='top', solid=0.45)
        mk.trama(img, (0, h - 200, w, h), side='bottom', solid=0.5)
        hb = mk.anton(img, (72, 60), d['frase'], min(100, mk.anton_fit(d['frase'], 860, start=100)))
        mk.marker(img, (80, hb[3] + 12), 'y adelante, la frase.', 46, angle=-3)
        firma(img)
        mk.save(img, out(slug, f'{pre}-3-frente.jpg'))
        reg(title, f'{slug}/{pre}-3-frente.jpg', f'{n:02d} {d["name"]} · slide 3 · frente con la frase')
        # 4 · colores y cómo pedir
        img, r = colores(w, h, n, d['name'], 'en 4 colores.', lines=[('OVERSIZE · S A XL', HUESO, True), ('TOCLEX.COM · O PÍDELA POR WHATSAPP', LIMA, False)])
        mk.save(img, out(slug, f'{pre}-4-colores.jpg'))
        reg(title, f'{slug}/{pre}-4-colores.jpg', f'{n:02d} {d["name"]} · slide 4 · los 4 colores y cómo pedir')
        res.append((w, r))
    return res


LOOK = [('espalda', 1), ('frente', 1), ('espalda', 2), ('espalda', 3), ('frente', 5), ('espalda', 4),
        ('espalda', 5), ('frente', 3), ('espalda', 6), ('frente', 6), ('espalda', 7), ('frente', 7)]


def lookbook():
    title = 'Lookbook de la sesión'
    slug = 'lookbook-de-la-sesion'
    w, h = 1080, 1350
    img = mk.cover(foto(7, 'espalda'), w, h, ay=0.35)
    mk.trama(img, (0, 0, w, 300), side='top', solid=0.45)
    mk.trama(img, (0, h - 230, w, h), side='bottom', solid=0.5)
    hb = mk.anton(img, (72, 64), 'MARKED', 150)
    mk.marker(img, (84, hb[3] + 10), 'de noche, en la esquina.', 52, angle=-3)
    mk.micro(img, (72, h - 92), 'LA SESIÓN · 7 CAMISETAS OVERSIZE', 24)
    firma(img)
    mk.save(img, out(slug, '00-portada.jpg'))
    reg(title, f'{slug}/00-portada.jpg', 'Portada para redes · MARKED de noche, en la esquina.')
    for i, (cara, n) in enumerate(LOOK, 1):
        im = mk.cover(foto(n, cara), w, h, ay=0.4)
        name = f'{i:02d}-{D[n]["slug"]}-{cara}.jpg'
        mk.save(im, out(slug, name))
        reg(title, f'{slug}/{name}', f'Foto {i} · {n:02d} {D[n]["name"]} · {cara}')
    return []


def portada_web():
    """La imagen principal de la colección (Joel de espaldas y Keila de frente al fondo), en 16:9 y en 4:5."""
    title = 'Portada web de la colección'
    slug = 'portada-web-de-la-coleccion'
    shutil.copy(f'{DATA}/imagen-principal-16x9.jpg', out(slug, '01-banner-16x9.jpg'))
    reg(title, f'{slug}/01-banner-16x9.jpg', 'Banner web 16:9 · la imagen principal: Joel de espaldas con PIEZA ÚNICA y Keila de frente al fondo, sin texto')
    shutil.copy(f'{DATA}/imagen-principal-4x5.jpg', out(slug, '02-recorte-movil-4x5.jpg'))
    reg(title, f'{slug}/02-recorte-movil-4x5.jpg', 'Recorte móvil 4:5 · la imagen principal')
    return []


def lamina_2x2(im):
    """La lámina viene en 4 filas (un color por fila, espalda y frente): se toman las 4 espaldas en 2×2."""
    top = int(im.height * 0.035)
    rh = (im.height - top) / 4
    tiles = [im.crop((0, int(top + i * rh), int(im.width * 0.52), int(top + (i + 1) * rh))) for i in range(4)]
    tw, th = tiles[0].size
    g = Image.new('RGB', (tw * 2 + 12, th * 2 + 12), (205, 200, 192))
    for i, t in enumerate(tiles):
        g.paste(t, ((i % 2) * (tw + 12), (i // 2) * (th + 12)))
    return g


def proceso():
    title = 'De la foto a la camiseta'
    slug = 'de-la-foto-a-la-camiseta'
    w, h = 1080, 1350
    steps = [
        ('PRIMERO,', 'la escena.', COL + '/piloto-los-de-siempre/foto-base-nb3.jpg', None, 'LOS CINCO DE SIEMPRE, EN LA ESQUINA'),
        ('EN PUNTOS', 'violeta y hueso.', None, 'zoom', 'LA FOTO SE DESHACE EN LA TELA, SIN CUADRO'),
        ('Y LA MARCA,', 'a mano.', None, 'art', 'CÍRCULO, CORONAS Y TACHONES EN LIMA'),
        ('EN 4', 'colores.', COL + '/final/03-los-de-siempre-lamina-4-colores-v3.jpg', None, 'NEGRO · AZUL MARINO · VINOTINTO · BLANCO'),
    ]
    res = []
    for i, (head, acc, src, kind, mic) in enumerate(steps, 1):
        img = fondo_noche(w, h, SET_ESQUINA, ay=0.6)
        hb = mk.anton(img, (72, 72), head, 110)
        mb = mk.marker(img, (84, hb[3] + 4), acc, 64, angle=-4)
        y0, y1 = mb[3] + 36, h - 150
        if kind == 'art':
            a = mk.art(png(3))
            r = mk.paste_fit(img, a, (90, y0, w - 90, y1))
        elif kind == 'zoom':
            a = Image.open(png(3)).convert('RGBA')
            a = a.crop((int(a.width * 0.25), int(a.height * 0.45), int(a.width * 0.75), int(a.height * 0.80)))
            bg = Image.new('RGBA', a.size, (26, 26, 26, 255))
            bg.alpha_composite(a)
            r = mk.paste_fit(img, bg, (72, y0, w - 72, y1))
        else:
            im = Image.open(src).convert('RGB')
            if 'lamina' in src:
                im = lamina_2x2(im)
            r = mk.paste_fit(img, im.convert('RGBA'), (72, y0, w - 72, y1))
        mk.micro(img, (72, h - 92), mic, 22)
        firma(img)
        name = f'{i:02d}-paso.jpg'
        mk.save(img, out(slug, name))
        reg(title, f'{slug}/{name}', f'Slide {i} · {head} {acc}')
        res.append((w, r))
    img = placa_espalda(3, seed=9, headline='ASÍ QUEDA.', accent='Los de siempre, puesta.')
    mk.save(img, out(slug, '05-puesta.jpg'))
    reg(title, f'{slug}/05-puesta.jpg', 'Slide 5 · ASÍ QUEDA. puesta en Joel y Keila')
    return res


def marketplace():
    """Marketplace y grupos de Facebook: por diseño la ficha, la espalda y el frente con la pareja y un color, en 1:1."""
    title = 'Marketplace y grupos de Facebook'
    slug = 'marketplace-y-grupos-de-facebook'
    w = h = 1080
    otro = {1: 'Vinotinto', 2: 'Azul Marino', 3: 'Vinotinto', 4: 'Azul Marino', 5: 'Vinotinto', 6: 'Azul Marino', 7: 'Vinotinto'}
    for n in range(1, 8):
        d = D[n]
        base = d['slug']
        shutil.copy(out('catalogo-de-whatsapp', f'{n:02d}-{base}-ficha.jpg'), out(slug, f'{base}-1-ficha.jpg'))
        reg(title, f'{slug}/{base}-1-ficha.jpg', f'{n:02d} {d["name"]} · foto 1 · ficha (espalda y los 4 colores)')
        for i, (src, cara) in enumerate([(zoom(n, 'espalda'), 'espalda'), (zoom(n, 'frente'), 'frente')], 2):
            mk.save(mk.cover(src, w, h, ay=0.38), out(slug, f'{base}-{i}-{cara}.jpg'))
            reg(title, f'{slug}/{base}-{i}-{cara}.jpg', f'{n:02d} {d["name"]} · foto {i} · {cara} con la pareja')
        c = otro[n]
        cs = c.lower().replace(' ', '-')
        mk.save(mk.cover(color_foto(n, c), w, h, ay=0.5), out(slug, f'{base}-4-{cs}.jpg'))
        reg(title, f'{slug}/{base}-4-{cs}.jpg', f'{n:02d} {d["name"]} · foto 4 · en {c.lower()}')
    return []


def primeros():
    """Los primeros en llevarla: tarjeta de entrega, invitación (historia y post) y plantilla para la foto del cliente."""
    title = 'Los primeros en llevarla'
    slug = 'los-primeros-en-llevarla'
    res = []
    # 1 · tarjeta de entrega 1:1
    w = h = 1080
    img = fondo_noche(w, h, SET_ESQUINA, ay=0.6)
    hb = mk.anton(img, (60, 52), 'GRACIAS POR', 96)
    mk.marker(img, (70, hb[3] + 4), 'tu compra.', 58, angle=-3)
    ph = mk.cover(zoom(3, 'espalda'), 960, 560, ay=0.42)
    img.paste(frame(ph), (60 - 5, 300 - 5))
    for i, t in enumerate(['SI TE TOMAS UNA FOTO CON TU CAMISETA', 'Y NOS ETIQUETAS EN INSTAGRAM, TIKTOK', 'O FACEBOOK, TE COMPARTIMOS.']):
        mk.micro(img, (60, 900 + i * 40), t, 22, bar=(i == 0))
    mk.logo(img, w - 60, h - 40, h=40)
    mk.save(img, out(slug, '01-tarjeta-entrega.jpg'))
    reg(title, f'{slug}/01-tarjeta-entrega.jpg', 'Tarjeta de entrega 1:1 · GRACIAS POR tu compra. · para imprimir y meter en el paquete')
    # 2 · historia de invitación 9:16
    w, h = 1080, 1920
    img = mk.cover(foto916(5, 'espalda'), w, h, ay=0.5)
    mk.trama(img, (0, 0, w, 520), side='top', solid=0.55)
    mk.trama(img, (0, h - 520, w, h), side='bottom', solid=0.6)
    hb = mk.anton(img, (72, 262), 'YA LA MARCARON.', 118)
    mk.marker(img, (84, hb[3] + 6), '¿Ya encontraste la luna de la tuya?', 50, angle=-4)
    mk.micro(img, (72, h - 470), 'ETIQUÉTANOS Y TE COMPARTIMOS', 24, fill=LIMA)
    firma(img, bottom=h - 262)
    mk.save(img, out(slug, '02-historia-invitacion.jpg'))
    reg(title, f'{slug}/02-historia-invitacion.jpg', 'Historia 9:16 · YA LA MARCARON. ¿Ya encontraste la luna de la tuya? (mención al cliente encima)')
    # 3 · post de invitación 4:5
    img = placa_espalda(3, headline='YA LA TIENEN.', accent='Etiquétanos con la tuya.')
    mk.save(img, out(slug, '03-post-invitacion.jpg'))
    reg(title, f'{slug}/03-post-invitacion.jpg', 'Post 4:5 · YA LA TIENEN. · gracias a los primeros')
    # 4 · plantilla para la foto real del cliente 9:16
    img = fondo_noche(w, h, SET_ESQUINA, ay=0.5)
    hb = mk.anton(img, (72, 262), 'YA TIENE', 130)
    mk.marker(img, (84, hb[3] + 4), 'la suya.', 76, angle=-4)
    y0 = hb[3] + 150
    box = (90, y0, w - 90, h - 560)
    hueco = Image.new('RGB', (box[2] - box[0], box[3] - box[1]), (34, 31, 40))
    img.paste(frame(hueco, 8), (box[0] - 8, box[1] - 8))
    mk.micro(img, (box[0] + 60, (box[1] + box[3]) // 2), 'FOTO REAL DEL CLIENTE', 26, fill=LIMA)
    firma(img, bottom=h - 262)
    mk.save(img, out(slug, '04-plantilla-foto-cliente.jpg'))
    reg(title, f'{slug}/04-plantilla-foto-cliente.jpg', 'Plantilla 9:16 · YA TIENE la suya. · se pone encima la foto del cliente (con su permiso)')
    return res


def madre():
    """La promesa · Día de la Madre: LA PROMESA para regalar, en 4:5 y en 9:16."""
    title = 'La promesa · Día de la Madre'
    slug = 'la-promesa-dia-de-la-madre'
    img = placa_espalda(7, headline='PARA LA QUE', accent='nunca dejó que faltara nada.')
    mk.save(img, out(slug, '01-post-4x5.jpg'))
    reg(title, f'{slug}/01-post-4x5.jpg', 'Post 4:5 · PARA LA QUE nunca dejó que faltara nada. · LA PROMESA')
    w, h = 1080, 1920
    img = mk.cover(foto916(7, 'espalda'), w, h, ay=0.5)
    mk.trama(img, (0, 0, w, 520), side='top', solid=0.55)
    mk.trama(img, (0, h - 520, w, h), side='bottom', solid=0.6)
    hb = mk.anton(img, (72, 262), 'PARA LA QUE', 124)
    mk.marker(img, (84, hb[3] + 6), 'nunca dejó que faltara nada.', 52, angle=-4)
    mk.micro(img, (72, h - 510), '07 LA PROMESA · «QUE NO FALTE NADA»', 24)
    mk.micro(img, (72, h - 466), 'ESCRÍBENOS POR WHATSAPP SI ES PARA REGALO', 22, fill=LIMA, bar=False)
    firma(img, bottom=h - 262)
    mk.save(img, out(slug, '02-historia-9x16.jpg'))
    reg(title, f'{slug}/02-historia-9x16.jpg', 'Historia 9:16 · PARA LA QUE nunca dejó que faltara nada. · cómo pedirla para regalo')
    return []


PIEZAS = {'teaser': teaser, 'cuenta': cuenta_regresiva, 'las7': las7, 'historias': historias_lanzamiento,
          'catalogo': catalogo, 'diseno': por_diseno, 'lookbook': lookbook, 'portada': portada_web, 'proceso': proceso,
          'marketplace': marketplace, 'primeros': primeros, 'madre': madre}

if __name__ == '__main__':
    names = sys.argv[1:] or list(PIEZAS)
    medidas = {}
    for nm in names:
        for (w, r) in PIEZAS[nm]() or []:
            medidas.setdefault(nm, []).append(round((r[2] - r[0]) / w * 100))
    rj = os.path.join(OUT, 'recursos.json')
    old = json.load(open(rj, encoding='utf8')) if os.path.exists(rj) else {'pieces': []}
    by = {p['title']: p for p in old['pieces']}
    for t, a in RECURSOS.items():
        by[t] = {'title': t, 'assets': a}
    json.dump({'pieces': list(by.values())}, open(rj, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('Ancho del protagonista (%):', medidas)
    print('Eslogan:', mk.SLOGAN)
