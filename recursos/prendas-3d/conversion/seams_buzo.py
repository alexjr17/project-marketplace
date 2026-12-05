# Mapa de costuras sobre el patrón (gris: 255 = tela lisa; más oscuro = surco o puntada).
# Se dibuja por distancia al borde (líneas parejas aunque el borde del patrón sea dentado):
#  - costuras entre piezas: surco junto al borde
#  - ruedo y puños: dobladillo con doble pespunte (2,0 y 2,6 cm) y el doblez a 3 cm
#  - cuello: tira de rib de 1,8 cm (acanalado) y su pespunte
# Buzo (seams_buzo.py): además, puños y pretina acanalados (canalé vertical, doble capa, costura de unión,
# sin dobladillo) según las etiquetas de la simulación (RIB_SEG=<..._sim_segmentation.txt>), y el bolsillo
# canguro dibujado sobre el frente (POCKET="ancho_abajo,ancho_arriba,alto,alto_lado" en cm): contorno,
# pespuntes y leve realce de la doble capa.
# Uso: seams_buzo.py <tag> <salida.png> [tamaño]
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
# ---- Buzo: puños y pretina acanalados ----
if os.environ.get('RIB_SEG'):
    lab=[l.strip() for l in open(os.environ['RIB_SEG'])]
    src=mp['src']; isrib=np.array([('cuff' in lab[j]) or ('wb_' in lab[j]) for j in src])
    rm=Image.new('L',(S,S),0); dr=ImageDraw.Draw(rm)
    for t in To:
        if isrib[t].sum()>=2: dr.polygon([(Uo[i,0]*S,Uo[i,1]*S) for i in t],fill=255)
    R=(np.array(rm)>0).astype(float)
    R=(ndimage.gaussian_filter(R,0.9*cm)>0.5)&M                  # unión pareja (sin el serrucho de los triángulos)
    body=M&~R
    dB=ndimage.distance_transform_edt(~body)/cm                    # dentro del canalé: cm a la unión
    dR=ndimage.distance_transform_edt(~R)/cm                       # dentro del cuerpo: cm a la unión
    # sin dobladillo en el canalé: deshacer pespuntes y doblez dibujados por 'hem' dentro de él
    val=np.where(R,BASE,val)
    RP=float(os.environ.get('RIBC_P','0.32')); RV=float(os.environ.get('RIBC_V','12'))
    ph=(xx/cm)%RP/RP
    wale=0.5-0.5*np.cos(2*np.pi*ph)                                   # 1 en la cresta de cada cordón
    val=np.where(R,np.minimum(255,BASE+float(os.environ.get('RIBC_RAISE','8'))+RV*(wale-0.5)),val)
    # costura de unión (canalé con el cuerpo): surco y la orilla del margen
    val=put(val,(R*np.clip(1-dB/0.18,0,1)+body*np.clip(1-dR/0.18,0,1))*M,188)
    val=put(val,body*band(dR,0.6,0.06),214)
    print('canalé: %.0f%% de la imagen'%(100*R.mean()))
# ---- Buzo: bolsillo canguro dibujado en el frente ----
if os.environ.get('POCKET'):
    wb_,wt_,h_,hs_=[float(x) for x in os.environ['POCKET'].split(',')]
    fr=(Uo[:,0]<0.5)&(Uo[:,1]<0.5)
    from bolsillo import centro_frente
    cfu=np.median(Uo[centro_frente(To,np.array([l.strip() for l in open(os.environ['RIB_SEG'])])[mp['src']]),0]) if os.environ.get('RIB_SEG') else np.median(Uo[fr&(np.abs(Po[:,0])<0.004*np.ptp(Po[:,1])),0])
    if os.environ.get('RIB_SEG'):
        cv=np.argwhere(R[:S//2,:S//2]); near=np.abs(cv[:,1]-cfu*S)<3*cm
        vbot=cv[near,0].min()/S                                        # unión de la pretina en el centro
    else: vbot=Uo[fr,1].max()
    def P2(x,y): return (cfu*S+x*cm, vbot*S-y*cm)
    sys.path.insert(0,'.'); from bolsillo import contorno
    poly=[tuple(p_) for p_ in contorno(wb_,wt_,h_,hs_)]
    pm=Image.new('L',(S,S),0); ImageDraw.Draw(pm).polygon([P2(x,y) for x,y in poly],fill=255)
    PK=np.array(pm)>0
    if os.environ.get('ZIP_CM'):   # con cierre: dos bolsillos, uno a cada lado de la cremallera
        PK=PK&(np.abs((xx-cfu*S)/cm)>float(os.environ['ZIP_CM'])/2+0.9)
    dIn=ndimage.gaussian_filter(ndimage.distance_transform_edt(PK)/cm,1.5)   # cm al contorno, adentro
    dOut=ndimage.gaussian_filter(ndimage.distance_transform_edt(~PK)/cm,1.5)
    # cuál parte del contorno es boca (curva) y cuál es arriba/costado: por la posición
    X=(xx-cfu*S)/cm; Y=(vbot*S-yy)/cm
    isMouth=(np.abs(X)>wt_/2-0.3)&(Y>hs_-0.3)
    raise_p=np.clip(dIn/0.35,0,1)*float(os.environ.get('POCKET_RAISE','7'))
    val=np.where(PK&M,np.minimum(255,val+raise_p),val)
    val=put(val,M*(~PK)*np.clip(1-dOut/0.3,0,1),172)             # sombra del canto sobre el frente
    _q=np.where(X<0,xx/cm-yy/cm,xx/cm+yy/cm)          # puntadas cruzadas a la boca en los dos lados
    dash=np.clip((0.15-np.abs((_q%0.43)-0.15))/(1.5/cm),0,1)
    val=put(val,M*PK*band(dIn,0.6,0.05)*dash*(~isMouth),200)          # pespunte a 0,6 cm (arriba y costados)
    for c in (1.4,2.0):
        val=put(val,M*PK*band(dIn,c,0.05)*dash*isMouth,200)           # bocas con dobladillo y doble pespunte
    print('bolsillo canguro: abajo %.0f, arriba %.0f, alto %.0f cm, centro u=%.3f, unión v=%.3f'%(wb_,wt_,h_,cfu,vbot))
# ---- Buzo con cierre: cinta, dientes y pespunte a lo largo del centro del frente ----
if os.environ.get('ZIP_CM'):
    ZW=float(os.environ['ZIP_CM'])
    from bolsillo import centro_frente
    labz=np.array([l.strip() for l in open(os.environ['RIB_SEG'])])[mp['src']]
    fr=(Uo[:,0]<0.5)&(Uo[:,1]<0.5); c0=centro_frente(To,labz)
    cf=np.polyfit(Uo[c0,1],Uo[c0,0],2)                     # centro del frente u(v), sigue la caída
    ucf=np.polyval(cf,yy/S)*S
    Xz=(xx-ucf)/cm                                           # cm al centro, sobre el patrón
    vmin,vmax=Uo[c0,1].min()*S,Uo[fr,1].max()*S              # del escote al ruedo (pasa por la pretina)
    zone=M&(yy>=vmin-2)&(yy<=vmax+2)&(xx<S/2)&(yy<S/2)
    ax=np.abs(Xz)
    teeth=(ax<0.32)
    per=0.32; tp=((yy/cm)%per)/per                          # un diente cada 3,2 mm, alternados a cada lado
    alt=np.where(Xz<0,tp,(tp+0.5)%1)
    tooth=np.clip((0.42-np.abs(alt-0.5))/0.08,0,1)
    val=np.where(zone&teeth,250-115*(1-tooth),val)      # dientes en relieve y su sombra
    val=put(val,zone*band(Xz,0.0,0.035),118)                 # línea donde engranan
    tape=(ax>=0.32)&(ax<ZW/2)
    val=np.where(zone&tape,206-6*(0.5+0.5*np.sin(yy/cm*2*np.pi/0.08)),val)   # cinta tejida
    val=put(val,zone*band(ax,ZW/2,0.07),160)                # orilla de la cinta contra la felpa
    dz=np.clip((0.15-np.abs(((yy/cm)%0.4)-0.15))/(1.5/cm),0,1)
    for c in (ZW/2+0.25,ZW/2+0.9):
        val=put(val,zone*band(ax,c,0.05)*dz,185)            # pespunte doble a cada lado
    print('cierre: %.1f cm de ancho, de v=%.3f a %.3f'%(ZW,vmin/S,vmax/S))
img=Image.fromarray(np.clip(val,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
img.save(out); print('listo',out)
