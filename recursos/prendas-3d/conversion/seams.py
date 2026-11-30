# Mapa de costuras sobre el patrón (gris: 255 = tela lisa; más oscuro = surco o puntada).
# Se dibuja por distancia al borde (líneas parejas aunque el borde del patrón sea dentado):
#  - costuras entre piezas: surco junto al borde
#  - ruedo y puños: dobladillo con doble pespunte (2,0 y 2,6 cm) y el doblez a 3 cm
#  - cuello: tira de rib de 1,8 cm (acanalado) y su pespunte
# Uso: seams.py <tag> <salida.png> [tamaño]
import sys, numpy as np
sys.path.insert(0,'../ov'); from glbio import primitives
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
from collections import Counter
tag,out=sys.argv[1],sys.argv[2]; S=int(sys.argv[3]) if len(sys.argv)>3 else 4096
mp=np.load(f'{tag}-B-map.npz'); To,w=mp['To'],mp['w']
p=primitives(f'{tag}-B.glb')[0]; P,U=p['pos'],p['uv']; nO=len(w); Po,Uo=P[:nO],U[:nO]
e=np.r_[To[:,[0,1]],To[:,[1,2]]]; l3=np.linalg.norm(Po[e[:,0]]-Po[e[:,1]],axis=1); l2=np.linalg.norm(Uo[e[:,0]]-Uo[e[:,1]],axis=1)
cm=float(np.median(l2[l3>1e-6]/l3[l3>1e-6]))*S/100       # px por cm
print('px por cm',round(cm,1))
# piezas (máscara) y bordes por tipo
mask=Image.new('L',(S,S),0); dm=ImageDraw.Draw(mask)
for t in To: dm.polygon([(Uo[i,0]*S,Uo[i,1]*S) for i in t],fill=255)
M=np.array(mask)>0
key=lambda a,b:(min(a,b),max(a,b))
E=np.r_[To[:,[0,1]],To[:,[1,2]],To[:,[2,0]]]
cnt=Counter(key(a,b) for a,b in E); wc=Counter(key(w[a],w[b]) for a,b in E)
ymin,ymax=Po[:,1].min(),Po[:,1].max()
layers={k:Image.new('L',(S,S),0) for k in ('seam','hem','neck')}
draw={k:ImageDraw.Draw(v) for k,v in layers.items()}
for a,b in E:
    if cnt[key(a,b)]!=1: continue
    y=(Po[a,1]+Po[b,1])/2
    k='seam' if wc[key(w[a],w[b])]==2 else ('neck' if (y>ymin+0.75*(ymax-ymin) and Uo[a,1]<0.5) else 'hem')
    draw[k].line([(Uo[a,0]*S,Uo[a,1]*S),(Uo[b,0]*S,Uo[b,1]*S)],fill=255,width=3)
dist={k:ndimage.distance_transform_edt(np.array(v)==0)/cm for k,v in layers.items()}   # cm al borde de cada tipo
# bordes del patrón con dientecitos: la distancia se suaviza para que las líneas corran parejas
dist={k:ndimage.gaussian_filter(d,float(__import__('os').environ.get('SEAM_SOFT','3'))) for k,d in dist.items()}
yy,xx=np.mgrid[0:S,0:S]
import os
K=float(os.environ.get('SEAM_K','1.0'))          # escala de márgenes (oversize ~1.25)
BASE=235.0                                         # tela lisa; más claro = más alto (doble capa)
val=np.full((S,S),BASE)
def ramp(d,a,b):                                   # 1 dentro de [0,a], baja suave hasta 0 en b
    return np.clip((b-d)/max(b-a,1e-6),0,1)**1.5
px=1.0/cm
def band(d,c,hw):   # cobertura 0..1 con borde suave de ~1 px (sin escalones)
    return np.clip((hw+px*0.75-np.abs(d-c))/(1.5*px),0,1)
def put(val,cov,v):  # mezcla hacia el valor v según la cobertura
    return val+(np.minimum(val,v)-val)*cov
# doble capa (el margen de costura doblado por dentro, el dobladillo y la tira): franjas elevadas
raise_=np.zeros((S,S))
SA=float(os.environ.get('SEAM_SA','0.9'))*K; SR=float(os.environ.get('SEAM_RAISE','6'))   # margen de costura (cm) y su realce
raise_=np.maximum(raise_,np.where(M,ramp(dist['seam'],SA,SA+0.5*K),0)*SR)
raise_=np.maximum(raise_,np.where(M,ramp(dist['hem'],3.0*K,3.4*K),0)*float(os.environ.get('HEM_RAISE','6')))
NK=float(os.environ.get('NECK_CM',str(2.2*K)))   # alto de la tira del cuello (cm)
raise_=np.maximum(raise_,np.where(M,ramp(dist['neck'],NK,NK+0.3),0)*float(os.environ.get('NECK_RAISE','5')))
val=np.minimum(255,val+raise_)
# costuras entre piezas: surco junto a la unión y el borde del margen
val=put(val,M*band(dist['seam'],0.2*K,0.12),float(os.environ.get('SEAM_LINE','192')))
if os.environ.get('SEAM_EDGE','1')!='0': val=put(val,M*band(dist['seam'],SA+0.5*K,0.08),226)   # borde del margen
# ruedo y puños: puntadas a lo largo
dash=np.clip((0.15-np.abs(((xx/cm)%0.43)-0.15))/(1.5/cm),0,1)
for c in ([float(x) for x in os.environ['HEM_STITCH'].split(',')] if os.environ.get('HEM_STITCH') else (2.0*K,2.6*K)):   # pespuntes (cm al borde)
    val=put(val,M*band(dist['hem'],c,0.05)*dash,200)
val=put(val,M*band(dist['hem'],3.4*K,0.12),226)
# cuello: acanalado, costura de la tira y pespunte
nk=np.array(layers['neck'])>0
for q in ((xx<S/2)&(yy<S/2),(xx>=S/2)&(yy<S/2)):
    pts=np.argwhere(nk&q)
    if not len(pts): continue
    cy,cx=pts[:,0].mean(),pts[:,1].mean()
    ang=np.arctan2(yy-cy,xx-cx); r=np.hypot(yy-cy,xx-cx)/cm
    sel=q&M&(dist['neck']<NK)
    RP=float(os.environ.get('RIB_P','0.18'))   # paso del canalé (cm)
    RW=float(os.environ.get('RIB_W','0.2'))   # ancho del surco del canalé (fracción del paso)
    rib=np.clip((RP*RW-np.abs(((ang*r)%RP)-RP*RW))/(1.0/cm),0,1)
    val=put(val,sel*rib,float(os.environ.get('RIB_V','236')))
    val=put(val,(q&M)*band(dist['neck'],NK,0.1),190)
    val=put(val,(q&M)*band(dist['neck'],NK+0.8*K,0.05)*np.clip((0.14-np.abs(((ang*r)%0.42)-0.14))/(1.5/cm),0,1),202)
img=Image.fromarray(np.clip(val,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
img.save(out); print('listo',out)
