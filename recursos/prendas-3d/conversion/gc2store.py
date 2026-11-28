# Prenda de GarmentCode -> piezas y costuras para el desdoblado (unwrap.py) y el terminado (finalize.py).
import sys, numpy as np
from scipy.sparse import coo_matrix
src,tag=sys.argv[1],sys.argv[2]; FR=dict(height=0.976,y0=0.245)
V=[];F=[]
for l in open(f'{src}_sim.obj'):
    s=l.split()
    if s and s[0]=='v': V.append([float(x) for x in s[1:4]])
    elif s and s[0]=='f': F.append([int(x.split('/')[0])-1 for x in s[1:4]])
V=np.array(V);F=np.array(F)
import os
if os.environ.get('POS'): V=np.load(os.environ['POS']).astype(float)
if os.environ.get('FACES'): F=np.load(os.environ['FACES']).astype(int)   # caras internas del simulador (GarmentCode renumera costuras)
if V[:,1].max()>10: V/=100
lab=[l.strip() for l in open(f'{src}_sim_segmentation.txt')]
# suavizado leve (Taubin): sin la textura de arruguitas, sin encoger
n=len(V); E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]
A=coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel()
SM=int(sys.argv[3]) if len(sys.argv)>3 else 6
def smooth(V):
    for _ in range(SM):
        for lam in (0.5,-0.53): V=V+lam*((A@V)/deg[:,None]-V)
    return V
V=smooth(V)
# tamaño de la tienda
mn,mx=V.min(0),V.max(0); k=FR['height']/(mx[1]-mn[1])
off=np.array([(mn[0]+mx[0])/2,mn[1],(mn[2]+mx[2])/2])
V=(V-off)*k+[0,FR['y0'],0]
np.savez(f'{tag}-xf.npz',k=k,off=off,y0=FR['y0'],sm=SM)
# pieza de cada cara
def kind(s):
    if 'ftorso' in s: return 'f'
    if 'btorso' in s: return 'b'
    if 'sleeve_f' in s: return 'sf'
    if 'sleeve_b' in s: return 'sb'
    return None
vk=[kind(s) for s in lab]
fc=V[F].mean(1); half=np.array([None]*len(F),dtype=object)
for i,f in enumerate(F):
    ks=[vk[j] for j in f if vk[j]]
    half[i]=max(set(ks),key=ks.count) if ks else None
# caras con los tres puntos en una costura (sin pieza): toman la pieza de sus vecinas
Es_=np.sort(E,1); fi_=np.tile(np.arange(len(F)),3); o_=np.lexsort((Es_[:,1],Es_[:,0])); E2,f2=Es_[o_],fi_[o_]
sm_=(E2[1:]==E2[:-1]).all(1); na,nb=f2[:-1][sm_],f2[1:][sm_]
nbr=[[] for _ in range(len(F))]
for a_,b_ in zip(na,nb): nbr[a_].append(b_); nbr[b_].append(a_)
for _ in range(20):
    miss=[i for i in range(len(F)) if half[i] is None]
    if not miss: break
    for i in miss:
        ks=[half[j] for j in nbr[i] if half[j] is not None]
        if ks: half[i]=max(set(ks),key=ks.count)
print('caras sin pieza al final',sum(h is None for h in half))
piece=np.array([0 if k_=='f' else 1 if k_=='b' else (2 if fc[i,0]<0 else 3) for i,k_ in enumerate(half)])
# costura de abajo de cada manga: aristas entre la mitad delantera y la trasera, del lado de abajo del brazo
Es=np.sort(E,1); fi=np.tile(np.arange(len(F)),3); o=np.lexsort((Es[:,1],Es[:,0])); Es2,fi2=Es[o],fi[o]
same=(Es2[1:]==Es2[:-1]).all(1); ea,eb,ee=fi2[:-1][same],fi2[1:][same],Es2[:-1][same]
cut=[]
for p,side in ((2,-1),(3,1)):
    m=piece==p; c=fc[m]; mu=c.mean(0); _,_,vt=np.linalg.svd(c-mu,full_matrices=False); ax=vt[0]
    if ax[1]>0: ax=-ax
    down=np.array([-side,-1.0,0]); down-=ax*(ax@down); down/=np.linalg.norm(down)
    sel=(piece[ea]==p)&(piece[eb]==p)&(half[ea]!=half[eb])
    mid=V[ee[sel]].mean(1); lower=((mid-mu)@down)>0
    cand=ee[sel][lower]
    # solo el tramo continuo que nace en el puño (borde abierto de la manga): la costura de abajo
    from scipy.sparse import coo_matrix as _c
    from scipy.sparse.csgraph import connected_components as _cc
    if len(cand):
        vs=np.unique(cand); loc={v:i for i,v in enumerate(vs)}
        n_,lab_=_cc(_c((np.ones(len(cand)),([loc[a] for a,_ in cand],[loc[b] for _,b in cand])),shape=(len(vs),len(vs))),directed=False)
        Eall=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); u_,c_=np.unique(Eall,axis=0,return_counts=True); open_v=set(u_[c_==1].ravel())
        keep=set(lab_[i] for i,v in enumerate(vs) if v in open_v)
        cand=np.array([e for e in cand if lab_[loc[e[0]]] in keep])
    cut+=[tuple(e) for e in cand]
    print('manga',p,'costura delantera/trasera',int(sel.sum()),'se abre por abajo',len(cand))
print('caras por pieza',np.bincount(piece,minlength=4),'tamaño',V.min(0).round(3),V.max(0).round(3))
np.save(f'{tag}-oP.npy',V); np.save(f'{tag}-oF.npy',F); np.save(f'{tag}-piece.npy',piece); np.save(f'{tag}-seam.npy',np.array(cut))
