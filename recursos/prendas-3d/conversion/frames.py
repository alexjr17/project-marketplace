# Cuadros de la animación con el mismo proceso que el modelo quieto (mismos vértices y orden).
# Uso: frames.py <tag> <sim_obj> <frames.npy> <salida.bin> [cada_n]
import sys, numpy as np
from scipy.sparse import coo_matrix
tag,simobj,fr_path,out=sys.argv[1:5]; step=int(sys.argv[5]) if len(sys.argv)>5 else 2
F=[]
for l in open(simobj):
    s=l.split()
    if s and s[0]=='f': F.append([int(x.split('/')[0])-1 for x in s[1:4]])
F=np.array(F)
import os
if os.environ.get('FACES'): F=np.load(os.environ['FACES']).astype(int)
xf=np.load(f'{tag}-xf.npz'); mp=np.load(f'{tag}-B-map.npz')
src,To,rv,w,thick=mp['src'],mp['To'],mp['rv'],mp['w'],float(mp['thick'])
FR=np.load(fr_path).astype(float)
if FR[...,1].max()>10: FR/=100
FR=FR[::step]
n=FR.shape[1]; E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel()
nW=w.max()+1
ee=np.r_[w[To[:,[0,1]]],w[To[:,[1,2]]],w[To[:,[2,0]]]]
Adj=coo_matrix((np.ones(2*len(ee)),(np.r_[ee[:,0],ee[:,1]],np.r_[ee[:,1],ee[:,0]])),shape=(nW,nW)).tocsr()
outs=[]
for V in FR:
    for _ in range(int(xf['sm'])):
        for lam in (0.5,-0.53): V=V+lam*((A@V)/deg[:,None]-V)
    V=(V-xf['off'])*float(xf['k'])+[0,float(xf['y0']),0]
    Po=V[src]
    fn=np.cross(Po[To[:,1]]-Po[To[:,0]],Po[To[:,2]]-Po[To[:,0]])
    acc=np.zeros((nW,3))
    for j in range(3): np.add.at(acc,w[To[:,j]],fn)
    Nw=acc/np.maximum(np.linalg.norm(acc,axis=1,keepdims=True),1e-12)
    for _ in range(6): Nw=Nw+Adj@Nw; Nw/=np.maximum(np.linalg.norm(Nw,axis=1,keepdims=True),1e-12)
    Pi=Po-Nw[w]*thick
    allP=np.vstack([Po,Pi]); allP=np.vstack([allP,allP[rv]])
    outs.append(allP.astype(np.float32))
outs=np.array(outs)
# Movimiento natural: el desplazamiento respecto al promedio del paso se suaviza en la tela (sin bultitos
# que saltan donde la tela toca el pecho) y en el tiempo (circular: el paso es un bucle).
import os
SPS=int(os.environ.get('MOV_SPATIAL','25')); TMP=[1,2,3,2,1]
base=outs.mean(0); D=outs-base[None]
nA=outs.shape[1]
Fa=None
try:
    import sys as _s; _s.path.insert(0,'../ov'); from glbio import primitives as _pr
    Fa=_pr(f'{tag}-B.glb')[0]['idx'].reshape(-1,3)
except Exception as ex: print('sin caras para suavizar',ex)
if Fa is not None and SPS:
    Ea=np.r_[Fa[:,[0,1]],Fa[:,[1,2]],Fa[:,[2,0]]]
    # vértices en la misma posición (costuras, capa interna) se mueven juntos
    kk=np.round(base,5); _,wid=np.unique(kk,axis=0,return_inverse=True); wid=wid.reshape(-1); nW=wid.max()+1
    Ew=wid[Ea]; Ew=Ew[Ew[:,0]!=Ew[:,1]]
    A2=coo_matrix((np.ones(2*len(Ew)),(np.r_[Ew[:,0],Ew[:,1]],np.r_[Ew[:,1],Ew[:,0]])),shape=(nW,nW)).tocsr(); A2.data[:]=1; dg=np.maximum(np.asarray(A2.sum(1)).ravel(),1)
    cnt=np.bincount(wid,minlength=nW).astype(float)
    for f in range(len(D)):
        Dw=np.zeros((nW,3)); np.add.at(Dw,wid,D[f]); Dw/=cnt[:,None]
        for _ in range(SPS): Dw=0.5*Dw+0.5*(A2@Dw)/dg[:,None]
        D[f]=Dw[wid]
# El pecho va apoyado en el cuerpo: casi no se mueve (franja del pecho en frente y espalda, con
# transición suave); cintura, ruedo, hombros y mangas conservan su movimiento.
if Fa is not None:
    Ua=_pr(f'{tag}-B.glb')[0]['uv']
    yy=base[:,1]; hh=(yy-yy.min())/(yy.max()-yy.min())
    def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
    band=ss(0.50,0.60,hh)*(1-ss(0.80,0.88,hh))
    torso=(Ua[:,1]<0.5).astype(float)
    damp=1-float(os.environ.get('CHEST_DAMP','0.75'))*band*torso
    D=D*damp[None,:,None]
k=np.array(TMP,float); k/=k.sum(); h=len(k)//2
D=sum(k[i]*np.roll(D,i-h,axis=0) for i in range(len(k)))
outs=(base[None]+D).astype(np.float32)
outs.tofile(out)
print('cuadros',outs.shape,'MB',round(outs.nbytes/1e6,1))
