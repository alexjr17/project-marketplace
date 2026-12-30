"""Encuentra sola la camiseta de cada persona en una foto y saca sus puntos para estampar_tela.py.

  python detectar_camiseta.py foto.jpg salida.json [--personas 2] [--mascaras carpeta] [--ver revision.jpg]   (sin -I: rembg está en el site del usuario)

Cómo lo hace (todo local, sin créditos):
  1. u2net_human_seg (rembg) saca la silueta de cada persona; si dos se tocan, se parten por la columna con menos cuerpo.
  2. En cada silueta se ubican la cabeza y los hombros (donde la silueta se ensancha de golpe). Con eso SAM (rembg
     'sam', vit_b) recorta la camiseta: puntos positivos en la tela oscura del pecho y la barriga; negativos en la
     cabeza, el pantalón y el pecho de la otra persona. Así no se confunde camiseta negra con pantalón negro.
  3. De la silueta de cada camiseta saca los puntos del patrón:
       cuello   = fondo del escote en el centro (sin bajar más de un 8 % del largo: el pelo encima no cuenta)
       axila    = el borde del cuerpo justo debajo del ruedo de la manga (donde la silueta se angosta de golpe)
       hombro   = la esquina donde la silueta pasa del hombro a la manga (el punto más lejos de la cuerda)
       ruedo    = las esquinas de abajo y el centro del ruedo
  4. Guarda la máscara de cada camiseta: estampar_tela.py --tela solo pinta donde hay tela, así un brazo, una mano,
     el pelo o la otra persona que pasan por delante tapan el arte solos.

Salida: {"m"|"v"|"p1".. : {cuello: [x, y], hombro_i, hombro_d, axila_i, axila_d, ruedo_i, ruedo_d, ruedo_c, tela: png}}
ordenados de izquierda a derecha de la foto (_i / _d = izquierda / derecha de la foto). Los nombres de cada persona
los pone quien llama (colecciones_tela.py sabe quién está a cada lado).
"""
import argparse, json, pathlib
import numpy as np, cv2
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('foto'); ap.add_argument('salida')
ap.add_argument('--personas', type=int, default=2)
ap.add_argument('--lado', choices=['frente', 'espalda'], default='frente', help='de espalda el pelo tapa el cuello: su centro se acerca al centro del cuerpo')
ap.add_argument('--mascaras', default='', help='carpeta donde guardar la máscara de cada camiseta (png)')
ap.add_argument('--ver', default='', help='jpg de revisión con la silueta y los puntos dibujados')
a = ap.parse_args()

_ses = {}


def ses(nombre):
    from rembg import new_session
    if nombre not in _ses:
        _ses[nombre] = new_session(nombre)
    return _ses[nombre]


def personas(img, k):
    """Siluetas de las personas (u2net_human_seg), de izquierda a derecha."""
    m = (np.array(ses('u2net_human_seg').predict(img)[0].convert('L').resize(img.size)) > 127).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    partes = [(lab == i).astype(np.uint8) for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > m.size * 0.02]
    while len(partes) < k:
        partes.sort(key=lambda p: -np.ptp(np.nonzero(p.any(0))[0]))
        p = partes.pop(0)
        xs = np.nonzero(p.any(0))[0]
        x0, x1 = xs[0], xs[-1]
        # se corta por arriba (cabezas y hombros), donde los cuerpos se separan; las manos unidas no cuentan
        ys = np.nonzero(p.any(1))[0]
        banda = p[ys[0]:int(ys[0] + 0.35 * (ys[-1] - ys[0]))]
        c = np.convolve(banda.sum(0).astype(float), np.ones(31) / 31, 'same')
        lo, hi = int(x0 + 0.3 * (x1 - x0)), int(x0 + 0.7 * (x1 - x0))
        cx = lo + int(np.argmin(c[lo:hi]))
        izq, der = p.copy(), p.copy()
        izq[:, cx:] = 0; der[:, :cx] = 0
        partes += [izq, der]
    partes.sort(key=lambda p: np.nonzero(p.any(0))[0].mean())
    return partes[:k]


def medidas(sil):
    """Cabeza y hombros de una silueta: (x del centro, y de arriba, y de los hombros, ancho de la cabeza)."""
    ys = np.nonzero(sil.any(1))[0]
    yt = int(ys[0])
    ancho = sil.sum(1).astype(float)
    hw = np.median(ancho[yt + 15:yt + 80]) if ancho[yt + 15:yt + 80].size else ancho[yt]
    hw = max(hw, 40)
    ysh = next((y for y in range(yt + int(hw), ys[-1]) if ancho[y] > 2.3 * hw), yt + int(2 * hw))
    fila = np.nonzero(sil[yt + int(0.5 * hw)])[0]
    cx = int(fila.mean()) if fila.size else int(np.nonzero(sil.any(0))[0].mean())
    return cx, yt, int(ysh), float(hw)


def tela_oscura(arr, sil, x, y, r):
    """El píxel de tela (oscuro, sin tono de piel) más cerca de (x, y) dentro de la silueta, o None."""
    h, w = sil.shape
    for rr in range(0, int(r), 6):
        for dx, dy in ((0, 0), (rr, 0), (-rr, 0), (0, rr), (0, -rr), (rr, rr), (-rr, rr), (rr, -rr), (-rr, -rr)):
            xx, yy = int(x + dx), int(y + dy)
            if 0 <= xx < w and 0 <= yy < h and sil[yy, xx]:
                px = arr[max(0, yy - 4):yy + 5, max(0, xx - 4):xx + 5].reshape(-1, 3).astype(int)
                g = px.mean(0)
                if g.mean() < 70 and g[0] - g[2] < 10:
                    return [xx, yy]
    return None


def camiseta(img, arr, sils, i):
    sil = sils[i]
    cx, yt, ysh, hw = medidas(sil)
    P = lambda xy, l: {'type': 'point', 'label': l, 'data': [int(xy[0]), int(xy[1])]}
    pos = [tela_oscura(arr, sil, cx + dx * hw, ysh + dy * hw, hw * 0.8) for dx, dy in
           ((0, 0.9), (-0.9, 1.1), (0.9, 1.1), (0, 2.2), (0, 3.2))]
    pr = [P(q, 1) for q in pos if q]
    pr.append(P((cx, yt + 0.5 * hw), 0))                      # la cara o la nuca
    yp = ysh + 6.2 * hw                                       # el muslo, bien debajo del ruedo
    if yp < arr.shape[0] - 5:
        q = tela_oscura(arr, sil, cx, yp, hw)
        if q:
            pr.append(P(q, 0))
    for j, o in enumerate(sils):                              # el pecho de la otra persona
        if j != i:
            ox, _, osh, ohw = medidas(o)
            pr.append(P((ox, osh + 1.2 * ohw), 0))
    m = np.array(ses('sam').predict(img, sam_prompt=pr)[0].convert('L').resize(img.size)) > 127
    # se recorta con la silueta de TODAS las personas: la línea que las separa es aproximada y no debe cortar tela
    todas = np.clip(sum(sils), 0, 1).astype(np.uint8)
    m = (m & (cv2.dilate(todas, np.ones((9, 9), np.uint8)) > 0)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 2:   # brazos cruzados o una mano parten la tela en pedazos: quedan todos los que tocan un punto positivo
        ids = {int(lab[q['data'][1], q['data'][0]]) for q in pr if q['label'] == 1} - {0}
        ids |= {1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))}
        m = np.isin(lab, list(ids)).astype(np.uint8)
    return m, pr


def rellenar(p):
    """Tapa los huecos que dejan los brazos cruzados o una mano encima, para medir la silueta (no para pintar): en
    cada columna, la tela va de su borde de arriba a su borde de abajo (los brazos cruzan de lado a lado)."""
    g = p.copy()
    for x in np.nonzero(p.any(0))[0]:
        ys = np.nonzero(p[:, x])[0]
        g[ys[0]:ys[-1] + 1, x] = 1
    g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    f = np.zeros_like(p)
    cv2.drawContours(f, [max(cs, key=cv2.contourArea)], -1, 1, -1)
    return f


def codo(pts):
    """El punto de una curva más lejos de la cuerda entre sus extremos."""
    a0, a1 = pts[0].astype(float), pts[-1].astype(float)
    d = a1 - a0
    n = np.hypot(*d) or 1
    dist = np.abs(d[0] * (pts[:, 1] - a0[1]) - d[1] * (pts[:, 0] - a0[0])) / n
    return pts[int(np.argmax(dist))]


def puntos(f):
    ys = np.nonzero(f.any(1))[0]
    y0, y1 = int(ys[0]), int(ys[-1])
    H = y1 - y0
    L = np.full(f.shape[0], -1); R = np.full(f.shape[0], -1)
    for y in range(y0, y1 + 1):
        xs = np.nonzero(f[y])[0]
        L[y], R[y] = xs[0], xs[-1]
    # ruedo: el borde de abajo de cada columna
    xs = np.nonzero(f.any(0))[0]
    bot = np.array([np.nonzero(f[:, x])[0][-1] for x in xs])
    top = np.array([np.nonzero(f[:, x])[0][0] for x in xs])
    # mangas: en la franja 20-75 % del largo, cada borde salta hacia adentro donde termina la manga
    def salto(E, signo):
        r = np.arange(int(y0 + 0.2 * H), int(y0 + 0.75 * H))
        e = np.convolve(E[r].astype(float), np.ones(9) / 9, 'same')
        de = signo * (e[8:] - e[:-8])           # positivo = el borde se mete hacia el centro
        i = int(np.argmax(de[5:-5])) + 5
        return int(r[i + 8])                     # primera fila ya debajo de la manga
    ya_i, ya_d = salto(L, 1), salto(R, -1)
    ya_i = int(ya_i + 0.01 * H); ya_d = int(ya_d + 0.01 * H)
    axila_i = [int(L[ya_i]), ya_i]; axila_d = [int(R[ya_d]), ya_d]
    cx = (axila_i[0] + axila_d[0]) / 2
    # cuello: fondo del escote cerca del centro, tope 8 % del largo bajo el borde de arriba de los hombros
    w = axila_d[0] - axila_i[0]
    cerca = np.abs(xs - cx) < 0.2 * w
    hombros = np.abs(xs - cx) < 0.45 * w
    linea = np.percentile(top[hombros], 10)
    tc = top[cerca]
    j = int(np.argmax(tc))
    cy = min(int(tc[j]), int(linea + (0.06 if a.lado == 'frente' else 0.035) * H))   # una mano o el pelo encima no lo bajan
    escote = xs[cerca][tc >= tc[j] - 0.01 * H]
    # eje de los hombros: donde el borde de arriba de la camiseta es simétrico (los hombros caen igual a los dos lados).
    # Se miden solo los hombros (15-45 % del ancho a cada lado): el pelo, una mano o la cabeza encima del centro no cuentan
    topx = dict(zip(xs.tolist(), top.tolist()))
    mejor, eje = None, cx
    for x0 in np.arange(cx - 0.2 * w, cx + 0.2 * w, 2):
        ds = np.arange(0.15 * w, 0.45 * w, 3)
        pares = [(topx.get(int(x0 - d)), topx.get(int(x0 + d))) for d in ds]
        pares = [(i, d) for i, d in pares if i is not None and d is not None]
        if len(pares) < 10:
            continue
        err = np.median([abs(i - d) for i, d in pares])
        if mejor is None or err < mejor:
            mejor, eje = err, float(x0)
    notch = float(escote.mean())
    if a.lado == 'frente' and abs(notch - eje) < 0.08 * w:
        cuello = [int(notch), cy]                 # de frente el escote se ve: manda si está de acuerdo con los hombros
    else:
        cuello = [int(eje), cy]                   # de espalda (pelo) o tapado: el eje de los hombros
        if a.lado == 'espalda':                   # un hombro tapado (el brazo de la otra persona) corre el eje:
            yb = int(y0 + 0.85 * H)               # se promedia con el centro del cuerpo a la altura de axilas y ruedo
            cuello[0] = int(0.5 * eje + 0.25 * cx + 0.25 * (L[yb] + R[yb]) / 2)
    # ruedo: la oversize es recta; si un brazo o una mano tapan el costado de abajo, la esquina sale del ancho de axilas
    yr = int(y1 - 0.02 * H)
    rc = int(np.argmin(np.abs(xs - cuello[0])))
    ruedo_c = [cuello[0], int(bot[rc])]
    k = (19.5 if a.lado == 'frente' else 19.0) / 18.5
    def esquina(E, ax, lado):
        x = int(E[yr])
        esperado = cx + (ax - cx) * k
        if not libre(x, yr, lado) or (x - cx) * lado < 0.9 * (esperado - cx) * lado:
            x = int(esperado)
        return [x, yr]
    ruedo_i, ruedo_d = esquina(L, axila_i[0], -1), esquina(R, axila_d[0], 1)
    # costados a media altura: solo si el borde está libre (al lado hay fondo, no un brazo)
    lados = {}
    for nombre, E, ax, rr, lado in (('lado_i', L, axila_i, ruedo_i, -1), ('lado_d', R, axila_d, ruedo_d, 1)):
        y = int((ax[1] + rr[1]) / 2)
        if libre(int(E[y]), y, lado) and abs(int(E[y]) - (ax[0] + rr[0]) / 2) < 0.06 * w:
            lados[nombre] = [int(E[y]), y]
    # hombros: la esquina del contorno entre el borde del escote y la punta de la manga
    cs, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    C = max(cs, key=cv2.contourArea)[:, 0, :]
    def hombro(ya, lado):
        arriba = C[C[:, 1] < ya]
        punta = arriba[np.argmin(arriba[:, 0])] if lado < 0 else arriba[np.argmax(arriba[:, 0])]
        xa = cuello[0] + lado * 0.15 * w
        ia = int(np.argmin(np.abs(C[:, 0] - xa) + 5 * (C[:, 1] > linea + 0.1 * H) * 1e4))
        ib = int(np.argmin(np.abs(C - punta).sum(1)))
        a1, b1 = sorted((ia, ib))
        s1 = C[a1:b1 + 1]
        s2 = np.concatenate([C[b1:], C[:a1 + 1]])
        seg = s1 if s1[:, 1].max() <= s2[:, 1].max() else s2   # el camino por arriba, no por el ruedo
        return [int(v) for v in codo(seg)]
    hi, hd = hombro(ya_i, -1), hombro(ya_d, 1)
    # un hombro tapado (la cabeza de la otra persona, el pelo) se queda pegado al cuello: se copia la caída del otro
    di, dd = hi[1] - cuello[1], hd[1] - cuello[1]
    if abs(di - dd) > 0.05 * H or min(abs(hi[0] - cuello[0]), abs(hd[0] - cuello[0])) < 0.3 * w:
        bueno, malo = (hd, 'i') if abs(hi[0] - cuello[0]) < abs(hd[0] - cuello[0]) else (hi, 'd')
        y = bueno[1]
        x = int(L[y]) if malo == 'i' else int(R[y])
        if malo == 'i':
            hi = [x, y]
        else:
            hd = [x, y]
    # giro del torso (+ = el lado derecho de la foto se aleja): el cuello frente al centro de axilas y ruedo
    # solo si el cuello está corrido igual respecto a las axilas Y al ruedo (si uno lo tapa un brazo, no se gira)
    gs = [float(np.degrees(np.arcsin(np.clip((cuello[0] - (pi[0] + pd[0]) / 2) / max((pd[0] - pi[0]) / 2, 1), -0.9, 0.9))))
          for pi, pd in ((axila_i, axila_d), (ruedo_i, ruedo_d))]
    tope = 25   # de espalda no se gira: sin escote visible el giro no es confiable (el arte va centrado al cuello)
    if a.lado == 'frente' and np.sign(gs[0]) == np.sign(gs[1]) and abs(gs[0] - gs[1]) < 8 and min(abs(gs[0]), abs(gs[1])) > 4:
        giro = float(np.clip(np.sign(gs[0]) * min(abs(gs[0]), abs(gs[1])), -tope, tope))
    else:
        giro = 0.0
    return {'cuello': cuello, 'hombro_i': hi, 'hombro_d': hd, 'axila_i': axila_i, 'axila_d': axila_d,
            'ruedo_i': ruedo_i, 'ruedo_d': ruedo_d, 'ruedo_c': ruedo_c, **lados, 'giro': round(giro, 1)}


def libre(x, y, lado):
    """¿El borde de la camiseta en (x, y) da al fondo? Falso si justo afuera hay piel (un brazo, una mano)."""
    h, w = arr.shape[:2]
    px = arr[max(0, y - 6):min(h, y + 7), int(np.clip(x + lado * 10, 0, w - 1)):int(np.clip(x + lado * 30, 0, w - 1)) + 1][..., :3]
    if lado < 0:
        px = arr[max(0, y - 6):min(h, y + 7), int(np.clip(x - 30, 0, w - 1)):int(np.clip(x - 10, 0, w - 1)) + 1][..., :3]
    if px.size == 0:
        return True
    px = px.reshape(-1, 3).astype(int)
    piel = ((px[:, 0] - px[:, 2] > 12) & (px.mean(1) > 35) & (px[:, 0] > px[:, 1]))
    return piel.mean() < 0.3


img = Image.open(a.foto).convert('RGB')
arr = np.array(img)
sils = personas(img, a.personas)
out = {}
md = pathlib.Path(a.mascaras) if a.mascaras else None
if md:
    md.mkdir(parents=True, exist_ok=True)
ver = arr[..., ::-1].copy() if a.ver else None
res = [camiseta(img, arr, sils, i) for i in range(len(sils))]
for i in range(len(res)):
    for j in range(len(res)):
        if i != j:   # si dos camisetas se pisan, el pedazo es de la persona cuya silueta lo contiene
            dobles = (res[i][0] & res[j][0]).astype(bool)
            res[i][0][dobles & (sils[j] > 0) & (sils[i] == 0)] = 0
for n in range(1, len(sils) + 1):
    p, pr = res[n - 1]
    pt = puntos(rellenar(p))
    if ver is not None:
        for q in pr:
            cv2.circle(ver, tuple(q['data']), 16, (0, 255, 0) if q['label'] else (0, 0, 255), 4)
    if md:
        f = md / f'{pathlib.Path(a.foto).stem}-p{n}.png'
        cv2.imwrite(str(f), p * 255)
        pt['tela'] = str(f)
    out[f'p{n}'] = pt
    if ver is not None:
        cs, _ = cv2.findContours(p, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(ver, cs, -1, (255, 0, 255), 3)
        for k, v in pt.items():
            if k not in ('tela', 'giro'):
                cv2.circle(ver, tuple(v), 12, (0, 255, 0), -1)
                cv2.putText(ver, k, (v[0] + 14, v[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
pathlib.Path(a.salida).write_text(json.dumps(out, indent=1), encoding='utf-8')
if ver is not None:
    cv2.imwrite(a.ver, ver, [cv2.IMWRITE_JPEG_QUALITY, 85])
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != 'tela'} for k, v in out.items()}))

