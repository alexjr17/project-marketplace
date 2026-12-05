# Control de la UV del buzo / camiseta: cada pieza en su cuadrante, sin espejar, derecha y arriba bien;
# puños en su manga, pretina en su torso, capucha (y canto/adentro) en la esquina u,v > 0.975.
# Uso: uvcheck.py <tag> <..._sim_segmentation.txt>
import sys, numpy as np
sys.path.insert(0,'../ov'); from glbio import primitives
tag,segp=sys.argv[1],sys.argv[2]
mp=np.load(f'{tag}-B-map.npz'); src=mp['src']; nO=len(mp['w'])
p=primitives(f'{tag}-B.glb')[0]; P,U=p['pos'],p['uv']
lab=np.array([l.strip() for l in open(segp)])[src]; Po,Uo=P[:nO],U[:nO]
spare=(Uo[:,0]>0.975)&(Uo[:,1]>0.975)
q=np.where(spare,-1,(Uo[:,0]>=0.5).astype(int)+2*(Uo[:,1]>=0.5).astype(int))
names={0:'frente',1:'espalda',2:'manga der (x<0)',3:'manga izq (x>0)',-1:'esquina sin estampar'}
def want(l,x):
    if 'hood' in l: return -1
    if 'ftorso' in l or 'wb_front' in l: return 0
    if 'btorso' in l or 'wb_back' in l: return 1
    if 'sleeve' in l or 'cuff' in l: return 2 if x<0 else 3
    return None
bad=0; rep={}
for l,x,qq in zip(lab,Po[:,0],q):
    w=want(l,x)
    if w is None: continue
    key=l.split('_',1)[-1] if 'hood' not in l else 'hood'
    r=rep.setdefault((l,w),[0,0]); r[0]+=1; r[1]+=(qq!=w)
for (l,w),(n,b) in sorted(rep.items()):
    if b: print('MAL  %-18s %5d vértices, %d fuera de %s'%(l,n,b,names[w])); bad+=b
print('etiquetas revisadas:',len(rep),'| fuera de su cuadrante:',bad)
# orientación por cuadrante
for k in range(4):
    m=q==k
    if not m.any(): continue
    V=Po[m]; UV=Uo[m]
    right={0:V[:,0],1:-V[:,0],2:V[:,2],3:-V[:,2]}[k]
    if k<2: up=V[:,1]
    else:
        X=V-V.mean(0); _,_,vt=np.linalg.svd(X,full_matrices=False); ax=vt[0]; ax=ax if ax[1]>0 else -ax; up=V@ax
    cu=np.corrcoef(UV[:,0],right)[0,1]; cv=np.corrcoef(UV[:,1],up)[0,1]
    print('%-16s u~derecha %+.2f  v~arriba %+.2f (debe ser negativo: arriba = v chica)  %s'%(names[k],cu,cv,'OK' if cu>0.5 and cv<-0.5 else 'REVISAR'))
inner=U[nO:]; print('cara interna y canto en la esquina:',bool(((inner[:,0]>0.975)&(inner[:,1]>0.975)).all()),'| capucha:',int((spare&np.char.find(lab,'hood')>=0).sum()) if spare.any() else 0,'vértices')
