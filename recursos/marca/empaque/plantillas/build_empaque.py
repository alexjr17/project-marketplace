"""FASE 2 (caja premium, guardada). Genera todo el kit de empaque TOCLEX: la caja mailer de la familia en cada tamaño, insertos, papel seda, tarjetas y stickers.
    python build_empaque.py                      # todo + vistas previas
    python build_empaque.py --cuadro 30x40x4    # medida del cuadro en cm (ancho x alto x grosor)
    python build_empaque.py --sin-previas
"""
import argparse, shutil, json
from comun import *
import mailer, troqueles, piezas, tarjetas

CAJAS = OUT2 / "cajas"

# Medida INTERNA de cada mailer en mm (largo x ancho x alto) y qué lleva.
FAMILIA = {
    "prendas": dict(carpeta="01-prendas", L=300, W=230, H=60),
    "abrigo": dict(carpeta="02-abrigo", L=350, W=270, H=100),
    "gorra": dict(carpeta="03-gorra", L=280, W=210, H=140),
    "mug": dict(carpeta="04-mug", L=135, W=100, H=120),
    "cuadro": dict(carpeta="05-cuadro", L=None, W=None, H=None),
    "tote": dict(carpeta="06-tote", L=320, W=260, H=30),
}


def cuadro_dims(spec):
    a, h, g = [float(v.replace(",", ".")) * 10 for v in spec.lower().split("x")]
    big, small = max(a, h), min(a, h)
    # holgura: 10 mm por lado para los esquineros, 10 mm de alto para el grosor de los esquineros
    # el cuadro vertical u horizontal entra girado en la misma caja
    return big + 20, small + 20, g + 12, g


def cm(v):
    return fmt(v / 10)


def build_all(cuadro="30x40x4", previews=True):
    res = {}
    L, W, H, g = cuadro_dims(cuadro)
    FAMILIA["cuadro"].update(L=L, W=W, H=H)
    for tipo, f in FAMILIA.items():
        d = CAJAS / f["carpeta"]; d.mkdir(parents=True, exist_ok=True)
        name = f"caja-{tipo}-mailer-{cm(f['L'])}x{cm(f['W'])}x{cm(f['H'])}cm".replace(",", "_")
        pdf, rgb, meta = mailer.build(tipo, f["L"], f["W"], f["H"], d / f"{name}.pdf",
                                      spec="Medida paramétrica (pendiente: tamaños reales de los cuadros)." if tipo == "cuadro" else "")
        res[tipo] = dict(pdf=pdf, rgb=rgb, meta=meta)
        print(pdf)
    print(troqueles.inserto_mug(CAJAS / "04-mug" / "inserto-mug-plataforma.pdf")[0])
    print(troqueles.inserto_gorra(CAJAS / "03-gorra" / "inserto-gorra-base-y-puente.pdf")[0])
    import gorra_forma
    print(gorra_forma.pdf(CAJAS / "03-gorra" / "carton-forma-gorra-23x11cm.pdf"))
    print(troqueles.esquinero(CAJAS / "05-cuadro" / f"esquinero-cuadro-grosor-{cm(g)}cm.pdf".replace(",", "_"), grosor_mm=g)[0])
    # papel seda
    sd = OUT2 / "papel-seda"; sd.mkdir(exist_ok=True)
    P = Pal("print")
    piezas.papel_seda(sd / "papel-seda-50x70-tinta-charcoal-sobre-seda-blanca.pdf", P.S_CH,
                      title="TOCLEX - Papel seda 50 x 70 cm - 1 tinta Charcoal sobre seda blanca")
    piezas.papel_seda(sd / "papel-seda-50x70-tinta-blanca-sobre-seda-negra.pdf",
                      CMYKColorSep(0, 0, 0, .15, spotName="Blanco opaco"),
                      title="TOCLEX - Papel seda 50 x 70 cm - 1 tinta blanco opaco sobre seda negra")
    piezas.modulo_pdf(sd / "papel-seda-modulo-100x100mm.pdf", P.S_CH)
    # módulo en PNG (transparente) a 300 ppp
    import pymupdf
    m = piezas.modulo_pdf(TMP / "mod-rgb.pdf", HexColor("#1F1D1E"))
    pymupdf.open(m)[0].get_pixmap(dpi=300, alpha=True).save(sd / "papel-seda-modulo-100x100mm-300ppp.png")
    # tarjetas
    td = OUT2 / "tarjetas"; td.mkdir(exist_ok=True)
    print(tarjetas.tarjeta_gracias(td / "tarjeta-agradecimiento-10x15cm.pdf", P))
    print(tarjetas.tarjeta_cuidados(td / "tarjeta-cuidados-9x5_5cm.pdf", P))
    # stickers
    st = OUT2 / "stickers"; st.mkdir(exist_ok=True)
    for n in piezas.STICKERS:
        print(piezas.sticker(n, st / f"{n}.pdf", P)[0])
    if previews:
        import previas
        previas.build_all(res)
    import manifiesto
    if (OUT1 / "previas").exists():
        print(manifiesto.write())
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cuadro", default="30x40x4", help="medida del cuadro en cm: ancho x alto x grosor")
    ap.add_argument("--sin-previas", action="store_true")
    a = ap.parse_args()
    build_all(a.cuadro, not a.sin_previas)
