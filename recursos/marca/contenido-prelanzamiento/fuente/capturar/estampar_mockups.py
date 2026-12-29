"""Camisetas reales (mockups lisos de CONSTRUCTED SPIRITS) recortadas SIN FONDO con su silueta, teñidas como en la
app cuando hace falta y estampadas en local con los ejemplos, para 01/2 y 05/1. No gasta créditos.

  python -I capturar/estampar_mockups.py

1. Tinte (solo la beige): como colorMockup.ts de la app, color × (luminancia / mediana de la tela, tope 1.12)
   dentro de la silueta, así conserva pliegues y sombras.
2. Estampado: herramientas-fotos/estampar.py (perspectiva, pliegues, sombra y grano de la tela) en la caja real.
   Medidas en la camiseta negra (mismo encuadre que la blanca, 1817 × 2272): cuerpo bajo las mangas 724 px = 52 cm
   (talla L) -> 13.92 px/cm; centro del pecho x = 908; borde de abajo del cuello (frente) y = 580.
   Frente mediano 22 × 28 cm con el borde superior a 8 cm del cuello -> caja 306 × 390 px, arriba en y = 691.
3. Recorte: la silueta (mockup-*-frente-silueta.png) es el alfa; sin mármol ni fondo. La sombra la pone la pieza.
Salen en fotos/: prenda-*.png (recortada a la silueta) y detalle-tela.jpg (pecho ampliado de la blanca).
"""
import os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = 'D:/laragon/www/project-marketplace'
MOCK = ROOT + '/recursos/colecciones/constructed-spirits/mockup/'
TOOL = ROOT + '/recursos/colecciones/herramientas-fotos/estampar.py'
EJ, OUT = HERE + '/ejemplos/', HERE + '/fotos/'
PXCM, CX, NECK = 724 / 52, 908, 580
CAJA = [CX, NECK + 8 * PXCM, 22 * PXCM, 28 * PXCM]


_MASKS = {}


def side_edges(r, cx):
    """Borde izquierdo y derecho del cuerpo (el tramo opaco que contiene el centro) en las filas bajo las mangas,
    pasado por un máximo/mínimo móvil hacia adentro y suavizado; lo que queda afuera de la línea nueva se vuelve
    transparente. No toca las últimas 40 filas (curva del ruedo)."""
    mb = r > .5
    h = r.shape[0]
    rows = np.where(mb[:, cx])[0]
    if len(rows) == 0:
        return r
    L = np.full(h, -1)
    R = np.full(h, -1)
    for y in rows:
        row = mb[y]
        lz = np.where(~row[:cx])[0]
        rz = np.where(~row[cx:])[0]
        L[y] = lz[-1] + 1 if len(lz) else 0
        R[y] = cx + rz[0] if len(rz) else r.shape[1]
    bottom = rows[-1] - 40
    low = rows[(rows > rows[0] + (rows[-1] - rows[0]) * .6) & (rows < bottom)]
    lw, rw = np.median(L[low]), np.median(R[low])
    # Solo desde la punta de la axila hacia abajo (fila con manga a los lados del cuerpo): en los hombros el tramo del
    # centro llega hasta el borde del hombro y no se debe tocar.
    gap = [y for y in rows if mb[y, :L[y]].any() and mb[y, R[y]:].any()]
    if not gap:
        return r
    sel = rows[(rows >= gap[0]) & (L[rows] > lw - 60) & (R[rows] < rw + 60) & (rows < bottom)]
    if len(sel) < 50:
        return r
    out = r.copy()

    def smooth(v, inner):
        k = 31
        pad = np.pad(v.astype(np.float32), k // 2, mode='edge')
        win = np.lib.stride_tricks.sliding_window_view(pad, k)
        m = win.max(1) if inner == 'max' else win.min(1)
        pad = np.pad(m, 10, mode='edge')
        return np.convolve(pad, np.ones(21) / 21, mode='valid')

    nl, nr = smooth(L[sel], 'max'), smooth(R[sel], 'min')
    for y, a, b in zip(sel, nl, nr):
        a, b = int(round(a)), int(round(b))
        if a > L[y]:
            out[y, L[y]:a] = 0
        if b < R[y]:
            out[y, b:R[y]] = 0
    return out


def mask_of(t):
    """La silueta de la app, afinada en el borde: la silueta trae fondo del estudio metido en las axilas (triángulo
    gris entre manga y cuerpo) y escalones. En prenda oscura, solo en una franja de ~20 px alrededor del borde, se
    compara cada píxel con el color del fondo cercano y se quita lo que se parece al fondo. En todas se alisa el borde
    (quita escalones e islas). El interior de la camiseta no se toca."""
    if t in _MASKS:
        return _MASKS[t]
    import cv2
    s = Image.open(MOCK + f'mockup-{t}-frente-silueta.png')
    m = np.asarray(s.getchannel('A') if s.mode == 'RGBA' else s.convert('L')).astype(np.float32) / 255
    src = np.asarray(Image.open(MOCK + f'mockup-{t}-frente.jpg').convert('RGB')).astype(np.float32)
    # Fondo cercano: desenfoque del fondo (fuera de la silueta, erosionada para no tomar tela) normalizado por su peso.
    out = (cv2.erode((m < .5).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0).astype(np.float32)
    k = (0, 0)
    w = cv2.GaussianBlur(out, k, 40)
    bg = cv2.GaussianBlur(src * out[..., None], k, 40) / np.maximum(w, 1e-4)[..., None]
    d = np.linalg.norm(src - bg, axis=2)
    conf = np.clip((d - 10) / 22, 0, 1)
    # Franja del borde: entre la silueta dilatada y erosionada 20 px.
    k20 = np.ones((41, 41), np.uint8)
    mb = (m > .5).astype(np.uint8)
    band = (cv2.dilate(mb, k20) - cv2.erode(mb, k20)) > 0
    r = m.copy()
    # Solo en prenda oscura: en la blanca la sombra de la axila tiene el mismo gris del fondo y se abrirían huecos.
    dark = float(np.median((src @ np.float32([.299, .587, .114]))[m > .8])) < 110
    if dark:
        r[band] = m[band] * conf[band]
    # Costados bajo las mangas: la silueta trae escalones en el borde del cuerpo junto a la axila. Se vuelve a trazar
    # cada costado como una línea suave por el lado de adentro (solo recorta, nunca agrega fondo). Sin cierre
    # morfológico: rellenaría la punta de la axila con el gris del fondo.
    r = side_edges(r, CX)
    r8 = (r * 255).astype(np.uint8)
    r8 = cv2.morphologyEx(r8, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    r8 = cv2.medianBlur(r8, 5)
    r = cv2.GaussianBlur(r8.astype(np.float32) / 255, (0, 0), .8)
    _MASKS[t] = r
    return r


def tint(t, hexc):
    src = np.asarray(Image.open(MOCK + f'mockup-{t}-frente.jpg').convert('RGB')).astype(np.float32)
    a = mask_of(t)[..., None]
    lum = src @ np.float32([.299, .587, .114])
    med = max(1, float(np.median(lum[a[..., 0] > .8])))
    s = np.minimum(lum / med, 1.12)[..., None]
    col = np.float32([int(hexc[i:i + 2], 16) for i in (1, 3, 5)])
    out = src * (1 - a) + col * s * a
    p = OUT + f'_base-{t}.jpg'
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(p, quality=97)
    return p


JOBS = [  # salida, camiseta, tinte, ejemplo
    ('prenda-blanca-parche', 'blanca', None, 'dparche.png'),
    ('prenda-negra-hazlo', 'negra', None, 'dhazlo.png'),
    ('prenda-beige-2027', 'blanca', '#D9C7A7', 'd2027-osc.png'),
    ('prenda-blanca-hazlo', 'blanca', None, 'dhazlo-osc.png'),
]
for out, t, hexc, ej in JOBS:
    base = tint(t, hexc) if hexc else MOCK + f'mockup-{t}-frente.jpg'
    tmp = OUT + '_est.jpg'
    subprocess.run([sys.executable, '-I', TOOL, base, EJ + ej, tmp, 'caja', *[str(round(v, 1)) for v in CAJA],
                    '--k', '1', '--pliegues', '2'], check=True)
    rgb = Image.open(tmp).convert('RGB')
    if out == 'prenda-blanca-hazlo':  # detalle del pecho: la tinta sobre el tejido, ampliada
        rgb.crop((698, 553, 1118, 973)).resize((900, 900), Image.LANCZOS).save(OUT + 'detalle-tela.jpg', quality=94)
    a = Image.fromarray((mask_of(t) * 255).astype(np.uint8))
    im = rgb.copy(); im.putalpha(a)
    im = im.crop(a.getbbox())
    im.save(OUT + out + '.png', optimize=True)
    print(out, im.size)
for f in os.listdir(OUT):
    if f.startswith('_'):
        os.remove(OUT + f)
