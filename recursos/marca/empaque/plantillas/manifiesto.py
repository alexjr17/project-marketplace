"""Escribe recursos/marca/empaque/empaque.json (lo lee la app): las versiones del empaque y cuál está en uso.
Verifica que cada ruta exista."""
import json
from comun import *

GORRA_DIE = {"style": "carton-gorra", "length": 230, "width": 110, "height": 110, "extra": {"curve": 18}}
PRENDAS = ["Suéter básico", "Suéter oversize", "Camiseta", "Blusón"]


def v1():
    p = lambda kind, name, size, prev, print_=None, buy=None, products=None: {k: v for k, v in dict(
        kind=kind, name=name, size=size, products=products, print=print_, buy=buy, preview=prev).items() if not (k == "products" and v is None)}
    pieces = [
        p("empaque", "Bolsa de mensajería negra", "30 × 40 cm", "previas/bolsa-mensajeria-con-sticker.png",
          buy="Bolsa de seguridad coextruida negra (interior opaco) con adhesivo y portaguía, 30 × 40 cm, calibre 2,5 o más",
          products=PRENDAS + ["Tote bag"]),
        p("empaque", "Bolsa de mensajería negra", "40 × 50 cm", "previas/bolsa-mensajeria-con-sticker.png",
          buy="Bolsa de seguridad coextruida negra (interior opaco) con adhesivo y portaguía, 40 × 50 cm, calibre 2,5 o más",
          products=["Hoodie", "Buso"]),
        p("empaque", "Caja kraft", "30 × 20 × 15 cm", "previas/cajas-kraft-con-sello.png",
          buy="Caja de cartón corrugado kraft, pared sencilla, 30 × 20 × 15 cm + papel kraft para rellenar la copa", products=["Gorra"]),
        p("empaque", "Caja kraft", "15 × 15 × 15 cm", "previas/cajas-kraft-con-sello.png",
          buy="Caja de cartón corrugado kraft, pared sencilla, 15 × 15 × 15 cm + plástico de burbujas o papel de relleno", products=["Mug"]),
        p("empaque", "Caja plana kraft", "a medida del cuadro (ejemplo 50 × 40 × 8 cm, pendiente)", "previas/cajas-kraft-con-sello.png",
          buy="Caja plana de corrugado kraft 5 cm más grande que el cuadro por lado + 4 esquineros de cartón genéricos", products=["Cuadro"]),
        p("papel-seda", "Papel seda blanco", "pliego 50 × 70 cm", "previas/papel-seda-y-tarjeta.png",
          buy="Papel seda blanco sin imprimir, pliego 50 × 70 cm"),
        p("tarjeta", "Tarjeta gracias + cuidados", "10 × 15 cm, 2 caras", "previas/tarjeta.png",
          print_="tarjeta/tarjeta-10x15cm-gracias-y-cuidados.pdf"),
        p("sticker", "Sello redondo", "Ø 5 cm", "previas/stickers.png", print_="stickers/sticker-sello-redondo-50mm.pdf"),
        p("sticker", "Logo para la bolsa", "10 × 10 cm", "previas/stickers.png", print_="stickers/sticker-logo-100x100.pdf"),
        p("sticker", "Frágil", "7 × 3 cm", "previas/stickers.png", print_="stickers/sticker-fragil-70x30.pdf"),
    ]
    pieces.append(dict(kind="inserto", name="Cartón de forma de la gorra", size="23 × 11 cm (molde de la app)", products=["Gorra"],
                       production="a-medida", material="Cartulina blanca 300 g, sin impresión",
                       buy="Si la gorra trae su cartón de forma, se reutiliza; si no, se corta con este molde.",
                       dieline=GORRA_DIE, print=None, preview="previas/carton-forma-gorra.png"))
    return dict(id="v1", number=1, name="Económica", inUse=True, folder="v1-economica",
                summary="Bolsa y cajas genéricas de proveedor con la marca en stickers, papel seda blanco, 1 tarjeta y 3 stickers en CMYK digital.",
                pieces=pieces, sheet="previas/kit-empaque-v1.jpg")


def v2():
    import glob
    pieces = []
    prod = {"prendas": PRENDAS, "abrigo": ["Hoodie", "Buso"], "gorra": ["Gorra"], "mug": ["Mug"], "cuadro": ["Cuadro"], "tote": ["Tote bag"]}
    num = {"prendas": "01", "abrigo": "02", "gorra": "03", "mug": "04", "cuadro": "05", "tote": "06"}
    for tipo in prod:
        pdf = sorted((OUT2 / "cajas").glob(f"*/caja-{tipo}-mailer-*.pdf"))[0]
        size = pdf.stem.split("mailer-")[1].replace("_", ",").replace("x", " × ").replace("cm", " cm")
        pieces.append(dict(kind="empaque", name=f"Caja mailer {num[tipo]}", size=size + (" (ejemplo, pendiente)" if tipo == "cuadro" else ""),
                           products=prod[tipo], print=pdf.relative_to(OUT2).as_posix(), buy=None,
                           preview=f"previas/caja-{num[tipo]}-{tipo}.png"))
    for ins, tipo in (("inserto-mug-plataforma", "mug"), ("inserto-gorra-base-y-puente", "gorra")):
        f = sorted((OUT2 / "cajas").glob(f"*/{ins}.pdf"))[0]
        pieces.append(dict(kind="empaque", name=ins.replace("-", " ").capitalize(), size="para su caja", products=prod[tipo],
                           print=f.relative_to(OUT2).as_posix(), buy=None, preview=f"previas/caja-{num[tipo]}-{tipo}.png"))
    pieces.append(dict(kind="inserto", name="Cartón de forma de la gorra", size="23 × 11 cm", products=["Gorra"], production="a-medida",
                       material="Cartulina 300–350 g, CMYK por la cara visible, troquel y doblez en capa aparte", dieline=GORRA_DIE,
                       print="cajas/03-gorra/carton-forma-gorra-23x11cm.pdf", buy=None, preview="previas/carton-forma-gorra.png"))
    f = sorted((OUT2 / "cajas").glob("*/esquinero-*.pdf"))[0]
    pieces.append(dict(kind="empaque", name="Esquinero del cuadro (4 por caja)", size="según el grosor del cuadro", products=["Cuadro"],
                       print=f.relative_to(OUT2).as_posix(), buy=None, preview="previas/caja-05-cuadro.png"))
    pieces += [
        dict(kind="papel-seda", name="Papel seda impreso", size="pliego 50 × 70 cm, 1 tinta",
             print="papel-seda/papel-seda-50x70-tinta-charcoal-sobre-seda-blanca.pdf", buy=None, preview="previas/papel-seda.png"),
        dict(kind="tarjeta", name="Tarjeta de agradecimiento", size="10 × 15 cm", print="tarjetas/tarjeta-agradecimiento-10x15cm.pdf", buy=None, preview="previas/tarjetas.png"),
        dict(kind="tarjeta", name="Tarjeta de cuidados", size="9 × 5,5 cm", print="tarjetas/tarjeta-cuidados-9x5_5cm.pdf", buy=None, preview="previas/tarjetas.png"),
    ]
    for f, name, size in (("sticker-sello-redondo-50mm", "Sello redondo", "Ø 5 cm"), ("sticker-icono-troquelado", "Ícono troquelado", "4,6 × 3,8 cm"),
                          ("sticker-hecho-para-ti-70x30", "Hecho para ti", "7 × 3 cm"), ("sticker-sello-de-caja-30x80", "Sello de caja", "3 × 8 cm"),
                          ("sticker-fragil-70x30", "Frágil", "7 × 3 cm")):
        pieces.append(dict(kind="sticker", name=name, size=size, print=f"stickers/{f}.pdf", buy=None, preview="previas/stickers.png"))
    return dict(id="v2", number=2, name="Caja premium", inUse=False, folder="v2-caja-premium",
                summary="La misma caja mailer troquelada en 6 tamaños, impresa a 2 tintas por ambas caras, con papel seda impreso, 2 tarjetas y 5 stickers.",
                pieces=pieces, sheet="previas/kit-empaque-v2.jpg")


def write():
    data = {"versions": [v1(), v2()]}
    for v in data["versions"]:
        base = OUT / v["folder"]
        for p in v["pieces"]:
            for k in ("print", "preview"):
                if p.get(k): assert (base / p[k]).exists(), (v["id"], p[k])
        assert (base / v["sheet"]).exists(), v["sheet"]
    (OUT / "empaque.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return OUT / "empaque.json"


if __name__ == "__main__":
    print(write())
