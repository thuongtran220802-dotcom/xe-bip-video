import math
from common import *
import random
from common import _new,_bg

def clamp(v): return max(0.0,min(1.0,v))
def ease(t,t0,dur): p=clamp((t-t0)/dur); return p*p*(3-2*p)
def done(c,i): return c.t>=c.lt[i]+c.ld[i]
def idx(c):
    n=-1
    for i,a in enumerate(c.lt):
        if c.t>=a: n=i
    return n
RED_=(232,52,52); BLU=(40,130,235); GRN=(45,180,90); NAVY=(30,70,170)

# ---------- chữ cái vẽ bằng nét ----------
def _arc(cx,cy,rx,ry,a0,a1,n=24):
    return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
STROKES={
 "A":[[(0,-.5),(-.38,.5)],[(0,-.5),(.38,.5)],[(-.22,.14),(.22,.14)]],
 "B":[[(-.28,-.5),(-.28,.5)],
      [(-.28,-.5),(.04,-.5)]+_arc(.04,-.25,.25,.25,-90,90)+[(-.28,0)],
      [(-.28,0),(.08,0)]+_arc(.08,.25,.28,.25,-90,90)+[(-.28,.5)]],
 "C":[_arc(0.04,0,.40,.50,-42,-318,40)],
}
def _seg(pts,p):
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; need=sum(L)*p; out=[pts[0]]
    for (a,b),l in zip(zip(pts,pts[1:]),L):
        if need>=l: out.append(b); need-=l
        else:
            if l: out.append((a[0]+(b[0]-a[0])*need/l,a[1]+(b[1]-a[1])*need/l))
            break
    return out
def _poly(d,pts,w,col):
    d.line(pts,fill=col,width=w)
    for x,y in (pts[0],pts[-1]): ell(d,x,y,w/2,w/2,col)
def letter(d,ch,cx,cy,h,col,prog=None,w=None,edge=True):
    """prog = list tiến độ từng nét (0..1); None = đủ"""
    w=w or h*0.15
    st=[[(cx+x*h,cy+y*h) for x,y in s] for s in STROKES[ch]]
    prog=prog or [1]*len(st)
    parts=[_seg(s,p) for s,p in zip(st,prog) if p>0.01]
    if edge:
        for q in parts: _poly(d,q,w+max(4,h*0.045),DARK)
    for q in parts: _poly(d,q,w,col)
    return parts
TILE={"A":RED_,"B":BLU,"C":GRN}
def tile(d,ch,cx,cy,s,p=1,hl=False,dim=False):
    s*=p
    if s<=0.05: return
    if hl:
        r=s*0.72+5*math.sin(p*9)
        rr(d,[cx-r,cy-r,cx+r,cy+r],r*0.35,YE,DARK,3)
    rr(d,[cx-s/2,cy-s/2,cx+s/2,cy+s/2],s*0.2,(215,215,220) if dim else WHITE,DARK,3)
    letter(d,ch,cx,cy,s*0.66,(165,165,175) if dim else TILE[ch])

# ---------- xe đua ----------
def racer(d,x,y,s,t,col,num,speed=0,talk=False,helmet=True,sad=False,flat=0.0):
    """(x,y)=giữa gầm xe trên mặt đường, quay sang phải"""
    X=lambda v:x+v*s
    y=y+(math.sin(t*14)*1.6*s if speed else math.sin(t*3)*0.8*s)
    Y=lambda v:y+v*s
    P=lambda pts:[(X(a),Y(b)) for a,b in pts]
    ell(d,x,y,100*s,8*s,(55,60,70))
    if speed:
        for k in range(3):
            o=((t*260+k*37)%60)
            d.line([(X(-118-o),Y(-66+k*18)),(X(-148-o),Y(-66+k*18))],fill=WHITE,width=4*s)
    # cánh gió
    d.line(P([(-82,-48),(-92,-86)]),fill=DARK,width=8*s)
    d.rounded_rectangle([X(-118),Y(-98),X(-68),Y(-84)],6*s,fill=YE,outline=DARK,width=2)
    # buồng lái
    d.polygon(P([(-48,-56),(-28,-106),(26,-106),(52,-54)]),fill=col,outline=DARK,width=2)
    d.polygon(P([(-37,-60),(-22,-99),(22,-99),(42,-58)]),fill=(195,234,255),outline=DARK,width=1)
    # thân
    d.polygon(P([(-96,-58),(-44,-64),(40,-62),(96,-44),(108,-24),(96,-16),(-96,-16),(-102,-36)]),fill=col,outline=DARK,width=3)
    d.polygon(P([(-96,-36),(104,-32),(106,-24),(-99,-25)]),fill=WHITE)
    eyes(d,X(2),Y(-80),s*0.95,1,blink=(t*1.3+num*.37)%4<0.12)
    if talk and int(t*7)%2==0: ell(d,X(30),Y(-46),9*s,8*s,(110,25,35),DARK,2)
    elif sad: d.arc([X(18),Y(-48),X(42),Y(-32)],200,340,fill=DARK,width=3.5*s)
    else: d.arc([X(15),Y(-61),X(45),Y(-39)],20,160,fill=DARK,width=3.5*s)
    ell(d,X(-6),Y(-40),16*s,15*s,WHITE,DARK,2)
    text_c(d,(X(-6),Y(-41)),str(num),int(24*s),DARK,WHITE,0)
    ell(d,X(100),Y(-34),5*s,6*s,(255,245,150),DARK,1)
    if helmet:
        d.pieslice([X(-34),Y(-134),X(30),Y(-80)],180,360,fill=WHITE if num!=1 else YE,outline=DARK,width=3)
        d.rectangle([X(-37),Y(-109),X(33),Y(-103)],fill=col,outline=DARK,width=1)
    for k,wx in enumerate((-62,62)):
        if flat>0 and k==0:
            ry=23-11*flat
            ell(d,X(wx),Y(-ry),(23+9*flat)*s,ry*s,(40,40,50))
            ell(d,X(wx),Y(-ry),12*s,min(11,ry*.6)*s,(200,200,210))
        else: wheel(d,X(wx),Y(-22),23*s,t,speed)
def bipr(d,x,y,s,t,**k): racer(d,x,y,s,t,BLU,1,**k)
def sam(d,x,y,s,t,**k): racer(d,x,y,s,t,RED_,2,**k)
def dau(d,x,y,s,t,**k): racer(d,x,y,s,t,GRN,3,**k)

# ---------- nền đường đua ----------
def make_stadium():
    im,d=_new(); 
    for y in range(0,300,3):
        d.rectangle([0,y,960,y+3],fill=(int(110+120*y/300),int(190+52*y/300),255))
    d.rectangle([0,205,960,335],fill=(150,160,190),outline=DARK,width=2)
    rnd=random.Random(5)
    cols=[(255,120,120),(255,210,80),(120,200,120),(120,170,255),(220,150,240),(255,170,90)]
    for row in range(4):
        d.rectangle([0,232+row*28,960,238+row*28],fill=(120,130,165))
        for k in range(36):
            x=14+k*27+(row%2)*13; y=222+row*28
            c=cols[rnd.randrange(6)]
            ell(d,x,y+10,9,9,c); ell(d,x,y-3,7,7,(255,215,175),DARK,1)
    d.polygon([(0,205),(960,205),(940,188),(20,188)],fill=(235,70,70),outline=DARK)
    d.rectangle([0,335,960,372],fill=(110,195,100))
    d.rectangle([0,372,960,540],fill=(86,90,108))
    return im
def track(t,scroll=0,clouds_=True,flags=True):
    if "stad" not in _bg: _bg["stad"]=make_stadium()
    im=_bg["stad"].copy(); d=D2(ImageDraw.Draw(im))
    if clouds_: sunny(d,t,880,70); clouds(d,t,45)
    if flags:
        for k in range(7):
            x=(k*160-scroll*0.35)%1120-80
            d.line([(x,188),(x,132)],fill=DARK,width=4)
            c=[RED_,YE,BLU,GRN][k%4]; w=math.sin(t*5+k)*5
            d.polygon([(x,132),(x+38,141+w),(x,154)],fill=c,outline=DARK)
    off=scroll%80
    for k in range(-1,14):
        x=k*80-off
        d.rectangle([x,368,x+40,380],fill=(235,60,60)); d.rectangle([x+40,368,x+80,380],fill=WHITE)
    off=(scroll*1.3)%130
    for k in range(-1,9): d.rounded_rectangle([k*130-off,474,k*130-off+70,483],4,fill=(250,235,130))
    return im,d

def title(d,s,col=ORG,size=40,cx=480,y=46): label(d,s,col,size,y,cx)
def big_q(d,x,y,t,s=170):
    text_c(d,(x,y),"?",int(s+12*math.sin(t*7)),YE,DARK,9)
def word(d,cx,cy,txt,col,size=40,p=1):
    if p<=0.02: return
    w=d.textlength(txt,font=font(size))+56
    card(d,cx,cy,w,size+32,col,p)
    if p>0.6: text_c(d,(cx,cy-2),txt,size,WHITE,DARK,3)
def timer(d,c,i,cx,cy):
    """chấm đếm ngược trong khoảng nghỉ sau câu i"""
    a=c.lt[i]+c.ld[i]; b=c.lt[i+1] if i+1<len(c.lt) else a+3
    if a<=c.t<b:
        left=int((b-c.t)*4/max(0.1,b-a))+1
        for k in range(4): ell(d,cx+(k-1.5)*36,cy,13,13,YE if k<left else (200,200,205),DARK,2)

# ---------- đồ vật ----------
def house_a(d,x,y):
    d.rectangle([x-75,y,x+75,y+105],fill=(255,205,140),outline=DARK,width=3)
    d.polygon([(x-100,y+4),(x,y-105),(x+100,y+4)],fill=(225,80,70),outline=DARK,width=3)
    d.rectangle([x-20,y+45,x+20,y+105],fill=(150,95,50),outline=DARK,width=2)
def shirt(d,x,y,s=1):
    pts=[(-40,-70),(-95,-35),(-70,5),(-48,-10),(-48,80),(48,80),(48,-10),(70,5),(95,-35),(40,-70)]
    d.polygon([(x+a*s,y+b*s) for a,b in pts],fill=(255,110,160),outline=DARK,width=3)
    d.pieslice([x-30*s,y-95*s,x+30*s,y-48*s],0,180,fill=(255,225,190),outline=DARK,width=2)
    for k in range(3): ell(d,x,y-25*s+k*32*s,6*s,6*s,WHITE,DARK,2)
def ball(d,x,y,r,t):
    ell(d,x,y,r,r,WHITE,DARK,3)
    for k,c in enumerate([RED_,YE,BLU]):
        a=k*120+t*40
        d.pieslice([x-r,y-r,x+r,y+r],a,a+55,fill=c,outline=DARK,width=1)
    ell(d,x,y,r*.18,r*.18,WHITE,DARK,2)
def cow(d,x,y,s,t,moo=False):
    for dx in (-55,-25,25,55): d.rectangle([x+(dx-9)*s,y-40*s,x+(dx+9)*s,y],fill=WHITE,outline=DARK,width=2)
    ell(d,x,y-70*s,88*s,48*s,WHITE,DARK,3)
    for dx,dy,r in [(-45,-80,20),(10,-55,16),(20,-92,13)]: ell(d,x+dx*s,y+dy*s,r*s,r*.75*s,(60,55,60))
    hx,hy=x+85*s,y-115*s
    for sg in (-1,1):
        d.polygon([(hx+sg*18*s,hy-30*s),(hx+sg*36*s,hy-56*s),(hx+sg*30*s,hy-24*s)],fill=(240,220,160),outline=DARK)
        ell(d,hx+sg*44*s,hy-10*s,17*s,9*s,WHITE,DARK,2)
    ell(d,hx,hy,40*s,40*s,WHITE,DARK,3)
    for sg in (-1,1): ell(d,hx+sg*14*s,hy-12*s,6*s,8*s,DARK)
    ell(d,hx,hy+20*s,32*s,20*s,(255,170,175),DARK,3)
    for sg in (-1,1): ell(d,hx+sg*11*s,hy+16*s,4*s,5*s,(150,60,70))
    if moo: ell(d,hx,hy+30*s,10*s,7+2*math.sin(t*9),(120,30,40),DARK,2)
def fish(d,x,y,s,t):
    w=math.sin(t*8)*8*s
    d.polygon([(x-45*s,y),(x-90*s,y-32*s+w),(x-90*s,y+32*s+w)],fill=(255,150,40),outline=DARK,width=2)
    ell(d,x,y,58*s,36*s,(255,170,50),DARK,3)
    ell(d,x+28*s,y-9*s,10*s,10*s,WHITE,DARK,2); ell(d,x+30*s,y-9*s,4*s,4*s,DARK)
    d.arc([x+28*s,y+2*s,x+52*s,y+18*s],20,120,fill=DARK,width=3*s)
    for k in range(3): d.arc([x-30*s+k*17*s,y-14*s,x-10*s+k*17*s,y+14*s],-70,70,fill=(220,110,20),width=2*s)
def cup(d,x,y,s):
    d.arc([x+28*s,y-25*s,x+80*s,y+30*s],-90,90,fill=DARK,width=16*s)
    d.arc([x+28*s,y-25*s,x+80*s,y+30*s],-88,88,fill=(90,190,250),width=9*s)
    d.polygon([(x-50*s,y-55*s),(x+50*s,y-55*s),(x+38*s,y+60*s),(x-38*s,y+60*s)],fill=(90,190,250),outline=DARK,width=3)
    ell(d,x,y-55*s,50*s,12*s,WHITE,DARK,3)
def balloon(d,x,y,ch,col,p=1,hl=False):
    if p<=0.02: return
    d.line([(x,y+62*p),(x+6,y+100*p),(x-4,y+140*p)],fill=DARK,width=2)
    if hl: ell(d,x,y,66*p+6,76*p+6,YE,DARK,3)
    ell(d,x,y,58*p,68*p,col,DARK,3)
    d.polygon([(x-9*p,y+78*p),(x,y+66*p),(x+9*p,y+78*p)],fill=col,outline=DARK)
    ell(d,x,y,40*p,42*p,WHITE,DARK,2)
    letter(d,ch,x,y,52*p,TILE[ch])
def wheel_icon(d,x,y,r,t,p=1):
    if p<=0.02: return
    r*=p
    ell(d,x,y,r,r,(40,40,50),DARK,2); ell(d,x,y,r*.55,r*.55,(215,215,225),DARK,2)
    for k in range(5):
        a=k*2*math.pi/5+t*3; d.line([(x,y),(x+r*.5*math.cos(a),y+r*.5*math.sin(a))],fill=(110,110,125),width=4)
def steering(d,x,y,r,ang):
    ell(d,x,y,r,r,None,DARK,18); ell(d,x,y,r-4,r-4,None,(255,120,40),10)
    for k in (90,210,330):
        a=math.radians(k+ang); d.line([(x,y),(x+(r-10)*math.cos(a),y+(r-10)*math.sin(a))],fill=DARK,width=11)
    ell(d,x,y,18,18,YE,DARK,3)
    a=math.radians(-90+ang); ell(d,x+(r-9)*math.cos(a),y+(r-9)*math.sin(a),8,8,WHITE,DARK,2)
def arrow(d,x,y,dirn,col):
    d.polygon([(x-55*dirn,y-18),(x+10*dirn,y-18),(x+10*dirn,y-42),(x+62*dirn,y),(x+10*dirn,y+42),(x+10*dirn,y+18),(x-55*dirn,y+18)],fill=col,outline=DARK,width=3)
def checker(d,x0,y0,cols,rows,s):
    for i in range(cols):
        for j in range(rows):
            d.rectangle([x0+i*s,y0+j*s,x0+(i+1)*s,y0+(j+1)*s],fill=WHITE if (i+j)%2==0 else (35,35,45))
def medal(d,x,y,p,txt="★"):
    if p<=0.02: return
    d.polygon([(x-22*p,y-48*p),(x-6*p,y-48*p),(x+8*p,y-8*p),(x-8*p,y-8*p)],fill=RED_,outline=DARK)
    d.polygon([(x+22*p,y-48*p),(x+6*p,y-48*p),(x-8*p,y-8*p),(x+8*p,y-8*p)],fill=BLU,outline=DARK)
    ell(d,x,y+8*p,30*p,30*p,YE,DARK,3); star(d,x,y+8*p,18*p,WHITE)

# ---------- cảnh ----------
def sc_hook(c):
    t=c.t; im,d=track(t,0)
    if not said(c,2):
        x,mv=approach(t,0,1.0,-150,200); bipr(d,x,G,1.7,t,speed=1 if mv else 0,talk=talking(c,"b"))
        word(d,480,58,"CHỮ GÌ NHỌN NHƯ MÁI NHÀ?",RED_,38)
        house_a(d,590,205); big_q(d,800,230,t)
    else:
        p=pop(t,c.lt[2])
        rr(d,[475,100,765,390],40,WHITE,DARK,4); letter(d,"A",620,245,210*max(.1,min(1.1,p)),RED_)
        bipr(d,210,G,1.7,t,talk=talking(c,"b"))
        if said(c,3):
            word(d,480,52,"XE ĐUA BÍP TÌM CHỮ CÁI!",BLU,38,pop(t,c.lt[3]))
            tile(d,"B",840,190,96,pop(t,c.lt[3]+0.4)); tile(d,"C",850,310,96,pop(t,c.lt[3]+0.8))
        else: word(d,620,52,"CHỮ A!",RED_,48,p)
        confetti(d,t,22)
    return im,d
def sc_meet(c):
    t=c.t; im,d=track(t,0)
    bac_den(d,72,t,on="g",talk=talking(c,"g"),s=0.82,base=430)
    for i,(fn,sp,line,tx) in enumerate([(sam,"s",2,800),(dau,"d",3,570),(bipr,"b",4,320)]):
        x,mv=approach(t,c.lt[line]-1.0,1.0,1150,tx)
        if t>=c.lt[line]-1.0:
            fn(d,x,G,1.05,t,speed=1 if mv else 0,talk=talking(c,sp))
            if said(c,line) and not said(c,5):
                word(d,tx,285,{"s":"SẤM","d":"ĐẬU","b":"BÍP"}[sp],{"s":RED_,"d":GRN,"b":BLU}[sp],30,pop(t,c.lt[line]))
    title(d,"ĐƯỜNG ĐUA CHỮ CÁI",ORG,38)
    if said(c,6):
        for k,ch in enumerate("ABC"): tile(d,ch,350+k*150,170,110,pop(t,c.lt[6]+k*0.7))
    return im,d
def sc_ready(c):
    t=c.t; i=idx(c)
    im,d=bg("blue")
    d.rectangle([0,430,960,540],fill=(120,125,145))
    if i<=5:
        title(d,"ĐẾM BÁNH XE" if i>=1 else "KIỂM TRA XE",PUR,42)
        bipr(d,480,450,1.9,t,talk=talking(c,"b"),helmet=False)
        for k in range(4):
            if said(c,2+k):
                wheel_icon(d,180+k*200,150,52,t,pop(t,c.lt[2+k])); text_c(d,(180+k*200,230),str(k+1),46,RD,WHITE,7)
    elif i<=10:
        title(d,"ĐỘI MŨ BẢO HIỂM",RED_,42)
        bipr(d,170,440,1.3,t,talk=talking(c,"b"),helmet=True)
        dau(d,460,440,1.3,t,talk=talking(c,"d"),helmet=i>=7)
        sam(d,760,440,1.3,t,talk=talking(c,"s") or False,helmet=i>=10,sad=i==9)
        if i==9: check(d,760,180,1.0*pop(t,c.lt[9]),False)
        if i>=10: check(d,760,180,1.0*pop(t,c.lt[10]),True)
    else:
        title(d,"BÉ CŨNG ĐỘI MŨ NHÉ!",RED_,42)
        mom(d,360,440,1.5,t); kid(d,580,440,1.9,t)
        d.pieslice([580-48,440-240,580+48,440-168],180,360,fill=YE,outline=DARK,width=3)
        d.rectangle([580-52,440-207,580+52,440-200],fill=RED_,outline=DARK,width=1)
        check(d,760,240,1.2*pop(t,c.lt[11]+0.5),True)
    return im,d
def sc_start(c):
    t=c.t; im,d=track(t,0)
    st=None
    for i,k in [(0,"r"),(1,"y"),(2,"g"),(4,"r"),(5,"y"),(6,"g")]:
        if said(c,i): st=k
    bac_den(d,810,t,on=st,talk=talking(c,"g"),s=1.05,base=440)
    go=max(0,t-c.lt[6]-0.6)
    shake=math.sin(t*40)*2 if said(c,5) and not said(c,6) else 0
    for k,(fn,sp,x0,y,v) in enumerate([(dau,"d",170,398,330),(bipr,"b",330,438,420),(sam,"s",500,478,520)]):
        fn(d,x0+v*go*go*0.6+shake,y,0.95,t,speed=1 if go>0 else 0,talk=talking(c,sp))
    title(d,"ĐỢI ĐÈN XANH MỚI CHẠY",GRN,38,cx=420)
    if st and not said(c,7) and not (said(c,3) and not said(c,4)):
        word(d,380,160,{"r":"ĐỨNG YÊN","y":"CHUẨN BỊ","g":"XUẤT PHÁT!"}[st],{"r":RD,"y":ORG,"g":GR}[st],50)
    if said(c,3) and not said(c,4): steering(d,380,180,80,math.sin(t*2)*25)
    if said(c,7): confetti(d,t,20)
    return im,d
def racers_run(c,d,t,bump=0,order=(690,210,420),jump=0):
    j=lambda k: -abs(math.sin(t*7+k*1.3))*bump
    dau(d,order[1],400+j(2),0.85,t,speed=1,talk=talking(c,"d"))
    sam(d,order[0]+math.sin(t*1.1)*25,424+j(0),0.95,t,speed=1,talk=talking(c,"s"))
    bipr(d,order[2]+math.sin(t*.9+2)*20,470+j(1),1.15,t,speed=1,talk=talking(c,"b"))
def sc_run_a(c):
    t=c.t; im,d=track(t,t*330)
    title(d,"CHẶNG 1",ORG,40)
    if said(c,4):
        gx,_=approach(t,c.lt[4],3.0,1150,760)
        d.rectangle([gx-105,150,gx-89,430],fill=YE,outline=DARK,width=2); d.rectangle([gx+89,150,gx+105,430],fill=YE,outline=DARK,width=2)
        rr(d,[gx-120,100,gx+120,180],20,RED_,DARK,3)
    racers_run(c,d,t)
    if said(c,4):
        tile(d,"A",gx,140,100)
    for i,(dirn,txt) in [(2,(-1,"SANG TRÁI")),(3,(1,"SANG PHẢI"))]:
        if said(c,i) and not said(c,i+1):
            a=ease(t,c.lt[i]+0.6,0.8)*55*dirn
            steering(d,480,195,85,a); arrow(d,480+dirn*200,195,dirn,YE); word(d,480,312,txt,BLU,32)
    return im,d
def sc_cp_a(c):
    t=c.t; i=idx(c); im,d=bg("cream")
    title(d,"CHỮ A",RED_,46)
    tile(d,"A",230,235,270,max(.05,pop(t,c.lt[0])) if t<c.lt[0]+0.6 else 1)
    bipr(d,150,462,0.8,t,talk=talking(c,"b"))
    X,Y=670,250
    if i<=2:
        word(d,X,Y,"a!" if i>=1 else "A",RED_,int(120+8*math.sin(t*8)) if i>=1 else 110)
        if i>=1: timer(d,c,i,X,390)
    elif i==3:
        house_a(d,X,Y); letter(d,"A",X,Y+2,215,YE,w=13)
    elif i<=5: shirt(d,X,Y,1.35); word(d,X,405,"ÁO",PINK,42,pop(t,c.lt[4]))
    elif i<=7: kid(d,X,365,2.1,t); word(d,X,408,"ANH",BLU,42,pop(t,c.lt[6]))
    elif i==8: big_q(d,X,Y-20,t); timer(d,c,8,X,385)
    else:
        for k,(w,col) in enumerate([("BA",RED_),("BÀ",PUR),("LÁ",GRN),("HOA",ORG)]):
            word(d,570+(k%2)*220,190+(k//2)*130,w,col,54,pop(t,c.lt[9]+k*0.45))
    return im,d
def trace(c,ch,col,plan,cheer,head):
    """plan: [(câu, [chỉ số nét])]"""
    t=c.t; im,d=bg("blue"); title(d,head,col,40)
    rr(d,[290,95,670,458],36,WHITE,DARK,4)
    letter(d,ch,480,276,280,(222,226,236),w=50,edge=False)
    n=len(STROKES[ch]); prog=[0]*n; tip=None; cur=None
    for li,st in plan:
        for k in st:
            if said(c,li):
                prog[k]=ease(t,c.lt[li]+0.7,max(1.2,c.ld[li])); cur=(li,k)
    if cheer is not None and said(c,cheer): prog=[1]*n; cur=None
    parts=letter(d,ch,480,276,280,col,prog=prog,w=42,edge=False)
    if cur and parts:
        x,y=parts[-1][-1]
        ell(d,x,y,17+3*math.sin(t*9),17+3*math.sin(t*9),YE,DARK,3)
    # điểm bắt đầu nét
    for li,st in plan:
        if said(c,li) and not (cheer is not None and said(c,cheer)):
            k=st[0]; x,y=STROKES[ch][k][0]
            if prog[k]<0.05: ell(d,480+x*280,276+y*280,16,16,GR,DARK,3)
    kid(d,150,440,1.7,t)
    bipr(d,815,455,1.0,t,talk=talking(c,"b"))
    if cheer is not None and said(c,cheer): confetti(d,t,30)
    return im,d
def sc_trace_a(c): return trace(c,"A",RED_,[(1,[0]),(2,[1]),(3,[2])],4,"BÉ VIẾT CHỮ A")
def sc_trace_b(c): return trace(c,"B",BLU,[(1,[0]),(2,[1]),(3,[2])],4,"BÉ VIẾT CHỮ B")
def sc_trace_c(c):
    plan=[(1,[0])] 
    if said(c,2) and not said(c,3): plan=[(2,[0])]
    return trace(c,"C",GRN,plan,3,"BÉ VIẾT CHỮ C")
def sc_run_b(c):
    t=c.t; im,d=track(t,t*300)
    title(d,"CHẶNG 2",ORG,40)
    for k in range(5):
        x=(k*260-t*390)%1300-150
        ell(d,x,452,42,9,(55,58,70)); ell(d,x+110,500,34,8,(55,58,70))
    lead,_=approach(t,c.lt[3],2.5,640,860) if said(c,3) else (640,False)
    racers_run(c,d,t,bump=20,order=(lead,200,420))
    if said(c,2) and not said(c,3): word(d,480,190,"TƯNG! TƯNG! TƯNG!",PUR,int(42+4*math.sin(t*12)))
    if said(c,6):
        for k,(ch,col) in enumerate([("A",RED_),("B",BLU),("C",GRN)]):
            balloon(d,300+k*180,170+math.sin(t*2+k)*8,ch,col,pop(t,c.lt[6]+k*0.25))
    return im,d
def sc_cp_b(c):
    t=c.t; i=idx(c); im,d=side(t)
    title(d,"CHỮ B",BLU,46,cx=440)
    if i<=2:
        for k,(ch,col,x) in enumerate([("A",RED_,300),("B",BLU,520),("C",GRN,740)]):
            balloon(d,x,215+math.sin(t*2+k)*9,ch,col,1,hl=(ch=="B" and i>=2))
        if i==1: timer(d,c,1,520,385)
        if i>=2: confetti(d,t,22)
        bipr(d,110,G,1.0,t,talk=talking(c,"b"))
        if i==0: bac_den(d,880,t,talk=talking(c,"g"),s=0.8,on="g")
    else:
        tile(d,"B",200,235,250)
        bipr(d,130,462,0.8,t,talk=talking(c,"b"))
        X=660
        if i<=5:
            word(d,X,240,"bờ!" if i>=4 else "BỜ",BLU,int(120+8*math.sin(t*8)))
            if i>=4: timer(d,c,i,X,385)
        elif i==6:
            dau(d,800,G,0.9,t,talk=talking(c,"d")); ball(d,570,280-abs(math.sin(t*4))*70,62,t); word(d,570,390,"BÓNG",RED_,40)
        else:
            cow(d,630,385,1.45,t,moo=i>=9 or (i==8 and done(c,8)))
            word(d,455,400,"BÒ",BLU,44,pop(t,c.lt[7]))
            if i==8: timer(d,c,8,660,420)
            if i>=8: word(d,520,125,"ỤM BÒ!",ORG,44,pop(t,c.lt[8]+c.ld[8]))
    return im,d
def sc_help(c):
    t=c.t; i=idx(c); im,d=track(t,0)
    title(d,"GIÚP BẠN",RED_ if i<4 else GRN,42)
    inflate=(ease(t,c.lt[6]+c.ld[6]*0.6,1.5)*0.45+ease(t,c.lt[7]+c.ld[7]*0.6,1.5)*0.55)
    happy=i>=8
    sam(d,700,G,1.35,t,talk=talking(c,"s"),sad=not happy,flat=1-inflate)
    if i>=2:
        bx=approach(t,c.lt[4],1.6,160,290)[0] if said(c,4) else 160
        bipr(d,bx,G,1.15,t,talk=talking(c,"b"))
    if i>=5:
        x,mv=approach(t,c.lt[5]-0.5,1.6,-150,110)
        dau(d,x,402,0.85,t,speed=1 if mv else 0,talk=talking(c,"d"))
        wheel_icon(d,x+115,372,26,t,1 if i<6 else 0)
    if i==1 and t>c.lt[1]+1: word(d,700,190,"XÌ... LỐP RỒI!",RD,34,pop(t,c.lt[1]+1))
    if i==3:
        for x,txt,col in [(260,"CHẠY TIẾP",(150,150,160)),(600,"DỪNG LẠI GIÚP",GRN)]: word(d,x,180,txt,col,38,pop(t,c.lt[3]))
        big_q(d,432,278,t,100); timer(d,c,3,432,350)
    if i==4: word(d,430,180,"GIÚP BẠN!",GR,56,pop(t,c.lt[4])); check(d,660,180,0.9*pop(t,c.lt[4]+0.3),True)
    if i in (6,7):
        k=int(clamp((t-c.lt[i]-c.ld[i]*0.25)/(c.ld[i]*0.6))*3)
        for q,w in enumerate(["1","2","3"]):
            if q<=k: word(d,300+q*110,170,w,[RD,ORG,GR][q],64)
        if done(c,i): word(d,650,170,"PHÙÙ!",BLU,50)
        hx=455; press=abs(math.sin(t*6))*26
        d.line([(hx,372+press),(hx,420)],fill=DARK,width=9); d.line([(hx-28,372+press),(hx+28,372+press)],fill=DARK,width=11)
        rr(d,[hx-15,415,hx+15,455],6,ORG,DARK,3); d.line([(hx+15,448),(550,452),(610,425)],fill=DARK,width=6)
    if happy: confetti(d,t,22)
    return im,d
def bridge_bg(t):
    im,d=side(t,True)
    d.rectangle([0,385,960,540],fill=(80,165,235))
    for k in range(10):
        x=(k*110+t*30)%1100-60; y=470+(k%3)*22
        d.arc([x,y,x+50,y+20],200,340,fill=WHITE,width=3)
    d.rectangle([0,372,960,398],fill=(165,110,65),outline=DARK,width=2)
    for x in range(20,960,95): d.line([(x,398),(x,426)],fill=(130,85,45),width=12)
    return im,d
def sc_cp_c(c):
    t=c.t; i=idx(c); im,d=bridge_bg(t)
    title(d,"CHỮ C",GRN,46,cx=440)
    tile(d,"C",200,225,220)
    bipr(d,110,396,0.75,t,talk=talking(c,"b"))
    if i<=4:
        sam(d,720,396,0.95,t,talk=talking(c,"s")); dau(d,480,396,0.85,t)
        if i in (1,2,3):
            word(d,620,190,"cờ!" if i>=2 else "CỜ",GRN,int(108+8*math.sin(t*8)))
            if i>=2: timer(d,c,i,620,295)
        if i==4:
            letter(d,"C",630,205,180,YE)
            for sx in (610,660): ell(d,sx,175,9,11,DARK)
    elif i==5: fish(d,620,455-abs(math.sin(t*2.2))*70,1.3,t); word(d,620,170,"CÁ",ORG,60,pop(t,c.lt[5]))
    elif i==6: tree(d,650,372,2.2); word(d,850,230,"CÂY",GRN,56,pop(t,c.lt[6]))
    else:
        cup(d,620,290,1.5)
        if i==7: big_q(d,800,220,t); timer(d,c,7,800,320)
        else: word(d,640,140,"CỐC",BLU,60,pop(t,c.lt[8])); tile(d,"C",865,265,120,pop(t,c.lt[8]))
    return im,d
def sc_game(c):
    t=c.t; i=idx(c); im,d=bg("mint")
    title(d,"TRÒ CHƠI TÌM CHỮ",PUR,40)
    ans={3:"B",5:"A",7:"C",9:"C",11:"B"}
    hit=ans.get(i)
    for k,ch in enumerate("ABC"):
        tile(d,ch,250+k*230,210,160,1,hl=(hit==ch),dim=(hit is not None and hit!=ch))
    q=i if i%2==0 else i-1
    qs={2:"CHỮ NÀO ĐỌC LÀ “BỜ”?",4:"CHỮ NÀO ĐỌC LÀ “A”?",6:"CHỮ NÀO ĐỌC LÀ “CỜ”?",8:"CON CÁ: CHỮ NÀO?",10:"QUẢ BÓNG: CHỮ NÀO?"}
    if q in qs:
        word(d,560 if q<8 else 590,345,qs[q],BLU,34)
        if i==q: timer(d,c,i,560,418)
        if q==8: fish(d,310,385,0.75,t)
        if q==10: ball(d,285,370,46,t)
    bac_den(d,70,t,on="g",talk=talking(c,"g"),s=0.75,base=450)
    bipr(d,850,460,0.8,t)
    if hit: confetti(d,t,24)
    return im,d
def finish_line(d,x):
    d.rectangle([x-12,120,x,420],fill=WHITE,outline=DARK,width=2)
    checker(d,x-12,385,2,7,22)
def banner(d):
    for x in (60,884): d.rectangle([x,100,x+16,420],fill=YE,outline=DARK,width=2)
    checker(d,60,92,42,3,20)
    rr(d,[380,96,580,148],14,RED_,DARK,3); text_c(d,(480,121),"VỀ ĐÍCH",34,WHITE,DARK,3)
def sc_finish(c):
    t=c.t; i=idx(c); im,d=track(t,max(0,min(t,c.lt[4]))*260,flags=False)
    moving=t<c.lt[4]
    off=0 if said(c,4) else -130*(1-ease(t,0,c.lt[4]))
    banner(d)
    dau(d,240+off,400,0.95,t,speed=1 if moving else 0,talk=talking(c,"d"))
    sam(d,720+off,400,0.95,t,speed=1 if moving else 0,talk=talking(c,"s"))
    bipr(d,480+off,468,1.15,t,speed=1 if moving else 0,talk=talking(c,"b"))
    if i==3:
        n=3-int(clamp((t-c.lt[3]-c.ld[3]*0.35)/(c.ld[3]*0.6+0.8))*2.999)
        text_c(d,(480,230),str(n),150,YE,DARK,10)
    if i>=5:
        bac_den(d,880,t,on="g",talk=talking(c,"g"),s=0.7,base=440)
        for k,x in enumerate((240,480,720)): medal(d,x,230,pop(t,c.lt[5]+k*0.4)*1.3)
    if i>=4: confetti(d,t,42)
    return im,d
def sc_song(c):
    t=c.t; i=idx(c); im,d=bg("pink")
    title(d,"BÀI HÁT CHỮ CÁI",PUR,42)
    cur={1:"A",2:"B",3:"C",7:"A",8:"B",9:"C"}.get(i)
    allon=i in (4,10)
    for k,ch in enumerate("ABC"):
        on=cur==ch or allon
        y=212-(abs(math.sin(t*math.pi*1.8+k))*14 if on else 0)
        tile(d,ch,260+k*220,y,126 if on else 112,1,hl=on)
    if cur=="A": shirt(d,480,355,0.55)
    if cur=="B": ball(d,480,362-abs(math.sin(t*5))*20,44,t)
    if cur=="C": fish(d,480+math.sin(t*3)*60,355,0.8,t)
    if allon:
        for k in range(8):
            x=(k*130+t*50)%1040-40; y=330+math.sin(t*3+k)*20
            ell(d,x,y,9,7,PUR); d.line([(x+8,y),(x+8,y-30),(x+18,y-22)],fill=PUR,width=4)
    for k,(fn,x) in enumerate([(dau,160),(bipr,480),(sam,800)]):
        fn(d,x,458-abs(math.sin(t*math.pi*1.8+k*1.2))*16,0.78,t,talk=(i not in (0,5)) and talking(c,"n"))
    return im,d
def sc_parents(c):
    t=c.t; i=idx(c); im,d=bg("cream")
    title(d,"GỬI BỐ MẸ",PUR,44)
    mom(d,170,440,1.55,t,talk=talking(c,"n")); kid(d,315,440,1.6,t)
    rows=[("Làm quen chữ A, B, C",RED_),("Tìm chữ trên biển hiệu, hộp sữa",BLU),("Khen bé mỗi khi bé thử",GRN)]
    for k,(txt,col) in enumerate(rows):
        if i>=k:
            p=pop(t,c.lt[k]); cy=160+k*100
            card(d,665,cy,500,74,col,p)
            if p>0.6: text_c(d,(665,cy-2),txt,28,WHITE,DARK,3)
    return im,d
def sc_quiz(c):
    t=c.t; i=idx(c); im,d=bg("blue")
    title(d,"BÉ NHỚ KHÔNG?",PUR,44)
    bipr(d,150,455,0.95,t,talk=talking(c,"b"))
    if i<=5:
        k=max(0,i//2); ch="ABC"[k]
        tile(d,ch,420,265,260,1)
        if i%2==0: big_q(d,720,250,t); timer(d,c,i,720,370)
        else:
            word(d,720,260,["A","bờ","cờ"][k],TILE[ch],110,pop(t,c.lt[i])); confetti(d,t,18)
    else:
        bac_den(d,420,t,on="g" if i>=7 else None,s=1.0,base=440)
        if i==6: big_q(d,660,250,t); timer(d,c,6,660,370)
        else: word(d,690,260,"ĐÈN XANH!",GR,52,pop(t,c.lt[7])); confetti(d,t,24)
    return im,d
def sc_bye(c):
    t=c.t; i=idx(c); im,d=track(t,0)
    bac_den(d,70,t,on="g",s=0.75,base=430)
    dau(d,230,G,0.9,t); sam(d,730,G,0.9,t)
    bipr(d,480,470,1.2,t,talk=talking(c,"b"))
    title(d,"TẠM BIỆT CÁC BẠN!",BLU,42)
    if i>=1:
        for k,ch in enumerate("ABC"): tile(d,ch,350+k*130,160,100,pop(t,c.lt[1]+k*0.2))
    if i>=2: word(d,480,260,"ĐĂNG KÝ • BẤM CHUÔNG",RD,38,pop(t,c.lt[2]))
    confetti(d,t,18)
    return im,d
FN={k[3:]:v for k,v in globals().items() if k.startswith("sc_")}
def caption(d,c):
    txt=None
    for i,(a,b) in enumerate(zip(c.lt,c.ld)):
        if a-0.1<=c.t<=a+b+0.6: txt=LINES[c.sid][i]
    if not txt: return
    f=font(24); lines=[]; cur=""
    for w in txt.split():
        if d.textlength((cur+" "+w).strip(),font=f)>840: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    h=29*len(lines)+10; top=540-h-6
    rr(d,[50,top,910,534],16,WHITE,DARK,2)
    for i,l in enumerate(lines): d.text((480,top+5+14+i*29),l,font=f,fill=DARK,anchor="mm")
def frame(sid,t,T,lt,ld):
    c=C(sid,t,T,lt,ld)
    im,d=FN[sid](c)
    caption(d,c)
    return im
