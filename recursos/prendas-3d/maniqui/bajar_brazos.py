# Baja los brazos del cuerpo (pose A) a brazos colgando, con un "hueso" de hombro y pesos suaves:
# giro en el plano frontal alrededor de la articulación (centro del anillo axila-hombro); el peso crece a lo
# largo del brazo y se difunde un poco al deltoides y la axila (sin vértices girados a mano).
# Uso: bajar_brazos.py entrada.obj seg.json salida.obj grados_desde_vertical
import sys, json, numpy as np, igl
from scipy.sparse import coo_matrix
V,F=igl.read_triangle_mesh(sys.argv[1]); seg=json.load(open(sys.argv[2])); target=float(sys.argv[4])
n=len(V); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; dg=np.asarray(A.sum(1)).ravel()
ss=lambda t: (lambda c: c*c*(3-2*c))(np.clip(t,0,1))
W=V.copy(); info={}
# articulación del hombro: centro del anillo axila-hombro del brazo izquierdo (la segmentación del derecho es
# irregular); el derecho es su espejo
larm=np.zeros(n,bool); larm[seg['left_arm']]=True
JL=V[np.nonzero(larm&((A@(~larm).astype(float))>0))[0]].mean(0)
for side in ('left_arm','right_arm'):
    arm=np.zeros(n,bool); arm[seg[side]]=True
    sx=1 if side=='left_arm' else -1
    arm|=(V[:,0]*sx>0.27)&(V[:,1]<1.25)          # manos y dedos sueltos de la segmentación
    J=JL*([1,1,1] if side=='left_arm' else [-1,1,1])
    rel=V-J; dist=np.linalg.norm(rel,axis=1)
    up=arm&(dist>0.08)&(dist<0.28); d=V[up].mean(0)-J; d/=np.linalg.norm(d)
    cur=np.degrees(np.arctan2(abs(d[0]),-d[1]))
    sg=np.sign(d[0]); delta=-np.radians(cur-target)*sg     # girar hacia el cuerpo (z)
    s=rel@d
    w=ss((s+0.02)/0.10)*arm
    near=(~arm)&(dist<0.13)&(V[:,1]<J[1]+0.06)
    for _ in range(15): w=np.where(arm&(s>0.07),w,np.where(near|arm,0.5*w+0.5*(A@w)/dg,0))
    c,sn=np.cos(delta*w),np.sin(delta*w); x,y=rel[:,0],rel[:,1]
    m=w>0
    W[m,0]=J[0]+(c*x-sn*y)[m]; W[m,1]=J[1]+(sn*x+c*y)[m]
    info[side]=(cur,J.round(3),int(m.sum()))
    print(side,'ángulo actual %.1f° -> %.1f°, articulación %s, vértices %d'%(cur,target,J.round(3),m.sum()))
# brazo contra torso: distancia mínima del brazo (lejos del hombro) al tronco
bod=np.zeros(n,bool); bod[seg['body']]=True
from scipy.spatial import cKDTree
for side in ('left_arm','right_arm'):
    arm=np.zeros(n,bool); arm[seg[side]]=True
    J=info[side][1]; far=arm&(np.linalg.norm(W-J,axis=1)>0.12)&(W[:,1]>1.0)
    dd,_=cKDTree(W[bod&(np.abs(W[:,1]-1.2)<0.25)]).query(W[far]); print(side,'separación brazo-tronco mín %.1f mm'%(dd.min()*1000))
igl.write_triangle_mesh(sys.argv[3],W,F)
