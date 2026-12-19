import os, textwrap
from PIL import Image, ImageDraw, ImageFont
PINS=[
('bold','Bold Text Generator','BOLD TEXT','26 Unicode styles - copy & paste anywhere'),
('italic','Italic Text Generator','Italic Text','Elegant italic letters for bios & captions'),
('fancy','Fancy Text Generator','Fancy Text','Script, fraktur & decorative fonts free'),
('small-caps','Small Caps Generator','SMALL CAPS','Tiny capital letters, copy & paste'),
('strikethrough','Strikethrough Text','S t r i k e','Crossed-out text in one tap'),
('upside-down','Upside Down Text','Flip Text','Turn any text upside down instantly'),
('bubble','Bubble Text Generator','B U B B L E','Circled bubble letters copy & paste'),
('cursive','Cursive Text Generator','Cursive Text','Beautiful script lettering, free online'),
('typewriter','Typewriter Text','Typewriter','Monospace typewriter font generator'),
('zalgo','Zalgo Glitch Text','G L I T C H','Glitchy zalgo text copy & paste')]
COLORS=[((109,40,217),(219,39,119)),((37,99,235),(6,182,212)),((217,119,6),(220,38,38)),((5,150,105),(37,99,235)),((124,58,237),(37,99,235)),((219,39,119),(245,158,11)),((8,145,178),(124,58,237)),((190,24,93),(124,58,237)),((55,65,81),(17,24,39)),((17,24,39),(220,38,38))]
def font(sz,bold=True):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf'
 return ImageFont.truetype(p,sz)
def center(d,y,text,f,fill):
 w=d.textlength(text,font=f);d.text(((1000-w)/2,y),text,font=f,fill=fill);return y+f.size+18
os.makedirs('_site/pins',exist_ok=True)
for i,(slug,title,sample,sub) in enumerate(PINS):
 a,b=COLORS[i];img=Image.new('RGB',(1000,1500),a);px=img.load()
 for y in range(1500):
  for x in range(0,1000,4):
   t=(x/1000+y/1500)/2;c=tuple(int(a[j]+(b[j]-a[j])*t) for j in range(3))
   for dx in range(4): px[x+dx,y]=c
   d=ImageDraw.Draw(img,'RGBA')
   for (x,y,r) in [(80,120,190),(920,260,240),(120,1330,260),(900,1280,180)]: d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,28))
   d.rounded_rectangle([70,70,930,1430],radius=48,outline=(255,255,255,180),width=4)
   d.rounded_rectangle([330,130,670,205],radius=38,fill=(251,191,36,255))
   center(d,145,'FREE TOOL',font(42),(17,24,39))
   y=300
   for line in textwrap.wrap(title,16): y=center(d,y,line,font(88),(255,255,255))
   d.rounded_rectangle([110,y+30,890,y+300],radius=36,fill=(255,255,255,245))
   center(d,y+110,sample,font(72),(76,29,149))
   y=y+390
   for line in textwrap.wrap(sub,30): y=center(d,y,line,font(46,False),(255,255,255))
   d.rounded_rectangle([220,1180,780,1290],radius=55,fill=(17,24,39,255))
   center(d,1212,'COPY & PASTE',font(48),(251,191,36))
   center(d,1340,'huain12.github.io/bold-text-generator',font(32,False),(255,255,255))
   img.save('_site/pins/'+slug+'.png')
   print(slug,img.size)
