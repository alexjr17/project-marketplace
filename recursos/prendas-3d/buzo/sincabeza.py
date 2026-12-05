# Cuerpo con la cabeza encogida dentro del cuello (misma malla): la capucha cae hacia atrás sin apoyarse en la
# cabeza; durante la bajada de brazos (VEXA_BODY_END con cabeza completa) la cabeza vuelve a crecer.
import sys, numpy as np, igl
src,dst=sys.argv[1],sys.argv[2]; S=float(sys.argv[3]) if len(sys.argv)>3 else 0.18
lines=open(src).read().splitlines(); v,f=igl.read_triangle_mesh(src)
sc=100 if v[:,1].max()>10 else 1
y0=1.50*sc; y1=1.56*sc
neck=(v[:,1]>y0-0.02*sc)&(v[:,1]<y0)&(np.abs(v[:,0])<0.1*sc)
c=v[neck].mean(0); c[1]=y0
t=np.clip((v[:,1]-y0)/(y1-y0),0,1); t=t*t*(3-2*t); k=1-(1-S)*t
hd=(v[:,1]>y0)&(np.abs(v[:,0])<0.16*sc)
w=v.copy(); w[hd]=c+(v[hd]-c)*k[hd,None]
out=[];i=0
for l in lines:
    if l.startswith('v '):
        out.append('v %.6f %.6f %.6f'%tuple(w[i])); i+=1
    else: out.append(l)
open(dst,'w').write('\n'.join(out)+'\n'); print('cabeza: %d vértices, centro %s, alto nuevo %.3f'%(hd.sum(),c.round(3),w[:,1].max()))
