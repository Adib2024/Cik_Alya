# Buat thumbnail 1080x1920: frame video + tajuk 2 baris.
# usage: python3 scripts/thumb.py video.mp4 out.jpg "baris1" "baris2 (sorotan kuning)" [saat]
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
vid,out,l1,l2=sys.argv[1:5]; sec=sys.argv[5] if len(sys.argv)>5 else "1"
subprocess.run(["ffmpeg","-v","error","-y","-ss",sec,"-i",vid,"-frames:v","1",out+".frame.png"],check=True)
im=Image.open(out+".frame.png").convert("RGB").resize((1080,1920))
d=ImageDraw.Draw(im,"RGBA")
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def fit(t,maxw,size):
    while size>40:
        f=ImageFont.truetype(F,size)
        if d.textlength(t,font=f)<=maxw: return f
        size-=4
    return ImageFont.truetype(F,size)
f1=fit(l1,920,110); f2=fit(l2,920,110)
y=1180
for t,f,bg,fg in [(l1,f1,(255,250,235,240),(25,25,25)),(l2,f2,(245,200,40,245),(25,25,25))]:
    w=d.textlength(t,font=f); h=f.size+40
    x=(1080-w)/2
    d.rounded_rectangle([x-36,y,x+w+36,y+h],radius=22,fill=bg)
    d.text((x,y+14),t,font=f,fill=fg)
    y+=h+24
im.save(out,quality=92)
