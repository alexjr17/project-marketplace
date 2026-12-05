# Vista en vivo: escribe la prenda (y el maniquí) en el archivo que Blender recarga solo.
import sys, numpy as np
sys.path.insert(0, 'C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/ov')
from glbio import write
VIVO = 'C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl/vivo.glb'
def _n(P, F):
    n = np.zeros_like(P); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    for j in range(3): np.add.at(n, F[:, j], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
def push(garment):
    import os
    fi = os.environ.get('VEXA_FACES_OUT', 'D:/herramientas/gc-out/faces_internas.npy')
    if not getattr(garment, '_vexa_faces', False):
        np.save(fi, np.asarray(garment.f_cloth).reshape(-1, 3)); garment._vexa_faces = True
    if os.environ.get('VEXA_VIVO', '1') == '0': return
    P = np.asarray(garment.current_verts, float) / 100; F = np.asarray(garment.f_cloth).reshape(-1, 3)
    BV = np.asarray(garment.v_body, float) / 100; BF = np.asarray(garment.f_body).reshape(-1, 3)
    U = np.c_[P[:, 0], P[:, 1]] * 1.0
    write(os.environ.get('VEXA_VIVO_PATH', VIVO), [{'name': 'maniqui', 'pos': BV, 'nor': _n(BV, BF), 'uv': np.zeros((len(BV), 2)), 'idx': BF, 'color': [0.5, 0.5, 0.5, 1]},
                 {'name': 'camiseta', 'pos': P, 'nor': _n(P, F), 'uv': U, 'idx': F, 'color': [1, 1, 1, 1]}])
