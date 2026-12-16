import math, random
from engine import *
from art import wheel, star

def tyre(d,x,y,r,t,white=False,spin=1.6,col=None,mud=False):
    body=col or ((240,234,218) if white else BLACK)
    ell(d,x,y+r*1.02,r*0.9,r*0.09,(10,14,26))
    ell(d,x,y,r,r,body,DARK,3)
    a0=t*spin
    for k in range(20):
        a=a0+k*math.pi/10
        d.line([(x+r*0.86*math.cos(a),y+r*0.86*math.sin(a)),(x+r*0.99*math.cos(a+0.08),y+r*0.99*math.sin(a+0.08))],
               fill=(150,142,128) if white else (80,80,90),width=max(2,r*0.06))
    ell(d,x,y,r*0.62,r*0.62,(195,200,212),DARK,3); ell(d,x,y,r*0.5,r*0.5,(140,148,165))
    for k in range(5):
        a=a0+k*2*math.pi/5
        d.line([(x,y),(x+r*0.52*math.cos(a),y+r*0.52*math.sin(a))],fill=(225,228,238),width=r*0.11)
    ell(d,x,y,r*0.14,r*0.14,(90,96,112),DARK,2)
    if mud:
        for k in range(9):
            a=k*2.4; ell(d,x+r*0.8*math.cos(a),y+r*0.8*math.sin(a),r*0.13,r*0.1,(140,100,60))
def qm(d,x,y,s,t,col=YE): txt(d,x,y+math.sin(t*5)*8,"?",s,col,7)

def v_hook(d,c):
    q=ease(c.t/0.5)
    for i,(x,w) in enumerate([(250,True),(710,False)]):
        tyre(d,x,250,135*pop(c.t,0.1+i*0.5) if c.t>0.1+i*0.5 else 0.1,c.t,white=w)
    txt(d,480,250,"→",90,YE,4)
    qm(d,480,150,110*pop(c.t,1.0),c.t)
    txt(d,250,98,"CAO SU: TRẮNG",36*q,WHITE,4); txt(d,710,98,"LỐP XE: ĐEN",36*q,YE,4)
def v_tire(d,c,white,cap):
    tyre(d,480,250,150*pop(c.p),c.t,white=white)
    txt(d,480,64+24,cap,48*pop(c.p,0.2),YE if d else WHITE,6)
def v_big(d,c,s,sub):
    dark=True
    if sub is None: big(d,c.p,s,y=250,size=120)
    else:
        big(d,c.p,s,y=215,size=150)
        card(d,480,350,620,66,NAVY,pop(c.p,0.25)); txt(d,480,349,sub,36*pop(c.p,0.3),WHITE)
def v_title(d,c,a,b):
    tyre(d,720,285,140*pop(c.p),c.t)
    txt(d,330,205,a,120*pop(c.p,0.1),NAVY,8,WHITE)
    card(d,330,320,480,70,NAVY,pop(c.p,0.3)); txt(d,330,319,b,36*pop(c.p,0.35),YE)
def v_list(d,c,items,n):
    checklist(d,c.p,items,n,y0=150,gap=80)
def v_tree(d,c):
    for k,x in enumerate((130,300,660,830)):
        d.rectangle([x-9,170,x+9,430],fill=(190,160,120),outline=DARK)
        for dx,dy in [(0,0),(-42,28),(42,26),(0,44)]: ell(d,x+dx,135+dy+math.sin(c.t*1.5+k)*3,52,44,(66,160,82))
    d.rectangle([462,90,498,430],fill=(170,135,100),outline=DARK,width=2)
    for dx,dy in [(0,0),(-75,45),(75,40),(0,62)]: ell(d,480+dx,90+dy,85,68,(80,180,92))
    d.line([(463,240),(497,285)],fill=WHITE,width=7)
    d.line([(497,285),(497,345)],fill=WHITE,width=5)
    p=(c.t*1.3)%1; ell(d,497,290+55*p,6,8,WHITE)
    d.pieslice([465,320,529,390],0,180,fill=(200,120,70),outline=DARK,width=2)
    ell(d,497,355,30,7,WHITE,DARK,2)
    card(d,480,452,290,50,WHITE,pop(c.p,0.3)); txt(d,480,451,"MỦ CAO SU",32*pop(c.p,0.35),NAVY)
def v_bounce(d,c):
    k=abs(math.sin(c.t*3.2)); y=390-140*k; sq=max(0,1-k*5)
    ell(d,480,395,95,14,(5,30,26))
    ell(d,480,y-60+sq*16,70+sq*26,70-sq*18,(245,240,225),DARK,3)
    for x,dx in ((462,-1),(500,1)):
        ell(d,x,y-70+sq*16,7,10,DARK)
    d.arc([455,y-60+sq*14,505,y-30+sq*14],20,160,fill=DARK,width=4)
    txt(d,480,80,"ĐÀN HỒI",72*pop(c.p),YE,6)
def v_year(d,c,y,sub):
    for k in range(9):
        x=(k*130-c.t*40)%1170-100
        d.line([(x,388),(x,412)],fill=GRAY,width=4)
    d.line([(0,400),(960,400)],fill=GRAY,width=5)
    ell(d,480,400,18,18,YE,DARK,3)
    s=int(int(y)*1)
    n=int(1850+(s-1850)*ease(c.p/0.9))
    col=(40,60,100)
    txt(d,480,215,str(n),170*pop(c.p),(230,90,40),8,WHITE)
    card(d,480,325,560,62,WHITE,pop(c.p,0.25)); txt(d,480,324,sub,36*pop(c.p,0.3),NAVY,maxw=530)
def v_car(d,c,white):
    q=ease(c.p/1.2); x=-260+740*q; y=380
    d.rectangle([0,405,960,420],fill=(150,135,110))
    d.polygon([(x-110,y-90),(x-80,y-175),(x+60,y-175),(x+85,y-90)],fill=(120,30,40),outline=DARK,width=3)
    d.rectangle([x-90,y-160,x+40,y-105],fill=(195,234,255),outline=DARK,width=2)
    d.rounded_rectangle([x-180,y-95,x+180,y-25],24,fill=(150,40,50),outline=DARK,width=3)
    ell(d,x+170,y-72,18,18,YE,DARK,3)
    for wx in (-115,115): tyre(d,x+wx,y-10,55,c.t,white=white,spin=6 if q<1 else 0.8)
    txt(d,480,105,"LỐP MÀU TRẮNG NGÀ",48*pop(c.p,0.8),(200,70,40),5,WHITE)
def v_hotcold(d,c):
    card(d,250,245,380,310,(255,214,180),pop(c.p)); card(d,710,245,380,310,(196,228,255),pop(c.p,0.35))
    if c.p>0.3:
        sun(d,160,150,32,c.t)
        pts=[(250+(100+ (10*math.sin(a*3+c.t*3)))*math.cos(a), 275+(62 if math.sin(a)<0 else 82+8*math.sin(a*5+c.t*4))*math.sin(a)) for a in [i*math.pi/20 for i in range(40)]]
        d.polygon(pts,fill=(240,234,218),outline=DARK,width=3); ell(d,250,270,48,30,(190,196,210),DARK,2)
        txt(d,250,370,"NÓNG: mềm, dính",30,(180,50,30))
    if c.p>0.65:
        tyre(d,710,260,78,0,white=True)
        for k in range(10):
            x=550+(k*73)%320; y=110+(k*67+c.t*40)%230
            for a in (0,60,120):
                r=math.radians(a); d.line([(x-9*math.cos(r),y-9*math.sin(r)),(x+9*math.cos(r),y+9*math.sin(r))],fill=(70,140,220),width=2)
        txt(d,710,370,"LẠNH: cứng đơ",30,(30,80,160))
def v_road(d,c):
    d.rectangle([0,340,960,540],fill=(150,135,110))
    rnd=random.Random(4)
    for k in range(60):
        x=(rnd.random()*1000-c.t*220)%1000-20; y=348+rnd.random()*120; r=4+rnd.random()*13
        ell(d,x,y,r,r*0.7,(110,100,88),DARK,1)
    b=abs(math.sin(c.t*9))*10
    tyre(d,480,250-b,100,c.t,white=True,spin=6)
    for k in range(3):
        if c.p>0.4+k*0.5:
            x,y=[(430,200),(545,235),(500,305)][k]
            d.line([(x-18,y-b-10),(x,y-b),(x-4,y-b+18),(x+16,y-b+30)],fill=(120,60,40),width=5)
    txt(d,480,100,"MÒN NHANH!",60*pop(c.p,0.3),(200,60,40),6,WHITE)
def v_powder(d,c,dark,name):
    col=BLACK if dark else (250,250,250)
    q=pop(c.p)
    d.polygon([(480-150*q,390),(480-60*q,390-120*q),(480,390-160*q),(480+80*q,390-100*q),(480+150*q,390)],fill=col,outline=(120,130,150),width=3)
    rnd=random.Random(2)
    for k in range(70):
        x=480+rnd.uniform(-130,130); y=(rnd.random()*330+c.t*120)%330+60
        if y<330: ell(d,x,y,3,3,col)
    card(d,480,95,440,76,YE,pop(c.p,0.2)); txt(d,480,93,name,48*pop(c.p,0.25),NAVY)
def v_lab(d,c):
    for k,(x,col) in enumerate([(230,BL),(350,GR),(610,ORG)]):
        d.polygon([(x-16,200),(x+16,200),(x+16,260),(x+55,370),(x-55,370),(x-16,260)],fill=(200,225,245),outline=DARK,width=3)
        h=40+10*math.sin(c.t*3+k)
        d.polygon([(x-55+h*0.36,370-h),(x+55-h*0.36,370-h),(x+52,368),(x-52,368)],fill=col)
        for j in range(4):
            p=(c.t*0.6+j/4+k*0.3)%1; ell(d,x+math.sin(j*3)*12,360-p*200,6*(1-p)+2,6*(1-p)+2,col)
    person(d,760,400,1.6,(240,240,245),c.t)
    d.rectangle([140,372,720,392],fill=(150,100,60),outline=DARK,width=2)
    txt(d,480,105,"SIDNEY CHARLES MOTE",42*pop(c.p,0.2),YE,5)
def v_make(d,c):
    for i,(x,lab) in enumerate([(150,"DẦU / KHÍ"),(480,"ĐỐT THIẾU KHÍ"),(810,"MUỘI THAN")]):
        q=pop(c.p,i*0.5)
        card(d,x,250,230,230,WHITE,q)
        if q>0.5:
            if i==0:
                d.rectangle([x-45,190,x+45,300],fill=(60,70,90),outline=DARK,width=3)
                for yy in (215,275): d.line([(x-45,yy),(x+45,yy)],fill=YE,width=5)
            if i==1:
                for dx,sc,cl in [(0,1,ORG),(0,0.55,YE)]:
                    h=(120+10*math.sin(c.t*11))*sc; w=45*sc
                    d.polygon([(x+dx-w,305),(x-w*0.6,305-h*0.5),(x+math.sin(c.t*8)*8,305-h),(x+w*0.6,305-h*0.5),(x+w,305)],fill=cl)
            if i==2:
                d.polygon([(x-75,305),(x-20,235),(x+25,225),(x+75,305)],fill=BLACK)
            txt(d,x,335,lab,26,NAVY,maxw=210)
        if i<2 and c.p>i*0.5+0.4: txt(d,x+165,245,"→",60,YE,3)
def v_morph(d,c):
    q=ease(c.p/2.2)
    col=tuple(int(a+(b-a)*q) for a,b in zip((240,234,218),BLACK))
    tyre(d,480,250,150,c.t,col=col,white=q<0.5)
    for k in range(40):
        a=k*2.39+c.t; rr_=330*(1-((c.p*0.7+k/40)%1))
        if c.p<2.4: ell(d,480+rr_*math.cos(a),250+rr_*math.sin(a),5,5,BLACK,(90,100,130),1)
def v_power(d,c,i):
    names=["DAI VÀ CHẮC","TẢN NHIỆT","CHỐNG TIA UV","ỔN ĐỊNH"]
    for k,n in enumerate(names):
        x=145+k*223; on=k==i; q=pop(c.p) if on else 1
        card(d,x,250-(18*q if on else 0),200,230,YE if on else ((60,190,130) if k<i else (170,120,130)),1)
        txt(d,x,205-(18*q if on else 0),str(k+1),90,WHITE,6)
        txt(d,x,310-(18*q if on else 0),n,26,NAVY,maxw=180)
def v_mesh(d,c):
    card(d,480,245,640,330,(60,56,62),pop(c.p))
    if c.p<0.3: return
    for r in range(5):
        pts=[(180+i*20,120+r*62+math.sin(i*0.5+r*2+c.t*2)*14) for i in range(31)]
        d.line(pts,fill=(240,190,90),width=6)
    rnd=random.Random(9)
    for k in range(46):
        x=190+rnd.random()*580; y=110+rnd.random()*265
        ell(d,x,y+math.sin(c.t*3+k)*2,10,10,BLACK,(170,170,185),2)
    txt(d,480,445,"Hạt than + sợi cao su",30,WHITE,4)
def v_heat(d,c):
    tyre(d,480,265,130,c.t,spin=7)
    for k in range(8):
        a=k*math.pi/4+0.4; p=(c.t*0.9+k*0.13)%1
        x=480+(150+110*p)*math.cos(a); y=265+(140+80*p)*math.sin(a)
        pts=[(x+math.sin(j*1.8+c.t*8)*8,y-j*9) for j in range(5)]
        d.line(pts,fill=(255,int(120+100*p),40),width=6)
    txt(d,480,95,"NHIỆT THOÁT RA",48*pop(c.p,0.3),YE,6)
    # nhiệt kế
    d.rounded_rectangle([826,140,856,360],14,fill=WHITE,outline=DARK,width=3)
    lv=350-(120+60*math.sin(c.t*1.5)); d.rectangle([834,lv,848,355],fill=RD); ell(d,841,372,26,26,RD,DARK,3)
def v_uv(d,c):
    sun(d,150,150,55,c.t)
    tyre(d,650,265,130,c.t,spin=0.5)
    for k in range(3):
        p=(c.t*0.8+k/3)%1
        x0,y0=215,175+k*25; x1,y1=535,215+k*50
        x=x0+(x1-x0)*p; y=y0+(y1-y0)*p
        d.line([(x,y),(x+(x1-x0)*0.13,y+(y1-y0)*0.13)],fill=(190,110,255),width=10)
    d.arc([495,110,805,420],120,240,fill=YE,width=10)
    txt(d,300,95,"TIA UV",56*pop(c.p),(210,160,255),6)
def v_colors(d,c):
    for i,col in enumerate([(230,70,70),(250,200,40),(60,140,240),(80,190,110)]):
        tyre(d,140+i*227,260-abs(math.sin(c.t*4+i))*22,92*max(0.01,pop(c.p,i*0.2)),c.t,col=col)
    qm(d,480,105,100*pop(c.p,0.8),c.t)
def v_colorx(d,c):
    for i,col in enumerate([(230,70,70),(250,200,40),(60,140,240),(80,190,110)]):
        x=140+i*227; tyre(d,x,260,92,0.3,col=col,spin=0)
        if c.p>0.2+i*0.2:
            d.line([(x-60,200),(x+60,320)],fill=NAVY,width=16); d.line([(x+60,200),(x-60,320)],fill=NAVY,width=16)
def v_mud(d,c):
    d.rectangle([0,370,960,540],fill=(140,100,60))
    x=-100+min(1,c.p/2.2)*580
    tyre(d,x,300,100,c.t,col=(250,200,40),spin=5,mud=x>260)
    for k in range(14):
        p=(c.t*1.7+k/14)%1
        ell(d,x-80-150*p,380-math.sin(p*math.pi)*(60+k*6),9,7,(120,84,48))
def v_bike(d,c):
    y=310; x=480
    tyre(d,x-150,y,90,c.t,col=(235,80,140),spin=3); tyre(d,x+150,y,90,c.t,col=(235,80,140),spin=3)
    for a,b in [((x-150,y),(x-40,y-120)),((x-40,y-120),(x+20,y)),((x+20,y),(x-150,y)),((x-40,y-120),(x+100,y-120)),((x+100,y-120),(x+20,y)),((x+100,y-120),(x+150,y)),((x+100,y-120),(x+90,y-165))]:
        d.line([a,b],fill=(40,110,220),width=12)
    d.line([(x-72,y-132),(x-12,y-132)],fill=DARK,width=14); d.line([(x+60,y-168),(x+115,y-168)],fill=DARK,width=11)
def v_care(d,c,n):
    checklist(d,c.p,["Đo áp suất khi lốp nguội","Xem độ mòn của gai","Tìm vết nứt, chỗ phồng, đinh","Xem tuổi lốp","Tránh nắng gắt, không quá tải"],n,y0=112,gap=68)
def v_gauge(d,c):
    ell(d,480,265,170,170,WHITE,DARK,6)
    for k in range(11):
        a=math.radians(150+k*24)
        col=GR if 4<=k<=7 else (RD if k>7 else ORG)
        d.line([(480+135*math.cos(a),265+135*math.sin(a)),(480+160*math.cos(a),265+160*math.sin(a))],fill=col,width=12)
    a=math.radians(150+240*(0.55*ease(c.p/1.5))+math.sin(c.t*6)*1.5)
    d.line([(480,265),(480+120*math.cos(a),265+120*math.sin(a))],fill=RD,width=9); ell(d,480,265,18,18,NAVY)
    txt(d,480,345,"ÁP SUẤT",32,NAVY)
    card(d,810,180,230,120,YE,pop(c.p,0.5)); txt(d,810,160,"Theo",30*pop(c.p,0.6),NAVY); txt(d,810,200,"nhà sản xuất",30*pop(c.p,0.6),NAVY,maxw=210)
def v_tread(d,c):
    for i,(x,h,lab,col) in enumerate([(250,90,"GAI CÒN SÂU",GR),(710,32,"MÒN TỚI GỜ: THAY",RD)]):
        d.rectangle([x-180,300,x+180,390],fill=BLACK,outline=DARK,width=3)
        for k in range(5):
            bx=x-180+k*78
            d.rectangle([bx,300-h,bx+48,302],fill=BLACK)
        for k in range(4):
            bx=x-180+k*78+48
            d.rectangle([bx,272,bx+30,300],fill=YE)
        card(d,x,135,340,62,col,pop(c.p,i*0.6)); txt(d,x,133,lab,30*pop(c.p,i*0.6+0.05),WHITE,2,maxw=320)
        txt(d,x,425,"gờ báo mòn màu vàng",24,WHITE)
def v_bulge(d,c):
    tyre(d,420,265,150,0,spin=0)
    g=1+0.12*math.sin(c.t*6)
    ell(d,560,215,42*g,48*g,BLACK,(120,120,135),3)
    ell(d,560,215,70*g,76*g,None,YE,7)
    d.line([(636,215),(700,215)],fill=YE,width=8)
    card(d,810,215,210,110,RD,pop(c.p,0.3)); txt(d,810,193,"PHỒNG =",34*pop(c.p,0.35),WHITE,2); txt(d,810,233,"ĐI THỢ NGAY",30*pop(c.p,0.35),WHITE,2,maxw=195)
def v_code(d,c):
    ell(d,480,640,520,520,BLACK,(90,90,105),4); ell(d,480,640,330,330,(150,156,170),DARK,4)
    q=pop(c.p)
    card(d,480,235,400,110,(52,52,62),q,YE)
    txt(d,415,233,"23",90*q,YE,3); txt(d,545,233,"25",90*q,(90,210,255),3)
    if c.p>0.8:
        card(d,250,125,240,54,YE,pop(c.p,0.8)); txt(d,250,124,"TUẦN 23",32,NAVY)
        card(d,710,125,240,54,(90,210,255),pop(c.p,1.2)); txt(d,710,124,"NĂM 2025",32*pop(c.p,1.2),NAVY)
def v_sum(d,c,n):
    checklist(d,c.p,["Cao su vốn trắng, lốp xưa cũng trắng","Muội than: bền, tản nhiệt, chống UV","Kiểm tra áp suất, gai, vết nứt, tuổi"],n,y0=150,gap=86,x0=110,w=740,mark="tick")
def v_ask(d,c,q_):
    card(d,480,230,760,200,WHITE,pop(c.p))
    txt(d,480,195,"LẦN CUỐI BẠN ĐO ÁP SUẤT LỐP",40*pop(c.p,0.1),NAVY,maxw=700)
    txt(d,480,272,"là khi nào?",44*pop(c.p,0.2),(220,80,40))
    txt(d,480,390,"▼ BÌNH LUẬN ▼",40,YE,5)
def v_bye(d,c):
    tyre(d,730,275,125,c.t,spin=3)
    card(d,330,185,460,96,RD,pop(c.p)); txt(d,330,182,"ĐĂNG KÝ KÊNH",52*pop(c.p,0.1),WHITE,3)
    card(d,330,305,460,96,YE,pop(c.p,0.35)); txt(d,330,302,"BẤM CHUÔNG",52*pop(c.p,0.4),NAVY)
    for k in range(24):
        x=(k*97+30)%960; y=((c.t*90+k*61)%560)-20
        star(d,x,y,9,[RD,YE,GR,BL][k%4],c.t+k)
def v_wood(d,c):
    y=270-abs(math.sin(c.t*9))*14
    ell(d,480,y,135,135,(80,84,95),DARK,4); ell(d,480,y,115,115,(190,140,85),DARK,3); ell(d,480,y,88,88,(20,70,60),DARK,3)
    for k in range(10):
        a=c.t*2+k*math.pi/5; d.line([(480,y),(480+92*math.cos(a),y+92*math.sin(a))],fill=(190,140,85),width=13)
    ell(d,480,y,24,24,(150,105,60),DARK,3)
    txt(d,480,95,"GỖ + SẮT: XÓC!",50*pop(c.p,0.2),YE,6)
def v_rain(d,c,ok):
    d.rectangle([0,385,960,540],fill=(86,90,106))
    for k in range(50):
        x=(k*97)%960; y=(c.t*420+k*53)%340+40
        d.line([(x,y),(x-5,y+18)],fill=(60,130,220),width=3)
    tyre(d,480,265,118,c.t,spin=5)
    d.rectangle([0,376,960,392],fill=(110,180,250))
    if ok:
        for s in (-1,1):
            for k in range(8):
                p=(c.t*1.4+k/8)%1
                ell(d,480+s*(60+260*p),375-math.sin(p*math.pi)*90,8,8,(70,160,245))
    card(d,480,95,460,70,NAVY,pop(c.p)); txt(d,480,93,"RÃNH THOÁT NƯỚC" if ok else "MƯA = TRƠN",38*pop(c.p,0.1),YE)
def v_skid(d,c):
    d.rectangle([0,360,960,540],fill=(86,90,106)); d.rectangle([0,348,960,368],fill=(110,180,250))
    x=480+math.sin(c.t*2.5)*150
    tyre(d,x,240,108,c.t,spin=0.4)
    ell(d,x,240,66,66,None)
    for k in range(3): d.arc([x-190-k*25,210-k*20,x-90,330+k*20],120,240,fill=WHITE,width=5)
    txt(d,480,75,"LƯỚT TRÊN NƯỚC",50*pop(c.p,0.2),(190,30,40),6,WHITE)
def v_press(d,c,m):
    for i,lab in enumerate(["NON","QUÁ CĂNG","ĐÚNG"]):
        x=170+i*310; on=(m==3 and i==2) or (m==1 and i==0) or (m==2 and i==1)
        q=pop(c.p) if on else 1
        card(d,x,250,285,300,YE if on else (245,240,235),1)
        d.rectangle([x-125,335,x+125,350],fill=(90,96,110))
        top,bw=[(215,105),(170,40),(190,75)][i]
        d.rounded_rectangle([x-72-(14 if i==0 else 0),top,x+72+(14 if i==0 else 0),335],60 if i!=1 else 72,fill=BLACK)
        d.rectangle([x-bw*0.85,331,x+bw*0.85,338],fill=RD if i<2 else GR)
        ell(d,x,(top+335)/2,38,38,(195,200,212),DARK,3)
        txt(d,x,135,lab,34*q,NAVY)
    if m==0: txt(d,480,75,"CẢ HAI ĐỀU KHÔNG TỐT",44*pop(c.p),WHITE,5)
def v_size(d,c,hl):
    ell(d,480,700,560,560,BLACK,(100,100,115),4)
    card(d,480,220,780,140,(52,52,62),pop(c.p) if hl==0 else 1,WHITE)
    parts=[("185",250,YE,"RỘNG 185 mm"),("/65",420,GR,"THÀNH 65%"),("R",575,(90,210,255),"BỐ TỎA TRÒN"),("15",690,ORG,"VÀNH 15 inch")]
    for i,(s,x,col,lab) in enumerate(parts):
        on=hl==i+1
        txt(d,x,218,s,96*(pop(c.p) if on else 1),col if (on or hl==0) else (170,170,180),3)
        if hl>=i+1:
            card(d,150+i*220,95,205,56,col,pop(c.p) if on else 1); txt(d,150+i*220,94,lab,25,NAVY,maxw=190)
def v_quiz(d,c,q_,a):
    card(d,480,175,820,130,WHITE,pop(c.p) if a is None else 1); txt(d,480,173,q_,40,NAVY,maxw=780)
    if a is None:
        left=max(1,3-int(max(0,c.p-2.8)))
        ell(d,480,340,70,70,YE,DARK,4); txt(d,480,338,"?" if c.p<2.8 else str(left),80,NAVY)
        d.arc([398,258,562,422],-90,-90+((c.p*120)%360),fill=WHITE,width=9)
    else:
        card(d,480,345,560,120,GR,pop(c.p)); txt(d,480,343,a,64*pop(c.p,0.05),WHITE,4)
