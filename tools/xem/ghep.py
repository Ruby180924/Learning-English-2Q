import sys,json,glob
from PIL import Image,ImageDraw,ImageFont
D,R,C=sys.argv[1],sys.argv[2],int(sys.argv[3]); J=json.load(open(D+'/ten.json')); F=sorted(glob.glob(D+'/*.jpg')); I=[Image.open(f) for f in F]; w,h=I[0].size; n=len(I); r=-(-n//C); S=Image.new('RGB',(C*w,r*h)); d=ImageDraw.Draw(S)
f=ImageFont.load_default(size=22)
for i,(im,(t,s)) in enumerate(zip(I,J)): x,y=i%C*w,i//C*h; S.paste(im,(x,y)); d.rectangle((x,y,x+150,y+26),fill=(0,0,0)); d.text((x+4,y+1),f'{t} {s:.1f}',fill=(255,255,0),font=f)
S.save(R,quality=88)
