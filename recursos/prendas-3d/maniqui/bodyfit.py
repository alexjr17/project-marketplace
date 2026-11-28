# Medidas del maniquí por rebanadas: contornos cerrados (torso, brazos) a cada altura.
import numpy as np, json, sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
d=np.load(sys.argv[1]); V=d['V']; F=d['F']; out=sys.argv[2]
Ed=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]; Es=np.sort(Ed,1)
Eu,inv=np.unique(Es,axis=0,return_inverse=True); FE=inv.reshape(3,-1).T   # aristas de cada cara
def loops(y):
    a,b=V[Eu[:,0]],V[Eu[:,1]]; cr=(a[:,1]-y)*(b[:,1]-y)<0
    t=np.where(cr,(y-a[:,1])/np.where(cr,b[:,1]-a[:,1],1),0); P=a+(b-a)*t[:,None]
    ids=np.nonzero(cr)[0]; loc=-np.ones(len(Eu),int); loc[ids]=np.arange(len(ids))
    fc=cr[FE]; m=fc.sum(1)==2
    pr=np.array([FE[i][fc[i]] for i in np.nonzero(m)[0]])
    if not len(pr): return []
    G=coo_matrix((np.ones(len(pr)),(loc[pr[:,0]],loc[pr[:,1]])),shape=(len(ids),len(ids)))
    n,l=connected_components(G,directed=False)
    return [P[ids[l==k]] for k in range(n) if (l==k).sum()>=6]
tor=[]; armpts={-1:[],1:[]}
for y in np.arange(0.70,1.66,0.01):
    L=loops(y)
    if not L: continue
    cen=[abs(p[:,0].mean()) for p in L]; k=int(np.argmin(cen)); t=L[k]
    tor.append([round(float(y),3),round(float((t[:,0].max()-t[:,0].min())/2),4),round(float((t[:,2].max()-t[:,2].min())/2),4),round(float((t[:,2].max()+t[:,2].min())/2),4)])
    for j,p in enumerate(L):
        if j!=k and 0.9<y<1.38 and abs(p[:,0].mean())>0.1: armpts[int(np.sign(p[:,0].mean()))].append(np.r_[p.mean(0),np.sqrt(np.prod(p.max(0)-p.min(0))[[0]]) if False else 0])
tor=np.array(tor)
arms={}
for s in (-1,1):
    C=np.array([c[:3] for c in armpts[s]])
    mu=C.mean(0); _,_,vt=np.linalg.svd(C-mu,full_matrices=False); ax=vt[0]
    if ax[1]>0: ax=-ax
    t=(1.40-mu[1])/ax[1]; J=mu+ax*t
    arms[s]={'J':J.round(4).tolist(),'dir':ax.round(4).tolist(),'angle':round(float(np.degrees(np.arccos(-ax[1]))),1),'n':len(C)}
neck=tor[(tor[:,0]>1.42)&(tor[:,1]<0.075)]
hps=float(neck[0,0]) if len(neck) else 1.50
json.dump({'torso':tor.tolist(),'arms':{str(k):v for k,v in arms.items()},'hps':hps},open(out,'w'))
print('brazos',arms); print('base del cuello',hps)
for r in tor[::6]: print(r)
