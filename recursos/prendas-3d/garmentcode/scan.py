import sys, yaml, copy, numpy as np, io, contextlib, itertools
sys.path.insert(0,'.')
from assets.garment_programs.meta_garment import MetaGarment
from assets.bodies.body_params import BodyParameters
body=BodyParameters('D:/herramientas/gc-bodies-v25/mean_male33s.yaml')
import os
base=yaml.safe_load(open(os.environ.get('BASE','D:/herramientas/gc-bodies-v25/base-ovq7.yaml')))['design']
def elen(p,i):
    import numpy as np
    return 0
def armease(P):
    import pygarment as pyg
    def L(pn, idx):
        v=np.array(P[pn]['vertices']); e=P[pn]['edges'][idx]; a=v[e['endpoints'][0]]; b=v[e['endpoints'][1]]
        if 'curvature' in e:
            c=e['curvature']
            if isinstance(c,dict) and c.get('type')=='quadratic':
                cp=np.array(c['params'][0]); d=b-a; n=np.array([-d[1],d[0]]); C=a+cp[0]*d+cp[1]*n
                t=np.linspace(0,1,200)[:,None]; pts=(1-t)**2*a+2*(1-t)*t*C+t**2*b
                return np.linalg.norm(np.diff(pts,axis=0),axis=1).sum()
            if isinstance(c,dict) and c.get('type')=='cubic':
                d=b-a; n=np.array([-d[1],d[0]]); C1=a+c['params'][0][0]*d+c['params'][0][1]*n; C2=a+c['params'][1][0]*d+c['params'][1][1]*n
                t=np.linspace(0,1,200)[:,None]; pts=(1-t)**3*a+3*(1-t)**2*t*C1+3*(1-t)*t**2*C2+t**3*b
                return np.linalg.norm(np.diff(pts,axis=0),axis=1).sum()
        return np.linalg.norm(b-a)
    return L('left_sleeve_f',1)+L('left_sleeve_b',2)-L('left_ftorso',2)-L('left_btorso',3)
def meas(d):
    with contextlib.redirect_stdout(io.StringIO()):
        pat=MetaGarment('t',body,d).assembly()
    P=pat.pattern['panels']; s=np.array(P['left_sleeve_f']['vertices']); sb=np.array(P['left_sleeve_b']['vertices'])
    t=np.array(P['left_ftorso']['vertices']); b=np.array(P['left_btorso']['vertices'])
    top=np.linalg.norm(s[1]-s[0]); boca=abs(s[3][1])+abs(sb[1][1]); under=np.linalg.norm(s[3]-s[2])
    arm=abs(s[2][1])+abs(sb[2][1])
    return dict(pecho=2*(t[:,0].max()+b[:,0].max()), largo=b[1][1]-0+0 if False else b[:,1].max(), hombro=2*t[3][0] if len(t)>3 else 0,
        sisa=t[3][1]-t[2][1] if len(t)>3 else 0, mtop=top, munder=under, boca=boca, axila=arm,
        ease=np.linalg.norm(0) if False else 0, cue_w=2*t[4][0], fdrop=t[4][1]-t[5][1], bdrop=b[2][1]-b[1][1], hol=armease(P))
if __name__=='__main__':
    for args in itertools.product(*[eval(a) for a in sys.argv[1:]]):
        d=copy.deepcopy(base)
        for kv in args:
            k,v=kv; node=d
            ks=k.split('.')
            for kk in ks[:-1]: node=node[kk]
            if ks[-1] not in node: node[ks[-1]]={'v':v,'range':[0,15],'type':'float'}
            node[ks[-1]]['v']=v
        m=meas(d)
        print(' '.join('%s=%s'%(k,v) for k,v in args),'|',' '.join('%s %.1f'%(k,v) for k,v in m.items()),flush=True)
