# Trama con calada: la foto sube detrás del título; las letras llevan un contorno vacío (knockout) de 2.5 mm.
# Clara: el título se trae limpio de la oscura (ECC afín). Uso: cfg nombre y_titulo_hoja tope [oscura_png]
import sys, json, os, numpy as np, cv2
from PIL import Image
cfg_path, nombre, ytit_hoja, tope = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
osc_png = sys.argv[5] if len(sys.argv) > 5 else None
cfg = json.load(open(cfg_path, encoding='utf-8')); base = os.path.dirname(os.path.abspath(cfg_path))
A = {x['nombre']: x for x in cfg['artes']}; a = A[nombre]
hx = lambda v: np.array([int(v[i:i+2], 16) for i in (1, 3, 5)], np.uint8)
hoja = Image.open(os.path.join(base, cfg['hoja'])).convert('RGB')
x0, y0, x1, y1 = a['caja']
png = os.path.join(base, cfg['salida'], nombre + '.png')
sep = np.array(Image.open(png).convert('RGBA')); h, w = sep.shape[:2]
PX = 300/25.4; esc = w/(x1-x0); yt = int((ytit_hoja - y0)*esc) + int(1.5*PX)
oscura = a['fondo'] == '#000000'
T = {k: hx(v) for k, v in a['tintas'].items()}
op = sep[..., 3] > 0
lima = op & (np.abs(sep[..., :3].astype(int) - (T['lima'] if oscura else T['lima_noche'])).sum(2) < 6)
cara_c, somb_c = (T['hueso'], T['violeta']) if oscura else (T['violeta_noche'], T['violeta_medio'])
EL = lambda mm: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(mm*PX)|1,)*2)
def letras_de(arr, c1, c2, ytl):
    out = {}
    for nom, col in (('cara', c1), ('sombra', c2)):
        m = ((arr[..., 3] > 0) & (np.abs(arr[..., :3].astype(int) - col).sum(2) < 6)).astype(np.uint8)
        m[ytl:] = 0
        m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(1.0)), cv2.MORPH_OPEN, EL(1.6))
        n, l, st, _ = cv2.connectedComponentsWithStats(m, 8)
        out[nom] = np.isin(l, [i for i in range(1, n) if st[i, 4] > (8*PX)**2 and st[i, 1] < ytl - 60*PX])
    return out
if oscura or not osc_png:
    L_ = letras_de(sep, cara_c, somb_c, yt)
else:
    so = np.array(Image.open(osc_png).convert('RGBA')); ao = A['espalda-oscura']
    yto = int((ytit_hoja - ao['caja'][1])*so.shape[1]/(ao['caja'][2]-ao['caja'][0])) + int(1.5*PX)
    Lo = letras_de(so, hx(ao['tintas']['hueso']), hx(ao['tintas']['violeta']), yto)
    Lc = letras_de(sep, cara_c, somb_c, yt)
    W0 = np.array([[w/so.shape[1], 0, 0], [0, h/so.shape[0], 0]], np.float32)
    f = 0.25; sm = lambda m: cv2.GaussianBlur(cv2.resize(m.astype(np.float32), None, fx=f, fy=f), (0, 0), 2)
    a_ = sm(cv2.warpAffine(Lo['cara'].astype(np.uint8)*255, W0, (w, h)) > 127); b_ = sm(Lc['cara'])
    _, Wm = cv2.findTransformECC(b_, a_, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE, (3, 300, 1e-6), None, 5)
    Wm[:, 2] /= f
    M = (np.vstack([Wm, [0, 0, 1]]) @ np.vstack([W0, [0, 0, 1]]))[:2].astype(np.float32)
    L_ = {k: cv2.warpAffine(v.astype(np.uint8)*255, M, (w, h)) > 127 for k, v in Lo.items()}
    print('  alineado IoU %.3f' % (((Lc['cara']|Lc['sombra']) & (L_['cara']|L_['sombra'])).sum() / ((Lc['cara']|Lc['sombra']) | (L_['cara']|L_['sombra'])).sum()))
def extruir(F, Sm):
    # busca el desplazamiento de la sombra y la rehace como extrusión limpia de la cara
    f = 0.2; Fs = cv2.resize(F.astype(np.uint8), None, fx=f, fy=f, interpolation=cv2.INTER_AREA) > 0
    Us = cv2.resize((F | Sm).astype(np.uint8), None, fx=f, fy=f, interpolation=cv2.INTER_AREA) > 0
    best = (0, 0, 0)
    for dx in range(-30, 31, 1):
        for dy in range(-30, 31, 1):
            if dx == 0 and dy == 0: continue
            sw = Fs.copy()
            for t in np.linspace(0, 1, 6)[1:]:
                sw |= np.roll(np.roll(Fs, int(round(dy*t)), 0), int(round(dx*t)), 1)
            iou = (sw & Us).sum() / (sw | Us).sum()
            if iou > best[0]: best = (iou, dx, dy)
    _, dx, dy = best; dx, dy = dx/f, dy/f
    if abs(dx) + abs(dy) < 100 or best[0] < 0.92: dx, dy = 55.0, 55.0  # sombra no detectable: la estándar de la colección
    sw = F.copy(); Fu = F.astype(np.uint8)
    n = int(max(abs(dx), abs(dy)) / 2) + 1
    for t in np.linspace(0, 1, n)[1:]:
        M = np.float32([[1, 0, dx*t], [0, 1, dy*t]])
        sw |= cv2.warpAffine(Fu, M, (F.shape[1], F.shape[0])) > 0
    print('  sombra rehecha: desplazamiento %.0f, %.0f px (IoU %.3f)' % (dx, dy, best[0]))
    return sw & ~F
F = cv2.morphologyEx(L_['cara'].astype(np.uint8), cv2.MORPH_OPEN, EL(3.0)).astype(bool)
L_ = {'cara': F, 'sombra': extruir(F, L_['sombra'])}
letra = L_['cara'] | L_['sombra']
calada = cv2.dilate(letra.astype(np.uint8), EL(5.0)).astype(bool)   # 2.5 mm de contorno vacío
# inicio natural de la foto en la hoja (sin letras)
resto = op & ~lima & ~cv2.dilate(letra.astype(np.uint8), EL(3)).astype(bool)
ytop = max(int(np.argmax(resto.mean(1) > 0.05)), yt - int(40*PX))
src = np.asarray(hoja.crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS))
L = cv2.cvtColor(src, cv2.COLOR_RGB2LAB)[..., 0]
if not oscura: L = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(6, 6)).apply(L)
L = cv2.GaussianBlur(L.astype(np.float32)/255, (0, 0), 6)
celda = (2.0 if oscura else 2.5)*PX
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
t = np.deg2rad(45); u = xx*np.cos(t)+yy*np.sin(t); v = -xx*np.sin(t)+yy*np.cos(t)
dist = np.sqrt(((u % celda)-celda/2)**2 + ((v % celda)-celda/2)**2)
cu = (np.floor(u/celda)+.5)*celda; cv_ = (np.floor(v/celda)+.5)*celda
cx = (cu*np.cos(t)-cv_*np.sin(t)).clip(0, w-1).astype(int); cy = (cu*np.sin(t)+cv_*np.cos(t)).clip(0, h-1).astype(int)
Lc_ = L[cy, cx]
ref = L[ytop:][::4, ::4].ravel()
if oscura:
    lo, hi = np.percentile(ref, [8, 98]); tono = np.clip((Lc_-lo)/(hi-lo), 0, 1)
else:
    lo, hi = np.percentile(1-ref, [20, 98]); tono = np.clip((1-Lc_-lo)/(hi-lo), 0, 1)
ramp = np.clip((cy - ytop)/(15*PX), 0, 1); ramp = ramp*ramp*(3-2*ramp)
for kk in [1.0, .92, .85, .78, .72, .66, .6]:
    fv = tono*ramp*kk; fv[fv < .04] = 0
    pt = (dist < celda*np.sqrt(fv/np.pi)) & ~calada
    pt[:ytop] = False
    o = np.zeros_like(sep)
    if oscura:
        al = tono > .62; o[pt & al, :3] = T['hueso']; o[pt & ~al, :3] = T['violeta']
    else:
        o[pt, :3] = T['violeta_noche']
    o[pt, 3] = 255
    o[L_['sombra'] & ~L_['cara'], :3] = somb_c; o[L_['sombra'] | L_['cara'], 3] = 255
    o[L_['cara'], :3] = cara_c
    o[lima] = sep[lima]
    cob = (o[..., 3] > 0).mean()
    if cob <= tope: break
Image.fromarray(o).save(png, dpi=(300, 300))
print(nombre, os.path.basename(os.path.dirname(png)), 'foto desde', ytop, 'k=%.2f' % kk, 'tinta %.1f%%' % (cob*100))
