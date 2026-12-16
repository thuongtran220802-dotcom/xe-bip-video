"""Bộ dựng 2D phẳng cho người lớn: toạ độ logic 960x540 vẽ ra 1920x1080."""
import math, random
from PIL import Image, ImageDraw
from art import font, wheel, ell, rr, DARK, WHITE
K=2
NAVY=(18,28,52); NAVY2=(30,44,76); YE=(255,204,30); RD=(236,66,66); GR=(46,200,120); BL=(60,150,255)
ORG=(255,140,40); CREAM=(250,246,235); GRAY=(120,132,150); SKIN=(255,210,170); BLACK=(28,28,34)

class D2:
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
        s.d.text((xy[0]*K,xy[1]*K),t,font=globals()["font"](font.size*K),fill=fill,anchor=anchor,stroke_width=int(stroke_width*K),stroke_fill=stroke_fill)
    def textlength(s,t,font=None): return s.d.textlength(t,font=globals()["font"](font.size*K))/K

def txt(d,x,y,s,size,fill=WHITE,sw=0,stroke=NAVY,maxw=900,anchor="mm"):
    size=int(size)
    if size<4: return
    w=d.textlength(s,font=font(size))
    if w>maxw: size=int(size*maxw/w)
    d.text((x,y),s,font=font(size),fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=stroke)
def ease(p): p=min(1,max(0,p)); return 1-(1-p)**3
def pop(p,delay=0,dur=0.35):
    q=min(1,max(0,(p-delay)/dur)); return 0 if q<=0 else q*(1+0.18*math.sin(q*math.pi))

_bg={}
def bg(theme,t):
    if theme not in _bg:
        c0,c1={"navy":((16,24,46),(34,52,92)),"cream":((253,249,238),(244,233,208)),
               "sky":((140,205,255),(222,242,255)),"red":((70,16,26),(128,32,40)),
               "green":((12,58,52),(24,100,84))}[theme]
        im=Image.new("RGB",(1920,1080)); d=ImageDraw.Draw(im)
        for y in range(0,1080,4):
            q=y/1080; d.rectangle([0,y,1920,y+4],fill=tuple(int(a+(b-a)*q) for a,b in zip(c0,c1)))
        dot=tuple(max(0,v-14) for v in c1) if theme in("cream","sky") else tuple(v+14 for v in c0)
        for x in range(40,1920,110):
            for y in range(40,1080,110): d.ellipse([x-4,y-4,x+4,y+4],fill=dot)
        _bg[theme]=im
    im=_bg[theme].copy(); return im,D2(ImageDraw.Draw(im))

def host(d,t,talk,x=78,y=524,s=0.72):
    """xe Bíp dẫn chuyện, góc trái dưới"""
    y+=math.sin(t*3)*1.2
    X=lambda v:x+v*s; Y=lambda v:y+v*s
    d.ellipse([X(-78),Y(-8),X(78),Y(8)],fill=(20,24,36))
    d.polygon([(X(-42),Y(-60)),(X(-24),Y(-106)),(X(30),Y(-106)),(X(58),Y(-58))],fill=BL,outline=DARK,width=2)
    d.polygon([(X(-30),Y(-64)),(X(-18),Y(-97)),(X(25),Y(-97)),(X(45),Y(-62))],fill=(195,234,255))
    d.rounded_rectangle([X(-80),Y(-66),X(80),Y(-18)],18*s,fill=BL,outline=DARK,width=2)
    bl=(t*1.3)%4<0.12
    for ex in (-10,18):
        ell(d,X(ex),Y(-80),10*s,2*s if bl else 12*s,WHITE,DARK,2)
        if not bl: ell(d,X(ex)+2,Y(-79),5*s,6*s,DARK)
    if talk and int(t*8)%2==0: ell(d,X(40),Y(-36),11*s,9*s,(110,25,35),DARK,2)
    else: d.arc([X(24),Y(-52),X(56),Y(-28)],20,160,fill=DARK,width=3*s)
    ell(d,X(74),Y(-46),5*s,7*s,YE)
    for wx in (-46,46): wheel(d,X(wx),Y(-16),17*s,t,0)

def caption(d,s):
    f=font(23); lines=[]; cur=""
    for w in s.split():
        if d.textlength((cur+" "+w).strip(),font=f)>740: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    h=28*len(lines)+14; top=532-h
    d.rounded_rectangle([160,top,940,532],14,fill=(255,255,255),outline=DARK,width=2)
    for i,l in enumerate(lines): d.text((550,top+21+i*28),l,font=f,fill=DARK,anchor="mm")

def header(d,label,prog):
    if label:
        w=d.textlength(label,font=font(24))+44
        d.rounded_rectangle([24,18,24+w,62],22,fill=YE,outline=DARK,width=2)
        txt(d,24+w/2,39,label,24,NAVY)
    d.rectangle([0,0,960*prog,6],fill=YE)

# ---------- hình dùng chung ----------
def big(d,p,s,sub=None,col=YE,y=200,size=130,theme_dark=True):
    q=pop(p)
    txt(d,480,y,s,size*q,col,6,NAVY if col!=NAVY else WHITE)
    if sub: txt(d,480,y+size*0.72,sub,38*pop(p,0.25),WHITE if theme_dark else NAVY,3 if theme_dark else 0)
def card(d,cx,cy,w,h,col,p=1,outline=DARK):
    if p<=0.02: return
    d.rounded_rectangle([cx-w*p/2,cy-h*p/2,cx+w*p/2,cy+h*p/2],22*p,fill=col,outline=outline,width=3)
def checklist(d,p,items,n,col=GR,y0=118,gap=66,x0=150,w=660,mark="num"):
    """hiện n mục đầu; mục mới nhất trượt vào"""
    for i in range(min(n,len(items))):
        q=ease(p/0.4) if i==n-1 else 1
        x=x0-(1-q)*700; y=y0+i*gap
        d.rounded_rectangle([x,y-27,x+w,y+27],18,fill=WHITE,outline=DARK,width=2)
        ell(d,x+32,y,21,21,col,DARK,2)
        if mark=="num": txt(d,x+32,y-1,str(i+1),26,WHITE,2)
        elif mark=="x":
            for a in (-1,1): d.line([(x+23,y-9*a),(x+41,y+9*a)],fill=WHITE,width=6)
        else: d.line([(x+22,y),(x+29,y+8),(x+43,y-9)],fill=WHITE,width=6)
        txt(d,x+68,y-1,items[i],29,NAVY,maxw=w-84,anchor="lm")
def sun(d,x,y,r,t,col=(255,196,40)):
    for k in range(12):
        a=k*math.pi/6+t*0.5
        d.line([(x+r*1.3*math.cos(a),y+r*1.3*math.sin(a)),(x+r*1.75*math.cos(a),y+r*1.75*math.sin(a))],fill=col,width=r*0.16)
    ell(d,x,y,r,r,col,DARK,2)
def person(d,x,y,s=1,col=ORG,t=0,shock=False,helmet=False):
    d.line([(x-10*s,y-40*s),(x-12*s,y)],fill=NAVY2,width=10*s); d.line([(x+10*s,y-40*s),(x+12*s,y)],fill=NAVY2,width=10*s)
    d.rounded_rectangle([x-24*s,y-100*s,x+24*s,y-36*s],14*s,fill=col,outline=DARK,width=2)
    ell(d,x,y-126*s,26*s,27*s,SKIN,DARK,2)
    d.pieslice([x-28*s,y-156*s,x+28*s,y-116*s],180,360,fill=YE if helmet else (50,35,30),outline=DARK,width=2)
    for e in (-9,9): ell(d,x+e*s,y-124*s,3.2*s,4.5*s if shock else 3.5*s,DARK)
    if shock: ell(d,x,y-110*s,5*s,7*s,(120,30,40))
    else: d.arc([x-9*s,y-124*s,x+9*s,y-107*s],20,160,fill=DARK,width=2*s)
class Ctx:
    def __init__(s,t,p,n,gt): s.t,s.p,s.n,s.gt=t,p,n,gt   # t: trong cảnh, p: từ lúc hình xuất hiện, n: số câu đã nói với hình này
