# Relieve de jersey de algodón (cara de afuera): mallas en V en columnas, hilo con torsión, mechas (slub) y
# vellosidad. Repetible: 4 x 4 cm (44 columnas x 56 pasadas = 11 x 14 por cm). Uso: knitmap.py salida.png [px]
import sys, numpy as np
from PIL import Image
from scipy import ndimage
N=int(sys.argv[2]) if len(sys.argv)>2 else 1024
C,R=44,56
rng=np.random.default_rng(7)
y,x=np.mgrid[0:N,0:N]/N
u=x*C; v=y*R
fu=u-np.floor(u)-0.5           # -0.5..0.5 dentro de la columna
fv=v-np.floor(v)
# cada malla: dos piernas inclinadas (V) -> cada media columna es un hilo inclinado ~ ±25°
side=np.sign(fu); side[side==0]=1
leg=np.abs(fu)-0.25            # centro de cada pierna a ±0.25 de la columna
leg=leg - side*0.0 + (fv-0.5)*0.22*(-1)   # inclinación de la pierna dentro de la pasada
d=np.abs(np.abs(fu)-0.25-(fv-0.5)*0.12)/0.23
h=np.clip(1-d**2,0,1)**0.8     # sección redonda del hilo
# el hilo pasa por detrás arriba/abajo de cada malla (hundimiento entre pasadas)
h*=0.65+0.35*np.sin(np.pi*fv)**0.7
# surco entre columnas
h*=0.85+0.15*np.clip(np.abs(fu)/0.5*2,0,1)
# torsión del hilo: rayitas finas a lo largo de cada pierna
h+=0.06*np.sin((fv*6+side*fu*3)*2*np.pi)*h
# mechas (slub): engrosamientos a lo largo de las columnas, repetibles
def tile_noise(sx,sy,amp,seed):
    r=np.random.default_rng(seed); g=r.standard_normal((sy,sx))
    big=np.tile(g,(3,3)); z=ndimage.zoom(big,(N*3/(3*sy),N*3/(3*sx)),order=3)[N:2*N,N:2*N]
    return z/np.abs(z).max()*amp
col=np.floor(u).astype(int)%C
slub=tile_noise(C,8,1.0,1)      # por columna, cambia cada ~0.5 cm a lo largo
h*=1+0.18*slub
# vellosidad: ruido fino
fz=ndimage.gaussian_filter(rng.standard_normal((N,N)),1.2,mode='wrap'); fz/=np.abs(fz).max()
h+=0.05*fz
h=(h-h.min())/(h.max()-h.min())
Image.fromarray((h*255).astype(np.uint8)).save(sys.argv[1]); print('listo',sys.argv[1],h.mean())
