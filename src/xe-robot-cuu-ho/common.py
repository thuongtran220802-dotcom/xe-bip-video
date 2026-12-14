import math, random
from PIL import Image, ImageDraw
from art import *
from script import SCENES
LINES={s["id"]:[l[1] for l in s["lines"]] for s in SCENES}
SPK={s["id"]:[l[0] for l in s["lines"]] for s in SCENES}
LABEL={s["id"]:s["label"] for s in SCENES}
K=2; G=452
RD=(232,45,45); YE=(255,205,30); GR=(40,185,80); ORG=(255,140,40); PUR=(130,90,220); PINK=(230,75,140)

class D2:
    """draw in 960x540 logical units onto a native 1920x1080 image"""
    def __init__(s,d): s.d=d
    def _s(s,xy):
        if isinstance(xy[0],(tuple,list)): return [(a*K,b*K) for a,b in xy]
        return [v*K for v in xy]
    def ellipse(s,b,fill=None,outline=None,width=1): s.d.ellipse(s._s(b),fill=fill,outline=outline,width=int(width*K))
    def rectangle(s,b,fill=None,outline=None,width=1): s.d.rectangle(s._s(b),fill=fill,outline=outline,width=int(width*K))
    def rounded_rectangle(s,b,radius=0,fill=None,outline=None,width=1):
        s.d.rounded_rectangle(s._s(b),max(0,radius)*K,fill=fill,outline=outline,width=int(width*K))
    def polygon(s,p,fill=None,outline=None,width=1): s.d.polygon(s._s(p),fill=fill,outline=outline,width=int(width*K))
    def line(s,p,fill=None,width=1): s.d.line(s._s(p),fill=fill,width=max(1,int(width*K)),joint="curve")
    def arc(s,b,a0,a1,fill=None,width=1): s.d.arc(s._s(b),a0,a1,fill=fill,width=max(1,int(width*K)))
    def pieslice(s,b,a0,a1,fill=None,outline=None,width=1): s.d.pieslice(s._s(b),a0,a1,fill=fill,outline=outline,width=int(width*K))
    def text(s,xy,t,font=None,fill=None,anchor=None,stroke_width=0,stroke_fill=None):
        s.d.text((xy[0]*K,xy[1]*K),t,font=_font(font.size*K),fill=fill,anchor=anchor,stroke_width=int(stroke_width*K),stroke_fill=stroke_fill)
    def textlength(s,t,font=None): return s.d.textlength(t,font=_font(font.size*K))/K
def _font(n): return font(n)

# ---------- static backgrounds ----------
_bg={}
def _new(): 
    im=Image.new("RGB",(1920,1080)); return im,D2(ImageDraw.Draw(im))
def _sky(d):
    for y in range(0,540,3):
        t=y/400; t=min(1,t); d.rectangle([0,y,960,y+3],fill=(int(115+100*t),int(195+45*t),255))
def make_side():
    im,d=_new(); _sky(d)
    d.polygon([(0,330),(150,262),(320,322),(520,252),(760,322),(960,272),(960,400),(0,400)],fill=(125,205,112))
    for i,(x,w,h,c) in enumerate([(40,90,130,(255,190,120)),(150,80,170,(170,205,255)),(250,100,110,(255,170,180)),(560,90,150,(200,180,250)),(670,70,110,(255,225,130)),(860,100,160,(150,225,200))]):
        d.rectangle([x,385-h,x+w,385],fill=c,outline=DARK,width=2)
        for r in range(int(h//40)):
            for q in range(3):
                d.rounded_rectangle([x+10+q*(w-20)/3,385-h+14+r*38,x+10+q*(w-20)/3+(w-20)/3-8,385-h+38+r*38],3,fill=(235,248,255),outline=DARK,width=1)
    d.rectangle([0,385,960,400],fill=(210,200,190))
    d.rectangle([0,400,960,540],fill=(86,90,106)); d.rectangle([0,396,960,404],fill=(238,238,238))
    return im
def make_street():
    im,d=_new(); _sky(d)
    d.rectangle([0,120,960,200],fill=(125,205,112))
    for x in (60,170,790,900): tree(d,x,190,1.0)
    swing(d,300,192,0.0,0.6); slide(d,650,192,0.65)
    d.rounded_rectangle([420,95,540,130],8,fill=(255,255,255),outline=GR,width=3); text_c(d,(480,112),"CÔNG VIÊN",17,(30,130,60),WHITE,0)
    d.rectangle([0,190,960,222],fill=(214,205,195),outline=DARK)
    d.rectangle([0,222,960,425],fill=(86,90,106))
    for x in range(0,960,90):
        if not 370<x+25<590: d.rectangle([x,318,x+50,326],fill=(250,235,130))
    for k in range(5):
        y=232+k*39; d.rectangle([405,y,555,y+22],fill=(245,245,245))
    d.rectangle([370,222,380,425],fill=(245,245,245)); d.rectangle([580,222,590,425],fill=(245,245,245))
    d.rectangle([0,425,960,540],fill=(214,205,195)); d.line([(0,426),(960,426)],fill=DARK,width=3)
    return im
def make_board(c1,c2):
    im,d=_new(); d.rectangle([0,0,960,540],fill=c1)
    for k in range(24):
        a0=k*math.pi/12; a1=a0+math.pi/24
        d.polygon([(480,270),(480+900*math.cos(a0),270+900*math.sin(a0)),(480+900*math.cos(a1),270+900*math.sin(a1))],fill=c2)
    return im
def bg(kind):
    if kind not in _bg:
        if kind=="side": _bg[kind]=make_side()
        elif kind=="street": _bg[kind]=make_street()
        elif kind=="cream": _bg[kind]=make_board((255,240,195),(255,247,218))
        elif kind=="blue": _bg[kind]=make_board((150,215,255),(172,226,255))
        elif kind=="pink": _bg[kind]=make_board((255,205,225),(255,220,235))
        elif kind=="mint": _bg[kind]=make_board((190,240,200),(208,247,216))
    im=_bg[kind].copy(); return im,D2(ImageDraw.Draw(im))
def clouds(d,t,y0=40):
    for i,(cx,cy,s) in enumerate([(100,y0+20,1),(430,y0,1.25),(720,y0+55,0.85)]):
        x=(cx+t*14*(1+i*.3))%1160-120
        for dx,dy,r in [(0,0,28),(30,-13,34),(64,0,28),(30,9,27)]: ell(d,x+dx*s,cy+dy*s,r*s,r*s*.8,WHITE)
def sunny(d,t,x=70,y=75):
    for k in range(12):
        a=k*math.pi/6+t*0.6; d.line([(x+42*math.cos(a),y+42*math.sin(a)),(x+58*math.cos(a),y+58*math.sin(a))],fill=(255,222,70),width=5)
    ell(d,x,y,34,34,(255,222,70),(240,170,30),3)
    for dx in (-11,11): ell(d,x+dx,y-6,4,5,DARK)
    d.arc([x-14,y-6,x+14,y+18],20,160,fill=DARK,width=3)
def side(t,cl=True):
    im,d=bg("side")
    if cl: sunny(d,t); clouds(d,t)
    return im,d

# ---------- characters ----------
def bac_den(d,x,t,on=None,talk=False,s=1.0,base=430,blink_all=False):
    """friendly traffic light; on in {'r','y','g',None}"""
    X=lambda v:x+v*s; Y=lambda v:base-(430-v)*s
    d.rectangle([X(-9),Y(370),X(9),Y(430)],fill=(95,100,115),outline=DARK,width=2)
    d.rounded_rectangle([X(-30),Y(420),X(30),Y(434)],6*s,fill=(95,100,115),outline=DARK,width=2)
    d.rounded_rectangle([X(-54),Y(112),X(54),Y(380)],30*s,fill=(62,68,88),outline=DARK,width=3)
    for k,(key,col) in enumerate([("r",RD),("y",YE),("g",GR)]):
        cy=Y(157+k*89); lit=(on==key) or blink_all
        if lit:
            r=(46+3*math.sin(t*7))*s
            ell(d,x,cy,r,r,tuple(int(c*0.6+110) if c*0.6+110<256 else 255 for c in col))
        ell(d,x,cy,36*s,36*s,col if lit else tuple(int(c*0.28+25) for c in col),DARK,3)
        if lit: ell(d,x-12*s,cy-13*s,9*s,7*s,(255,255,255))
    ell(d,x,Y(82),50*s,40*s,(255,226,170),DARK,3)
    d.pieslice([X(-50),Y(40),X(50),Y(100)],195,345,fill=(62,68,88),outline=DARK,width=2)
    bl=(t*1.2)%4<0.14
    for dx in (-18,18):
        ell(d,X(dx),Y(78),10*s,2*s if bl else 12*s,WHITE,DARK,2)
        if not bl: ell(d,X(dx)+1,Y(80),5*s,6*s,DARK)
        d.line([(X(dx-11),Y(62)),(X(dx+9),Y(60))],fill=(120,120,130),width=4*s)
    if talk and int(t*7)%2==0: ell(d,x,Y(103),10*s,9*s,(120,30,40),DARK,2)
    else: d.arc([X(-18),Y(86),X(18),Y(110)],20,160,fill=DARK,width=3*s)
    for dx in (-36,36): ell(d,X(dx),Y(96),7*s,5*s,(255,150,140))
def person_icon(d,x,y,col,walk,s=1):
    ell(d,x,y-26*s,7*s,7*s,col)
    d.line([(x,y-19*s),(x,y+4*s)],fill=col,width=7*s)
    if walk:
        d.line([(x,y+4*s),(x-13*s,y+24*s)],fill=col,width=6*s); d.line([(x,y+4*s),(x+12*s,y+22*s)],fill=col,width=6*s)
        d.line([(x-13*s,y-4*s),(x,y-14*s),(x+14*s,y-7*s)],fill=col,width=5*s)
    else:
        d.line([(x-5*s,y+4*s),(x-7*s,y+25*s)],fill=col,width=6*s); d.line([(x+5*s,y+4*s),(x+7*s,y+25*s)],fill=col,width=6*s)
        d.line([(x-14*s,y-4*s),(x,y-14*s),(x+14*s,y-4*s)],fill=col,width=5*s)
def ped_light(d,x,y,green,s=1,pole=True,t=0):
    if pole: d.rectangle([x-4*s,y+40*s,x+4*s,y+100*s],fill=(95,100,115),outline=DARK)
    d.rounded_rectangle([x-30*s,y-42*s,x+30*s,y+44*s],10*s,fill=(45,50,66),outline=DARK,width=2)
    person_icon(d,x,y+4*s,(70,235,110) if green else (255,70,60),green,s*1.15)
def mom(d,x,y,s=1,t=0,talk=False,walk=False):
    ell(d,x,y,30*s,6*s,(70,75,90))
    sw=math.sin(t*9)*7*s if walk else 0
    d.line([(x-9*s,y-48*s),(x-9*s-sw,y)],fill=(60,70,120),width=9*s); d.line([(x+9*s,y-48*s),(x+9*s+sw,y)],fill=(60,70,120),width=9*s)
    ell(d,x,y-138*s,31*s,33*s,(70,42,30))
    d.rounded_rectangle([x-33*s,y-140*s,x+33*s,y-96*s],12*s,fill=(70,42,30))
    d.polygon([(x-22*s,y-112*s),(x+22*s,y-112*s),(x+34*s,y-42*s),(x-34*s,y-42*s)],fill=(150,100,220),outline=DARK,width=2)
    ell(d,x,y-136*s,24*s,26*s,(255,215,175),DARK,2)
    d.pieslice([x-27*s,y-166*s,x+27*s,y-130*s],180,360,fill=(70,42,30))
    for e in (-9,9): ell(d,x+e*s,y-134*s,3*s,4*s,DARK)
    if talk and int(t*7)%2==0: ell(d,x,y-122*s,6*s,5*s,(150,40,50))
    else: d.arc([x-10*s,y-135*s,x+10*s,y-118*s],20,160,fill=DARK,width=2*s)
def na(d,x,y,s=1,t=0,sad=False,walk=False):
    for dx in (-23,23): ell(d,x+dx*s,y-103*s,9*s,11*s,(60,40,30),DARK,1); ell(d,x+dx*.8*s,y-112*s,5*s,5*s,PINK)
    kid(d,x,y+(math.sin(t*9)*2 if walk else 0),s,t,sad,col=(255,120,150))
def hand(d,a,b): d.line([a,b],fill=(255,215,175),width=8)
def bip_(d,x,y,s,t,speed=0,dirn=1,talk=False):
    bip(d,x,y,s,t,speed,dirn,mouth="o" if talk and int(t*7)%2==0 else "smile")
def check(d,x,y,s,ok):
    col=GR if ok else RD
    ell(d,x,y,56*s,56*s,col,WHITE,6*s)
    if ok: d.line([(x-28*s,y+2*s),(x-8*s,y+24*s),(x+30*s,y-20*s)],fill=WHITE,width=14*s)
    else:
        d.line([(x-22*s,y-22*s),(x+22*s,y+22*s)],fill=WHITE,width=14*s); d.line([(x+22*s,y-22*s),(x-22*s,y+22*s)],fill=WHITE,width=14*s)

# ---------- helpers ----------
def label(d,s,fill=ORG,size=42,y=48,cx=480,col=WHITE):
    if not s: return
    tw=d.textlength(s,font=font(size))
    rr(d,[cx-tw/2-26,y-33,cx+tw/2+26,y+33],26,fill,DARK,3)
    text_c(d,(cx,y),s,size,col,DARK,3)
def card(d,cx,cy,w,h,col,p=1):
    if p<=0.02: return
    w*=p;h*=p; rr(d,[cx-w/2,cy-h/2,cx+w/2,cy+h/2],24*p,col,DARK,3)
def said(C,i,d0=0): return C.t>=C.lt[i]+d0
def talking(C,sp):
    for i,(a,b) in enumerate(zip(C.lt,C.ld)):
        if a<=C.t<=a+b and SPK[C.sid][i]==sp: return True
    return False
def confetti(d,t,n=30):
    for i in range(n):
        x=(i*83+40)%960; y=((t*95+i*53)%600)-30
        star(d,x,y,10+(i%3)*4,[(255,80,80),(255,210,50),(70,200,120),(80,150,255)][i%4],t+i)
class C:
    def __init__(s,sid,t,T,lt,ld): s.sid,s.t,s.T,s.lt,s.ld=sid,t,T,lt,ld
def approach(t,t0,dur,a,b):
    p=min(1,max(0,(t-t0)/dur)); p=1-(1-p)**2; return a+(b-a)*p, p<1

