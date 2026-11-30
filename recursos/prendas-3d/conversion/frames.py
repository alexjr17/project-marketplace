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
outs=np.array(outs)
# Movimiento natural: el desplazamiento respecto al promedio del paso se suaviza en la tela (sin bultitos
# que saltan donde la tela toca el pecho) y en el tiempo (circular: el paso es un bucle).
import os
SPS=int(os.environ.get('MOV_SPATIAL','25')); TMP=[1,2,3,2,1]
base=outs.mean(0); D=outs-base[None]
nA=outs.shape[1]
Fa=None
try:
    import sys as _s; _s.path.insert(0,'../ov'); from glbio import primitives as _pr
    Fa=_pr(f'{tag}-B.glb')[0]['idx'].reshape(-1,3)
except Exception as ex: print('sin caras para suavizar',ex)
if Fa is not None and SPS:
    Ea=np.r_[Fa[:,[0,1]],Fa[:,[1,2]],Fa[:,[2,0]]]
    # vértices en la misma posición (costuras, capa interna) se mueven juntos
    kk=np.round(base,5); _,wid=np.unique(kk,axis=0,return_inverse=True); wid=wid.reshape(-1); nW=wid.max()+1
    Ew=wid[Ea]; Ew=Ew[Ew[:,0]!=Ew[:,1]]
    A2=coo_matrix((np.ones(2*len(Ew)),(np.r_[Ew[:,0],Ew[:,1]],np.r_[Ew[:,1],Ew[:,0]])),shape=(nW,nW)).tocsr(); A2.data[:]=1; dg=np.maximum(np.asarray(A2.sum(1)).ravel(),1)
    cnt=np.bincount(wid,minlength=nW).astype(float)
    for f in range(len(D)):
        Dw=np.zeros((nW,3)); np.add.at(Dw,wid,D[f]); Dw/=cnt[:,None]
        for _ in range(SPS): Dw=0.5*Dw+0.5*(A2@Dw)/dg[:,None]
        D[f]=Dw[wid]
# Movimiento según el contacto con el cuerpo: donde la tela está apoyada (hombros, pecho, espalda alta)
# acompaña al cuerpo y casi no se mueve sola; donde cuelga libre (mangas, costados, ruedo) se balancea.
# Con CONTACT_BODY (el .obj del maniquí, en metros) se mide la distancia real; si no, la franja del pecho.
if Fa is not None:
    Ua=_pr(f'{tag}-B.glb')[0]['uv']
    if os.environ.get('CONTACT_BODY'):
        from scipy.spatial import cKDTree
        BV=[]
        for l in open(os.environ['CONTACT_BODY']):
            if l.startswith('v '): BV.append([float(t) for t in l.split()[1:4]])
        BV=np.array(BV)
        # posiciones de la tela en reposo, en metros y en el mismo espacio del cuerpo (antes de la escala de la tienda)
        R=FR.mean(0); Rv=R[src]
        dist=cKDTree(BV).query(Rv)[0]*100            # cm
        d2=np.r_[dist,dist]; dist=np.r_[d2,d2[rv]]
        def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
        lo=float(os.environ.get('CONTACT_MIN','0.2'))
        damp=lo+(1-lo)*ss(float(os.environ.get('CONTACT_NEAR','1.2')),float(os.environ.get('CONTACT_FAR','4.0')),dist)
        print('contacto: apoyada %.0f%% de la tela, libre %.0f%%'%((dist<1.2).mean()*100,(dist>4).mean()*100))
    else:
        yy=base[:,1]; hh=(yy-yy.min())/(yy.max()-yy.min())
        def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
        band=ss(0.50,0.60,hh)*(1-ss(0.80,0.88,hh))
        torso=(Ua[:,1]<0.5).astype(float)
        damp=1-float(os.environ.get('CHEST_DAMP','0.75'))*band*torso
    if os.environ.get('CONTACT_BODY'):
        # Movimiento = el de conjunto (la tela acompaña al cuerpo: giro del torso, vaivén, brazos) + el propio
        # de la tela (pliegues que se mueven, balanceo). Lo de conjunto se conserva en toda la prenda (no se
        # frena: misma velocidad y amplitud); lo propio casi se apaga donde la tela está apoyada (pecho,
        # hombros, espalda alta: sin brincos) y se conserva un poco más fuerte donde cuelga libre, con inercia.
        G=int(os.environ.get('MOV_GLOBAL','120'))
        Db=np.empty_like(D)
        for f in range(len(D)):
            Dw=np.zeros((nW,3)); np.add.at(Dw,wid,D[f]); Dw/=cnt[:,None]
            for _ in range(G): Dw=0.5*Dw+0.5*(A2@Dw)/dg[:,None]
            Db[f]=Dw[wid]
        S=D-Db
        free=ss(float(os.environ.get('CONTACT_NEAR','1.2')),float(os.environ.get('CONTACT_FAR','4.0')),dist)
        lo=float(os.environ.get('CONTACT_MIN','0.12')); hi=float(os.environ.get('FREE_GAIN','1.6'))
        gain=lo+(hi-lo)*free
        lag=float(os.environ.get('FREE_LAG','0.4'))*free[None,:,None]
        S=(1-lag)*S+lag*np.roll(S,1,axis=0)
        # Lo libre se balancea un poco más que el torso (ruedo y mangas respecto al cuerpo).
        Dg=np.empty_like(D)
        for f in range(len(D)):
            Dw=np.zeros((nW,3)); np.add.at(Dw,wid,Db[f]); Dw/=cnt[:,None]
            for _ in range(int(os.environ.get('MOV_BODY','600'))): Dw=0.5*Dw+0.5*(A2@Dw)/dg[:,None]
            Dg[f]=Dw[wid]
        sw=1+float(os.environ.get('FREE_SWING','0.8'))*free[None,:,None]
        D=Dg+(Db-Dg)*sw+S*gain[None,:,None]
        # Inercia: lo que cuelga libre va un poco detrás del cuerpo (ruedo y mangas "siguen" el paso).
        dl=float(os.environ.get('FREE_DELAY','1.5'))*free
        i0=np.floor(dl).astype(int); fr=(dl-i0)[None,:,None]
        Dn=np.empty_like(D); idx=np.arange(len(D))
        for f in range(len(D)):
            a=D[(f-i0)%len(D),np.arange(D.shape[1])]; b2=D[(f-i0-1)%len(D),np.arange(D.shape[1])]
            Dn[f]=a*(1-fr[0])+b2*fr[0]
        D=Dn
        print('conjunto %.2f mm, propio %.2f mm'%(np.linalg.norm(Db,axis=2).mean()*1000/float(xf['k']), np.linalg.norm(S,axis=2).mean()*1000/float(xf['k'])))
    else:
        D=D*damp[None,:,None]
TMP=[1,3,4,3,1] if os.environ.get('CONTACT_BODY') else TMP
k=np.array(TMP,float); k/=k.sum(); h=len(k)//2
D=sum(k[i]*np.roll(D,i-h,axis=0) for i in range(len(k)))
outs=(base[None]+D).astype(np.float32)
outs.tofile(out)
print('cuadros',outs.shape,'MB',round(outs.nbytes/1e6,1))
