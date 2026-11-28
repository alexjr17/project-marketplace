import sys,numpy as np
sys.path.insert(0,'../ov')
from glbio import primitives
from PIL import Image, ImageDraw
p=primitives(sys.argv[1])[0]; U=p['uv']; F=p['idx']; P=p['pos']
S=1000; im=Image.new('RGB',(S,S),'white'); d=ImageDraw.Draw(im)
uc=U[F].mean(1); spare=(uc[:,0]>0.95)&(uc[:,1]>0.95)
y=P[F].mean(1)[:,1]; y=(y-y.min())/(y.max()-y.min())
for i in np.nonzero(~spare)[0]:
    c=(int(255*y[i]),80,int(255*(1-y[i])))
    d.polygon([tuple(t*S) for t in U[F[i]]],fill=c)
d.line([(500,0),(500,1000)],fill='black'); d.line([(0,500),(1000,500)],fill='black')
im.save(sys.argv[2])
