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
outs=np.array(outs); outs.tofile(out)
print('cuadros',outs.shape,'MB',round(outs.nbytes/1e6,1))
