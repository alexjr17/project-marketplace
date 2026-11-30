# Maniquí de confección ("ghost"): conserva torso, hombros y el arranque del brazo (muñón de ~9 cm); el resto del
# brazo se recoge dentro del muñón (misma malla y orden de vértices: sirve de destino al bajar en la simulación).
# Uso: munon.py entrada.obj seg.json salida.obj [largo_m]
import sys, json, numpy as np, igl
from scipy.sparse import coo_matrix
V,F=igl.read_triangle_mesh(sys.argv[1]); seg=json.load(open(sys.argv[2])); L=float(sys.argv[4]) if len(sys.argv)>4 else 0.09
n=len(V); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1
larm=np.zeros(n,bool); larm[seg['left_arm']]=True
JL=V[np.nonzero(larm&((A@(~larm).astype(float))>0))[0]].mean(0)
W=V.copy()
for side,sx in (('left_arm',1),('right_arm',-1)):
    arm=np.zeros(n,bool); arm[seg[side]]=True; arm|=(V[:,0]*sx>0.27)&(V[:,1]<1.25)
    J=JL*[sx,1,1]; rel=V-J; dist=np.linalg.norm(rel,axis=1)
    up=arm&(dist>0.08)&(dist<0.28); d=V[up].mean(0)-J; d/=np.linalg.norm(d)
    s=rel@d; rad=rel-np.outer(s,d)
    t=np.clip((s-L)/0.04,0,1); t=t*t*(3-2*t)                 # 0 en el muñón, 1 más allá
    s2=np.where(s>L, L+(s-L)*0.03, s)                          # lo de más allá se recoge en la punta
    r2=1-0.75*t                                                # punta redondeada
    m=arm&(s>L-0.005)
    W[m]=(J+np.outer(s2,d)+rad*r2[:,None])[m]
    print(side,'muñón %.0f cm, vértices recogidos %d'%(L*100,m.sum()))
igl.write_triangle_mesh(sys.argv[3],W,F)
v=W; np.savez(sys.argv[3].replace('.obj','.npz').replace('mm_','quieto-'),ramp=np.stack([v,v]).astype(np.float32),loop=np.stack([v,v]).astype(np.float32))
