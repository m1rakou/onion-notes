# Draws the Android launcher icon (android/.../ic_foreground.xml on aged_paper) as PNGs. Run: python3 ios/make-icons.py
import math,sys
from PIL import Image,ImageDraw
BG=(0xef,0xe6,0xcf);INK=(0x1b,0x1d,0x1b);GREEN=(0x6f,0x8f,0x58)
def tr(x,y):return 54+0.78*(x-54),54+0.78*(y-54)+2
def bez(p0,p1,p2,p3,n=24):
    return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in [i/n for i in range(n+1)]]
def render(size,full=True):
    S=size*4;k=S/108;im=Image.new('RGB',(S,S),BG);
    def draw(col,alpha,pts,w):
        ov=Image.new('L',(S,S),0);d=ImageDraw.Draw(ov);P=[(x*k,y*k) for x,y in (tr(*p) for p in pts)]
        d.line(P,fill=255,width=max(1,round(w*0.78*k)),joint='curve')
        r=w*0.78*k/2
        for x,y in (P[0],P[-1]):d.ellipse((x-r,y-r,x+r,y+r),fill=255)
        ov=ov.point(lambda v:int(v*alpha));im.paste(Image.new('RGB',(S,S),col),(0,0),ov)
    def ell(cx,cy,rx,ry,t0,t1,n=200):
        return [(cx+rx*math.cos(math.radians(180-360*(t0+(t1-t0)*i/n))),cy+ry*math.sin(math.radians(180-360*(t0+(t1-t0)*i/n)))) for i in range(n+1)]
    for t0,t1 in((0,.62),(.67,.97)):draw(INK,.5,ell(54,70,40,11,t0,t1),1.8)
    for t0,t1 in((0,.58),(.63,.96)):draw(INK,.75,ell(54,70,27,7.5,t0,t1),3.2)
    draw(INK,1,ell(54,70,13,3.8,0,1),4.2)
    drop=bez((54,24),(47,34),(44,39),(44,44))+[(54+10*math.cos(math.radians(180-180*i/30)),44+10*math.sin(math.radians(180-180*i/30))) for i in range(31)]+bez((64,44),(64,39),(61,34),(54,24))
    ov=Image.new('L',(S,S),0);ImageDraw.Draw(ov).polygon([(x*k,y*k) for x,y in (tr(*p) for p in drop)],fill=255);im.paste(Image.new('RGB',(S,S),GREEN),(0,0),ov)
    return im.resize((size,size),Image.LANCZOS)
for n,s in(('apple-touch-icon.png',180),('icon-192.png',192),('icon-512.png',512)):render(s).save(f'ios/icons/{n}' if len(sys.argv)<2 else sys.argv[1]+'/'+n)
