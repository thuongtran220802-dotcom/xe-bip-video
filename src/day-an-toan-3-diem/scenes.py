import math
from kit import *
from extra import *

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

# ---------- cảnh mới: đi xe máy ngày mưa ----------
def drops(d,t,n=46,col=(190,215,255)):
    for i in range(n):
        x=(i*97+int(t*60)*0)%960; y=(i*61+t*520)%560-20
        d.line([(x,y),(x-10,y+26)],fill=col,width=2)
def v_rain(d,c,s):
    ground(d,430,c.t,160); bike_side(d,330,430,c.t,1.7,6,col=BL)
    drops(d,c.t); tag(d,480,95,s,pop(c.p,0.3),YE,NAVY,44)
def v_wet(d,c,k):
    d.rectangle([0,300,960,540],fill=(70,74,90))
    for i in range(10): d.rectangle([i*100-(c.t*30)%100,420,i*100+50-(c.t*30)%100,430],fill=(225,228,235))
    if k==0:
        for i in range(14): ell(d,60+i*65,330+(i*37)%150,16,7,(40,40,50))
        for i in range(10): ell(d,90+i*88,360+(i*53)%140,6,4,(130,110,80))
        tag(d,480,120,"NẮNG: DẦU, BỤI, CHẤT BẨN",1,YE,NAVY,38)
    elif k==1:
        for i in range(14):
            ell(d,60+i*65,330+(i*37)%150,34,13,(80,150,210))
            ell(d,60+i*65,330+(i*37)%150,16,6,(160,90,200))
        drops(d,c.t,30); tag(d,480,120,"MƯA + BỤI DẦU = LỚP MÀNG TRƠN",pop(c.p,0.2),RD,WHITE,36)
    else:
        for i in range(9): ell(d,100+i*90,350+(i*53)%150,14,5,(80,150,210))
        drops(d,c.t,40); tag(d,480,120,"MƯA LÂU: ĐỠ TRƠN HƠN, VẪN TRƠN",pop(c.p,0.2),GR,WHITE,34)
def v_clock(d,c):
    ell(d,480,265,150,150,WHITE,DARK,6)
    q=ease(c.p/1.5)
    d.pieslice([330,115,630,415],-90,-90+360*(5/60)+0,fill=RD)
    for k in range(12):
        a=math.radians(k*30-90); d.line([(480+125*math.cos(a),265+125*math.sin(a)),(480+140*math.cos(a),265+140*math.sin(a))],fill=DARK,width=4)
    a=math.radians(-90+360*5/60*q); d.line([(480,265),(480+110*math.cos(a),265+110*math.sin(a))],fill=DARK,width=8)
    ell(d,480,265,10,10,DARK)
    tag(d,480,75,"5 PHÚT ĐẦU NGUY HIỂM NHẤT",pop(c.p,0.2),RD,WHITE,38)
def v_gap(d,c,n):
    ground(d,430,c.t,0)
    d.rectangle([760,200,780,430],fill=(150,150,160)); txt(d,770,180,"CỘT",28,NAVY)
    gx=250 if n==3 else (200 if n==4 else 130)
    truck_side(d,470,430,c.t,0.45,3)
    bike_side(d,gx-60,430,c.t,1.5,3,col=RD)
    d.line([(gx+15,360),(300+0,360)],fill=YE,width=6) if n==3 else None
    sec=3 if n==3 else (4 if n==4 else 5)
    ell(d,170,250,52,52,YE,DARK,4); txt(d,170,248,str(sec),70,NAVY)
    tag(d,480,85,"MƯA: ÍT NHẤT 5 GIÂY" if n>=4 else "ĐƯỜNG KHÔ: 3 GIÂY",pop(c.p,0.3),BL if n<4 else GR,WHITE,38)
def v_brake(d,c,k):
    ground(d,430,c.t,[200,150,300,80][k]); 
    x=[300,420,260,330][k]+ (60*ease(c.p/1.2) if k==1 else 0)
    bike_side(d,x,430,c.t,1.7,6 if k!=2 else 2,col=BL)
    if k==1:
        for lab,xx in (("PHANH TRƯỚC",710),("PHANH SAU",710)):
            pass
        card(d,730,190,260,150,WHITE,pop(c.p)); 
        w1=int(200*min(1,c.p/2)); d.rectangle([610,160,610+w1,180],fill=GR); d.rectangle([610,205,610+w1,225],fill=GR)
        txt(d,730,140,"TRƯỚC + SAU",28,NAVY); txt(d,730,250,"TỪ TỪ, TĂNG DẦN",24,GRAY)
    if k==2:
        for i in range(3): d.line([(x-120-i*55,428),(x-80-i*55,428)],fill=BLACK,width=8)
        tag(d,720,200,"BÓP GẮT: KHÓA BÁNH",pop(c.p,0.2),RD,WHITE,34)
    if k==3:
        d.polygon([(x-150,420),(x-40,380),(x-30,430),(x-140,440)],fill=(80,150,210))
        tag(d,720,200,"ĐẠP GẤP: ĐUÔI XE VĂNG",pop(c.p,0.2),RD,WHITE,34)
    drops(d,c.t,24)
    tag(d,480,80,["PHANH SỚM","DÙNG CẢ HAI PHANH","KHÔNG BÓP GIẬT CỤC","PHANH SAU GẤP = TRƯỢT"][k],pop(c.p,0.1),YE,NAVY,40)
def v_curve(d,c,k):
    d.rectangle([0,0,960,540],fill=(70,74,90))
    pts=[(80+i*40,430-(i*i)*0.9) for i in range(0,20)]
    d.line(pts,fill=(225,228,235),width=6)
    q=ease(c.p/3.5) if k else 0.2
    i=min(18,int(q*18)); x,y=pts[i]
    bike_top(d,x,y,math.radians(-20-i*2),1.4,col=BL)
    labs=["CUA: NƠI DỄ NGÃ","GIẢM TỐC XONG RỒI MỚI VÀO","ĐỀU GA, ĐỪNG THỐC"]
    tag(d,480,80,labs[k],pop(c.p,0.2),YE,NAVY,38)
    if k==1:
        d.rectangle([60,360,260,372],fill=RD); txt(d,160,395,"GIẢM Ở ĐÂY",28,WHITE,2)
    drops(d,c.t,30)
def v_slip(d,c,k):
    ground(d,430,c.t,60)
    d.rectangle([420,432,560,462],fill=(235,235,240)); d.rectangle([600,430,660,470],fill=(110,115,130)); ell(d,630,450,22,6,(80,84,96))
    x=120+520*ease(c.p/3.5)
    bike_side(d,x,420,c.t,1.5,3 if k==0 else 3,col=RD)
    tag(d,480,90,["GIẢM TỐC TRƯỚC KHI TỚI","GIỮ XE THẲNG KHI QUA"][k],pop(c.p,0.2),GR,WHITE,38)
    drops(d,c.t,20)
def v_truck(d,c,k):
    ground(d,430,c.t,160)
    truck_side(d,640,430,c.t,1.1,5)
    if k==1:
        for i in range(12): ell(d,380-i*14+(c.t*20)%12,360+(i*23)%60,26+i*3,18+i*2,(200,215,235))
    bike_side(d,170,430,c.t,1.5,5,col=BL)
    tag(d,480,85,["XE TẢI Ở ĐẰNG TRƯỚC","NƯỚC BẮN MÙ MỊT"][k],pop(c.p,0.2),YE if k==0 else RD,NAVY if k==0 else WHITE,40)
    drops(d,c.t,24)
def v_puddle(d,c,k):
    ground(d,430,c.t,0)
    d.ellipse([200,450,760,520],fill=(90,150,200))
    if k>=1: d.polygon([(380,486),(560,486),(520,520),(420,520)],fill=(40,36,44))
    if k==2:
        bike_side(d,200,430,c.t,1.5,0,col=BL)
        tag(d,720,190,"MÁY TẮT GIỮA ĐƯỜNG",pop(c.p,0.2),RD,WHITE,34)
    tag(d,480,85,["VŨNG NƯỚC","DƯỚI NƯỚC CÓ GÌ?","NƯỚC SÂU: TẮT MÁY"][k],pop(c.p,0.2),YE,NAVY,40)
    drops(d,c.t,30)
def v_light(d,c,k):
    d.rectangle([0,0,960,540],fill=(14,18,32)); d.rectangle([0,380,960,540],fill=(46,50,64))
    bike_side(d,200,430,c.t,1.6,0,col=BL)
    if k==0:
        d.polygon([(280,360),(700,330),(700,430)],fill=(70,70,40)); ell(d,250,380,14,14,YE)
        tag(d,480,85,"BẬT ĐÈN KỂ CẢ BAN NGÀY",pop(c.p,0.2),YE,NAVY,38)
    else:
        d.polygon([(280,370),(900,200),(900,400)],fill=(90,90,50)); drops(d,c.t,60,(220,230,255))
        tag(d,480,85,"ĐÈN CHIẾU GẦN, ĐỪNG PHA XA",pop(c.p,0.2),GR,WHITE,36)
def v_tread(d,c,k):
    ell(d,330,285,150,150,BLACK)
    for i in range(24):
        a=i*math.pi/12; d.line([(330+120*math.cos(a),285+120*math.sin(a)),(330+150*math.cos(a),285+150*math.sin(a))],fill=(70,72,84) if k==1 else (120,125,140),width=6 if k!=1 else 2)
    ell(d,330,285,90,90,(150,155,170),DARK,4)
    card(d,730,285,260,220,WHITE,pop(c.p))
    txt(d,730,230,["2 VỆT NHỎ","GAI ĐÃ MÒN","GAI RẼ NƯỚC"][k],34,NAVY,maxw=230)
    txt(d,730,310,["bằng lòng bàn tay","dễ mất bám","hai bên"][k],26,GRAY,maxw=230)
    tag(d,480,75,["LỐP: THỨ CHẠM ĐƯỜNG","LỐP MÒN = MẤT BÁM","GAI RẼ NƯỚC"][k],pop(c.p,0.2),YE,NAVY,38)
def v_prep(d,c,k):
    q=pop(c.p); card(d,480,260,360,300,WHITE,q)
    if q>0.9:
        if k==0:
            ell(d,480,270,100,100,(120,128,145),DARK,4); ell(d,480,270,50,50,(60,66,82),DARK,3)
            d.rounded_rectangle([430,170,530,200],10,fill=RD,outline=DARK,width=3)
        elif k==1:
            ell(d,430,270,60,60,YE,DARK,4); ell(d,560,270,32,32,ORG,DARK,4)
            d.polygon([(600,270),(760,220),(760,320)],fill=(255,240,150)) if int(c.t*3)%2==0 else None
        else:
            ell(d,480,270,110,110,BLACK)
            for i in range(20):
                a=i*math.pi/10; d.line([(480+82*math.cos(a),270+82*math.sin(a)),(480+108*math.cos(a),270+108*math.sin(a))],fill=(130,135,150),width=5)
            ell(d,480,270,70,70,(150,155,170),DARK,3)
    tag(d,480,75,["PHANH","ĐÈN","LỐP"][k],pop(c.p,0.2),YE,NAVY,44)

# ---------- cảnh mới: Honda Super Cub ----------
def cub_side(d,x,y,s=1,t=0,col=(236,66,66),rider=False,spin=3):
    X=lambda v:x+v*s; Y=lambda v:y+v*s
    for wx in (-62,62): ell(d,X(wx),Y(-34),34*s,34*s,BLACK); wheel(d,X(wx),Y(-34),26*s,t,spin)
    d.polygon([(X(-70),Y(-70)),(X(-20),Y(-72)),(X(10),Y(-42)),(X(40),Y(-50)),(X(40),Y(-34)),(X(-70),Y(-34))],fill=col,outline=DARK,width=3)
    d.polygon([(X(30),Y(-52)),(X(52),Y(-120)),(X(68),Y(-116)),(X(70),Y(-50))],fill=col,outline=DARK,width=3)
    d.rounded_rectangle([X(-62),Y(-92),X(-8),Y(-72)],8*s,fill=(40,44,60),outline=DARK,width=3)
    d.line([(X(52),Y(-118)),(X(36),Y(-150))],fill=DARK,width=6*s); ell(d,X(30),Y(-140),10*s,10*s,YE,DARK,2)
    d.line([(X(62),Y(-48)),(X(62),Y(-34))],fill=DARK,width=8*s)
    if rider:
        d.line([(X(-30),Y(-92)),(X(-18),Y(-140))],fill=(60,90,180),width=22*s); ell(d,X(-16),Y(-160),17*s,17*s,SKIN,DARK,2)
def v_count(d,c,k):
    if k==0:
        n=int(100*ease(c.p/2.5)); txt(d,480,215,f"{n} TRIỆU",150,YE,8,NAVY,maxw=880); tag(d,480,340,"MỘT DÒNG XE MÁY DUY NHẤT",pop(c.p,1.0),WHITE,NAVY,38)
    else:
        txt(d,480,180,"100 TRIỆU",140*pop(c.p),YE,8,NAVY,maxw=880); tag(d,480,300,"KỶ LỤC THẾ GIỚI (THEO HONDA)",pop(c.p,0.4),GR,WHITE,38); tag(d,480,380,"THÁNG 10 / 2017",pop(c.p,0.8),WHITE,NAVY,36)
def v_cub(d,c,k):
    d.rectangle([0,420,960,540],fill=(60,64,80))
    cub_side(d,480,430,2.0 if k!=1 else 1.7,c.t,rider=(k==0),spin=3)
    if k==1:
        for i,(a,b) in enumerate((("4 KỲ",""),("~50 PHÂN KHỐI",""),("4,5 MÃ LỰC",""))):
            tag(d,780,150+i*65,a,pop(c.p,0.3+i*0.5),YE if i!=1 else WHITE,NAVY,32)
    if k==2:
        tag(d,480,90,"ĐỘNG CƠ 4 KỲ: KINH TẾ, BỀN",pop(c.p,0.2),GR,WHITE,36)
    if k==0: tag(d,480,90,"HONDA SUPER CUB",pop(c.p,0.2),YE,NAVY,44)
def v_year(d,c,y,sub):
    txt(d,480,190,y,190*pop(c.p),YE,10,NAVY); tag(d,480,330,sub,pop(c.p,0.4),WHITE,NAVY,40)
    d.rectangle([120,430,840,444],fill=(70,86,120)); d.rectangle([120,430,120+720*max(0.02,min(1,(int(y)-1950)/80)),444],fill=YE)
    txt(d,120,470,"1950",26,WHITE); txt(d,840,470,"2030",26,WHITE)
def v_soba(d,c):
    ground(d,430,c.t,120); bike_side(d,380,430,c.t,1.9,5,col=RD,helm=YE)
    d.rounded_rectangle([470,250,570,320],10,fill=(200,130,50),outline=DARK,width=3); txt(d,520,285,"SOBA",30,WHITE,2)
    d.line([(420,330),(490,300)],fill=(60,90,180),width=12)
    tag(d,480,85,"MỘT TAY LÁI, MỘT TAY BƯNG HỘP",pop(c.p,0.2),YE,NAVY,36)
def v_skirt(d,c):
    ground(d,430,c.t,0); cub_side(d,430,430,2.0,c.t,spin=0)
    x=250+60*ease(c.p/1.5); y=430
    d.polygon([(x-30,y-90),(x+30,y-90),(x+46,y-40),(x-46,y-40)],fill=(236,100,160),outline=DARK,width=3)
    d.rounded_rectangle([x-22,y-150,x+22,y-86],12,fill=(255,230,120),outline=DARK,width=3); ell(d,x,y-176,24,24,SKIN,DARK,2)
    d.line([(x-12,y-40),(x-12,y)],fill=NAVY2,width=9); d.line([(x+12,y-40),(x+12,y)],fill=NAVY2,width=9)
    tag(d,480,85,"MẶC VÁY VẪN LÊN XUỐNG DỄ",pop(c.p,0.2),YE,NAVY,38)
def v_frame(d,c):
    ground(d,430,c.t,0); cub_side(d,480,430,2.4,c.t,spin=0)
    a=0.5+0.5*math.sin(c.t*3)
    d.line([(400,300),(520,300)],fill=GR,width=8); d.polygon([(520,290),(540,300),(520,310)],fill=GR)
    tag(d,480,85,"KHUNG THẤP: CHỈ CẦN BƯỚC QUA",pop(c.p,0.2),GR,WHITE,38)
def v_clutch(d,c):
    card(d,480,250,520,260,WHITE,pop(c.p))
    q=pop(c.p,0.3)
    d.rounded_rectangle([320,215,420,235],10,fill=(150,155,170),outline=DARK,width=3)
    d.line([(300,225),(440,225)],fill=RD,width=0); 
    for a,b in ((330,205),(430,245)): pass
    d.line([(330,200),(430,250)],fill=RD,width=10); d.line([(330,250),(430,200)],fill=RD,width=10)
    txt(d,590,225,"KHÔNG CẦN",38,NAVY); txt(d,590,270,"BÓP TAY CÔN",38,NAVY)
    tag(d,480,85,"LY HỢP TỰ ĐỘNG",pop(c.p,0.2),YE,NAVY,44)
def v_shield(d,c):
    ground(d,430,c.t,60); cub_side(d,430,430,2.2,c.t,spin=3)
    for i in range(8): ell(d,230-(c.t*120+i*60)%200+80,430-i*3,10,6,(120,90,60))
    d.line([(550,330),(660,330)],fill=WHITE,width=6)
    tag(d,480,85,"TẤM CHẮN CHÂN CHE BÙN, GIÓ",pop(c.p,0.2),BL,WHITE,36)
def v_tyre17(d,c,k):
    ell(d,480,265,150,150,BLACK); wheel(d,480,265,118,c.t,3)
    tag(d,480,80,["BÁNH 17 INCH","BÁNH LỚN: ĐỠ XÓC"][k],pop(c.p,0.2),YE,NAVY,42)
    txt(d,480,440,"17\"" if k==0 else "đường đất, ổ gà",50 if k==0 else 34,WHITE,3)
def v_road10(d,c):
    q=ease(c.p/1.2)
    d.rounded_rectangle([160,200,800,290],20,fill=(120,90,60),outline=DARK,width=4)
    d.rounded_rectangle([160,200,160+640*0.1*q,290],20,fill=(70,74,90),outline=DARK,width=4)
    tag(d,480,150,"ĐƯỜNG TRẢI NHỰA: KHOẢNG 10%",pop(c.p,0.2),YE,NAVY,38); tag(d,480,340,"90% CÒN LẠI: ĐƯỜNG ĐẤT, ĐÁ",pop(c.p,0.8),ORG,WHITE,36)
def v_price(d,c,k):
    h1=240*ease(c.p/0.8)
    d.rectangle([260,460-h1,400,460],fill=RD,outline=DARK,width=3)
    txt(d,330,485,"XE",30,WHITE); txt(d,330,436-h1,"55.000 ¥",32,WHITE,3)
    if k>=1:
        h2=240*8500/55000*ease(c.p/0.8)
        d.rectangle([560,460-h2,700,460],fill=GR,outline=DARK,width=3); txt(d,630,485,"LƯƠNG/THÁNG",24,WHITE); txt(d,630,436-h2,"8.500 ¥",32,WHITE,3)
    if k==2: tag(d,480,85,"≈ 6,5 THÁNG LƯƠNG KHỞI ĐIỂM",pop(c.p,0.3),YE,NAVY,38)
    else: tag(d,480,85,["GIÁ NIÊM YẾT","LƯƠNG KHỞI ĐIỂM"][k],pop(c.p,0.2),YE,NAVY,40)
def v_bars(d,c,k):
    vals=[("DỰ ĐOÁN: 30.000/THÁNG",360,BL),("NĂM THỨ 3: ~560.000/NĂM",560,GR)]
    for i,(lab,v,col) in enumerate(vals):
        if i<=k:
            w=int(640*v/560*ease(c.p/1.0)) if i==k else int(640*v/560)
            d.rounded_rectangle([160,180+i*110,160+w,250+i*110],18,fill=col,outline=DARK,width=3)
            txt(d,480,215+i*110,lab,30,WHITE,3,maxw=600)
    tag(d,480,85,"SO SÁNH SẢN LƯỢNG",pop(c.p,0.1),YE,NAVY,36)
def v_map(d,c,k):
    d.rounded_rectangle([60,130,900,450],30,fill=(150,205,250),outline=DARK,width=4)
    for (x,y,r) in ((200,260,70),(420,230,60),(650,280,80),(780,200,40),(330,370,40)): ell(d,x,y,r,r*0.7,(120,190,120))
    if k==0: ell(d,200,260,10,10,RD); tag(d,480,85,"MỸ",pop(c.p,0.2),YE,NAVY,44)
    elif k==1: tag(d,480,85,"BÁN Ở CỬA HÀNG ĐỒ CÂU, THỂ THAO",pop(c.p,0.2),YE,NAVY,34)
    elif k==2:
        for i,(x,y) in enumerate(((200,260),(420,230),(650,280),(780,200),(330,370),(560,240))):
            if c.p>i*0.25: ell(d,x,y,13,13,RD,WHITE,3)
        tag(d,480,85,"16 NHÀ MÁY · 15 NƯỚC (2017)",pop(c.p,0.2),YE,NAVY,36)
    else:
        for x,y,r in ((200,260,70),(420,230,60),(650,280,80),(780,200,40),(330,370,40)): ell(d,x,y,r,r*0.7,(240,190,60))
        tag(d,480,85,"BÁN Ở HƠN 160 QUỐC GIA",pop(c.p,0.2),GR,WHITE,38)
