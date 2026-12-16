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

def v_hook(d,c):
    road_side(d,410)
    truck_side(d,400,412,c.t,1.15)
    bike_side(d,790-min(1,c.t/1.2)*60,412,c.t,1.0)
    txt(d,480,90,"TÀI XẾ CÓ THẤY BẠN?",58*pop(c.t,0.3) if c.t>0.3 else 1,YE,6)
    txt(d,760,235,"?",90*pop(c.t,1.2),YE,6)
def v_vanish(d,c):
    road_side(d,410); truck_side(d,500,412,c.t,1.15)
    q=ease(c.p/1.5); x=100+260*q
    d.polygon([(x-90,412),(x+90,412),(x+70,260),(x-70,260)],fill=(230,70,70))
    bike_side(d,x,412,c.t,1.1,col=(150,150,160),helm=(170,170,180))
    tag(d,480,90,"ĐIỂM MÙ",pop(c.p,0.8),RD,WHITE,50)
def v_big(d,c,s,sub):
    if sub is None: big(d,c.p,s,y=250,size=110)
    else:
        big(d,c.p,s,y=215,size=120)
        tag(d,480,350,sub,pop(c.p,0.25),NAVY,WHITE,36)
def v_title(d,c):
    road_side(d,420); truck_side(d,480,422,c.t,1.0,4)
    txt(d,480,100,"ĐIỂM MÙ XE TẢI",80*pop(c.p),NAVY,8,WHITE)
def v_define(d,c):
    truck_top(d,480,270,0,1.15)
    for k,(a,b,e) in enumerate([((440,160),(330,50),(630,50)),((535,200),(760,150),(780,440)),((425,210),(230,240),(260,420))]):
        if c.p>k*0.45:
            d.polygon([a,b,e],fill=(235,70,70))
    truck_top(d,480,270,0,1.15)
    tag(d,190,105,"Không thấy trực tiếp",pop(c.p,0.6),WHITE,NAVY,28); tag(d,760,95,"Không thấy qua gương",pop(c.p,1.2),WHITE,NAVY,28)
def v_compare(d,c):
    for x,s,lab,r in [(240,0.55,"Ô TÔ CON",75),(690,1.2,"XE TẢI",175)]:
        q=pop(c.p,0 if s<1 else 0.6)
        ell(d,x,255,r*1.1*max(0.01,q),r*q,(245,130,130))
        if s<1:
            d.rounded_rectangle([x-24,215,x+24,300],18,fill=BL,outline=DARK,width=2); d.rectangle([x-17,235,x+17,252],fill=(195,234,255))
        else: truck_top(d,x,240,0,1.0)
        tag(d,x,440,lab,1,NAVY,WHITE,28)
def v_cabin(d,c):
    road_side(d,420); truck_side(d,300,422,c.t,1.2)
    eye=(300+165*1.2,422-132*1.2)
    d.line([eye,(760,300)],fill=YE,width=4); d.line([eye,(880,420)],fill=YE,width=4)
    d.polygon([eye,(560,420),(720,420)],fill=(235,70,70)) if c.p>0.5 else None
    bike_side(d,640,422,c.t,0.85)
    tag(d,480,75,"KHUẤT DƯỚI TẦM MẮT",pop(c.p,0.7),RD,WHITE,38)
def v_mirror(d,c,face):
    d.rectangle([0,0,0,0])
    d.line([(150,260),(330,250)],fill=(60,66,82),width=30)
    card(d,480,260,300,370,(60,66,82),pop(c.p))
    card(d,480,260,250,320,(170,215,245),pop(c.p,0.1))
    if face and c.p>0.3:
        person(d,480,420,1.6,(46,170,120),c.t)
        tag(d,760,160,"THẤY MẶT TÀI XẾ?",pop(c.p,0.5),YE,NAVY,28)
    elif c.p>0.3:
        d.line([(380,330),(580,180)],fill=WHITE,width=8); tag(d,760,160,"KHÔNG THỂ BAO HẾT",pop(c.p,0.5),RD,WHITE,28)
ZONES=[("TRƯỚC ĐẦU XE",(480,82),[(435,130),(525,130),(560,45),(400,45)]),
       ("BÊN PHẢI",(720,262),[(530,160),(640,120),(640,420),(530,330)]),
       ("BÊN TRÁI",(240,262),[(430,170),(345,200),(345,370),(430,290)]),
       ("SAU ĐUÔI",(480,450),[(438,420),(522,420),(575,520),(385,520)])]
def v_map(d,c,n):
    for k in range(-1,9): 
        for x in (330,640): d.rectangle([x,k*70+(c.t*60)%70,x+6,k*70+(c.t*60)%70+36],fill=(120,135,170))
    for i,(lab,pos,pts) in enumerate(ZONES):
        if n>=i+1 or n==0 and False:
            on=(n==i+1)
            d.polygon(pts,fill=(255,90,90) if on and int(c.t*3)%2==0 else (200,55,65))
    truck_top(d,480,255,0,1.15)
    for i,(lab,pos,pts) in enumerate(ZONES):
        if n>=i+1:
            q=pop(c.p) if n==i+1 else 1
            px,py=pos
            if i==3: px,py=730,420
            if i==0: px,py=730,82
            tag(d,px,py,f"{i+1}. {lab}",q,YE,NAVY,28)
    if n==5: tag(d,165,100,"Hình minh họa",pop(c.p),WHITE,NAVY,28)
def v_front(d,c,k):
    road_side(d,420,c.t,0); truck_side(d,330,422,c.t,1.15,3 if k==3 else 0)
    bx=665 if k<3 else 665-ease(c.p/3)*0
    d.polygon([(590,230),(590,422),(720,422)],fill=(225,70,80)) if k>=1 else None
    truck_side(d,330+(ease(c.p/3)*30 if k==3 else 0),422,c.t,1.15,3 if k==3 else 0)
    bike_side(d,668,422,c.t,0.85)
    if k==1: tag(d,480,75,"BUỒNG LÁI CAO CHE MẤT",pop(c.p),WHITE,NAVY,36)
    if k==2: tag(d,480,75,"CHEN LÊN LÚC ĐÈN ĐỎ",pop(c.p),YE,NAVY,36)
    if k==3: tag(d,480,75,"ĐÈN XANH: XE LĂN BÁNH!",pop(c.p),RD,WHITE,38)
    d.rounded_rectangle([858,120,912,260],14,fill=NAVY,outline=WHITE,width=2)
    ell(d,885,150,17,17,RD if k<3 else (90,40,40)); ell(d,885,190,17,17,(100,85,30)); ell(d,885,230,17,17,GR if k==3 else (35,80,55))
    d.rectangle([880,260,890,420],fill=NAVY2)
def v_police(d,c):
    person(d,200,420,1.8,(240,200,60),c.t,helmet=True)
    card(d,600,240,600,250,WHITE,pop(c.p))
    txt(d,600,170,"CSGT TP.HCM CẢNH BÁO",34*pop(c.p,0.1),RD)
    txt(d,600,240,"Đừng đi ngay",44*pop(c.p,0.3),NAVY)
    txt(d,600,300,"trước đầu xe tải",44*pop(c.p,0.4),NAVY)
def v_cut(d,c):
    for x in (380,580): d.rectangle([x,0,x+6,540],fill=(225,228,235))
    truck_top(d,480,340,0,1.1)
    q=ease(c.p/1.6); x=640-160*q; y=250-110*q
    d.line([(640,250),(560,170),(x,y)],fill=YE,width=4)
    bike_top(d,x,y,-0.8*math.sin(q*math.pi),1.3)
    if c.p>1.6:
        d.ellipse([430,90,530,190],outline=RD,width=10); d.line([(445,105),(515,175)],fill=RD,width=10)
    tag(d,190,110,"ĐỪNG TẠT ĐẦU",pop(c.p,0.3),RD,WHITE,34)
def v_side(d,c,k):
    for x in (230,720): d.rectangle([x,0,x+6,540],fill=(225,228,235))
    for i in range(-1,9): d.rectangle([600,i*80+(c.t*200)%80,606,i*80+(c.t*200)%80+40],fill=(150,160,190))
    tx=420+(ease(c.p/2.5)*55 if k==1 else 0)
    if k in (0,2): d.polygon([(tx+50,180),(tx+200,130),(tx+200,440),(tx+50,380)],fill=(200,55,65))
    if k==0: d.polygon([(tx-50,190),(tx-140,230),(tx-140,380),(tx-50,310)],fill=(200,55,65))
    truck_top(d,tx,260,0,1.3)
    by=290
    if k==3: by=290-ease(c.p/2)*240
    bike_top(d,570,by,0,1.4)
    if k==3:
        bike_top(d,570,310+ease(c.p/2)*150,0,1.4,BL); tag(d,800,120,"VƯỢT HẲN",pop(c.p),GR,WHITE,32); tag(d,800,420,"LÙI LẠI",pop(c.p,0.8),BL,WHITE,32)
    if k==1: tag(d,810,150,"HẾT ĐƯỜNG TRÁNH",pop(c.p,1),RD,WHITE,26)
    if k==2: tag(d,815,130,"XA TÀI XẾ",pop(c.p,0.3),YE,NAVY,28); tag(d,150,130,"GHẾ LÁI",pop(c.p,0.6),WHITE,NAVY,28)
def turn_pose(q,r):
    """điểm trên đường rẽ phải: đi thẳng lên, cung tròn bán kính r quanh (560,300), rồi sang phải"""
    cx,cy=560,300; L1=240; arc=r*math.pi/2; L2=300
    s=q*(L1+arc+L2); x=cx-r
    if s<L1: return (x, cy+L1-s)
    if s<L1+arc:
        a=math.pi+(s-L1)/r; return (cx+r*math.cos(a), cy+r*math.sin(a))
    return (cx+s-L1-arc, cy-r)
def v_turn(d,c,k):
    d.rectangle([250,0,520,540],fill=(86,90,106)); d.rectangle([250,70,960,240],fill=(86,90,106))
    front=[turn_pose(i/60,190) for i in range(61)]
    rear=[turn_pose(i/60,105) for i in range(61)]
    if k>=1: d.polygon(front+rear[::-1],fill=(200,70,75))
    d.line(front,fill=YE,width=6)
    if k>=1: d.line(rear,fill=(255,120,120),width=6)
    q={0:0.15+0.55*ease(c.p/3.5),1:0.45+0.15*ease(c.p/3),2:0.5+0.2*ease(c.p/2.5)}[k]
    a=turn_pose(q,190); b=turn_pose(max(0,q-0.16),150)
    ang=math.atan2(a[0]-b[0],-(a[1]-b[1]))
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    truck_top(d,mx,my,ang,0.82)
    if k>=2: bike_top(d,470,255,0,1.2)
    tag(d,800,330,"Bánh trước",pop(c.p,0.3),YE,NAVY,26)
    if k>=1: tag(d,800,395,"Bánh sau",pop(c.p,0.6),(255,120,120),NAVY,26)
    if k==2: tag(d,795,465,"Khoảng trống khép lại!",pop(c.p,0.8),RD,WHITE,24)
def v_signal(d,c):
    road_side(d,420); truck_side(d,420,422,c.t,1.15,sig=228)
    bike_side(d,215+30*math.sin(c.t),422,c.t,0.9)
    tag(d,480,80,"XI NHAN = ĐỪNG CHEN",pop(c.p,0.3),RD,WHITE,42)
def v_wait(d,c):
    d.rectangle([300,0,620,540],fill=(86,90,106)); d.rectangle([300,60,960,230],fill=(86,90,106))
    q=min(1,0.25+c.p*0.16); a=turn_pose(q,120); b=turn_pose(max(0,q-0.14),120)
    truck_top(d,(a[0]+b[0])/2,(a[1]+b[1])/2,math.atan2(a[0]-b[0],-(a[1]-b[1])),0.8)
    bike_top(d,470,480,0,1.4,BL)
    tag(d,800,400,"CHỜ XE RẼ XONG",pop(c.p,0.3),GR,WHITE,30)
def v_rear(d,c,k):
    road_side(d,420,c.t,0 if k>=3 else 200)
    truck_side(d,600,422,c.t,1.15,0 if k>=3 else 5)
    bx=265 if k in (1,2,3) else (230 if k==0 else 265-ease(c.p/1.5)*170)
    if k in (1,2,3): d.polygon([(310,250),(310,420),(150,420),(150,300)],fill=(205,60,70))
    bike_side(d,bx,422,c.t,0.9,0 if k>=3 else 6)
    if k==1: tag(d,300,100,"TÀI XẾ KHÔNG THẤY",pop(c.p),RD,WHITE,36)
    if k==2: tag(d,480,85,"BẠN CŨNG BỊ CHE TẦM NHÌN",pop(c.p),YE,NAVY,36)
    if k==3: tag(d,480,85,"ĐỪNG DỪNG SÁT THÙNG XE",pop(c.p),RD,WHITE,36)
    if k==4: tag(d,480,85,"CHỪA ĐƯỜNG THOÁT",pop(c.p),GR,WHITE,42)
def v_slope(d,c):
    d.polygon([(0,480),(960,300),(960,540),(0,540)],fill=(86,90,106))
    q=math.sin(min(c.p,3)*1.6)*30
    x=620-max(0,q); y=480-x*0.1875
    truck_side(d,x,y+6,c.t,0.95)
    bike_side(d,180,450,c.t,0.9)
    d.line([(420,230),(300,250)],fill=YE,width=12); d.polygon([(280,254),(312,232),(318,266)],fill=YE)
    tag(d,480,75,"LÊN DỐC: COI CHỪNG TRÔI LÙI",pop(c.p,0.3),RD,WHITE,36)
def v_brake(d,c,k):
    road_side(d,420)
    q=ease((c.p%4)/3)
    if k<2:
        d.line([(250,300),(250+180*q,300)],fill=BL,width=10); d.line([(250,370),(250+540*q,370)],fill=RD,width=10)
        bike_side(d,170+180*q,310,c.t,0.9)
        txt(d,130,370,"XE TẢI:",32,(190,40,50)); txt(d,130,265,"XE MÁY:",32,(30,90,190))
        ell(d,250+540*q,370,14,14,RD,DARK,2)
        tag(d,480,85,"QUÃNG DỪNG KHÁC NHAU" if k==0 else "CÀNG NẶNG, CÀNG NHANH: CÀNG LÂU",pop(c.p),NAVY,WHITE,36)
    else:
        truck_side(d,180+300*ease(c.p/2.5),422,c.t,1.0,5)
        bike_side(d,710,422,c.t,0.95)
        ell(d,672,385,10,10,(255,40,40))
        tag(d,480,85,"TẠT ĐẦU + PHANH = NGUY HIỂM",pop(c.p,0.4),RD,WHITE,36)
def v_big3(d,c):
    big(d,c.p,"≈ 3×",y=190,size=170,col=(214,50,40))
    tag(d,480,330,"thời gian để dừng, so với ô tô con",pop(c.p,0.3),NAVY,WHITE,34)
    txt(d,480,400,"Nguồn: báo Tiền Phong",26,(90,90,110))
def v_night(d,c,k):
    d.rectangle([0,0,960,540],fill=(8,12,28))
    road_side(d,420)
    for i in range(45):
        x=(i*97)%960; y=(c.t*380+i*53)%400
        d.line([(x,y),(x-4,y+16)],fill=(90,130,190),width=2)
    truck_side(d,300,422,c.t,1.0)
    if k>=1:
        d.polygon([(782,378),(960,350),(960,420)],fill=(150,135,70)); ell(d,696,380,7,7,RD)
    bike_side(d,740,422,c.t,1.1,col=RD,helm=YE)
    if k>=2:
        d.line([(731,335),(740,375)],fill=(210,255,60),width=20); d.line([(729,352),(744,350)],fill=WHITE,width=4)
    if k==3:
        for r in (30,50,70): d.arc([800-r,330-r,800+r,330+r],-45,45,fill=YE,width=6)
    lab=["KHÓ NHÌN HƠN","BẬT ĐỦ ĐÈN","ÁO SÁNG, PHẢN QUANG","CÒI NGẮN KHI CẦN"][k]
    tag(d,480,85,lab,pop(c.p),YE,NAVY,40)
def v_drv(d,c,n):
    checklist(d,c.p,["Chỉnh và kiểm tra gương","Xi nhan sớm, giảm tốc khi rẽ","Dùng camera, cảm biến, gương cầu","Lùi xe: nhờ người cảnh giới","Luôn tính đến xe máy bị khuất"],n,y0=112,gap=68)
def v_quiz(d,c,q_,a):
    card(d,480,175,840,130,WHITE,pop(c.p) if a is None else 1); txt(d,480,173,q_,40,NAVY,maxw=790)
    if a is None:
        ell(d,480,340,70,70,YE,DARK,4); txt(d,480,338,"?",80,NAVY)
        d.arc([398,258,562,422],-90,-90+((c.p*75)%360),fill=WHITE,width=9)
    else: tag(d,480,345,a,pop(c.p),GR,WHITE,56)
def v_sum(d,c,n):
    checklist(d,c.p,["Không chen trước đầu xe","Không chạy song song sát hông","Xe lớn đang rẽ: chờ","Không bám sát đuôi","Không tạt đầu rồi phanh gấp"],n,col=RD,y0=112,gap=68,mark="x")
def v_ask(d,c):
    card(d,480,230,780,210,WHITE,pop(c.p))
    txt(d,480,190,"BẠN TỪNG BỊ XE TẢI ÉP SÁT CHƯA?",40*pop(c.p,0.1),NAVY,maxw=730)
    txt(d,480,272,"Kể cho mọi người cùng biết",38*pop(c.p,0.2),(214,60,40))
    txt(d,480,390,"▼ BÌNH LUẬN ▼",40,YE,5)
def v_bye(d,c):
    road_side(d,420); truck_side(d,720,422,c.t,0.7,3); 
    tag(d,300,150,"GỬI CHO NGƯỜI THÂN",pop(c.p),RD,WHITE,42)
    tag(d,300,250,"ĐĂNG KÝ KÊNH",pop(c.p,1.5),WHITE,NAVY,42)
    tag(d,300,350,"BẤM CHUÔNG",pop(c.p,2.2),YE,NAVY,42)
def v_pass(d,c,k):
    for x in (200,760): d.rectangle([x,0,x+6,540],fill=(225,228,235))
    d.rectangle([200,0,760,540],fill=(86,90,106))
    for i in range(-1,9): d.rectangle([478,i*80+(c.t*220)%80,484,i*80+(c.t*220)%80+40],fill=(250,235,130))
    ty=600-ease(c.p/3)*360 if k==0 else 250+math.sin(c.t)*25
    truck_top(d,380,ty,0,1.25)
    bx=600+(math.sin(c.t*7)*18 if k==2 else 0)+(ease(c.p/1.5)*70 if k==3 else 0)
    bike_top(d,bx,300,math.sin(c.t*7)*0.15 if k==2 else 0,1.6)
    if k in (1,2):
        for j in range(5):
            y=170+j*55+(c.t*120)%55; d.arc([445,y-25,535,y+25],-60,60,fill=WHITE,width=4)
    tag(d,480,75,["XE TẢI VƯỢT LÊN","LUỒNG GIÓ MẠNH","TAY LÁI CHAO ĐẢO","GIỮ LÁI, GIẢM GA"][k],pop(c.p),[YE,YE,RD,GR][k],WHITE if k>1 else NAVY,38)
def bus(d,x,y,t,sig=False):
    d.ellipse([x-220,y-8,x+220,y+10],fill=(15,20,35))
    d.rounded_rectangle([x-215,y-190,x+215,y-40],24,fill=ORG,outline=DARK,width=3)
    for k in range(6): d.rounded_rectangle([x-195+k*66,y-170,x-140+k*66,y-112],8,fill=(195,234,255),outline=DARK,width=2)
    txt(d,x,y-78,"XE BUÝT",36,WHITE,3)
    for wx in (-140,140): ell(d,x+wx,y-32,34,34,BLACK); wheel(d,x+wx,y-32,26,t,0)
    if sig and int(t*3.5)%2==0: ell(d,x+205,y-70,13,13,(255,210,0),WHITE,2)
def v_bus(d,c,k):
    road_side(d,420); 
    x=360+(ease(c.p/2.5)*90 if k==2 else 0)
    bus(d,x,422,c.t,k>0)
    bike_side(d,800 if k==0 else (120 if k==2 else 150+20*math.sin(c.t*2)),422,c.t,0.85)
    d.rectangle([880,250,890,420],fill=WHITE); tag(d,885,230,"TRẠM",1,BL,WHITE,26)
    tag(d,480,85,["XE BUÝT CŨNG CÓ ĐIỂM MÙ","XI NHAN TẤP VÀO: ĐỪNG LÁCH","XE RỜI TRẠM: NHƯỜNG MỘT CHÚT"][k],pop(c.p),RD if k==1 else YE,WHITE if k==1 else NAVY,36)
def v_door(d,c,k):
    d.rectangle([250,0,800,540],fill=(86,90,106))
    d.rounded_rectangle([300,150,420,420],36,fill=BL,outline=DARK,width=3)
    d.rounded_rectangle([315,215,405,265],10,fill=(195,234,255)); d.rounded_rectangle([318,350,402,385],10,fill=(195,234,255))
    a=ease(c.p/1.0)*1.0 if k!=2 else 0.45
    d.line([(420,230),(420+95*math.sin(a),230+95*math.cos(a))],fill=(40,100,200),width=12)
    by=470-ease(c.p/2)*60
    bx=480 if k==0 else 620
    bike_top(d,bx,by,0,1.5)
    if k==1:
        d.line([(420,330),(590,330)],fill=YE,width=5)
        for xx,s in ((420,1),(590,-1)): d.polygon([(xx,330),(xx+18*s,320),(xx+18*s,340)],fill=YE)
    tag(d,780,110,["CỬA MỞ BẤT NGỜ","CÁCH MỘT CÁNH CỬA","NHÌN GƯƠNG, NGOÁI LẠI"][k],pop(c.p),[RD,GR,YE][k],WHITE if k<2 else NAVY,30)
def v_habit(d,c,n):
    checklist(d,c.p,["Xem điện thoại khi đang chạy","Đeo tai nghe mở to","Nhích giữa các xe lớn lúc kẹt"],n,col=RD,y0=150,gap=90,mark="x")
