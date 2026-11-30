# Prenda en reposo simétrica: cada punto se promedia con el espejo de la superficie del otro lado (x=0, el
# centro del cuerpo). Así las dos mangas y los dos costados quedan iguales de frente.
# Uso: sym.py reposo.npy caras.npy salida.npy [pasadas]
import sys, numpy as np, igl
R=np.load(sys.argv[1]).astype(float); F=np.load(sys.argv[2]).astype(np.int64); it=int(sys.argv[4]) if len(sys.argv)>4 else 6
V=R.copy()
for k in range(it):
    M=V*[-1,1,1]; Fm=F[:,[0,2,1]]
    d,_,C=igl.point_mesh_squared_distance(V,M,Fm)
    V=0.5*(V+C)
    print('pasada',k+1,'diferencia media %.2f mm, máx %.1f mm'%(np.sqrt(d).mean()*10,np.sqrt(d).max()*10))
np.save(sys.argv[3],V.astype(np.float32))
# Solo mangas (SOLO_MANGAS=1): el cuerpo queda como cayó; la simetría entra desde la sisa hacia el puño.
import os
if os.environ.get('SOLO_MANGAS'):
    from scipy.sparse import coo_matrix
    lab=[l.strip() for l in open(os.environ['SOLO_MANGAS'],encoding='utf-8')]
    wv=np.array([1.0 if 'sleeve' in l else (0.0 if ('torso' in l) else 0.5) for l in lab])
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]; n=len(R)
    A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; dg=np.asarray(A.sum(1)).ravel()
    sl=(wv>=1).astype(float); w0=np.maximum(sl,((wv==0.5)&((A@sl)>0)).astype(float))   # manga + su costura de sisa
    for _ in range(10): wv=0.5*wv+0.5*(A@wv)/dg         # transición suave hacia el cuerpo
    wv=np.maximum(wv,w0)                                # la manga entera (y su costura) queda 100% simétrica
    Vs=R+(V-R)*wv[:,None]
    print('solo mangas: %d puntos de manga, cuerpo sin tocar %d'%((wv>0.99).sum(),(wv<0.01).sum()))
    np.save(sys.argv[3],Vs.astype(np.float32))
