"""Ficha 1:1 del catálogo de WhatsApp y de Marketplace de CONSTRUCTED SPIRITS, sin créditos.

  python -I ficha_v2.py [NN ...]        (sin números: los 12)  → ../pruebas/ficha-v2/NN-slug-1-ficha.jpg

Es la misma estructura de la lámina «Prenda» v2 aprobada (herramientas-fotos/laminas_prenda_v2.py), más el texto
de venta, igual que el catálogo de NO GRAVITY repite su lámina con texto:
  - espalda grande a la izquierda, frente arriba a la derecha y escudo completo en su círculo de tela, con el halo
    de semitono cobalto detrás;
  - la veta de mármol grafito cruza por detrás de las tomas y se vuelve lima al llegar al escudo (une el pecho con
    su escudo, como la órbita en NO GRAVITY);
  - texto: sello lima con el número, nombre, frase del diseño, colores reales de la tienda, «CAMISETA UNISEX ·
    TALLAS S A XL», logo y eslogan. Sin rótulos técnicos (nada de 30 × 38 cm ni 9 × 9 cm: eso es de la lámina).
El eslogan sale de la base (settings.general_settings.slogan), no va fijo.
Usa las mismas tomas estampadas de la lámina v2 (pose A de Mateo y el escudo en alta sobre tela real).
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
TOOL = HERE.parents[2] / 'herramientas-fotos'
sys.path.insert(0, str(TOOL))
import laminas_prenda_v2 as V  # noqa: E402

S = 2                      # se arma a 2160 y se entrega a 1080
W = H = 1080 * S
V.W, V.H = W, H            # la veta y el fondo de la lámina trabajan sobre este lienzo
V.TMP = HERE / '_tmp_ficha'  # carpeta temporal propia (no la de laminas_prenda_v2)
OUT = HERE.parent / 'pruebas' / 'ficha-v2'

# n: (frase, colores además de negro, en el orden de la tienda)
DIS = {
    1: ('Nadie firma por ti.', ['Blanco', 'Beige', 'Vinotinto']),
    2: ('Subir es disciplina.', ['Blanco', 'Azul Marino', 'Beige']),
    3: ('Ves lo que otros no ven.', ['Blanco', 'Beige', 'Vinotinto']),
    4: ('La fuerza que no grita.', ['Blanco', 'Beige', 'Vinotinto']),
    5: ('Soy de aquí.', ['Blanco', 'Azul Marino', 'Beige']),
    6: ('En proceso, y está bien.', ['Blanco', 'Azul Marino', 'Beige']),
    7: ('Mis límites los pongo yo.', ['Blanco', 'Azul Marino', 'Beige']),
    8: ('Más fuerte por la cicatriz.', ['Blanco', 'Azul Marino', 'Beige']),
    9: ('Nadie se construye solo.', ['Blanco', 'Azul Marino', 'Beige']),
    10: ('Cuando decido, se nota.', ['Blanco', 'Beige', 'Vinotinto']),
    11: ('Salta sin esperar permiso.', ['Blanco', 'Beige', 'Vinotinto']),
    12: ('Voy por más.', ['Blanco', 'Beige', 'Vinotinto']),
}
NOMBRE = {1: 'THE SIGNATURE', 2: 'ASCEND', 3: 'THE WATCHER', 4: 'THE GUARDIAN', 5: 'ROOTED', 6: 'UNFINISHED',
          7: 'BOUNDARY', 8: 'MENDED', 9: 'KINDRED', 10: 'SIGNAL', 11: 'LEAP', 12: 'HORIZON'}

# geometría (a 2160): centro x, centro y, ancho, alto, giro
ESP = (650, 1225, 1010, 1313, -1.4)
FRE = (1640, 735, 470, 566, 3.0)
ESC = (1660, 1400, 560)


def eslogan():
    q = "select value from settings where `key`='general_settings'"
    r = subprocess.run(['docker', 'exec', 'vexa-db', 'sh', '-c',
                        f'mariadb -uroot -p"$MYSQL_ROOT_PASSWORD" "$MYSQL_DATABASE" -N -e "{q}"'],
                       capture_output=True, text=True)
    try:
        return json.loads(r.stdout.strip())['slogan'].upper()
    except Exception:  # sin base: el valor de hoy, para que la prueba no se caiga
        return 'HAZLO TUYO'


def sitka(sz):
    from PIL import ImageFont
    f = ImageFont.truetype('C:/Windows/Fonts/SitkaVF-Italic.ttf', sz)
    f.set_variation_by_axes([27, 600])
    return f


def veta():
    v = V.Veta(11)
    ecx, ecy, ed = ESC
    v.trazo([(-60, 330), (300, 390), (700, 520), (1000, 700), (1180, 880)], 7.5, amp=9, ramas=4)
    v.trazo([(330, 400), (620, 450), (880, 580)], 2.6, amp=5)
    # sale por el hueco entre la espalda y el frente ya encendida en lima y entra al escudo (la chispa)
    v.trazo([(1170, 870), (1260, 960), (1360, 1080), (ecx - ed * 0.31, ecy - ed * 0.39)], 13.0, amp=3.0, dibujo=v.dl)
    v.trazo([(ecx - ed * 0.30, ecy + ed * 0.40), (1470, 1800), (1700, 1880), (2240, 1900)], 6.0, amp=8, ramas=2)
    v.trazo([(-40, 1250), (40, 1480), (50, 1700), (190, 1880)], 5.0, amp=6, ramas=2)
    return v


def sello(d, x, y, n, dia=104):
    d.ellipse([x, y, x + dia, y + dia], fill=V.LIMA)
    f = V.bah(int(dia * 0.42), 'Bold')
    t = f'{n:02d}'
    w = d.textlength(t, font=f)
    d.text((x + dia / 2 - w / 2, y + dia * 0.27), t, font=f, fill=V.GRAFITO)


def hacer(n, slogan):
    fre, esp, arte_frente = V.tomas(n)
    lienzo = V.fondo()
    d = ImageDraw.Draw(lienzo)
    ecx, ecy, ed = ESC

    V.halo(lienzo, ecx, ecy, ed * 0.36, ed * 0.60)
    veta().pintar(lienzo)

    ex, ey, ew, eh, ea = ESP
    e = V.recorte(esp, *V.RECORTE_ESPALDA, ew, eh).filter(ImageFilter.UnsharpMask(radius=1.2, percent=28, threshold=3))
    V.pegar(lienzo, e, ex, ey, ea)
    fx, fy, fw, fh, fa = FRE
    V.pegar(lienzo, V.recorte(fre, *V.RECORTE_FRENTE, fw, fh), fx, fy, fa, sombra=0.8)
    V.pegar(lienzo, V.escudo(arte_frente, n, ed), ecx, ecy, 0, mascara=V.circulo(ed), sombra=0.9)

    # titular: sello + nombre (condensada) y la frase en serif itálica cobalto, alineado a la izquierda (CS)
    sello(d, 120, 128, n)
    d.text((262, 96), NOMBRE[n], font=V.bah(176, 'Bold Condensed'), fill=V.GRAFITO)
    d.text((262, 296), DIS[n][0], font=sitka(96), fill=V.COBALTO)

    # venta: colores reales y tallas, pegados abajo de la espalda; logo y eslogan a la derecha
    cols = ' · '.join(['NEGRO'] + [c.upper() for c in DIS[n][1]])
    d.ellipse([120, 1960, 148, 1988], fill=V.LIMA)
    V.espaciado(d, 172, 1952, cols, V.bah(40, 'Bold'), V.GRAFITO, 7)
    V.espaciado(d, 172, 2018, 'CAMISETA UNISEX · TALLAS S A XL', V.bah(36, 'SemiBold'), V.NOTA, 7)
    wm = Image.open(V.L.RAIZ / 'web/public/brand/toclex-logo.png').convert('RGBA')
    wm = wm.crop(wm.getbbox())
    h = 76
    wm = wm.resize((int(wm.width * h / wm.height), h), Image.LANCZOS)
    lienzo.paste(wm, (W - 120 - wm.width, 1944), wm)
    V.espaciado(d, W - 120, 2040, slogan, V.bah(28, 'Bold'), V.GRAFITO, 7.5, derecha=True)

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f'{n:02d}-{V.L.NOMBRES[n]}-1-ficha.jpg'
    lienzo.resize((1080, 1080), Image.LANCZOS).save(out, quality=92)
    print('listo', out.name)


if __name__ == '__main__':
    sl = eslogan()
    for k in [int(x) for x in sys.argv[1:]] or list(DIS):
        hacer(k, sl)
    import shutil
    shutil.rmtree(V.TMP, ignore_errors=True)
