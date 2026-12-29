"""Semitono real para la colección oversize (foto intervenida).

Toma la foto de una prueba, la pasa a puntos de semitono gruesos (violeta + hueso en prenda
oscura, violeta profundo en prenda clara), deshace los bordes en puntos para que la tela
respire, conserva el marcador lima con textura de spray y pone el título con tipografía.

Uso: python semitono.py recorte.png "TITULO" salida-prefijo [celda]

OJO: herramienta de prueba rápida (celda en px, semitono a toda la foto). Para producción usa
constructed-spirits/tools/preparar_dtf.py --trama (celda en mm, punto mínimo 0,4 mm, luces sólidas),
y decide por elemento qué va en trama (ver el agente, sección «Semitono»).
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

VIOLETA = (157, 92, 255)
HUESO = (238, 232, 220)
LIMA = (183, 227, 58)
VIOLETA_CLARA = (91, 33, 182)
CARBON = (31, 31, 36)
OLIVA = (90, 122, 16)

rng = np.random.default_rng(7)
import os
FUENTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuentes', 'Anton-Regular.ttf')


def cargar(ruta, ancho=1800):
    im = Image.open(ruta).convert('RGB')
    alto = round(im.height * ancho / im.width)
    return np.asarray(im.resize((ancho, alto), Image.LANCZOS)).astype(np.float32) / 255


def mascara_lima(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (g > 0.45) & (g > r * 1.15) & (g > b * 1.6)
    im = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3))
    return np.asarray(im) > 127


def luminancia(a, lima):
    l = 0.3 * a[..., 0] + 0.55 * a[..., 1] + 0.15 * a[..., 2]
    l = np.where(lima, np.median(l), l)
    l = np.clip((l - 0.06) / 0.7, 0, 1) ** 0.85  # contraste
    return l


def borde_que_respira(h, w):
    y, x = np.mgrid[0:h, 0:w]
    dx, dy = (x - w / 2) / (w / 2), (y - h / 2) / (h / 2)
    d = np.sqrt(dx ** 2 * 0.9 + dy ** 2)
    ruido = np.asarray(Image.fromarray((rng.random((h // 24 + 1, w // 24 + 1)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255
    return np.clip((0.92 - d + (ruido - 0.5) * 0.4) / 0.5, 0, 1) ** 1.3


def puntos(valor, celda, angulo):
    h, w = valor.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.deg2rad(angulo)
    u = x * np.cos(t) + y * np.sin(t)
    v = -x * np.sin(t) + y * np.cos(t)
    du = (u % celda) - celda / 2
    dv = (v % celda) - celda / 2
    dist = np.sqrt(du ** 2 + dv ** 2)
    radio = np.sqrt(np.clip(valor, 0, 1)) * celda * 0.62
    return dist < radio


def gastado(m, cuanto=0.07):
    return m & (rng.random(m.shape) > cuanto)


def titulo(texto, ancho, color, alto_max=260):
    tam = 300
    while True:
        f = ImageFont.truetype(FUENTE, tam)
        caja = f.getbbox(texto)
        if caja[2] - caja[0] <= ancho * 0.92 and caja[3] - caja[1] <= alto_max:
            break
        tam -= 8
    im = Image.new('L', (ancho, caja[3] - caja[1] + 40), 0)
    d = ImageDraw.Draw(im)
    d.text(((ancho - (caja[2] - caja[0])) / 2 - caja[0], 20 - caja[1]), texto, font=f, fill=255)
    m = gastado(np.asarray(im) > 127, 0.12)
    return m


def componer(a, texto, celda, oscura=True):
    h, w = a.shape[:2]
    lima = mascara_lima(a)
    l = luminancia(a, lima)
    borde = borde_que_respira(h, w)
    fondo = (0, 0, 0) if oscura else (255, 255, 255)
    out = np.zeros((h, w, 3), np.uint8) + np.array(fondo, np.uint8)
    if oscura:
        v = puntos(l * borde, celda, 45)
        hu = puntos(np.clip((l - 0.55) / 0.45, 0, 1) * borde, celda * 0.7, 15)
        out[gastado(v)] = VIOLETA
        out[gastado(hu, 0.1)] = HUESO
        tinta_marcador, tinta_titulo = LIMA, HUESO
    else:
        # En prenda clara no se invierte: una foto de noche invertida llena la tela de tinta.
        # Se imprimen las luces en violeta profundo, como un duotono, y la tela blanca respira igual.
        v = puntos(l * borde, celda, 45)
        out[gastado(v)] = VIOLETA_CLARA
        tinta_marcador, tinta_titulo = OLIVA, CARBON
    spray = lima & (rng.random(lima.shape) > 0.12)
    out[spray] = tinta_marcador
    t = titulo(texto, w, tinta_titulo)
    lienzo = np.zeros((h + t.shape[0] + 30, w, 3), np.uint8) + np.array(fondo, np.uint8)
    lienzo[:t.shape[0]][t] = tinta_titulo
    lienzo[t.shape[0] + 30:] = out
    tinta = (lienzo != np.array(fondo)).any(axis=2).mean()
    return Image.fromarray(lienzo), tinta


if __name__ == '__main__':
    ruta, texto, pref = sys.argv[1], sys.argv[2], sys.argv[3]
    celda = float(sys.argv[4]) if len(sys.argv) > 4 else 16
    a = cargar(ruta)
    for oscura, nombre in ((True, 'oscura'), (False, 'clara')):
        im, tinta = componer(a, texto, celda, oscura)
        im.save(f'{pref}-{nombre}.png')
        print(nombre, f'tinta {tinta * 100:.0f}% del area, tela libre {100 - tinta * 100:.0f}%')
