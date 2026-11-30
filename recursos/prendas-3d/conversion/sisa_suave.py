# Alisa la onda de la costura de sisa (manga-cuerpo) sin tocar la caída: suavizado laplaciano solo en una
# franja de ~2 cm alrededor de la costura, con peso que baja hacia afuera.
# Uso: sisa_suave.py reposo.npy caras.npy segmentacion.txt salida.npy [ancho_cm] [pasadas]
import sys, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
V=np.load(sys.argv[1]).astype(float); F=np.load(sys.argv[2]).reshape(-1,3).astype(int)
lab=[l.strip() for l in open(sys.argv[3],encoding='utf-8')]; W=float(sys.argv[5]) if len(sys.argv)>5 else 2.0; it=int(sys.argv[6]) if len(sys.argv)>6 else 12
n=len(V); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
L=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1)
G=coo_matrix((np.r_[L,L],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr()
A=G.copy(); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel()
isS=np.array(['sleeve' in l for l in lab]); isT=np.array(['torso' in l for l in lab]); isSt=np.array(['stitch' in l for l in lab])
nbS=(A@isS.astype(float))>0; nbT=(A@isT.astype(float))>0
seam=np.nonzero(isSt&nbS&nbT)[0]
d=dijkstra(G,indices=seam,min_only=True)          # cm (posiciones en cm)
w=np.clip(1-d/W,0,1)**1.5
for _ in range(it):
    M=(A@V)/deg[:,None]; V=V+(M-V)*(0.5*w)[:,None]
print('sisa: %d puntos de costura, %d puntos alisados'%(len(seam),(w>0).sum()))
np.save(sys.argv[4],V.astype(np.float32))
