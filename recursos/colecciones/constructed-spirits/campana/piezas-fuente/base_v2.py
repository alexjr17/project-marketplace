"""Base del lote v2 de CONSTRUCTED SPIRITS (piezas de campaña, sin créditos).

Lenguaje propio de la colección (PLAN-CAMPANA.md §2, «se construye a la vista»):
  papel gris piedra del set · la veta grafito que se vuelve lima en lo que se vende · el bloque de yeso del set como
  pedestal o contenedor que se parte · el fragmento (detalle del arte en una piedra con un solo borde quebrado) ·
  las lascas · el halo de semitono cobalto · el muro de los 12 escudos.
Se reusa lo técnico de herramientas-fotos/laminas_prenda_v2.py (Veta, halo, pegar, escudo, tomas).
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
TOOL = HERE.parents[2] / 'herramientas-fotos'
sys.path.insert(0, str(TOOL))
import laminas_prenda_v2 as V  # noqa: E402

L = V.L
RAIZ = L.RAIZ
SEED = RAIZ / 'api/database/seeders/data/toclex/colecciones/constructed-spirits'
CAMP = HERE.parent
OUT = CAMP / 'salida-v2'
CACHE = HERE / '_cache_v2'
CACHE.mkdir(exist_ok=True)
V.TMP = CACHE
IMG = HERE / 'img'

GRAFITO, COBALTO, LIMA, VETA, NOTA = V.GRAFITO, V.COBALTO, V.LIMA, V.VETA, V.NOTA
CREMA = (244, 243, 238)
PANEL = (20, 20, 20)

NOMBRE = {1: 'THE SIGNATURE', 2: 'ASCEND', 3: 'THE WATCHER', 4: 'THE GUARDIAN', 5: 'ROOTED', 6: 'UNFINISHED',
          7: 'BOUNDARY', 8: 'MENDED', 9: 'KINDRED', 10: 'SIGNAL', 11: 'LEAP', 12: 'HORIZON'}
SLUG = {n: L.NOMBRES[n] for n in NOMBRE}
FRASE = {1: ('NADIE FIRMA', 'por ti.'), 2: ('SUBIR ES', 'disciplina.'), 3: ('VES LO QUE', 'otros no ven.'),
         4: ('LA FUERZA QUE', 'no grita.'), 5: ('SOY DE', 'aquí.'), 6: ('EN PROCESO,', 'y está bien.'),
         7: ('MIS LÍMITES', 'los pongo yo.'), 8: ('MÁS FUERTE POR', 'la cicatriz.'),
         9: ('NADIE SE CONSTRUYE', 'solo.'), 10: ('CUANDO DECIDO,', 'se nota.'),
         11: ('SALTA SIN', 'esperar permiso.'), 12: ('VOY', 'por más.')}
FRASE1 = {1: 'Nadie firma por ti.', 2: 'Subir es disciplina.', 3: 'Ves lo que otros no ven.',
          4: 'La fuerza que no grita.', 5: 'Soy de aquí.', 6: 'En proceso, y está bien.',
          7: 'Mis límites los pongo yo.', 8: 'Más fuerte por la cicatriz.', 9: 'Nadie se construye solo.',
          10: 'Cuando decido, se nota.', 11: 'Salta sin esperar permiso.', 12: 'Voy por más.'}
DETALLE = {
    1: ('Una mano escribe el título y la tinta todavía corre.', (45, 0, 100, 40)),
    2: ('Tres bloques, uno encima del otro, hasta llegar arriba.', (15, 45, 85, 85)),
    3: ('Un farol alumbra solo una parte del título.', (20, 26, 100, 78)),
    4: ('Cubre la llama con el manto para que el viento no la apague.', (28, 30, 82, 66)),
    5: ('Las piernas se vuelven raíces de ceiba y abrazan las letras.', (0, 48, 100, 88)),
    6: ('La figura sale del bloque con las últimas letras sin terminar.', (45, 22, 100, 68)),
    7: ('El título es un muro y una mano lo sostiene.', (35, 10, 90, 55)),
    8: ('Rota y reparada con costuras lima.', (18, 31, 66, 66)),
    9: ('Dos figuras espalda con espalda, unidas por una cinta.', (22, 14, 82, 58)),
    10: ('Parte la palabra en dos y levanta una bengala.', (28, 0, 72, 40)),
    11: ('Salta mientras la base se agrieta bajo sus pies.', (15, 50, 85, 88)),
    12: ('De espaldas frente al sol, con los Montes de María al fondo.', (0, 0, 100, 50)),
}
_A = ['Blanco', 'Beige', 'Vinotinto']
_B = ['Blanco', 'Azul Marino', 'Beige']
COLORES = {n: (_A if n in (1, 3, 4, 10, 11, 12) else _B) for n in NOMBRE}


def color_slug(c):
    return c.lower().replace(' ', '-')


def color_principal(n):
    return 'vinotinto' if 'Vinotinto' in COLORES[n] else 'azul-marino'


def colores_orden(n):
    """Principal (contrasta con el gris), luego los otros dos."""
    p = color_principal(n)
    otros = [color_slug(c) for c in COLORES[n] if color_slug(c) != p]
    return [p] + otros


# ---------------------------------------------------------------- letra

def bah(sz, var='Bold'):
    return V.bah(int(sz), var)


def sitka(sz):
    f = ImageFont.truetype('C:/Windows/Fonts/SitkaVF-Italic.ttf', int(sz))
    f.set_variation_by_axes([27, 600])
    return f


_SLOGAN = None


def eslogan():
    global _SLOGAN
    if _SLOGAN is None:
        q = "select value from settings where `key`='general_settings'"
        r = subprocess.run(['docker', 'exec', 'vexa-db', 'sh', '-c',
                            f'mariadb -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE" -N -e "{q}"'],
                           capture_output=True, text=True)
        try:
            _SLOGAN = json.loads(r.stdout.strip())['slogan'].upper()
        except Exception:
            _SLOGAN = 'HAZLO TUYO'
    return _SLOGAN


def ancho(d, t, f, tr=0):
    return sum(d.textlength(ch, font=f) for ch in t) + tr * (len(t) - 1) if tr else d.textlength(t, font=f)


def titular(d, x, y, l1, l2, s1=110, s2=96, maxw=940, centro=False, color1=GRAFITO, color2=COBALTO, gap=0.06):
    """Titular de CS: línea en condensada bold mayúsculas + acento en serif itálica cobalto. Devuelve el y final."""
    f1 = bah(s1, 'Bold Condensed')
    while l1 and d.textlength(l1, font=f1) > maxw and s1 > 40:
        s1 -= 4
        f1 = bah(s1, 'Bold Condensed')
    f2 = sitka(s2)
    while l2 and d.textlength(l2, font=f2) > maxw and s2 > 36:
        s2 -= 4
        f2 = sitka(s2)
    yy = y
    if l1:
        xx = x - d.textlength(l1, font=f1) / 2 if centro else x
        d.text((xx, yy - s1 * 0.12), l1, font=f1, fill=color1)
        yy += s1 * 0.98
    if l2:
        xx = x - d.textlength(l2, font=f2) / 2 if centro else x
        d.text((xx, yy - s2 * 0.18 + s1 * gap), l2, font=f2, fill=color2)
        yy += s2 * 1.08
    return yy


def micro(d, x, y, t, sz=26, color=GRAFITO, punto=True, centro=False, derecha=False, tr=None):
    """Microtexto en mayúsculas espaciadas con el punto lima delante (markShape dot de CS)."""
    f = bah(sz, 'Bold')
    tr = sz * 0.22 if tr is None else tr
    r = sz * 0.30
    w = ancho(d, t, f, tr) + (2 * r + sz * 0.5 if punto else 0)
    if centro:
        x -= w / 2
    if derecha:
        x -= w
    if punto:
        cy = y + sz * 0.55
        d.ellipse([x, cy - r, x + 2 * r, cy + r], fill=LIMA)
        x += 2 * r + sz * 0.5
    V.espaciado(d, x, y, t, f, color, tr)
    return w


def texto(d, x, y, t, sz=34, color=GRAFITO, var='SemiBold', maxw=900, inter=1.32, centro=False):
    """Párrafo corto en la sans, con salto por palabras. Devuelve el y final."""
    f = bah(sz, var)
    lineas, cur = [], ''
    for w in t.split():
        p = (cur + ' ' + w).strip()
        if d.textlength(p, font=f) > maxw and cur:
            lineas.append(cur)
            cur = w
        else:
            cur = p
    lineas.append(cur)
    for ln in lineas:
        xx = x - d.textlength(ln, font=f) / 2 if centro else x
        d.text((xx, y), ln, font=f, fill=color)
        y += sz * inter
    return y


def sello(d, x, y, n, dia=64, color=LIMA):
    d.ellipse([x, y, x + dia, y + dia], fill=color)
    f = bah(dia * 0.42, 'Bold')
    t = f'{n:02d}'
    d.text((x + dia / 2 - d.textlength(t, font=f) / 2, y + dia * 0.25), t, font=f, fill=GRAFITO)


def logo(lienzo, xr, y, h=44, claro=False, slogan=True, centro=None):
    """Logo oficial (nunca redibujado) + eslogan debajo, alineado a la derecha en xr (o centrado en `centro`)."""
    f = 'toclex-logo-light.png' if claro else 'toclex-logo.png'
    wm = Image.open(RAIZ / 'web/public/brand' / f).convert('RGBA')
    wm = wm.crop(wm.getbbox())
    wm = wm.resize((int(wm.width * h / wm.height), h), Image.LANCZOS)
    x = (centro - wm.width / 2) if centro is not None else xr - wm.width
    lienzo.paste(wm, (int(x), int(y)), wm)
    if slogan:
        d = ImageDraw.Draw(lienzo)
        sz = max(14, h * 0.36)
        fnt = bah(sz, 'Bold')
        tr = sz * 0.26
        w = ancho(d, eslogan(), fnt, tr)
        sx = (centro - w / 2) if centro is not None else xr - w
        V.espaciado(d, sx, y + h + sz * 0.45, eslogan(), fnt, CREMA if claro else GRAFITO, tr)
    return int(x), int(y)


# ---------------------------------------------------------------- fondos y materiales

def papel(w, h):
    """El papel gris piedra del set (solo la pared), al formato."""
    im = Image.open(V.SET).convert('RGB').crop((560, 0, 1400, 700))
    k = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    im = im.crop((0, 0, w, h)).filter(ImageFilter.GaussianBlur(2.5))
    a = np.asarray(im).astype(np.float32) * 0.95 + np.random.default_rng(1).normal(0, 1.4, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def tela(w, h, seed=3):
    """Tela negra real de la sesión (espalda lisa de Mateo, pose C), para paneles y sillares."""
    b = Image.open(L.POSES / 'espalda-c-2k.jpg').convert('RGB').crop((520, 1010, 740, 1190))
    k = max(w / b.width, h / b.height)
    t = b.resize((int(b.width * k) + 2, int(b.height * k) + 2), Image.BICUBIC).crop((0, 0, w, h))
    t = t.filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(t).astype(np.float32) + np.random.default_rng(seed).normal(0, 2.0, (h, w, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def marmol(w, h):
    t = Image.open(IMG / 'marmol.jpg').convert('RGB')
    k = max(w / t.width, h / t.height)
    return t.resize((int(t.width * k) + 2, int(t.height * k) + 2), Image.LANCZOS).crop((0, 0, w, h))


def bloque(ancho_px):
    b = Image.open(IMG / 'bloque.png').convert('RGBA')
    k = ancho_px / b.width
    return b.resize((int(b.width * k), int(b.height * k)), Image.LANCZOS)


def pegar_rgba(lienzo, rgba, x, y, sombra=1.0, larga=True):
    """Pega un RGBA en x,y (esquina) con la sombra de escultura (luz de arriba a la izquierda)."""
    a = rgba.getchannel('A')
    capas = ((10, 10, 0.35), (34, 40, 0.42)) if larga else ((8, 8, 0.35),)
    for off, blur, k in capas:
        s = Image.new('L', lienzo.size, 0)
        s.paste(a.point(lambda v: int(v * k * sombra)), (int(x + off // 2), int(y + off)))
        lienzo.paste(Image.new('RGB', lienzo.size, (58, 52, 47)), (0, 0), s.filter(ImageFilter.GaussianBlur(blur)))
    lienzo.paste(rgba, (int(x), int(y)), rgba)
    return int(x), int(y), int(x + rgba.width), int(y + rgba.height)


def pedestal(lienzo, cx, top, ancho_px):
    """El bloque del set como pedestal: se ve solo su parte de arriba (lo corta el borde del lienzo)."""
    b = bloque(ancho_px)
    return pegar_rgba(lienzo, b, cx - b.width / 2, top, sombra=0.8)


def pegar(lienzo, img, cx, cy, ang=0.0, mascara=None, sombra=1.0):
    return V.pegar(lienzo, img, cx, cy, ang, mascara=mascara, sombra=sombra)


def cover(img, w, h, fx=0.5, fy=0.5):
    k = max(w / img.width, h / img.height)
    im = img.resize((max(w, int(img.width * k + 0.5)), max(h, int(img.height * k + 0.5))), Image.LANCZOS)
    x = int((im.width - w) * fx)
    y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def nitida(img, p=30):
    return img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=p, threshold=3))


def circulo(d):
    return V.circulo(int(d))


def halo(lienzo, cx, cy, r_in, r_out, dx=-30, dy=-36, paso=9):
    V.halo(lienzo, cx, cy, r_in, r_out, dx=dx, dy=dy, paso=paso)


class Veta(V.Veta):
    """La veta de laminas_prenda_v2 sobre un lienzo de cualquier tamaño (escala 1080)."""

    def __init__(self, w, h, semilla=11):
        V.W, V.H = w, h
        self.w, self.h = w, h
        super().__init__(semilla)

    def pintar(self, lienzo, mascara=None):
        V.W, V.H = self.w, self.h
        m = self.mask.resize((self.w, self.h), Image.LANCZOS)
        li = self.lima.resize((self.w, self.h), Image.LANCZOS)
        if mascara is not None:   # solo donde se ve la pared (la veta pasa por detrás de las personas)
            m = ImageChops.multiply(m, mascara)
            li = ImageChops.multiply(li, mascara)
        nube = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(min(255, v * 3.0) * 0.20))
        lienzo.paste(Image.new('RGB', lienzo.size, VETA), (0, 0), nube)
        lienzo.paste(Image.new('RGB', lienzo.size, VETA), (0, 0), m)
        lienzo.paste(Image.new('RGB', lienzo.size, LIMA), (0, 0), li)

    def lima_a(self, puntos, ancho=7.0, amp=2.0):
        return self.trazo(puntos, ancho, amp=amp, dibujo=self.dl)


# ---------------------------------------------------------------- arte, tomas y escudo (cache)

def arte(n, cara='espalda'):
    f, e = L.arte_bd(n)
    return RAIZ / 'api/public' / (e if cara == 'espalda' else f).lstrip('/')


def arte_rgba(n, cara='espalda', box=None):
    a = Image.open(arte(n, cara)).convert('RGBA')
    if box:
        x0, y0, x1, y1 = box
        a = a.crop((int(a.width * x0 / 100), int(a.height * y0 / 100), int(a.width * x1 / 100), int(a.height * y1 / 100)))
    bb = a.getchannel('A').point(lambda v: 255 if v > 12 else 0).getbbox()
    return a.crop(bb) if bb else a


def arte_en_tela(n, w, h, box=None, margen=0.08, cara='espalda'):
    """El arte (o un recorte) sobre tela negra real, contenido con margen: nada cortado."""
    t = tela(w, h, seed=n)
    a = arte_rgba(n, cara, box)
    k = min(w * (1 - 2 * margen) / a.width, h * (1 - 2 * margen) / a.height)
    a = a.resize((max(1, int(a.width * k)), max(1, int(a.height * k))), Image.LANCZOS)
    t.paste(a, ((w - a.width) // 2, (h - a.height) // 2), a)
    return t


def tomas(n):
    """Frente y espalda de Mateo (pose A) estampados con el arte aprobado; se cachean."""
    f, e = CACHE / f'frente-{n}.jpg', CACHE / f'espalda-{n}.jpg'
    if not (f.exists() and e.exists()):
        V.tomas(n)
    return Image.open(f).convert('RGB'), Image.open(e).convert('RGB')


def escudo_img(n, d):
    p = CACHE / f'escudo-v2-{n}.png'
    if not p.exists():
        tomas(n)
        V.escudo(arte(n, 'frente'), n, 720).save(p)
    return Image.open(p).convert('RGB').resize((int(d), int(d)), Image.LANCZOS)


def pecho(n):
    """Caja del escudo estampado en la foto 2K del frente (diferencia con la foto lisa)."""
    p = CACHE / f'pecho-{n}.json'
    if p.exists():
        return tuple(json.loads(p.read_text()))
    fre, _ = tomas(n)
    base = Image.open(L.POSES / 'frente-a-2k.jpg').convert('RGB')
    dif = ImageChops.difference(fre, base).convert('L').point(lambda v: 255 if v > 40 else 0)
    dif = dif.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
    bb = dif.getbbox()
    p.write_text(json.dumps(bb))
    return tuple(bb)


def escudo_circulo(lienzo, n, cx, cy, d, con_halo=True):
    if con_halo:
        halo(lienzo, cx, cy, d * 0.36, d * 0.62)
    return pegar(lienzo, escudo_img(n, d), cx, cy, 0, mascara=circulo(d), sombra=0.9)


# ---------------------------------------------------------------- fotos de la sesión

def foto(n, cual):
    """cual: zoom-e, zoom-f, mod-e, mod-f, o un color (vinotinto, azul-marino, beige, blanco)."""
    s = SLUG[n]
    m = {'zoom-e': SEED / f'productos/{n:02d}-modelo-espalda-zoom.jpg',
         'zoom-f': SEED / f'productos/{n:02d}-modelo-frente-zoom.jpg',
         'mod-e': SEED / f'{n:02d}-modelo-espalda.jpg',
         'mod-f': SEED / f'{n:02d}-modelo-frente.jpg'}
    p = m.get(cual, SEED / f'productos/{n:02d}-{cual}-espalda.jpg')
    return Image.open(p).convert('RGB')


def ficha(n):
    return Image.open(CAMP / f'pruebas/ficha-v2/{n:02d}-{SLUG[n]}-1-ficha.jpg').convert('RGB')


# ---------------------------------------------------------------- formas propias

def poligono_piedra(w, h, seed, quebrado='abajo', irreg=0.012, dientes=11, prof=0.07):
    """Una piedra cortada: tres lados casi rectos y UN borde quebrado (dientes irregulares)."""
    rng = np.random.default_rng(seed)
    j = lambda: rng.uniform(-irreg, irreg)
    tl, tr_, br, bl = (j() * w, j() * h), (w + j() * w, j() * h), (w + j() * w, h + j() * h), (j() * w, h + j() * h)
    def borde(a, b, dentado):
        pts = [a]
        if dentado:
            for i in range(1, dientes):
                t = i / dientes + rng.uniform(-0.25, 0.25) / dientes
                x = a[0] + (b[0] - a[0]) * t
                y = a[1] + (b[1] - a[1]) * t
                pts.append((x, y))
        return pts
    lados = {'arriba': (tl, tr_), 'derecha': (tr_, br), 'abajo': (br, bl), 'izquierda': (bl, tl)}
    pts, quiebre = [], []
    for nombre in ('arriba', 'derecha', 'abajo', 'izquierda'):
        a, b = lados[nombre]
        seg = borde(a, b, nombre == quebrado)
        if nombre == quebrado:
            # meter los dientes hacia adentro
            cx, cy = w / 2, h / 2
            out = [seg[0]]
            for (x, y) in seg[1:]:
                dx, dy = cx - x, cy - y
                nrm = math.hypot(dx, dy)
                p = rng.uniform(0.15, 1.0) * prof * min(w, h)
                out.append((x + dx / nrm * p, y + dy / nrm * p))
            seg = out
            quiebre = out
        pts.extend(seg)
    return pts, quiebre


def fragmento(contenido, seed=5, quebrado='abajo', canto=12, prof=0.07):
    """El contenido (RGB) dentro de una piedra de borde quebrado, con canto de mármol. Devuelve RGBA y los
    puntos del borde quebrado (en coordenadas del RGBA) para soltar lascas."""
    w, h = contenido.size
    W2, H2 = w + 2 * canto, h + 2 * canto
    pts, q = poligono_piedra(w, h, seed, quebrado, prof=prof)
    pts = [(x + canto, y + canto) for x, y in pts]
    q = [(x + canto, y + canto) for x, y in q]
    k = 3
    mi = Image.new('L', (W2 * k, H2 * k), 0)
    ImageDraw.Draw(mi).polygon([(x * k, y * k) for x, y in pts], fill=255)
    mi = mi.resize((W2, H2), Image.LANCZOS)
    me = mi.filter(ImageFilter.MaxFilter(2 * (canto // 2) + 1)).filter(ImageFilter.MaxFilter(2 * (canto - canto // 2) + 1))
    out = marmol(W2, H2).convert('RGBA')
    # luz de canto: arriba a la izquierda más clara
    out.putalpha(me)
    inner = Image.new('RGB', (W2, H2), PANEL)
    inner.paste(contenido, (canto, canto))
    out.paste(inner, (0, 0), mi)
    # filo de sombra interior para separar el canto del contenido
    filo = ImageChops.subtract(mi.filter(ImageFilter.MaxFilter(3)), mi).filter(ImageFilter.GaussianBlur(1))
    out.paste(Image.new('RGB', (W2, H2), (70, 64, 60)), (0, 0), filo.point(lambda v: int(v * 0.6)))
    return out, q


def lasca(tam, seed):
    rng = np.random.default_rng(seed)
    nv = rng.integers(5, 8)
    ang = np.sort(rng.uniform(0, 2 * math.pi, nv))
    rr = rng.uniform(0.55, 1.0, nv) * tam / 2
    pts = [(tam / 2 + r * math.cos(a), tam / 2 + r * math.sin(a) * rng.uniform(0.6, 1.0)) for a, r in zip(ang, rr)]
    k = 3
    m = Image.new('L', (tam * k, tam * k), 0)
    ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in pts], fill=255)
    m = m.resize((tam, tam), Image.LANCZOS)
    t = marmol(tam, tam)
    # cara clara arriba, sombra abajo: volumen
    g = Image.linear_gradient('L').resize((tam, tam)).point(lambda v: int(v * 0.35))
    t = Image.composite(Image.new('RGB', (tam, tam), (150, 144, 138)), t, g)
    r = t.convert('RGBA')
    r.putalpha(m)
    return r.rotate(rng.uniform(0, 360), resample=Image.BICUBIC, expand=True)


def lascas(lienzo, x0, y0, puntos, cuantas=4, seed=1, tam=(18, 46), salto=(10, 70), dir_=(0, 1)):
    """Esquirlas que se desprenden del borde quebrado (tocando o casi el borde: sin islas lejanas)."""
    rng = np.random.default_rng(seed)
    if not puntos:
        return
    idx = rng.choice(len(puntos), size=min(cuantas, len(puntos)), replace=False)
    for i, j in enumerate(sorted(idx)):
        x, y = puntos[j]
        s = int(rng.uniform(*tam) * (1.0 if i % 2 else 0.75))
        sal = rng.uniform(*salto) * (1 + i * 0.5)
        px = x0 + x + dir_[0] * sal + rng.uniform(-14, 14) - s / 2
        py = y0 + y + dir_[1] * sal - s / 2
        pegar_rgba(lienzo, lasca(s, seed * 10 + i), px, py, sombra=0.7, larga=False)


def sillar(n, lado, canto=7):
    """Un sillar del muro: tela negra con el escudo completo, canto de mármol."""
    t = tela(lado - 2 * canto, lado - 2 * canto, seed=n)
    inner = lado - 2 * canto
    d = int(inner * 1.18)              # sin el margen de tela del escudo: el escudo llena el sillar
    esc = escudo_img(n, d)
    o = (d - inner) // 2
    t = esc.crop((o, o, o + inner, o + inner))
    out = marmol(lado, lado)
    out.paste(t, (canto, canto))
    r = out.convert('RGBA')
    m = Image.new('L', (lado, lado), 0)
    rng = np.random.default_rng(n)
    j = lambda: rng.uniform(-2.5, 2.5)
    ImageDraw.Draw(m).polygon([(j(), j()), (lado + j(), j()), (lado + j(), lado + j()), (j(), lado + j())], fill=255)
    r.putalpha(m)
    return r


def muro(lienzo, x0, y0, ancho_total, filas=3, cols=4, gap=10, orden=None, seed=4):
    """Los 12 escudos en sillares apilados 4-4-4, con un leve corrimiento de aparejo. Devuelve cajas por n."""
    orden = orden or list(range(1, 13))
    lado = int((ancho_total - gap * (cols - 1)) / cols)
    cajas = {}
    rng = np.random.default_rng(seed)
    for f in range(filas):
        for c in range(cols):
            n = orden[f * cols + c]
            x = x0 + c * (lado + gap) + (lado * 0.08 if f % 2 else 0) - lado * 0.04 + rng.uniform(-3, 3)
            y = y0 + f * (lado + gap) + rng.uniform(-3, 3)
            s = sillar(n, lado)
            s = s.rotate(rng.uniform(-1.2, 1.2), resample=Image.BICUBIC, expand=True)
            cajas[n] = pegar_rgba(lienzo, s, x, y, sombra=0.75, larga=False)
    return cajas, lado


# ---------------------------------------------------------------- salida y registro

REG = []


def guardar(img, rel, titulo, label, q=92):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    img.convert('RGB').save(p, quality=q)
    REG.append({'title': titulo, 'file': rel.replace('\\', '/'), 'label': label})
    print('ok', rel)
    return p
