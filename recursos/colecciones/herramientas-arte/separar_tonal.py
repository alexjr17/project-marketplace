"""Separa para DTF un arte generado por la IA respetando su TONO (no lo lleva al color más cercano).

Cada píxel del original se lee como mezcla de la tela y dos tintas de la paleta:
    color = (1 - a1 - a2) * tela + a1 * tinta_1 + a2 * tinta_2      (en luz lineal, a1, a2 >= 0, a1 + a2 <= 1)
y esas coberturas se vuelven tamaño de punto en una trama propia redonda a 45° (celda de 2 mm), punto dentro de
punto: la tinta "centro" nace dentro de la tinta "anillo". Así:
  - los grises y medios tonos de la foto quedan como trama (no como una masa de violeta),
  - lo que va detrás de las letras y los bordes que se desvanecen se conservan tal como los dibujó la IA,
  - los sólidos (letras, sombra de las letras) salen sólidos porque su cobertura es 1.
El marcador (lima) se separa aparte como tinta sólida y nunca se trama.

Uso: python separar_tonal.py config.json
config: {"hoja", "salida", "artes": [{"nombre", "caja": [x0,y0,x1,y1], "ancho_cm", "fondo": "#hex",
         "tintas": {"nombre": "#hex", ...}, "anillo": "nombre", "centro": "nombre", "marcador": "nombre",
         "curva": 1.0 (exponente sobre la cobertura de la foto; > 1 abre las luces), "celda_mm": 2.0}]}
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image

PPP = 300
PX_MM = PPP / 25.4


def hex_rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def lineal(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


ESPACIO = {'f': lineal}


def coberturas(img, tela, t1, t2):
    """Mínimos cuadrados no negativos por píxel con dos tintas sobre la tela (en luz lineal o en sRGB)."""
    f = ESPACIO['f']
    c = f(img.astype(np.float32)) - f(tela)
    v1 = f(t1) - f(tela)
    v2 = f(t2) - f(tela)
    g11, g12, g22 = v1 @ v1, v1 @ v2, v2 @ v2
    b1, b2 = c @ v1, c @ v2
    det = g11 * g22 - g12 * g12
    a1 = (g22 * b1 - g12 * b2) / det
    a2 = (g11 * b2 - g12 * b1) / det
    # si una sale negativa, se resuelve con la otra sola
    s1 = np.clip(b1 / g11, 0, 1)
    s2 = np.clip(b2 / g22, 0, 1)
    a1 = np.where(a2 < 0, s1, a1)
    a2 = np.where(a2 < 0, 0, a2)
    a2 = np.where(a1 < 0, s2, a2)
    a1 = np.where(a1 < 0, 0, a1)
    a1, a2 = np.clip(a1, 0, 1), np.clip(a2, 0, 1)
    s = a1 + a2
    k = np.where(s > 1, 1 / np.maximum(s, 1e-6), 1)
    return a1 * k, a2 * k


def umbral_trama(h, w, celda):
    """Umbral de cada píxel en una trama redonda a 45°: la fracción de la celda más cerca del centro que él."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.deg2rad(45)
    u = (xx * np.cos(t) + yy * np.sin(t)) / celda
    v = (-xx * np.sin(t) + yy * np.cos(t)) / celda
    du, dv = (u % 1) - 0.5, (v % 1) - 0.5
    d = np.sqrt(du ** 2 + dv ** 2)
    a = np.pi * d ** 2
    m = d > 0.5
    dm = np.where(m, d, 0.5)
    a = np.where(m, a - 4 * (dm ** 2 * np.arccos(np.clip(0.5 / dm, -1, 1)) - 0.5 * np.sqrt(np.maximum(dm ** 2 - 0.25, 0))), a)
    return np.clip(a, 0, 1)


def limpiar(idx, n, min_px):
    out = idx.copy()
    for k in range(1, n):
        m = (idx == k).astype(np.uint8)
        _, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        chicas = np.where(st[1:, cv2.CC_STAT_AREA] < min_px)[0] + 1
        out[np.isin(lab, chicas)] = 0
    return out


def main(ruta):
    cfg = json.load(open(ruta, encoding='utf-8'))
    base = os.path.dirname(os.path.abspath(ruta))
    hoja = np.asarray(Image.open(os.path.join(base, cfg['hoja'])).convert('RGB'))
    sal = os.path.join(base, cfg['salida'])
    os.makedirs(sal, exist_ok=True)
    control = {}
    for a in cfg['artes']:
        x0, y0, x1, y1 = a['caja']
        rec = hoja[y0:y1, x0:x1]
        ancho = round(a['ancho_cm'] * 10 * PX_MM)
        alto = round(rec.shape[0] * ancho / rec.shape[1])
        img = np.asarray(Image.fromarray(rec).resize((ancho, alto), Image.LANCZOS)).astype(np.float32)
        celda = a.get('celda_mm', 2.0) * PX_MM
        # 'srgb': la cobertura sigue el valor de la pantalla (así se ve como el original); 'lineal': la luz física
        ESPACIO['f'] = (lambda c: c / 255.0) if a.get('espacio') == 'srgb' else lineal
        tela = hex_rgb(a['fondo'])
        nombres = ['_fondo'] + list(a['tintas'])
        pal = np.stack([tela] + [hex_rgb(v) for v in a['tintas'].values()]).astype(np.uint8)
        i_an, i_ce, i_ma = nombres.index(a['anillo']), nombres.index(a['centro']), nombres.index(a['marcador'])
        # 1. marcador: sólido, por cercanía de color en Lab (con su borde suavizado incluido)
        lab = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
        lm = cv2.cvtColor(hex_rgb(a['tintas'][a['marcador']]).astype(np.uint8).reshape(1, 1, 3), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
        dm = np.sqrt(((lab - lm) ** 2).sum(-1))
        marc = (dm < a.get('marcador_dist', 38)).astype(np.uint8)
        marc = cv2.morphologyEx(marc, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        # 2. coberturas de la foto, sobre el original apenas suavizado (≈ media celda) para no mezclar su trama con la nuestra
        sig = celda * a.get('suavizado', 0.35)
        if a.get('nitidez'):   # recupera el borde de los detalles (costuras, dedos) que el suavizado se come
            bl = cv2.GaussianBlur(img, (0, 0), celda * 0.8)
            img = np.clip(img + a['nitidez'] * (img - bl), 0, 255)
        lisa = cv2.GaussianBlur(img, (0, 0), sig)
        ca, cc = coberturas(lisa, tela, pal[i_an].astype(np.float32), pal[i_ce].astype(np.float32))
        tot = ca + cc
        # los sólidos (letras y su sombra) se leen sin suavizar, para que el borde quede limpio
        sa, sc = coberturas(img, tela, pal[i_an].astype(np.float32), pal[i_ce].astype(np.float32))
        # sólido = tinta plana de verdad (letras y su sombra): cobertura llena Y sin textura en el original
        gris = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        r = int(celda * 0.6) | 1
        med = cv2.blur(gris, (r, r)); var = cv2.blur(gris * gris, (r, r)) - med * med
        plano = np.sqrt(np.maximum(var, 0)) < a.get('plano_std', 7)
        solido = cv2.morphologyEx((((sa + sc) > 0.92) & plano).astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(celda * 1.2),) * 2, np.uint8)) > 0
        solido = cv2.morphologyEx(solido.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
        # los sólidos solo se buscan donde hay texto (cajas en fracción del arte); la foto nunca se vuelve sólido
        if a.get('zona_solida'):
            zs = np.zeros_like(solido)
            for fx0, fy0, fx1, fy1 in a['zona_solida']:
                zs[int(fy0 * alto):int(fy1 * alto), int(fx0 * ancho):int(fx1 * ancho)] = True
            solido &= zs
        # cobertura por luz (clara): la escena se lee por su oscuridad en el original, no por mezcla de tintas
        if a.get('cobertura') == 'luz':
            lum_u = cv2.cvtColor(lisa.astype(np.uint8), cv2.COLOR_RGB2GRAY)
            if a.get('clahe'):   # contraste local: el detalle de la calle de noche no se pierde en las sombras
                lum_u = cv2.createCLAHE(clipLimit=a['clahe'], tileGridSize=(8, 8)).apply(lum_u)
            lum_e = lum_u.astype(np.float32) / 255
            lo_e, hi_e = a.get('luz_umbral', [0.1, 0.9])
            tot = np.where(solido, tot, np.clip(((1 - lum_e) - lo_e) / (hi_e - lo_e), 0, 1))
        curva = a.get('curva', 1.0)
        if a.get('tope_modo') == 'escala':   # comprime toda la escala: las sombras guardan su detalle en vez de aplanarse
            tot_f = np.where(solido, 1.0, (tot ** curva) * a.get('tope', 1.0))
        else:
            tot_f = np.where(solido, 1.0, np.minimum(tot ** curva, a.get('tope', 1.0)))   # tope: sombra de la foto sin volverse mancha
        frac_c = np.where(tot > 1e-4, cc / np.maximum(tot, 1e-4), 0)
        # reparto por tono (dirección de arte): en oscura los medios van en el anillo (violeta) y solo las luces en el
        # centro (hueso); en clara los medios van en el anillo (violeta medio) y solo las sombras en el centro (noche)
        if a.get('reparto') == 'tono':
            lum = cv2.cvtColor(lisa.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
            lo, hi = a.get('reparto_umbral', [0.35, 0.80])
            x = (lum - lo) / (hi - lo) if a['fondo'].upper() == '#000000' else ((1 - lum) - lo) / (hi - lo)
            frac_c = np.minimum(frac_c, np.clip(x, 0, 1))
        frac_c = np.where(solido, (sc / np.maximum(sa + sc, 1e-4)), frac_c)
        # máscara orgánica: la escena se deshace hacia la tela con un borde irregular (nunca un recuadro).
        # 'mascara': {"centro": [fx, fy], "radio": [frx, fry], "suave": 0.35, "ruido": 0.12, "ruido_cm": 3.5, "semilla": 3}
        if a.get('mascara'):
            mk = a['mascara']
            yy, xx = np.mgrid[0:alto, 0:ancho].astype(np.float32)
            r = np.sqrt(((xx / ancho - mk['centro'][0]) / mk['radio'][0]) ** 2 + ((yy / alto - mk['centro'][1]) / mk['radio'][1]) ** 2)
            rng = np.random.default_rng(mk.get('semilla', 3))
            esc = max(4, int(ancho / (mk.get('ruido_cm', 3.5) * 10 * PX_MM)))
            ruido = cv2.resize(rng.standard_normal((int(esc * alto / ancho) + 2, esc + 2)).astype(np.float32), (ancho, alto), interpolation=cv2.INTER_CUBIC)
            r = r + ruido * mk.get('ruido', 0.12)
            suave = mk.get('suave', 0.35)
            m = np.clip((1 - r) / suave, 0, 1)
            m = m * m * (3 - 2 * m)
            tot_f = np.where(solido, tot_f, tot_f * m)
        # la noche (lo más oscuro y lejos del centro) casi no se imprime en clara: baja la tinta del fondo oscuro
        if a.get('noche_baja'):
            lum0 = cv2.cvtColor(lisa.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
            oscuro = np.clip((0.45 - lum0) / 0.25, 0, 1)
            tot_f = np.where(solido, tot_f, tot_f * (1 - a['noche_baja'] * oscuro))
        tot_f = np.where(tot_f < a.get('piso', 0.05), 0, tot_f)
        T = umbral_trama(alto, ancho, celda)
        idx = np.zeros((alto, ancho), np.uint8)
        idx[T < tot_f] = i_an
        idx[T < tot_f * frac_c] = i_ce
        # escena a una sola tinta (clara): fuera de las letras todo punto va en la tinta del centro, limpio y legible
        if a.get('escena_una_tinta'):
            idx[(T < tot_f) & ~solido] = i_ce
        # los sólidos llevan la tinta que domina en cada píxel, sin trama
        idx[solido] = np.where(sc[solido] > sa[solido], i_ce, i_an)
        # borde de los sólidos: cada píxel se decide por su propio color (sin trama), para que la letra quede limpia
        k = int(celda * 3.5) | 1   # radio ≈ 1,75 celdas: más allá del alcance del suavizado
        borde = (cv2.dilate(solido.astype(np.uint8), np.ones((k, k), np.uint8)) > 0) & ~solido
        lleno = borde & ((sa + sc) > 0.45)
        # el píxel de transición (cobertura incompleta) va en la tinta del anillo, para que no deje un hilo de la otra
        idx[lleno] = np.where((sc[lleno] > sa[lleno]) & ((sa + sc)[lleno] > 0.88), i_ce, i_an)
        idx[borde & ((sa + sc) <= 0.45)] = 0
        # hilos finos de la tinta del centro pegados al sólido (menos de 0,5 mm de grueso): pasan al anillo
        zona = cv2.dilate(solido.astype(np.uint8), np.ones((k, k), np.uint8)) > 0
        ce = ((idx == i_ce) & zona).astype(np.uint8)
        n = max(3, int(0.5 * PX_MM) | 1)
        grueso = cv2.morphologyEx(ce, cv2.MORPH_OPEN, np.ones((n, n), np.uint8)) > 0
        idx[(ce > 0) & ~grueso] = i_an
        idx[marc > 0] = i_ma
        idx = limpiar(idx, len(nombres), int((0.4 * PX_MM) ** 2))
        rgba = np.zeros((alto, ancho, 4), np.uint8)
        rgba[..., :3] = pal[idx]
        rgba[..., 3] = np.where(idx > 0, 255, 0)
        Image.fromarray(rgba).save(os.path.join(sal, a['nombre'] + '.png'), dpi=(PPP, PPP))
        control[a['nombre']] = {
            'px': [ancho, alto], 'cm': [round(ancho / PX_MM / 10, 1), round(alto / PX_MM / 10, 1)],
            'tinta_pct': round(float((idx > 0).mean()) * 100, 1),
            'por_tinta_pct': {n: round(float((idx == k).mean()) * 100, 1) for k, n in enumerate(nombres) if k},
            'alfa_parcial': 0, 'curva': curva,
        }
        print(a['nombre'], control[a['nombre']])
    json.dump(control, open(os.path.join(sal, 'control-dtf.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
