# Ciclo de caminar en el lugar sobre el maniquí (sin esqueleto: giros por zonas con transiciones suaves).
# Piernas desde la cadera + rodilla, brazos al revés de las piernas, torso sube/baja y gira un poco.
import numpy as np, json, sys
import os
B=np.load(os.environ.get('WALK_BODY','tripo-body33.npz')); V0=B['V']; FIT=json.load(open(os.environ.get('WALK_FIT','tripo-fit33.json')))
seg=json.load(open(os.environ.get('WALK_SEG','D:/herramientas/gc-bodies/ggg_body_segmentation.json')))
OUTW=os.environ.get('WALK_OUT','D:/herramientas/gc-bodies/walk.npz')
N=int(sys.argv[1]) if len(sys.argv)>1 else 66; RAMP=int(sys.argv[2]) if len(sys.argv)>2 else 2
import os as _o
A_LEG=np.radians(20); A_KNEE=np.radians(35); A_ARM=np.radians(13); BOB=float(_o.environ.get('WALK_BOB','0.012')); TWIST=np.radians(float(_o.environ.get('WALK_TWIST','4')))
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def rot_x(P,c,a,w):   # giro alrededor del eje x por c, ángulo a por vértice (pesado)
    r=P-c; aa=a*w; ca,sa=np.cos(aa),np.sin(aa)
    out=P.copy(); out[:,1]=c[1]+ca*r[:,1]-sa*r[:,2]; out[:,2]=c[2]+sa*r[:,1]+ca*r[:,2]; return out
def rot_y(P,c,a,w):
    r=P-c; aa=a*w; ca,sa=np.cos(aa),np.sin(aa)
    out=P.copy(); out[:,0]=c[0]+ca*r[:,0]+sa*r[:,2]; out[:,2]=c[2]-sa*r[:,0]+ca*r[:,2]; return out
y=V0[:,1]; x=V0[:,0]
arm=np.zeros(len(V0),bool); arm[seg['left_arm']+seg['right_arm']]=True
# dedos sueltos de la segmentación (no están en ninguna parte): van con su brazo
_any=np.zeros(len(V0),bool)
for _k,_v in seg.items(): _any[_v]=True
arm|=(~_any)&(np.abs(V0[:,0])>0.15)&(V0[:,1]<1.1)
legw={}; kneew={}; hips={}; knees={}
for s,name in ((1,'left_leg'),(-1,'right_leg')):
    side=(x*s>0)&~arm
    legw[s]=np.where(side,ss((0.93-y)/0.13),0.0)
    lv=V0[seg[name]]; top=lv[lv[:,1]>0.80]
    hips[s]=np.array([top[:,0].mean(),0.93,top[:,2].mean()])
    kn=lv[np.abs(lv[:,1]-0.50)<0.03]; knees[s]=np.array([kn[:,0].mean(),0.50,kn[:,2].mean()])
    kneew[s]=np.where(side,ss((0.53-y)/0.06),0.0)
armw={}; J={}
for s in (1,-1):
    A=FIT['arms'][str(s)]; J[s]=np.array(A['J']); dv=np.array(A['dir']); dv/=np.linalg.norm(dv)
    along=(V0-J[s])@dv
    # brazos colgando: solo el brazo (sin la franja del pecho, que dejaba un quiebre); el peso se reparte unas
    # filas al hombro y la axila para que la piel no se corte
    w=np.where((x*s>0)&arm,ss((along+0.04)/0.12),0.0)
    from scipy.sparse import coo_matrix as _c
    _F=B['F']; _E=np.r_[_F[:,[0,1]],_F[:,[1,2]],_F[:,[2,0]]]; _n=len(V0)
    _A=_c((np.ones(2*len(_E)),(np.r_[_E[:,0],_E[:,1]],np.r_[_E[:,1],_E[:,0]])),shape=(_n,_n)).tocsr(); _A.data[:]=1; _d=np.asarray(_A.sum(1)).ravel()
    near=(x*s>0.10)&(np.linalg.norm(V0-J[s],axis=1)<0.14)
    for _ in range(10): w=np.where(arm&(along>0.06),w,np.where(near|arm,0.5*w+0.5*(_A@w)/_d,0))
    armw[s]=w*(x*s>0)
chest=ss((y-1.0)/0.35)
def pose(t,amp):
    P=V0.copy(); ph=2*np.pi*t
    for s in (1,-1):
        sw=s*np.sin(ph)                    # pierna izquierda (+x) adelante cuando sin>0
        bend=A_KNEE*max(0.0,s*np.cos(ph))**1.5+np.radians(4)
        # rodilla primero (en la pierna aún sin girar), luego toda la pierna desde la cadera
        P=rot_x(P,knees[s],amp*bend,kneew[s])
        P=rot_x(P,hips[s],-amp*A_LEG*sw,legw[s])
        P=rot_x(P,J[s],amp*A_ARM*sw,armw[s])   # brazo al revés de su pierna
    P=rot_y(P,np.array([0,1.0,0]),amp*TWIST*np.sin(ph),chest-0.5*ss((1.0-y)/0.1))
    P[:,1]+=amp*BOB*np.cos(2*ph)
    return P
ramp=np.array([pose(k/N,(k+1)/(RAMP*N)) for k in range(RAMP*N)],np.float32)
loop=np.array([pose(k/N,1.0) for k in range(N)],np.float32)
np.savez(OUTW,ramp=ramp,loop=loop)
print('caminar: rampa',len(ramp),'cuadros, ciclo',len(loop),'cuadros')
