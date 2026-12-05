# Avíos del buzo dentro de la malla de la prenda (así caminan con ella y no ocupan los cuadrantes del patrón):
# dos ojales de metal en la jareta de la capucha, el cordón (9 mm) colgando ~28 cm con punteras de metal y, con
# ZIP_CM, la corredera del cierre con su tirador. UV reservada: cordón (0,9975; 0,9975), metal (0,9975; 0,990).
# Uso: accesorios.py <tag>   (modifica <tag>-B.glb; necesita RIB_SEG con la segmentación de la simulación)
import sys, os, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,'../ov'); from glbio import read, accessor, write
tag=sys.argv[1]; G=f'{tag}-B.glb'
gj,binb=read(G); p=gj['meshes'][0]['primitives'][0]
P=accessor(gj,binb,p['attributes']['POSITION']); N=accessor(gj,binb,p['attributes']['NORMAL']); U=accessor(gj,binb,p['attributes']['TEXCOORD_0'])
I=accessor(gj,binb,p['indices']).astype(np.int64).reshape(-1,3)
mp=np.load(f'{tag}-B-map.npz'); w=mp['w']; nO=len(w); To=mp['To']; src=mp['src']
xf=np.load(f'{tag}-xf.npz'); cm=float(xf['k'])/100
lab=np.array([l.strip() for l in open(os.environ['RIB_SEG'])])[src]
Po,No=P[:nO],N[:nO]; hood=np.char.find(lab,'hood')>=0
CORD=(0.9975,0.9975); METAL=(0.9975,0.990)
parts=[]   # (V, F, uv)
def frame(n):
    n=n/np.linalg.norm(n); a=np.array([0,1.,0]) if abs(n[1])<0.9 else np.array([1.,0,0])
    t=np.cross(a,n); t/=np.linalg.norm(t); b=np.cross(n,t); return t,b,n
def tube(path, r, uv, sides=12, caps=True):
    path=np.asarray(path); n=len(path); V=[]; F=[]
    T=np.gradient(path,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    ref=np.array([1.,0,0])
    for i in range(n):
        a=np.cross(T[i],ref);
        if np.linalg.norm(a)<1e-6: a=np.cross(T[i],[0,0,1.])
        a/=np.linalg.norm(a); b=np.cross(T[i],a)
        rr=r[i] if np.ndim(r) else r
        for k in range(sides):
            th=2*np.pi*k/sides; V.append(path[i]+rr*(np.cos(th)*a+np.sin(th)*b))
    for i in range(n-1):
        for k in range(sides):
            a0=i*sides+k; a1=i*sides+(k+1)%sides; b0=a0+sides; b1=a1+sides
            F+=[[a0,b0,b1],[a0,b1,a1]]
    if caps:
        for e,s in ((0,-1),(n-1,1)):
            c=len(V); V.append(path[e]+T[e]*s*(r[e] if np.ndim(r) else r)*0.6)
            for k in range(sides):
                a0=e*sides+k; a1=e*sides+(k+1)%sides
                F.append([c,a1,a0] if s<0 else [c,a0,a1])
    parts.append((np.array(V),np.array(F),uv))
def torus(c, n, R, r, uv, nu=24, nv=8):
    t,b,n=frame(n); V=[]; F=[]
    for i in range(nu):
        u=2*np.pi*i/nu; d=np.cos(u)*t+np.sin(u)*b
        for j in range(nv):
            v=2*np.pi*j/nv; V.append(c+(R+r*np.cos(v))*d+r*np.sin(v)*n)
    for i in range(nu):
        for j in range(nv):
            a=i*nv+j; b_=((i+1)%nu)*nv+j; c_=((i+1)%nu)*nv+(j+1)%nv; d_=i*nv+(j+1)%nv
            F+=[[a,b_,c_],[a,c_,d_]]
    parts.append((np.array(V),np.array(F),uv))
def rbox(c, axes, half, uv, e=0.35, nu=20, nv=12):
    t,b,n=axes; V=[]; F=[]
    sg=lambda x,p: np.sign(x)*np.abs(x)**p
    for i in range(nv+1):
        th=-np.pi/2+np.pi*i/nv
        for j in range(nu):
            ph=-np.pi+2*np.pi*j/nu
            x=half[0]*sg(np.cos(th),e)*sg(np.cos(ph),e); y=half[1]*sg(np.sin(th),e); z=half[2]*sg(np.cos(th),e)*sg(np.sin(ph),e)
            V.append(c+x*t+y*b+z*n)
    for i in range(nv):
        for j in range(nu):
            a=i*nu+j; b_=i*nu+(j+1)%nu; c_=(i+1)*nu+(j+1)%nu; d_=(i+1)*nu+j
            F+=[[a,c_,b_],[a,d_,c_]]
    parts.append((np.array(V),np.array(F),uv))
# superficie de adelante para que el cordón se apoye: z más alto cerca de (x, y)
fr=No[:,2]>0.15; Q=Po[fr]; kd=cKDTree(Q[:,:2])
def zfront(x,y,rad=1.2):
    ii=kd.query_ball_point([x,y],rad*cm)
    return Q[ii,2].max() if ii else None
# borde de la abertura de la capucha (lazo del borde solo con vértices de la capucha)
E=np.r_[To[:,[0,1]],To[:,[1,2]],To[:,[2,0]]]; Ew=np.sort(w[E],1)
u_,c_=np.unique(Ew,axis=0,return_counts=True); bset=set(map(tuple,u_[c_==1]))
bd=[e for e,ew in zip(E,Ew) if tuple(ew) in bset and hood[e[0]] and hood[e[1]]]
bv=np.unique(np.array(bd).ravel()); B=Po[bv]
front=B[:,2]>np.percentile(B[:,2],70)
cf=B[front][np.argmin(B[front][:,1])]                         # punto más bajo de adelante (centro, en el escote)
print('abertura de la capucha: %d puntos, centro abajo %s'%(len(bv),(cf/cm).round(1)))
eyes=[]
for s in (-1,1):
    side=B[(np.sign(B[:,0])==s)&(np.abs(B[:,0])>0.5*cm)]
    d=np.linalg.norm(side-cf,axis=1)
    pb=side[np.argmin(np.abs(d-float(os.environ.get('EYE_FROM','6'))*cm))]   # a 6 cm del centro por el borde
    # 1,5 cm hacia adentro de la capucha desde el borde (centro de la jareta)
    hv=Po[hood]; dd=np.linalg.norm(hv-pb,axis=1); cand=hv[(dd>1.2*cm)&(dd<1.9*cm)]
    db=cKDTree(B).query(cand)[0]; pe=cand[np.argmax(db)]
    ne=No[hood][np.argmin(np.linalg.norm(hv-pe,axis=1))]
    eyes.append((pe,ne))
    torus(pe+ne*0.42*cm, ne, 0.5*cm, 0.13*cm, METAL)
    # cordón: sale del ojal hacia afuera y cuelga por gravedad apoyado en el pecho
    L=float(os.environ.get('CORD_CM','28')); R=0.45*cm
    start=pe+ne*0.55*cm; pts=[pe+ne*0.1*cm, start]
    n_=int(L/0.8); x0=start[0]; zprev=start[2]
    for k in range(1,n_+1):
        t=k/n_; y=start[1]-t*L*cm; x=x0*(1-0.12*t)
        zf=zfront(x,y); z=max(zprev-0.6*cm, (zf+R+0.15*cm) if zf is not None else zprev-0.3*cm)
        pts.append(np.array([x,y,z])); zprev=z
    pts=np.array(pts)
    for _ in range(6): pts[2:-1]=0.25*pts[1:-2]+0.5*pts[2:-1]+0.25*pts[3:]
    # largo real del cordón (la curva sale un poco más larga que la caída): recortar a L
    seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]/cm
    keep=seg<=L; pts=pts[keep]; seg=seg[keep]
    i0=int(np.argmax(seg>seg[-1]-3.0))                          # puntera: los últimos 3 cm
    tube(pts[:i0+1], R, CORD)
    tube(pts[i0:], 0.36*cm, METAL)
print('ojales y cordón: %d piezas'%len(parts))
if os.environ.get('ZIP_CM'):
    from bolsillo import centro_frente
    cfv=Po[centro_frente(To,lab)]; top=cfv[np.argmax(cfv[:,1])]
    yc=top[1]-2.4*cm; zc=zfront(top[0],yc,0.8)
    n=np.array([0,0.12,1.0]); n/=np.linalg.norm(n); t=np.array([1.,0,0]); b=np.cross(n,t)
    c=np.array([top[0],yc,zc+0.4*cm]); rbox(c,(t,b,n),(0.65*cm,1.5*cm,0.32*cm),METAL)
    rt=np.deg2rad(10); n2=np.cos(rt)*n+np.sin(rt)*b; b2=np.cross(n2,t)
    rbox(c-b2*2.6*cm+n2*0.45*cm,(t,b2,n2),(0.45*cm,1.4*cm,0.09*cm),METAL,e=0.4)
    print('corredera y tirador en el centro, %.1f cm bajo el escote'%2.4)
# unir a la malla
Vs=[P]; Ns=[N]; Us=[U]; Is=[I]; base=len(P)
for V,F,uv in parts:
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); vn=np.zeros_like(V)
    for j in range(3): np.add.at(vn,F[:,j],fn)
    vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-12)
    Vs.append(V); Ns.append(vn); Us.append(np.tile(uv,(len(V),1))); Is.append(F+base); base+=len(V)
write(G,[{'name':'camiseta','pos':np.vstack(Vs),'nor':np.vstack(Ns),'uv':np.vstack(Us),'idx':np.vstack(Is),'color':[1,1,1,1]}])
print('avíos: %d vértices nuevos'%(base-len(P)))
