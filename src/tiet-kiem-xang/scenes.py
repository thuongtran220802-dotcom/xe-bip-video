import math
from kit import *

def ground(d,y=420,t=0,move=0): road_side(d,y,t,move)
def v_race(d,c):
    ground(d,430,c.t,120)
    bike_side(d,330+40*math.sin(c.t),430,c.t,1.5,6,col=RD)
    bike_side(d,700+30*math.sin(c.t*0.7),430,c.t,1.5,6,col=BL,helm=GR)
    tag(d,480,85,"AI TỐN XĂNG HƠN?",pop(c.p,0.3),YE,NAVY,46)
def gauge(d,x,y,r,v,vmax=100):
    ell(d,x,y,r,r,WHITE,DARK,4)
    for k in range(11):
        a=math.radians(135+k*27)
        d.line([(x+r*0.78*math.cos(a),y+r*0.78*math.sin(a)),(x+r*0.92*math.cos(a),y+r*0.92*math.sin(a))],fill=DARK,width=4)
    a=math.radians(135+270*v/vmax)
    d.line([(x,y),(x+r*0.72*math.cos(a),y+r*0.72*math.sin(a))],fill=RD,width=10)
    ell(d,x,y,14,14,DARK)
def v_throttle(d,c,level,lab):
    ground(d,430,c.t,60+260*level)
    bike_side(d,290,430,c.t,1.6,3+9*level,col=RD)
    if level>0.7:
        for i in range(4): ell(d,190-i*45-(c.t*120)%45,390-i*8,14+i*7,11+i*5,(160,165,175))
    gauge(d,700,240,125,100*level*ease(c.p/0.8)+2*math.sin(c.t*20)*level)
    txt(d,700,310,"GA",34,NAVY)
    tag(d,420,95,lab,pop(c.p,0.3),YE,NAVY,46)
def light(d,x,y,on):
    d.rounded_rectangle([x-50,y-130,x+50,y+130],30,fill=(40,44,56),outline=DARK,width=3)
    for i,col in enumerate((RD,YE,GR)):
        ell(d,x,y-80+i*80,32,32,col if i==on else (80,84,96),DARK,2)
def v_signal(d,c):
    ground(d,430,c.t,0); light(d,760,250,0); d.line([(760,380),(760,430)],fill=DARK,width=14)
    x=120+430*ease(c.p/2.2); bike_side(d,x,430,c.t,1.4,4,col=BL)
    tag(d,400,100,"LẠI ĐÈN ĐỎ",pop(c.p,1.0),RD,WHITE,46)
def v_coast(d,c):
    ground(d,430,c.t,0); light(d,790,250,0); d.line([(790,380),(790,430)],fill=DARK,width=14)
    x=100+520*ease(c.p/3.5); bike_side(d,x,430,c.t,1.4,3,col=BL,helm=GR)
    tag(d,400,100,"NHẢ GA – TRÔI THEO ĐÀ",pop(c.p,0.4),GR,WHITE,40)
def v_brakehard(d,c):
    ground(d,430,c.t,0); light(d,790,250,0); d.line([(790,380),(790,430)],fill=DARK,width=14)
    x=100+560*ease(c.p/1.3); bike_side(d,x,430,c.t,1.4,6,col=RD)
    if c.p>0.9:
        for i in range(3): d.line([(x-90-i*55,428),(x-50-i*55,428)],fill=BLACK,width=8)
    tag(d,400,100,"PHANH SÁT VẠCH",pop(c.p,0.6),RD,WHITE,42)
def v_cup(d,c):
    a=math.sin(c.t*3)*6
    d.polygon([(400,140),(560,140),(535,390),(425,390)],fill=(235,245,255),outline=DARK,width=4)
    d.polygon([(408+a,210),(552+a,210-a*2),(533,384),(427,384)],fill=(200,130,50))
    for i,(x,y) in enumerate(((450,240),(505,260),(470,300))): d.rounded_rectangle([x,y+a*0.5,x+32,y+32+a*0.5],7,fill=(225,245,255),outline=WHITE,width=2)
    d.line([(505,230),(560,95)],fill=GR,width=11)
    tag(d,190,260,"ĐỪNG ĐỔ!",pop(c.p,0.4),YE,NAVY,44)
def v_gear(d,c,k):
    rpm=[30,92,12,55][k]
    gauge(d,310,290,135,rpm+(3*math.sin(c.t*22) if k in(1,2) else 0)); txt(d,310,370,"VÒNG TUA",28,NAVY)
    g=["N","1","4","3"][k]
    card(d,690,260,200,230,NAVY,pop(c.p)); txt(d,690,230,g,120*pop(c.p,0.1),YE); txt(d,690,340,"SỐ",30,WHITE)
    labs=["XE SỐ, NGHE NÀY","SỐ THẤP + CHẠY NHANH = TỐN","SỐ CAO + QUÁ CHẬM = Ì MÁY","TỐC ĐỘ NÀO, SỐ ĐÓ"]
    tag(d,480,75,labs[k],pop(c.p,0.3),[YE,RD,RD,GR][k],NAVY if k==0 else WHITE,36)
def v_gauge(d,c,v):
    gauge(d,480,300,140,v*ease(c.p/1.0) if c.p<1 else v)
    txt(d,480,375,"km/h",34,NAVY)
    tag(d,480,75,"THAM KHẢO: 40–50 KM/H" if v>=20 else "CHỜ ĐÈN BÁO TẮT",pop(c.p,0.6),GR,WHITE,40)
def v_wave(d,c):
    for amp,y,col,lab,dl in ((65,180,RD,"VỌT – PHANH",0),(8,360,GR,"ĐỀU GA",0.8)):
        q=ease((c.p-dl)/1.5)
        if q>0:
            pts=[(100+i*6,y+amp*math.sin(i*0.22)) for i in range(int(95*q)+2)]
            d.line(pts,fill=col,width=10)
            tag(d,800,y,lab,pop(c.p,dl+0.3),col,WHITE,34)
def v_wind(d,c):
    ground(d,430,c.t,300)
    bike_side(d,330,430,c.t,1.7,10,col=BL)
    for i in range(9):
        x=920-(c.t*420+i*137)%520; y=150+i*29
        d.line([(x,y),(x+90,y)],fill=WHITE,width=6)
    tag(d,480,90,"GIÓ CẢN TĂNG",pop(c.p,0.3),YE,NAVY,46)
def v_warn(d,c,s):
    q=pop(c.p)
    if q>0:
        d.polygon([(480,90),(480-150*q,90+250*q),(480+150*q,90+250*q)],fill=YE,outline=DARK,width=6)
        d.rounded_rectangle([466,90+80*q,494,90+170*q],10,fill=NAVY); ell(d,480,90+210*q,17*q,17*q,NAVY)
    tag(d,480,400,s,pop(c.p,0.3),RD,WHITE,40)
def v_timer(d,c,sec):
    light(d,230,260,0)
    ell(d,620,270,160,160,WHITE,DARK,5)
    left=max(0,sec-c.p*2)
    d.pieslice([475,125,765,415],-90,-90+360*left/60,fill=(255,170,170))
    txt(d,620,260,str(int(math.ceil(left))),130,NAVY); txt(d,620,345,"giây",32,GRAY)
    tag(d,620,90,"TRÊN 30 GIÂY: TẮT MÁY" if sec>=30 else "VÀI GIÂY: CỨ ĐỂ NỔ",pop(c.p,0.4),YE,NAVY,34)
def v_tyre(d,c,k):
    flat=1 if k==1 else 0.0
    if k<=2:
        x,y,r=330,270,150
        d.ellipse([x-r-18*flat,y-r+26*flat,x+r+18*flat,y+r],fill=BLACK)
        wheel(d,x,y+13*flat,100,c.t,2 if not flat else 1)
        d.rectangle([120,420,560,436],fill=(150,155,170))
    if k==2:
        card(d,720,260,240,180,WHITE,pop(c.p)); txt(d,720,220,"TEM ÁP SUẤT",28,NAVY)
        for i in range(2): d.rectangle([640,255+i*32,800,272+i*32],fill=(190,195,210))
    elif k==3:
        x=a=0
        gauge(d,480,295,135,32*ease(c.p/1.2),60); txt(d,480,370,"psi",30,NAVY)
    labs=["LỐP THIẾU HƠI","BẸP → LĂN NẶNG","XEM TEM / SÁCH XE","ĐO, ĐỪNG ĐOÁN"]
    tag(d,480 if k in(0,1,3) else 700,85,labs[k],pop(c.p,0.3),YE,NAVY,38)
def v_trunk(d,c,k):
    d.rounded_rectangle([230,230,690,420],40,fill=(60,70,100),outline=DARK,width=5)
    d.polygon([(230,230),(690,230),(650,120),(270,120)],fill=BL,outline=DARK,width=4)
    items=[(300,300,BL,"Áo mưa"),(440,330,ORG,"Đồ cũ"),(560,290,GRAY,"Chai, hộp")]
    for i,(x,y,col,s) in enumerate(items):
        q=pop(c.p,i*0.3) if k==0 else 1
        d.rounded_rectangle([x,y,x+110*q,y+75*q],14,fill=col,outline=DARK,width=3)
        if q>0.5: txt(d,x+55,y+37,s,22,WHITE,2)
    tag(d,480,75,["TRONG CỐP CÓ GÌ?","ĐỒ NÀO THẬT SỰ CẦN?","NẶNG HƠN = TỐN HƠN"][k],pop(c.p,0.3),YE,NAVY,40)
def v_part(d,c,k):
    q=pop(c.p); card(d,480,260,360,300,WHITE,q)
    if q>0.9:
        if k==0:
            for i in range(11): d.polygon([(350+i*24,190),(362+i*24,180),(374+i*24,190),(374+i*24,340),(362+i*24,330),(350+i*24,340)],fill=(200,180,140) if i%3 else (140,120,100),outline=DARK,width=2)
        elif k==1:
            d.rectangle([455,150,505,200],fill=(160,165,180),outline=DARK,width=3); d.rectangle([440,200,520,300],fill=CREAM,outline=DARK,width=3)
            d.rectangle([455,300,505,350],fill=(160,165,180),outline=DARK,width=3); d.line([(480,350),(480,380),(510,380)],fill=DARK,width=8)
            if int(c.t*4)%2: star(d,525,365,22,(255,200,30))
        elif k==2:
            d.polygon([(480,160),(560,290),(400,290)],fill=(130,80,30)); ell(d,480,300,81,65,(130,80,30))
        else:
            for x in (390,570): ell(d,x,270,60,60,(120,128,145),DARK,4); wheel(d,x,270,35,c.t,3)
            for y in (210,330):
                for i in range(10): ell(d,392+i*20-(c.t*30)%20,y,9,7,DARK)
    tag(d,480,75,["LỌC GIÓ","BU GI","DẦU NHỚT","XÍCH TẢI"][k],pop(c.p,0.2),YE,NAVY,44)
def v_step(d,c,n):
    for i,(a,b) in enumerate((("1","ĐỔ ĐẦY, GHI KM"),("2","CHẠY VÀI NGÀY"),("3","ĐỔ ĐẦY, XEM LÍT"))):
        if i<n:
            q=ease(c.p/0.5) if i==n-1 else 1
            x=200+i*280; y=250+(1-q)*350
            d.rounded_rectangle([x-125,y-110,x+125,y+110],28,fill=WHITE,outline=DARK,width=3)
            ell(d,x,y-40,45,45,GR,DARK,3); txt(d,x,y-42,a,56,WHITE,3); txt(d,x,y+55,b,28,NAVY,maxw=230)
def v_formula(d,c):
    tag(d,480,130,"SỐ KM ĐÃ CHẠY",pop(c.p),BL,WHITE,50)
    txt(d,480,215,"÷",110*pop(c.p,0.3),NAVY)
    tag(d,480,300,"SỐ LÍT XĂNG",pop(c.p,0.6),ORG,WHITE,50)
    tag(d,480,400,"= MỖI LÍT ĐI ĐƯỢC BAO XA",pop(c.p,1.1),GR,WHITE,38)
def v_route(d,c,k):
    home=(130,370); pts=[(330,180),(580,330),(800,170)]
    path=[home]+pts+[home]
    q=ease(c.p/2.0) if k==0 else 1
    if k==0:
        for i in range(len(path)-1):
            if q*(len(path)-1)>i: d.line([path[i],path[i+1]],fill=YE,width=10)
        for (x,y),s in zip(pts,["CHỢ","GỬI ĐỒ","ĐỔ XĂNG"]): tag(d,x,y,s,1,WHITE,NAVY,28)
        tag(d,home[0],home[1],"NHÀ",1,ORG,WHITE,32); tag(d,480,75,"MỘT VÒNG, BA VIỆC",pop(c.p,0.5),YE,NAVY,40)
    else:
        short=[(130,300),(830,300)]; long_=[(130,300),(250,170),(720,170),(830,300)]
        d.line(short,fill=RD,width=14); d.line(long_,fill=GR,width=14)
        for i in range(8): d.rounded_rectangle([250+i*62,284,296+i*62,316],8,fill=[BL,ORG,WHITE,GRAY][i%4],outline=DARK,width=2)
        if k==2:
            x=130+700*((c.t*0.2)%1); y=170 if 250<x<720 else (300-(x-130)*130/120 if x<=250 else 170+(x-720)*130/110)
            ell(d,x,y,20,20,YE,DARK,3)
        tag(d,480,95,"ĐƯỜNG THOÁNG, CHẠY ĐỀU" if k==2 else "NGẮN MÀ KẸT?",pop(c.p,0.3),YE,NAVY,38)
        tag(d,830,375,"ĐÍCH",1,WHITE,NAVY,28); tag(d,130,375,"NHÀ",1,ORG,WHITE,28)
