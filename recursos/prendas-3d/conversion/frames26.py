# Paso caminando sobre el modelo quieto instalado (v26): cada vértice de la tienda se mueve como su punto de la
# simulación. El movimiento sale entero de la simulación; aquí solo se quita ruido (suavizado leve en la tela y
# en el tiempo) y se cierra el bucle sin salto (la pequeña deriva entre el último y el primer cuadro se reparte).
# Uso: frames26.py <tag> <caras.npy> <reposo.npy> <paso.npy> <salida.bin> [cada_n]
import sys, numpy as np, os
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
sys.path.insert(0,'../ov'); from glbio import primitives
tag,facesp,restp,walkp,out=sys.argv[1:6]; step=int(sys.argv[6]) if len(sys.argv)>6 else 2
F=np.load(facesp).reshape(-1,3).astype(int); R=np.load(restp).astype(float); FR=np.load(walkp).astype(float)[::step]
if R[:,1].max()>10: R/=100
if FR[...,1].max()>10: FR/=100
xf=np.load(f'{tag}-xf.npz'); mp=np.load(f'{tag}-B-map.npz'); src=mp['src']
S=primitives(f'{tag}-B.glb')[0]['pos'].astype(float)
n=len(R); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel()
def prep(V):
    for _ in range(int(xf['sm'])):
        for lam in (0.5,-0.53): V=V+lam*((A@V)/deg[:,None]-V)
    return (V-xf['off'])*float(xf['k'])+[0,float(xf['y0']),0]
Rm=prep(R)
j=cKDTree(Rm[src]).query(S)[1]; vid=src[j]                  # punto de la simulación de cada vértice de la tienda
print('vértices tienda',len(S),'dist. máx al punto de la simulación %.2f mm'%(cKDTree(Rm[src]).query(S)[0].max()/float(xf['k'])*1000))
D=np.array([prep(V)-Rm for V in FR])                          # desplazamiento por punto de la simulación
# bucle sin salto: la deriva entre el último cuadro y el primero se reparte a lo largo del ciclo
N=len(D); drift=D[0]-(D[-1]+(D[-1]-D[-2]))
D=D+np.linspace(0,1,N,endpoint=False)[:,None,None]*drift[None]
# solo ruido: suavizado leve en la tela (SPS pasadas) y en el tiempo (1-2-1, circular)
SPS=int(os.environ.get('SPS','4'))
for f in range(N):
    for _ in range(SPS): D[f]=0.5*D[f]+0.5*(A@D[f])/deg[:,None]
D=0.25*np.roll(D,1,0)+0.5*D+0.25*np.roll(D,-1,0)
mm=np.linalg.norm(D,axis=2)/float(xf['k'])*1000
print('cuadros',N,'movimiento medio %.1f mm, p95 %.1f mm, máx %.1f mm'%(mm.mean(),np.percentile(mm,95),mm.max()))
outs=(S[None]+D[:,vid]).astype(np.float32); outs.tofile(out); print('listo',out,outs.shape)
