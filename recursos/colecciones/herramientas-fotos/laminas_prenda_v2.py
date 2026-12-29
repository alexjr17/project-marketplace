"""Lámina «Prenda · sin persona» v2 (4:5, 2160×2700) de CONSTRUCTED SPIRITS, sin créditos.

  python -I laminas_prenda_v2.py [NN ...]      (sin números: los 12)

No sustituye a laminas_prenda.py (v1, que sigue ahí). Sale en constructed-spirits/laminas-prenda-v2/.

Técnica (la misma de v1): Mateo de pie en la pose A, estampado aquí mismo desde el arte APROBADO de la BD
(frontImage/backImage) con la ubicación aprobada (ubicaciones.json); el escudo se estampa en alta sobre tela negra
real de la sesión.

Composición (propia de CS, como la órbita es de NO GRAVITY): la colección son doce estatuas de MÁRMOL, así que lo
que une las tres tomas es una VETA DE MÁRMOL, la misma del bloque de yeso del set: una veta grafito fina, con
quiebres y ramas que se afinan, que cruza la lámina por detrás de las tomas (nunca encima del arte). Donde toca el
escudo, la veta se enciende en lima: la chispa de la colección. El escudo va en un círculo de tela con el halo de
semitono cobalto detrás, el mismo halo de las estatuas. Fondo: el papel gris piedra del set de la colección.
La veta y el halo son idénticos en las 12 láminas (semilla fija); solo cambian las fotos y el escudo.
Sin título grande ni frase: solo rótulos pequeños de ficha, la colección arriba y abajo y TOCLEX · HAZLO TUYO.
"""
import math
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import lote_pareja as L  # noqa: E402

OUT = L.COL / 'laminas-prenda-v2'
TMP = TOOL / '_tmp_laminas_v2'
SET = L.RAIZ / 'api/public/uploads/designs/constructed-spirits-collection-01-escenario-1798155117.jpg'

W, H = 2160, 2700
GRAFITO, COBALTO, LIMA = (30, 30, 30), (58, 98, 240), (172, 207, 77)
VETA, NOTA = (78, 73, 69), (92, 86, 80)

# Recortes de la foto 2K de Mateo (pose A), medidos con sus puntos (cuello, axilas, ruedo):
#   (centro x, borde de arriba, ancho); el alto sale de la proporción del panel
RECORTE_ESPALDA = (608, 524, 664)      # del cuello al ruedo, sin la mano de Valentina
RECORTE_FRENTE = (626, 490, 500)

# Geometría de la lámina (centro x, centro y, ancho, alto, giro°)
ESP = (800, 1290, 1420, 1846, -1.4)
FRE = (1795, 660, 540, 650, 3.0)
ESC = (1752, 1680, 720)                # centro x, centro y, diámetro del escudo


def bah(sz, var='Bold'):
    f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', sz)
    f.set_variation_by_name(var)
    return f


# ---------------------------------------------------------------- tomas (técnica de v1)

def tomas(n):
    TMP.mkdir(exist_ok=True)
    L.TMP = TMP
    frente, espalda = (L.RAIZ / 'api/public' / x.lstrip('/') for x in L.arte_bd(n))
    datos = L.cargar()
    f_out, e_out = TMP / f'frente-{n}.jpg', TMP / f'espalda-{n}.jpg'
    L.estampar_ubic(L.POSES / 'frente-a-2k.jpg', frente, f_out, L.ubic(datos, n, 'frente-a', 'm'), 0.55, ('--pliegues', 1.2))
    L.estampar_ubic(L.POSES / 'espalda-a-2k.jpg', espalda, e_out, L.ubic(datos, n, 'espalda-a', 'm'), 0.6, ('--tinta', 0.78))
    return Image.open(f_out).convert('RGB'), Image.open(e_out).convert('RGB'), frente


def recorte(foto, cx, top, ancho, w, h):
    alto = ancho * h / w
    return foto.crop((int(cx - ancho / 2), int(top), int(cx + ancho / 2), int(top + alto))).resize((w, h), Image.LANCZOS)


def escudo(frente, n, d):
    """El escudo estampado en alta sobre tela negra real (la espalda lisa de Mateo, pose C), en un cuadro d×d."""
    base = Image.open(L.POSES / 'espalda-c-2k.jpg').convert('RGB').crop((520, 1010, 740, 1190))
    t = base.resize((d * 2, d * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(t).astype(np.float32) + np.random.default_rng(7).normal(0, 2.2, (t.height, t.width, 1))
    tela, out = TMP / 'tela.jpg', TMP / f'escudo-{n}.jpg'
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(tela, quality=95)
    art = Image.open(frente)
    art = art.crop(art.getchannel('A').getbbox())
    # que quepa en el círculo con margen: la diagonal del arte ≤ 0,8 del diámetro
    k = 0.80 * 2 * d / math.hypot(art.width, art.height)
    cw, ch = art.width * k, art.height * k
    subprocess.run([sys.executable, '-I', str(TOOL / 'estampar.py'), str(tela), str(frente), str(out), 'caja',
                    str(d), str(int(d - ch / 2)), str(int(cw)), str(int(ch)), '--k', '1', '--nitidez', '0.8',
                    '--pliegues', '0.6'], check=True, stdout=subprocess.DEVNULL)
    return Image.open(out).convert('RGB').resize((d, d), Image.LANCZOS)


# ---------------------------------------------------------------- set, sombras y paneles

def fondo():
    """El papel gris piedra del set de la colección (sin los bloques), llevado a 4:5."""
    im = Image.open(SET).convert('RGB')
    x0, w = 560, 840          # solo la pared: sin piso, huellas ni bloques
    im = im.crop((x0, 0, x0 + w, int(w * H / W))).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.5))
    a = np.asarray(im).astype(np.float32) * 0.95 + np.random.default_rng(1).normal(0, 1.4, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def pegar(lienzo, img, cx, cy, ang, mascara=None, sombra=1.0):
    """Pega img centrada y girada, con la sombra blanda de la luz de escultura (arriba a la izquierda)."""
    rgba = img.convert('RGBA')
    if mascara is not None:
        rgba.putalpha(mascara)
    pad = 6
    b = Image.new('RGBA', (rgba.width + 2 * pad, rgba.height + 2 * pad), (0, 0, 0, 0))
    b.paste(rgba, (pad, pad))
    rot = b.rotate(ang, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - rot.width / 2), int(cy - rot.height / 2)
    a = rot.getchannel('A')
    for off, blur, k in ((10, 10, 0.35), (34, 40, 0.42)):     # sombra de contacto + sombra larga
        s = Image.new('L', lienzo.size, 0)
        s.paste(a.point(lambda v: int(v * k * sombra)), (x + off // 2, y + off))
        lienzo.paste(Image.new('RGB', lienzo.size, (58, 52, 47)), (0, 0), s.filter(ImageFilter.GaussianBlur(blur)))
    lienzo.paste(rot, (x, y), rot)
    return x, y, x + rot.width, y + rot.height


def circulo(d):
    k = 4
    m = Image.new('L', (d * k, d * k), 0)
    ImageDraw.Draw(m).ellipse([0, 0, d * k - 1, d * k - 1], fill=255)
    return m.resize((d, d), Image.LANCZOS)


# ---------------------------------------------------------------- la veta de mármol

SS = 2   # supermuestreo de la veta


class Veta:
    """Veta de mármol: un tallo que sigue unos puntos guía con quiebres cortos (como la veta del bloque del set),
    de ancho variable que se afina en las puntas, con ramas finas que salen en ángulo agudo y se pierden."""

    def __init__(self, semilla=11):
        self.rng = np.random.default_rng(semilla)
        self.mask = Image.new('L', (W * SS, H * SS), 0)
        self.lima = Image.new('L', (W * SS, H * SS), 0)
        self.d = ImageDraw.Draw(self.mask)
        self.dl = ImageDraw.Draw(self.lima)

    @staticmethod
    def spline(pts, paso=2.0):
        """Catmull-Rom por los puntos guía, remuestreada cada `paso` px."""
        p = [pts[0]] + list(pts) + [pts[-1]]
        out = []
        for i in range(1, len(p) - 2):
            p0, p1, p2, p3 = (np.array(q, float) for q in p[i - 1:i + 3])
            n = max(2, int(np.linalg.norm(p2 - p1) / paso))
            for t in np.linspace(0, 1, n, endpoint=False):
                t2, t3 = t * t, t * t * t
                out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
        out.append(np.array(pts[-1], float))
        return np.array(out)

    def quiebres(self, c, amp):
        """Desplazamiento perpendicular: ondas largas + quiebres cortos en zigzag (la veta no es una curva suave)."""
        seg = np.diff(c, axis=0)
        s = np.concatenate([[0], np.cumsum(np.hypot(seg[:, 0], seg[:, 1]))])
        tg = np.gradient(c, axis=0)
        tg /= np.maximum(np.hypot(tg[:, 0], tg[:, 1]), 1e-6)[:, None]
        nr = np.stack([-tg[:, 1], tg[:, 0]], 1)
        off = np.zeros(len(c))
        for f, a in ((1 / 520, 1.0), (1 / 210, 0.42)):
            off += a * np.sin(s * f * 2 * math.pi + self.rng.uniform(0, 6.3))
        # quiebres: pocos y secos, lineales entre nudos separados (la veta cambia de rumbo, no tiembla)
        nudos = np.cumsum(np.r_[0, self.rng.uniform(70, 170, int(s[-1] / 70) + 2)])
        off += np.interp(s, nudos, self.rng.normal(0, 0.45, len(nudos)))
        return c + nr * (off * amp)[:, None], s, tg

    def trazo(self, puntos, ancho, amp=9.0, ramas=0, lima_desde=None, dibujo=None):
        c, s, tg = self.quiebres(self.spline(puntos), amp)
        largo = s[-1]
        u = s / largo
        punta = np.clip(np.minimum(u / 0.12, (1 - u) / 0.12), 0, 1) ** 0.8
        mod = 0.62 + 0.38 * np.sin(s / 230 + self.rng.uniform(0, 6.3)) * np.sin(s / 97 + self.rng.uniform(0, 6.3))
        r = np.maximum(ancho / 2 * punta * mod, 0.55)
        d = dibujo or self.d
        for i in range(len(c) - 1):   # segmentos continuos con uniones redondas: sin puntos sueltos en lo fino
            dd = self.dl if (lima_desde is not None and u[i] >= lima_desde) else d
            (x0, y0), (x1, y1), R = c[i] * SS, c[i + 1] * SS, r[i] * SS
            dd.line([(x0, y0), (x1, y1)], fill=255, width=max(1, int(round(2 * R))))
            if R > 1.5:
                dd.ellipse([x0 - R, y0 - R, x0 + R, y0 + R], fill=255)
        for _ in range(ramas):
            i = int(self.rng.uniform(0.12, 0.85) * len(c))
            lado = self.rng.choice([-1, 1])
            ang = math.atan2(tg[i, 1], tg[i, 0]) + lado * math.radians(self.rng.uniform(16, 38))
            lg = self.rng.uniform(140, 420)
            p0 = c[i]
            pm = p0 + lg * 0.5 * np.array([math.cos(ang), math.sin(ang)])
            ang2 = ang + lado * math.radians(self.rng.uniform(-14, 10))
            p1 = pm + lg * 0.5 * np.array([math.cos(ang2), math.sin(ang2)])
            self.trazo([tuple(p0), tuple(pm), tuple(p1)], max(r[i] * 2 * 0.45, 1.6), amp=4.0)
        return c

    def pintar(self, lienzo):
        m = self.mask.resize((W, H), Image.LANCZOS)
        nube = m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(min(255, v * 3.0) * 0.20))
        lienzo.paste(Image.new('RGB', lienzo.size, VETA), (0, 0), nube)          # el velo gris que tiene la veta en la piedra
        lienzo.paste(Image.new('RGB', lienzo.size, VETA), (0, 0), m)
        lienzo.paste(Image.new('RGB', lienzo.size, LIMA), (0, 0), self.lima.resize((W, H), Image.LANCZOS))


def veta_cs():
    """La misma veta en las 12 (semilla fija). Entra por arriba a la izquierda, cruza detrás de la espalda, sale por
    el hueco entre la espalda y el frente, baja por la columna derecha hasta el escudo (donde se enciende en lima) y
    una rama baja por la izquierda hasta el rótulo de la espalda."""
    v = Veta(11)
    ecx, ecy, ed = ESC
    # tallo: entra por arriba a la izquierda, pasa por detrás de la espalda y sale bajo el frente
    v.trazo([(-60, 180), (260, 250), (520, 330), (900, 520), (1300, 760), (1480, 960), (1560, 1080)], 7.5, amp=9, ramas=4)
    # capilar que acompaña al tallo un tramo (se abre y se vuelve a juntar, como en el Carrara)
    v.trazo([(300, 262), (560, 300), (820, 420), (1040, 600)], 2.6, amp=5)
    # se enciende en lima justo antes de tocar el escudo (la chispa)
    v.trazo([(1540, 1050), (1580, 1150), (ecx - ed * 0.33, ecy - ed * 0.43)], 15.0, amp=2.5, dibujo=v.dl)
    # sale del escudo por abajo, entre su rótulo y la marca
    v.trazo([(ecx - ed * 0.28, ecy + ed * 0.40), (1560, 2180), (1820, 2300), (2240, 2360)], 6.0, amp=8, ramas=2)
    # rama izquierda: baja por el margen y se mete detrás de la espalda (no llega a su rótulo)
    v.trazo([(-40, 1000), (40, 1250), (30, 1560), (80, 1800), (260, 1990)], 5.0, amp=6, ramas=2)
    return v


def halo(lienzo, cx, cy, r_in, r_out, dx=-60, dy=-70, paso=17):
    """Halo de semitono cobalto detrás del escudo: puntos sólidos que se achican hacia afuera (trama, no
    transparencia), descentrado hacia la luz como el halo de las estatuas."""
    k = 3
    m = Image.new('L', (int(2 * r_out * k) + 4, int(2 * r_out * k) + 4), 0)
    d = ImageDraw.Draw(m)
    a = math.radians(22)
    n = int(r_out / paso) + 2
    o = m.width / 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = (i * math.cos(a) - j * math.sin(a)) * paso
            y = (i * math.sin(a) + j * math.cos(a)) * paso
            dist = math.hypot(x, y)
            if dist > r_out:
                continue
            t = 1 - max(0.0, dist - r_in) / (r_out - r_in)
            rr = paso * 0.46 * t ** 0.9
            if rr < 1.3:
                continue
            d.ellipse([(o + x * k) - rr * k, (o + y * k) - rr * k, (o + x * k) + rr * k, (o + y * k) + rr * k], fill=255)
    m = m.resize((m.width // k, m.height // k), Image.LANCZOS)
    lienzo.paste(Image.new('RGB', m.size, COBALTO), (int(cx + dx - m.width / 2), int(cy + dy - m.height / 2)), m)


# ---------------------------------------------------------------- textos

def espaciado(d, x, y, t, f, fill, tr, derecha=False, centro=False):
    w = sum(d.textlength(ch, font=f) for ch in t) + tr * (len(t) - 1)
    if derecha:
        x -= w
    if centro:
        x -= w / 2
    for ch in t:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tr
    return x - w if not derecha else x


def rotulo(d, x, y, a, b, derecha=False):
    """Rótulo de ficha: raya fina + nombre en bold + medida en light, pegado a su toma."""
    lx = x - 64 if derecha else x
    d.line([(lx, y), (lx + 64, y)], fill=NOTA, width=3)
    espaciado(d, x, y + 22, a, bah(34, 'Bold'), GRAFITO, 6.5, derecha)
    espaciado(d, x, y + 68, b, bah(34, 'Light'), NOTA, 6.5, derecha)


def micro(d, x, y, t, sz, centro=False):
    """Microtexto con el anillo cobalto delante (la firma tipográfica de las láminas)."""
    f = bah(sz, 'Bold')
    tr = sz * 0.2
    r = sz * 0.30
    w = 2 * r + sz * 0.55 + sum(d.textlength(ch, font=f) for ch in t) + tr * (len(t) - 1)
    if centro:
        x -= w / 2
    cy = y + sz * 0.56
    d.ellipse([x, cy - r, x + 2 * r, cy + r], outline=COBALTO, width=max(3, int(sz * 0.11)))
    espaciado(d, x + 2 * r + sz * 0.55, y, t, f, GRAFITO, tr)


def marca(lienzo, d):
    wm = Image.open(L.RAIZ / 'web/public/brand/toclex-logo.png').convert('RGBA')
    wm = wm.crop(wm.getbbox())
    h = 88
    wm = wm.resize((int(wm.width * h / wm.height), h), Image.LANCZOS)
    x = W - 110 - wm.width
    lienzo.paste(wm, (x, 2452), wm)
    espaciado(d, W - 110, 2566, 'HAZLO TUYO', bah(32, 'Bold'), GRAFITO, 8.5, derecha=True)


# ---------------------------------------------------------------- lámina

def hacer(n):
    slug = f'{n:02d}-{L.NOMBRES[n]}'
    fre, esp, arte_frente = tomas(n)
    lienzo = fondo()
    d = ImageDraw.Draw(lienzo)
    ecx, ecy, ed = ESC

    # detrás de todo: la veta y el halo
    halo(lienzo, ecx, ecy, ed * 0.36, ed * 0.60)
    veta_cs().pintar(lienzo)

    ex, ey, ew, eh, ea = ESP
    e = recorte(esp, *RECORTE_ESPALDA, ew, eh).filter(ImageFilter.UnsharpMask(radius=1.2, percent=28, threshold=3))
    be = pegar(lienzo, e, ex, ey, ea)
    fx, fy, fw, fh, fa = FRE
    bf = pegar(lienzo, recorte(fre, *RECORTE_FRENTE, fw, fh), fx, fy, fa, sombra=0.8)
    bp = pegar(lienzo, escudo(arte_frente, n, ed), ecx, ecy, 0, mascara=circulo(ed), sombra=0.9)

    micro(d, W / 2, 108, 'CONSTRUCTED SPIRITS', 44, centro=True)
    rotulo(d, bf[2] - 26, bf[3] + 22, 'FRENTE', 'PECHO IZQUIERDO', derecha=True)
    rotulo(d, bp[2] - 30, bp[3] + 6, 'ESCUDO', '9 × 9 CM', derecha=True)
    rotulo(d, be[0] + 36, be[3] + 14, 'ESPALDA', '30 × 38 CM')
    micro(d, 110, 2556, 'COLLECTION 01', 36)
    marca(lienzo, d)

    OUT.mkdir(exist_ok=True)
    lienzo.save(OUT / f'{slug}-prenda-4x5.jpg', quality=92)
    print('listo', slug, 'espalda', be, 'frente', bf, 'escudo', bp)


def hoja():
    """Hoja de contacto de las 12 (6 × 2) para revisarlas de un vistazo."""
    fs = sorted(OUT.glob('[0-9][0-9]-*-prenda-4x5.jpg'))
    w, h, g = 432, 540, 16
    s = Image.new('RGB', (6 * w + 7 * g, 2 * h + 3 * g), (238, 235, 230))
    for i, f in enumerate(fs):
        s.paste(Image.open(f).resize((w, h), Image.LANCZOS), (g + (i % 6) * (w + g), g + (i // 6) * (h + g)))
    s.save(OUT / '_hoja-contacto.jpg', quality=88)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['hoja']:
        hoja()
        raise SystemExit
    for n in [int(x) for x in args] or list(L.NOMBRES):
        hacer(n)
    shutil.rmtree(TMP, ignore_errors=True)
    if not args:
        hoja()
