"""Foto intervenida -> DTF en las DOS tonalidades diseñadas (colección 03 oversize y las que usen foto).

Es la herramienta de PRODUCCIÓN para arte fotográfico en semitono. Reusa el motor de trama de
CONSTRUCTED SPIRITS (constructed-spirits/tools/trama.py: punto redondo a 45°, celda en mm, punto y
hueco mínimos, islas fuera) y añade lo que la foto pide y CS no tenía:

  * Dos tonalidades DISEÑADAS, no un filtro:
      oscura -> la tinta dibuja las LUCES: violeta en medios tonos (puntos) y hueso en las luces
                (puntos que se cierran a sólido en lo más claro), punto dentro de punto.
      clara  -> la tinta dibuja las SOMBRAS (positivo, como una foto de periódico): violeta medio en
                medios tonos y violeta noche en las sombras, con la curva comprimida para que el negro
                de la noche no se vuelva una masa; la escena se abre hacia la tela con una máscara
                más cerrada alrededor del protagonista.
  * Marcador (lima): se detecta por color en la foto, se rellena la foto debajo (inpaint) para que no
    deje fantasma, se reescala liso y va SIEMPRE sólido. El halo de spray no se imprime.
  * Bordes: la escena se deshace en puntos con una máscara orgánica (elipse + ruido de baja frecuencia);
    nunca un recuadro. El fondo se suaviza más que el protagonista (profundidad).
  * Título de espalda y frase del frente con la tipografía de la colección, en sólido, con calado de la
    trama alrededor del título (que se lea) y desgaste opcional con huecos >= 1 mm (apto DTF).
  * Control: alfa binario, solo hex de la paleta, cobertura del rectángulo y tela libre dentro de la
    figura, islas menores que el punto mínimo.

Uso (desde herramientas-arte/):
  python foto_intervenida.py config.json   (sin -I: usa las librerías instaladas con --user)
El JSON describe la foto, el recorte, las paletas, el texto y la máscara (ver
coleccion-03-oversize/piloto-los-de-siempre/config-v1.json como modelo).
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'constructed-spirits', 'tools'))
from trama import _screen, _clamp_cov, _drop_small, _open  # noqa: E402  (motor de CS)

DPI = 300
PX = DPI / 25.4  # px por mm


def rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)


def ramp(x, lo, hi):
    return np.clip((x - lo) / max(1e-6, hi - lo), 0.0, 1.0)


def fuente(cfg_f, size):
    f = ImageFont.truetype(os.path.join(AQUI, 'fuentes', cfg_f['archivo']), size)
    if cfg_f.get('ejes'):
        f.set_variation_by_axes(cfg_f['ejes'])
    return f


# ---------------------------------------------------------------- foto
def mascara_lima(src, c):
    hsv = cv2.cvtColor(src, cv2.COLOR_RGB2HSV).astype(np.int32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    nucleo = (h >= c['h_lo']) & (h <= c['h_hi']) & (s >= c['s_min']) & (v >= c['v_min'])
    halo = (h >= c['h_lo'] - 4) & (h <= c['h_hi'] + 6) & (s >= 40) & (v >= 60)
    return nucleo, halo


def mascara_foco(h, w, m, semilla=3):
    """Elipse orgánica: 1 dentro del foco, 0 fuera, con borde suave modulado por ruido."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - m['cx'] * w) / (m['rx'] * w)) ** 2 + ((yy - m['cy'] * h) / (m['ry'] * h)) ** 2)
    rng = np.random.default_rng(semilla)
    ruido = cv2.resize(rng.random((9, 9)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    ruido2 = cv2.resize(rng.random((23, 23)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    d = d + (ruido - 0.5) * m.get('ruido', 0.25) + (ruido2 - 0.5) * m.get('ruido', 0.25) * 0.4
    return np.clip((1.0 - d) / m['suave'] + 0.5, 0, 1) ** m.get('curva', 1.0)


def preparar_foto(cfg, foto=None, recorte=None, lima=None):
    src = np.asarray(Image.open(foto or cfg['foto']).convert('RGB'))
    x0, y0, x1, y1 = recorte or cfg['recorte']
    src = src[y0:y1, x0:x1].copy()
    nucleo, halo = mascara_lima(src, lima or cfg['lima'])
    # la foto debajo del marcador se reconstruye para que la trama no deje su fantasma
    tapa = cv2.dilate((nucleo | halo).astype(np.uint8), np.ones((7, 7), np.uint8))
    limpia = cv2.inpaint(cv2.cvtColor(src, cv2.COLOR_RGB2BGR), tapa * 255, 7, cv2.INPAINT_TELEA)
    gris = cv2.cvtColor(limpia, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255.0
    return src, gris, nucleo


def a_campo(arr, W, H, interp=cv2.INTER_CUBIC):
    return cv2.resize(arr, (W, H), interpolation=interp)


def lima_campo(nucleo, W, H, min_mm):
    f = cv2.GaussianBlur(nucleo.astype(np.float32), (0, 0), 0.8)
    big = a_campo(f, W, H) > 0.42
    big = _open(big, 1.0)
    return _drop_small(big, (min_mm * PX) ** 2)


def tramar(gris, nucleo, cfg, tono):
    """Devuelve etiquetas (0 tela, 1 tinta A, 2 tinta B, 3 marcador) del tamaño del campo de la foto."""
    W = int(round(cfg['foto_ancho_mm'] * PX))
    H = int(round(W * gris.shape[0] / gris.shape[1]))
    t = cfg['tonos'][tono]
    g = a_campo(gris, W, H)
    nitida = cv2.GaussianBlur(g, (0, 0), cfg['suave_mm'] * PX)
    fondo = cv2.GaussianBlur(g, (0, 0), cfg['fondo_suave_mm'] * PX)
    foco = mascara_foco(H, W, t['foco'])
    if cfg.get('figura_mascara') is not None:  # silueta real del protagonista (rembg isnet, ver catálogo)
        fm = a_campo(cfg['figura_mascara'], W, H)
        nucleo_figura = np.clip(cv2.GaussianBlur(fm, (0, 0), cfg.get('figura_pluma_mm', 2.0) * PX), 0, 1)
    else:
        nucleo_figura = mascara_foco(H, W, cfg['figura'], semilla=5)
    g = nucleo_figura * nitida + (1 - nucleo_figura) * fondo  # el protagonista nítido, el fondo suave
    g = np.clip((g - cfg['negro']) / (cfg['blanco'] - cfg['negro']), 0, 1)
    cell, mind = cfg['celda_mm'], cfg['punto_min_mm']
    T = _screen((H, W), cell, 45.0)
    lab = np.zeros((H, W), np.uint8)
    # el fondo pesa menos que el protagonista: la escena se abre hacia la tela alrededor de la figura
    foco = foco * (nucleo_figura + (1 - nucleo_figura) * t.get('fondo_peso', 1.0))
    if tono == 'oscura':
        luz = g ** t.get('gamma', 1.0)
        cA = _clamp_cov(ramp(luz, *t['a_rango']) * t['a_tope'] * foco, cell, mind)
        cB = _clamp_cov(ramp(luz, *t['b_rango']) * foco, cell, mind)
        lab[cA > T] = 1
        lab[(cB > T) | ((luz >= t['b_solido']) & (foco > 0.85))] = 2
    else:
        sombra = (1.0 - g) ** t.get('gamma', 1.0)
        cA = ramp(sombra, *t['a_rango']) * t['a_tope']
        if t.get('piso_figura'):  # en tela clara la figura nunca queda en blanco puro: trae su punto mínimo
            cA = np.maximum(cA, t['piso_figura'] * nucleo_figura)
        cA = _clamp_cov(cA * foco, cell, mind)
        caida = 1.0
        if t.get('b_caida'):  # el negro profundo de la noche no se imprime como masa: baja la tinta
            lo, hi, k = t['b_caida']
            caida = 1.0 - k * ramp(sombra, lo, hi)
        cB = _clamp_cov(ramp(sombra, *t['b_rango']) * t['b_tope'] * caida * foco, cell, mind)
        lab[cA > T] = 1
        lab[cB > T] = 2
    if t.get('contorno_mm'):  # contorno sólido de la silueta (dibuja la forma en tela clara)
        sil = (nucleo_figura > 0.5).astype(np.uint8)
        r = int(round(t['contorno_mm'] * PX))
        ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        borde = (cv2.dilate(sil, ker) > 0) & ~(sil > 0)
        lab[borde] = 2
    lab[lima_campo(nucleo, W, H, cfg['lima_min_mm'])] = 3
    for (bx0, by0, bx1, by1), (dx, dy) in cfg.get('lima_mover', []):
        k = W / nucleo.shape[1]
        X0, Y0, X1, Y1 = int(bx0 * k), int(by0 * k), int(bx1 * k), int(by1 * k)
        trozo = lab[Y0:Y1, X0:X1] == 3
        lab[Y0:Y1, X0:X1][trozo] = 0
        DX, DY = int(round(dx * PX)), int(round(dy * PX))
        lab[Y0 + DY:Y1 + DY, X0 + DX:X1 + DX][trozo] = 3
    minpx = np.pi / 4 * (mind * PX) ** 2 * 0.8
    for v in (1, 2):
        m = lab == v
        lab[m & ~_drop_small(m, minpx)] = 0
    return lab


# ---------------------------------------------------------------- texto
def texto_mascara(lineas, ancho_px, cfg_f, interlinea, justificar=True):
    """Bloque de líneas: cada línea escalada al mismo ancho (bloque) o al tamaño de la primera."""
    capas = []
    for ln in lineas:
        size = 600
        while True:
            f = fuente(cfg_f, size)
            b = f.getbbox(ln)
            if b[2] - b[0] <= ancho_px:
                break
            size -= 6
        if not justificar and capas:
            f = fuente(cfg_f, capas[0][2]); b = f.getbbox(ln)
        im = Image.new('L', (b[2] - b[0] + 4, b[3] - b[1] + 4), 0)
        ImageDraw.Draw(im).text((2 - b[0], 2 - b[1]), ln, font=f, fill=255)
        capas.append((np.asarray(im) > 127, b, size))
    gap = int(round(interlinea * capas[0][0].shape[0]))
    H = sum(c[0].shape[0] for c in capas) + gap * (len(capas) - 1)
    out = np.zeros((H, ancho_px + 8), bool)
    y = 0
    for m, _, _ in capas:
        out[y:y + m.shape[0], :m.shape[1]] |= m[:, :ancho_px + 8]
        y += m.shape[0] + gap
    cols = np.where(out.any(axis=0))[0]
    return out[:, :cols.max() + 1]


def desgastar(m, cuanto, semilla=11):
    """Huecos redondeados de 1 a 2,5 mm (nunca ruido fino: el DTF no lo aguanta)."""
    if cuanto <= 0:
        return m
    rng = np.random.default_rng(semilla)
    h, w = m.shape
    n = cv2.resize(rng.random((max(2, h // 14), max(2, w // 14))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    huecos = n > np.quantile(n, 1 - cuanto)
    huecos = _open(huecos, 1.0)
    out = m & ~huecos
    return _drop_small(out, (1.2 * PX) ** 2)


# ---------------------------------------------------------------- composición
def espalda(cfg, tono, gris, nucleo):
    pal = cfg['tonos'][tono]['tintas']
    foto = tramar(gris, nucleo, cfg, tono)
    W = foto.shape[1]
    tit_w = int(round(cfg['titulo_ancho'] * W))
    tit = texto_mascara([cfg['titulo']], tit_w, cfg['fuente'], 0)
    tit = desgastar(tit, cfg.get('desgaste', 0))
    solape = int(round(cfg['titulo_solape_mm'] * PX))
    H = tit.shape[0] + foto.shape[0] - solape
    lab = np.zeros((H, W), np.uint8)
    lab[tit.shape[0] - solape:] = foto
    tx = (W - tit.shape[1]) // 2
    zona = np.zeros((H, W), bool)
    zona[:tit.shape[0], tx:tx + tit.shape[1]] = tit
    calado = cv2.dilate(zona.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(cfg['calado_mm'] * PX) * 2 + 1,) * 2)) > 0
    lab[calado & (lab != 3)] = 0
    lab[zona] = 4  # título
    return lab, pal


def frente(cfg, tono, nucleo):
    pal = cfg['tonos'][tono]['tintas']
    ancho = int(round(cfg['frente']['ancho_mm'] * PX))
    txt = texto_mascara(cfg['frente']['lineas'], ancho, cfg['fuente'], cfg['frente']['interlinea'])
    # el gesto de marcador del frente sale del mismo trazo de la foto (la misma mano): su mancha más grande
    x0, y0, x1, y1 = cfg['frente']['trazo_recorte']
    sub_n = nucleo[y0:y1, x0:x1].astype(np.uint8)
    n, comp, st, _ = cv2.connectedComponentsWithStats(sub_n, 8)
    mayor = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    tr = (comp == mayor).astype(np.float32)
    ys, xs = np.where(tr > 0)
    tr = tr[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    tw = int(round(cfg['frente']['trazo_ancho_mm'] * PX))
    th = int(round(tw * tr.shape[0] / tr.shape[1] * cfg['frente'].get('trazo_alto', 1.0)))
    trazo = cv2.resize(cv2.GaussianBlur(tr, (0, 0), 0.8), (tw, th), interpolation=cv2.INTER_CUBIC) > 0.42
    trazo = _drop_small(_open(trazo, 0.8), (cfg['lima_min_mm'] * PX) ** 2)
    dx, dy = [int(round(v * PX)) for v in cfg['frente'].get('trazo_desfase_mm', (0, 0))]
    m = 20
    H = max(txt.shape[0], th) + 2 * m + abs(dy) * 2
    W = max(txt.shape[1], tw) + 2 * m + abs(dx) * 2
    lab = np.zeros((H, W), np.uint8)
    cy, cx = H // 2, W // 2
    ty, tx = cy - txt.shape[0] // 2, cx - txt.shape[1] // 2
    lab[ty:ty + txt.shape[0], tx:tx + txt.shape[1]][txt] = 4
    oy, ox = cy - th // 2 + dy, cx - tw // 2 + dx
    lab[oy:oy + th, ox:ox + tw][trazo] = 3
    ys, xs = np.where(lab > 0)
    return lab[ys.min():ys.max() + 1, xs.min():xs.max() + 1], pal


def a_rgba(lab, pal, frente_txt=False):
    out = np.zeros(lab.shape + (4,), np.uint8)
    for v, k in ((1, 'a'), (2, 'b'), (3, 'marcador'), (4, 'texto')):
        if v == 4 and frente_txt:
            k = 'texto_frente'
        m = lab == v
        out[m, :3] = rgb(pal[k])
        out[m, 3] = 255
    return out


def control(rgba, pal, figura_px=None):
    a = rgba[..., 3]
    tinta = a == 255
    hexes = sorted({pal[k].upper() for k in ('a', 'b', 'marcador', 'texto', 'texto_frente')})
    cols = {h: round(float((tinta & np.all(rgba[..., :3] == rgb(h), axis=2)).mean() * 100), 1) for h in hexes}
    otros = int((tinta & ~np.any([np.all(rgba[..., :3] == rgb(h), axis=2) for h in hexes], axis=0)).sum())
    r = {'px': list(rgba.shape[1::-1]), 'cm': [round(rgba.shape[1] / PX / 10, 1), round(rgba.shape[0] / PX / 10, 1)],
         'semitransparentes': int(((a > 0) & (a < 255)).sum()), 'pixeles_fuera_de_paleta': otros,
         'tinta_%_del_rectangulo': round(float(tinta.mean() * 100), 1), 'por_tinta_%': cols}
    if figura_px:
        x0, y0, x1, y1 = figura_px
        r['tela_libre_en_la_figura_%'] = round(float((1 - tinta[y0:y1, x0:x1].mean()) * 100), 1)
    return r


def vista(rgba, tela, ancho=None):
    im = Image.fromarray(rgba, 'RGBA')
    fondo = Image.new('RGBA', im.size, tela)
    fondo.alpha_composite(im)
    out = fondo.convert('RGB')
    if ancho:
        out = out.resize((ancho, round(out.height * ancho / out.width)), Image.LANCZOS)
    return out


def main(ruta):
    cfg = json.load(open(ruta, encoding='utf-8'))
    base = os.path.dirname(os.path.abspath(ruta))
    cfg['foto'] = os.path.join(base, cfg['foto'])
    salida = os.path.join(base, cfg['salida'])
    os.makedirs(salida, exist_ok=True)
    src, gris, nucleo = preparar_foto(cfg)
    if cfg.get('figura_mascara'):
        x0, y0, x1, y1 = cfg['recorte']
        fm = np.asarray(Image.open(os.path.join(base, cfg['figura_mascara'])).convert('L')).astype(np.float32) / 255
        cfg['figura_mascara'] = fm[y0:y1, x0:x1]
    rep = {}
    por_tono = {'oscura': (src, gris, nucleo)}
    # Panel claro DISEÑADO aparte (p. ej. la imagen de Nano Banana trae la escena para prenda blanca a la
    # derecha): "foto_clara", "recorte_clara" y "lima_clara". Esa foto ya es positiva (oscuro = tinta).
    if cfg.get('foto_clara'):
        por_tono['clara'] = preparar_foto(cfg, os.path.join(base, cfg['foto_clara']), cfg.get('recorte_clara'), cfg.get('lima_clara'))
    else:
        por_tono['clara'] = por_tono['oscura']
    for tono in ('oscura', 'clara'):
        src, gris, nucleo = por_tono[tono]
        lab, pal = espalda(cfg, tono, gris, nucleo)
        rgba = a_rgba(lab, pal)
        k = rgba.shape[1] / src.shape[1]
        fx0, fy0, fx1, fy1 = cfg['figura_src']
        off = lab.shape[0] - int(round(k * src.shape[0]))
        fig = (int(fx0 * k), int(fy0 * k) + off, int(fx1 * k), int(fy1 * k) + off)
        Image.fromarray(rgba, 'RGBA').save(os.path.join(salida, f'espalda-{tono}.png'), dpi=(DPI, DPI))
        rep[f'espalda-{tono}'] = control(rgba, pal, fig)
        flab, _ = frente(cfg, tono, nucleo)
        frgba = a_rgba(flab, pal, True)
        Image.fromarray(frgba, 'RGBA').save(os.path.join(salida, f'frente-{tono}.png'), dpi=(DPI, DPI))
        rep[f'frente-{tono}'] = control(frgba, pal)
        for nombre, tela in cfg['tonos'][tono]['telas'].items():
            vista(rgba, tela, 1400).save(os.path.join(salida, f'_vista-espalda-{tono}-{nombre}.jpg'), quality=90)
    json.dump(rep, open(os.path.join(salida, 'control-dtf.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in rep.items():
        print(k, v)


if __name__ == '__main__':
    main(sys.argv[1])
