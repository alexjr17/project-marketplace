# Cuadros del paso (de la tienda) + el cuerpo en la misma pose -> obj para revisar en Blender
import sys, numpy as np, igl
sys.path.insert(0,'../ov'); from glbio import primitives
tag,binp,walkbody,frames=sys.argv[1],sys.argv[2],sys.argv[3],[int(x) for x in sys.argv[4].split(',')]
p=primitives(f'{tag}-B.glb')[0]; Fg=p['idx'].reshape(-1,3); n=len(p['pos'])
X=np.fromfile(binp,np.float32).reshape(-1,n,3); xf=np.load(f'{tag}-xf.npz')
W=np.load(walkbody)['loop']; _,Fb=igl.read_triangle_mesh('D:/herramientas/gc-bodies-v25/mm_b16.obj')
for f in frames:
    G=(X[f]-[0,float(xf['y0']),0])/float(xf['k'])+xf['off']
    igl.write_triangle_mesh(f'cap/wk-{tag}-{f}.obj',G.astype(float),Fg)
    igl.write_triangle_mesh(f'cap/wkb-{tag}-{f}.obj',W[(2*f)%len(W)].astype(float),Fb)
print(len(X),'cuadros')
