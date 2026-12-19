import os, subprocess, shutil, textwrap
PINS=[
('bold','Bold Text Generator','BOLD TEXT','26 Unicode styles - copy and paste anywhere','#6d28d9','#db2777'),
('italic','Italic Text Generator','Italic Text','Elegant italic letters for bios and captions','#2563eb','#06b6d4'),
('fancy','Fancy Text Generator','Fancy Text','Script, fraktur and decorative fonts free','#d97706','#dc2626'),
('small-caps','Small Caps Generator','SMALL CAPS','Tiny capital letters, copy and paste','#059669','#2563eb'),
('strikethrough','Strikethrough Text','S t r i k e','Crossed-out text in one tap','#7c3aed','#2563eb'),
('upside-down','Upside Down Text','Flip Text','Turn any text upside down instantly','#db2777','#f59e0b'),
('bubble','Bubble Text Generator','B U B B L E','Circled bubble letters copy and paste','#0891b2','#7c3aed'),
('cursive','Cursive Text Generator','Cursive Text','Beautiful script lettering, free online','#be185d','#7c3aed'),
('typewriter','Typewriter Text','Typewriter','Monospace typewriter font generator','#374151','#111827'),
('zalgo','Zalgo Glitch Text','G L I T C H','Glitchy zalgo text copy and paste','#111827','#dc2626')]
BIN=shutil.which('magick') or shutil.which('convert')
print('imagemagick',BIN)
os.makedirs('_site/pins',exist_ok=True)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
for slug,title,sample,sub,c1,c2 in PINS:
 t='\n'.join(textwrap.wrap(title,15)); s='\n'.join(textwrap.wrap(sub,28))
 cmd=[BIN,'-size','1000x1500','gradient:'+c1+'-'+c2,
 '-fill','rgba(255,255,255,0.12)','-draw','circle 90,150 90,340','-draw','circle 920,300 920,540','-draw','circle 120,1360 120,1620',
 '-fill','none','-stroke','rgba(255,255,255,0.7)','-strokewidth','4','-draw','roundrectangle 60,60 940,1440 48,48',
 '-stroke','none','-fill','#fbbf24','-draw','roundrectangle 320,120 680,200 40,40',
 '-font',FB,'-pointsize','42','-fill','#111827','-gravity','center','-annotate','+0-585','FREE TOOL',
 '-pointsize','86','-fill','white','-annotate','+0-330',t,
 '-fill','rgba(255,255,255,0.96)','-draw','roundrectangle 110,760 890,980 36,36',
 '-font',FB,'-pointsize','70','-fill','#4c1d95','-annotate','+0+120',sample,
 '-font',FR,'-pointsize','44','-fill','white','-annotate','+0+330',s,
 '-fill','#111827','-draw','roundrectangle 220,1170 780,1280 55,55',
 '-font',FB,'-pointsize','46','-fill','#fbbf24','-annotate','+0+475','COPY & PASTE',
 '-font',FR,'-pointsize','31','-fill','white','-annotate','+0+600','huain12.github.io/bold-text-generator',
 '_site/pins/'+slug+'.png']
 subprocess.run(cmd,check=True); print(slug)
