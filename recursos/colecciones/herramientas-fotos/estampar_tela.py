"""Estampa el arte siguiendo la tela: el arte se ubica en cm sobre el PATRÓN plano de la camiseta y se lleva a la foto
con puntos de la prenda marcados en esa persona (cuello, hombros, axilas, línea central, ruedo).

  python -I estampar_tela.py foto arte salida puntos.json [--zona espalda|frente] [--pliegues 2] [--tinta 0.8]

puntos.json: {"cuello": [x, y], "hombro_i": [x, y], "hombro_d": [...], "axila_i": [...], "axila_d": [...],
              "centro": [...], "ruedo_i": [...], "ruedo_d": [...], "ruedo_c": [...]}
  _i / _d = lado izquierdo / derecho DE LA FOTO. "centro" = columna (espalda) o esternón (frente) a la altura de las
  axilas. Puntos opcionales: los que falten no se usan (mínimo cuello, dos hombros y dos axilas).

Por qué así: si un brazo se levanta, ese hombro, esa axila y ese lado del ruedo suben en la foto; si el torso gira, un
lado se acorta. Como el arte va pegado al patrón, se estira, se inclina y se acorta con la tela, y su tamaño sale de la
camiseta real (no de una caja a ojo). La correspondencia patrón -> foto es un thin-plate spline por esos puntos; luego
se aplican el relieve de los pliegues, la luz de la tela, el grano y el ruido, igual que estampar.py.

Patrón (cm vistos sobre el cuerpo): x horizontal con 0 en el centro; y hacia abajo desde el cuello
(0, 0). En la foto, x del patrón crece hacia la derecha de la foto (si es la espalda, es la derecha de la
persona; si es el frente, su izquierda).
  Medidas y ubicaciones: ver PATRON y CAJA (calibradas con las fotos aprobadas de CONSTRUCTED SPIRITS).
"""
import argparse
import json

import cv2
import numpy as np
from PIL import Image

# Patrón calibrado con las fotos APROBADAS de CONSTRUCTED SPIRITS (no con la tabla de medidas): en el cuerpo se ven
# ~40 cm de axila a axila, el cuello es el origen (0, 0) y y crece hacia abajo. Los puntos son los que se marcan en la
# foto: hombro = donde la silueta del hombro pasa a la manga; axila = esquina de la axila en la silueta.
PATRON = {
    'espalda': {'cuello': (0, 0), 'hombro_i': (-20, 9), 'hombro_d': (20, 9), 'axila_i': (-20, 31),
                'axila_d': (20, 31), 'centro': (0, 31), 'ruedo_i': (-21, 68), 'ruedo_d': (21, 68), 'ruedo_c': (0, 68)},
    'frente': {'cuello': (0, 0), 'hombro_i': (-21, 3), 'hombro_d': (21, 3), 'axila_i': (-20, 25),
               'axila_d': (20, 25), 'centro': (0, 25), 'ruedo_i': (-21, 67.5), 'ruedo_d': (21, 67.5), 'ruedo_c': (0, 67.5)},
}
# espalda 30x38 arriba a 11 cm del cuello; escudo 9x9 con el centro a 11,3 cm del centro y arriba a 11,3 cm del cuello
CAJA = {'espalda': (-15, 11, 30, 38), 'frente': (11.3 - 4.5, 11.3, 9, 9)}  # x0, y0, ancho, alto (cm)
# OVERSIZE (colección 03): cm VISIBLES sobre el cuerpo, medidos en las fotos de Joel y Keila (como el de la básica se
# midió en las de CS), con el largo real de la prenda: 71,5 cm del cuello al ruedo atrás y 64 adelante. Puesta, la
# oversize se ve de unos 38-40 cm de ancho (no los 61 de la prenda plana: la tela da la vuelta al cuerpo).
# Puntos: cuello = centro del borde del cuello; hombro = donde la silueta del hombro caído pasa a la manga; axila = en
# la oversize la axila queda tapada por la manga: se marca el borde del cuerpo justo bajo el ruedo de la manga.
# La caja la da --caja con la medida real del arte (colecciones_tela.py).
PATRON_OVERSIZE = {
    'espalda': {'cuello': (0, 0), 'hombro_i': (-21, 8), 'hombro_d': (21, 8), 'axila_i': (-18.5, 39),
                'axila_d': (18.5, 39), 'centro': (0, 39), 'ruedo_i': (-19, 70.7), 'ruedo_d': (19, 70.7), 'ruedo_c': (0, 71.5),
             'lado_i': (-18.75, 54.85), 'lado_d': (18.75, 54.85)},
    'frente': {'cuello': (0, 0), 'hombro_i': (-21, 5), 'hombro_d': (21, 5), 'axila_i': (-18.5, 35),
               'axila_d': (18.5, 35), 'centro': (0, 35), 'ruedo_i': (-19.5, 63.2), 'ruedo_d': (19.5, 63.2), 'ruedo_c': (0, 64),
            'lado_i': (-19, 49.1), 'lado_d': (19, 49.1)},
}


def tps_fit(src, dst, suave=0.0, exactos=()):
    """exactos: índices de puntos por los que el ajuste pasa SIN suavizar (el cuello: la línea central de la prenda
    tiene que salir del centro del cuello aunque el torso esté girado)."""
    n = len(src)
    d = np.linalg.norm(src[:, None] - src[None], axis=2)
    K = np.where(d > 0, d ** 2 * np.log(d + 1e-12), 0)
    P = np.hstack([np.ones((n, 1)), src])
    reg = np.full(n, 1e-6 + suave * np.abs(K).mean())
    reg[list(exactos)] = 1e-6
    A = np.zeros((n + 3, n + 3)); A[:n, :n] = K + np.diag(reg); A[:n, n:] = P; A[n:, :n] = P.T
    b = np.zeros((n + 3, 2)); b[:n] = dst
    return src, np.linalg.solve(A, b)


def tps_eval(model, pts):
    src, w = model
    d = np.linalg.norm(pts[:, None] - src[None], axis=2)
    U = np.where(d > 0, d ** 2 * np.log(d + 1e-12), 0)
    return U @ w[:-3] + w[-3] + pts @ w[-2:]


ap = argparse.ArgumentParser()
ap.add_argument('foto'); ap.add_argument('arte'); ap.add_argument('salida'); ap.add_argument('puntos')
ap.add_argument('--zona', choices=['espalda', 'frente'], default='espalda')
ap.add_argument('--pliegues', type=float, default=2.0)
ap.add_argument('--tinta', type=float, default=0.8)
ap.add_argument('--nitidez', type=float, default=0.6)
ap.add_argument('--volumen', default='', help='busto u otro volumen bajo el arte: "cx,cy,rx,rarriba,rabajo,fuerza" en cm del patrón. '
                'La tela sobre un volumen se ve más grande al centro y se acorta y curva hacia los bordes; abajo, donde la tela '
                'se recoge, se acorta más (rabajo menor). Ej. pecho izquierdo de mujer: "9.5,26,8,8,6,0.22"')
ap.add_argument('--busto', default='', help='profundidad de la tela sobre el pecho: "sep,cy,rx,arriba,caida,alto" en cm del patrón. '
                'Dos volúmenes (pezón a ±sep del centro, a cy bajo el cuello) de "alto" cm hacia la cámara; arriba suben '
                'suave en "arriba" cm; abajo la tela no se mete bajo el busto: cae recta "caida" cm hasta el cuerpo; entre los '
                'dos la tela queda tensa como un puente. El arte se mide SOBRE la tela, así que donde la tela se inclina se ve '
                'más corto, en el frente del volumen se ve entero y lo que sobresale se corre con el giro del torso. '
                'Ej. mujer "9,19,8,11,12,4.5"; hombre "9,15,9,9,8,1"')
ap.add_argument('--giro', default='auto', help='giro del torso en grados (+ = el lado derecho de la foto se aleja). "auto": '
                'se mide con el cuello contra el centro de la silueta (axilas y ruedo). El torso es un cilindro: el lado que se '
                'aleja se ve más angosto y el arte se acorta ahí; el que mira a la cámara se ensancha.')
ap.add_argument('--ajuste', default='0,0,1', help='"dx,dy,escala": mueve el arte dx/dy cm sobre la tela (x hacia la derecha de '
                'la foto, y hacia abajo) y lo agranda o achica desde la ubicación calibrada. Lo pone el editor manual.')
ap.add_argument('--capa', default='', help='archivo .png donde se escribe solo el arte ya estampado (RGBA, recortado a su zona; editor)')
ap.add_argument('--contorno', default='', help='archivo .json donde se escribe el borde del arte en la foto y los px por cm (editor)')
ap.add_argument('--prenda', choices=['basica', 'oversize'], default='basica', help='patrón de la camiseta (ver PATRON_OVERSIZE)')
ap.add_argument('--caja', default='', help='"x0,y0,ancho,alto" en cm del patrón; si falta, la CAJA calibrada de la básica')
ap.add_argument('--tela', default='', help='máscara png de la camiseta (detectar_camiseta.py): el arte solo se pinta sobre la tela; brazos, manos, pelo u otra persona por delante lo tapan')
ap.add_argument('--suave', type=float, default=0.15, help='0 = pasa exacto por los puntos; más alto = tela más tensa, menos dobleces')
a = ap.parse_args()

img = cv2.imread(a.foto)
H, W = img.shape[:2]
base = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)

pts = json.load(open(a.puntos, encoding='utf-8'))
TELA = pts.pop('tela', '')     # máscara de detectar_camiseta.py guardada con los puntos
if TELA and not a.tela:
    a.tela = TELA
TAPA = pts.pop('tapa', None)  # polígonos (px de la foto) de lo que va DELANTE de la camiseta: brazo, mano, pelo
pat = dict((PATRON_OVERSIZE if a.prenda == 'oversize' else PATRON)[a.zona])
MEDIO = 19.5 if a.prenda == 'oversize' else 20.0  # medio ancho del torso en cm (básica: ~40 cm visibles de axila a axila)

# giro del torso: el cuello va sobre la columna o el esternón; si no está en el medio de la silueta, el torso giró
pares = [(pts[i], pts[d]) for i, d in (('axila_i', 'axila_d'), ('ruedo_i', 'ruedo_d'), ('hombro_i', 'hombro_d')) if i in pts and d in pts]
if 'giro' in pts:                      # medido a mano en esa foto (p. ej. un brazo levantado estira la silueta)
    giro = np.radians(float(pts.pop('giro')))
elif a.giro == 'auto':
    sen = np.mean([(pts['cuello'][0] - (pi[0] + pd[0]) / 2) / max((pd[0] - pi[0]) / 2, 1) for pi, pd in pares[:2]])
    giro = float(np.arcsin(np.clip(sen, -0.6, 0.6)))           # tope ~37°
else:
    giro = np.radians(float(a.giro))


def a_proyectado(x):
    """cm sobre la tela (de frente) -> cm proyectados en la foto con el torso girado (cilindro)."""
    return MEDIO * np.sin(np.arcsin(np.clip(x / MEDIO, -1, 1)) + giro)


def a_tela(xp):
    return MEDIO * np.sin(np.arcsin(np.clip(xp / MEDIO, -1, 1)) - giro)


# ---- profundidad de la tela (busto): z(x, y) en cm hacia la cámara sobre una malla del patrón ----
GX = np.arange(-27, 27.01, 0.2); GY = np.arange(-6, 76.01, 0.2)
if a.busto:
    sep, bcy, brx, barr, bcai, balto = map(float, a.busto.split(','))
    X, Y = np.meshgrid(GX, GY)
    d = (bcy - Y) / barr
    pv = np.where(Y <= bcy, np.clip(1 - d ** 2, 0, 1) ** 2, np.clip(1 - (Y - bcy) / bcai, 0, 1))   # arriba curva, abajo cae recta
    dx = (np.abs(X) - sep) / brx
    ph = np.where(np.abs(X) >= sep, np.clip(1 - dx ** 2, 0, 1) ** 2, 1 - 0.1 * (1 - np.abs(X) / sep) ** 2)  # puente al centro
    Z = cv2.GaussianBlur((balto * pv * ph).astype(np.float32), (0, 0), 5).astype(np.float64)       # tela: sin quiebres (σ 1 cm)
    zy, zx = np.gradient(Z, 0.2)
    ZX, ZY = zx, zy
    U = np.cumsum(np.sqrt(1 + zx ** 2), axis=1) * 0.2; U -= U[:, [np.argmin(np.abs(GX))]]          # largo sobre la tela
    V = np.cumsum(np.sqrt(1 + zy ** 2), axis=0) * 0.2; i0 = np.argmin(np.abs(GY - 11))   # anclado arriba del pecho:
    V -= V[[i0], :]; V += GY[i0]                                                            # la ubicación calibrada no se corre


def _bil(M, x, y):
    fx = np.clip((x - GX[0]) / 0.2, 0, len(GX) - 1.001); fy = np.clip((y - GY[0]) / 0.2, 0, len(GY) - 1.001)
    i, j = fy.astype(int), fx.astype(int); ty, tx = fy - i, fx - j
    return (M[i, j] * (1 - tx) + M[i, j + 1] * tx) * (1 - ty) + (M[i + 1, j] * (1 - tx) + M[i + 1, j + 1] * tx) * ty


def foto_a_tela(p):
    """cm proyectados en la foto (patrón visto) -> cm sobre la tela, con el giro del cilindro y la profundidad del busto."""
    x, y = p[:, 0].copy(), p[:, 1].copy()
    if not a.busto:
        return np.column_stack([a_tela(x), y])
    xf = a_tela(x)
    for _ in range(2):                                   # lo que sobresale se corre con el giro
        xf = a_tela(x - _bil(Z, xf, y) * np.sin(giro))
    global LUZ
    nx, ny = -_bil(ZX, xf, y), -_bil(ZY, xf, y)
    LUZ = (nx * 0 + ny * -0.45 + 1) / np.sqrt(nx ** 2 + ny ** 2 + 1) / np.sqrt(0.45 ** 2 + 1)   # luz de arriba y de frente
    return np.column_stack([_bil(U, xf, y), _bil(V, xf, y)])


LUZ = None


def tela_a_foto(p):
    u, v = p[:, 0].copy(), p[:, 1].copy()
    if not a.busto:
        return np.column_stack([a_proyectado(u), v])
    x, y = u.copy(), v.copy()
    for _ in range(4):                                   # inversa de (U, V) por punto fijo
        x = x + (u - _bil(U, x, y)); y = y + (v - _bil(V, x, y))
    return np.column_stack([a_proyectado(x) + _bil(Z, x, y) * np.sin(giro), y])


# los puntos de la silueta (hombros, axilas, ruedo a los lados) son siempre el borde; la línea central (cuello,
# columna/esternón) se corre con el giro: se usa solo el cuello, y el resto lo da el cilindro
for k in ('centro', 'ruedo_c'):
    pts.pop(k, None)
pat['cuello'] = (MEDIO * np.sin(giro), pat['cuello'][1])
claves = [k for k in pat if k in pts]
src_img = np.float64([pts[k] for k in claves])
src_pat = np.float64([pat[k] for k in claves])
ex = [claves.index('cuello')] if 'cuello' in claves else []
img2pat = tps_fit(src_img, src_pat, a.suave, ex)
pat2img = tps_fit(src_pat, src_img, a.suave, ex)

art = Image.open(a.arte).convert('RGBA')
art = art.crop(art.getchannel('A').getbbox())
art = np.asarray(art).astype(np.float32) / 255.0
ah, aw = art.shape[:2]
bx, by, bw, bh = map(float, a.caja.split(',')) if a.caja else CAJA[a.zona]
s = min(bw / aw, bh / ah)                     # cm por px del arte
tw, th = aw * s, ah * s
x0, y0 = bx + (bw - tw) / 2, by               # arriba y centrado en la caja
adx, ady, aesc = map(float, a.ajuste.split(','))
if aesc != 1:                                  # escala desde el centro de arriba del arte
    s *= aesc; x0 += tw * (1 - aesc) / 2; tw, th = aw * s, ah * s
x0, y0 = x0 + adx, y0 + ady

# zona de la foto que cubre el arte
borde = np.float64([[x0 + tw * u, y0 + th * v] for u in np.linspace(0, 1, 9) for v in np.linspace(0, 1, 9)])
bi = tps_eval(pat2img, tela_a_foto(borde))
X0, Y0 = np.floor(bi.min(0)).astype(int) - 6
X1, Y1 = np.ceil(bi.max(0)).astype(int) + 6
X0, Y0, X1, Y1 = max(X0, 0), max(Y0, 0), min(X1, W), min(Y1, H)

# mapa inverso: cada píxel de la foto -> cm del patrón -> píxel del arte (en una malla gruesa y luego interpolada)
paso = 4
gx, gy = np.meshgrid(np.arange(X0, X1 + paso, paso), np.arange(Y0, Y1 + paso, paso))
pp = foto_a_tela(tps_eval(img2pat, np.column_stack([gx.ravel(), gy.ravel()]).astype(np.float64)))
if a.volumen:
    vcx, vcy, vrx, vra, vrb, vf = map(float, a.volumen.split(','))
    dx, dy = pp[:, 0] - vcx, pp[:, 1] - vcy
    rr = np.sqrt((dx / vrx) ** 2 + (dy / np.where(dy < 0, vra, vrb)) ** 2)
    f = np.where(rr < 1, 1 - vf * (1 - np.minimum(rr, 1) ** 2) ** 2, 1.0)
    pp = np.column_stack([vcx + dx * f, vcy + dy * f])
u = ((pp[:, 0] - x0) / s).reshape(gx.shape).astype(np.float32)
v = ((pp[:, 1] - y0) / s).reshape(gx.shape).astype(np.float32)
fw, fh = X1 - X0, Y1 - Y0
u = cv2.resize(u, (gx.shape[1] * paso, gx.shape[0] * paso), interpolation=cv2.INTER_LINEAR)[:fh, :fw]
v = cv2.resize(v, (gx.shape[1] * paso, gx.shape[0] * paso), interpolation=cv2.INTER_LINEAR)[:fh, :fw]

# relieve de la tela: los pliegues se leen de la luz de la foto (la tela que mira a la luz es más clara). Dos escalas:
# pliegues grandes (σ 6 px) y arrugas finas (σ 2 px). En el valle de un pliegue la tela se esconde: el muestreo salta
# y el arte se comprime; en la cresta se abre. --pliegues = mm de tela que se corre el arte en un pliegue fuerte.
pxcm = max(float(np.ptp(bi[:, 0])), 1) / tw            # px de la foto por cm de tela en esta zona
escala = aw / max(float(np.ptp(bi[:, 0])), 1)          # px del arte por px de la foto
ancho = 0.1 * pxcm * a.pliegues * escala              # 1 de --pliegues = 1 mm de tela por cada pliegue fuerte
u = u.copy(); v = v.copy()
# las arrugas finas pesan menos en un arte chico (escudo): no deben deformar letras de 1 cm
for sig_a, sig_b, peso in ((6, 30, 1.0), (2, 6, 0.3 * min(1.0, tw / 25))):
    rel = (cv2.GaussianBlur(gray, (0, 0), sig_a) - cv2.GaussianBlur(gray, (0, 0), sig_b))[Y0:Y1, X0:X1]
    sx = cv2.Sobel(rel, cv2.CV_32F, 1, 0, ksize=5); sy = cv2.Sobel(rel, cv2.CV_32F, 0, 1, ksize=5)
    mag = np.percentile(np.hypot(sx, sy), 98) or 1
    u = u + np.clip(sx / mag, -1.5, 1.5) * ancho * peso
    v = v + np.clip(sy / mag, -1.5, 1.5) * ancho * peso

pm = art.copy(); pm[..., :3] *= pm[..., 3:4]
# reducir el arte antes de muestrear para no dejar aliasing (el arte es mucho más grande que la zona)
red = max(1, int(escala / 1.5))
if red > 1:
    pm = cv2.resize(pm, (aw // red, ah // red), interpolation=cv2.INTER_AREA)
    u, v = u / red, v / red
war = cv2.remap(pm, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
war = cv2.GaussianBlur(war, (0, 0), a.nitidez)

alpha = np.clip(war[..., 3:4], 0, 1)
rgb = np.where(alpha > 1e-4, war[..., :3] / np.maximum(alpha, 1e-4), 0)
zona = base[Y0:Y1, X0:X1]
g = gray[Y0:Y1, X0:X1]
mask = alpha[..., 0] > 0.05
lum = cv2.GaussianBlur(gray, (0, 0), 3)[Y0:Y1, X0:X1]
ref = float(np.median(lum[mask])) if mask.any() else 1.0
shade = np.clip(lum / max(ref, 1e-3), 0.5, 1.4)
shade = 1 + (shade - 1) * 0.85
# arrugas finas: la luz de la tela en relación con su entorno (sirve igual en tela negra que en blanca)
fino = (cv2.GaussianBlur(gray, (0, 0), 1.2) + 4) / (cv2.GaussianBlur(gray, (0, 0), 8) + 4)
shade = shade * np.clip(1 + (fino[Y0:Y1, X0:X1] - 1) * 0.9, 0.75, 1.25)
if LUZ is not None:   # la tela que mira hacia arriba recibe más luz; la que cae bajo el busto queda en sombra
    luz = LUZ.reshape(gx.shape).astype(np.float32)
    luz = cv2.resize(luz, (gx.shape[1] * paso, gx.shape[0] * paso), interpolation=cv2.INTER_LINEAR)[:fh, :fw]
    shade = shade * np.clip(1 + (luz - 1 / np.sqrt(1 + 0.45 ** 2)) * 1.1, 0.72, 1.18)
grain = (cv2.GaussianBlur(gray, (0, 0), 0.6) - cv2.GaussianBlur(gray, (0, 0), 3))[Y0:Y1, X0:X1] / 255.0
luma = rgb @ np.float32([0.299, 0.587, 0.114])
rgb = rgb * 0.92 + luma[..., None] * 0.08
rgb = np.clip(rgb * shade[..., None] * a.tinta + grain[..., None] * 1.6, 0, 1)
rng = np.random.default_rng(7)
rgb = np.clip(rgb + rng.normal(0, 0.012, rgb.shape[:2])[..., None], 0, 1)
alpha = alpha * 0.95
if a.tela:
    tm = (cv2.imread(a.tela, cv2.IMREAD_GRAYSCALE) > 127).astype(np.uint8)
    if tm.shape != gray.shape:
        tm = cv2.resize(tm, (gray.shape[1], gray.shape[0]), interpolation=cv2.INTER_NEAREST)
    tm = cv2.GaussianBlur(cv2.erode(tm, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
    antes = float(alpha.sum())
    alpha = alpha * tm[Y0:Y1, X0:X1, None]
    print(f'visible {alpha.sum() / max(antes, 1e-6):.3f}')   # cuánto del arte queda sobre tela (colecciones_tela.py lo usa)
if TAPA:   # dentro de cada polígono, lo que no es tela oscura (piel, pelo con luz) tapa el arte
    tp = np.zeros(gray.shape, np.uint8)
    for poly in TAPA:
        cv2.fillPoly(tp, [np.int32(poly)], 1)
    r_b = base[..., 0] - base[..., 2]
    piel = ((gray > 42) | (r_b > 0.04)).astype(np.float32) * tp
    piel = cv2.morphologyEx(piel, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    piel = cv2.GaussianBlur(piel, (0, 0), 1.5)
    alpha = alpha * (1 - piel[Y0:Y1, X0:X1, None])
base[Y0:Y1, X0:X1] = rgb * alpha + zona * (1 - alpha)
if a.capa:
    Image.fromarray((np.dstack([rgb, alpha]) * 255).astype(np.uint8), 'RGBA').save(a.capa)
Image.fromarray((base * 255).astype(np.uint8)).save(a.salida, quality=93)
esq = np.float64([[x0, y0], [x0 + tw, y0], [x0 + tw, y0 + th], [x0, y0 + th]])
esq = tps_eval(pat2img, tela_a_foto(esq))
if a.contorno:
    per = [[x0 + tw * t, y0] for t in np.linspace(0, 1, 12)] + [[x0 + tw, y0 + th * t] for t in np.linspace(0, 1, 12)] + \
          [[x0 + tw * t, y0 + th] for t in np.linspace(1, 0, 12)] + [[x0, y0 + th * t] for t in np.linspace(1, 0, 12)]
    per = tps_eval(pat2img, tela_a_foto(np.float64(per)))
    c = np.float64([[x0 + tw / 2, y0 + th / 2], [x0 + tw / 2 + 1, y0 + th / 2]]); ci = tps_eval(pat2img, tela_a_foto(c))
    json.dump({'borde': per.round(1).tolist(), 'px_cm': float(np.hypot(*(ci[1] - ci[0]))), 'giro': round(float(np.degrees(giro)), 1),
               'cm': [round(tw, 1), round(th, 1)], 'capa': [int(X0), int(Y0), int(X1 - X0), int(Y1 - Y0)]}, open(a.contorno, 'w', encoding='utf-8'))
print('listo', a.salida, 'esquinas', esq.round().astype(int).tolist(), f'arte {tw:.1f}x{th:.1f} cm', f'giro {np.degrees(giro):.0f}°')
