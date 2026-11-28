# Tu maniquí (Tripo) como cuerpo de GarmentCode: .obj (metros, +y arriba, +z frente), medidas (.yaml, cm) y zonas.
import numpy as np, json, yaml, sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
sys.path.insert(0,'.')
OUT='D:/herramientas/gc-bodies'; GC='D:/herramientas/GarmentCode/assets/bodies'
def read_obj(p):
    V=[];F=[]
    for l in open(p):
        s=l.split()
        if not s: continue
        if s[0]=='v': V.append([float(x) for x in s[1:4]])
        elif s[0]=='f': F.append([int(x.split('/')[0])-1 for x in s[1:4]])
    return np.array(V),np.array(F)
def loops(V,F,y):
    Es=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); Eu,inv=np.unique(Es,axis=0,return_inverse=True); FE=inv.reshape(3,-1).T
    a,b=V[Eu[:,0]],V[Eu[:,1]]; cr=(a[:,1]-y)*(b[:,1]-y)<0
    t=np.where(cr,(y-a[:,1])/np.where(cr,b[:,1]-a[:,1],1),0); P=a+(b-a)*t[:,None]
    ids=np.nonzero(cr)[0]; loc=-np.ones(len(Eu),int); loc[ids]=np.arange(len(ids))
    fc=cr[FE]; m=fc.sum(1)==2; pr=np.array([FE[i][fc[i]] for i in np.nonzero(m)[0]])
    G=coo_matrix((np.ones(len(pr)),(loc[pr[:,0]],loc[pr[:,1]])),shape=(len(ids),len(ids)))
    n,l=connected_components(G,directed=False)
    return [P[ids[l==k]] for k in range(n) if (l==k).sum()>=6]
from scipy.spatial import ConvexHull
def torso(V,F,y):
    # cinta métrica: envolvente del contorno central, sin los brazos (|x| hasta el ancho de la cadera)
    L=loops(V,F,y); k=int(np.argmin([abs(p[:,0].mean()) for p in L])); p=L[k]
    lim=np.percentile(np.abs(V[(V[:,1]>y-0.25)&(V[:,1]<y-0.15),0]),90) if False else None
    return p
def circ(pts):
    h=ConvexHull(pts[:,[0,2]]); q=pts[h.vertices][:,[0,2]]
    return np.linalg.norm(np.diff(np.r_[q,q[:1]],axis=0),axis=1).sum()
def meas(V,F):
    H=V[:,1].max()-V[:,1].min(); y0=V[:,1].min()
    out={}
    for name,fr in (('bust',0.70),('waist',0.61),('hips',0.52)):
        ys=np.linspace(fr-0.03,fr+0.03,7)*H+y0
        vals=[]
        for y in ys:
            L=loops(V,F,y); c=[p for p in L if abs(p[:,0].mean())<0.05]
            if c: vals.append(circ(max(c,key=len)))
        out[name]=max(vals) if name!='waist' else min(vals)
    return out,H
mv,mf=read_obj(GC+'/mean_male.obj')
B=np.load('tripo-body.npz'); tv,tf=B['V'],B['F']
mm,Hm=meas(mv,mf); tm,Ht=meas(tv,tf)
print('GarmentCode hombre',{k:round(v*100,1) for k,v in mm.items()},'alto',round(Hm,3))
print('tu maniquí       ',{k:round(v*100,1) for k,v in tm.items()},'alto',round(Ht,3))
base=yaml.safe_load(open(GC+'/mean_male.yaml'))
b=base['body']; r={k:tm[k]/mm[k] for k in tm}; rh=Ht/Hm
for k in ('bust','underbust'): b[k]*=r['bust']
for k in ('back_width','bust_points'): b[k]*=r['bust']
for k in ('waist','waist_back_width'): b[k]*=r['waist']
for k in ('hips','hip_back_width','bum_points'): b[k]*=r['hips']
for k in ('height','head_l','waist_line','bust_line','hips_line','vert_bust_line','waist_over_bust_line','armscye_depth','arm_length','crotch_hip_diff'): 
    if k in b: b[k]*=rh
b['arm_pose_angle']=float(sys.argv[1]) if len(sys.argv)>1 else 67.6
b={k:(round(float(v),4) if isinstance(v,(int,float)) else v) for k,v in b.items()}
base['body']=b
yaml.safe_dump(base,open(OUT+'/tripo.yaml','w'))
# obj
with open(OUT+'/tripo.obj','w') as f:
    for v in tv: f.write('v %.6f %.6f %.6f\n'%tuple(v))
    for t in tf: f.write('f %d %d %d\n'%tuple(t+1))
# zonas: brazos (fuera del torso, por debajo del hombro), piernas (debajo de la entrepierna), resto cuerpo
fit=json.load(open('tripo-fit.json')); T=np.array(fit['torso'])
crotch=0.86
lab=np.array(['body']*len(tv),dtype=object)
for s,name in ((1,'left_arm'),(-1,'right_arm')):   # +x = izquierda de la persona (mira hacia +z)
    A=fit['arms'][str(s)]; J=np.array(A['J']); dv=np.array(A['dir']); dv/=np.linalg.norm(dv)
    rel=tv-J; along=rel@dv; rad=np.linalg.norm(rel-np.outer(along,dv),axis=1)
    half=np.interp(np.clip(tv[:,1],0.88,1.30),T[:,0],T[:,1])
    arm=(tv[:,0]*s>0)&(along>0.02)&(rad<0.12)&((tv[:,0]*s>half+0.005)|(tv[:,1]>1.30))
    lab[arm]=name
for s,name in ((1,'left_leg'),(-1,'right_leg')):
    lab[(tv[:,1]<crotch)&(tv[:,0]*s>0)&(lab=='body')]=name
seg={k:[int(i) for i in np.nonzero(lab==k)[0]] for k in ('body','left_arm','left_leg','right_arm','right_leg')}; seg['face_internal']=[]
json.dump(seg,open(OUT+'/ggg_body_segmentation.json','w'))
print({k:len(v) for k,v in seg.items()})
print('medidas tripo:',{k:b[k] for k in ('height','bust','waist','hips','shoulder_w','arm_pose_angle','head_l','armscye_depth')})
