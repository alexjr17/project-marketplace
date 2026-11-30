# Modelo instalado (.glb) -> obj en las coordenadas de la simulación (para compararlo con el crudo)
import sys,numpy as np; sys.path.insert(0,'../ov'); from glbio import primitives
t,out=sys.argv[1],sys.argv[2]; x=np.load(f'{t}-xf.npz'); p=primitives(f'{t}-B.glb')[0]
P=(p['pos']-[0,float(x['y0']),0])/float(x['k'])+x['off']; F=p['idx'].reshape(-1,3)
with open(out,'w') as f:
    f.writelines('v %f %f %f\n'%tuple(v) for v in P); f.writelines('f %d %d %d\n'%tuple(t+1) for t in F)
