import math
from kit import *
from extra import *

def v_warn(d,c,s):
    q=pop(c.p)
    if q>0:
        d.polygon([(480,110),(480-130*q,110+220*q),(480+130*q,110+220*q)],fill=YE,outline=DARK,width=6)
        d.rounded_rectangle([468,110+70*q,492,110+150*q],10,fill=NAVY); ell(d,480,110+185*q,15*q,15*q,NAVY)
    tag(d,480,385,s,pop(c.p,0.3),RD,WHITE,38)

def v_year(d,c,y,sub):
    txt(d,480,190,y,190*pop(c.p),YE,10,NAVY); tag(d,480,330,sub,pop(c.p,0.4),WHITE,NAVY,36)
    d.rectangle([120,400,840,414],fill=(70,86,120)); d.rectangle([120,400,120+720*max(0.02,min(1,(int(y)-1890)/100)),414],fill=YE)
    txt(d,120,380,"1890",26,WHITE); txt(d,840,380,"1990",26,WHITE)

def snow(d,t,n=70,top=110,bot=420,x0=40,x1=920,col=WHITE,sp=90):
    for i in range(n):
        x=x0+(i*137+math.sin(t*1.5+i)*14)%(x1-x0); y=top+(i*61+t*sp*(0.6+(i%3)*0.3))%(bot-top)
        ell(d,x,y,3+(i%3),3+(i%3),col)

def v_snowcar(d,c,s):
    d.rectangle([0,0,960,540],fill=(150,170,200)); snow(d,c.t,90,0,430)
    d.rectangle([0,420,960,540],fill=(225,232,242)); d.rectangle([0,426,960,434],fill=(150,160,180))
    car_side(d,480,436,2.4,c.t,col=(160,60,50),old=True,spin=2)
    tag(d,480,90,s,pop(c.p,0.2),YE,NAVY,34)

def v_wiper(d,c,mode,label):
    d.rounded_rectangle([110,105,850,435],36,fill=(40,52,80),outline=DARK,width=4)
    d.rounded_rectangle([140,130,820,410],24,fill=(180,215,240))
    if mode=="hand":
        snow(d,c.t,160,135,405,150,810,WHITE,60)
        d.rounded_rectangle([140,130,820,410],24,fill=None,outline=WHITE,width=2)
        x=480+160*math.sin(c.t*2.4); ell(d,x,300,38,30,SKIN,DARK,3)
    else:
        a=math.radians(20+140*(0.5-0.5*math.cos(c.t*2.2)))
        px,py=480,408
        snow(d,c.t,28,135,405,150,810,WHITE,70)
        tx,ty=px+290*math.cos(a),py-290*math.sin(a)
        bx,by=px+120*math.cos(a),py-120*math.sin(a)
        d.line([(px,py),(tx,ty)],fill=(60,64,80),width=6); d.line([(bx,by),(tx,ty)],fill=BLACK,width=11)
        ell(d,px,py,12,12,YE,DARK,3)
        if mode=="lever":
            d.rounded_rectangle([60,330,200,360],10,fill=NAVY2,outline=DARK,width=3)
            lx=130+20*math.cos(c.t*2.2)
            d.line([(130,345),(lx,250)],fill=YE,width=10); ell(d,lx,250,14,14,RD,DARK,3)
    tag(d,480,85,label,pop(c.p,0.2),RD if mode=="hand" else YE,WHITE if mode=="hand" else NAVY,34)

def v_stat(d,c,num,lab,sub=None,col=YE):
    txt(d,480,190,num,150*pop(c.p),col,8,NAVY,maxw=880)
    tag(d,480,320,lab,pop(c.p,0.35),WHITE,NAVY,40)
    if sub: tag(d,480,395,sub,pop(c.p,0.7),GR,WHITE,34)

def v_two(d,c,a,b,ta,tb):
    for i,(lab,tl,cl) in enumerate(((a,ta,BL),(b,tb,GR))):
        q=pop(c.p,i*0.5)
        if q>0:
            card(d,250+i*460,250,400,300,WHITE,q)
            txt(d,250+i*460,170,lab,38*q,NAVY,maxw=360); txt(d,250+i*460,260,tl,40*q,cl,3,WHITE,maxw=360)
    tag(d,480,90,"SO SÁNH",pop(c.p,0.1),YE,NAVY,34)


def _cabin(d,lean=0,belt=None,bag=0,arm=True):
    d.rounded_rectangle([110,105,850,445],36,fill=(52,66,100),outline=DARK,width=4)
    d.rectangle([110,405,850,445],fill=(40,50,76))
    d.polygon([(560,105),(700,105),(780,260),(560,260)],fill=(195,234,255))
    d.polygon([(110,300),(330,300),(330,445),(110,445)],fill=(34,40,60),outline=DARK,width=3)
    d.rounded_rectangle([600,240,680,420],22,fill=(120,90,70),outline=DARK,width=3)
    d.rounded_rectangle([460,380,680,420],14,fill=(120,90,70),outline=DARK,width=3)
    d.line([(330,300),(352,240)],fill=(70,72,84),width=9); d.rounded_rectangle([340,190,362,290],10,fill=(70,72,84),outline=DARK,width=2)
    x=lean
    d.rounded_rectangle([510-x,250,590-x,395],24,fill=ORG,outline=DARK,width=3)
    d.line([(520-x,385),(610-x,385)],fill=NAVY2,width=20); d.line([(520-x,385),(500-x,430)],fill=NAVY2,width=18)
    if arm: d.line([(520-x,290),(362,255)],fill=SKIN,width=10)
    ell(d,552-x,205,34,36,SKIN,DARK,3); ell(d,538-x,200,4,5,DARK)
    d.pieslice([516-x,168,588-x,226],180,360,fill=(50,35,30),outline=DARK,width=3)
    if bag>0:
        r=105*bag; ell(d,352,245,r,r,WHITE,DARK,4)
    if belt: 
        d.line([(570-x,262),(520-x,392)],fill=belt,width=10)

def v_airbag(d,c,k):
    if k==0:
        _cabin(d); tag(d,480,75,"TRƯỚC VA CHẠM: TÚI KHÍ GẤP GỌN TRONG VÔ LĂNG",pop(c.p,0.2),YE,NAVY,30)
    elif k==1:
        b=ease(c.p/0.35); lean=55*ease((c.p-0.15)/0.7)
        _cabin(d,lean,None,b)
        if c.p<0.5: txt(d,480,150,"BÙM!",80*pop(c.p),RD,6,WHITE)
        tag(d,480,75,"BUNG TRONG VÀI CHỤC MILI GIÂY",pop(c.p,0.1),RD,WHITE,34)
    elif k==2:
        _cabin(d,0,None,0)
        d.line([(362,350),(515,350)],fill=YE,width=6); d.polygon([(362,350),(382,340),(382,360)],fill=YE); d.polygon([(515,350),(495,340),(495,360)],fill=YE)
        txt(d,440,318,"TỐI THIỂU 25 CM",34,YE,3,NAVY); tag(d,480,75,"NGỰC CÁCH TÂM VÔ LĂNG (10 INCH)",pop(c.p,0.2),YE,NAVY,32)
    else:
        b=ease(c.p/0.35); lean=18*ease((c.p-0.15)/0.7)
        _cabin(d,lean,GR,b)
        tag(d,480,75,"TÚI KHÍ + DÂY AN TOÀN",pop(c.p,0.2),GR,WHITE,38)

def v_ms(d,c):
    h=ease(c.p/1.0)
    d.rounded_rectangle([120,230,840,290],18,fill=(70,86,120),outline=DARK,width=3)
    w=108
    d.rounded_rectangle([120,230,120+w*h,290],18,fill=RD,outline=DARK,width=3)
    txt(d,174,330,"10 – 30",36,RD,3,WHITE); txt(d,174,365,"mili giây",26,WHITE)
    txt(d,120,205,"0",28,WHITE); txt(d,840,205,"200 mili giây",30,WHITE,anchor="rm")
    tag(d,480,90,"CẢ VỤ VA CHẠM KÉO DÀI KHOẢNG 0,2 GIÂY",pop(c.p,0.1),YE,NAVY,30)
    if h>0.9: tag(d,620,350,"TÚI KHÍ BUNG TRONG PHẦN ĐẦU",pop(c.p,1.0),RD,WHITE,30)

def v_pct(d,c):
    vals=[("CHỈ TÚI KHÍ",34,BL),("CHỈ DÂY AN TOÀN",50,ORG),("DÂY + TÚI KHÍ",61,GR)]
    for i,(lab,v,cl) in enumerate(vals):
        q=ease((c.p-i*0.4)/0.8)
        if q<=0: continue
        h=230*v/61*q; x=200+i*280
        d.rounded_rectangle([x-80,400-h,x+80,400],14,fill=cl,outline=DARK,width=3)
        txt(d,x,400-h-26,f"{v}%",40,WHITE,3); txt(d,x,430,lab,26,WHITE,maxw=230)
    tag(d,480,80,"GIẢM NGUY CƠ TỬ VONG (VA CHẠM TRỰC DIỆN)",pop(c.p,0.1),YE,NAVY,30)

def v_drops(d,c,s):
    d.rectangle([0,0,960,540],fill=(70,90,120))
    d.rectangle([0,430,960,540],fill=(50,56,76))
    car_side(d,480,440,2.2,c.t,col=BL,old=False,spin=3)
    tag(d,480,90,s,pop(c.p,0.2),YE,NAVY,36)

# ---------- hình mới: gương, lốp, nhãn ----------
def v_mirror(d,c,k=0):
    d.rectangle([0,380,960,540],fill=(50,56,76)); d.rectangle([0,376,960,386],fill=(90,98,120))
    mx,my=640,212
    if k==0: d.polygon([(mx,my),(60,330),(60,382)],fill=(120,170,230))
    else: d.polygon([(mx,my),(330,300),(330,330)],fill=(120,170,230))
    car_side(d,660,392,1.6,c.t,col=YE,old=True,spin=3)
    if k==0: car_side(d,230,392,1.0,c.t,col=BL,spin=3)
    else:
        car_side(d,470,392,0.8,c.t,col=BL,spin=3)
        txt(d,470,330,"?",60,RD,5)
    d.rounded_rectangle([mx-24,my-9,mx+24,my+9],4,fill=(195,234,255),outline=DARK,width=3)
    tag(d,480,90,"GƯƠNG NHÌN ĐƯỢC XE SAU" if k==0 else "ĐIỂM MÙ: XE BỊ KHUẤT",pop(c.p,0.2),GR if k==0 else RD,WHITE,36)

def v_tire(d,c,k=0):
    cx,cy=480,235
    rx,ry,w,lab,col={0:(110,110,55,"ĐỦ HƠI",GR),1:(135,95,125,"NON HƠI: TIẾP XÚC NHIỀU",RD),2:(105,118,28,"QUÁ CĂNG: TIẾP XÚC ÍT",ORG)}[k]
    bot=cy+ry
    d.rectangle([80,bot,880,bot+16],fill=(90,98,120))
    ell(d,cx,cy,rx,ry,BLACK,DARK,3); ell(d,cx,cy,rx*0.55,ry*0.55,(180,190,205),DARK,3); ell(d,cx,cy,rx*0.18,ry*0.18,GRAY,DARK,2)
    d.rectangle([cx-w,bot-5,cx+w,bot+16],fill=RD)
    tag(d,480,90,lab,pop(c.p,0.2),col,WHITE,36)
    txt(d,480,bot+50,"VÙNG ĐỎ = DIỆN TÍCH CHẠM ĐƯỜNG",28,WHITE)

def v_placard(d,c):
    q=pop(c.p)
    card(d,480,240,540,300,WHITE,q)
    if q>0.5:
        txt(d,480,140,"ÁP SUẤT LỐP",46,NAVY,maxw=480)
        for i,r in enumerate(("TRƯỚC","SAU","DỰ PHÒNG")):
            y=205+i*52; txt(d,330,y,r,34,NAVY,anchor="lm",maxw=220); txt(d,640,y,"?? PSI",38,RD,3,WHITE,maxw=200)
    tag(d,480,420,"NHÃN Ở KHUNG CỬA XE",pop(c.p,0.4),YE,NAVY,36)

def v_light(d,c,state,label=None):
    q=pop(c.p)
    d.rounded_rectangle([420,70,540,430],30,fill=NAVY2,outline=DARK,width=6)
    d.rectangle([472,430,488,520],fill=GRAY)
    cols={"red":(RD,(90,30,30)),"yellow":(YE,(90,80,30)),"green":(GR,(24,80,50))}
    for i,k in enumerate(("red","yellow","green")):
        on=(state==k) or (state=="all")
        if state=="blink": on=(k=="yellow" and int(c.t*2)%2==0)
        ell(d,480,135+i*105,40*q,40*q,cols[k][0] if on else cols[k][1],DARK,4)
    if label: tag(d,480,40,label,pop(c.p,0.3),YE,NAVY,34)

def v_semaphore(d,c,up,label=None):
    q=pop(c.p)
    d.rectangle([300,120,330,500],fill=(110,80,60))
    ang=math.radians(80 if up else 10)
    for sx in (315,):
        ex,ey=sx+250*math.cos(ang),130-250*math.sin(ang)*0.9+0
        d.line([(sx,130),(sx+250*q,130-(250*math.sin(ang))*q)],fill=RD,width=26)
        ell(d,sx,130,16,16,YE,DARK,3)
    ell(d,330,100,34,34,RD if up else GR,DARK,4)
    d.rounded_rectangle([520,260,660,330],14,fill=NAVY2,outline=DARK,width=4)
    txt(d,590,295,"DỪNG" if up else "ĐI",44,RD if up else GR,3,WHITE,maxw=120)
    if label: tag(d,480,40,label,pop(c.p,0.3),YE,NAVY,34)
