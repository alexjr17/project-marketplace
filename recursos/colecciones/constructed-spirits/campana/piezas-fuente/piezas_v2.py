"""Lote v2 de las piezas de campaña de CONSTRUCTED SPIRITS (sin créditos).

  python -I piezas_v2.py [pieza ...]     piezas: diseno teasers cuenta portada los12 hoy catalogo marketplace
                                         lookbook primeros boceto reel4 recursos   (sin nada: todas)
Sale en ../salida-v2/ con la misma estructura de carpetas del seeder.
"""
import json
import shutil
import sys

from PIL import Image, ImageDraw

from base_v2 import *  # noqa: F401,F403
import base_v2 as B

T = {
    't1': 'Teaser 1 · La grieta', 't2': 'Teaser 2 · La luz', 'cr': 'Historias de cuenta regresiva',
    'web': 'Portada web de la colección', 'l12': 'Carrusel Los 12', 'hoy': 'Historias del lanzamiento',
    'cat': 'Catálogo de WhatsApp', 'mk': 'Marketplace y grupos de Facebook', 'lb': 'Lookbook de la sesión',
    'cd': 'Carrusel por diseño (plantilla x12)', 'r4': 'Reel 4 · Una virtud (plantilla x12)',
    'pr': 'Los primeros en llevarla', 'bo': 'Del boceto a la prenda',
    'r1': 'Reel 1 · Teaser', 'r2': 'Reel 2 · Lanzamiento', 'r3': 'Reel 3 · ¿Cuál te toca?',
}
W45, H45 = 1080, 1350
W916, H916 = 1080, 1920


def pie(lienzo, d, n=None, y=1268, texto_izq=None, claro=False):
    """Firma de abajo: sello + nombre (o un microtexto) a la izquierda, logo + eslogan a la derecha."""
    if n is not None:
        sello(d, 64, y - 6, n, dia=54)
        V.espaciado(d, 132, y + 6, NOMBRE[n], bah(30, 'Bold'), GRAFITO, 6)
    elif texto_izq:
        micro(d, 64, y + 6, texto_izq, 24)
    logo(lienzo, lienzo.width - 64, y - 4, h=40, claro=claro)


def color_zoom(n, c):
    """La camiseta de color de cerca: la prenda llena el cuadro y el bloque del set queda al borde."""
    return foto(n, c).crop((40, 110, 660, 885))


# ======================================================================== carrusel por diseño (5 slides)

def cd_espalda(n):
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    der = n % 2 == 1                      # impares: la foto a la derecha
    cw, ch = 860, 880
    x0 = W45 - 40 - cw if der else 40
    y0 = 300
    v = Veta(W45, H45, 20 + n)
    if der:
        v.trazo([(-40, 420), (120, 470), (300, 560)], 5.5, amp=6, ramas=1)
        v.lima_a([(60, 760), (110, 900), (150, 1010)], 7)
    else:
        v.trazo([(1120, 420), (960, 470), (780, 560)], 5.5, amp=6, ramas=1)
        v.lima_a([(1020, 760), (970, 900), (930, 1010)], 7)
    v.pintar(lz)
    pedestal(lz, x0 + cw / 2 + (60 if der else -60), 1150, 980)
    foto_e = cover(foto(n, 'zoom-e'), cw, ch, 0.5, 0.25)
    pegar(lz, nitida(foto_e), x0 + cw / 2, y0 + ch / 2, -1.0 if der else 1.0)
    ecx = x0 + 40 if der else x0 + cw - 40
    escudo_circulo(lz, n, ecx, 1080, 260)
    titular(d, 64, 64, *FRASE[n], s1=104, s2=90, maxw=950)
    pie(lz, d, n)
    return lz


def cd_frente(n):
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    der = n % 2 == 1
    fre, _ = tomas(n)
    cx, top, an = V.RECORTE_FRENTE
    cw, ch = 690, 862
    x0 = W45 - 64 - cw if der else 64
    y0 = 300
    top = top + 70                       # desde el cuello: sin cortar la cara a media boca
    card = V.recorte(fre, cx, top, an, cw, ch)
    v = Veta(W45, H45, 40 + n)
    if der:
        v.trazo([(-40, 1180), (160, 1130), (330, 1180)], 5, amp=6, ramas=1)
    else:
        v.trazo([(1120, 1180), (920, 1130), (750, 1180)], 5, amp=6, ramas=1)
    v.pintar(lz)
    pedestal(lz, x0 + cw / 2, 1120, 900)
    bx = pegar(lz, nitida(card), x0 + cw / 2, y0 + ch / 2, -1.2 if der else 1.2)
    # dónde quedó el escudo del pecho dentro de la tarjeta
    px0, py0, px1, py1 = pecho(n)
    k = cw / an
    ex = x0 + (((px0 + px1) / 2) - (cx - an / 2)) * k
    ey = y0 + (((py0 + py1) / 2) - top) * k
    D = 380
    ccx = (x0 - 30 + D / 2 - 40) if der else (x0 + cw + 30 - D / 2 + 40)
    ccy = ey + 330
    ccx = max(D / 2 + 30, min(W45 - D / 2 - 30, ccx))
    # la veta une el escudo del pecho con su círculo y se enciende en lima (va sobre la tela, nunca sobre el arte)
    v2 = Veta(W45, H45, 60 + n)
    pr = (px1 - px0) * k / 2 + 14
    sx = ex - pr if der else ex + pr
    v2.lima_a([(sx, ey + 10), ((sx + ccx) / 2, (ey + ccy) / 2 - 20), (ccx + (D * 0.30 if der else -D * 0.30), ccy - D * 0.40)], 6)
    v2.pintar(lz)
    escudo_circulo(lz, n, ccx, ccy, D)
    titular(d, 64, 64, 'ESCUDO EN', 'el pecho.', s1=104, s2=90)
    pie(lz, d, n)
    return lz


def cd_detalle(n):
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    linea, box = DETALLE[n]
    a = arte_rgba(n, 'espalda', box)
    asp = a.height / a.width
    cw = 900
    ch = int(max(620, min(860, cw * asp * 1.12)))
    cont = arte_en_tela(n, cw, ch, box, margen=0.06)
    frag, q = fragmento(cont, seed=n, quebrado='abajo', prof=0.12)
    fx = (W45 - frag.width) // 2
    fy = 150 + (860 - ch) // 3
    halo(lz, fx + frag.width - 60, fy + 70, 70, 210)
    v = Veta(W45, H45, 80 + n)
    v.trazo([(-40, fy + ch * 0.6), (40, fy + ch * 0.7), (90, fy + ch + 120)], 5, amp=6, ramas=1)
    v.pintar(lz)
    pegar_rgba(lz, frag, fx, fy, sombra=0.9)
    lascas(lz, fx, fy, q, cuantas=4, seed=n, tam=(18, 40), salto=(0, 10))
    micro(d, 64, 82, 'DETALLE · ' + NOMBRE[n], 28)
    yb = fy + frag.height + 64
    texto(d, 64, yb, linea, 38, GRAFITO, 'SemiBold', maxw=950)
    pie(lz, d, n)
    return lz


def cd_colores(n):
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    cs = colores_orden(n)
    v = Veta(W45, H45, 100 + n)
    v.trazo([(-40, 300), (300, 360), (700, 330), (1120, 400)], 5, amp=7, ramas=2)
    v.pintar(lz)
    # las dos de atrás, escalonadas, tocando a la principal
    a = cover(color_zoom(n, cs[1]), 380, 475)
    b = cover(color_zoom(n, cs[2]), 380, 475)
    pegar(lz, nitida(a), 210, 560, 2.0, sombra=0.8)
    pegar(lz, nitida(b), W45 - 210, 700, -2.0, sombra=0.8)
    m = cover(color_zoom(n, cs[0]), 680, 850)
    pegar(lz, nitida(m), W45 / 2, 720, -0.8)
    titular(d, 64, 64, 'EN NEGRO Y', 'tres colores más.', s1=104, s2=90)
    nombres = ' · '.join(c.replace('-', ' ').upper() for c in cs)
    micro(d, W45 / 2, 1176, nombres, 26, centro=True)
    pie(lz, d, n)
    return lz


def cd_cierre(n):
    lz = papel(W45, H45)
    d = ImageDraw.Draw(lz)
    v = Veta(W45, H45, 120 + n)
    v.trazo([(-40, 1200), (200, 1240), (420, 1220)], 5, amp=6, ramas=1)
    v.lima_a([(700, 1215), (900, 1250), (1120, 1230)], 6)
    v.pintar(lz)
    f = ficha(n).resize((900, 900), Image.LANCZOS)
    pegar(lz, f, W45 / 2, 300 + 450, 2.0)
    titular(d, 64, 50, 'CÓMPRALA EN', 'toclex.com', s1=104, s2=96)
    micro(d, 64, 1262, 'O ESCRÍBENOS POR WHATSAPP', 28)
    return lz


def carrusel_diseno(ns=None):
    for n in ns or range(1, 13):
        base = f'carrusel-por-diseno-plantilla-x12/{n:02d}-{SLUG[n]}'
        for i, (fn, nombre, lab) in enumerate((
                (cd_espalda, 'espalda', 'espalda de cerca en su base + escudo'),
                (cd_frente, 'frente', 'frente: ESCUDO EN el pecho'),
                (cd_detalle, 'detalle', 'DETALLE del arte'),
                (cd_colores, 'colores', 'EN NEGRO Y tres colores más'),
                (cd_cierre, 'cierre', 'CÓMPRALA EN toclex.com (ficha)')), 1):
            guardar(fn(n), f'{base}/{i:02d}-{nombre}.jpg', T['cd'], f'{NOMBRE[n]} · {i} {lab}')


PIEZAS = {'diseno': carrusel_diseno}

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] in PIEZAS:
        nums = [int(x) for x in args[1:]] or None
        PIEZAS[args[0]](nums)
