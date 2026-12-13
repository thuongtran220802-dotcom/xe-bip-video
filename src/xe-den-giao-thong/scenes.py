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

# ---------- scenes ----------
def sc_hook(c):
    t=c.t; im,d=side(t)
    on="r" if said(c,2) else ("y" if int(t*3)%3==1 else ("g" if int(t*3)%3==2 else "r"))
    bac_den(d,790,t,on)
    x,mv=approach(t,0,1.4,-160,250)
    bip_(d,x,G,1.8,t,8 if mv else 0,1,talking(c,"b"))
    if not said(c,2):
        s=1+0.15*math.sin(t*6); text_c(d,(540,200),"?",int(190*s),YE,DARK,9)
        card(d,400,70,560,76,WHITE); text_c(d,(400,70),"ĐÈN MÀU GÌ THÌ DỪNG LẠI?",32,RD,WHITE,0)
    elif not said(c,3):
        p=pop(t,c.lt[2]); card(d,480,180,400,110,RD,p); text_c(d,(480,180),"ĐÈN ĐỎ!",int(64*p),WHITE,DARK,5); confetti(d,t,24)
    else: label(d,"BÉ HỌC ĐÈN GIAO THÔNG",RD,40,cx=420)
    return im,d
def sc_meet(c):
    t=c.t; im,d=side(t); tree(d,900,398)
    bac_den(d,780,t,["r","y","g"][int(t*1.5)%3],talking(c,"d"))
    x,mv=approach(t,0,2,-120,160); bip_(d,x,G,1.5,t,6 if mv else 0,1,talking(c,"b"))
    label(d,"HÔM NAY BÉ HỌC",ORG,40,cx=420)
    for i,(s,col,ix) in enumerate([("1  BA MÀU ĐÈN",RD,4),("2  QUA ĐƯỜNG AN TOÀN",GR,5)]):
        p=pop(t,c.lt[ix])
        if p>0:
            cy=150+i*90; card(d,440,cy,440,72,col,p); text_c(d,(440,cy),s,int(32*p),WHITE,DARK,3)
    return im,d
def things(d,c,items,first,edge):
    for i,(nm,fn) in enumerate(items):
        p=pop(c.t,c.lt[first+i])
        if p<=0: continue
        x=130+i*190; card(d,x,215,170,180,WHITE,p)
        fn(d,x,200,p,c.t)
        text_c(d,(x,285),nm,int(16*p) or 1,edge,WHITE,0)
def f_apple(d,x,y,p,t): apple(d,x,y,1.3*p)
def f_straw(d,x,y,p,t): strawberry(d,x,y,1.3*p)
def f_rose(d,x,y,p,t): rose(d,x,y-10,1.6*p)
def f_banana(d,x,y,p,t): banana(d,x,y+5,1.3*p)
def f_sun(d,x,y,p,t): sun(d,x,y,1.05*p)
def f_sunf(d,x,y,p,t): sunflower(d,x,y-15,1.1*p)
def f_leaf(d,x,y,p,t):
    s=p; d.polygon([(x-55*s,y+20*s),(x-20*s,y-35*s),(x+20*s,y-45*s),(x+55*s,y-30*s),(x+35*s,y+15*s),(x-5*s,y+35*s)],fill=GR,outline=DARK,width=2)
    d.line([(x-55*s,y+20*s),(x+45*s,y-28*s)],fill=(20,100,45),width=4)
def f_frog(d,x,y,p,t):
    s=p; y=y+10-abs(math.sin(t*4))*10
    ell(d,x,y+8*s,52*s,36*s,GR,DARK,2)
    for dx in (-24,24):
        ell(d,x+dx*s,y-26*s,19*s,19*s,GR,DARK,2); ell(d,x+dx*s,y-28*s,11*s,11*s,WHITE); ell(d,x+dx*s,y-27*s,5*s,6*s,DARK)
    d.arc([x-28*s,y-8*s,x+28*s,y+28*s],20,160,fill=DARK,width=4*s)
def f_melon(d,x,y,p,t):
    s=p; ell(d,x,y,56*s,46*s,GR,DARK,3)
    for dx in (-32,-11,11,32): d.arc([x+(dx-9)*s,y-44*s,x+(dx+9)*s,y+44*s],90 if dx<0 else 270,270 if dx<0 else 450,fill=(20,100,45),width=5*s)
def color_scene(c,key,col,name,verb,items,first,carmode):
    t=c.t
    showcards=c.lt[first-1]-0.2<=t<c.lt[first+3]-0.1
    im,d=side(t,cl=not showcards)
    bac_den(d,850,t,key if said(c,0,0.6) else None,talking(c,"d"),s=0.95,base=430)
    if carmode=="stop":
        x,mv=approach(t,c.lt[3]-2.0,2.4,-150,535)
        if not said(c,3,-2.0): x,mv=150,False
    elif carmode=="slow":
        x,mv=approach(t,c.lt[3],4.5,150,535)
    else:
        if said(c,3): x=150+((t-c.lt[3])*150)%760; mv=True
        else: x,mv=150,False
    if showcards: label(d,"BÉ TÌM MÀU "+name.replace("ĐÈN ",""),col,34,cx=400,col=WHITE)
    else: label(d,f"{name}: {verb}",col,44,cx=400)
    if key=="r" or key=="y": d.rectangle([645,404,657,540],fill=WHITE)
    bip_(d,x,G,1.4,t,6 if mv else 0,1,talking(c,"b"))
    if showcards: things(d,c,items,first,tuple(int(v*0.7) for v in col))
    elif said(c,1):
        p=pop(t,c.lt[1]); card(d,400,200,380,130,col,p); text_c(d,(400,200),verb+"!",int((62 if len(verb)<10 else 46)*p) or 1,WHITE,DARK,5)
    return im,d
def sc_red(c): return color_scene(c,"r",RD,"ĐÈN ĐỎ","DỪNG LẠI",[("QUẢ TÁO",f_apple),("DÂU TÂY",f_straw),("HOA HỒNG",f_rose)],5,"stop")
def sc_yellow(c): return color_scene(c,"y",(225,160,0),"ĐÈN VÀNG","CHẬM LẠI",[("QUẢ CHUỐI",f_banana),("MẶT TRỜI",f_sun),("HƯỚNG DƯƠNG",f_sunf)],5,"slow")
def sc_green(c): return color_scene(c,"g",(30,150,65),"ĐÈN XANH","ĐƯỢC ĐI",[("CHIẾC LÁ",f_leaf),("CHÚ ẾCH",f_frog),("DƯA HẤU",f_melon)],5,"go")
def sc_review(c):
    t=c.t; im,d=side(t,cl=False)
    on=None
    for q,key in [(1,"r"),(3,"y"),(5,"g")]:
        if said(c,q): on=key
    bac_den(d,190,t,on,False,blink_all=said(c,7))
    label(d,"ÔN LẠI NÀO",PUR,42,cx=560)
    for i,(txt,col,a) in enumerate([("DỪNG LẠI",RD,2),("ĐI CHẬM LẠI",(225,160,0),4),("ĐƯỢC ĐI",(30,150,65),6)]):
        y=157+i*89
        if said(c,a-1):
            if said(c,a):
                p=pop(t,c.lt[a]); card(d,470,y,360,70,col,p); text_c(d,(470,y),txt,int(36*p) or 1,WHITE,DARK,4)
            else:
                card(d,470,y,360,70,WHITE); text_c(d,(470,y),"?  "+str(max(1,3-int(max(0,t-c.lt[a-1]-c.ld[a-1]))))+"  ?",40,DARK,WHITE,0)
            d.line([(255,y),(280,y)],fill=col,width=12)
    bip_(d,800,G,1.3,t,0,-1,talking(c,"b"))
    if said(c,7): confetti(d,t,24)
    return im,d
GAME=[("g",1,"ĐI!"),("r",3,"DỪNG!"),("y",5,"CHẬM LẠI!"),("r",7,"DỪNG!"),("g",9,"ĐI!")]
def sc_game(c):
    t=c.t; im,d=side(t)
    cur=None
    for n,(key,q,ans) in enumerate(GAME):
        if said(c,q): cur=(n,key,q,ans)
    x=150; mv=False
    # car keeps its position between rounds
    for n,(key,q,ans) in enumerate(GAME):
        if said(c,q+1):
            dt=min(t-c.lt[q+1],2.6)
            if key=="g": x+=dt*75; mv = mv or (t-c.lt[q+1])<2.6
            elif key=="y": x+=min(dt,2.0)*30; mv = mv or (t-c.lt[q+1])<2.0
    bac_den(d,850,t,cur[1] if cur else None,talking(c,"d"),s=0.95)
    bip_(d,x,G,1.3,t,6 if mv else 0,1,talking(c,"b"))
    label(d,"ĐI HAY DỪNG?",PUR,44,cx=420)
    if cur:
        n,key,q,ans=cur
        for k in range(5): star(d,300+k*60,115,20,YE if (k<n or (k==n and said(c,q+1))) else (210,215,225))
        col={"r":RD,"y":(225,160,0),"g":(30,150,65)}[key]
        if said(c,q+1):
            p=pop(t,c.lt[q+1]); card(d,420,230,400,130,col,p); text_c(d,(420,230),ans,int((60 if len(ans)<7 else 48)*p) or 1,WHITE,DARK,5)
        else:
            left=c.lt[q+1]-t
            card(d,420,230,210,150,WHITE); text_c(d,(420,230),str(min(3,max(1,int(left)+1))),int(100+8*math.sin(t*12)),PUR,WHITE,0)
    if said(c,11): confetti(d,t)
    return im,d
def traffic(d,t,stop=False):
    for i,(off,y,dirn,fn) in enumerate([(0,300,1,"police"),(520,390,-1,"dump")]):
        x=((off+t*170*dirn)%1300)-170
        if fn=="police": police(d,x,y,0.8,t,6,dirn,lights=False)
        else: dump(d,x,y,0.8,t,6,dirn,load=0.6)
def sc_story(c):
    t=c.t; im,d=bg("street"); clouds(d,t,25)
    stopped=said(c,2)
    if not stopped: traffic(d,t)
    else:
        police(d,215,305,0.85,0.5,0,1,lights=False); dump(d,770,395,0.8,0.5,0,-1,load=0.6)
    y=470
    if said(c,1) and not stopped: y=470-min(36,(t-c.lt[1])*14)
    elif stopped: y,_=approach(t,c.lt[2],1.0,440,472)
    mom(d,560,478,0.95,t,talking(c,"m")); na(d,490,y,1.0,t)
    bx,mv=approach(t,c.lt[0],3,-120,190)
    bip_(d,bx,478,1.1,t,6 if mv else 0,1,talking(c,"b"))
    if said(c,1) and not stopped: text_c(d,(490,y-160),"!",90,YE,DARK,6)
    if stopped and not said(c,3): card(d,480,62,420,70,RD,pop(t,c.lt[2])); text_c(d,(480,62),"KHOAN ĐÃ! NGUY HIỂM!",30,WHITE,DARK,3)
    if said(c,5):
        p=pop(t,c.lt[5]); bac_den(d,860,t,"r",talking(c,"d"),s=0.8*min(1,p),base=440)
        card(d,420,62,540,70,GR,p); text_c(d,(420,62),"QUA ĐƯỜNG AN TOÀN: 3 BƯỚC",int(30*p) or 1,WHITE,DARK,3)
    return im,d
def step_hands(d,x,t):
    mom(d,x-35,365,0.85,t); na(d,x+45,365,0.95,t); hand(d,(x-12,300),(x+28,318))
    ell(d,x+8,309,9,9,(255,215,175),DARK,2)
def step_wait(d,x,t,green):
    ped_light(d,x,235,green,1.6,pole=False,t=t)
    text_c(d,(x,340),"ĐI" if green else "ĐỢI",30,GR if green else RD,WHITE,0)
def step_look(d,x,t):
    look=math.sin(t*2.4)
    for k in range(3): d.rectangle([x-90,315+k*20,x+90,326+k*20],fill=(120,124,140))
    ell(d,x,240,48,52,(255,215,175),DARK,3); d.pieslice([x-52,180,x+52,262],185,355,fill=(60,40,30))
    for dx in (-18,18):
        ell(d,x+dx,238,13,15,WHITE,DARK,2); ell(d,x+dx+look*6,240,6,7,DARK)
    d.arc([x-18,248,x+18,274],20,160,fill=DARK,width=3)
    for s_ in (-1,1):
        a=1 if (look*s_)>0 else 0.0
        col=ORG if a else (200,200,210)
        d.polygon([(x+s_*92,238),(x+s_*66,218),(x+s_*66,258)],fill=col,outline=DARK,width=2)
def sc_steps(c):
    t=c.t; im,d=bg("cream")
    label(d,"QUA ĐƯỜNG: 3 BƯỚC",(30,150,65),40)
    cur=2 if said(c,4) else 1 if said(c,2) else 0
    if said(c,7): cur=-1
    for i,(x,ttl,ix) in enumerate([(175,"NẮM TAY",0),(480,"ĐỢI ĐÈN",2),(785,"NHÌN HAI BÊN",4)]):
        p=pop(t,c.lt[ix])
        if p<=0: continue
        if cur==i or (cur==-1 and int(t*2.5)%3==i): rr(d,[x-148,102,x+148,434],30,ORG)
        card(d,x,268,280,316,WHITE,p)
        if p<0.98: continue
        ell(d,x-108,142,28,28,PUR,DARK,3); text_c(d,(x-108,142),str(i+1),32,WHITE,DARK,2)
        if i==0: step_hands(d,x,t)
        elif i==1: step_wait(d,x,t,said(c,3) and t>c.lt[3]+c.ld[3]*0.55)
        else: step_look(d,x,t)
        text_c(d,(x,402),ttl,28,DARK,WHITE,0)
    return im,d
def sc_cross(c):
    t=c.t; im,d=bg("street"); clouds(d,t,25)
    green=said(c,2)
    ped_light(d,640,130,green,0.9,pole=True,t=t)
    police(d,215,305,0.85,0.5,0,1,lights=False); bip_(d,760,398,1.15,t,0,-1,talking(c,"b"))
    ys=465.0; walk=False
    pos=[405,366,327,288,249]
    prev=465
    for k in range(5):
        a=c.lt[4+k]-0.25
        if t>=a:
            f=min(1,(t-a)/0.7); ys=prev+(pos[k]-prev)*f; walk=f<1
        prev=pos[k]
    a=c.lt[9]-0.6
    if t>=a:
        f=min(1,(t-a)/0.9); ys=249+(212-249)*f; walk=f<1
    sc=0.62+0.33*max(0,min(1,(ys-212)/253))
    mom(d,510,ys,sc*0.95,t,talking(c,"m"),walk); na(d,450,ys,sc,t,walk=walk)
    hand(d,(466,ys-66*sc),(491,ys-80*sc))
    n=sum(1 for k in range(5) if said(c,4+k))
    if n and not said(c,9): text_c(d,(860,150),str(n),110,RD,WHITE,8)
    label(d,"CÙNG QUA ĐƯỜNG",(30,150,65),34,y=40,cx=240)
    if said(c,9): confetti(d,t,24)
    return im,d
def sc_police(c):
    t=c.t; im,d=side(t); tree(d,900,398)
    x,mv=approach(t,0,3,1150,690)
    police(d,x,G,1.5,t,6 if mv else 0,-1,lights=True)
    bip_(d,150,G,1.25,t,0,1,talking(c,"b"))
    mom(d,330,G,1.0,t); na(d,420,G,1.05,t)
    bac_den(d,890,t,"r",talking(c,"d"),s=0.7,base=400)
    label(d,"CHÚ CẢNH SÁT KHEN",(40,90,200),38,cx=420)
    if said(c,2):
        for i,(tx,xx) in enumerate([("NA ĐI ĐÚNG LUẬT",250),("BÍP DỪNG ĐÚNG VẠCH",610)]):
            p=pop(t,c.lt[2]+i*1.6)
            if p>0: card(d,xx,170,320,70,WHITE,p); text_c(d,(xx,170),tx,int(24*p) or 1,(30,120,60),WHITE,0); star(d,xx,118,30*min(1,p),YE,t)
    return im,d
def vignette(d,i,t):
    d.rectangle([222,315,738,388],fill=(214,205,195))
    if i==0:
        d.rectangle([222,315,738,388],fill=(86,90,106))
        for k in range(8): d.rectangle([240+k*64,322,270+k*64,384],fill=(245,245,245))
        x=330+((t*30)%200); mom(d,x,372,1.0,t,walk=True); na(d,x+75,372,1.05,t,walk=True); hand(d,(x+22,295),(x+58,305))
        ped_light(d,690,215,True,1.0,t=t)
    elif i==1:
        d.rectangle([222,315,738,388],fill=(86,90,106))
        for k in range(8): d.rectangle([240+k*64,322,270+k*64,384],fill=(245,245,245))
        x=300+((t*110)%280); na(d,x,372,1.2,t*2,walk=True)
        for k in range(3): d.line([(x-75,290+k*24),(x-40,290+k*24)],fill=DARK,width=4)
        ped_light(d,690,215,False,1.0,t=t)
    elif i==2:
        d.rectangle([222,315,738,388],fill=(86,90,106))
        for x in range(240,700,110): d.rectangle([x,348,x+55,356],fill=(250,235,130))
        kid(d,360,372,1.3,t)
        bx=470+math.sin(t*3)*30; by=340-abs(math.sin(t*4))*60; ell(d,bx,by,24,24,WHITE,DARK,3); ell(d,bx,by,9,9,DARK)
        dump(d,650,372,0.75,t,speed=0,dirn=-1)
    else:
        d.rectangle([222,372,738,388],fill=(86,90,106))
        na(d,430,358,1.35,t); ped_light(d,560,240,False,1.1,t=t); tree(d,290,360,1.1)
def sc_tf(c):
    t=c.t; im,d=bg("blue")
    label(d,"ĐÚNG HAY SAI?",PUR,44)
    cur=None
    for i,q in enumerate([1,3,5,7]):
        if said(c,q): cur=(i,q)
    if cur is None:
        bip_(d,480,380,2.0,t,0,1,talking(c,"b")); check(d,240,220,1,True); check(d,720,220,1,False); return im,d
    i,q=cur
    rr(d,[210,95,750,400],30,WHITE,DARK,4)
    vignette(d,i,t)
    bip_(d,95,450,0.95,t,0,1,False)
    if said(c,q+1):
        p=pop(t,c.lt[q+1]); ok=i in (0,3)
        check(d,800,170,1.3*p,ok); text_c(d,(815,290),"ĐÚNG" if ok else "SAI",int(52*p) or 1,GR if ok else RD,WHITE,6)
    else: text_c(d,(830,210),"?",int(150+14*math.sin(t*8)),YE,DARK,8)
    return im,d
VERSE={1:"r",2:"y",3:"g",4:"all",5:"walk",6:"walk",7:"walk",8:"all",10:"r",11:"y",12:"g",13:"all"}
def sc_song(c):
    t=c.t; im,d=side(t)
    cur=None
    for i in VERSE:
        if said(c,i): cur=i
    key=VERSE.get(cur)
    hop=lambda ph: abs(math.sin(t*5.5+ph))*16
    bac_den(d,820,t,key if key in ("r","y","g") else None,False,s=0.95,base=430-hop(0)*0.4,blink_all=key=="all")
    bip_(d,140,G-hop(0),1.3,t,0,1,talking(c,"b") or talking(c,"n"))
    police(d,640,G-hop(1.6),0.9,t,0,-1)
    mom(d,330,G-hop(0.8),0.95,t,talking(c,"n")); na(d,430,G-hop(2.4),1.1,t)
    for i in range(7):
        x=(i*150+t*70)%1010-30; y=130+34*math.sin(t*3+i)
        col=[RD,YE,GR,PUR][i%4]
        ell(d,x,y,13,10,col,DARK,2); d.line([(x+12,y),(x+12,y-40),(x+26,y-32)],fill=col,width=5)
    label(d,"BÀI VÈ ĐÈN GIAO THÔNG",PINK,38,cx=420)
    big={"r":("ĐÈN ĐỎ: DỪNG!",RD),"y":("ĐÈN VÀNG: CHẬM!",(225,160,0)),"g":("ĐÈN XANH: ĐI!",(30,150,65)),"walk":("NẮM TAY QUA ĐƯỜNG",PUR),"all":("AN TOÀN VUI VẺ!",PINK)}.get(key)
    if big:
        card(d,420,220,520,90,big[1]); text_c(d,(420,220),big[0],int(40+3*math.sin(t*11)),WHITE,DARK,4)
    return im,d
def helmet(d,x,y,s=1):
    d.pieslice([x-40*s,y-38*s,x+40*s,y+38*s],180,360,fill=RD,outline=DARK,width=3)
    d.rounded_rectangle([x-46*s,y-4*s,x+50*s,y+8*s],6*s,fill=(190,30,30),outline=DARK,width=2)
    d.arc([x-26*s,y-28*s,x+4*s,y],190,270,fill=WHITE,width=6*s)
def sc_parents(c):
    t=c.t; im,d=bg("mint")
    label(d,"BỐ MẸ CÙNG BÉ",(30,150,65),42)
    mom(d,105,455,1.7,t,talking(c,"m")); na(d,860,455,1.7,t)
    for i,(tx,ix) in enumerate([("LÀM GƯƠNG CHO CON",0),("HỎI CON: ĐÈN MÀU GÌ?",1),("DỪNG ĐÈN ĐỎ · ĐỘI MŨ BẢO HIỂM",2),("LUÔN DẮT CON QUA ĐƯỜNG",3)]):
        p=pop(t,c.lt[ix])
        if p<=0: continue
        y=135+i*86; card(d,490,y,540,70,WHITE,p)
        if p>0.9:
            check(d,255,y,0.42,True); text_c(d,(510,y),tx,23,DARK,WHITE,0)
    return im,d
def sc_quiz(c):
    t=c.t; im,d=bg("pink")
    label(d,"ĐỐ VUI CUỐI CÙNG",PUR,42)
    for i,(q,a,col,qi) in enumerate([("ĐÈN ĐỎ THÌ LÀM GÌ?","DỪNG LẠI",RD,0),("ĐÈN XANH THÌ LÀM GÌ?","ĐƯỢC ĐI",(30,150,65),2),("QUA ĐƯỜNG NẮM TAY AI?","NGƯỜI LỚN",PUR,4)]):
        y=140+i*105
        pq=pop(t,c.lt[qi])
        if pq>0: card(d,345,y,450,82,WHITE,pq); text_c(d,(345,y),q,int(26*pq) or 1,DARK,WHITE,0)
        pa=pop(t,c.lt[qi+1])
        if pa>0: card(d,720,y,260,82,col,pa); text_c(d,(720,y),a,int(32*pa) or 1,WHITE,DARK,3)
    bip_(d,880,452,0.9,t,0,-1,talking(c,"b"))
    if said(c,6): confetti(d,t); text_c(d,(480,440),"100 ĐIỂM!",54,YE,DARK,7)
    return im,d
def sc_bye(c):
    t=c.t; im,d=side(t)
    bac_den(d,850,t,"g",talking(c,"d"),s=0.95)
    bip_(d,140,G,1.35,t,0,1,talking(c,"b")); mom(d,640,G,0.95,t); na(d,720,G,1.05,t)
    label(d,"ĐĂNG KÝ KÊNH XE CỦA CHÍP",RD,34,cx=420)
    p=pop(t,c.lt[2])
    if p>0:
        a=math.sin(t*9)*0.25*(1 if (t*1.5)%2<1 else 0.2); cx,cy=400,235
        pts=[(cx-55,cy+36),(cx-42,cy-36),(cx,cy-66),(cx+42,cy-36),(cx+55,cy+36)]
        d.polygon([(x+a*(cy-y)*0.6,y) for x,y in pts],fill=YEL,outline=DARK,width=3)
        ell(d,cx,cy+52,17,14,YEL,DARK,2)
        rr(d,[cx-130,310,cx+130,375],28,RD,DARK,3); text_c(d,(cx,342),"ĐĂNG KÝ",38,WHITE,DARK,3)
    return im,d
FN={k[3:]:v for k,v in globals().items() if k.startswith("sc_")}
def caption(d,c):
    txt=None
    for i,(a,b) in enumerate(zip(c.lt,c.ld)):
        if a-0.1<=c.t<=a+b+0.6: txt=LINES[c.sid][i]
    if not txt: return
    f=font(23); lines=[]; cur=""
    for w in txt.split():
        if d.textlength((cur+" "+w).strip(),font=f)>840: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    h=31*len(lines)+14; top=540-h-9
    rr(d,[50,top,910,531],16,WHITE,DARK,2)
    for i,l in enumerate(lines): d.text((480,top+7+16+i*31),l,font=f,fill=DARK,anchor="mm")
def frame(sid,t,T,lt,ld):
    c=C(sid,t,T,lt,ld)
    im,d=FN[sid](c)
    caption(d,c)
    return im
