"""Patrón del buzo como se corta: capucha derecha (sin el giro hood_tilt con que se cosió) y el bolsillo canguro
como pieza propia ("pocket", parche cosido sobre el frente). Regenera spec, SVG, PNG y PDF con GarmentCode.
Uso (gc-env, desde GarmentCode): spec_buzo.py <spec.json de la simulación> <carpeta salida> <nombre> <tilt°> <abajo,arriba,alto,lado cm | - (sin bolsillo, la de cierre)>"""
import sys, json, os, shutil, numpy as np
sys.path.insert(0, '.')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bolsillo import contorno
from pygarment.pattern.wrappers import VisPattern
src, outdir, name, tilt, dims = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), (None if sys.argv[5] == '-' else [float(x) for x in sys.argv[5].split(',')])
d = json.load(open(src))
P = d['pattern']['panels']
a = np.deg2rad(-tilt); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
for k in [k for k in P if 'hood' in k]:
    r = R if 'right' in k else R.T                                    # la izquierda es espejo: gira al revés
    P[k]['vertices'] = (np.array(P[k]['vertices']) @ r.T).tolist()   # curvas relativas a cada borde: no cambian
# las dos capuchas, ya derechas, lado a lado y sin pisarse en el dibujo
def bx(k): v = np.array(P[k]['vertices']) + P[k]['translation'][:2]; return v.min(0), v.max(0)
(a0, a1), (b0, b1) = bx('right_hood'), bx('left_hood')
mid = (a0[0] + a1[0] + b0[0] + b1[0]) / 4
P['right_hood']['translation'][0] += mid - 1.5 - a1[0]
P['left_hood']['translation'][0] += mid + 1.5 - b0[0]
if dims:  # bolsillo: contorno real (curva de la boca en tramos rectos cortos), abajo del frente en el dibujo
    poly = contorno(*dims[:4], n=10)
    wb = P['wb_front']; wy = wb['translation'][1] + min(v[1] for v in wb['vertices'])
    P['pocket'] = {
        'translation': [0.0, wy - dims[2] - 4.0, wb['translation'][2]], 'rotation': [0.0, 0.0, 0.0],
        'vertices': poly.tolist(),
        'edges': [{'endpoints': [i, (i + 1) % len(poly)]} for i in range(len(poly))],
        'label': 'body',
    }
    d['pattern']['panel_order'].append('pocket')
tmp = os.path.join(outdir, '_tmp'); os.makedirs(tmp, exist_ok=True)
sp = os.path.join(tmp, f'{name}_specification.json'); json.dump(d, open(sp, 'w'), indent=2)
vp = VisPattern(sp); vp.name = name
fol = vp.serialize(tmp, to_subfolder=True, with_3d=False, with_text=False, view_ids=False, with_printable=True)
for f in os.listdir(fol):
    if f.startswith(name + '_'): shutil.copy(os.path.join(fol, f), os.path.join(outdir, f))
shutil.rmtree(tmp)
print('piezas:', d['pattern']['panel_order'])
