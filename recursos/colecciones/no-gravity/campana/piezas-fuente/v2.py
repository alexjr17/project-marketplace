"""Salida v2 de la campaña NO GRAVITY (revisión del 2026-12-29, INVENTARIO-RECURSOS.md). Sin créditos: solo PIL.

Qué hace:
1. Copia a ../salida-v2/ todo lo que hoy está bien en la carpeta del seeder (sin las carpetas reel-*).
2. Rehace, desde las fotos originales de la base (NN-modelo-<lado>.jpg, 1790x2238):
   - Marketplace, 3-frente (12): pose A (01, 04, 07, 10) la pareja completa con la mano levantada dentro del
     cuadro; pose B (02, 05, 08, 11) Samuel solo, de pecho para arriba (Sara sentada no entra sin cortarse);
     pose C (03, 06, 09, 12) Sara sola en el salto, de pecho para arriba (su mano roza el brazo de Samuel).
   - Catálogo y Marketplace, 2-espalda (24): la pareja que señala (01, 06, 08, 12) con el dedo dentro del
     cuadro; las demás, el mismo acercamiento de la lámina. Logo oficial con el color que se lee sobre lo que
     tiene debajo (claro sobre la camiseta negra).
   - Lookbook: 06 (pose B a cuerpo entero, la pareja completa con la luna y el pedestal) y los cuadros con el
     dedo o el puño cortado arriba (02, 05, 08, 10) y la 04 (manos de Sara cortadas).
3. Escribe ../salida-v2/recursos.json con los títulos exactos de plan-app-propuesto.json; los reels quedan
   como están en el recursos.json del seeder.

El eslogan sale de api/database/seeders/data/toclex/brand.php ('slogan'), en mayúsculas.
python v2.py
"""
import json, os, re, shutil
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = 'D:/laragon/www/project-marketplace/'
NG = ROOT + 'api/database/seeders/data/toclex/colecciones/no-gravity/'
SRC = NG + 'campana/'
OUT = os.path.normpath(os.path.join(HERE, '..', 'salida-v2')).replace('\\', '/') + '/'
BRAND = ROOT + 'web/public/brand/'
IMG = HERE + '/img/'
LIM = 600 * 1024

SL = {1: 'let-it-float', 2: 'space-siesta', 3: 'from-here', 4: 'floating-town', 5: 'the-visitor', 6: 'long-distance',
      7: 'golazo', 8: 'star-fisher', 9: 'ride-the-ring', 10: 'tinto', 11: 'made-it-work', 12: 'windows-down'}
POSE_F = {n: 'A' if n in (1, 4, 7, 10) else 'B' if n in (2, 5, 8, 11) else 'C' for n in SL}
PAREJA_E = {1, 6, 8, 12}   # espaldas con la pareja de pie (él señala arriba)

# Cajas medidas a mano sobre las fotos (las tres poses del frente son la misma foto en cada grupo de cuatro)
FRENTE_11 = {'A': (350, 70, 1480, 1200),    # puño en y~125, pareja x 470-1360
             'B': (345, 330, 975, 960),     # Samuel x 470-952; el pelo de Sara empieza en x~980, y>=960
             'C': (348, 165, 1048, 865)}    # Sara; el hombro de Samuel empieza en x~1080, y>=800; su mano, y>=895
ESPALDA_PAREJA = {'11': (388, 200, 1448, 1260), '45': (398, 205, 1438, 1505)}  # dedo en y~265, x 465-1370
FRENTE_45 = {'A': (415, 70, 1415, 1320),
             'B': (190, 130, 1790, 2130),   # cuerpo entero: Samuel de pie, Sara sentada con los pies dentro
             'C': (100, 40, 1790, 2152)}     # casi la foto entera (lookbook 04)


def slogan():
    txt = open(ROOT + 'api/database/seeders/data/toclex/brand.php', encoding='utf-8').read()
    m = re.search(r"'slogan'\s*=>\s*'([^']*)'", txt)
    return (m.group(1) if m else 'Hazlo tuyo').upper()


SLOGAN = slogan()
FONT = os.path.join(HERE, 'fonts', 'Unbounded.ttf')


def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for q in (90, 88, 85, 82, 79):
        b = BytesIO()
        im.convert('RGB').save(b, 'JPEG', quality=q, optimize=True, progressive=True)
        if b.tell() <= LIM:
            break
    open(path, 'wb').write(b.getvalue())


def crop(src, box, size):
    im = Image.open(src).convert('RGB')
    c = im.crop(box)
    scale = size[0] / c.width
    c = c.resize(size, Image.LANCZOS)
    if scale > 1.25:   # recorte ampliado: devolverle el filo a la tela y al estampado sin halos
        c = c.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=2))
    return c


def logo(im, right=56, bottom=48, force=None, top=None):
    """Logo oficial (PNG de web/public/brand) + eslogan debajo, alineados a la derecha, como LG(right=56, bottom=48)
    del lote HTML. El color sale de lo que hay debajo: claro sobre oscuro, oscuro sobre claro."""
    S = 4
    lg_h = 30
    W, H = im.size
    # bloque: logo (alto 30) + 8 px + eslogan 10.5 px con espaciado .42em
    font = ImageFont.truetype(FONT, int(10.5 * S))
    try:
        font.set_variation_by_axes([500])
    except Exception:
        pass
    track = 0.42 * 10.5 * S
    widths = [font.getlength(ch) for ch in SLOGAN]
    tw = sum(widths) + track * (len(SLOGAN) - 1)
    src_l = Image.open(BRAND + 'toclex-logo.png')
    lw = round(lg_h * src_l.width / src_l.height)
    bw = max(lw, round(tw / S))
    bh = lg_h + 8 + 11
    x1 = W - right
    y1 = H - bottom if top is None else top + bh
    x0, y0 = x1 - bw, y1 - bh
    zona = im.crop((max(0, x0 - 10), max(0, y0 - 10), min(W, x1 + 10), min(H, y1 + 10))).convert('L')
    light = force if force is not None else ImageStat.Stat(zona).mean[0] < 118
    f = 'toclex-logo-light.png' if light else 'toclex-logo.png'
    col = (244, 238, 223, 255) if light else (35, 28, 24, 255)
    l = Image.open(BRAND + f).convert('RGBA').resize((lw, lg_h), Image.LANCZOS)
    im.paste(l, (x1 - lw, y0), l)
    t = Image.new('RGBA', (round(tw) + 8, int(14 * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    x = 0
    for ch, w in zip(SLOGAN, widths):
        d.text((x, 0), ch, font=font, fill=col)
        x += w + track
    t = t.resize((t.width // S, t.height // S), Image.LANCZOS)
    im.paste(t, (x1 - round(tw / S), y0 + lg_h + 8), t)
    return im, light


log = []


def hecho(rel, im, nota):
    save(im, OUT + rel)
    log.append((rel, nota))


# 1. copiar todo lo que está bien (sin reels)
for dp, dn, fn in os.walk(SRC):
    rel = os.path.relpath(dp, SRC).replace('\\', '/')
    if rel.split('/')[0].startswith('reel-'):
        continue
    for f in fn:
        if f == 'recursos.json':
            continue
        dst = OUT + ('' if rel == '.' else rel + '/') + f
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(dp, f), dst)

# 2a. espaldas (catálogo y Marketplace) con logo
for n in SL:
    base = f'{n:02d}-{SL[n]}'
    if n in PAREJA_E:
        im = crop(NG + f'{n:02d}-modelo-espalda.jpg', ESPALDA_PAREJA['11'], (1080, 1080))
        nota = 'pareja completa, el dedo dentro del cuadro'
    else:
        im = Image.open(IMG + f'{n:02d}-mod-espalda-11.jpg').convert('RGB')
        nota = 'acercamiento de la espalda'
    for carpeta in ('catalogo-de-whatsapp', 'marketplace-y-grupos-de-facebook'):
        # en la pareja, abajo a la derecha está el jean de Sara: el logo sube a la pared, arriba a la derecha
        out, light = logo(im.copy(), top=52) if n in PAREJA_E else logo(im.copy())
        hecho(f'{carpeta}/{base}-2-espalda.jpg', out, nota + (' · logo claro' if light else ' · logo oscuro'))

# 2b. frentes de Marketplace
for n in SL:
    p = POSE_F[n]
    im = crop(NG + f'{n:02d}-modelo-frente.jpg', FRENTE_11[p], (1080, 1080))
    # retrato de uno solo: abajo a la derecha quedan el brazo y la camiseta; el logo va arriba, sobre la pared
    out, light = logo(im) if p == 'A' else logo(im, top=52)
    nota = {'A': 'pareja completa, el puño dentro', 'B': 'Samuel solo, pecho arriba', 'C': 'Sara sola, pecho arriba'}[p]
    hecho(f'marketplace-y-grupos-de-facebook/{n:02d}-{SL[n]}-3-frente.jpg', out, nota + (' · logo claro' if light else ' · logo oscuro'))

# 2c. lookbook (sin logo: va sin logo en la carpeta actual, salvo la portada)
LB = 'lookbook-de-la-sesion/'
hecho(LB + '02-let-it-float-frente.jpg', crop(NG + '01-modelo-frente.jpg', FRENTE_45['A'], (1080, 1350)), 'pareja, el puño dentro')
hecho(LB + '08-floating-town-frente.jpg', crop(NG + '04-modelo-frente.jpg', FRENTE_45['A'], (1080, 1350)), 'pareja, el puño dentro')
hecho(LB + '05-star-fisher-espalda.jpg', crop(NG + '08-modelo-espalda.jpg', ESPALDA_PAREJA['45'], (1080, 1350)), 'pareja, el dedo dentro')
hecho(LB + '10-windows-down-espalda.jpg', crop(NG + '12-modelo-espalda.jpg', ESPALDA_PAREJA['45'], (1080, 1350)), 'pareja, el dedo dentro')
hecho(LB + '06-space-siesta-frente.jpg', crop(NG + '02-modelo-frente.jpg', FRENTE_45['B'], (1080, 1350)), 'pareja a cuerpo entero con la luna')
# 04 LONG DISTANCE frente (pose C): la mano de Sara toca el brazo de Samuel, así que ningún recorte de uno solo
# queda limpio; va la foto entera (ya es 4:5): Sara en el aire sobre el pedestal, Samuel con el tinto, la luna
hecho(LB + '04-long-distance-frente.jpg', crop(NG + '06-modelo-frente.jpg', (100, 40, 1790, 2152), (1080, 1350)), 'foto entera: Sara en el aire, sin cortes')

# 3. recursos.json con los títulos del plan
plan = json.load(open(os.path.join(HERE, '..', 'plan-app-propuesto.json'), encoding='utf-8'))
actual = json.load(open(SRC + 'recursos.json', encoding='utf-8'))['pieces']
titles = [x['title'] for x in plan['pieces']]
por_titulo = {x['title']: x for x in actual}
faltan = [t for t in titles if t not in por_titulo]
sobran = [t for t in por_titulo if t not in titles]
assert not faltan and not sobran, (faltan, sobran)
pieces = []
for t in titles:
    pz = por_titulo[t]
    for a in pz['assets']:
        if not a['file'].startswith('reel-'):
            assert os.path.exists(OUT + a['file']), a['file']
    pieces.append(pz)
json.dump({'pieces': pieces}, open(OUT + 'recursos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(len(pieces), 'piezas en recursos.json,', sum(len(p['assets']) for p in pieces), 'archivos')
print('log:')
for r, nn in log:
    print(' ', r, '·', nn)
json.dump({'log': log}, open(os.path.join(HERE, 'v2-log.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
