"""Mockup de la prenda por color: siluetas y caja del estampado de las 4 bases de una colección. No gasta créditos.

  python -I mockup_tela.py <carpeta-colección>        p. ej. no-gravity

Entra: recursos/colecciones/<col>/mockup/mockup-{negra,blanca}-{frente,espalda}.jpg (las 4 bases de ElevenLabs,
mismo encuadre). Sale:
  - recursos/colecciones/<col>/mockup/mockup-*-silueta.png         silueta a tamaño completo (blanco + alfa)
  - api/database/seeders/data/toclex/colecciones/<col>/mockup/     las 4 bases y sus siluetas a 1200 px
  - la caja del estampado (fracciones de la imagen), impresa para el seeder

Siluetas: la negra es el componente de píxeles oscuros (sin la sombra del piso); la blanca sale con GrabCut
sembrado con la silueta de la negra del mismo lado, quitando la utilería que la toque.
Caja: se calibra contra la de CONSTRUCTED SPIRITS (ajustada por el dueño en ToclexMockupsSeeder). Se miden las
dos camisetas negras (ancho del cuerpo bajo las mangas, centro y borde de arriba del cuello) y la caja de CS se
lleva a esta camiseta con esa escala y ese corrimiento. Así el escudo y la espalda quedan en el mismo sitio de
la prenda, en cm reales, aunque la camiseta esté un poco más grande o más corrida en la foto.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parents[3]
CS = RAIZ / 'api/database/seeders/data/toclex/colecciones/constructed-spirits/mockup'
# la caja aprobada de CS (ToclexMockupsSeeder::BOXES), en fracciones de su imagen de 1200 × 1500
CAJA_CS = {
    'front': {'cx': 0.5980, 'top': 0.3067, 'w': 0.0690, 'h': 0.0552, 'cm': 0.00767},
    'back': {'cx': 0.5005, 'top': 0.2500, 'w': 0.3160, 'h': 0.2787, 'cm': 0.01053, 'cmH': 0.00917},
}
ANCHO = 1200
# La espalda se lleva a la proporción de las fotos con modelo: estampar_tela.py pone el arte en un patrón de
# 40 cm de axila a axila y 68 cm del cuello al ruedo, con la caja de 30 x 38 cm a 11 cm del cuello. Copiar la caja
# casi cuadrada de CS dejaba los artes altos mucho más pequeños que en las fotos.
# En la camiseta plana el dueño la quiere más arriba que en las fotos (7,5 cm del cuello, no 11).
PATRON_ESCUDO = 9.0   # cm, escudo del pecho
PATRON_ESPALDA = {'ancho': 40.0, 'largo': 68.0, 'top': 7.5, 'w': 30.0, 'h': 38.0}


def ancho_cuerpo(m):
    """Ancho del cuerpo bajo las mangas (px) y su centro, entre el 45 y el 85 % del largo."""
    H, W = m.shape
    col = np.where(m[:, W // 2] > 0)[0]
    cuello, ruedo = col[0], col[-1]
    filas = [np.where(m[y] > 0)[0] for y in range(int(cuello + 0.45 * (ruedo - cuello)), int(cuello + 0.85 * (ruedo - cuello)), 4)]
    filas = [f for f in filas if len(f)]
    return float(np.median([f[-1] - f[0] for f in filas])), float(np.median([(f[-1] + f[0]) / 2 for f in filas]))


def escudo(m, caja):
    """Escudo de 9 x 9 cm con la escala de las fotos con modelo (40 cm de axila a axila), no la de la camiseta
    plana (52 cm), que lo dejaba más chico que en las fotos. El centro y la altura quedan como los aprobó el dueño."""
    H, W = m.shape
    ancho, _ = ancho_cuerpo(m)
    cm = ancho / PATRON_ESPALDA['ancho'] / W
    lado = PATRON_ESCUDO * cm
    return {'cx': caja['cx'], 'top': caja['top'], 'w': lado, 'h': lado * W / H, 'cm': cm}


def caja_espalda(m):
    """Caja de la espalda en la camiseta plana con la proporción del patrón de las fotos."""
    H, W = m.shape
    col = np.where(m[:, W // 2] > 0)[0]
    cuello, ruedo = col[0], col[-1]                      # centro del cuello de atrás y del ruedo
    filas = [np.where(m[y] > 0)[0] for y in range(int(cuello + 0.45 * (ruedo - cuello)), int(cuello + 0.85 * (ruedo - cuello)), 4)]
    ancho = float(np.median([f[-1] - f[0] for f in filas if len(f)]))   # el cuerpo bajo las mangas
    cx = float(np.median([(f[-1] + f[0]) / 2 for f in filas if len(f)]))
    P = PATRON_ESPALDA
    cmx, cmy = ancho / P['ancho'], (ruedo - cuello) / P['largo']        # px por cm de tela, a lo ancho y a lo largo
    return {'cx': cx / W, 'top': (cuello + P['top'] * cmy) / H, 'w': P['w'] * cmx / W, 'h': P['h'] * cmy / H,
            'cm': cmx / W, 'cmH': cmy / W}


def silueta_negra(img):
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    m = (g < 75).astype(np.uint8)
    # apertura grande: se van las líneas finas oscuras (la unión del fondo con el piso) que tocan la camiseta
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == k).astype(np.uint8)
    # rellenar huecos (cuello por dentro, pliegues con brillo)
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(m); cv2.drawContours(m, cont, -1, 1, -1)
    return m


def silueta_blanca(img, guia):
    """GrabCut con la silueta negra del mismo lado como semilla (mismo encuadre)."""
    seg = np.full(guia.shape, cv2.GC_BGD, np.uint8)
    seg[cv2.dilate(guia, np.ones((41, 41), np.uint8)) > 0] = cv2.GC_PR_BGD
    seg[guia > 0] = cv2.GC_PR_FGD
    seg[cv2.erode(guia, np.ones((35, 35), np.uint8)) > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), seg, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = np.isin(seg, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    # la utilería que toca la camiseta (la luna) queda fuera: no se sale más de ~40 px de la silueta negra (la
    # blanca puede ser algo más ancha en un costado; con 12 px se cortaba bajo la manga)
    m &= cv2.dilate(guia, np.ones((81, 81), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = np.zeros_like(m); cv2.drawContours(m, cont, -1, 1, -1)
    return m


def alfa(m):
    """Borde suave de 1-2 px, como la silueta de CS."""
    a = cv2.GaussianBlur(m.astype(np.float32) * 255, (0, 0), 1.0)
    return np.clip(a, 0, 255).astype(np.uint8)


def medidas(m):
    """Ancho y centro del cuerpo bajo las mangas, y borde de arriba de la camiseta en el centro (fracciones)."""
    H, W = m.shape
    ys = np.where(m.any(1))[0]
    y0, y1 = ys.min(), ys.max()
    fila = int(y0 + (y1 - y0) * 0.62)                     # bajo las mangas, sobre el ruedo
    xs = np.where(m[fila] > 0)[0]
    cx = (xs.min() + xs.max()) / 2
    col = np.where(m[:, int(cx)] > 0)[0]
    return {'ancho': (xs.max() - xs.min()) / W, 'cx': cx / W, 'top': col.min() / H, 'alto': (y1 - y0) / H}


def main(col):
    src = RAIZ / 'recursos/colecciones' / col / 'mockup'
    dst = RAIZ / 'api/database/seeders/data/toclex/colecciones' / col / 'mockup'
    dst.mkdir(parents=True, exist_ok=True)
    mascaras = {}
    for lado in ('frente', 'espalda'):
        for tela in ('negra', 'blanca'):
            img = np.asarray(Image.open(src / f'mockup-{tela}-{lado}.jpg').convert('RGB'))
            m = silueta_negra(img) if tela == 'negra' else silueta_blanca(img, mascaras[('negra', lado)])
            mascaras[(tela, lado)] = m
            sil = Image.fromarray(np.dstack([np.full(m.shape + (3,), 255, np.uint8), alfa(m)]), 'RGBA')
            sil.save(src / f'mockup-{tela}-{lado}-silueta.png')
            h = round(img.shape[0] * ANCHO / img.shape[1])
            Image.fromarray(img).resize((ANCHO, h), Image.LANCZOS).save(dst / f'mockup-{tela}-{lado}.jpg', quality=90)
            sil.resize((ANCHO, h), Image.LANCZOS).save(dst / f'mockup-{tela}-{lado}-silueta.png')
            print('silueta', tela, lado, f'{m.mean():.3f} de la imagen')

    cajas = {}
    for side, lado in (('front', 'frente'), ('back', 'espalda')):
        cs = medidas((np.asarray(Image.open(CS / f'mockup-negra-{lado}-silueta.png'))[..., 3] > 127).astype(np.uint8))
        ng = medidas(mascaras[('negra', lado)])
        s = ng['ancho'] / cs['ancho']                    # la camiseta de esta foto contra la de CS
        b = CAJA_CS[side]
        caja = {'cx': ng['cx'] + (b['cx'] - cs['cx']) * s, 'top': ng['top'] + (b['top'] - cs['top']) * s,
                'w': b['w'] * s, 'h': b['h'] * s, 'cm': b['cm'] * s}
        if side == 'back':
            caja = caja_espalda(mascaras[('negra', lado)])
        else:
            caja = escudo(mascaras[('negra', lado)], caja)
        cajas[side] = {k: round(v, 4 if k != 'cm' and k != 'cmH' else 5) for k, v in caja.items()}
        print(side, 'escala vs CS', round(s, 3), 'camiseta', {k: round(v, 3) for k, v in ng.items()})
    (src / 'cajas.json').write_text(json.dumps(cajas, indent=1), encoding='utf-8')
    print(json.dumps(cajas))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'no-gravity')
