"""ETIQUETAS DE PRODUCTO · versión 1 Económica (EN USO). Sección aparte del empaque.
Genera recursos/marca/etiquetas/v1-economica (archivos de imprenta + previas + hoja), el manifiesto
recursos/marca/etiquetas/etiquetas.json y la copia para el seeder en api/database/seeders/data/toclex/etiquetas.
    python build_etiquetas.py
    python build_etiquetas.py --sin-previas
    python build_etiquetas.py --solo-manifiesto
"""
import argparse, json, shutil
from comun import *
import etiquetas as E

SEED = ROOT / "api/database/seeders/data/toclex/etiquetas"
PRENDAS = ["Suéter Básico", "Suéter Oversize", "Camiseta", "Blusón", "Buso", "Hoodie"]


def pieces():
    return [
        dict(kind="etiqueta", name="Etiqueta de cuello estampada", size="7 × 5 cm · tallas XS a XXL · tinta clara y tinta oscura",
             products=PRENDAS, buy=None, production="a-medida",
             material="Estampado DTF sin tela (tagless), en la misma lámina DTF del diseño; PDF con fondo transparente",
             preview="previas/etiqueta-cuello.png", print=E.FILES["cuello"]),
        dict(kind="etiqueta", name="Etiqueta colgante", size="5 × 9 cm · 2 caras", products=PRENDAS + ["Gorra", "Tote Bag"],
             buy="Cordón encerado o pin plástico genérico (tag pin) para colgarla", production="a-medida",
             material="Cartulina 300–350 g, CMYK digital, esquinas redondeadas r 3 mm y perforación Ø 5 mm (troquel en capa aparte)",
             preview="previas/etiqueta-colgante.png", print=E.FILES["colgante"]),
        dict(kind="etiqueta", name="Sticker de base del mug", size="Ø 4 cm", products=["Mug"], buy=None, production="a-medida",
             material="Vinilo blanco, CMYK digital, medio corte redondo por CutContour",
             preview="previas/sticker-base-mug.png", print=E.FILES["mug"]),
        dict(kind="etiqueta", name="Contraetiqueta del cuadro", size="6 × 6 cm", products=["Cuadro"], buy=None, production="a-medida",
             material="Vinilo blanco, CMYK digital, medio corte por CutContour (esquinas r 4 mm)",
             preview="previas/contraetiqueta-cuadro.png", print=E.FILES["cuadro"]),
    ]


VERSION = dict(number=1, name="Económica",
               summary="Etiqueta de cuello estampada en DTF con la talla (va en la misma lámina del diseño), etiqueta colgante 5 × 9 cm "
                       "en cartulina y 2 stickers de vinilo para el mug y el cuadro. Todo CMYK digital o DTF, sin tela ni tintas directas.",
               inUse=True)


def manifests():
    ps = pieces()
    for p in ps:
        for k in ("preview", "print"):
            assert (E.ETQ1 / p[k]).exists(), p[k]
    assert (E.ETQ1 / "previas/kit-etiquetas-v1.jpg").exists()
    # recursos: con la carpeta real y la hoja general
    rec = {"versions": [dict(VERSION, folder="v1-economica", pieces=ps, sheet="previas/kit-etiquetas-v1.jpg")]}
    (E.ETQ / "etiquetas.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    # seeder: mismo formato que data/toclex/empaque/empaque.json (folder "v1", archivos relativos a esa carpeta)
    seed_v = dict(VERSION, folder="v1", pieces=ps)
    dst = SEED / "v1"
    if dst.exists(): shutil.rmtree(dst)
    for p in ps:
        for k in ("preview", "print"):
            (dst / p[k]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(E.ETQ1 / p[k], dst / p[k])
    (SEED / "etiquetas.json").write_text(json.dumps({"versions": [seed_v]}, ensure_ascii=False, indent=2), encoding="utf-8")
    return E.ETQ / "etiquetas.json", SEED / "etiquetas.json"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-previas", action="store_true"); ap.add_argument("--solo-manifiesto", action="store_true")
    a = ap.parse_args()
    if not a.solo_manifiesto:
        E.build()
        if not a.sin_previas:
            import previas_etiquetas
            previas_etiquetas.build_all()
    print(*manifests(), sep="\n")
