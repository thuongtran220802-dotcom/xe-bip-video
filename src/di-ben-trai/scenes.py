import math
from kit import *

def car_top(d,x,y,up,col,s=1):
    d.rounded_rectangle([x-30*s,y-52*s,x+30*s,y+52*s],18*s,fill=col,outline=DARK,width=2)
    f=-1 if up else 1
    d.rounded_rectangle([x-22*s,y+f*26*s-12*s,x+22*s,y+f*26*s+12*s],6,fill=(195,234,255))
    for a in (-1,1): ell(d,x+a*18*s,y+f*47*s,6*s,4*s,YE)
def road_top(d,x0,x1,t,side,y0=60,y1=470):
    d.rectangle([x0,y0,x1,y1],fill=(78,82,98))
    mx=(x0+x1)/2; H=y1-y0
    for k in range(7):
        yy=y0+(k*70+t*30)%H
        d.rectangle([mx-4,yy,mx+4,min(y1,yy+36)],fill=YE)
    w=(x1-x0)/4
    # nhìn từ trên: xe đi lên là chiều "của mình"
    ux=mx+w if side=="right" else mx-w; dx=mx-w if side=="right" else mx+w
    for k in range(2):
        yu=y1-60-((t*90+k*190)%(H-120)); yd=y0+60+((t*90+k*190+95)%(H-120))
        car_top(d,ux,yu,True,BL,0.85); car_top(d,dx,yd,False,ORG,0.85)
def v_road(d,c,side,lab):
    road_top(d,300,660,c.t,side)
    tag(d,812,200,"ĐI BÊN" ,pop(c.p),WHITE,NAVY,34)
    tag(d,812,290,"TRÁI" if side=="left" else "PHẢI",pop(c.p,0.2),RD if side=="left" else GR,WHITE,60)
    tag(d,480,100,lab,pop(c.p,0.4),YE,NAVY,34)
def v_two(d,c):
    road_top(d,110,370,c.t,"right"); road_top(d,590,850,c.t,"left")
    tag(d,240,105,"VIỆT NAM",pop(c.p),GR,WHITE,36); tag(d,720,105,"THÁI LAN",pop(c.p,0.5),RD,WHITE,36)
    txt(d,480,270,"?",150*pop(c.p,1.0),YE,8)
def globe(d,x,y,r,t):
    ell(d,x,y,r,r,(70,160,240),DARK,3)
    for k in range(3):
        a=(t*0.5+k*2.1)%(2*math.pi)
        if math.cos(a)>-0.2:
            ell(d,x+r*0.6*math.sin(a),y+(k-1)*r*0.45,r*0.28*max(0.2,math.cos(a)),r*0.2,GR)
def v_globe(d,c):
    globe(d,480,270,170*pop(c.p),c.t); tag(d,480,90,"THẾ GIỚI CHIA 2 PHE",pop(c.p,0.5),YE,NAVY,36)
def v_pie(d,c):
    q=ease(c.p/1.2)
    d.ellipse([200,110,500,410],fill=RD,outline=DARK,width=3)
    d.pieslice([200,110,500,410],-90,-90+243*q,fill=GR,outline=DARK,width=3)
    tag(d,710,190,"PHẢI: 65–70%",pop(c.p,0.5),GR,WHITE,46)
    tag(d,710,310,"TRÁI: còn lại",pop(c.p,1.0),RD,WHITE,40)
def v_names(d,c,names):
    n=len(names)
    for i,s in enumerate(names):
        y=270+(i-(n-1)/2)*82
        tag(d,560,y,s,pop(c.p,i*0.35),WHITE,NAVY,44)
    globe(d,210,250,105,c.t)
def horse(d,x,y,s,t,col=(150,95,60),face=1):
    X=lambda v:x+v*s*face; Y=lambda v:y+v*s
    for k,lx in enumerate((-55,-30,30,55)):
        sw=math.sin(t*7+k*1.7)*12
        d.line([(X(lx),Y(-70)),(X(lx+sw),Y(0))],fill=DARK,width=11*s)
    d.line([(X(-70),Y(-95)),(X(-100),Y(-55))],fill=DARK,width=12*s)
    d.polygon([(X(45),Y(-110)),(X(85),Y(-160)),(X(125),Y(-140)),(X(112),Y(-120)),(X(92),Y(-125)),(X(75),Y(-75))],fill=col,outline=DARK,width=2)
    d.polygon([(X(88),Y(-158)),(X(90),Y(-178)),(X(102),Y(-155))],fill=col,outline=DARK,width=2)
    d.rounded_rectangle([X(-75) if face>0 else X(75),Y(-115),X(75) if face>0 else X(-75),Y(-55)],28*s,fill=col,outline=DARK,width=2)
    ell(d,X(100),Y(-142),4*s,4*s,DARK)
def rider(d,x,y,s,t,col,sword=True,face=1):
    horse(d,x,y,s,t,face=face)
    person(d,x,y-85*s,s*0.85,col,t,helmet=False)
    if sword: d.line([(x+28*s*face,y-150*s),(x+95*s*face,y-225*s)],fill=(220,228,240),width=8*s)
def ground(d,col=(150,120,80),y=430):
    d.rectangle([0,y,960,540],fill=col); d.line([(0,y),(960,y)],fill=DARK,width=3)
def v_horse(d,c,k):
    ground(d)
    a=min(1,c.p/1.5)
    rider(d,170+80*a,430,1.05,c.t,BL,True)
    if k>=2: rider(d,800-60*a,430,1.05,c.t+1,RD,k>=2,face=-1)
    labs=["NGƯỜI CƯỠI NGỰA","THUẬN TAY PHẢI","SẴN SÀNG TỰ VỆ","KIẾM Ở HÔNG TRÁI"]
    tag(d,480,100,labs[k],pop(c.p,0.3),YE,NAVY,42)
def v_samurai(d,c):
    ground(d,(90,120,90))
    sun(d,780,160,55,c.t,(230,80,70))
    q=pop(c.p)
    if q>0.3:
        person(d,480,428,1.7,(60,70,130),c.t)
        d.line([(440,320),(330,400)],fill=DARK,width=12); d.line([(440,320),(470,297)],fill=(230,200,90),width=10)
    tag(d,480,95,"VÕ SĨ NHẬT",pop(c.p,0.4),YE,NAVY,42)
def wagon(d,x,y,t,s=1):
    d.rounded_rectangle([x-150*s,y-140*s,x+30*s,y-55*s],16*s,fill=(200,150,90),outline=DARK,width=3)
    d.pieslice([x-145*s,y-200*s,x+25*s,y-85*s],180,360,fill=(240,235,220),outline=DARK,width=3)
    for wx in (-110,-10): ell(d,x+wx*s,y-38*s,40*s,40*s,(90,60,40),DARK,3); wheel(d,x+wx*s,y-38*s,28*s,t,3)
    d.line([(x+30*s,y-70*s),(x+130*s,y-70*s)],fill=DARK,width=5*s)
def v_wagon(d,c,k):
    ground(d)
    if k<4:
        wagon(d,300,430,c.t,1.1); horse(d,530,430,0.95,c.t); horse(d,720,430,0.95,c.t+0.6)
        if k>=1: person(d,525,348,0.7,RD,c.t)
    else:
        wagon(d,430,430,c.t,1.3); horse(d,680,430,1.05,c.t); person(d,450,250,0.75,BL,c.t)
    labs=["XE HÀNG KÉO NHIỀU NGỰA","NGỒI NGỰA SAU BÊN TRÁI","TAY PHẢI ĐIỀU KHIỂN","→ ĐI VỀ BÊN PHẢI","ANH: NGỒI LỆCH PHẢI → ĐI TRÁI"]
    tag(d,480,100,labs[k],pop(c.p,0.2),YE,NAVY,36)
def v_france(d,c,k):
    ground(d,(120,110,120))
    q=ease(c.p/1.5)
    if k<=1:
        wagon(d,300,430,c.t,0.9); horse(d,470,430,0.8,c.t)
        for i in range(3): person(d,650+i*90+(40*q if k==1 else 0),430,1.0,[BL,GR,ORG][i],c.t,shock=k==1)
    elif k==2:
        for i in range(5): person(d,240+i*120+q*40,430,1.1,[BL,GR,RD,ORG,GRAY][i],c.t)
    else:
        for i in range(5):
            x=200+i*125+((c.t*25)%60)
            person(d,x,430,1.0,(40,70,160),c.t)
            d.polygon([(x-38,295),(x,255),(x+38,295)],fill=DARK)
    labs=["CHUYỆN GIAI CẤP","QUÝ TỘC ĐI BÊN TRÁI (?)","SAU 1789: ĐI CÙNG BÊN DÂN","LAN RA CHÂU ÂU"]
    tag(d,480,100,labs[k],pop(c.p,0.2),YE,NAVY,40)
def v_wheel(d,c,side):
    d.rounded_rectangle([300,80,660,470],70,fill=BL,outline=DARK,width=4)
    d.rounded_rectangle([330,160,630,420],30,fill=(70,76,96))
    d.rounded_rectangle([335,110,625,160],20,fill=(195,234,255))
    for x in (405,555):
        for y in (230,350): d.rounded_rectangle([x-45,y-45,x+45,y+45],18,fill=(150,158,180),outline=DARK,width=2)
    x=405 if side=="left" else 555
    q=pop(c.p,0.2)
    ell(d,x,200,44*q,44*q,DARK); ell(d,x,200,30*q,30*q,(150,158,180)); d.line([(x-30*q,200),(x+30*q,200)],fill=DARK,width=9)
    tag(d,815,210,"TAY LÁI",pop(c.p,0.3),WHITE,NAVY,34)
    tag(d,815,300,"BÊN TRÁI" if side=="left" else "BÊN PHẢI",pop(c.p,0.5),YE,NAVY,42)
def v_date(d,c,num,month,lab):
    card(d,480,240,330,300,WHITE,pop(c.p))
    if c.p>0.15:
        d.rectangle([315,90,645,165],fill=RD)
        txt(d,480,128,month,44,WHITE); txt(d,480,275,num,170,NAVY); 
    tag(d,480,437,lab,pop(c.p,0.5),YE,NAVY,34)
def v_switch(d,c):
    q=ease((c.p-0.8)/2.5)
    d.rectangle([300,60,660,470],fill=(78,82,98))
    for k in range(6): d.rectangle([476,70+k*70,484,106+k*70],fill=YE)
    car_top(d,390+180*q,330,True,BL); car_top(d,570-180*q,200,False,ORG)
    tag(d,812,220,"DỪNG LẠI",pop(c.p),RD,WHITE,38); tag(d,812,310,"ĐỔI BÊN",pop(c.p,1.0),GR,WHITE,38)
    tag(d,160,150,"04:50",pop(c.p),WHITE,NAVY,50)
def v_island(d,c,k):
    d.rectangle([0,330,960,540],fill=(40,140,200))
    for i in range(8): d.arc([i*130-(c.t*20)%130,370+i%3*40,i*130+90-(c.t*20)%130,400+i%3*40],200,340,fill=WHITE,width=4)
    d.pieslice([230,280,730,480],180,360,fill=(240,215,140),outline=DARK,width=3)
    d.line([(400,335),(425,200)],fill=(140,95,60),width=18)
    for a in (-2.7,-2.0,-1.2,-0.5,0.2):
        d.line([(425,200),(425+90*math.cos(a),200+90*math.sin(a)+20)],fill=(40,160,90),width=18)
    if k>=1: car_top(d,590,300,True,ORG,0.8)
    labs=["CHIỀU NGƯỢC LẠI","2009: PHẢI → TRÁI","XE CŨ TỪ ÚC, NIU DI-LÂN"]
    tag(d,480,100,labs[k],pop(c.p,0.3),YE,NAVY,42)
def v_bus2(d,c,k):
    d.rectangle([0,380,960,540],fill=(78,82,98)); d.rectangle([0,366,960,382],fill=(225,228,235))
    d.rounded_rectangle([230,150,700,380],30,fill=(230,80,60),outline=DARK,width=4)
    for i in range(5): d.rounded_rectangle([255+i*75,175,315+i*75,250],8,fill=(195,234,255),outline=DARK,width=2)
    d.rectangle([630,190,685,372],fill=(60,66,82))
    for wx in (320,560): ell(d,wx,382,38,38,BLACK); wheel(d,wx,382,28,c.t,3)
    if k==1: person(d,780+20*math.sin(c.t*3),440,1.0,BL,c.t,shock=True)
    labs=["CỬA XE Ở PHÍA LỀ","ĐỔI BÊN: CỬA RA GIỮA ĐƯỜNG","+1.000 MỚI, SỬA 8.000 XE CŨ"]
    tag(d,480,95,labs[k],pop(c.p,0.3),YE,NAVY,36)
def v_lamp(d,c):
    for x in (250,710):
        ell(d,x,280,100*pop(c.p),100*pop(c.p),(60,66,82),DARK,4); ell(d,x,280,68*pop(c.p),68*pop(c.p),(255,240,160),DARK,3)
    tag(d,480,100,"ĐỔI CẢ ĐÈN PHA",pop(c.p,0.4),YE,NAVY,44)
