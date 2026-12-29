"""Assets de los reels v2 de CONSTRUCTED SPIRITS (mármol), sin créditos. Sale en public/cs/v2/.

  python -I tools/cs_v2_assets.py [NN ...]

Por diseño (desde el arte APROBADO de la BD, con la misma técnica de la lámina v2):
  tomas/NN-espalda.jpg  espalda estampada de Mateo (pose A), del cuello al ruedo, 1200x1560
  tomas/NN-frente.jpg   frente estampado, 900x1083
  escudo/NN.png         escudo estampado en tela negra real, en su círculo (alfa), 720
  arte/NN-espalda.png   arte aprobado de la espalda recortado a su caja (lado mayor 1800)
  arte/NN-frente.png    arte del escudo (lado mayor 900)
  ficha/NN.jpg          ficha v2 1:1 (copia)
  zoom/NN-espalda.jpg, zoom/NN-frente.jpg, color/NN-<color>-espalda.jpg  (copias de productos/)
Comunes: marmol.jpg (textura procedural de Carrara con vetas grafito), hero-4x5.jpg, hero-16x9.jpg.
"""
import shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

RAIZ = Path('D:/laragon/www/project-marketplace')
TOOL = RAIZ / 'recursos/colecciones/herramientas-fotos'
sys.path.insert(0, str(TOOL))
import laminas_prenda_v2 as V  # noqa: E402

OUT = Path('D:/Remotion/toclex/public/cs/v2')
SEED = RAIZ / 'api/database/seeders/data/toclex/colecciones/constructed-spirits'
FICHAS = RAIZ / 'recursos/colecciones/constructed-spirits/campana/pruebas/ficha-v2'
V.TMP = OUT / '_tmp'


def marmol(w=2048, h=2048, semilla=5):
    rng = np.random.default_rng(semilla)
    def ruido(esc):
        g = rng.random((h // esc + 2, w // esc + 2)).astype(np.float32)
        return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w + 2 * esc, h + 2 * esc), Image.BICUBIC), np.float32)[esc:esc + h, esc:esc + w] / 255
    turb = sum(ruido(e) * a for e, a in ((512, 1.0), (256, 0.5), (128, 0.25), (64, 0.12), (24, 0.05)))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    base = np.full((h, w), 0.0, np.float32)
    for ang, k, amp, peso, ancho in ((0.62, 1 / 260, 7.5, 1.0, 0.035), (-0.9, 1 / 410, 6.0, 0.55, 0.02), (1.3, 1 / 170, 9.0, 0.35, 0.015)):
        t = (xx * np.cos(ang) + yy * np.sin(ang)) * k + turb * amp
        v = np.abs(np.sin(t * np.pi))
        base = np.maximum(base, peso * np.exp(-(v / ancho) ** 1.3))
    nube = ruido(300) * 0.6 + ruido(90) * 0.3 + ruido(30) * 0.1
    lum = 236 - 16 * nube - 120 * base
    col = np.stack([lum, lum - 2, lum - 5], -1)
    col += rng.normal(0, 1.6, (h, w, 1))
    im = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    im.save(OUT / 'marmol.jpg', quality=90)


def lado(im, m):
    k = m / max(im.size)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) if k < 1 else im


def diseno(n):
    fre, esp, arte_frente = V.tomas(n)
    V.recorte(esp, *V.RECORTE_ESPALDA, 1200, 1560).filter(ImageFilter.UnsharpMask(radius=1.2, percent=28, threshold=3)).save(OUT / f'tomas/{n:02d}-espalda.jpg', quality=92)
    V.recorte(fre, *V.RECORTE_FRENTE, 900, 1083).save(OUT / f'tomas/{n:02d}-frente.jpg', quality=92)
    e = V.escudo(arte_frente, n, 720).convert('RGBA'); e.putalpha(V.circulo(720)); e.save(OUT / f'escudo/{n:02d}.png')
    fr, es = (RAIZ / 'api/public' / x.lstrip('/') for x in V.L.arte_bd(n))
    for p, nombre, m in ((es, 'espalda', 1800), (fr, 'frente', 900)):
        a = Image.open(p).convert('RGBA'); a = a.crop(a.getchannel('A').getbbox())
        lado(a, m).save(OUT / f'arte/{n:02d}-{nombre}.png', optimize=True)
    shutil.copy(next(FICHAS.glob(f'{n:02d}-*-1-ficha.jpg')), OUT / f'ficha/{n:02d}.jpg')
    for k in ('espalda', 'frente'):
        shutil.copy(SEED / f'productos/{n:02d}-modelo-{k}-zoom.jpg', OUT / f'zoom/{n:02d}-{k}.jpg')
    for c in SEED.glob(f'productos/{n:02d}-*-espalda.jpg'):
        if 'modelo' not in c.name:
            shutil.copy(c, OUT / f'color/{c.name}')
    print('listo', n)


if __name__ == '__main__':
    for d in ('tomas', 'escudo', 'arte', 'ficha', 'zoom', 'color', '_tmp'):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    nums = [int(x) for x in sys.argv[1:]]
    if not nums:
        marmol()
        for k in ('4x5', '16x9'):
            shutil.copy(SEED / f'imagen-principal-{k}.jpg', OUT / f'hero-{k}.jpg')
    for n in nums or range(1, 13):
        diseno(n)
    shutil.rmtree(OUT / '_tmp', ignore_errors=True)
