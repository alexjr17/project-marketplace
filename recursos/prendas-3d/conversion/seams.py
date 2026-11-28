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
yy,xx=np.mgrid[0:S,0:S]
val=np.full((S,S),255.0)
def band(d,c,hw): return np.abs(d-c)<hw
# costuras entre piezas: surco y su borde
val=np.where(M&band(dist['seam'],0.2,0.12),np.minimum(val,145),val)
val=np.where(M&band(dist['seam'],0.6,0.08),np.minimum(val,200),val)
# ruedo y puños: puntadas a lo largo (las piezas van derechas en el patrón: el borde es casi horizontal)
dash=((xx/cm)%0.43)<0.30
for c in (2.0,2.6):
    val=np.where(M&band(dist['hem'],c,0.05)&dash,np.minimum(val,160),val)
val=np.where(M&band(dist['hem'],3.0,0.17),np.minimum(val,232),val)
# cuello: acanalado (rayas perpendiculares al borde, por ángulo alrededor del escote), costura de la tira y pespunte
nk=np.array(layers['neck'])>0
for q in ((xx<S/2)&(yy<S/2),(xx>=S/2)&(yy<S/2)):
    pts=np.argwhere(nk&q)
    if not len(pts): continue
    cy,cx=pts[:,0].mean(),pts[:,1].mean()-0
    ang=np.arctan2(yy-cy,xx-cx); r=np.hypot(yy-cy,xx-cx)/cm
    sel=q&M&(dist['neck']<2.2)
    rib=((ang*r)%0.18)<0.07
    val=np.where(sel&rib,np.minimum(val,228),val)
    val=np.where(q&M&band(dist['neck'],2.2,0.1),np.minimum(val,140),val)
    val=np.where(q&M&band(dist['neck'],3.0,0.05)&(((ang*r)%0.42)<0.28),np.minimum(val,165),val)
img=Image.fromarray(val.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
img.save(out); print('listo',out)
