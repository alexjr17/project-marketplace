# Bolsillo canguro del buzo: contorno en cm sobre el frente (x desde el centro, y hacia arriba desde la unión de
# la pretina). Lo usan seams_buzo.py (dibujo) y finalize.py (leve realce de la doble capa).
import numpy as np
def contorno(wb, wt, h, hs, n=24):
    side=[(wb/2,0),(wb/2,hs)]
    mouth=[(wb/2-(wb/2-wt/2)*(0.5*t+0.5*np.sin(t*np.pi/2)), hs+(h-hs)*(0.5*t+0.5*(1-np.cos(t*np.pi/2)))) for t in np.linspace(0,1,n)]
    right=side+mouth[1:]
    return np.array([(-x,y) for x,y in right[::-1]]+right)
def dentro(X, Y, poly):
    """X,Y en cm -> (adentro, distancia al contorno en cm)."""
    ins=np.zeros(X.shape,bool); d=np.full(X.shape,1e9)
    n=len(poly)
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        c=((y1>Y)!=(y2>Y))&(X<(x2-x1)*(Y-y1)/((y2-y1) if y2!=y1 else 1e-12)+x1)
        ins^=c
        dx,dy=x2-x1,y2-y1; L=dx*dx+dy*dy or 1e-12
        t=np.clip(((X-x1)*dx+(Y-y1)*dy)/L,0,1)
        d=np.minimum(d,np.hypot(X-(x1+t*dx),Y-(y1+t*dy)))
    return ins,d
def centro_frente(To, labs):
    """Vértices de la costura del centro del frente: los de costura (stitch_*) vecinos de left_ftorso y de right_ftorso."""
    E=np.r_[To[:,[0,1]],To[:,[1,2]],To[:,[2,0]]]; E=np.r_[E,E[:,::-1]]
    L=np.char.find(labs,'left_ftorso')>=0; R=np.char.find(labs,'right_ftorso')>=0; St=np.char.find(labs,'stitch')>=0
    n=len(labs); nl=np.zeros(n,bool); nr=np.zeros(n,bool)
    nl[E[L[E[:,1]],0]]=True; nr[E[R[E[:,1]],0]]=True
    return np.nonzero(St&nl&nr)[0]
