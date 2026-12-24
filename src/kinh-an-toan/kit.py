import math, random
from engine import *
from art import wheel, star
def truck_side(d,x,y,t,s=1,spin=0,sig=None,col=(46,170,120)):
    """mặt bên, đầu xe quay sang PHẢI, x=giữa xe, y=mặt đường"""
    X=lambda v:x+v*s; Y=lambda v:y+v*s
    d.ellipse([X(-240),Y(-8),X(240),Y(10)],fill=(15,20,35))
    d.rounded_rectangle([X(-235),Y(-200),X(85),Y(-52)],10*s,fill=(225,230,240),outline=DARK,width=3)
    for k in range(6): d.line([(X(-205+k*52),Y(-190)),(X(-205+k*52),Y(-62))],fill=(170,180,198),width=3)
    d.rectangle([X(-230),Y(-55),X(225),Y(-38)],fill=(60,66,82))
    d.polygon([(X(100),Y(-40)),(X(100),Y(-190)),(X(185),Y(-190)),(X(228),Y(-115)),(X(232),Y(-40))],fill=col,outline=DARK,width=3)
    d.polygon([(X(130),Y(-176)),(X(178),Y(-176)),(X(212),Y(-116)),(X(130),Y(-116))],fill=(195,234,255),outline=DARK,width=2)
    ell(d,X(165),Y(-132),13*s,15*s,SKIN,DARK,1)
    ell(d,X(224),Y(-68),6*s,9*s,YE)
    d.line([(X(212),Y(-150)),(X(246),Y(-160))],fill=DARK,width=4*s); d.rounded_rectangle([X(238),Y(-176),X(254),Y(-136)],4*s,fill=(60,66,82),outline=DARK,width=2)
    for wx in (-180,-115,165): 
        ell(d,X(wx),Y(-30),36*s,36*s,BLACK); wheel(d,X(wx),Y(-30),29*s,t,spin)
    if sig is not None and int(t*3.5)%2==0:
        ell(d,X(sig),Y(-60),12*s,12*s,(255,150,20),WHITE,2)
def bike_side(d,x,y,t,s=1,spin=0,col=RD,helm=YE):
    X=lambda v:x+v*s; Y=lambda v:y+v*s
    for wx in (-34,34): ell(d,X(wx),Y(-18),19*s,19*s,BLACK); wheel(d,X(wx),Y(-18),14*s,t,spin)
    d.polygon([(X(-40),Y(-42)),(X(20),Y(-44)),(X(34),Y(-22)),(X(-18),Y(-20))],fill=col,outline=DARK,width=2)
    d.line([(X(34),Y(-20)),(X(24),Y(-68))],fill=DARK,width=5*s)
    d.line([(X(-8),Y(-46)),(X(-2),Y(-86))],fill=(60,90,180),width=17*s)
    d.line([(X(-8),Y(-46)),(X(14),Y(-28))],fill=NAVY2,width=9*s)
    d.line([(X(-2),Y(-78)),(X(24),Y(-66))],fill=(60,90,180),width=8*s)
    ell(d,X(2),Y(-103),18*s,18*s,SKIN,DARK,2); d.pieslice([X(-18),Y(-126),X(22),Y(-88)],180,360,fill=helm,outline=DARK,width=2)
def truck_top(d,x,y,ang=0,s=1,col=(46,170,120)):
    """nhìn từ trên, đầu xe hướng LÊN khi ang=0; (x,y)=tâm"""
    def R(px,py):
        c,sn=math.cos(ang),math.sin(ang); px*=s; py*=s
        return (x+px*c-py*sn, y+px*sn+py*c)
    def poly(x0,y0,x1,y1,f): d.polygon([R(x0,y0),R(x1,y0),R(x1,y1),R(x0,y1)],fill=f,outline=DARK,width=2)
    poly(-42,-45,42,140,(225,230,240))
    poly(-40,-110,40,-52,col); poly(-32,-104,32,-88,(195,234,255))
    for sg in (-1,1): poly(sg*40,-96,sg*58,-84,(60,66,82))
def bike_top(d,x,y,ang=0,s=1,col=RD):
    c,sn=math.cos(ang),math.sin(ang)
    R=lambda px,py:(x+(px*c-py*sn)*s, y+(px*sn+py*c)*s)
    d.line([R(0,-24),R(0,24)],fill=BLACK,width=10*s)
    d.line([R(-13,-14),R(13,-14)],fill=DARK,width=5*s)
    d.polygon([R(-8,-10),R(8,-10),R(10,16),R(-10,16)],fill=col,outline=DARK)
    ell(d,*R(0,2),10*s,10*s,YE,DARK,2)
def road_side(d,y=420,t=0,move=0):
    d.rectangle([0,y,960,540],fill=(86,90,106)); d.rectangle([0,y-6,960,y+2],fill=(225,228,235))
    for k in range(-1,9): d.rectangle([k*130-(t*move)%130,y+55,k*130-(t*move)%130+70,y+64],fill=(250,235,130))
def tag(d,x,y,s,p,col=YE,fc=NAVY,size=34):
    if p<=0.02: return
    y=max(y,103)
    w=min(880,d.textlength(s,font=font(size))+52)
    card(d,x,y,w,size+30,col,p); txt(d,x,y-1,s,size*p,fc,maxw=w-30)
def cone(d,a,b,c_,t):
    d.polygon([a,b,c_],fill=(255,110,110) if int(t*3)%2 else (240,80,80))


# ---------- dùng chung cho hai tập mới ----------
def v_big(d,c,s,sub=None):
    if sub is None: big(d,c.p,s,y=250,size=110)
    else:
        big(d,c.p,s,y=205,size=120); tag(d,480,345,sub,pop(c.p,0.25),WHITE,NAVY,36)
def v_list(d,c,title,items,n,mark="num"):
    tag(d,620,100,title,1,YE,NAVY,32)
    checklist(d,c.p,list(items),n,col=RD if mark=="x" else GR,gap=(50 if len(items)>=6 else 58),y0=(150 if len(items)>=6 else 168),x0=170,w=700,mark=mark)
def v_quiz(d,c,q_,a):
    card(d,480,200,760,200,WHITE,pop(c.p) if a is None else 1)
    txt(d,480,200,q_,44,NAVY,maxw=710)
    if a: tag(d,480,370,a,pop(c.p),GR,WHITE,52)
    else:
        for k in range(3): ell(d,420+k*60,370,13+4*math.sin(c.t*6-k),13+4*math.sin(c.t*6-k),YE,DARK,2)
def v_ask(d,c,s):
    card(d,480,235,700,220,WHITE,pop(c.p))
    d.polygon([(330,340),(380,340),(310,400)],fill=WHITE)
    txt(d,480,205,s,46,NAVY,maxw=640); txt(d,480,275,"Bình luận bên dưới nhé!",32,GRAY)
def v_bye(d,c):
    txt(d,480,140,"XE CỦA CHÍP",96*pop(c.p),YE,7)
    tag(d,480,265,"ĐĂNG KÝ KÊNH",pop(c.p,0.4),RD,WHITE,52)
    q=pop(c.p,0.8)
    if q>0:
        x,y=480,385; a=math.sin(c.t*10)*6
        d.pieslice([x-36*q+a,y-40*q,x+36*q+a,y+32*q],180,360,fill=YE)
        d.rectangle([x-36*q+a,y-5,x+36*q+a,y+22*q],fill=YE)
        d.rounded_rectangle([x-48*q+a,y+18*q,x+48*q+a,y+32*q],7,fill=YE)
        ell(d,x-a,y+42*q,11*q,11*q,YE)
