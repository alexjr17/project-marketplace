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
    armw[s]=np.where((x*s>0)&(arm|(y>1.30)),ss((along+0.04)/0.12),0.0)*(x*s>0.08)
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
# vista: 8 poses del ciclo en fila para revisar
import sys as _s; _s.path.insert(0,'../ov'); from glbio import write
prims=[]
for i,k in enumerate(range(0,N,N//8)):
    P=loop[k].copy(); P[:,0]+=i*0.9
    n=np.zeros_like(P); F=B['F']; fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    for j in range(3): np.add.at(n,F[:,j],fn)
    n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    prims.append({'name':'maniqui','pos':P,'nor':n,'uv':np.zeros((len(P),2)),'idx':F,'color':[1,1,1,1]})
write('walk-poses.glb',prims)
