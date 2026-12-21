import math, random
from PIL import Image, ImageDraw, ImageFont
W,H=960,540
FB="/home/claude/fontdl/package/800ExtraBold/Baloo2_800ExtraBold.ttf"
_f={}
def font(s):
    s=max(1,int(s))
    if s not in _f: _f[s]=ImageFont.truetype(FB,s)
    return _f[s]
RED=(228,40,40); BLUE=(40,130,235); YEL=(255,206,40); WHITE=(255,255,255); DARK=(40,40,60)
_sky=None
def sky(night=False):
    im=Image.new("RGB",(W,H))
    d=ImageDraw.Draw(im)
    a,b=((120,200,255),(215,240,255))
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3)))
    return im
SKY=sky()
def ell(d,x,y,rx,ry,fill,outline=None,w=2): d.ellipse([x-rx,y-ry,x+rx,y+ry],fill=fill,outline=outline,width=w)
def rr(d,box,r,fill,outline=None,w=2): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def text_c(d,xy,s,size,fill=WHITE,stroke=DARK,sw=5):
    d.text(xy,s,font=font(size),fill=fill,anchor="mm",stroke_width=sw,stroke_fill=stroke)
def background(t,road=True,scroll=0):
    im=SKY.copy(); d=ImageDraw.Draw(im)
    # sun
    ell(d,830,80,46,46,(255,225,80))
    for k in range(12):
        a=k*math.pi/6+t*0.5
        d.line([(830+60*math.cos(a),80+60*math.sin(a)),(830+78*math.cos(a),80+78*math.sin(a))],fill=(255,225,80),width=5)
    # clouds
    for i,(cx,cy,s) in enumerate([(100,90,1),(420,60,1.3),(700,150,0.9)]):
        x=(cx+t*12*(1+i*.3))%(W+240)-120
        for dx,dy,r in [(0,0,30),(30,-12,36),(65,0,30),(30,10,28)]:
            ell(d,x+dx*s,cy+dy*s,r*s,r*s*.8,(255,255,255))
    # hills
    d.polygon([(0,330),(150,260),(320,320),(520,250),(760,320),(960,270),(960,400),(0,400)],fill=(120,200,110))
    d.rectangle([0,380,W,H],fill=(110,185,100))
    if road:
        d.rectangle([0,400,W,H],fill=(85,90,105))
        d.rectangle([0,396,W,404],fill=(235,235,235))
        off=int(scroll)%120
        for x in range(-120,W+120,120):
            d.rounded_rectangle([x+off,462,x+off+70,472],4,fill=(250,240,150))
    return im,d
def house(d,x,y,s=1,col=(255,190,120),roof=(200,70,60)):
    d.rectangle([x-60*s,y-90*s,x+60*s,y],fill=col,outline=DARK,width=2)
    d.polygon([(x-75*s,y-90*s),(x,y-150*s),(x+75*s,y-90*s)],fill=roof,outline=DARK)
    d.rectangle([x-12*s,y-50*s,x+12*s,y],fill=(150,95,50))
    d.rectangle([x+25*s,y-75*s,x+48*s,y-50*s],fill=(170,220,250),outline=DARK)
    d.rectangle([x-48*s,y-75*s,x-25*s,y-50*s],fill=(170,220,250),outline=DARK)
def tree(d,x,y,s=1):
    d.rectangle([x-7*s,y-40*s,x+7*s,y],fill=(130,85,45))
    ell(d,x,y-60*s,32*s,32*s,(60,160,70)); ell(d,x-18*s,y-45*s,22*s,22*s,(70,175,80)); ell(d,x+18*s,y-45*s,22*s,22*s,(70,175,80))
def wheel(d,x,y,r,t,spd=0):
    ell(d,x,y,r,r,(40,40,50)); ell(d,x,y,r*.55,r*.55,(200,200,210))
    for k in range(4):
        a=k*math.pi/2+t*spd
        d.line([(x,y),(x+r*.55*math.cos(a),y+r*.55*math.sin(a))],fill=(120,120,130),width=2)
def eyes(d,x,y,s,dirn=1,look=0.0,blink=False):
    for ex in (-1,1):
        cx=x+ex*13*s
        ell(d,cx,y,11*s,13*s if not blink else 2*s,WHITE,DARK,2)
        if not blink: ell(d,cx+dirn*3*s+look*3*s,y+1*s,5*s,6*s,(20,20,30))
def bip(d,x,y,s=1,t=0,speed=0,dirn=1,color=BLUE,mouth="smile"):
    """x,y = ground center of the car."""
    b=math.sin(t*10)*1.5*s if speed else math.sin(t*3)*1.0*s
    y=y+b
    X=lambda dx: x+dirn*dx*s
    def box(x0,y0,x1,y1):
        a,c=sorted((X(x0),X(x1))); return [a,y+y0*s,c,y+y1*s]
    ell(d,x,y,70*s,8*s,(60,70,60))
    rr(d,box(-70,-62,70,-18),16*s,color,DARK,2)
    d.polygon([(X(-38),y-60*s),(X(-26),y-98*s),(X(30),y-98*s),(X(46),y-60*s)],fill=color,outline=DARK)
    d.polygon([(X(-30),y-64*s),(X(-21),y-92*s),(X(26),y-92*s),(X(38),y-64*s)],fill=(190,230,255))
    eyes(d,X(2),y-80*s,s*0.85,dirn,blink=(int(t*1.3)%5==0 and (t*1.3)%1<.12))
    ell(d,X(64),y-42*s,5*s,7*s,YEL)
    if mouth=="smile": d.arc([X(30)-14*s,y-48*s,X(30)+14*s,y-26*s],20,160,fill=DARK,width=max(2,int(3*s)))
    else: ell(d,X(30),y-36*s,8*s,9*s,(90,20,30))
    wheel(d,X(-40),y-14*s,16*s,t,speed*dirn); wheel(d,X(40),y-14*s,16*s,t,speed*dirn)
def truck(d,x,y,s=1,t=0,speed=0,dirn=1,lights=True,ladder=0.0,hose=False,mouth="smile"):
    """ladder 0..1 raise/extend"""
    b=math.sin(t*9)*1.5*s if speed else 0
    y=y+b
    X=lambda dx: x+dirn*dx*s
    def box(x0,y0,x1,y1):
        a,c=sorted((X(x0),X(x1))); return [a,y+y0*s,c,y+y1*s]
    ell(d,x,y,140*s,9*s,(60,70,60))
    # ladder
    ang=math.radians(2+ladder*38); L=(120+ladder*70)*s
    bx,by=X(-100),y-92*s
    ex,ey=bx+dirn*L*math.cos(ang),by-L*math.sin(ang)
    for k in range(0,11):
        px,py=bx+(ex-bx)*k/10,by+(ey-by)*k/10
        d.line([(px,py),(px,py+0)],fill=WHITE)
    off=7*s
    d.line([(bx,by),(ex,ey)],fill=(200,200,210),width=max(3,int(5*s)))
    d.line([(bx,by-off),(ex,ey-off)],fill=(200,200,210),width=max(3,int(5*s)))
    for k in range(1,10):
        px,py=bx+(ex-bx)*k/10,by+(ey-by)*k/10
        d.line([(px,py),(px,py-off)],fill=(170,170,180),width=max(2,int(3*s)))
    rr(d,box(-130,-82,60,-24),10*s,RED,DARK,2)
    rr(d,box(-125,-72,55,-62),4*s,WHITE)
    rr(d,box(60,-82,128,-24),12*s,RED,DARK,2)
    d.polygon([(X(64),y-82*s),(X(74),y-110*s),(X(112),y-110*s),(X(124),y-82*s)],fill=RED,outline=DARK)
    d.polygon([(X(70),y-86*s),(X(78),y-106*s),(X(108),y-106*s),(X(118),y-86*s)],fill=(190,230,255))
    eyes(d,X(94),y-94*s,s*0.7,dirn,blink=(int(t*1.1)%6==0 and (t*1.1)%1<.12))
    # compartments
    for i in range(3):
        rr(d,box(-110+i*48,-52,-74+i*48,-30),4*s,(190,30,30),DARK,1)
    # hose reel
    ell(d,X(-60),y-95*s,0,0,WHITE)
    # siren
    on=int(t*6)%2==0 if lights else None
    rr(d,box(84,-122,104,-110),4*s,(255,60,60) if on else (255,190,190),DARK,1)
    rr(d,box(64,-122,82,-110),4*s,(70,120,255) if on is False else (180,200,255),DARK,1)
    ell(d,X(126),y-40*s,5*s,7*s,YEL)
    if mouth=="smile": d.arc([X(100)-12*s,y-50*s,X(100)+12*s,y-30*s],20,160,fill=WHITE,width=max(2,int(3*s)))
    for wx in (-90,-30,95): wheel(d,X(wx),y-15*s,18*s,t,speed*dirn)
    return (ex,ey)
def flame(d,x,y,s,t,k=0):
    if s<=0.02: return
    for (dx,sc,col) in [(0,1,(255,110,30)),(-0.35,.7,(255,150,40)),(0.35,.75,(255,150,40))]:
        h=(60+10*math.sin(t*9+dx*5+k))*s*sc
        w=26*s*sc
        cx=x+dx*40*s
        d.polygon([(cx-w,y),(cx-w*.6,y-h*.5),(cx+ math.sin(t*8+k)*5*s,y-h),(cx+w*.6,y-h*.5),(cx+w,y)],fill=col)
    h=34*s
    d.polygon([(x-12*s,y),(x,y-h),(x+12*s,y)],fill=(255,230,90))
def smoke(d,x,y,t,amt=1.0):
    for i in range(6):
        p=((t*0.35+i/6)%1)
        r=(14+24*p)*amt
        c=int(150+80*p)
        ell(d,x+math.sin(p*5+i)*20+p*30,y-p*150*amt,r,r,(c,c,c))
def water(d,x0,y0,x1,y1,t,n=26):
    for i in range(n):
        p=((t*1.6+i/n)%1)
        px=x0+(x1-x0)*p; py=y0+(y1-y0)*p-math.sin(p*math.pi)*70
        r=5+3*math.sin(i)
        ell(d,px,py,r,r,(110,190,255))
def star(d,x,y,r,col,rot=0):
    pts=[]
    for k in range(10):
        a=rot+k*math.pi/5-math.pi/2; rr_=r if k%2==0 else r*.45
        pts.append((x+rr_*math.cos(a),y+rr_*math.sin(a)))
    d.polygon(pts,fill=col,outline=DARK)
def apple(d,x,y,s):
    ell(d,x-12*s,y,26*s,26*s,RED,DARK); ell(d,x+12*s,y,26*s,26*s,RED,DARK); ell(d,x,y+4*s,28*s,24*s,RED)
    d.line([(x,y-22*s),(x+4*s,y-40*s)],fill=(100,60,30),width=int(4*s)); ell(d,x+16*s,y-34*s,12*s,6*s,(70,170,70))
def strawberry(d,x,y,s):
    d.polygon([(x-28*s,y-16*s),(x+28*s,y-16*s),(x,y+34*s)],fill=RED,outline=DARK)
    ell(d,x,y-14*s,28*s,14*s,RED); 
    for dx,dy in [(-10,-4),(8,-6),(0,8),(-4,18),(12,6)]: ell(d,x+dx*s,y+dy*s,2*s,3*s,YEL)
    d.polygon([(x-18*s,y-22*s),(x,y-12*s),(x+18*s,y-22*s),(x+6*s,y-30*s),(x-6*s,y-30*s)],fill=(70,170,70))
def rose(d,x,y,s):
    d.line([(x,y),(x,y+45*s)],fill=(70,150,60),width=int(5*s)); ell(d,x+12*s,y+30*s,14*s,6*s,(70,170,70))
    for dx,dy in [(-14,0),(14,0),(0,-14),(0,12)]: ell(d,x+dx*s,y+dy*s,16*s,16*s,(235,40,70),DARK,1)
    ell(d,x,y,12*s,12*s,(190,20,50))
def pop(t,t0,dur=0.4):
    p=min(1,max(0,(t-t0)/dur)); 
    return 0 if p<=0 else (1+0.25*math.sin(p*math.pi))*p

PBLUE=(40,90,200)
def police(d,x,y,s=1,t=0,speed=0,dirn=1,lights=True,mouth="smile"):
    b=math.sin(t*9)*1.5*s if speed else 0
    y=y+b
    X=lambda dx: x+dirn*dx*s
    def box(x0,y0,x1,y1):
        a,c=sorted((X(x0),X(x1))); return [a,y+y0*s,c,y+y1*s]
    ell(d,x,y,105*s,9*s,(60,70,60))
    rr(d,box(-100,-70,100,-22),16*s,PBLUE,DARK,2)
    rr(d,box(-100,-52,100,-38),4*s,WHITE)
    d.polygon([(X(-52),y-68*s),(X(-38),y-108*s),(X(42),y-108*s),(X(62),y-68*s)],fill=WHITE,outline=DARK)
    d.polygon([(X(-42),y-72*s),(X(-31),y-102*s),(X(36),y-102*s),(X(52),y-72*s)],fill=(190,230,255))
    eyes(d,X(4),y-86*s,s*0.85,dirn,blink=(int(t*1.1)%6==0 and (t*1.1)%1<.12))
    on=int(t*6)%2==0 if lights else None
    rr(d,box(-10,-122,10,-108),4*s,(255,60,60) if on else (255,190,190),DARK,1)
    rr(d,box(-34,-122,-12,-108),4*s,(70,120,255) if on is False else (170,190,255),DARK,1)
    star(d,X(-60),y-45*s,9*s,YEL)
    ell(d,X(98),y-44*s,5*s,7*s,YEL)
    if mouth=="smile": d.arc([X(52)-14*s,y-58*s,X(52)+14*s,y-36*s],20,160,fill=DARK,width=max(2,int(3*s)))
    for wx in (-60,60): wheel(d,X(wx),y-16*s,18*s,t,speed*dirn)
def kid(d,x,y,s=1,t=0,sad=False,col=(250,170,60)):
    ell(d,x,y,26*s,5*s,(60,70,60))
    d.line([(x-8*s,y-28*s),(x-8*s,y)],fill=DARK,width=max(2,int(6*s))); d.line([(x+8*s,y-28*s),(x+8*s,y)],fill=DARK,width=max(2,int(6*s)))
    rr(d,[x-18*s,y-75*s,x+18*s,y-26*s],10*s,col,DARK,2)
    ell(d,x,y-95*s,20*s,21*s,(255,215,175),DARK,2)
    d.pieslice([x-21*s,y-118*s,x+21*s,y-86*s],180,360,fill=(60,40,30))
    for ex in (-8,8): ell(d,x+ex*s,y-94*s,3*s,3.5*s,DARK)
    if sad:
        d.arc([x-9*s,y-90*s,x+9*s,y-76*s],200,340,fill=DARK,width=max(2,int(2*s)))
        ell(d,x-8*s,y-84*s,2.5*s,5*s+abs(math.sin(t*4))*3*s,(110,190,255))
    else: d.arc([x-9*s,y-96*s,x+9*s,y-80*s],20,160,fill=DARK,width=max(2,int(2*s)))
def blueberry(d,x,y,s):
    for dx,dy in [(-20,8),(18,10),(0,-14)]:
        ell(d,x+dx*s,y+dy*s,22*s,22*s,(60,80,200),DARK,2); ell(d,x+dx*s,y+(dy-12)*s,6*s,4*s,(30,40,110))
def wave(d,x,y,s,t):
    for k in range(3):
        d.rounded_rectangle([x-50*s,y-10*s+k*22*s,x+50*s,y+16*s+k*22*s],14*s,fill=(40+k*25,130+k*25,235),outline=None)
        o=((t*30+k*40)%80)-40
        d.arc([x-40*s+o*s,y-24*s+k*22*s,x+10*s+o*s,y+k*22*s],180,360,fill=WHITE,width=3)
def skyc(d,x,y,s):
    ell(d,x,y,50*s,30*s,(150,210,255)); ell(d,x-30*s,y-20*s,30*s,24*s,WHITE); ell(d,x+10*s,y-26*s,34*s,28*s,WHITE); ell(d,x+40*s,y-12*s,26*s,20*s,WHITE)

YL=(255,200,30); YD=(235,160,20)
def rot(px,py,cx,cy,a):
    c,s=math.cos(a),math.sin(a); return (cx+(px-cx)*c-(py-cy)*s, cy+(px-cx)*s+(py-cy)*c)
def dump(d,x,y,s=1,t=0,speed=0,dirn=1,tilt=0.0,load=0.0,mouth="smile"):
    """yellow dump truck, ground centre x,y; tilt 0..1 lifts bed"""
    b=math.sin(t*10)*1.5*s if speed else 0
    y=y+b
    X=lambda dx: x+dirn*dx*s
    def box(x0,y0,x1,y1):
        a,c=sorted((X(x0),X(x1))); return [a,y+y0*s,c,y+y1*s]
    ell(d,x,y,110*s,9*s,(60,70,60))
    rr(d,box(-105,-48,100,-24),8*s,(90,90,100),DARK,2)
    # bed (rear, dirn*-)
    pv=(X(-100),y-50*s); ang=-tilt*0.7*dirn
    pts=[(X(-100),y-50*s),(X(-100),y-100*s),(X(-10),y-100*s),(X(-10),y-50*s)]
    pts=[rot(px,py,pv[0],pv[1],ang) for px,py in pts]
    if load>0:
        lp=[(X(-98),y-98*s),(X(-80),y-(98+30*load)*s),(X(-40),y-(98+36*load)*s),(X(-12),y-98*s)]
        lp=[rot(px,py,pv[0],pv[1],ang) for px,py in lp]
        d.polygon(lp,fill=(225,190,120),outline=DARK)
    d.polygon(pts,fill=YD,outline=DARK)
    for k in (1,2): 
        a1=rot(X(-100+30*k),y-52*s,pv[0],pv[1],ang); a2=rot(X(-100+30*k),y-98*s,pv[0],pv[1],ang)
        d.line([a1,a2],fill=DARK,width=max(1,int(2*s)))
    # cab
    rr(d,box(-8,-90,98,-40),12*s,YL,DARK,2)
    d.polygon([(X(2),y-88*s),(X(8),y-120*s),(X(62),y-120*s),(X(78),y-88*s)],fill=YL,outline=DARK)
    d.polygon([(X(10),y-92*s),(X(14),y-116*s),(X(58),y-116*s),(X(70),y-92*s)],fill=(190,230,255))
    eyes(d,X(38),y-103*s,s*0.8,dirn,blink=(int(t*1.2)%5==0 and (t*1.2)%1<.12))
    ell(d,X(96),y-62*s,5*s,7*s,(255,250,200))
    if mouth=="smile": d.arc([X(62)-13*s,y-82*s,X(62)+13*s,y-60*s],20,160,fill=DARK,width=max(2,int(3*s)))
    for wx in (-75,-35,60): wheel(d,X(wx),y-17*s,19*s,t,speed*dirn)
def digger(d,x,y,s=1,t=0,phase=0.0,dirn=1,bucket_full=False,speed=0,mouth="smile"):
    """phase 0..1: arm cycle. ground centre x,y"""
    X=lambda dx: x+dirn*dx*s
    ell(d,x,y,95*s,8*s,(60,70,60))
    # tracks
    rr(d,[x-85*s,y-30*s,x+85*s,y],26*s,(55,55,65),DARK,2)
    for k in range(5): ell(d,x-60*s+k*30*s,y-15*s,9*s,9*s,(120,120,130))
    # body
    rr(d,[x-70*s,y-70*s,x+30*s,y-30*s] if dirn==1 else [x-30*s,y-70*s,x+70*s,y-30*s],10*s,YL,DARK,2)
    # cab
    cx0,cx1=sorted((X(-5),X(55)))
    rr(d,[cx0,y-120*s,cx1,y-66*s],12*s,YL,DARK,2)
    wx0,wx1=sorted((X(0),X(48)))
    rr(d,[wx0+4*s,y-114*s,wx1-4*s,y-76*s],8*s,(190,230,255),DARK,1)
    eyes(d,X(24),y-96*s,s*0.7,dirn,blink=(int(t*1.1)%5==0 and (t*1.1)%1<.12))
    if mouth=="smile": d.arc([X(24)-9*s,y-92*s,X(24)+9*s,y-78*s],20,160,fill=DARK,width=max(2,int(2*s)))
    # arm: base at body front
    bx,by=X(52),y-60*s
    p=phase
    a1=-0.9-0.55*math.sin(p*2*math.pi*0.5+0.0)   # boom
    a2=0.9+0.9*math.sin(p*2*math.pi)             # stick
    a3=0.3+1.1*math.sin(p*2*math.pi+0.8)         # bucket
    def pt(px,py,ang,L): return (px+dirn*L*s*math.cos(ang),py+L*s*math.sin(ang))
    e1=pt(bx,by,a1,95); e2=pt(e1[0],e1[1],a1+a2,75)
    d.line([(bx,by),e1],fill=YD,width=max(4,int(16*s))); d.line([(bx,by),e1],fill=DARK,width=2)
    d.line([e1,e2],fill=YL,width=max(4,int(12*s)))
    ell(d,e1[0],e1[1],7*s,7*s,(90,90,100),DARK,2)
    ang=a1+a2+a3
    bk=[pt(e2[0],e2[1],ang-0.6,34),pt(e2[0],e2[1],ang+0.5,34),pt(e2[0],e2[1],ang+1.5,26)]
    d.polygon([e2]+bk,fill=(120,120,130),outline=DARK)
    if bucket_full: d.polygon([bk[0],bk[1],pt(e2[0],e2[1],ang+0.4,48)],fill=(225,190,120))
    return e2
def sand(d,x,y,s=1):
    d.polygon([(x-60*s,y),(x-20*s,y-40*s),(x+10*s,y-52*s),(x+40*s,y-30*s),(x+70*s,y)],fill=(225,190,120),outline=DARK)
def banana(d,x,y,s):
    d.arc([x-50*s,y-20*s,x+50*s,y+60*s],200,340,fill=DARK,width=int(30*s))
    d.arc([x-50*s,y-20*s,x+50*s,y+60*s],205,335,fill=YEL,width=int(22*s))
def sunflower(d,x,y,s):
    d.line([(x,y),(x,y+60*s)],fill=(60,150,70),width=int(7*s))
    for k in range(12):
        a=k*math.pi/6; ell(d,x+34*s*math.cos(a),y+34*s*math.sin(a),14*s,9*s,YEL,DARK,1)
    ell(d,x,y,22*s,22*s,(130,80,35),DARK,2)
def sun(d,x,y,s):
    for k in range(12):
        a=k*math.pi/6; d.line([(x+40*s*math.cos(a),y+40*s*math.sin(a)),(x+58*s*math.cos(a),y+58*s*math.sin(a))],fill=YEL,width=int(6*s))
    ell(d,x,y,34*s,34*s,YEL,DARK,2)
def hardhat(d,x,y,s=1):
    d.pieslice([x-22*s,y-20*s,x+22*s,y+20*s],180,360,fill=YEL,outline=DARK); d.rectangle([x-28*s,y-2*s,x+28*s,y+4*s],fill=YEL,outline=DARK)
def swing(d,x,y,t,s=1):
    d.line([(x-60*s,y),(x-40*s,y-110*s)],fill=DARK,width=5); d.line([(x+60*s,y),(x+40*s,y-110*s)],fill=DARK,width=5)
    d.line([(x-45*s,y-110*s),(x+45*s,y-110*s)],fill=DARK,width=6)
    a=math.sin(t*2.5)*0.4
    for dx in (-18,18):
        e=(x+dx*s+math.sin(a)*80*s*0+0,y-110*s); f=(x+dx*s+math.sin(a)*90*s,y-110*s+math.cos(a)*90*s); d.line([e,f],fill=(150,100,50),width=3)
    p=(x+math.sin(a)*90*s,y-110*s+math.cos(a)*90*s); rr(d,[p[0]-24*s,p[1]-4*s,p[0]+24*s,p[1]+6*s],4,(230,80,80),DARK,2)
def slide(d,x,y,s=1):
    d.polygon([(x-40*s,y-120*s),(x-20*s,y-120*s),(x+60*s,y),(x+30*s,y)],fill=(80,170,240),outline=DARK)
    d.rectangle([x-46*s,y-124*s,x-14*s,y-116*s],fill=(240,90,90),outline=DARK); d.line([(x-40*s,y-120*s),(x-40*s,y)],fill=DARK,width=5)
