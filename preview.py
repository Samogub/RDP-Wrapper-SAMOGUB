# Bot-style preview banner (nocturne theme, same palette/fonts as the app). Pillow only.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD = r'D:\04_Software\Portalbe\RDPwrap\RDPwrap_share\RDPWrap\files\fonts'
def f(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
grotesk = lambda s: f('SpaceGrotesk-Bold.ttf', s)
inter   = lambda s: f('Inter-Regular.ttf', s)
interB  = lambda s: f('Inter-Bold.ttf', s)
mono    = lambda s: f('JetBrainsMono-Regular.ttf', s)

def hx(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
BG=hx('070908'); SIDE=hx('0A0C0B'); CARD=hx('111413'); FIELD=hx('181C1A'); LINE=hx('262B29')
TEXT=hx('E8DCEC'); DIM=hx('9D8AA6'); ACC=hx('B0449A'); ACC2=hx('64205A'); PINK=hx('E0C4EA')
GLOW=hx('3B1A40'); OK=hx('4CD98A'); WARN=hx('E8B04A')

W,H=1280,640
img=Image.new('RGB',(W,H),BG)
d=ImageDraw.Draw(img)

# top glow like the app header
glow=Image.new('RGB',(W,H),BG); gd=ImageDraw.Draw(glow)
gd.ellipse([W-760,-360,W+200,320], fill=GLOW)
glow=glow.filter(ImageFilter.GaussianBlur(160))
img=Image.blend(img,glow,0.55); d=ImageDraw.Draw(img)

def rr(xy,r,**kw): d.rounded_rectangle(xy,radius=r,**kw)

# frame
rr([6,6,W-7,H-7],22,outline=LINE,width=2)

# logo tile (accent gradient square)
lt=Image.new('RGB',(84,84),ACC); ld=ImageDraw.Draw(lt)
for y in range(84):
    t=y/84; c=tuple(int(ACC[i]+(ACC2[i]-ACC[i])*t) for i in range(3)); ld.line([(0,y),(84,y)],fill=c)
mask=Image.new('L',(84,84),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,83,83],22,fill=255)
img.paste(lt,(70,64),mask); d=ImageDraw.Draw(img)
# monitor icon drawn by hand (white)
d.rounded_rectangle([70+24,64+24,70+60,64+49],5,outline=(255,255,255),width=4)
d.line([70+42,64+49,70+42,64+58],fill=(255,255,255),width=4)
d.line([70+32,64+60,70+52,64+60],fill=(255,255,255),width=4)

# titles
d.text((178,62),'RDP WRAPPER',font=grotesk(66),fill=TEXT)
d.text((182,140),'SAMOGUB version',font=mono(30),fill=PINK)

# tagline
d.text((72,214),'A second Windows session made for AD-Bot',font=interB(40),fill=TEXT)
d.text((72,268),'1920x1080  \u00B7  clean Windows  \u00B7  the bot works there 110%',font=inter(30),fill=DIM)

# feature pills
pills=[('Scale 100% + English keys',OK),('No HDR / pop-ups / sleep',OK),('OCR check',OK),
       ('Keep session alive',OK),('Repair after update',OK),('File check + SHA256',PINK)]
x=72; y=334
for txt,col in pills:
    w=d.textlength(txt,font=interB(26)); pw=int(w)+44
    if x+pw>W-72: x=72; y+=70
    rr([x,y,x+pw,y+52],26,fill=CARD,outline=LINE,width=2)
    d.ellipse([x+18,y+21,x+28,y+31],fill=col)
    d.text((x+36,y+12),txt,font=interB(26),fill=TEXT)
    x+=pw+16

# bottom bar: credits + download hint
d.line([72,H-96,W-72,H-96],fill=LINE,width=2)
d.text((72,H-78),'by SAMOGUB',font=grotesk(30),fill=PINK)
hint='Download on GitHub  \u2193  check the SHA256'
d.text((W-72-d.textlength(hint,font=interB(28)),H-76),hint,font=interB(28),fill=DIM)

out=r'C:\Users\Maks\AppData\Local\Temp\claude\9a393addec794687\f7d1ba2d-8b4e-4dd8-9e85-087e30ccdb7d\scratchpad\preview.png'
img.save(out)
print('saved',out,img.size)
