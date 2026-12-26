"""VERSIÓN 1 · Económica (EN USO): tarjeta única + 3 stickers (+ pliegos impuestos), vistas previas y hoja.
    python build_v1.py
    python build_v1.py --sin-previas
"""
import argparse
from comun import *
import v1_piezas as fase1


def build_all(previews=True):
    P = Pal("print")
    td = OUT1 / "tarjeta"; td.mkdir(parents=True, exist_ok=True)
    out = [fase1.tarjeta(td / "tarjeta-10x15cm-gracias-y-cuidados.pdf", P)]
    for sh in ("carta", "tabloide", "sra3"):
        p, n = fase1.impose_tarjeta(td / f"tarjeta-10x15cm-impuesta-{sh}.pdf", sh, P); out.append(p); print(p.name, n, "por hoja")
    sd = OUT1 / "stickers"; sd.mkdir(exist_ok=True)
    for n in fase1.STICKERS:
        out.append(fase1.sticker(n, sd / f"{n}.pdf", P))
    for sh in ("carta", "sra3"):
        p, t = fase1.impose_stickers(sd / f"hoja-stickers-{sh}.pdf", sh, P); out.append(p); print(p.name, t)
    if previews:
        import previas_v1
        previas_v1.build_all()
    import manifiesto
    print(manifiesto.write())
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sin-previas", action="store_true")
    build_all(not ap.parse_args().sin_previas)
