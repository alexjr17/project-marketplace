"""Motor de las piezas de campaña de MARKED (Colección 03): la mano que marca.

Sistema propio de esta colección (no se reusa nada visual de CS ni de NG):
- Fondo: siempre la noche del set (esquina con poste, cortinas metálicas, calle mojada) o las fotos de la pareja.
- La trama: el texto se apoya en una banda de puntos de noche que se deshace hacia la foto, igual que el
  estampado se deshace en la tela (punto redondo a 45°).
- La mano: trazos de marcador lima (círculo con goteo, flecha, corona, subrayado) hechos con temblor de pulso.
- Letra: Anton en hueso con sombra violeta desplazada (la misma letra de las espaldas); acento en
  Permanent Marker lima, un poco girado; microtexto en Archivo con mayúsculas espaciadas.
- Firma: barra violeta corta (tachón) antes del microtexto. Logo oficial claro abajo a la derecha + eslogan.
"""
import json
import math
import os
import random
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = 'd:/laragon/www/project-marketplace'
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')

HUESO = (238, 232, 220)
VIOLETA = (170, 114, 255)
LIMA = (183, 227, 58)
NOCHE = (14, 12, 18)
PANEL = (20, 18, 24)

LOGO = ROOT + '/web/public/brand/v2/toclex-logo-light.png'


def slogan():
    """El eslogan sale de Configuración → General → Slogan (settings.general_settings.slogan)."""
    try:
        cmd = ['docker', 'exec', 'vexa-db', 'sh', '-c',
               'mariadb -N -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE" -e '
               '"select value from settings where \\`key\\`=\'general_settings\'"']
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout.strip()
        v = json.loads(out).get('slogan')
        if v:
            return v.upper()
    except Exception:
        pass
    return 'HAZLO TUYO'


SLOGAN = slogan()


def font(name, size):
    files = {'anton': 'Anton-Regular.ttf', 'marker': 'PermanentMarker-Regular.ttf', 'sans': 'Archivo-Variable.ttf'}
    f = ImageFont.truetype(os.path.join(FONTS, files[name]), size)
    if name == 'sans':
        try:
            f.set_variation_by_axes([600, 100])
        except Exception:
            try:
                f.set_variation_by_name('SemiBold')
            except Exception:
                pass
    return f


def cover(path, w, h, ay=0.5, ax=0.5):
    """Abre y recorta la foto para llenar w×h (sin deformar)."""
    im = Image.open(path).convert('RGB')
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((im.width - w) * ax)
    y = round((im.height - h) * ay)
    return im.crop((x, y, x + w, y + h))


def canvas(w, h, color=NOCHE):
    return Image.new('RGB', (w, h), color)


# ------------------------------------------------------------------ la trama

def trama(img, box, side='bottom', cell=18, solid=0.55, color=NOCHE):
    """Banda de puntos de noche que se vuelve sólida hacia el borde (`side`) y se deshace hacia la foto.
    `solid` = fracción de la banda que va casi sólida."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sc = 3
    m = Image.new('L', (w * sc, h * sc), 0)
    d = ImageDraw.Draw(m)
    step = cell * sc
    ang = math.radians(45)
    ca, sa = math.cos(ang), math.sin(ang)
    diag = int(math.hypot(w, h) * sc / step) + 3
    for i in range(-diag, diag):
        for j in range(-diag, diag):
            u, v = i * step, j * step
            px = u * ca - v * sa + w * sc / 2
            py = u * sa + v * ca + h * sc / 2
            if not (-step < px < w * sc + step and -step < py < h * sc + step):
                continue
            t = py / (h * sc) if side == 'bottom' else 1 - py / (h * sc)
            if side == 'left':
                t = 1 - px / (w * sc)
            if side == 'right':
                t = px / (w * sc)
            t = max(0.0, min(1.0, t))
            # 0 en el borde que mira a la foto, 1 en el borde de la pieza
            k = min(1.0, t / max(0.01, 1 - solid))
            r = step * 0.78 * (k ** 1.2)
            if r > step * 0.06:
                d.ellipse((px - r, py - r, px + r, py + r), fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    layer = Image.new('RGB', (w, h), color)
    img.paste(layer, (x0, y0), m)


def dots_ring(img, cx, cy, rad, cell=14, color=VIOLETA, alpha=255):
    """Un halo de puntos violeta (la trama de la foto) alrededor de un punto: se usa detrás de recortes."""
    sc = 2
    w = h = int(rad * 2)
    m = Image.new('L', (w * sc, h * sc), 0)
    d = ImageDraw.Draw(m)
    step = cell * sc
    for gx in range(-2, w * sc // step + 3):
        for gy in range(-2, h * sc // step + 3):
            px = gx * step + (gy % 2) * step / 2
            py = gy * step * 0.866
            dist = math.hypot(px - w * sc / 2, py - h * sc / 2) / (rad * sc)
            if dist > 1:
                continue
            r = step * 0.42 * (1 - dist) ** 0.8
            if r > 1:
                d.ellipse((px - r, py - r, px + r, py + r), fill=alpha)
    m = m.resize((w, h), Image.LANCZOS)
    img.paste(Image.new('RGB', (w, h), color), (int(cx - rad), int(cy - rad)), m)


# ------------------------------------------------------------------ la mano (marcador)

class Mano:
    """Capa de marcador: se dibuja en grande y se reduce para que el trazo quede suave."""

    def __init__(self, w, h, seed=1, sc=2):
        self.sc = sc
        self.m = Image.new('L', (w * sc, h * sc), 0)
        self.d = ImageDraw.Draw(self.m)
        self.r = random.Random(seed)

    def _stroke(self, pts, width):
        s = self.sc
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            t = i / max(1, n - 1)
            # presión: entra fino, pesa en el medio, sale un poco más fino
            p = 0.72 + 0.28 * math.sin(math.pi * min(1, t * 1.15))
            r = width * p * s / 2
            self.d.ellipse((x * s - r, y * s - r, x * s + r, y * s + r), fill=255)

    def _path(self, fn, n=240, jitter=1.6, freq=3.0):
        ph = self.r.random() * 10
        ph2 = self.r.random() * 10
        out = []
        for i in range(n):
            t = i / (n - 1)
            x, y = fn(t)
            out.append((x + jitter * math.sin(t * freq * 6.28 + ph), y + jitter * math.cos(t * freq * 5.1 + ph2)))
        return out

    def circulo(self, cx, cy, rx, ry, width=12, rot=-6, drip=True, start=200):
        """Círculo hecho a mano: no cierra igual, se pasa un poco y gotea abajo."""
        a0 = math.radians(start + self.r.uniform(-15, 15))
        span = math.radians(380 + self.r.uniform(0, 25))
        rr = math.radians(rot)
        drift = self.r.uniform(0.04, 0.08)

        def f(t):
            a = a0 + span * t
            k = 1 + drift * t
            x, y = rx * k * math.cos(a), ry * k * math.sin(a)
            return cx + x * math.cos(rr) - y * math.sin(rr), cy + x * math.sin(rr) + y * math.cos(rr)
        self._stroke(self._path(f, n=int(max(rx, ry) * 3) + 120, jitter=width * 0.18), width)
        if drip:
            for k, da in ((0, 0.62), (1, 0.70)) if self.r.random() > 0.5 else ((0, 0.66),):
                a = math.pi * da
                x, y = rx * math.cos(a), ry * math.sin(a)
                bx = cx + x * math.cos(rr) - y * math.sin(rr)
                by = cy + x * math.sin(rr) + y * math.cos(rr)
                ln = self.r.uniform(0.35, 0.6) * ry * (0.8 if k else 1)
                self.linea([(bx, by), (bx + 1, by + ln)], width * 0.55, jitter=0.4)
                s = self.sc
                rr2 = width * 0.55 * s * 0.75
                self.d.ellipse((bx * s - rr2, (by + ln) * s - rr2 * 0.9, bx * s + rr2, (by + ln) * s + rr2 * 1.1), fill=255)

    def linea(self, pts, width=12, jitter=1.2):
        """Polilínea suave por varios puntos (Catmull-Rom)."""
        if len(pts) == 2:
            (x0, y0), (x1, y1) = pts
            f = lambda t: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)
            n = int(math.hypot(x1 - x0, y1 - y0) * 1.5) + 20
            self._stroke(self._path(f, n=n, jitter=jitter), width)
            return
        P = [pts[0]] + list(pts) + [pts[-1]]
        out = []
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            seg = int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) * 1.5) + 10
            for j in range(seg):
                t = j / seg
                t2, t3 = t * t, t * t * t
                x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
                y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
                out.append((x + self.r.uniform(-jitter, jitter) * 0.3, y + self.r.uniform(-jitter, jitter) * 0.3))
        out.append(pts[-1])
        self._stroke(out, width)

    def flecha(self, x0, y0, x1, y1, width=12, bend=0.18, head=None):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -(y1 - y0), (x1 - x0)
        mid = (mx + nx * bend, my + ny * bend)
        self.linea([(x0, y0), mid, (x1, y1)], width)
        head = head or width * 3.2
        ang = math.atan2(y1 - mid[1], x1 - mid[0])
        for s in (1, -1):
            a = ang + math.pi + s * math.radians(32)
            self.linea([(x1, y1), (x1 + head * math.cos(a), y1 + head * math.sin(a))], width * 0.95, jitter=0.5)

    def corona(self, cx, by, w, width=10):
        h = w * 0.62
        x0 = cx - w / 2
        pts = [(x0, by), (x0 - w * 0.04, by - h * 0.85), (x0 + w * 0.27, by - h * 0.38), (cx, by - h),
               (x0 + w * 0.73, by - h * 0.38), (x0 + w * 1.04, by - h * 0.85), (x0 + w, by), (x0, by)]
        for a, b in zip(pts, pts[1:]):
            self.linea([a, b], width, jitter=0.6)

    def subrayado(self, x0, y, x1, width=10):
        self.linea([(x0, y + 3), ((x0 + x1) / 2, y - 2), (x1, y + 4)], width)

    def tache(self, cx, cy, s, width=11):
        self.linea([(cx - s, cy - s), (cx + s, cy + s)], width)
        self.linea([(cx + s, cy - s * 0.9), (cx - s * 0.95, cy + s)], width)

    def poner(self, img, color=LIMA):
        m = self.m.resize(img.size, Image.LANCZOS)
        img.paste(Image.new('RGB', img.size, color), (0, 0), m)


# ------------------------------------------------------------------ letra

def anton(img, xy, text, size, fill=HUESO, shadow=VIOLETA, off=None, anchor='la', spacing=0.92):
    """Titular en Anton con la sombra violeta desplazada de las espaldas. Varias líneas con \n."""
    d = ImageDraw.Draw(img)
    f = font('anton', size)
    off = off if off is not None else max(3, round(size * 0.055))
    x, y = xy
    lines = text.split('\n')
    lh = round(size * spacing * 1.18)
    boxes = []
    for i, ln in enumerate(lines):
        yy = y + i * lh
        if shadow:
            d.text((x + off, yy + off), ln, font=f, fill=shadow, anchor=anchor)
        d.text((x, yy), ln, font=f, fill=fill, anchor=anchor)
        boxes.append(d.textbbox((x, yy), ln, font=f, anchor=anchor))
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes) + off, max(b[3] for b in boxes) + off)


def anton_fit(text, maxw, start=160, minimum=40):
    f = None
    for s in range(start, minimum, -2):
        f = font('anton', s)
        w = max(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(ln, font=f) for ln in text.split('\n'))
        if w <= maxw:
            return s
    return minimum


def marker(img, xy, text, size, fill=LIMA, angle=-4, anchor='la'):
    """Palabra de acento a mano (Permanent Marker lima, un poco girada)."""
    f = font('marker', size)
    tmp = Image.new('L', (1, 1))
    bb = ImageDraw.Draw(tmp).multiline_textbbox((0, 0), text, font=f, spacing=round(size * 0.05))
    w, h = bb[2] - bb[0] + size, bb[3] - bb[1] + size
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).multiline_text((size / 2 - bb[0], size / 2 - bb[1]), text, font=f, fill=255, spacing=round(size * 0.05))
    m = m.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = xy
    if anchor == 'ra':
        x -= m.width - size // 2
    elif anchor == 'ma':
        x -= m.width // 2
    else:
        x -= size // 2
    y -= size // 2
    img.paste(Image.new('RGB', m.size, fill), (int(x), int(y)), m)
    return (int(x + size / 2), int(y + size / 2), int(x + m.width - size / 2), int(y + m.height - size / 2))


def marker_fit(text, maxw, start=60, minimum=24):
    for s in range(start, minimum, -1):
        f = font('marker', s)
        if max(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(ln, font=f) for ln in text.split('\n')) <= maxw:
            return s
    return minimum


def micro(img, xy, text, size=26, fill=HUESO, bar=True, anchor='la', track=0.16):
    """Microtexto en mayúsculas espaciadas, con la barra violeta (firma) delante."""
    d = ImageDraw.Draw(img)
    f = font('sans', size)
    x, y = xy
    chars = list(text)
    total = sum(d.textlength(c, font=f) for c in chars) + track * size * (len(chars) - 1)
    barw = round(size * 1.3) if bar else 0
    gap = round(size * 0.6) if bar else 0
    if anchor == 'ra':
        x -= total + barw + gap
    elif anchor == 'ma':
        x -= (total + barw + gap) / 2
    if bar:
        cy = y + size * 0.58
        d.rounded_rectangle((x, cy - size * 0.17, x + barw, cy + size * 0.17), radius=round(size * 0.12), fill=VIOLETA)
        x += barw + gap
    for c in chars:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + track * size
    return x


def logo(img, right, bottom, h=46, with_slogan=True):
    lg = Image.open(LOGO).convert('RGBA')
    lg = lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS)
    x = right - lg.width
    y = bottom - h - (34 if with_slogan else 0)
    img.paste(lg, (x, y), lg)
    if with_slogan:
        d = ImageDraw.Draw(img)
        f = font('sans', 20)
        tr = 0.32 * 20
        w = sum(d.textlength(c, font=f) for c in SLOGAN) + tr * (len(SLOGAN) - 1)
        xx = right - w
        for c in SLOGAN:
            d.text((xx, bottom - 22), c, font=f, fill=HUESO)
            xx += d.textlength(c, font=f) + tr
    return (x, y, right, bottom)


def numero(img, mano, x, y, n, size=64):
    """El número del diseño escrito a mano y encerrado (en la prenda nunca va número)."""
    bb = marker(img, (x, y), f'{n:02d}', size, angle=-6)
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    mano.circulo(cx, cy, (bb[2] - bb[0]) * 0.85, (bb[3] - bb[1]) * 0.85, width=7, drip=False)
    return bb


def title_bottom(path):
    """Dónde termina el título de la espalda (fracción del alto): la última fila de letras sólidas hueso
    del bloque de arriba. Así los recortes de la escena no arrastran pedazos del título."""
    import numpy as np
    im = Image.open(path).convert('RGBA')
    a = np.array(im.resize((im.width // 4, im.height // 4)))
    hue = (abs(a[..., 0].astype(int) - 238) < 22) & (abs(a[..., 1].astype(int) - 232) < 22) & (a[..., 3] > 128)
    e = np.array(Image.fromarray((hue * 255).astype('uint8')).filter(ImageFilter.MinFilter(11))) > 0
    prof = e.mean(1)
    H = len(prof)
    i, seen, gaps = 0, 0, 0
    last = 0
    while i < int(H * 0.6):
        if prof[i] > 0.05:
            if gaps and seen == 1 and gaps > H * 0.008:
                seen = 2
            seen = max(seen, 1)
            last = i
            gaps = 0
        elif seen:
            gaps += 1
            if seen == 2 and gaps > H * 0.02:
                break
        i += 1
    return last / H


def art(path, box_rel=None, fade_top=0.08):
    """El arte aprobado (PNG DTF) recortado a una zona relativa (x0,y0,x1,y1). Si el recorte corta la escena
    arriba, ese borde se deshace (como el estampado en la tela) en vez de quedar como una línea dura."""
    im = Image.open(path).convert('RGBA')
    if box_rel:
        x0, y0, x1, y1 = box_rel
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        if y0 > 0 and fade_top:
            a = im.getchannel('A')
            ramp = Image.linear_gradient('L').resize((im.width, max(1, int(im.height * fade_top))))
            mask = Image.new('L', im.size, 255)
            mask.paste(ramp, (0, 0))
            from PIL import ImageChops
            im.putalpha(ImageChops.multiply(a, mask))
    bb = im.getchannel('A').getbbox()
    return im.crop(bb) if bb else im


def paste_fit(img, rgba, box, align='center'):
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / rgba.width, (y1 - y0) / rgba.height)
    r = rgba.resize((round(rgba.width * s), round(rgba.height * s)), Image.LANCZOS)
    x = x0 + ((x1 - x0) - r.width) // 2
    y = y0 + ((y1 - y0) - r.height) // 2 if align == 'center' else y1 - r.height
    img.paste(r, (x, y), r)
    return (x, y, x + r.width, y + r.height)


def save(img, path, q=92):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, quality=q, optimize=True)
    return path
