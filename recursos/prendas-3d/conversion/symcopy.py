# Mangas iguales sin promediar (promediar dos mangas distintas las deja como globos): la manga del lado
# DESDE se copia en espejo sobre la otra (cada punto va a la superficie espejada más cercana), con una
# transición suave hacia el cuerpo, que queda como cayó.
# Uso: symcopy.py reposo.npy caras.npy segmentacion.txt salida.npy desde(left|right)
import sys, numpy as np, igl
from scipy.sparse import coo_matrix
R=np.load(sys.argv[1]).astype(float); F=np.load(sys.argv[2]).reshape(-1,3).astype(np.int64)
lab=[l.strip() for l in open(sys.argv[3],encoding='utf-8')]; src=sys.argv[5]; dst='right' if src=='left' else 'left'
n=len(R); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; dg=np.asarray(A.sum(1)).ravel()
isD=np.array([(dst+'_sleeve') in l for l in lab]).astype(float)
w0=np.maximum(isD,((A@isD)>0).astype(float))         # manga destino + su costura
w=w0.copy()
for _ in range(8): w=np.maximum(w0,0.5*w+0.5*(A@w)/dg)  # transición hacia el cuerpo (unas filas)
M=R*[-1,1,1]; Fm=F[:,[0,2,1]]
d,_,C=igl.point_mesh_squared_distance(R,M,Fm)
V=R+(C-R)*w[:,None]
print('copia %s -> %s: %d puntos, dif media %.1f mm'%(src,dst,(w>0.99).sum(),np.sqrt(d[w>0.99]).mean()*10))
np.save(sys.argv[4],V.astype(np.float32))
