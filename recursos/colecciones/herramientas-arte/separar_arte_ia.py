"""Separa para DTF un arte COMPLETO generado por la IA (espalda + frente, prenda negra y prenda blanca en una hoja).

La IA hace el diseño, los textos y el semitono; aquí solo se:
  1. recorta cada arte de la hoja (cajas en px de la hoja),
  2. amplía al tamaño final a 300 ppp (ancho en cm),
  3. separa en las tintas exactas de su paleta (vecino más cercano en Lab) con alfa binario,
  4. limpia motas menores que el punto mínimo (0,4 mm),
  5. deshace en puntos el borde recto de la foto, si la IA la dejó en rectángulo (banda y caja en px de la hoja;
     el marcador y los textos no se tocan),
  6. mide la cobertura y deja un control DTF.

Uso: python separar_arte_ia.py config.json
config: {"hoja": "...jpg", "salida": "carpeta", "artes": [{"nombre", "caja": [x0,y0,x1,y1], "ancho_cm",
         "fondo": "#000000", "tintas": {"nombre": "#hex"}, "marcador": "nombre de la tinta que no se toca",
         "foto": [x0,y0,x1,y1] opcional, "banda_cm": 2.0, "celda_mm": 2.0, "protegidas": ["nombre", ...]}]}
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
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)


def a_lab(rgb):
    return cv2.cvtColor(rgb.reshape(-1, 1, 3), cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32)


def separar(img, fondo, tintas):
    nombres = ['_fondo'] + list(tintas)
    pal = np.stack([hex_rgb(fondo)] + [hex_rgb(v) for v in tintas.values()])
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float32)
    pl = a_lab(pal)
    d = ((lab[:, :, None, :] - pl[None, None]) ** 2).sum(-1)
    return d.argmin(-1).astype(np.uint8), nombres, pal


def limpiar(idx, n, min_px):
    out = idx.copy()
    for k in range(1, n):
        m = (idx == k).astype(np.uint8)
        c, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        chicas = np.where(st[1:, cv2.CC_STAT_AREA] < min_px)[0] + 1
        out[np.isin(lab, chicas)] = 0
    return out


def fundir_borde(idx, foto, banda, celda, protegidas):
    """Dentro de la banda junto al borde de la foto, la tinta queda solo dentro de puntos que se achican hacia afuera."""
    h, w = idx.shape
    x0, y0, x1, y1 = foto
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist = np.minimum.reduce([xx - x0, x1 - xx, yy - y0, y1 - yy])
    dentro = (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1)
    f = np.clip(dist / banda, 0, 1)
    t = np.deg2rad(45)
    u = xx * np.cos(t) + yy * np.sin(t)
    v = -xx * np.sin(t) + yy * np.cos(t)
    du, dv = (u % celda) - celda / 2, (v % celda) - celda / 2
    en_punto = np.sqrt(du ** 2 + dv ** 2) < (f * celda * 0.75)
    quitar = dentro & (f < 1) & ~en_punto & ~np.isin(idx, protegidas)
    out = idx.copy()
    out[quitar] = 0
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
        esc = ancho / rec.shape[1]
        alto = round(rec.shape[0] * esc)
        img = np.asarray(Image.fromarray(rec).resize((ancho, alto), Image.LANCZOS))
        idx, nombres, pal = separar(img, a['fondo'], a['tintas'])
        prot = [nombres.index(n) for n in a.get('protegidas', [a.get('marcador')]) if n in nombres]
        if a.get('foto'):
            fx0, fy0, fx1, fy1 = a['foto']
            foto = [(fx0 - x0) * esc, (fy0 - y0) * esc, (fx1 - x0) * esc, (fy1 - y0) * esc]
            idx = fundir_borde(idx, foto, a.get('banda_cm', 2.0) * 10 * PX_MM, a.get('celda_mm', 2.0) * PX_MM, prot)
        idx = limpiar(idx, len(nombres), int((0.4 * PX_MM) ** 2))
        rgba = np.zeros((alto, ancho, 4), np.uint8)
        rgba[..., :3] = pal[idx]
        rgba[..., 3] = np.where(idx > 0, 255, 0)
        Image.fromarray(rgba).save(os.path.join(sal, a['nombre'] + '.png'), dpi=(PPP, PPP))
        tinta = float((idx > 0).mean())
        control[a['nombre']] = {
            'px': [ancho, alto], 'cm': [round(ancho / PX_MM / 10, 1), round(alto / PX_MM / 10, 1)],
            'tinta_pct': round(tinta * 100, 1),
            'por_tinta_pct': {n: round(float((idx == k).mean()) * 100, 1) for k, n in enumerate(nombres) if k},
            'alfa_parcial': 0,
        }
        print(a['nombre'], control[a['nombre']])
    json.dump(control, open(os.path.join(sal, 'control-dtf.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
