"""Siluetas de las 4 bases del mockup por color, cada una sacada de SU propia foto (nunca recortada contra la
otra: la blanca y la negra no calzan píxel a píxel). No gasta créditos.

  python siluetas_propias.py <carpeta mockup de la colección>      (sin -I: rembg está en el site del usuario)

Separa la camiseta del set con rembg (isnet-general-use; un umbral solo no sirve en sets con piso oscuro, cajas o
carteles blancos), deja la pieza más grande sin huecos (la utilería que no toca la camiseta queda fuera) y al
final silueta_suave (contorno liso, borde antialias ~1,5 px). Revisa el resultado pintado encima de la foto.
Sale mockup-{negra,blanca}-{frente,espalda}-silueta.png al lado de cada foto.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import silueta_suave  # noqa: E402


def mayor(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    return (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)


def relleno(m):
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = np.zeros_like(m)
    cv2.drawContours(out, cont, -1, 1, -1)
    return out


_ses = None


def silueta(img):
    global _ses
    from rembg import new_session, remove
    _ses = _ses or new_session('isnet-general-use')
    a = np.asarray(remove(Image.fromarray(img), session=_ses, only_mask=True))
    m = (a > 128).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    return relleno(mayor(m))


def main(carpeta):
    d = Path(carpeta)
    for tela in ('negra', 'blanca'):
        for lado in ('frente', 'espalda'):
            foto = d / f'mockup-{tela}-{lado}.jpg'
            img = np.asarray(Image.open(foto).convert('RGB'))
            m = silueta(img)
            tmp = d / f'mockup-{tela}-{lado}-silueta.png'
            Image.fromarray(np.dstack([np.full(m.shape + (3,), 255, np.uint8), m * 255]).astype(np.uint8), 'RGBA').save(tmp)
            print(tela, lado, silueta_suave.run(str(foto), str(tmp), str(tmp)), f'{m.mean():.3f}')


if __name__ == '__main__':
    main(sys.argv[1])
