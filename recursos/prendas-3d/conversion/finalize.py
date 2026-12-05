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
        if ax[1]<0: ax=-ax          # hacia el hombro = hacia arriba (sirve con brazos en A o colgando)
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
# Tela doble cosida (DOBLE=1): tira del cuello (rib doblado) y dobladillos de puños y ruedo. Dentro de la
# banda la tela es el doble de gruesa (la capa de adentro se corre más) y la de afuera sube un poco, con
# un escalón corto en la línea del pespunte; el canto del borde queda redondeado (doblez).
thick=np.full(len(Po),THICK); lift=np.zeros(len(Po)); band=np.zeros(len(Po))
if os.environ.get('DOBLE'):
    from scipy.sparse.csgraph import dijkstra as _dj
    xf=np.load(f'{tag}-xf.npz'); cm=float(xf['k'])/100          # unidades del modelo por cm
    Fw0=w[To]; E0=np.r_[Fw0[:,[0,1]],Fw0[:,[1,2]],Fw0[:,[2,0]]]; Es0=np.sort(E0,1); u0,c0=np.unique(Es0,axis=0,return_counts=True)
    bd=u0[c0==1]; Pw=np.zeros((nW,3)); Pw[w]=Po
    L0=np.linalg.norm(Pw[u0[:,0]]-Pw[u0[:,1]],axis=1)
    G=_coo((np.r_[L0,L0],(np.r_[u0[:,0],u0[:,1]],np.r_[u0[:,1],u0[:,0]])),shape=(nW,nW)).tocsr()
    # aberturas: lazos del borde; la más alta es el cuello
    nb={}
    for a_,b_ in bd: nb.setdefault(a_,[]).append(b_); nb.setdefault(b_,[]).append(a_)
    seen=set(); loops=[]
    for st in nb:
        if st in seen: continue
        lp=[st]; seen.add(st); pr=None; cu=st
        while True:
            nx=[q for q in nb[cu] if q!=pr and q not in seen]
            if not nx: break
            pr,cu=cu,nx[0]; lp.append(cu); seen.add(cu)
        loops.append(np.array(lp))
    top=max(range(len(loops)),key=lambda i: Pw[loops[i],1].mean())
    low=min(range(len(loops)),key=lambda i: Pw[loops[i],1].mean())   # ruedo (pretina del buzo: WB_CM)
    bw=np.zeros(nW); bwN=np.zeros(nW)
    for i,lp in enumerate(loops):
        d=_dj(G,indices=lp,min_only=True)
        W_=(float(os.environ.get('NECK_CM','2.2')) if i==top else float(os.environ.get('WB_CM',os.environ.get('HEM_CM','2.8'))) if i==low else float(os.environ.get('HEM_CM','2.8')))*cm
        t_=np.clip((W_-d)/(0.4*cm),0,1); t_=t_*t_*(3-2*t_)      # escalón corto (2,5 mm) en el pespunte
        bw=np.maximum(bw,t_)
        if i==top: bwN=np.maximum(bwN,t_)
    # Cuello acanalado (rib doblado, más grueso que el dobladillo): NECK_K más grosor y NECK_LIFT cm hacia afuera.
    band=bw[w]; bandN=bwN[w]
    thick=THICK*(1+float(os.environ.get('DOBLE_K','0.4'))*band+float(os.environ.get('NECK_K','0'))*bandN)
    lift=(float(os.environ.get('LIFT','0.02'))*band+float(os.environ.get('NECK_LIFT','0'))*bandN)*cm   # +0,2 mm afuera
    # Costuras entre piezas (hombro, costados, sisas, bajo la manga): dos capas cosidas -> franja del margen
    # un poco más alta (SEAM_LIFT cm, ancho SEAM_CM) y un surco fino en la línea (SEAM_GROOVE cm).
    if float(os.environ.get('SEAM_LIFT','0'))>0:
        mult=np.bincount(w,minlength=nW); sw=np.nonzero(mult>1)[0]
        sw=sw[~np.isin(sw,np.concatenate(loops))] if len(loops) else sw   # no los bordes de las aberturas
        dS=_dj(G,indices=sw,min_only=True)/cm
        SC=float(os.environ.get('SEAM_CM','1.0'))
        tS=np.clip((SC-dS)/0.35,0,1); tS=tS*tS*(3-2*tS)
        gS=np.exp(-(dS/0.09)**2)
        liftS=(float(os.environ['SEAM_LIFT'])*tS-float(os.environ.get('SEAM_GROOVE','0.03'))*gS)*cm
        lift=lift+liftS[w]
        print('costuras: %d puntos de unión, franja %.1f cm, realce %.2f mm'%(len(sw),SC,float(os.environ['SEAM_LIFT'])*10))
    if os.environ.get('POCKET') and os.environ.get('RIB_SEG'):
        # Buzo: bolsillo canguro (doble capa) un poco más alto que el frente, con el canto suave
        from bolsillo import contorno, dentro
        labs=np.array([l.strip() for l in open(os.environ['RIB_SEG'])])[np.concatenate(SRC)]
        rib_=np.char.find(labs,'wb_front')>=0
        fr_=(Uo[:,0]<0.5)&(Uo[:,1]<0.5)
        e_=np.r_[To[:,[0,1]],To[:,[1,2]]]; l3_=np.linalg.norm(Po[e_[:,0]]-Po[e_[:,1]],axis=1); l2_=np.linalg.norm(Uo[e_[:,0]]-Uo[e_[:,1]],axis=1)
        uvcm=float(np.median(l2_[l3_>1e-6]/l3_[l3_>1e-6]))*cm     # uv por cm de tela
        from bolsillo import centro_frente
        cfu_=np.median(Uo[centro_frente(To,labs),0]); near_=rib_&(np.abs(Uo[:,0]-cfu_)<3*uvcm)
        vbot_=Uo[near_,1].min()
        X_=(Uo[:,0]-cfu_)/uvcm; Y_=(vbot_-Uo[:,1])/uvcm
        ins_,d_=dentro(X_,Y_,contorno(*[float(x) for x in os.environ['POCKET'].split(',')]))
        if os.environ.get('ZIP_CM'): ins_&=np.abs(X_)>float(os.environ['ZIP_CM'])/2+0.9
        tp=np.clip(d_/0.35,0,1)*ins_*fr_; tp=tp*tp*(3-2*tp)
        lift=lift+float(os.environ.get('POCKET_LIFT','0.35'))*cm*tp
        thick=thick*(1+0.6*tp)
        print('bolsillo: %d vértices realzados'%((tp>0.5).sum()))
    if os.environ.get('ZIP_CM'):
        # Buzo con cierre: franja del centro del frente (cinta + dientes) un poco más alta y gruesa
        from bolsillo import centro_frente
        from scipy.spatial import cKDTree as _kd
        labs=np.array([l.strip() for l in open(os.environ['RIB_SEG'])])[np.concatenate(SRC)]
        fr_=(Uo[:,0]<0.5)&(Uo[:,1]<0.5)
        cfi=centro_frente(To,labs); cfp=Po[cfi]
        # la pretina (una sola pieza) sigue la línea del centro hasta el ruedo
        lo=cfp[np.argmin(cfp[:,1])]; ext=np.array([lo+np.array([0,-k*0.5*cm,0]) for k in range(1,20)])
        hw=float(os.environ['ZIP_CM'])/2*cm; d_=_kd(np.r_[cfp,ext]).query(Po)[0]
        tz=np.clip((hw-d_)/(0.25*cm),0,1); tz=tz*tz*(3-2*tz)*fr_
        lift=lift+float(os.environ.get('ZIP_LIFT','0.22'))*cm*tz
        thick=thick*(1+0.8*tz)
        print('cierre: %d vértices en la franja de %.1f cm'%((tz>0.5).sum(),float(os.environ['ZIP_CM'])))
    Po=Po+Noff*lift[:,None]
    print('tela doble: bandas en %d vértices (cuello %.1f cm, puños y ruedo %.1f cm)'%((band>0.5).sum(),float(os.environ.get('NECK_CM','2.2')),float(os.environ.get('HEM_CM','2.8'))))
# adentro: la misma tela corrida hacia adentro, caras al revés
Pi=Po-Noff*thick[:,None]; Ti=To[:,[0,2,1]]+len(Po)
# borde de las aberturas: une afuera y adentro
Fw=w[To]; E=np.r_[Fw[:,[0,1]],Fw[:,[1,2]],Fw[:,[2,0]]]; Eo=np.r_[To[:,[0,1]],To[:,[1,2]],To[:,[2,0]]]
Es=np.sort(E,1); u_,c_=np.unique(Es,axis=0,return_counts=True)
bset=set(map(tuple,u_[c_==1])); rim=[]
for (a,b),(oa,ob) in zip(E,Eo):
    if tuple(sorted((a,b))) in bset:
        rim.append([ob,oa,oa+len(Po)]); rim.append([ob,oa+len(Po),ob+len(Po)])
rim=np.array(rim)
if os.environ.get('DOBLE') and len(rim):
    # Canto del doblez (puños, ruedo, cuello): medio tubo de tela de afuera hacia adentro, con RIM_SEG tramos
    # sobre un semicírculo (normales del círculo: la luz rueda como en tela doblada, sin arista).
    rv0=np.unique(rim[rim<len(Po)])
    nbm={}
    for t3 in To:
        for a_ in t3:
            for b_ in t3:
                if a_!=b_: nbm.setdefault(a_,set()).add(b_)
    rimset=set(rv0.tolist())
    out_dir=np.zeros((len(Po),3))
    for v in rv0:
        inn=[q for q in nbm.get(v,()) if q not in rimset]
        dvec=Po[v]-(Po[inn].mean(0) if inn else Po[v]); dvec-=Noff[v]*np.dot(dvec,Noff[v])
        out_dir[v]=dvec/max(np.linalg.norm(dvec),1e-12)
    K=int(os.environ.get('RIM_SEG','6')); nR=len(rv0); ri=-np.ones(len(Po),int); ri[rv0]=np.arange(nR)
    C=(Po[rv0]+Pi[rv0])/2; rr=(thick[rv0]/2)[:,None]; nn0=Noff[rv0]; oo=out_dir[rv0]
    ringP=[]; ringN=[]
    for k in range(K+1):
        th=np.pi*k/K; nk=np.cos(th)*nn0+np.sin(th)*oo
        ringP.append(C+rr*nk); ringN.append(nk/np.maximum(np.linalg.norm(nk,axis=1,keepdims=True),1e-12))
    rimP=np.vstack(ringP); rimN=np.vstack(ringN); base_r=len(Po)+len(Pi)
    rf=[]
    for (a,b),(oa,ob) in zip(E,Eo):
        if tuple(sorted((a,b))) in bset:
            for k in range(K):
                a0,b0=base_r+k*nR+ri[oa],base_r+k*nR+ri[ob]; a1,b1=a0+nR,b0+nR
                rf+=[[b0,a0,a1],[b0,a1,b1]]
    rim=np.array(rf)
    allP=np.vstack([Po,Pi,rimP]); allU=np.vstack([Uo,np.tile(SPARE,(len(Pi)+len(rimP),1))]); allN=np.vstack([N,-N,rimN])
    rv=np.arange(base_r,base_r+len(rimP))
    print('canto redondeado: %d puntos de borde x %d tramos'%(nR,K))
else:
    allP=np.vstack([Po,Pi]); allU=np.vstack([Uo,np.tile(SPARE,(len(Pi),1))]); allN=np.vstack([N,-N])
    # el borde usa los vértices de afuera (uv de pieza): copias con uv sin estampar
    rv=np.unique(rim); remap=-np.ones(len(allP),int); remap[rv]=np.arange(len(rv))+len(allP)
    rimP=allP[rv]; rimU=np.tile(SPARE,(len(rv),1))
    fr=np.cross(allP[rim[:,1]]-allP[rim[:,0]],allP[rim[:,2]]-allP[rim[:,0]])
    accr=np.zeros((len(allP),3))
    for j in range(3): np.add.at(accr,rim[:,j],fr)
    rimN=accr[rv]; rimN/=np.maximum(np.linalg.norm(rimN,axis=1,keepdims=True),1e-12)
    allP=np.vstack([allP,rimP]); allU=np.vstack([allU,rimU]); allN=np.vstack([allN,rimN]); rim=remap[rim]
allT=np.vstack([To,Ti,rim])
print('afuera',len(To),'adentro',len(Ti),'borde',len(rim),'vértices',len(allP))
np.savez(out.replace('.glb','-map.npz'),src=np.concatenate(SRC),To=To,rv=rv,w=w,flip=np.array(flipped),thick=THICK)
write(out,[{'name':'camiseta','pos':allP,'nor':allN,'uv':np.clip(allU,0.002,0.998),'idx':allT,'color':[1,1,1,1]}])
