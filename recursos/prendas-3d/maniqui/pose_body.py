# Abre los brazos del maniquí hasta el ángulo pedido (giro desde el hombro, con transición suave en el deltoides).
import numpy as np, json, sys
d=np.load(sys.argv[1]); FIT=json.load(open(sys.argv[2])); target=float(sys.argv[3]); OUT=sys.argv[4]
V=d['V'].copy(); F=d['F']
T=np.array(FIT['torso']); T=T[T[:,0]>=0.88]
half=lambda y: np.interp(np.clip(y,T[0,0],1.30),T[:,0],T[:,1])
for s in (-1,1):
    A=FIT['arms'][str(s)]; J=np.array(A['J']); dv=np.array(A['dir']); dv/=np.linalg.norm(dv)
    ang=np.radians(target-A['angle'])
    rel=V-J; along=rel@dv; radial=np.linalg.norm(rel-np.outer(along,dv),axis=1)
    arm=(V[:,0]*s>0)&(radial<0.11)&(along>-0.04)&((V[:,1]>1.30)|(np.abs(V[:,0])>half(V[:,1])+0.004))
    w=np.clip((along+0.04)/0.12,0,1); w=w*w*(3-2*w); w[~arm]=0
    # giro alrededor del eje z que pasa por el hombro (abre hacia afuera)
    a=s*ang*w; c,sn=np.cos(a),np.sin(a); x,y=rel[:,0],rel[:,1]
    V[:,0]=J[0]+c*x-sn*y; V[:,1]=J[1]+sn*x+c*y
    print('brazo',s,'vértices',int(arm.sum()),'giro',round(target-A['angle'],1),'°')
np.savez(OUT,V=V,F=F)
