#!/bin/sh
# Copia las imágenes descargadas (imgdl/) a assets/img, escribe src/imagenes.json y la imagen OG
cd /home/user/cardio/site
mkdir -p assets/img
python3 - <<'PY'
import json,shutil,os
m=json.load(open('imgdl/_meta.json'))
out={}
for k,v in m.items():
    if os.path.exists(f'imgdl/{k}.jpg'):
        shutil.copy(f'imgdl/{k}.jpg', f'assets/img/{k}.jpg'); out[k]={x:v[x] for x in ('file','artist','license','license_url','page','w','h','source') if x in v}
json.dump(out,open('src/imagenes.json','w'),ensure_ascii=False,indent=1,sort_keys=True)
print(len(out),'imgs')
from PIL import Image
im=Image.open('imgdl/portada-einthoven.jpg').convert('RGB'); W,H=1200,630
bg=Image.new('RGB',(W,H),'#0f2c3c'); r=H/im.height; im=im.resize((round(im.width*r),H),Image.LANCZOS); bg.paste(im,(W-im.width-60,0))
from PIL import ImageDraw, ImageFont
d=ImageDraw.Draw(bg)
try:
    f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',72); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',32)
except Exception:
    f1=f2=ImageFont.load_default()
d.text((60,210),'Cardiolopedia',font=f1,fill='#ffffff'); d.text((62,310),'Comprender el corazón.',font=f2,fill='#9ed9e7'); d.text((62,355),'Conocer la vida.',font=f2,fill='#f0b3c4')
bg.save('assets/og-cardiolopedia.jpg',quality=85)
PY
