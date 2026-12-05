# Paso caminando sobre el modelo quieto instalado (v26): cada vértice de la tienda se mueve como su punto de la
# simulación. El movimiento sale entero de la simulación; aquí solo se quita ruido (suavizado leve en la tela y
# en el tiempo) y se cierra el bucle sin salto (la pequeña deriva entre el último y el primer cuadro se reparte).
# frames26c: como frames26, pero las mangas largas siguen al brazo. En la simulación del buzo el antebrazo, al
# bracear, atraviesa la manga (hasta 3 cm): la manga se lleva con el brazo (cada rodaja del brazo con su giro y
# traslado desde el reposo, mezcladas como piel), del hombro (simulación) a la muñeca (brazo), y al final se saca
# del cuerpo lo poco que quede (punto más cercano, holgura PUSH_MM). Necesita WALK_BODY y RIB_SEG.
# Uso: frames26c.py <tag> <caras.npy> <reposo.npy> <paso.npy> <salida.bin> [cada_n]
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
# --- mangas con el brazo
import igl, json
Wl=np.load(os.environ['WALK_BODY'])['loop']; Br,Fb=igl.read_triangle_mesh('D:/herramientas/gc-bodies-v25/mm_b16.obj'); Fb=Fb.astype(np.int64)
k_=float(xf['k']); y0_=float(xf['y0']); off_=xf['off']
toB=lambda Y:(Y-[0,y0_,0])/k_+off_
lab=np.array([l.strip() for l in open(os.environ['RIB_SEG'])])
seg=json.load(open('D:/herramientas/gc-bodies-v25/ggg_body_segmentation.json'))
Xr=toB(Rm); NS=16
def kabsch(Pa,Pb):
    ca,cb=Pa.mean(0),Pb.mean(0); H=(Pa-ca).T@(Pb-cb); U_,_,Vt=np.linalg.svd(H); d=np.sign(np.linalg.det(Vt.T@U_.T))
    Rr=Vt.T@np.diag([1,1,d])@U_.T; return Rr,cb-Rr@ca
skin=np.zeros(n); Dsk=np.zeros_like(D)
for side,arm in (('left','left_arm'),('right','right_arm')):
    ids=np.array(seg[arm]); V=Br[ids]; c0=V.mean(0); ax=np.linalg.svd(V-c0,full_matrices=False)[2][0]
    t=(V-c0)@ax
    if (Br[ids][np.argmax(t)][1])>(Br[ids][np.argmin(t)][1]): ax=-ax; t=-t   # t crece del hombro a la muñeca
    t0,t1=t.min(),t.max(); q=np.clip(((t-t0)/(t1-t0)*NS).astype(int),0,NS-1)
    cen=np.array([(j+0.5)/NS*(t1-t0)+t0 for j in range(NS)])
    m=np.array([(side+'_sleeve' in l) or ('sl_'+side+'_cuff' in l) for l in lab])
    ts=(Xr[m]-c0)@ax
    # pesos: interpolación lineal entre las dos rodajas más cercanas
    pos=np.clip((ts-cen[0])/(cen[1]-cen[0]),0,NS-1-1e-6); j0=pos.astype(int); fr=pos-j0
    # del hombro a la muñeca: simulación -> brazo
    u=np.clip((ts-t0)/(t1-t0),0,1); wsk=np.clip((u-0.12)/0.25,0,1); wsk=wsk*wsk*(3-2*wsk)
    skin[m]=wsk
    for f in range(len(FR)):
        Bf=Wl[(step*f)%len(Wl)].astype(float)
        T=[kabsch(Br[ids[q==j]],Bf[ids[q==j]]) for j in range(NS)]
        Y0=np.einsum('nij,nj->ni',np.array([T[j][0] for j in j0]),Xr[m])+np.array([T[j][1] for j in j0])
        j1=np.minimum(j0+1,NS-1)
        Y1=np.einsum('nij,nj->ni',np.array([T[j][0] for j in j1]),Xr[m])+np.array([T[j][1] for j in j1])
        Y=(1-fr)[:,None]*Y0+fr[:,None]*Y1
        Dsk[f][m]=(Y-Xr[m])*k_
D=(1-skin)[None,:,None]*D+skin[None,:,None]*Dsk
print('mangas con el brazo: %d puntos (peso medio %.2f)'%((skin>0).sum(),skin[skin>0].mean()))
# bucle sin salto: la deriva entre el último cuadro y el primero se reparte a lo largo del ciclo
N=len(D); drift=D[0]-(D[-1]+(D[-1]-D[-2]))
D=D+np.linspace(0,1,N,endpoint=False)[:,None,None]*drift[None]
# solo ruido: suavizado leve en la tela (SPS pasadas) y en el tiempo (1-2-1, circular)
SPS=int(os.environ.get('SPS','4'))
for f in range(N):
    for _ in range(SPS): D[f]=0.5*D[f]+0.5*(A@D[f])/deg[:,None]
D=0.25*np.roll(D,1,0)+0.5*D+0.25*np.roll(D,-1,0)
# --- lo poco que quede adentro: afuera por el punto más cercano (holgura PUSH_MM), solo en la manga
marg=float(os.environ.get('PUSH_MM','3.5'))/1000; us=np.unique(src); tot=0; mx=0
for f in range(len(D)):
    Bf=Wl[(step*f)%len(Wl)].astype(float); X=toB(Rm[us]+D[f][us]); r=igl.signed_distance(X,Bf,Fb); sd,cp=r[0],r[2]
    mm_=sd<marg
    if mm_.any():
        dirn=(X[mm_]-cp[mm_])*np.where(sd[mm_]<0,-1,1)[:,None]; dirn/=np.linalg.norm(dirn,axis=1,keepdims=True)+1e-12
        push=np.minimum(marg-sd[mm_],0.02); D[f][us[mm_]]+=dirn*push[:,None]*k_; tot+=mm_.sum(); mx=max(mx,(marg-sd[mm_]).max())
print('sacados del cuerpo al final: %d puntos-cuadro, máx %.1f mm'%(tot,mx*1000))
mm=np.linalg.norm(D,axis=2)/float(xf['k'])*1000
print('cuadros',N,'movimiento medio %.1f mm, p95 %.1f mm, máx %.1f mm'%(mm.mean(),np.percentile(mm,95),mm.max()))
outs=(S[None]+D[:,vid]).astype(np.float32); outs.tofile(out); print('listo',out,outs.shape)
