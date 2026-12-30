"""Lámina de prenda OVERSIZE en local (sin créditos): camiseta plana de corte boxy, de espalda y de frente,
con el arte DTF puesto a su medida real en cm, en prenda oscura y clara.

No es una foto de venta (eso es del fotógrafo): sirve para revisar proporción, ubicación y lectura del
arte en la prenda antes de producir. La silueta se dibuja con las medidas de una oversize talla M
(60 cm de axila a axila, 74 cm de largo, hombro caído) y la tela lleva grano y pliegues suaves.

Uso:
  python lamina_oversize.py config.json
El JSON trae: salida, titulo, y "filas": [{tela, nombre, espalda, frente, detalle?}], con rutas a los PNG
de 300 ppp. Ubicación (decisión de la colección 03): espalda 9 cm bajo el cuello, centrada; frase del
frente abajo a la izquierda (vista de frente), 10 cm sobre el ruedo y 8 cm de la costura lateral.
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
PX_CM_ARTE = 300 / 2.54

# media silueta derecha (cm). y = 0 en el punto del cuello sobre el hombro
CUERPO = [(9.5, 0), (27.5, 3.2), (44.0, 18.0), (37.2, 33.0), (30.5, 28.0), (31.0, 73.2), (0, 74.0)]
CUELLO = {'espalda': 2.5, 'frente': 10.0}
ANCHO_CM, LARGO_CM = 2 * 44.0, 74.0


def _poly(lado, s, ox, oy):
    der = [(ox + x * s, oy + y * s) for x, y in CUERPO]
    izq = [(ox - x * s, oy + y * s) for x, y in reversed(CUERPO[:-1])]
    return der + izq


def camiseta(tela, lado, s, semilla=1):
    """RGBA de la camiseta (fondo transparente) a s px/cm, con sombra de piso aparte."""
    W, H = int((ANCHO_CM + 6) * s), int((LARGO_CM + 6) * s)
    ox, oy = W / 2, 3 * s
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    d.polygon(_poly(lado, s, ox, oy), fill=255)
    # escote
    cd = CUELLO[lado]
    cm_ = Image.new('L', (W, H), 0)
    ImageDraw.Draw(cm_).chord((ox - 9.5 * s, oy - cd * s, ox + 9.5 * s, oy + cd * s), 0, 180, fill=255)
    ImageDraw.Draw(cm_).rectangle((ox - 9.5 * s, oy - 0.2 * s, ox + 9.5 * s, oy + 0.6 * s), fill=0)
    d.rectangle((ox - 9.5 * s, oy - 0.0 * s, ox + 9.5 * s, oy + 1.5 * s), fill=255)
    cuello = np.asarray(cm_.filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) / 255
    mask = np.asarray(m.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
    base = np.array([int(tela[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    clara = base.mean() > 128
    rng = np.random.default_rng(semilla)
    # pliegues suaves y caída de luz
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    luz = 1.0 + 0.05 * (1 - yy / H) - 0.04 * np.abs(xx - ox) / (W / 2)
    for _ in range(9):
        cx, cy = rng.uniform(0.2, 0.8) * W, rng.uniform(0.15, 0.95) * H
        ang = rng.uniform(-0.5, 0.5) + np.pi / 2
        largo, ancho = rng.uniform(8, 22) * s, rng.uniform(0.6, 1.6) * s
        u = (xx - cx) * np.cos(ang) + (yy - cy) * np.sin(ang)
        v = -(xx - cx) * np.sin(ang) + (yy - cy) * np.cos(ang)
        luz += rng.choice([-1, 1]) * 0.035 * np.exp(-(u / largo) ** 2 - (v / ancho) ** 2)
    grano = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.7) * (0.018 if clara else 0.05)
    if clara:
        col = base[None, None] * (luz + grano)[..., None]
    else:
        col = base[None, None] * (luz + grano * 3)[..., None] + 6 * (luz - 1)[..., None] * 40
    # por el escote se ve el interior de la espalda, más oscuro
    col = col * (1 - cuello[..., None] * (0.12 if clara else 0.45))
    col = np.clip(col, 0, 255)
    # costura del hombro caído y del cuello
    img = Image.fromarray(np.dstack([col, mask * 255]).astype(np.uint8), 'RGBA')
    dd = ImageDraw.Draw(img)
    linea = tuple(int(c * (0.86 if clara else 1.35) + (0 if clara else 8)) for c in base) + (255,)
    for sgn in (1, -1):
        dd.line([(ox + sgn * 27.5 * s, oy + 3.2 * s), (ox + sgn * 30.5 * s, oy + 28 * s)], fill=linea, width=max(1, int(s * 0.12)))
    dd.arc((ox - 9.5 * s, oy - cd * s, ox + 9.5 * s, oy + cd * s), 0, 180, fill=linea, width=max(1, int(s * 0.12)))
    dd.arc((ox - 11.4 * s, oy - (cd + 2.0) * s, ox + 11.4 * s, oy + (cd + 2.0) * s), 8, 172, fill=linea, width=max(1, int(s * 0.12)))
    return img, (ox, oy)


def poner(cam, origen, arte_path, s, x_cm, y_cm, ancla='centro'):
    arte = Image.open(arte_path).convert('RGBA')
    w = max(1, round(arte.width / PX_CM_ARTE * s))
    h = max(1, round(arte.height / PX_CM_ARTE * s))
    a = arte.resize((w, h), Image.LANCZOS)
    ox, oy = origen
    x = ox + x_cm * s - (w / 2 if ancla == 'centro' else 0)
    y = oy + y_cm * s
    # el arte sigue la luz de la tela (un poco)
    capa = Image.new('RGBA', cam.size, (0, 0, 0, 0))
    capa.alpha_composite(a, (int(x), int(y)))
    cam.alpha_composite(capa)
    return (int(x), int(y), w, h)


def main(ruta):
    cfg = json.load(open(ruta, encoding='utf-8'))
    base = os.path.dirname(os.path.abspath(ruta))
    s = cfg.get('px_cm', 15)
    F = ImageFont.truetype(os.path.join(AQUI, 'fuentes', 'Anton-Regular.ttf'), int(s * 3.2))
    f2 = ImageFont.truetype(os.path.join(AQUI, 'fuentes', 'Anton-Regular.ttf'), int(s * 1.25))
    filas = cfg['filas']
    cw, ch = int((ANCHO_CM + 6) * s), int((LARGO_CM + 6) * s)
    W = int(cw * 1.78)
    H = int(ch * len(filas) + s * 8)
    lam = Image.new('RGB', (W, H), cfg.get('fondo', '#D6D2CB'))
    d = ImageDraw.Draw(lam)
    d.text((int(2 * s), int(1.6 * s)), cfg['titulo'], font=F, fill='#1A1A1A')
    for i, f in enumerate(filas):
        y0 = int(s * 7 + i * ch)
        esp, o = camiseta(f['tela'], 'espalda', s, semilla=i + 1)
        caja_e = poner(esp, o, os.path.join(base, f['espalda']), s, 0, CUELLO['espalda'] + 9.0)
        fre, o2 = camiseta(f['tela'], 'frente', s, semilla=i + 7)
        fa = Image.open(os.path.join(base, f['frente']))
        fh_cm = fa.height / PX_CM_ARTE
        caja_f = poner(fre, o2, os.path.join(base, f['frente']), s, -31.0 + 8.0, 74.0 - 10.0 - fh_cm, ancla='izq')
        # sombra de piso
        for cam, x in ((esp, int(-0.02 * cw)), (fre, int(cw * 0.80))):
            sh = Image.new('RGBA', cam.size, (0, 0, 0, 0))
            sh.putalpha(cam.getchannel('A').filter(ImageFilter.GaussianBlur(s * 0.8)).point(lambda v: int(v * 0.35)))
            lam.paste(Image.new('RGB', cam.size, (40, 36, 32)), (x + int(s * 0.5), y0 + int(s * 0.9)), sh.getchannel('A'))
            lam.paste(cam, (x, y0), cam)
        d.text((int(-0.02 * cw + caja_e[0]), y0 + caja_e[1] - int(s * 1.9)),
               f"{f['nombre']} · ESPALDA {cfg['medida_espalda']}", font=f2, fill='#EEE8DC' if f['tela'] < '#80' else '#3B1A78')
        d.text((int(cw * 0.80) + caja_f[0], y0 + caja_f[1] + caja_f[3] + int(s * 0.8)),
               f"FRENTE {cfg['medida_frente']}", font=f2, fill='#EEE8DC' if f['tela'] < '#80' else '#3B1A78')
    out = os.path.join(base, cfg['salida'])
    lam.save(out, quality=92)
    r, e = os.path.splitext(out)
    lam.resize((360, round(H * 360 / W)), Image.LANCZOS).save(r + '-360' + e)
    print(out, lam.size)


if __name__ == '__main__':
    main(sys.argv[1])
