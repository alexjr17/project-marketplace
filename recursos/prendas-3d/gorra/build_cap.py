# Gorra 3D construida sobre la cabeza del maniquí (Blender 4.5, modo -b).
#   blender -b --python build_cap.py -- gorra|trucker
# La corona sale de la cabeza real (rayos desde dentro + holgura), la visera es una "D" vista desde arriba
# con curva lateral, y van los avíos: costuras con pespunte, ojales, botón, arco trasero con ribete y cinta.
# UV (glTF): frente estampable en [0..0,5]^2 con la costura central en u=0,25; resto de tela en
# (0,985, 0,985); cordón/ojales en (0,998, 0,998); metal en (0,998, 0,99).
import bpy, math, sys, os
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

KIND = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'gorra'
OUT = os.path.dirname(os.path.abspath(__file__))
HEAD = r"D:\herramientas\gc-bodies-v25\mean_male33s.obj"

P = dict(
    gorra=dict(zf=0.074, zbk=0.108, gapb=0.0047, gtop=0.008, fext=0.009, pitch=12.0, drop=0.024, wh=0.083,
               lb=0.072, rc=0.040, center_seam=True, mesh=False, thk_front=0.0013, eyelets=True, strap='buckle'),
    trucker=dict(zf=0.074, zbk=0.108, gapb=0.0047, gtop=0.010, fext=0.014, pitch=12.0, drop=0.024, wh=0.083,
                 lb=0.072, rc=0.040, center_seam=False, mesh=True, thk_front=0.0032, eyelets=False, strap='snap'),
)[KIND]

UV_FAB = (0.985, 1 - 0.985)   # en Blender v = 1 - v_glTF
UV_CORD = (0.998, 1 - 0.998)
UV_MET = (0.998, 1 - 0.990)
K_PRINT, K_FAB, K_CORD, K_MET = 0, 1, 2, 3

# ---------------------------------------------------------------- cabeza
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=HEAD)
head = bpy.context.selected_objects[0]
head.name = 'maniqui'
HV = np.array([head.matrix_world @ v.co for v in head.data.vertices])
TOP = HV[:, 2].max()
polys = [tuple(p.vertices) for p in head.data.polygons if min(HV[k, 2] for k in p.vertices) > TOP - 0.32]
bvh = BVHTree.FromPolygons([Vector(v) for v in HV], polys)
YC = -0.018
# La cabeza del maniquí no es exactamente simétrica ni mira exacto al frente: se busca su plano de
# simetría (en la línea de la gorra) y se lleva la cabeza a ese marco; la gorra se arma simétrica en x = 0.
from mathutils.kdtree import KDTree as _KD
_ring = []
for zz in (TOP - 0.075, TOP - 0.09, TOP - 0.105):
    for a in np.radians(np.arange(0, 360, 2)):
        d_ = np.array([math.sin(a), -math.cos(a), 0]); o_ = np.array([0, YC, zz])
        loc, n_, i_, dd = bvh.ray_cast(Vector(o_), Vector(d_), 0.5)
        _ring.append(o_ + d_ * dd)
_ring = np.array(_ring)
best = None
for yaw in np.radians(np.arange(-6, 6.01, 0.25)):
    cy, sy = math.cos(yaw), math.sin(yaw)
    for x0 in np.arange(-0.005, 0.0051, 0.0005):
        q = _ring - np.array([x0, YC, 0]); q = np.stack([cy * q[:, 0] + sy * q[:, 1], -sy * q[:, 0] + cy * q[:, 1], q[:, 2]], 1)
        kd_ = _KD(len(q))
        for k_, v_ in enumerate(q): kd_.insert(v_, k_)
        kd_.balance()
        err = np.mean([kd_.find((-v_[0], v_[1], v_[2]))[2] for v_ in q[::3]])
        if best is None or err < best[0]:
            best = (err, yaw, x0)
err0, YAW, X0 = best
print('cabeza: plano de simetria yaw %.2f grados, x %.1f mm, desvio medio espejo %.2f mm' % (math.degrees(YAW), X0 * 1000, err0 * 1000))
Mh = Matrix.Translation((0, YC, 0)) @ Matrix.Rotation(-YAW, 4, 'Z') @ Matrix.Translation((-X0, -YC, 0))
head.data.transform(head.matrix_world.inverted() @ Mh @ head.matrix_world); head.data.update()
HV = np.array([head.matrix_world @ v.co for v in head.data.vertices])
bvh = BVHTree.FromPolygons([Vector(v) for v in HV], polys)


def hit(o, d):
    loc, n, i, dist = bvh.ray_cast(Vector(o), Vector(d), 0.5)
    if dist is None:
        raise RuntimeError('sin impacto %s %s' % (o, d))
    return dist


def nz(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- banda (borde de la corona)
N = 360
deg = np.arange(N)
sdeg = ((deg + 180) % 360) - 180
th = np.radians(deg)
hdir = np.stack([np.sin(th), -np.cos(th), np.zeros(N)], 1)  # 0° = frente (-Y)
zf = TOP - P['zf']
zbk = TOP - P['zbk']
tp = math.tan(math.radians(P['pitch']))
CC = P['drop'] / P['wh'] ** 2
zb = np.full(N, zf)


GB = np.full(N, P['gapb']); HEADB = np.zeros((N, 3))
THK_BAND = 0.0025   # tela + tafilete en el borde
GAP_IN = 0.0022     # separación cabeza - tafilete
MIR = (N - np.arange(N)) % N  # columna espejo (x -> -x)


def symm(A, flipx=False):
    Am = A[MIR].copy()
    if flipx:
        Am[..., 0] *= -1
    return 0.5 * (A + Am)


def band(zb):
    B = np.zeros((N, 3))
    for i in range(N):
        o = np.array([0, YC, zb[i]])
        r_ = hit(o, hdir[i]); HEADB[i] = o + hdir[i] * r_
        B[i] = o + hdir[i] * (r_ + GB[i])
    return symm(B, True)  # la cabeza no es exacta: la gorra sí es simétrica


for it in range(4):
    B = band(zb)
    yf = B[0, 1]
    ztop = lambda X, Y: zf + tp * (Y - yf) - CC * X ** 2
    # la visera arranca donde termina el frente de la corona (sienes): tan ancha como la corona allí
    whx = np.abs(B[:120, 0]).max() - 0.0022
    tc = next(i for i in range(30, 120) if abs(B[i, 0]) >= whx)
    P['wh'] = whx; CC = P['drop'] / whx ** 2
    ztop = lambda X, Y: zf + tp * (Y - yf) - CC * X ** 2
    new = zb.copy()
    for i in range(N):
        if abs(sdeg[i]) <= tc:
            new[i] = ztop(B[i, 0], B[i, 1]) - 0.0015
    zc = 0.5 * (new[tc] + new[N - tc]); m0 = 0.5 * ((new[tc] - new[tc - 1]) + (new[N - tc] - new[N - tc + 1]))
    L = 180 - tc
    for i in range(N):
        a = abs(sdeg[i])
        if a > tc:
            s = (a - tc) / L
            new[i] = (2 * s ** 3 - 3 * s ** 2 + 1) * zc + (s ** 3 - 2 * s ** 2 + s) * L * m0 + (-2 * s ** 3 + 3 * s ** 2) * zbk
    zb = new


def sdist(p):
    loc, nrm, idx, d = bvh.find_nearest(Vector(p), 0.05)
    if loc is None:
        return 0.05, 1.0
    v = np.array(p) - np.array(loc)
    out_ = np.array(loc) - np.array([0, YC, TOP - 0.095])   # hacia fuera de la cabeza (las normales del .obj no son fiables)
    return (d if np.dot(v, out_) >= 0 else -d), abs(np.dot(nz(v), np.array(nrm))) if d > 1e-6 else 1.0


# borde: separación pareja (medida a la superficie más cercana de la cabeza, no en horizontal)
for it in range(6):
    B = band(zb)
    for i in range(N):
        loc, nh, _, _ = bvh.find_nearest(Vector(B[i]), 0.3)
        nh = np.array(nh); nh = nh if np.dot(nh, np.array(loc) - np.array([0, YC, TOP - 0.095])) > 0 else -nh
        d = min(sdist(B[i])[0], sdist(B[MIR[i]])[0])
        GB[i] += (GAP_IN + THK_BAND - d) / max(abs(np.dot(hdir[i], nh)), 0.35)
    GB = symm(GB)
B = band(zb)
yf = B[0, 1]
WH = 0.5 * (abs(B[tc, 0]) + abs(B[N - tc, 0]))
print('tc', tc, 'WH', WH)

# ---------------------------------------------------------------- corona
C = np.array([0, YC, TOP - 0.095])
dT = nz(np.array([0, -0.004, TOP]) - C)
M = 46
ts = np.linspace(0, 0.985, M)
dB = nz(B - C)


def slerp(a, b, t):
    om = math.acos(np.clip(np.dot(a, b), -1, 1))
    return (math.sin((1 - t) * om) * a + math.sin(t * om) * b) / math.sin(om)


tcF = min(tc, 82)  # costura lateral del frente = donde arranca la visera
side = int(round(tcF + (180 - tcF) / 2))
ex = np.array([1.0, 0, 0]); ey = np.cross(dT, ex)
rhoB = np.arccos(np.clip(dB @ dT, -1, 1))
alB = np.arctan2(dB @ ey, dB @ ex)
fx = [0, tcF, side, 180]; fy = [0, 60, 120, 180]
altop = np.radians(-90 + np.sign(sdeg) * np.interp(np.abs(sdeg), fx, fy))
alB = altop + (alB - altop + np.pi) % (2 * np.pi) - np.pi
D = np.zeros((N, M, 3)); RH = np.zeros((N, M))
for i in range(N):
    for j in range(M):
        t = ts[j]; w = float(sstep(0.15, 1.0, t))
        rho = rhoB[i] * (1 - t); al = alB[i] * (1 - w) + altop[i] * w
        D[i, j] = math.cos(rho) * dT + math.sin(rho) * (math.cos(al) * ex + math.sin(al) * ey)
    D[i] = nz(D[i])
for i in range(N):
    for j in range(M):
        RH[i, j] = hit(C, D[i, j])
RH = symm(RH)
rtop = hit(C, dT) + P['gtop']
delta = np.linalg.norm(B - C, axis=1) - RH[:, 0]
s = sstep(0.0, 0.55, ts)[None, :]
cosf = np.clip(np.cos(th), 0, 1)[:, None] ** 2
G = delta[:, None] * (1 - s) + P['gtop'] * s + P['fext'] * cosf * np.sin(np.pi * np.clip(ts / 0.9, 0, 1))[None, :] ** 0.8
R = RH + G


def gsmooth(A, sig_i, sig_j, keep0=True):
    out = A.copy()
    ki = np.exp(-0.5 * (np.arange(-3 * sig_i, 3 * sig_i + 1) / sig_i) ** 2); ki /= ki.sum()
    kj = np.exp(-0.5 * (np.arange(-3 * sig_j, 3 * sig_j + 1) / sig_j) ** 2); kj /= kj.sum()
    r = len(ki) // 2
    out = sum(w * np.roll(out, k - r, axis=0) for k, w in enumerate(ki))
    rj = len(kj) // 2
    pad = np.pad(out, ((0, 0), (rj, rj)), mode='edge')
    out = sum(w * pad[:, k:k + out.shape[1]] for k, w in enumerate(kj))
    if keep0:
        out[:, 0] = A[:, 0]
    return out


for _ in range(3):
    R = gsmooth(R, 4, 2)
thk = np.full((N, M), 0.0012)
thk += (THK_BAND - 0.0012) * (1 - sstep(0.0, 0.22, ts))[None, :]  # tafilete por dentro
frontw = sstep(tcF + 6, tcF - 6, np.abs(sdeg).astype(float))[:, None]
thk = np.maximum(thk, P['thk_front'] * frontw)
GMIN = GAP_IN + 0.004 * sstep(0.15, 0.6, ts)   # arriba algo más de aire


def grid_normals0(Pg):
    di = np.roll(Pg, -1, 0) - np.roll(Pg, 1, 0)
    dj = np.gradient(Pg, axis=1)
    n = nz(np.cross(di, dj))
    return n * np.sign(np.sum(n * (Pg - C), -1))[..., None]


for it in range(4):
    P0 = C + D * R[..., None]
    PIn = P0 - grid_normals0(P0) * thk[..., None]
    need = np.zeros((N, M))
    for i in range(N):
        for j in range(1, M):
            d, c = sdist(PIn[i, j])
            need[i, j] = max(0.0, GMIN[j] - d) / max(c, 0.5)
    R = R + symm(need) * 1.1
    if it < 3:
        R = gsmooth(R, 2, 1)
P0 = C + D * R[..., None]


def row_arc(Pg):
    seg = np.linalg.norm(np.roll(Pg, -1, axis=0) - Pg, axis=2)  # i -> i+1
    return seg


def mer_arc(Pg):
    seg = np.linalg.norm(np.diff(Pg, axis=1), axis=2)
    return np.concatenate([np.zeros((Pg.shape[0], 1)), np.cumsum(seg, 1)], 1)


def rel_row(seg, c):
    """distancia con signo a lo largo de cada fila desde la columna c (N, M)."""
    cs = np.concatenate([np.zeros((1, seg.shape[1])), np.cumsum(np.roll(seg, -c, axis=0), 0)[:-1]], 0)  # desde c hacia +
    tot = seg.sum(0)[None, :]
    cs = np.where(cs > tot / 2, cs - tot, cs)
    return np.roll(cs, c, axis=0)


seg0 = row_arc(P0)
SEAMS = ([0] if P['center_seam'] else []) + [tcF, side, 180, N - side, N - tcF]
dseam = np.min(np.stack([np.abs(rel_row(seg0, s_)) for s_ in SEAMS]), 0)
att = (1 - sstep(0.93, 0.975, ts))[None, :]
off = (-0.0008 * np.exp(-(dseam / 0.0011) ** 2) + 0.00035 * np.exp(-((dseam - 0.0028) / 0.0016) ** 2)) * att
Pp = P0 + D * off[..., None]
TOPP = C + dT * rtop


def grid_normals(Pg):
    di = np.roll(Pg, -1, 0) - np.roll(Pg, 1, 0)
    dj = np.gradient(Pg, axis=1)
    n = nz(np.cross(di, dj))
    sgn = np.sign(np.sum(n * (Pg - C), -1))[..., None]
    return n * sgn


NP = grid_normals(Pp)
H = mer_arc(Pp)
SEG = row_arc(Pp)
DBACK = rel_row(SEG, 180)
DFRONT = rel_row(SEG, 0)

# ---------------------------------------------------------------- acumulador de malla
V, F, UV, KF = [], [], [], []


def addv(p):
    V.append(tuple(p)); return len(V) - 1


def addf(idx, uvs, kind, ref=None):
    idx = list(idx); uvs = list(uvs)
    # sin aristas de largo cero (p. ej. las puntas de la visera): el cuadro queda triángulo o se descarta
    k = 0
    while k < len(idx) and len(idx) >= 3:
        if np.linalg.norm(np.array(V[idx[k]]) - np.array(V[idx[(k + 1) % len(idx)]])) < 1e-7:
            del idx[(k + 1) % len(idx)]; del uvs[(k + 1) % len(uvs)]
        else:
            k += 1
    if len(idx) < 3:
        return
    a_, b_, c_ = (np.array(V[k]) for k in idx[:3])
    if len(idx) == 3 and np.linalg.norm(np.cross(b_ - a_, c_ - a_)) < 2e-12:
        return
    if ref is not None:
        a, b, c = (np.array(V[k]) for k in idx[:3])
        n = np.cross(b - a, c - a)
        if len(idx) == 4:
            n = np.cross(np.array(V[idx[2]]) - a, np.array(V[idx[3]]) - np.array(V[idx[1]]))
        if np.dot(n, ref) < 0:
            idx.reverse(); uvs.reverse()
    F.append(idx); UV.append(uvs); KF.append(kind)


def fab(n):
    return [UV_FAB] * n


# ---------------------------------------------------------------- mapeo (a, h) -> superficie
def make_mapper(cc, PG=None, NG=None):
    PG = Pp if PG is None else PG; NG = NP if NG is None else NG
    cols = (np.arange(-180, 181) + cc) % N
    Pr = PG[cols]
    seg = np.linalg.norm(np.diff(Pr, axis=0), axis=2)
    S = np.vstack([np.zeros((1, M)), np.cumsum(seg, 0)]); S -= S[180]
    Hc = H[cc]
    ar = np.arange(361)

    def f(a, h):
        jf = float(np.interp(h, Hc, np.arange(M))); j0 = min(int(jf), M - 2); w = jf - j0
        ps, ns, ks = [], [], []
        for j in (j0, j0 + 1):
            k = float(np.interp(a, S[:, j], ar)); k0 = min(int(k), 359); wk = k - k0
            c0, c1 = cols[k0], cols[k0 + 1]
            ps.append(PG[c0, j] * (1 - wk) + PG[c1, j] * wk)
            ns.append(NG[c0, j] * (1 - wk) + NG[c1, j] * wk)
            ks.append(cc - 180 + k)
        p = ps[0] * (1 - w) + ps[1] * w
        n = ns[0] * (1 - w) + ns[1] * w
        return p, n / np.linalg.norm(n), (ks[0] * (1 - w) + ks[1] * w) % N, jf
    f.Hc = Hc
    return f


# ---------------------------------------------------------------- UV del frente
front_cols = [i for i in range(N) if abs(sdeg[i]) <= tcF]
su = DFRONT[front_cols]; sv = H[front_cols]
Htop = H[0, -1] + np.linalg.norm(TOPP - Pp[0, -1])
KU = 0.47 / max(2 * np.abs(su).max(), Htop)
Hc_ = Htop / 2


def unfold_front():
    cols = [(i % N) for i in range(-tcF, tcF + 1)]
    vid = {}
    vv = []
    for a, i in enumerate(cols):
        for j in range(M):
            vid[(i, j)] = len(vv); vv.append(tuple(Pp[i, j]))
    vt = len(vv); vv.append(tuple(TOPP))
    ff = []
    for a in range(len(cols) - 1):
        i, i1 = cols[a], cols[a + 1]
        for j in range(M - 1):
            ff.append([vid[(i, j)], vid[(i1, j)], vid[(i1, j + 1)], vid[(i, j + 1)]])
        ff.append([vid[(i, M - 1)], vid[(i1, M - 1)], vt])
    m = bpy.data.meshes.new('tmpfront'); m.from_pydata(vv, [], ff); m.uv_layers.new()
    o = bpy.data.objects.new('tmpfront', m); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.0)
    bpy.ops.object.mode_set(mode='OBJECT')
    uvv = np.zeros((len(vv), 2))
    for lp, l in zip(m.loops, m.uv_layers[0].data):
        uvv[lp.vertex_index] = l.uv
    bpy.data.objects.remove(o); bpy.data.meshes.remove(m)
    # costura central vertical, el botón arriba (v de Blender crece hacia arriba)
    b0 = uvv[vid[(0, 0)]]; b1 = uvv[vt]
    d = b1 - b0; ang = math.atan2(d[0], d[1])
    R2 = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
    uvv = (uvv - b0) @ R2.T
    # espejo: la columna i y la -i quedan simétricas respecto de u = 0
    sym = uvv.copy()
    for (i, j), k in vid.items():
        km = vid[((N - i) % N, j)]
        sym[k] = 0.5 * (uvv[k] + uvv[km] * np.array([-1, 1]))
    sym[vt, 0] = 0
    w = 2 * np.abs(sym[:, 0]).max(); h = sym[:, 1].max() - sym[:, 1].min()
    sc = 0.47 / max(w, h)
    vmid = 0.5 * (sym[:, 1].max() + sym[:, 1].min())
    out = {}
    for key, k in vid.items():
        out[key] = (0.25 + sym[k, 0] * sc, 0.75 + (sym[k, 1] - vmid) * sc)
    return out, (0.25, 0.75 + (sym[vt, 1] - vmid) * sc)


UVF, UV_TOP_FRONT_ = unfold_front()


def uv_front(i, j):
    return UVF[(i % N, j)]


def _old_uv_front(i, j):
    u = 0.25 + DFRONT[i, j] * KU
    vg = 0.25 + (Hc_ - H[i, j]) * KU
    return (u, 1 - vg)


UV_TOP_FRONT = UV_TOP_FRONT_

# ---------------------------------------------------------------- caparazón de la corona
aw, ah = 0.035, 0.054


def in_arch(d, h, grow=0.0):
    return (abs(d) / (aw + grow)) ** 2.5 + (max(h, 0) / (ah + grow)) ** 2.5 < 1


PI_ = P0 - grid_normals(P0) * thk[..., None]
# tafilete: asienta parejo sobre la cabeza (separación GAP_IN) en la franja del borde
for i in range(N):
    for j in range(M):
        w = 1 - float(sstep(0.10, 0.22, ts[j]))
        if w <= 0:
            continue
        loc, nh, _, _ = bvh.find_nearest(Vector(PI_[i, j]), 0.05)
        loc = np.array(loc); nh = np.array(nh)
        if np.dot(nh, loc - np.array([0, YC, TOP - 0.095])) < 0:
            nh = -nh
        q = PI_[i, j] * (1 - w) + (loc + nh * GAP_IN) * w
        if np.dot(Pp[i, j] - q, NP[i, j]) < 0.0008:
            q = q + NP[i, j] * (np.dot(Pp[i, j] - q, NP[i, j]) - 0.0008)
        PI_[i, j] = q
PI_ = symm(PI_, True)

oi = np.zeros((N, M), int); ii = np.zeros((N, M), int)
for i in range(N):
    for j in range(M):
        oi[i, j] = addv(Pp[i, j])
for i in range(N):
    for j in range(M):
        ii[i, j] = addv(PI_[i, j])
otop = addv(TOPP); itop = addv(TOPP - nz(TOPP - C) * 0.0012)


def is_front_face(i):
    a = sdeg[i] + 0.5 if sdeg[i] != 179 else 179.5
    return abs(a) < tcF


kept = []
for i in range(N):
    i1 = (i + 1) % N
    for j in range(M - 1):
        dc = 0.5 * (DBACK[i, j] + DBACK[i1, j + 1]) if abs(DBACK[i, j] - DBACK[i1, j]) < 0.05 else DBACK[i, j]
        hc = 0.25 * (H[i, j] + H[i1, j] + H[i, j + 1] + H[i1, j + 1])
        if abs(sdeg[i]) > 120 and in_arch(dc, hc):  # (cerca del frente la distancia a la espalda cambia de signo)
            continue
        if P['mesh'] and not is_front_face(i):
            ds = 0.5 * (dseam[i, j] + dseam[i1, j])
            if ds > 0.0045 and hc > 0.011 and ts[j] < 0.88 and not (abs(sdeg[i]) > 120 and in_arch(dc, hc, 0.0085)):  # vista de tela alrededor del arco
                continue
        kept.append((i, j))
kept_set = set(kept)
edges = {}
for (i, j) in kept:
    i1 = (i + 1) % N
    q = [oi[i, j], oi[i1, j], oi[i1, j + 1], oi[i, j + 1]]
    qi = [ii[i, j], ii[i1, j], ii[i1, j + 1], ii[i, j + 1]]
    if is_front_face(i):
        uvs = [uv_front(i, j), uv_front(i1, j), uv_front(i1, j + 1), uv_front(i, j + 1)]
        if sdeg[i1] == 0 and sdeg[i] == -1:
            pass
        F.append(q); UV.append(uvs); KF.append(K_PRINT)
    else:
        F.append(q); UV.append(fab(4)); KF.append(K_FAB)
    F.append(qi[::-1]); UV.append(fab(4)); KF.append(K_FAB)
    for a_, b_ in zip(q, q[1:] + q[:1]):
        edges[(a_, b_)] = True
# tapa superior (abanico al botón)
for i in range(N):
    i1 = (i + 1) % N
    tri = [oi[i, M - 1], oi[i1, M - 1], otop]
    if is_front_face(i):
        F.append(tri); UV.append([uv_front(i, M - 1), uv_front(i1, M - 1), UV_TOP_FRONT]); KF.append(K_PRINT)
    else:
        F.append(tri); UV.append(fab(3)); KF.append(K_FAB)
    F.append([ii[i1, M - 1], ii[i, M - 1], itop]); UV.append(fab(3)); KF.append(K_FAB)
    edges[(oi[i, M - 1], oi[i1, M - 1])] = True
    edges[(oi[i1, M - 1], otop)] = True; edges[(otop, oi[i, M - 1])] = True
o2i = {oi[i, j]: ii[i, j] for i in range(N) for j in range(M)}
for (a_, b_) in list(edges):
    if (b_, a_) in edges or a_ == otop or b_ == otop:
        continue
    F.append([b_, a_, o2i[a_], o2i[b_]]); UV.append(fab(4)); KF.append(K_FAB)

# ---------------------------------------------------------------- avíos: pespuntes
def dash_line(pts, nrms, pitch=0.0034, L=0.0024, W=0.00065, Hh=0.00028, uvf=None, kind=K_FAB):
    pts = np.asarray(pts); nrms = np.asarray(nrms)
    if len(pts) < 2:
        return
    sl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    nd = int((sl[-1] - L) // pitch) + 1
    st = (sl[-1] - ((nd - 1) * pitch + L)) / 2
    for s0 in st + pitch * np.arange(nd):
        c = s0 + L / 2
        p = np.array([np.interp(c, sl, pts[:, k]) for k in range(3)])
        n = nz(np.array([np.interp(c, sl, nrms[:, k]) for k in range(3)]))
        a = np.array([np.interp(s0, sl, pts[:, k]) for k in range(3)])
        b = np.array([np.interp(s0 + L, sl, pts[:, k]) for k in range(3)])
        t = b - a; t = t - n * np.dot(t, n); t = nz(t)
        bn = np.cross(n, t)
        base = p - n * 0.00012
        uv = uvf(p) if uvf else UV_FAB
        k = K_PRINT if (uvf and uv != UV_FAB) else kind
        vb = [addv(base + t * sx * L / 2 + bn * sy * W / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        vt = [addv(base + n * Hh + t * sx * (L / 2 - 0.0003) + bn * sy * W * 0.3) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        addf(vt, [uv] * 4, k, n)
        for q in range(4):
            q1 = (q + 1) % 4
            mid = 0.25 * sum(np.array(V[x]) for x in (vb[q], vb[q1]))
            addf([vb[q], vb[q1], vt[q1], vt[q]], [uv] * 4, k, mid * 2 - p)


def uv_at_point(p):
    """UV del frente para un punto de la corona (por la columna/fila más cercana)."""
    d = Pp - p
    i, j = np.unravel_index(np.argmin(np.einsum('ijk,ijk->ij', d, d)), (N, M))
    if abs(sdeg[i]) < tcF - 0.5:
        return uv_front(i, j)
    return UV_FAB


SURF_OUT = 0.0
for s_ in SEAMS:
    mp = make_mapper(s_)
    hmax = mp.Hc[-1] * 0.93
    h0 = 0.004
    if s_ == 180:
        h0 = ah + 0.006
    for sg in (-1, 1):
        pts, ns = [], []
        for h in np.arange(h0, hmax, 0.001):
            p, n, _, _ = mp(sg * 0.0029, h)
            pts.append(p + n * SURF_OUT); ns.append(n)
        dash_line(pts, ns, uvf=uv_at_point)

# pespunte del tafilete alrededor (a 8 mm del borde)
mp0 = make_mapper(0)
pts, ns = [], []
for i in [(180 + k) % N for k in range(N + 1)]:
    if abs(DBACK[i, 0]) < aw + 0.006:
        continue
    jf = float(np.interp(0.0085, H[i], np.arange(M))); j0 = int(jf); w = jf - j0
    pts.append(Pp[i, j0] * (1 - w) + Pp[i, j0 + 1] * w); ns.append(NP[i, j0])
dash_line(pts, ns, uvf=uv_at_point)

# ---------------------------------------------------------------- ojales bordados
def eyelet(p, n, R=0.0023, rw=0.00085, rh=0.00045):
    e1 = nz(np.cross(n, [0, 0, 1]) if abs(n[2]) < 0.9 else np.cross(n, [1, 0, 0])); e2 = np.cross(n, e1)
    na, nb = 20, 6
    idx = [[addv(p + (R + rw * math.cos(math.pi * b / (nb - 1))) * (math.cos(2 * math.pi * a / na) * e1 + math.sin(2 * math.pi * a / na) * e2)
                 + n * (rh * math.sin(math.pi * b / (nb - 1)) - 0.0002)) for b in range(nb)] for a in range(na)]
    for a in range(na):
        a1 = (a + 1) % na
        for b in range(nb - 1):
            q = [idx[a][b], idx[a1][b], idx[a1][b + 1], idx[a][b + 1]]
            ctr = p + (R) * (math.cos(2 * math.pi * (a + .5) / na) * e1 + math.sin(2 * math.pi * (a + .5) / na) * e2)
            mid = np.mean([V[k] for k in q], 0)
            addf(q, [UV_CORD] * 4, K_CORD, mid - ctr)
    c = addv(p + n * 0.00003)
    for a in range(na):
        a1 = (a + 1) % na
        addf([idx[a][nb - 1], idx[a1][nb - 1], c], [UV_CORD] * 3, K_CORD, n)


if P['eyelets']:
    half = [0, tcF, side, 180]
    for k in range(3):
        cc = int(round((half[k] + half[k + 1]) / 2))
        for c2 in (cc, N - cc):
            mp = make_mapper(c2)
            p, n, _, _ = mp(0.0, mp.Hc[-1] * 0.6)
            eyelet(p, n)

# ---------------------------------------------------------------- botón
def dome(p, n, Rb, Hb, uv, kind, sink=0.0006):
    e1 = nz(np.cross(n, [0, 0, 1]) if abs(n[2]) < 0.9 else np.cross(n, [1, 0, 0])); e2 = np.cross(n, e1)
    na, nr = 24, 7
    rows = []
    for r in range(1, nr + 1):
        ph = (math.pi / 2) * r / nr
        rows.append([addv(p + n * (Hb * math.cos(ph) - sink) + Rb * math.sin(ph) * (math.cos(2 * math.pi * a / na) * e1 + math.sin(2 * math.pi * a / na) * e2)) for a in range(na)])
    tp_ = addv(p + n * (Hb - sink))
    for a in range(na):
        a1 = (a + 1) % na
        addf([rows[0][a], rows[0][a1], tp_], [uv] * 3, kind, n)
        for r in range(nr - 1):
            q = [rows[r][a], rows[r][a1], rows[r + 1][a1], rows[r + 1][a]]
            addf(q, [uv] * 4, kind, np.mean([V[k] for k in q], 0) - (p - n * Hb))


ntop = nz(TOPP - C)
dome(TOPP, ntop, 0.0095, 0.0048, UV_FAB, K_FAB)

# ---------------------------------------------------------------- ribete del arco trasero
mpb = make_mapper(180)
curve = []
for phi in np.linspace(math.pi, 0, 90):
    c_, s_ = math.cos(phi), math.sin(phi)
    d = aw * np.sign(c_) * abs(c_) ** 0.8
    h = ah * abs(s_) ** 0.8
    curve.append(mpb(d, h)[:2])
pts = np.array([c[0] for c in curve]); nrs = np.array([c[1] for c in curve])
thk_b = 0.0012
ring = []
for k in range(len(pts)):
    t = pts[min(k + 1, len(pts) - 1)] - pts[max(k - 1, 0)]
    n = nrs[k]; t = nz(t - n * np.dot(t, n)); bn = np.cross(n, t)
    ctr = pts[k] - n * thk_b / 2
    ring.append([addv(ctr + bn * 0.0040 * math.cos(2 * math.pi * a / 14) + n * (thk_b / 2 + 0.0009) * math.sin(2 * math.pi * a / 14)) for a in range(14)])
    ring[-1].append(addv(ctr))
for k in range(len(ring) - 1):
    for a in range(14):
        a1 = (a + 1) % 14
        q = [ring[k][a], ring[k][a1], ring[k + 1][a1], ring[k + 1][a]]
        addf(q, fab(4), K_FAB, np.mean([V[x] for x in q], 0) - V[ring[k][14]])

# trucker: pespunte de la vista alrededor del arco (borde de tela parejo, tapa el escalón de la malla)
if P['mesh']:
    g_ = 0.0085
    rg = []
    for phi in np.linspace(math.pi, 0, 110):
        c_, s_ = math.cos(phi), math.sin(phi)
        p_, n_, _, _ = mpb((aw + g_) * np.sign(c_) * abs(c_) ** 0.8, (ah + g_) * abs(s_) ** 0.8)
        rg.append((p_, n_))
    rings2 = []
    for k in range(len(rg)):
        t = rg[min(k + 1, len(rg) - 1)][0] - rg[max(k - 1, 0)][0]
        p_, n_ = rg[k]; t = nz(t - n_ * np.dot(t, n_)); bn = np.cross(n_, t)
        ctr = p_ - n_ * 0.0002
        rings2.append((ctr, [addv(ctr + bn * 0.0032 * math.cos(2 * math.pi * a / 10) + n_ * 0.0007 * math.sin(2 * math.pi * a / 10)) for a in range(10)]))
    for k in range(len(rings2) - 1):
        (c0, r0), (c1, r1) = rings2[k], rings2[k + 1]
        for a in range(10):
            a1 = (a + 1) % 10
            q = [r0[a], r0[a1], r1[a1], r1[a]]
            addf(q, fab(4), K_FAB, np.mean([V[x] for x in q], 0) - (c0 + c1) / 2)

# ---------------------------------------------------------------- cinta trasera
def ribbon(mp, a0, a1, h0, h1, out, uv, kind, thick=0.0012, na=40):
    """Cinta sobre la superficie (offset 'out' por la normal, número o función de a), con grosor y cantos."""
    A = np.linspace(a0, a1, na); Hs = [h0, h1]
    top, bot = [], []
    for a in A:
        rt, rb = [], []
        o_ = out(a) if callable(out) else out
        for h in Hs:
            p, n, _, _ = mp(a, h)
            rt.append(addv(p + n * (o_ + thick))); rb.append(addv(p + n * o_))
        top.append(rt); bot.append(rb)
    for k in range(na - 1):
        p_, n_, _, _ = mp(A[k], (h0 + h1) / 2)
        addf([top[k][0], top[k + 1][0], top[k + 1][1], top[k][1]], [uv] * 4, kind, n_)
        addf([bot[k][0], bot[k + 1][0], bot[k + 1][1], bot[k][1]], [uv] * 4, kind, -n_)
        for e, sgn in ((0, -1), (1, 1)):
            q = [top[k][e], top[k + 1][e], bot[k + 1][e], bot[k][e]]
            addf(q, [uv] * 4, kind, np.mean([V[x] for x in q], 0) - p_)
    for k, sgn in ((0, -1), (na - 1, 1)):
        q = [top[k][0], top[k][1], bot[k][1], bot[k][0]]
        p_, n_, _, _ = mp(A[k], (h0 + h1) / 2)
        addf(q, [uv] * 4, kind, np.mean([V[x] for x in q], 0) - mp(A[k] - sgn * 0.01, (h0 + h1) / 2)[0])


def tube_path(mp, pts2d, out, r, uv, kind, closed=False, seg=8):
    P3 = []; N3 = []
    for a, h in pts2d:
        p, n, _, _ = mp(a, h); P3.append(p + n * out); N3.append(n)
    rings = []
    for k in range(len(P3)):
        t = P3[(k + 1) % len(P3)] - P3[k - 1] if closed else P3[min(k + 1, len(P3) - 1)] - P3[max(k - 1, 0)]
        n = N3[k]; t = nz(t - n * np.dot(t, n)); bn = np.cross(n, t)
        rings.append((P3[k], [addv(P3[k] + r * (math.cos(2 * math.pi * s / seg) * bn + math.sin(2 * math.pi * s / seg) * n)) for s in range(seg)]))
    rng = range(len(rings)) if closed else range(len(rings) - 1)
    for k in rng:
        (c0, r0), (c1, r1) = rings[k], rings[(k + 1) % len(rings)]
        for s in range(seg):
            s1 = (s + 1) % seg
            q = [r0[s], r0[s1], r1[s1], r1[s]]
            addf(q, [uv] * 4, kind, np.mean([V[x] for x in q], 0) - (c0 + c1) / 2)


def tucked(base):
    """a ras de la tela en la abertura; detrás de los paneles pasa por dentro del tafilete."""
    return lambda a: base - (THK_BAND + 0.0006) * float(sstep(aw - 0.0045, aw + 0.0035, abs(a)))


def flat_frame(mp, ac, hc, w, hh, bar, out, thick, uv, kind, nseg=56):
    """marco plano (hebilla): anillo de rectángulo redondeado sobre la superficie."""
    def rr(k, shrink):
        a_ = 2 * math.pi * k / nseg; c_, s_ = math.cos(a_), math.sin(a_)
        return (ac + (w / 2 - shrink) * np.sign(c_) * abs(c_) ** 0.3, hc + (hh / 2 - shrink) * np.sign(s_) * abs(s_) ** 0.3)
    loops = []
    for shrink in (0, bar):
        lt, lb = [], []
        for k in range(nseg):
            a, h = rr(k, shrink); p, n, _, _ = mp(a, h)
            lt.append(addv(p + n * (out + thick))); lb.append(addv(p + n * out))
        loops.append((lt, lb))
    (ot, ob), (it_, ib) = loops
    pc, nc, _, _ = mp(ac, hc)
    for k in range(nseg):
        k1 = (k + 1) % nseg
        addf([ot[k], ot[k1], it_[k1], it_[k]], [uv] * 4, kind, nc)
        addf([ob[k], ob[k1], ib[k1], ib[k]], [uv] * 4, kind, -nc)
        for (L1, L2, sg) in ((ot, ob, 1), (it_, ib, -1)):
            q = [L1[k], L1[k1], L2[k1], L2[k]]
            addf(q, [uv] * 4, kind, sg * (np.mean([V[x] for x in q], 0) - pc))


NV_STRAP0 = len(V)
SW0, SW1 = 0.0005, 0.0165   # correa de 1,6 cm al pie de la abertura
AEND = aw + 0.016
if P['strap'] == 'buckle':
    ribbon(mpb, -AEND, AEND, SW0, SW1, tucked(-0.0015), UV_FAB, K_FAB, na=70)
    bx = aw - 0.0105
    ribbon(mpb, -0.006, bx + 0.003, SW0 + 0.0012, SW1 - 0.0012, -0.0003, UV_FAB, K_FAB, thick=0.0011, na=24)  # punta de la correa
    hc_ = (SW0 + SW1) / 2
    flat_frame(mpb, bx, hc_, 0.0105, 0.0205, 0.0019, 0.0009, 0.0007, UV_MET, K_MET)
    ribbon(mpb, bx - 0.0009, bx + 0.0009, hc_ - 0.0085, hc_ + 0.0085, 0.0009, UV_MET, K_MET, thick=0.0007, na=3)  # barra central
else:
    ribbon(mpb, -AEND, 0.013, SW0, SW1, tucked(-0.0016), UV_FAB, K_FAB, thick=0.0013, na=70)
    ribbon(mpb, -0.017, AEND, SW0, SW1, tucked(-0.0002), UV_FAB, K_FAB, thick=0.0013, na=70)
    hc_ = (SW0 + SW1) / 2
    a = -0.0245
    while a > -(aw - 0.005):  # botones del lado de adentro, a la vista
        p, n, _, _ = mpb(a, hc_)
        dome(p + n * (-0.0003), n, 0.0024, 0.0015, UV_FAB, K_FAB, sink=0); a -= 0.0072
    for a in (-0.010, -0.0028, 0.0044):  # los que pasan por los agujeros
        p, n, _, _ = mpb(a, hc_)
        dome(p + n * 0.0011, n, 0.0022, 0.0013, UV_FAB, K_FAB, sink=0)
    a = 0.0116
    while a < aw - 0.004:  # agujeros libres
        p, n, _, _ = mpb(a, hc_)
        dome(p + n * 0.00112, n, 0.0017, 0.0001, UV_CORD, K_CORD, sink=0); a += 0.0072

NV_STRAP1 = len(V)
# ---------------------------------------------------------------- malla trucker (huecos hexagonales)
if P['mesh']:
    PIT, RV = 0.0027, 0.00098
    bounds = [tcF, side, 180, N - side, N - tcF]
    for k in range(4):
        a0, a1 = bounds[k], bounds[k + 1]
        cc = (a0 + a1) // 2 if k < 2 else N - (bounds[3 - k] + bounds[4 - k]) // 2
        mp = make_mapper(cc, Pp - NP * 0.0005)
        half = [abs(DFRONT[a1, j] - DFRONT[a0, j]) / 2 if True else 0 for j in range(M)]
        half = np.array([0.5 * np.sum(SEG[a0:a1, j]) for j in range(M)])
        hmax = mp.Hc[-1] * 0.93
        holes = {}
        rmax = int(hmax / (PIT * 0.866)) + 2
        qmax = int(half[0] / PIT) + 4
        for r in range(0, rmax):
            for q in range(-qmax - r, qmax + 1):
                a = (q + r / 2) * PIT; h = 0.0055 + r * PIT * 0.866
                if h > hmax:
                    continue
                hw = float(np.interp(h, mp.Hc, half))
                if abs(a) > hw - 0.0012:
                    continue
                pc, nc, kc, jc = mp(a, h)
                if k in (1, 2):
                    db = float(np.interp(jc, np.arange(M), DBACK[int(round(kc)) % N]))
                    if in_arch(db, h, 0.0058):
                        continue
                verts = []
                for v in range(6):
                    ang = math.radians(30 + 60 * v)
                    p, n, _, _ = mp(a + RV * math.cos(ang), h + RV * math.sin(ang))
                    verts.append(addv(p))
                holes[(q, r)] = (verts, nc)
        for (q, r), (A, n) in holes.items():
            B_ = holes.get((q + 1, r)); C_ = holes.get((q, r + 1)); D_ = holes.get((q - 1, r + 1))
            if B_:
                addf([A[0][0] if False else A[0], A[5], B_[0][3], B_[0][2]], fab(4), K_FAB, n)
            if C_:
                addf([A[0], C_[0][4], C_[0][3], A[1]], fab(4), K_FAB, n)
            if D_:
                addf([A[1], D_[0][5], D_[0][4], A[2]], fab(4), K_FAB, n)
            if B_ and C_:
                addf([A[0], B_[0][2], C_[0][4]], fab(3), K_FAB, n)
            if C_ and D_:
                addf([A[1], C_[0][3], D_[0][5]], fab(3), K_FAB, n)
        print('panel', k, 'huecos', len(holes))

# ---------------------------------------------------------------- visera
Nu, Nr = 221, 18
fwd = lambda F: yf - F
# borde de adentro: la banda delantera, corrida 8 mm hacia atrás (queda dentro de la corona)
inner = [B[(i) % N] + np.array([0, 0.0035, 0]) for i in range(-tc, tc + 1)]
inner = np.array([[p[0], p[1]] for p in inner])
inner[0, 0] = -WH; inner[-1, 0] = WH
yc_ = 0.5 * (inner[0, 1] + inner[-1, 1]); inner[0, 1] = inner[-1, 1] = yc_
# la raíz de la visera no toca la cabeza: se adelanta donde haga falta (igual en los dos lados)
_zt = lambda x, y: zf + tp * (y - yf) - CC * x ** 2
sh = np.zeros(len(inner))
for k in range(len(inner)):
    x, y = inner[k]
    while min(sdist((x, y - sh[k], _zt(x, y - sh[k])))[0], sdist((x, y - sh[k], _zt(x, y - sh[k]) - 0.0032))[0]) < 0.0006 and sh[k] < 0.004:
        sh[k] += 0.0002
sh = np.maximum(sh, sh[::-1])
inner[:, 1] -= sh
inner[0, 1] = inner[-1, 1] = yc_ - max(sh[0], sh[-1])
Lb, Rc = P['lb'], P['rc']
out = [(-WH, yc_)]
# "D" suave: lados rectos desde la raíz hasta la línea del frente de la corona y, desde ahí, media
# elipse (semiejes WH y Lb): esquinas de ~6 cm de radio que pasan a un frente con curva amplia, sin ángulos.
BE = Lb
out += [(-WH, y) for y in np.linspace(yc_, fwd(Lb - BE), 40)[1:]]
out += [(-WH * math.cos(a), fwd(Lb - BE + BE * math.sin(a))) for a in np.linspace(0, math.pi, 241)[1:]]
out += [(WH, y) for y in np.linspace(fwd(Lb - BE), yc_, 40)[1:]]
out = np.array(out)


def resample(pl, n):
    sl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pl, axis=0), axis=1))])
    t = np.linspace(0, sl[-1], n)
    return np.stack([np.interp(t, sl, pl[:, 0]), np.interp(t, sl, pl[:, 1])], 1)


O2 = resample(out, Nu); I2 = resample(inner, Nu)
ON = np.zeros_like(O2)
for k in range(Nu):
    t = O2[min(k + 1, Nu - 1)] - O2[max(k - 1, 0)]
    ON[k] = nz(np.array([-t[1], t[0]]))
    if np.dot(ON[k], O2[k] - np.array([0, yf + 0.03])) < 0:
        ON[k] = -ON[k]
BT = 0.0032
zt = lambda x, y: zf + tp * (y - yf) - CC * x ** 2
nrm_b = lambda x, y: nz(np.array([2 * CC * x, -tp, 1.0]))
rr = 1 - (1 - np.linspace(0, 1, Nr)) ** 1.3
G2 = I2[:, None, :] * (1 - rr[None, :, None]) + O2[:, None, :] * rr[None, :, None]
tops = [[addv((x, y, zt(x, y))) for (x, y) in G2[k]] for k in range(Nu)]
bots = [[addv((x, y, zt(x, y) - BT)) for (x, y) in G2[k]] for k in range(Nu)]
for k in range(Nu - 1):
    for r in range(Nr - 1):
        q = [tops[k][r], tops[k + 1][r], tops[k + 1][r + 1], tops[k][r + 1]]
        addf(q, fab(4), K_FAB, (0, 0, 1))
        q = [bots[k][r], bots[k + 1][r], bots[k + 1][r + 1], bots[k][r + 1]]
        addf(q, fab(4), K_FAB, (0, 0, -1))
na = 9
edge = []
for k in range(Nu):
    x, y = O2[k]; z = zt(x, y)
    edge.append([addv((x + ON[k][0] * BT * 0.5 * math.sin(math.pi * a / (na - 1)), y + ON[k][1] * BT * 0.5 * math.sin(math.pi * a / (na - 1)),
                       z - BT / 2 + BT / 2 * math.cos(math.pi * a / (na - 1)))) for a in range(na)])
for k in range(Nu - 1):
    for a in range(na - 1):
        q = [edge[k][a], edge[k + 1][a], edge[k + 1][a + 1], edge[k][a + 1]]
        x, y = O2[k]
        addf(q, fab(4), K_FAB, (ON[k][0], ON[k][1], math.cos(math.pi * (a + .5) / (na - 1))))

# pespuntes de la visera: 8 hileras paralelas al borde, arriba y abajo
band_y = lambda x: float(np.interp(x, inner[:, 0], inner[:, 1])) - 0.0035
for row in range(8):
    d = 0.0045 + row * 0.0052
    Q = O2 - ON * d
    keep = [k for k in range(Nu) if Q[k, 1] < band_y(Q[k, 0]) - 0.003 and abs(Q[k, 0]) < WH - d + 1e-4]
    if len(keep) < 3:
        continue
    Qk = resample(Q[keep], 400)
    for sgn in (1, -1):
        pts = [np.array([x, y, zt(x, y) + (0.00002 if sgn > 0 else -BT - 0.00002)]) for x, y in Qk]
        ns = [nrm_b(x, y) * sgn for x, y in Qk]
        dash_line(pts, ns)

# ---------------------------------------------------------------- control de calidad (por código)
from mathutils.kdtree import KDTree
VA = np.array(V)
QA = []
keep = np.ones(len(V), bool); keep[NV_STRAP0:NV_STRAP1] = False
kd = KDTree(len(V))
for k, v in enumerate(V):
    if keep[k]:
        kd.insert(v, k)
kd.balance()
dm = np.array([kd.find((-v[0], v[1], v[2]))[2] for k, v in enumerate(V) if keep[k]])
QA.append('simetria: espejo de %d vertices (sin la correa), desvio max %.3f mm, p99 %.3f mm' % (keep.sum(), dm.max() * 1000, np.percentile(dm, 99) * 1000))
ends = [np.linalg.norm(Pp[s_, M - 1] - TOPP) for s_ in SEAMS]
QA.append('costuras al boton: la fila final (t=0,985) queda a %.1f-%.1f mm del centro y el abanico cierra en el centro exacto (0 mm); boton radio 9,5 mm' % (min(ends) * 1000, max(ends) * 1000))
ang = []
for s_ in SEAMS:
    v_ = Pp[s_, M - 1] - TOPP; v_ = v_ - ntop * np.dot(v_, ntop) if 'ntop' in dir() else v_
    ang.append(math.degrees(math.atan2(np.dot(v_, np.cross(nz(TOPP - C), ex)), np.dot(v_, ex))))
QA.append('angulos de llegada de las costuras al boton: %s' % ', '.join('%.1f' % a for a in sorted(ang)))
# huecos: aristas abiertas de la corona fuera del borde, el arco y la malla
row_of = {oi[i, j]: (i, j) for i in range(N) for j in range(M)}
holes_ = 0
for (a_, b_) in edges:
    if (b_, a_) in edges or a_ not in row_of or b_ not in row_of:
        continue
    (i1_, j1_), (i2_, j2_) = row_of[a_], row_of[b_]
    if j1_ == 0 and j2_ == 0:
        continue
    if abs(sdeg[i1_]) > 120 or (P['mesh'] and abs(sdeg[i1_]) > tcF):
        continue
    holes_ += 1
QA.append('huecos en la corona (aristas abiertas fuera del borde, el arco y la malla): %d' % holes_)
# caras degeneradas y orientación coherente
area = []
de = {}
bad = 0
for f in F:
    a = VA[f[0]]; b = VA[f[1]]; c = VA[f[2]]
    area.append(np.linalg.norm(np.cross(b - a, c - a)) / 2)
    for x, y in zip(f, f[1:] + f[:1]):
        if (x, y) in de:
            bad += 1
        de[(x, y)] = 1
area = np.array(area)
QA.append('caras degeneradas (area < 1e-10 m2): %d de %d; aristas con orientacion incoherente: %d' % ((area < 1e-10).sum(), len(F), bad))
# normales del caparazón hacia fuera
nout = 0; nin = 0
for (i, j) in kept[:: 7]:
    a = Pp[i, j]; b = Pp[(i + 1) % N, j]; c = Pp[i, j + 1]
    nn = np.cross(b - a, c - a)
    if np.dot(nn, a - C) > 0: nout += 1
    else: nin += 1
QA.append('caras de fuera de la corona con normal hacia fuera: %d / %d' % (nout, nout + nin))
# cabeza dentro de la gorra
pen = 0; worst = 0
for v in VA:
    loc, nrm, idx, d = bvh.find_nearest(Vector(v), 0.02)
    if loc is not None and sdist(v)[0] < 0:
        pen += 1; worst = max(worst, d)
QA.append('vertices de la gorra dentro de la cabeza: %d (max %.2f mm)' % (pen, worst * 1000))
# visera
crown_front_w = 2 * np.abs(B[:, 0][np.abs(sdeg) <= tc]).max()
QA.append('visera: ancho base %.1f cm, frente de la corona (hasta las sienes) %.1f cm, corona max %.1f cm; lados rectos x=%.4f/%.4f m (desvio 0)' % (2 * WH * 100, crown_front_w * 100, 2 * np.abs(B[:, 0]).max() * 100, -WH, WH))
# UV del frente: estiramiento
rat = []
for f, uvs, k in zip(F, UV, KF):
    if k == K_PRINT and len(f) == 4 and len(set(uvs)) == 4:
        a3 = np.linalg.norm(np.cross(VA[f[2]] - VA[f[0]], VA[f[3]] - VA[f[1]])) / 2
        u = np.array(uvs)
        a2 = abs(np.cross(u[2] - u[0], u[3] - u[1])) / 2
        if a3 > 1e-9 and a2 > 0:
            rat.append(math.sqrt(a2 / a3))
rat = np.array(rat); rat /= np.median(rat)
QA.append('UV frente: escala local p5-p95 %.2f-%.2f (1 = sin estirar), centro u=0,25 en la costura/eje x=0' % (np.percentile(rat, 5), np.percentile(rat, 95)))
circ = lambda A: np.sum(np.linalg.norm(np.roll(A, -1, 0) - A, axis=1))
gb = np.array([sdist(PI_[i, 0])[0] for i in range(N)])
QA.append('circunferencia: cabeza en la linea de la gorra %.1f cm | interior de la gorra (tafilete) %.1f cm (+%.1f) | exterior %.1f cm' % (circ(HEADB) * 100, circ(PI_[:, 0]) * 100, (circ(PI_[:, 0]) - circ(HEADB)) * 100, circ(Pp[:, 0]) * 100))
QA.append('separacion cabeza-tafilete en el borde: min %.2f / media %.2f / max %.2f mm' % (gb.min() * 1000, gb.mean() * 1000, gb.max() * 1000))
gr = np.array([[sdist(PI_[i, j])[0] for i in range(0, N, 3)] for j in range(1, M)])
for lo, hi in ((0, 0.25), (0.25, 0.6), (0.6, 1.0)):
    sel = gr[(ts[1:] >= lo) & (ts[1:] < hi)]
    QA.append('separacion cabeza-interior t=%.2f-%.2f: min %.1f / media %.1f / max %.1f mm' % (lo, hi, sel.min() * 1000, sel.mean() * 1000, sel.max() * 1000))
# visera: perfil transversal del borde delantero
aa = np.linspace(0.02, math.pi - 0.02, 161)
xs = -WH * np.cos(aa); ys = yf - (Lb - BE + BE * np.sin(aa))
ze = np.array([zt(x, y) for x, y in zip(xs, ys)])
# radio de curvatura del contorno visto desde arriba (elipse)
rc_ = (WH ** 2 * np.sin(aa) ** 2 + BE ** 2 * np.cos(aa) ** 2) ** 1.5 / (WH * BE)
QA.append('visera desde arriba: radio de curvatura esquinas %.1f cm -> centro del frente %.1f cm (sin tramos rectos ni angulos); lados rectos %.1f cm desde la raiz' % (rc_.min() * 100, rc_.max() * 100, (yc_ - fwd(Lb - BE)) * 100))
d2 = np.diff(ze, 2)
QA.append('visera perfil: caida centro->esquinas (x=+-%.1f cm) %.1f cm; asimetria max %.3f mm; segunda diferencia del borde min/max %.4f/%.4f mm (suave, sin quiebres)'
          % (WH * 100, CC * WH ** 2 * 100, np.abs(ze - ze[::-1]).max() * 1000, d2.min() * 1000, d2.max() * 1000))
res = [zb[i] - (zt(B[i, 0], B[i, 1]) - 0.0015) for i in range(N) if abs(sdeg[i]) <= tc]
QA.append('union visera-corona: el borde de la corona sigue la curva de la visera, desvio max %.3f mm (la corona entra 1,5 mm en la visera, parejo)' % (np.abs(res).max() * 1000))
for q in QA:
    print('QA', q)
if os.environ.get('QADBG'):
    print('DBG gap borde por grado', [(i, round(gb[i] * 1000, 2)) for i in range(0, 181, 10)])
    for i in (0, 40, 90):
        print('DBG col', i, 'B', np.round(B[i], 4), 'sdB', round(sdist(B[i])[0]*1000, 2), 'P0-B', round(np.linalg.norm(P0[i, 0]-B[i])*1000, 3), 'Pp-B', round(np.linalg.norm(Pp[i, 0]-B[i])*1000, 3), 'PI', np.round(PI_[i, 0], 4), 'sdPI', round(sdist(PI_[i,0])[0]*1000, 2), 'thk', thk[i,0], 'NP', np.round(NP[i,0],3), 'zb', round(zb[i],4))
    print('DBG GB', [(i, round(GB[i] * 1000, 2)) for i in range(0, 181, 10)])
    pv = [k for k, v in enumerate(VA) if sdist(v)[0] < 0 and sdist(v)[0] > -0.02]
    print('DBG dentro', len(pv), [tuple(np.round(VA[k], 4)) for k in pv[:12]], 'strap', NV_STRAP0, NV_STRAP1, 'ejemplos idx', pv[:12])
    sys.exit(0)
open(os.path.join(OUT, 'render', KIND + '-qa.txt'), 'w', encoding='utf8').write(chr(10).join(QA))

# ---------------------------------------------------------------- objeto
me = bpy.data.meshes.new('imprimible')
me.from_pydata(V, [], F)
uvl = me.uv_layers.new(name='UVMap')
flat = [c for f in UV for uv in f for c in uv]
uvl.data.foreach_set('uv', flat)
me.polygons.foreach_set('material_index', KF)
me.validate(); me.update()
me.shade_smooth()
cap = bpy.data.objects.new('imprimible', me)
bpy.context.scene.collection.objects.link(cap)
print('verts', len(V), 'faces', len(F), 'tris', sum(len(f) - 2 for f in F))

# medidas
circ_ = np.sum(np.linalg.norm(np.roll(B, -1, 0) - B, axis=1))
zmax = max(v[2] for v in V)
print('MEDIDAS circunferencia %.1f cm | alto (banda frente->botón) %.1f cm | alto (banda atrás->botón) %.1f cm | visera largo %.1f cm, ancho %.1f cm, curva lateral %.1f cm'
      % (circ_ * 100, (zmax - zb[0]) * 100, (zmax - zb[180]) * 100, Lb * 100, 2 * WH * 100, CC * WH ** 2 * 100))
print('UV frente KU', KU, 'u', 0.25 + DFRONT[front_cols].min() * KU, 0.25 + DFRONT[front_cols].max() * KU, 'vtop', 0.25 + (Hc_ - Htop) * KU, 'vbanda', 0.25 + Hc_ * KU)

# ---------------------------------------------------------------- materiales de render
def mat(name, col, rough=0.8, metal=0.0, checker=False, sheen=0.4):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (*col, 1)
    bs.inputs['Roughness'].default_value = rough
    bs.inputs['Metallic'].default_value = metal
    if 'Sheen Weight' in bs.inputs:
        bs.inputs['Sheen Weight'].default_value = sheen
    nt = m.node_tree
    if checker:
        ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 24
        ck.inputs['Color1'].default_value = (0.95, 0.95, 0.95, 1); ck.inputs['Color2'].default_value = (0.75, 0.2, 0.2, 1)
        tc_ = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(tc_.outputs['UV'], ck.inputs['Vector']); nt.links.new(ck.outputs['Color'], bs.inputs['Base Color'])
    if rough > 0.5:  # grano de tela
        nz_ = nt.nodes.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = 3000
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15
        nt.links.new(nz_.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m


FAB = (0.08, 0.15, 0.36) if KIND == 'gorra' else (0.06, 0.10, 0.25)
PRINTC = FAB if KIND == 'gorra' else (0.9, 0.9, 0.88)
mats = [mat('print', PRINTC), mat('fab', FAB), mat('cord', (0.025, 0.025, 0.03)), mat('metal', (0.7, 0.7, 0.72), 0.3, 1.0, sheen=0)]
for m in mats:
    me.materials.append(m)
hm = mat('skin', (0.55, 0.55, 0.57), 0.55, sheen=0)
head.data.materials.clear(); head.data.materials.append(hm)
for p in head.data.polygons:
    p.use_smooth = True

sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = 640
sc.view_settings.view_transform = 'AgX'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.8, 0.82, 0.85, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.55
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3.2; sun.data.angle = 0.25
sun.rotation_euler = (math.radians(50), 0, math.radians(-35)); sc.collection.objects.link(sun)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 85

vs = np.array(V)
tgt = Vector(((vs.min(0) + vs.max(0)) / 2).tolist()); tgt.z -= 0.01


def shoot(name, d, dist=0.75, hide_head=False, checker=False, at=None):
    d = Vector(d).normalized()
    tg = Vector(at) if at is not None else tgt
    cam.location = tg + d * dist
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y' if abs(d.z) < 0.95 else 'Y').to_euler()
    if abs(d.z) > 0.95:
        cam.rotation_euler = (0, 0, 0)
    head.hide_render = hide_head
    me.materials[0] = mats[0] if not checker else mat('chk', (1, 1, 1), checker=True)
    sc.render.filepath = os.path.join(OUT, 'render', f'{KIND}-{name}.png')
    bpy.ops.render.render(write_still=True)
    return sc.render.filepath


os.makedirs(os.path.join(OUT, 'render'), exist_ok=True)
shots = [('frente', (0, -1, 0.12)), ('lado', (1, 0, 0.08)), ('tres-cuartos', (0.8, -0.8, 0.45)), ('arriba', (0, 0, 1)),
         ('atras', (-0.55, 0.85, 0.3))]
files = [shoot(n, d) for n, d in shots]
files.append(shoot('sola', (0.75, -0.9, 0.5), hide_head=True))
files.append(shoot('sola-abajo', (0.9, -0.7, -0.35), hide_head=True))
files.append(shoot('uv-frente', (0, -1, 0.15), checker=True))
files.append(shoot('frente-ojos', (0, -1, -0.03)))
bk = Pp[180, 3]; files.append(shoot('cerca-correa', (0, 1, 0.15), dist=0.32, at=bk))
files.append(shoot('cerca-boton', (0.3, -0.2, 1), dist=0.3, at=TOPP))
files.append(shoot('cerca-union', (1, -0.5, -0.05), dist=0.32, at=B[tc]))
files.append(shoot('dentro', (0.25, -0.35, -1), dist=0.6, hide_head=True))

# hoja de contacto
imgs = []
for f in files:
    im = bpy.data.images.load(f); a = np.array(im.pixels[:]).reshape(640, 640, 4); imgs.append(a)
while len(imgs) % 4:
    imgs.append(np.ones((640, 640, 4)))
rows = [np.concatenate(imgs[r * 4:(r + 1) * 4], 1) for r in range(len(imgs) // 4)]
sheet = np.concatenate(rows[::-1], 0)
im = bpy.data.images.new('sheet', sheet.shape[1], sheet.shape[0]); im.pixels = sheet.ravel().tolist()
im.filepath_raw = os.path.join(OUT, 'render', f'{KIND}-hoja.png'); im.file_format = 'PNG'; im.save()

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{KIND}-v2.blend'))

# ---------------------------------------------------------------- exportar (cm, sin cabeza, un material)
me.materials.clear()
mi = bpy.data.materials.new('imprimible'); mi.use_nodes = True
me.materials.append(mi)
me.polygons.foreach_set('material_index', [0] * len(me.polygons))
me.transform(Matrix.Translation((0, -YC, -zf)))
me.transform(Matrix.Scale(100, 4))
me.update()
for o in list(sc.objects):
    o.select_set(o == cap)
bpy.context.view_layer.objects.active = cap
fn = 'gorra-v2.glb' if KIND == 'gorra' else 'gorra-trucker-v2.glb'
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, fn), export_format='GLB', use_selection=True, export_texcoords=True,
                          export_normals=True, export_materials='EXPORT', export_yup=True)
print('OK', fn)
