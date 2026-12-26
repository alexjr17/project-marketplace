"""Elementos que 'se escapan' de la camiseta: copias exactas de los planetas (por su color saturado) y de las
estrellas (formas pequeñas sueltas) del PNG aprobado. El diseño de la espalda sigue completo; esto son copias."""
import os, json, sys
import cv2, numpy as np
from PIL import Image
from assets import arte, IMG, HERE


def candidatos(n):
    src = arte(n)
    A = np.asarray(src)
    a = A[..., 3] > 0
    hsv = cv2.cvtColor(np.ascontiguousarray(A[..., :3]), cv2.COLOR_RGB2HSV)
    H, W = a.shape
    tot = a.sum()
    out = []
    # 1) cuerpos de color saturado (planetas, balones, frutas...): componente + su casco convexo
    sat = (hsv[..., 1] > 110) & (hsv[..., 2] > 90) & a
    for name, msk in (('sat', sat),):
        num, lab, st, _ = cv2.connectedComponentsWithStats(msk.astype('uint8'), 8)
        for i in range(1, num):
            x, y, w, h, ar = st[i]
            if not (tot * 0.0006 < ar < tot * 0.03) or not (0.6 < w / h < 1.7):
                continue
            fill = ar / (w * h)
            if fill < 0.5:
                continue
            cnt = cv2.findContours((lab == i).astype('uint8'), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
            hull = np.zeros_like(a, 'uint8'); cv2.fillPoly(hull, [cv2.convexHull(np.vstack(cnt))], 1)
            out.append(('planeta', x, y, w, h, hull & a))
    # 2) estrellas y piezas pequeñas sueltas (componentes de alfa pequeños y compactos)
    num, lab, st, _ = cv2.connectedComponentsWithStats(a.astype('uint8'), 8)
    for i in range(1, num):
        x, y, w, h, ar = st[i]
        if not (tot * 0.00025 < ar < tot * 0.004) or not (0.7 < w / h < 1.4) or min(w, h) < W * 0.025:
            continue
        out.append(('estrella', x, y, w, h, (lab == i)))
    return src, out


def exportar(n, keep=None):
    src, c = candidatos(n)
    A = np.asarray(src)
    res = []
    for j, (kind, x, y, w, h, m) in enumerate(c):
        if keep is not None and j not in keep:
            continue
        p = max(4, w // 20)
        x0, y0, x1, y1 = max(0, x - p), max(0, y - p), min(A.shape[1], x + w + p), min(A.shape[0], y + h + p)
        rgba = A[y0:y1, x0:x1].copy()
        rgba[..., 3] = np.where(m[y0:y1, x0:x1], rgba[..., 3], 0)
        im = Image.fromarray(rgba)
        im.thumbnail((360, 360), Image.LANCZOS)
        f = f'{n:02d}-esc-{j}.png'
        im.save(os.path.join(IMG, f))
        res.append({'i': j, 'kind': kind, 'file': f, 'w': im.width, 'h': im.height, 'src_w': int(w)})
    return res


if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1:]] or list(range(1, 13))
    allr = {}
    for n in ns:
        allr[n] = exportar(n)
        print(n, [(r['i'], r['kind'], r['src_w']) for r in allr[n]])
    json.dump(allr, open(os.path.join(HERE, 'escapan-candidatos.json'), 'w'), indent=1)
