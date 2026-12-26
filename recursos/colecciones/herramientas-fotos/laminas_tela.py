"""Lámina «Prenda · diseño completo» (4:5, 2160×2700) de cada diseño, para las colecciones de colecciones_tela.py.
No gasta créditos: solo las fotos de la sesión, el arte aprobado de la BD y el set.

  python -I laminas_tela.py ng [NN ...]      (sin números: los 12)

La parte técnica es común a todas las colecciones:
- él de pie en la pose que dice COLECCIONES[col]['lamina'] (frente y espalda), con el estampado siguiendo la tela
  y la ubicación que el dueño guardó en el editor (ajustes.json);
- los recortes salen de los puntos de la camiseta (puntos.json), no de números a ojo;
- el escudo ampliado se estampa en alta sobre tela negra real de esa misma sesión (la espalda lisa de él).

La COMPOSICIÓN es de cada colección: COLECCIONES[col]['lamina']['diseno'].
- 'cs'      el diseño aprobado de CONSTRUCTED SPIRITS (laminas_prenda.py): espalda grande a la izquierda, frente
            arriba a la derecha, escudo sobre tela abajo, nombre condensado a la izquierda, gris piedra.
- 'orbita'  NO GRAVITY: lo de todos los días que pierde la gravedad. Ver componer_orbita().
Salen en <colección>/laminas-prenda/NN-slug-prenda-4x5.jpg.
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import colecciones_tela as ct  # noqa: E402
import laminas_prenda as LP  # noqa: E402  (diseño 'cs': fondo, sombra, letras, marca)

W, H, M, BW, BH, CX, CW, FH, MY, MH = LP.W, LP.H, LP.M, LP.BW, LP.BH, LP.CX, LP.CW, LP.FH, LP.MY, LP.MH
TMP = TOOL / '_tmp_laminas_tela'


# ---------------------------------------------------------------- parte técnica (común)

def recorte(foto, p, w, h, ancho_k, arriba_k, dx_k=0.0):
    """Recorte del torso por sus puntos: centro entre las axilas, ancho = ancho_k × axila a axila."""
    ax = p['axila_d'][0] - p['axila_i'][0]
    cx = (p['axila_i'][0] + p['axila_d'][0]) / 2 + ax * dx_k
    ancho = ax * ancho_k
    top = p['cuello'][1] - ax * arriba_k
    alto = ancho * h / w
    return foto.crop((int(cx - ancho / 2), int(top), int(cx + ancho / 2), int(top + alto))).resize((w, h), Image.LANCZOS)


def tela_lisa(col, pose, p, w=CW, h=MH, franja=0.3):
    """Tela negra real: la espalda lisa de él (foto sin estampar) bajo el arte, entre las axilas y el ruedo."""
    base = Image.open(ct.poses(col) / f'{pose}-2k.jpg').convert('RGB')
    ax = p['axila_d'][0] - p['axila_i'][0]
    ancho = ax * franja
    y0 = max(p['axila_i'][1], p['axila_d'][1]) + ax * 0.04
    alto = min(ancho * h / w, min(p['ruedo_i'][1], p['ruedo_d'][1]) - ax * 0.06 - y0)   # sin llegar al ruedo
    ancho = alto * w / h
    x0 = (p['axila_i'][0] + p['axila_d'][0]) / 2 - ancho / 2
    t = base.crop((int(x0), int(y0), int(x0 + ancho), int(y0 + alto)))
    t = t.resize((w * 2, h * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(t).astype(np.float32) + np.random.default_rng(7).normal(0, 2.2, (t.height, t.width, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def escudo_ampliado(col, n, pose, p, w=CW, h=MH, caja_k=0.7, franja=0.3):
    """El escudo estampado en alta sobre la tela (con su sombra y grano)."""
    TMP.mkdir(exist_ok=True)
    frente = ct.arte(col, n)['frente']
    tela, out = TMP / 'tela.jpg', TMP / f'escudo-{n}.jpg'
    t = tela_lisa(col, pose, p, w, h, franja)
    t.save(tela, quality=95)
    caja = int(t.width * caja_k)
    art = Image.open(frente)
    art = art.crop(art.getchannel('A').getbbox())
    alto = caja * art.height / art.width if art.width >= art.height else caja
    top = int((t.height - min(alto, caja)) / 2)
    subprocess.run([sys.executable, '-I', str(TOOL / 'estampar.py'), str(tela), str(frente), str(out), 'caja',
                    str(t.width // 2), str(top), str(caja), str(caja), '--k', '1', '--nitidez', '0.8', '--pliegues', '0.6'],
                   check=True, stdout=subprocess.DEVNULL)
    return Image.open(out).convert('RGB').resize((w, h), Image.LANCZOS)


def estampar_solo_el(col, n, lado, pose_letra, salida):
    """El diseño n sobre él (m) en la pose pedida, con su ubicación guardada para esa pose."""
    viejo = ct.combo
    # la lámina usa su propia pose; la ubicación guardada es por diseño y lado (en cm de tela)
    ct.combo = lambda col_, n_: pose_letra * 2
    try:
        return ct.estampar(col, n, lado, salida, solo=['m'])
    finally:
        ct.combo = viejo


def tomas(col, n):
    """Estampa frente y espalda de él en la pose de la lámina. Devuelve las fotos y sus puntos."""
    lam = ct.COLECCIONES[col]['lamina']
    TMP.mkdir(exist_ok=True)
    pts = ct.puntos(col)
    f_out, e_out = TMP / f'frente-{n}.jpg', TMP / f'espalda-{n}.jpg'
    if not (f_out.exists() and e_out.exists()):
        estampar_solo_el(col, n, 'frente', lam['frente'], f_out)
        estampar_solo_el(col, n, 'espalda', lam['espalda'], e_out)
    return {'frente': Image.open(f_out).convert('RGB'), 'espalda': Image.open(e_out).convert('RGB'),
            'pf': pts[f"frente-{lam['frente']}"]['m'], 'pe': pts[f"espalda-{lam['espalda']}"]['m'],
            'pose_tela': f"espalda-{lam['espalda']}"}


# ---------------------------------------------------------------- diseño 'cs' (CONSTRUCTED SPIRITS, aprobado)

def componer_cs(col, n, t):
    c = ct.COLECCIONES[col]
    titulo = c['nombres'][n].replace('-', ' ').upper()
    lienzo = LP.fondo()
    d = ImageDraw.Draw(lienzo)
    LP.sombra(lienzo, M, M, BW, BH)
    lienzo.paste(recorte(t['espalda'], t['pe'], BW, BH, 1.5, 0.1), (M, M))
    LP.sombra(lienzo, CX, M, CW, FH)
    lienzo.paste(recorte(t['frente'], t['pf'], CW, FH, 1.25, 0.2), (CX, M))
    LP.sombra(lienzo, CX, MY, CW, MH)
    lienzo.paste(escudo_ampliado(col, n, t['pose_tela'], t['pe']), (CX, MY))

    fl = LP.bah(30, 'SemiBold SemiCondensed')
    LP.spaced(d, (M, M + BH + 24), 'ESPALDA  ·  30 × 38 CM', fl, LP.GR)
    LP.spaced(d, (CX, MY + MH + 24), 'FRENTE · ESCUDO  9 × 9 CM', fl, LP.GR)
    ty = M + BH + 100
    wm = LP.wordmark(92)
    max_w = W - 2 * M - wm.width - 80
    sz = 190
    while d.textlength(titulo, font=LP.bah(sz)) > max_w:
        sz -= 6
    d.text((M - 4, ty + (190 - sz) // 2), titulo, font=LP.bah(sz), fill=LP.CH)
    d.text((M, ty + 210), c['frases'][n], font=LP.bah(46, 'Regular'), fill=LP.GR)
    lienzo.paste(wm, (W - M - wm.width, ty + 42), wm)
    fh2 = LP.bah(30, 'SemiBold SemiCondensed')
    tw = d.textlength('HAZLO TUYO', font=fh2) + 4 * 9
    LP.spaced(d, (W - M - tw, ty + 146), 'HAZLO TUYO', fh2, LP.GR)
    return lienzo


# ---------------------------------------------------------------- diseño 'orbita' (NO GRAVITY)

NG_FONTS = ct.RAIZ / 'recursos/colecciones/no-gravity/campana/piezas-fuente/fonts'
NG_SET = ct.RAIZ / 'api/public/uploads/designs/no-gravity-collection-02-escenario-1798155120.jpg'
TINTA, ACENTO, ANILLO, NOCHE = (35, 28, 24), (166, 58, 18), (107, 78, 240), (23, 19, 43)
NOTA = (104, 86, 72)          # tinta rebajada para las notas de ficha técnica


def unb(sz, peso=700):
    f = ImageFont.truetype(str(NG_FONTS / 'Unbounded.ttf'), sz)
    f.set_variation_by_axes([peso])
    return f


def iserif(sz):
    return ImageFont.truetype(str(NG_FONTS / 'InstrumentSerif-Italic.ttf'), sz)


def ancho_espaciado(d, t, f, tr):
    return sum(d.textlength(ch, font=f) for ch in t) + tr * (len(t) - 1)


def espaciado(d, x, y, t, f, fill, tr):
    for ch in t:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tr


def micro(d, xy, t, sz=30, fill=TINTA, anillo=True, centro=False, peso=500):
    """Microtexto en mayúsculas espaciadas (Unbounded 500), con el anillo violeta de firma delante."""
    f = unb(sz, peso)
    tr = sz * 0.24
    r = sz * 0.36
    pre = (2 * r + sz * 0.6) if anillo else 0
    w = pre + ancho_espaciado(d, t, f, tr)
    x, y = xy
    if centro:
        x -= w / 2
    if anillo:
        cy = y + sz * 0.62
        d.ellipse([x, cy - r, x + 2 * r, cy + r], outline=ANILLO, width=max(3, int(sz * 0.11)))
    espaciado(d, x + pre, y, t, f, fill, tr)
    return w


def fondo_set():
    """La pared limpia del set de la sesión (arena), llevada a 4:5."""
    im = Image.open(NG_SET).convert('RGB')
    x0, w = 1440, 1224
    im = im.crop((x0, 0, x0 + w, int(w * H / W))).resize((W, H), Image.LANCZOS)
    return im.filter(ImageFilter.GaussianBlur(1.2))


def flotar(lienzo, img, cx, cy, ang, piso_y, sombra_k=1.0, mascara=None):
    """Pega img centrada en (cx, cy), girada ang°, con sombra pegada blanda y una sombra en el piso que no la toca."""
    rgba = img.convert('RGBA')
    if mascara is not None:
        rgba.putalpha(mascara)
    pad = 6
    base = Image.new('RGBA', (rgba.width + 2 * pad, rgba.height + 2 * pad), (0, 0, 0, 0))
    base.paste(rgba, (pad, pad))
    rot = base.rotate(ang, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - rot.width / 2), int(cy - rot.height / 2)
    a = rot.getchannel('A')
    # sombra en el piso: elipse muy suave, separada de la pieza (está en el aire)
    sw = rot.width * 0.7
    s = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(s).ellipse([cx - sw / 2, piso_y - 30, cx + sw / 2, piso_y + 30], fill=int(118 * sombra_k))
    lienzo.paste(Image.new('RGB', lienzo.size, (92, 70, 52)), (0, 0), s.filter(ImageFilter.GaussianBlur(44)))
    # sombra pegada: abajo y blanda, como la luz de lado del set
    s = Image.new('L', lienzo.size, 0)
    s.paste(a.point(lambda v: int(v * 0.4 * sombra_k)), (x + 24, y + 52))
    lienzo.paste(Image.new('RGB', lienzo.size, (70, 52, 40)), (0, 0), s.filter(ImageFilter.GaussianBlur(38)))
    lienzo.paste(rot, (x, y), rot)
    return (x, y, x + rot.width, y + rot.height)


class Orbita:
    """Elipse girada que se dibuja en dos mitades: la de atrás antes de las piezas, la de adelante después."""

    def __init__(self, cx, cy, rx, ry, ang, ancho=5, color=ANILLO):
        self.cx, self.cy, self.rx, self.ry, self.ang = cx, cy, rx, ry, math.radians(ang)
        self.ancho, self.color = ancho, color

    def punto(self, t):
        x, y = self.rx * math.cos(t), self.ry * math.sin(t)
        c, s = math.cos(self.ang), math.sin(self.ang)
        return self.cx + x * c - y * s, self.cy + x * s + y * c

    def dibujar(self, lienzo, adelante, satelite=None):
        k = 3
        capa = Image.new('L', (lienzo.width * k, lienzo.height * k), 0)
        d = ImageDraw.Draw(capa)
        tramo = []
        for i in range(1441):
            t = i * 2 * math.pi / 1440
            if (math.sin(t) >= 0) == adelante:   # sin(t) >= 0: la mitad de abajo, que pasa por delante
                p = self.punto(t)
                tramo.append((p[0] * k, p[1] * k))
            elif tramo:
                d.line(tramo, fill=255, width=self.ancho * k, joint='curve')
                tramo = []
        if tramo:
            d.line(tramo, fill=255, width=self.ancho * k, joint='curve')
        if satelite is not None:   # el satélite va siempre a la vista
            sx, sy = self.punto(satelite)
            r = self.ancho * 3.2 * k
            d.ellipse([sx * k - r, sy * k - r, sx * k + r, sy * k + r], fill=255)
        capa = capa.resize(lienzo.size, Image.LANCZOS)
        lienzo.paste(Image.new('RGB', lienzo.size, self.color), (0, 0), capa)


def circulo(d_px):
    k = 4
    m = Image.new('L', (d_px * k, d_px * k), 0)
    ImageDraw.Draw(m).ellipse([0, 0, d_px * k - 1, d_px * k - 1], fill=255)
    return m.resize((d_px, d_px), Image.LANCZOS)


def nota(d, x, y, linea1, linea2, alinear='izq'):
    """Nota de ficha técnica: raya fina + dos líneas de microtexto."""
    f1, f2 = unb(24, 600), unb(24, 400)
    w = max(ancho_espaciado(d, linea1, f1, 5.5), ancho_espaciado(d, linea2, f2, 5.5))
    x0 = x if alinear == 'izq' else x - w
    lx = x0 if alinear == 'izq' else x - 70
    d.line([(lx, y), (lx + 70, y)], fill=NOTA, width=2)
    espaciado(d, x0, y + 22, linea1, f1, TINTA, 5.5)
    espaciado(d, x0, y + 60, linea2, f2, NOTA, 5.5)


def texto_centrado(d, y, t, f, fill, max_w):
    while d.textlength(t, font=f) > max_w:
        f = f.font_variant(size=f.size - 4)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=fill)
    return f


def pie(lienzo, d):
    """Pie: la colección a la izquierda, TOCLEX · HAZLO TUYO a la derecha."""
    micro(d, (M + 40, 2540), 'COLLECTION 02', sz=26, fill=NOTA)
    wm = LP.wordmark(74)
    lienzo.paste(wm, (W - M - 40 - wm.width, 2474), wm)
    f = unb(22, 500)
    tw = ancho_espaciado(d, 'HAZLO TUYO', f, 9.5)
    espaciado(d, W - M - 40 - tw, 2570, 'HAZLO TUYO', f, TINTA, 9.5)


def piezas_ng(col, n, t, esp_wh, fre_wh, dp):
    esp = recorte(t['espalda'], t['pe'], *esp_wh, 1.45, 0.12)
    esp = esp.filter(ImageFilter.UnsharpMask(radius=2.2, percent=45, threshold=2))   # se amplía ~3×: que no se vea blanda
    fre = recorte(t['frente'], t['pf'], *fre_wh, 1.3, 0.24, 0.1)
    planeta = escudo_ampliado(col, n, t['pose_tela'], t['pe'], dp, dp, caja_k=0.56, franja=0.42)
    return esp, fre, planeta


def componer_orbita(col, n, t):
    """NO GRAVITY: lo de todos los días que pierde la gravedad. Sobre la pared del set (arena), centrado como la
    portada de un libro de bolsillo. Arriba el aire y la firma (anillo + NO GRAVITY). La espalda, que es lo que se
    vende, flota grande (≈ 60 % del ancho) y baja hasta casi tocar el nombre, con su sombra blanda en el piso justo
    debajo, sin tocarla. El frente flota arriba a la derecha, completo, y el escudo es un planeta de tela negra que se
    cruza con el borde de la espalda para hacer grupo. Una órbita violeta fina, siempre por detrás (nunca encima del
    arte), enlaza las tres tomas. Las medidas van como notas pequeñas de ficha técnica junto a su toma. Abajo el
    nombre en Unbounded y la frase en Instrument Serif itálica mandarina; al pie la colección y TOCLEX · HAZLO TUYO."""
    c = ct.COLECCIONES[col]
    titulo = c['nombres'][n].replace('-', ' ').upper()
    lienzo = fondo_set()
    d = ImageDraw.Draw(lienzo)
    micro(d, (W / 2, 140), 'NO GRAVITY', sz=30, centro=True)

    esp, fre, planeta = piezas_ng(col, n, t, (1300, 1610), (500, 610), 700)
    piso = 2090
    orb = Orbita(1090, 1270, 1050, 250, -12, ancho=6)
    orb.dibujar(lienzo, adelante=False, satelite=math.pi + 0.05)
    orb.dibujar(lienzo, adelante=True)
    bf = flotar(lienzo, fre, 1790, 680, 4.0, piso - 70, 0.55)
    be = flotar(lienzo, esp, 780, 1180, -1.6, piso)
    bp = flotar(lienzo, planeta, 1730, 1560, 0, piso + 6, 0.8, mascara=circulo(planeta.width))

    nota(d, bf[2] - 20, bf[3] + 14, 'FRENTE', 'PECHO IZQUIERDO', alinear='der')
    nota(d, be[0] + 30, be[3] + 18, 'ESPALDA', '30 × 38 CM')
    nota(d, bp[2] - 10, bp[3] + 28, 'ESCUDO', '9 × 9 CM', alinear='der')

    ft = texto_centrado(d, 2168, titulo, unb(150, 700), TINTA, W - 2 * 170)
    texto_centrado(d, 2168 + ft.size + 30, c['frases'][n], iserif(92), ACENTO, W - 2 * 150)
    pie(lienzo, d)
    return lienzo


DISENOS = {'cs': componer_cs, 'orbita': componer_orbita}


def hacer(col, n):
    c = ct.COLECCIONES[col]
    slug = f"{n:02d}-{c['nombres'][n]}"
    lienzo = DISENOS[c['lamina'].get('diseno', 'cs')](col, n, tomas(col, n))
    out = ct.carpeta(col) / 'laminas-prenda'
    out.mkdir(exist_ok=True)
    lienzo.save(out / f'{slug}-prenda-4x5.jpg', quality=92)
    print('listo', slug)


if __name__ == '__main__':
    import shutil
    col = sys.argv[1] if len(sys.argv) > 1 else ''
    if col not in ct.COLECCIONES or 'lamina' not in ct.COLECCIONES[col]:
        raise SystemExit('uso: python -I laminas_tela.py <col> [NN ...]  (col con "lamina" y "frases" en colecciones_tela.py)')
    for n in [int(x) for x in sys.argv[2:]] or list(ct.COLECCIONES[col]['nombres']):
        hacer(col, n)
    shutil.rmtree(TMP, ignore_errors=True)
