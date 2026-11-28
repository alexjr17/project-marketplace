# Escribe lo que hay (maniquí + prenda) en vivo.glb para que Blender lo muestre.
import sys, numpy as np
sys.path.insert(0,'C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/ov')
from glbio import write
VIVO='C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl/vivo.glb'
def normals(P,F):
    n=np.zeros_like(P); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    for j in range(3): np.add.at(n,F[:,j],fn)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def show(body=None, cloth=None):
    prims=[]
    if body is not None:
        V,F=body; prims.append({'name':'maniqui','pos':V,'nor':normals(V,F),'uv':np.zeros((len(V),2)),'idx':F,'color':[0.5,0.5,0.5,1]})
    if cloth is not None:
        V,F,U=cloth; prims.append({'name':'camiseta','pos':V,'nor':normals(V,F),'uv':U,'idx':F,'color':[1,1,1,1]})
    write(VIVO,prims)
if __name__=='__main__':
    b=np.load(sys.argv[1]); show((b['V'],b['F']))
