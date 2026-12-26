import sys, glob, os
from PIL import Image
S='C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/v/'
files=sys.argv[2:]; name=sys.argv[1]
th=700
ims=[]
for f in files:
    im=Image.open(f); im.thumbnail((10000,th)); ims.append(im)
W=sum(i.width for i in ims)+10*len(ims)
sheet=Image.new('RGB',(W,th),'white'); x=0
for i in ims: sheet.paste(i,(x,0)); x+=i.width+10
sheet.save(S+name+'.jpg', quality=88)
