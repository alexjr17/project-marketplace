# Patrón de Blender -> piezas a escala real, derechas y en su cuadro; grosor de tela (adentro sin estampar).
import sys, os, numpy as np
sys.path.insert(0,'../ov')
from glbio import write
tag,out=sys.argv[1],sys.argv[2]
THICK=float(os.environ.get('THICK','0.005')); S=0.397; SPARE=(0.985,0.985)
P=np.load(f'{tag}-oP.npy'); F=np.load(f'{tag}-oF.npy'); piece=np.load(f'{tag}-piece.npy')
luv=np.load(f'{tag}-luv.npy').reshape(-1,3,2); lv=np.load(f'{tag}-lv.npy').reshape(-1,3)
assert (lv==F).all()
QUADS={0:(0.25,0.25),1:(0.75,0.25),2:(0.25,0.75),3:(0.75,0.75)}
RIGHT={0:np.array([1,0,0.]),1:np.array([-1,0,0.]),2:np.array([0,0,1.]),3:np.array([0,0,-1.])}
outP,outU,outT=[],[],[]; base=0; SRC=[]
for k in range(4):
    fm=np.nonzero(piece==k)[0]
    # vértices propios de la pieza (se separan donde el uv se corta: costura de la manga)
    key=np.c_[F[fm].reshape(-1),np.round(luv[fm].reshape(-1,2),6)]
    uk,inv=np.unique(key,axis=0,return_inverse=True)
    V=P[uk[:,0].astype(int)]; UV=uk[:,1:].copy(); TT=inv.reshape(-1,3)
    # escala real
    Pt=V[TT]; Qt=UV[TT]
    a3=np.linalg.norm(np.cross(Pt[:,1]-Pt[:,0],Pt[:,2]-Pt[:,0]),axis=1).sum()/2
    a2=np.abs((Qt[:,1,0]-Qt[:,0,0])*(Qt[:,2,1]-Qt[:,0,1])-(Qt[:,2,0]-Qt[:,0,0])*(Qt[:,1,1]-Qt[:,0,1])).sum()/2
    UV=(UV-UV.mean(0))*np.sqrt(a3/a2)*S
    # derecha: u crece hacia la derecha de la vista de la pieza
    if np.corrcoef(UV[:,0],V@RIGHT[k])[0,1]<0: UV[:,0]*=-1
    # arriba: frente/espalda la vertical; manga, del puño al hombro
    if k<2: up=np.array([0,1.,0])
    else:
        c=V.mean(0); up=np.array([0,1.,0])  # provisional
        side=-1 if k==2 else 1
        # eje de la manga (PCA) apuntando hacia el hombro (hacia el cuerpo)
        X=V-c; _,_,vt=np.linalg.svd(X,full_matrices=False); ax=vt[0]
        if ax[0]*side>0: ax=-ax
        up=ax
    h=V@up; g,*_=np.linalg.lstsq(np.c_[UV,np.ones(len(UV))],h,rcond=None)
    rot=-np.pi/2-np.arctan2(g[1],g[0]); R=np.array([[np.cos(rot),-np.sin(rot)],[np.sin(rot),np.cos(rot)]])
    UV=UV@R.T
    # tras girar, revisar el espejo otra vez
    if np.corrcoef(UV[:,0],V@RIGHT[k])[0,1]<0:
        UV[:,0]*=-1
    span=UV.max(0)-UV.min(0)
    if span.max()>0.46: print('AVISO pieza',k,'achicada',round(0.46/span.max(),3)); UV*=0.46/span.max()
    UV=UV-(UV.max(0)+UV.min(0))/2+QUADS[k]
    print('pieza',k,'caras',len(TT),'span',span.round(3))
    outP.append(V); outU.append(UV); outT.append(TT+base); base+=len(V); SRC.append(uk[:,0].astype(int))
# tela de afuera sin estampar (capucha): su forma, sin patrón
fm=np.nonzero(piece==4)[0]
if len(fm):
    uk,inv=np.unique(F[fm].reshape(-1),return_inverse=True)
    outP.append(P[uk]); outU.append(np.tile(SPARE,(len(uk),1))); outT.append(inv.reshape(-1,3)+base); base+=len(uk); SRC.append(uk.astype(int))
    print('sin estampar', len(fm))
Po=np.vstack(outP); Uo=np.vstack(outU); To=np.vstack(outT)
# normales por posición (suaves entre piezas)
kk=np.round(Po,6); _,w=np.unique(kk,axis=0,return_inverse=True); w=w.reshape(-1)
fn=np.cross(Po[To[:,1]]-Po[To[:,0]],Po[To[:,2]]-Po[To[:,0]])
acc=np.zeros((w.max()+1,3))
for j in range(3): np.add.at(acc,w[To[:,j]],fn)
N=acc[w]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
# hacia afuera? (la mayoría de las normales se alejan del eje del cuerpo)
cz=(Po[:,2].min()+Po[:,2].max())/2
flipped=False
if np.mean(np.sum(N*np.c_[Po[:,0],0*Po[:,1],Po[:,2]-cz],1))<0:
    N=-N; To=To[:,[0,2,1]]; flipped=True
# dirección hacia adentro suave (sin el ruido de las arrugas chicas): así la capa de adentro no cruza la de afuera en los bordes
from scipy.sparse import coo_matrix as _coo
ee=np.r_[w[To[:,[0,1]]],w[To[:,[1,2]]],w[To[:,[2,0]]]]
nW=w.max()+1
Adj=_coo((np.ones(2*len(ee)),(np.r_[ee[:,0],ee[:,1]],np.r_[ee[:,1],ee[:,0]])),shape=(nW,nW)).tocsr()
Nw=np.zeros((nW,3)); Nw[w]=N
for _ in range(6): Nw=Nw+Adj@Nw; Nw/=np.maximum(np.linalg.norm(Nw,axis=1,keepdims=True),1e-12)
Noff=Nw[w]
# adentro: la misma tela corrida hacia adentro, caras al revés
Pi=Po-Noff*THICK; Ti=To[:,[0,2,1]]+len(Po)
# borde de las aberturas: une afuera y adentro
Fw=w[To]; E=np.r_[Fw[:,[0,1]],Fw[:,[1,2]],Fw[:,[2,0]]]; Eo=np.r_[To[:,[0,1]],To[:,[1,2]],To[:,[2,0]]]
Es=np.sort(E,1); u_,c_=np.unique(Es,axis=0,return_counts=True)
bset=set(map(tuple,u_[c_==1])); rim=[]
for (a,b),(oa,ob) in zip(E,Eo):
    if tuple(sorted((a,b))) in bset:
        rim.append([ob,oa,oa+len(Po)]); rim.append([ob,oa+len(Po),ob+len(Po)])
rim=np.array(rim)
allP=np.vstack([Po,Pi]); allU=np.vstack([Uo,np.tile(SPARE,(len(Pi),1))]); allN=np.vstack([N,-N])
# el borde usa los vértices de afuera (uv de pieza): copias con uv sin estampar
rv=np.unique(rim); remap=-np.ones(len(allP),int); remap[rv]=np.arange(len(rv))+len(allP)
rimP=allP[rv]; rimU=np.tile(SPARE,(len(rv),1))
# normal del borde: la de sus propias caras (mira hacia afuera de la abertura)
fr=np.cross(allP[rim[:,1]]-allP[rim[:,0]],allP[rim[:,2]]-allP[rim[:,0]])
accr=np.zeros((len(allP),3))
for j in range(3): np.add.at(accr,rim[:,j],fr)
rimN=accr[rv]; rimN/=np.maximum(np.linalg.norm(rimN,axis=1,keepdims=True),1e-12)
allP=np.vstack([allP,rimP]); allU=np.vstack([allU,rimU]); allN=np.vstack([allN,rimN]); rim=remap[rim]
allT=np.vstack([To,Ti,rim])
print('afuera',len(To),'adentro',len(Ti),'borde',len(rim),'vértices',len(allP))
np.savez(out.replace('.glb','-map.npz'),src=np.concatenate(SRC),To=To,rv=rv,w=w,flip=np.array(flipped),thick=THICK)
write(out,[{'name':'camiseta','pos':allP,'nor':allN,'uv':np.clip(allU,0.002,0.998),'idx':allT,'color':[1,1,1,1]}])
