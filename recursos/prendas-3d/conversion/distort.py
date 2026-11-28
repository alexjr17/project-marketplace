import sys, numpy as np
sys.path.insert(0,'.')
from glbio import primitives
p=primitives(sys.argv[1])[0]; P,U,F=p['pos'],p['uv'],p['idx']
t=P[F]; u=U[F]
e1=t[:,1]-t[:,0]; e2=t[:,2]-t[:,0]
n=np.cross(e1,e2); A=np.linalg.norm(n,axis=1)
ok=A>1e-10
x=e1/np.maximum(np.linalg.norm(e1,axis=1,keepdims=True),1e-12)
y=np.cross(n/np.maximum(A[:,None],1e-12),x)
X=np.stack([np.sum(e1*x,1),np.sum(e2*x,1)],1); Y=np.stack([np.zeros(len(F)),np.sum(e2*y,1)],1)
d1=u[:,1]-u[:,0]; d2=u[:,2]-u[:,0]
# J * [X;Y] = [d1 d2] ; local 2D coords: p1=(X0,0) p2=(X1,Y1)
a=np.zeros((len(F),2,2)); a[:,0,0]=X[:,0]; a[:,0,1]=X[:,1]; a[:,1,1]=Y[:,1]
b=np.stack([d1,d2],2)  # (n,2 uvcomp,2 pts)
ok&=np.abs(np.linalg.det(a))>1e-12
J=np.zeros((len(F),2,2)); J[ok]=b[ok]@np.linalg.inv(a[ok])
s=np.linalg.svd(J[ok],compute_uv=False)
aniso=s[:,0]/np.maximum(s[:,1],1e-12); sc=np.sqrt(s[:,0]*s[:,1])
uc=u.mean(1)[ok]; area=A[ok]
spare=(uc[:,0]>0.95)&(uc[:,1]>0.95)
names=['frente','espalda','manga x<0','manga x>0']
q=(uc[:,0]>=0.5).astype(int)+2*(uc[:,1]>=0.5).astype(int)
cen=t.mean(1)[ok]
for k in range(4):
    m=(q==k)&~spare
    med=np.median(sc[m])
    w=area[m]
    bad=aniso[m]>1.3; badsc=np.abs(np.log(sc[m]/med))>np.log(1.25)
    # inclinación: hacia dónde va la vertical 3D (proyectada en el triángulo) en el patrón, contra -v
    up=np.array([0,1.0,0]); nn=(n/np.maximum(A[:,None],1e-12))[ok][m]
    t3=up-nn*(nn@up)[:,None]; tl=np.linalg.norm(t3,axis=1); vert=tl>0.7
    # en coords locales (x,y) del triángulo
    lx=np.sum(t3*x[ok][m],1); ly=np.sum(t3*y[ok][m],1)
    g=np.einsum('mab,mb->ma',J[ok][m],np.c_[lx,ly])
    tilt=np.degrees(np.abs(np.arctan2(g[:,0],-g[:,1])))
    tw=w[vert]; ts=tilt[vert]; o=np.argsort(ts); cw=np.cumsum(tw[o])/tw.sum()
    tp90=ts[o][np.searchsorted(cw,0.9)] if k<2 else float('nan')
    sg=np.arctan2(g[:,0],-g[:,1])[vert]; cc=cen[m][vert]
    key=np.floor(cc[:,0]/0.08).astype(int)*1000+np.floor(cc[:,1]/0.08).astype(int)
    cells=[]
    for kk in np.unique(key):
        mm=key==kk
        if tw[mm].sum()<0.002: continue
        z=(tw[mm]*np.exp(1j*sg[mm])).sum(); cells.append((abs(np.degrees(np.angle(z))),tw[mm].sum(), cc[mm].mean(0)))
    ca=np.array([c_[0] for c_ in cells]); cwt=np.array([c_[1] for c_ in cells]); o=np.argsort(ca); cw=np.cumsum(cwt[o])/cwt.sum()
    print(f'{names[k]:10s} incl celda p50 {ca[o][np.searchsorted(cw,0.5)]:4.1f}° p90 {ca[o][np.searchsorted(cw,0.9)]:4.1f}°', end=' | ')
    if len(sys.argv)>4: [print('   ', np.round(c_[2],2), round(c_[0],1)) for c_ in cells if c_[0]>8]
    print(f'{names[k]:10s} caras {m.sum():6d} anis med {np.median(aniso[m]):.2f} p90 {np.percentile(aniso[m],90):.2f}  area anis>1.3 {w[bad].sum()/w.sum()*100:4.1f}%  escala fuera ±25% {w[badsc].sum()/w.sum()*100:4.1f}%')
    if len(sys.argv)>2:
        # dónde: por altura
        yy=cen[m][:,1]
        for lo in np.arange(yy.min(),yy.max(),0.1):
            mm=(yy>=lo)&(yy<lo+0.1)
            if mm.sum()>20: print(f'    y {lo:.2f} anis {np.median(aniso[m][mm]):.2f} p90 {np.percentile(aniso[m][mm],90):.2f} esc {np.median(sc[m][mm])/med:.2f}')

if len(sys.argv)>3:
    from PIL import Image, ImageDraw
    S=1000; im=Image.new('RGB',(S,S),'white'); dr=ImageDraw.Draw(im)
    uo=u[ok]
    for i in np.argsort(aniso):
        if spare[i]: continue
        v=min((aniso[i]-1)/1.0,1); c=(int(255*v),int(200*(1-v)),int(80*(1-v)))
        dr.polygon([tuple(pt*S) for pt in uo[i]],fill=c)
    im.save(sys.argv[3])
