import glob,sys
from PIL import Image,ImageDraw
L=sys.argv[1]; fs=sorted(glob.glob(f'/tmp/nptel/out/{L}/fig-*.png')); W=900
ims=[Image.open(f).convert('L') for f in fs]
sheet=Image.new('L',(W,6000),255); d=ImageDraw.Draw(sheet); x=y=rowh=0
for f,i in zip(fs,ims):
    s=min(1,440/i.width,320/i.height); t=i.resize((max(1,int(i.width*s)),max(1,int(i.height*s))))
    if x+t.width>W: x=0;y+=rowh+20;rowh=0
    sheet.paste(t,(x,y+14)); d.text((x,y),f.split('/')[-1],fill=0); x+=t.width+10; rowh=max(rowh,t.height+14)
sheet.crop((0,0,W,y+rowh+20)).save(f'/tmp/nptel/sheet{L}.png')
