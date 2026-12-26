"""Lámina «Prenda · diseño completo» (4:5, 2160×2700) de cada diseño, para las colecciones de colecciones_tela.py.
No gasta créditos.

  python -I laminas_tela.py ng [NN ...]      (sin números: los 12)

Usa el mismo diseño de lámina que CONSTRUCTED SPIRITS (laminas_prenda.py, aprobado por el dueño):
- la espalda grande y el frente arriba a la derecha, con el modelo de él de pie en la pose que dice
  COLECCIONES[col]['lamina'], estampado siguiendo la tela con la ubicación que el dueño guardó en el editor;
- debajo, el escudo ampliado sobre tela negra real de esa misma sesión;
- abajo, el nombre, la frase en español y TOCLEX · HAZLO TUYO.
Los recortes salen de los puntos de la camiseta (puntos.json), no de números a ojo.
Salen en <colección>/laminas-prenda/NN-slug-prenda-4x5.jpg.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import colecciones_tela as ct  # noqa: E402
import laminas_prenda as LP  # noqa: E402  (diseño de la lámina: fondo, sombra, letras, marca)

W, H, M, BW, BH, CX, CW, FH, MY, MH = LP.W, LP.H, LP.M, LP.BW, LP.BH, LP.CX, LP.CW, LP.FH, LP.MY, LP.MH
TMP = TOOL / '_tmp_laminas_tela'


def recorte(foto, p, w, h, ancho_k, arriba_k):
    """Recorte del torso por sus puntos: centro entre las axilas, ancho = ancho_k × axila a axila."""
    ax = p['axila_d'][0] - p['axila_i'][0]
    cx = (p['axila_i'][0] + p['axila_d'][0]) / 2
    ancho = ax * ancho_k
    top = p['cuello'][1] - ax * arriba_k
    alto = ancho * h / w
    return foto.crop((int(cx - ancho / 2), int(top), int(cx + ancho / 2), int(top + alto))).resize((w, h), Image.LANCZOS)


def tela_lisa(col, pose, p):
    """Tela negra real: la espalda lisa de él (foto sin estampar) bajo el arte, entre las axilas y el ruedo."""
    base = Image.open(ct.poses(col) / f'{pose}-2k.jpg').convert('RGB')
    ax = p['axila_d'][0] - p['axila_i'][0]
    ancho = ax * 0.3                                   # el panel es alto (≈ 1:2,2): franja angosta del centro
    x0 = (p['axila_i'][0] + p['axila_d'][0]) / 2 - ancho / 2
    y0 = max(p['axila_i'][1], p['axila_d'][1]) + ax * 0.04
    alto = min(ancho * MH / CW, min(p['ruedo_i'][1], p['ruedo_d'][1]) - ax * 0.06 - y0)   # sin llegar al ruedo
    ancho = alto * CW / MH; x0 = (p['axila_i'][0] + p['axila_d'][0]) / 2 - ancho / 2
    t = base.crop((int(x0), int(y0), int(x0 + ancho), int(y0 + alto)))
    import numpy as np
    t = t.resize((CW * 2, MH * 2), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(t).astype(np.float32) + np.random.default_rng(7).normal(0, 2.2, (t.height, t.width, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def escudo_ampliado(col, n, pose, p):
    TMP.mkdir(exist_ok=True)
    frente = ct.arte(col, n)['frente']
    tela, out = TMP / 'tela.jpg', TMP / f'escudo-{n}.jpg'
    t = tela_lisa(col, pose, p)
    t.save(tela, quality=95)
    caja = int(t.width * 0.7)
    art = Image.open(frente)
    art = art.crop(art.getchannel('A').getbbox())
    alto = caja * art.height / art.width if art.width >= art.height else caja
    top = int((t.height - min(alto, caja)) / 2)
    subprocess.run([sys.executable, '-I', str(TOOL / 'estampar.py'), str(tela), str(frente), str(out), 'caja',
                    str(t.width // 2), str(top), str(caja), str(caja), '--k', '1', '--nitidez', '0.8', '--pliegues', '0.6'],
                   check=True, stdout=subprocess.DEVNULL)
    return Image.open(out).convert('RGB').resize((CW, MH), Image.LANCZOS)


def estampar_solo_el(col, n, lado, pose_letra, salida):
    """El diseño n sobre él (m) en la pose pedida, con su ubicación guardada para esa pose."""
    c = ct.COLECCIONES[col]
    viejo = ct.combo
    # la lámina usa su propia pose; la ubicación guardada es por diseño y lado (en cm de tela)
    ct.combo = lambda col_, n_: pose_letra * 2
    try:
        return ct.estampar(col, n, lado, salida, solo=['m'])
    finally:
        ct.combo = viejo


def hacer(col, n):
    c = ct.COLECCIONES[col]
    lam = c['lamina']
    slug = f"{n:02d}-{c['nombres'][n]}"
    titulo = c['nombres'][n].replace('-', ' ').upper()
    TMP.mkdir(exist_ok=True)
    pts = ct.puntos(col)
    f_out, e_out = TMP / 'frente.jpg', TMP / 'espalda.jpg'
    estampar_solo_el(col, n, 'frente', lam['frente'], f_out)
    estampar_solo_el(col, n, 'espalda', lam['espalda'], e_out)
    pf, pe = pts[f"frente-{lam['frente']}"]['m'], pts[f"espalda-{lam['espalda']}"]['m']

    lienzo = LP.fondo()
    d = ImageDraw.Draw(lienzo)
    LP.sombra(lienzo, M, M, BW, BH)
    lienzo.paste(recorte(Image.open(e_out).convert('RGB'), pe, BW, BH, 1.5, 0.1), (M, M))
    LP.sombra(lienzo, CX, M, CW, FH)
    lienzo.paste(recorte(Image.open(f_out).convert('RGB'), pf, CW, FH, 1.25, 0.2), (CX, M))
    LP.sombra(lienzo, CX, MY, CW, MH)
    lienzo.paste(escudo_ampliado(col, n, f"espalda-{lam['espalda']}", pe), (CX, MY))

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
