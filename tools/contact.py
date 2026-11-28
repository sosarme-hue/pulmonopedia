import json,sys,os
from PIL import Image,ImageDraw
m=json.load(open('imgdl/_meta.json')); ks=[k for k in m if os.path.exists(f'imgdl/{k}.jpg')]
ks=ks[int(sys.argv[2]):int(sys.argv[3])] if len(sys.argv)>3 else ks
C=6;W=220;H=180
for n in range(0,len(ks),36):
    part=ks[n:n+36]; R=(len(part)+C-1)//C
    sh=Image.new('RGB',(C*W,R*H),'white'); d=ImageDraw.Draw(sh)
    for i,k in enumerate(part):
        im=Image.open(f'imgdl/{k}.jpg'); im.thumbnail((W-6,H-24))
        x,y=(i%C)*W,(i//C)*H; sh.paste(im,(x+3,y+3)); d.text((x+3,y+H-18),k[:34],fill='black')
    sh.save(f'{sys.argv[1]}_{n//36}.png')
print(len(ks))
