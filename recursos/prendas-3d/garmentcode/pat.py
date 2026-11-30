import sys, yaml, numpy as np, io, contextlib
sys.path.insert(0,'.')
from assets.garment_programs.meta_garment import MetaGarment
from assets.bodies.body_params import BodyParameters
body=BodyParameters('D:/herramientas/gc-bodies-v25/mean_male33s.yaml')
d=yaml.safe_load(open(sys.argv[1]))['design']
with contextlib.redirect_stdout(io.StringIO()):
    pat=MetaGarment('t',body,d).assembly()
P=pat.pattern['panels']
for k in ['left_ftorso','left_btorso','left_sleeve_f','left_sleeve_b']:
    p=P[k]; v=np.array(p['vertices']); print(k, 'trans',np.round(p['translation'],1),'rot',np.round(p['rotation'],1))
    for i,e in enumerate(p['edges']):
        a=v[e['endpoints'][0]]; b=v[e['endpoints'][1]]
        print('  e%d %s -> %s len %.1f %s'%(i,np.round(a,1),np.round(b,1),np.linalg.norm(b-a),'curve' if 'curvature' in e else ''))
