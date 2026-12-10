# Glassy Life ikonkalar: legacy, adaptive (foreground + monochrome), Play 512, feature graphic
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os
CY=[(34,211,238),(59,130,246),(139,92,246),(34,211,238)]
def grad_bg(W,H):
    im=Image.new('RGB',(W,H));px=im.load()
    for y in range(H):
        for x in range(W):
            t=(x/W+y/H)/2
            px[x,y]=(int(9+14*t),int(14+12*t),int(44+26*(1-t)))
    return im.convert('RGBA')
def ring(S,cx,cy,R,w,mono=False):
    im=Image.new('RGBA',(S[0],S[1]),(0,0,0,0));d=ImageDraw.Draw(im)
    for a10 in range(0,3000,4):
        a=a10/10;t=a/300*3;i=int(t);f=t-i;c1,c2=CY[i],CY[min(i+1,3)]
        col=(255,255,255,255) if mono else tuple(int(c1[k]+(c2[k]-c1[k])*f) for k in range(3))+(255,)
        an=math.radians(a-90);x,y=cx+R*math.cos(an),cy+R*math.sin(an)
        d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=col)
    an=math.radians(300-90);x,y=cx+R*math.cos(an),cy+R*math.sin(an)
    d.ellipse([x-w*.62,y-w*.62,x+w*.62,y+w*.62],fill=(255,255,255,255))
    if not mono: d.ellipse([cx-R*.48,cy-R*.48,cx+R*.48,cy+R*.48],fill=(255,255,255,46))
    return im
def glow(S,cx,cy,r,col,a):
    g=Image.new('RGBA',S,(0,0,0,0));ImageDraw.Draw(g).ellipse([cx-r,cy-r,cx+r,cy+r],fill=col+(a,))
    return g.filter(ImageFilter.GaussianBlur(r*.35))
def legacy(sz,rnd):
    S=sz*4;im=grad_bg(S,S);im=Image.alpha_composite(im,glow((S,S),S/2,S/2,S*.32,(34,211,238),90))
    im=Image.alpha_composite(im,ring((S,S),S/2,S/2,S*.29,S*.085))
    m=Image.new('L',(S,S),0);d=ImageDraw.Draw(m)
    (d.ellipse if rnd else (lambda b,fill:d.rounded_rectangle(b,radius=int(S*.23),fill=fill)))([0,0,S-1,S-1],fill=255)
    out=Image.new('RGBA',(S,S),(0,0,0,0));out.paste(im,(0,0),m);return out.resize((sz,sz),Image.LANCZOS)
def fg(sz,mono=False):  # 108dp canvas, content within 66dp safe circle
    S=sz*4;im=Image.new('RGBA',(S,S),(0,0,0,0))
    if not mono: im=Image.alpha_composite(im,glow((S,S),S/2,S/2,S*.24,(34,211,238),70))
    im=Image.alpha_composite(im,ring((S,S),S/2,S/2,S*.235,S*.068,mono));return im.resize((sz,sz),Image.LANCZOS)
D={'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}
for n,k in D.items():
    p=f'app/src/main/res/mipmap-{n}';os.makedirs(p,exist_ok=True)
    legacy(int(48*k),False).save(f'{p}/ic_launcher.png');legacy(int(48*k),True).save(f'{p}/ic_launcher_round.png')
    fg(int(108*k)).save(f'{p}/ic_launcher_foreground.png');fg(int(108*k),True).save(f'{p}/ic_launcher_monochrome.png')
# Play 512 (full square; Play applies the mask)
S=2048;im=grad_bg(S,S);im=Image.alpha_composite(im,glow((S,S),S/2,S/2,S*.33,(34,211,238),95));im=Image.alpha_composite(im,glow((S,S),S*.75,S*.8,S*.3,(139,92,246),60))
im=Image.alpha_composite(im,ring((S,S),S/2,S/2,S*.27,S*.08));im.resize((512,512),Image.LANCZOS).convert('RGB').save('play-store/graphics/icon-512.png')
# Feature graphic 1024x500
W,H=2048,1000;im=grad_bg(W,H)
for cx,cy,r,c,a in [(1650,250,520,(8,145,178),110),(300,950,520,(109,40,217),110),(1100,500,300,(29,78,216),60)]: im=Image.alpha_composite(im,glow((W,H),cx,cy,r,c,a))
im=Image.alpha_composite(im,ring((W,H),1560,500,250,74))
d=ImageDraw.Draw(im)
FS='/home/claude/fontsrc/fontsource-sora-5.3.1/package/files/sora-latin-700-normal.woff2'
def font(path,sz):
    try: return ImageFont.truetype(path,sz)
    except Exception: return None
import subprocess
ttf='/tmp/sora700.ttf';ttf2='/tmp/manrope600.ttf'
if not os.path.exists(ttf):
    subprocess.run(['python3','-c',f"from fontTools.ttLib import TTFont;f=TTFont('{FS}');f.flavor=None;f.save('{ttf}');g=TTFont('/home/claude/fontsrc/fontsource-manrope-5.3.2/package/files/manrope-latin-600-normal.woff2');g.flavor=None;g.save('{ttf2}')"],check=True)
F1=ImageFont.truetype(ttf,150);F2=ImageFont.truetype(ttf2,62)
d.text((140,330),'Glassy Life',font=F1,fill=(238,243,255,255))
d.text((146,530),'Reja, fokus va odatlar —',font=F2,fill=(190,205,235,255))
d.text((146,610),'bitta chiroyli ilovada',font=F2,fill=(190,205,235,255))
im.resize((1024,500),Image.LANCZOS).convert('RGB').save('play-store/graphics/feature-graphic-1024x500.png')
print('icons ok')
