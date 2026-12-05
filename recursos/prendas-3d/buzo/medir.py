"""Patrón sin simular + medidas de confección. Uso: medir.py <design.yaml> [cuerpo]"""
import sys, yaml, json, os, numpy as np
sys.path.insert(0,'.')
from assets.garment_programs.meta_garment import MetaGarment
from assets.bodies.body_params import BodyParameters
from pathlib import Path
dp=sys.argv[1]; bn=sys.argv[2] if len(sys.argv)>2 else 'mean_male33s'
body=BodyParameters(f'D:/herramientas/gc-bodies-v25/{bn}.yaml')
design=yaml.safe_load(open(dp))['design']
g=MetaGarment('m',body,design); pat=g.assembly()
out=Path(os.environ.get('MOUT','D:/herramientas/gc-out/_medir')); out.mkdir(exist_ok=True,parents=True)
fol=Path(pat.serialize(out,to_subfolder=True,with_3d=False,with_text=False,view_ids=False,with_printable=bool(os.environ.get('PRINT'))))
spec=json.load(open(fol/'m_specification.json'))['pattern']['panels']
def edge_pts(V,e):
    a,b=np.array(V[e['endpoints'][0]]),np.array(V[e['endpoints'][1]])
    c=e.get('curvature')
    if not c: return np.array([a,b])
    t=np.linspace(0,1,40)[:,None]
    d=b-a; n=np.array([-d[1],d[0]])
    if c['type']=='quadratic':
        p=a+d*c['params'][0][0]+n*c['params'][0][1]
        return (1-t)**2*a+2*(1-t)*t*p+t**2*b
    if c['type']=='cubic':
        p1=a+d*c['params'][0][0]+n*c['params'][0][1]; p2=a+d*c['params'][1][0]+n*c['params'][1][1]
        return (1-t)**3*a+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*b
    if c['type']=='circle':
        r,large,right=c['params']
        # aproximación: cuerda
        return np.array([a,b])
    return np.array([a,b])
tot={}
for name,p in sorted(spec.items()):
    V=p['vertices']; E=p['edges']
    pts=np.vstack([edge_pts(V,e) for e in E]); mn,mx=pts.min(0),pts.max(0)
    if 'left' in name or 'cuff_f' in name: continue
    lens=[]
    for e in E:
        q=edge_pts(V,e); L=float(np.linalg.norm(np.diff(q,axis=0),axis=1).sum()); d=q[-1]-q[0]
        lens.append(f'{L:.1f}({abs(d[0]):.0f}x{abs(d[1]):.0f})')
    print(f'{name:16s} {mx[0]-mn[0]:5.1f}x{mx[1]-mn[1]:5.1f} | '+' '.join(lens))
#: busto',body['bust'],'cintura',body['waist'],'cadera',body['hips'],'largo brazo',body.get('arm_length'))
