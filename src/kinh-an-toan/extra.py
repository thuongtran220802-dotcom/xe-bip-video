import math
from kit import *

def car_side(d,x,y,s=1,t=0,col=(60,150,255),spin=3,old=False):
    X=lambda v:x+v*s; Y=lambda v:y+v*s
    d.ellipse([X(-120),Y(-6),X(120),Y(8)],fill=(15,20,35))
    if old:
        d.rounded_rectangle([X(-100),Y(-60),X(100),Y(-26)],8*s,fill=col,outline=DARK,width=3)
        d.rounded_rectangle([X(-40),Y(-105),X(40),Y(-60)],6*s,fill=col,outline=DARK,width=3)
        d.rectangle([X(-34),Y(-98),X(34),Y(-62)],fill=(195,234,255))
    else:
        d.rounded_rectangle([X(-110),Y(-66),X(110),Y(-26)],14*s,fill=col,outline=DARK,width=3)
        d.polygon([(X(-60),Y(-66)),(X(-38),Y(-108)),(X(40),Y(-108)),(X(72),Y(-66))],fill=col,outline=DARK,width=3)
        d.polygon([(X(-48),Y(-68)),(X(-32),Y(-100)),(X(34),Y(-100)),(X(58),Y(-68))],fill=(195,234,255))
    for wx in (-62,62): ell(d,X(wx),Y(-26),24*s,24*s,BLACK); wheel(d,X(wx),Y(-26),17*s,t,spin)

def v_belt(d,c,k):
    # cảnh cắt ngang người ngồi trong xe
    d.rounded_rectangle([200,120,760,440],40,fill=(52,66,100),outline=DARK,width=4)
    d.rectangle([200,400,760,440],fill=(40,50,76))
    d.polygon([(560,120),(640,120),(700,300),(560,300)],fill=(195,234,255))
    d.rounded_rectangle([330,270,420,420],20,fill=(120,90,70),outline=DARK,width=3)   # lưng ghế
    d.rounded_rectangle([330,380,560,420],14,fill=(120,90,70),outline=DARK,width=3)   # đệm ghế
    d.rounded_rectangle([430,240,490,390],22,fill=ORG,outline=DARK,width=3)           # thân
    d.line([(460,385),(540,385)],fill=NAVY2,width=20); d.line([(540,385),(550,430)],fill=NAVY2,width=18)
    ell(d,462,205,34,36,SKIN,DARK,3); ell(d,478,200,4,5,DARK)
    d.pieslice([426,168,498,226],180,360,fill=(50,35,30),outline=DARK,width=3)
    col={1:RD,2:RD,3:GR}.get(k)
    q=ease(c.p/0.8)
    if k==1:   # dây ngang hông
        d.line([(380,372),(380+150*q,372)],fill=RD,width=11); tag(d,480,85,"DÂY 2 ĐIỂM: CHỈ NGANG BỤNG",pop(c.p,0.2),RD,WHITE,34)
    elif k==2: # dây chéo + khóa ngang sườn
        d.line([(500,250),(500-110*q,250+120*q)],fill=RD,width=11); ell(d,450,320,14,14,YE,DARK,3)
        tag(d,480,85,"KHÓA NẰM NGANG SƯỜN",pop(c.p,0.2),RD,WHITE,36)
    elif k==3:
        d.line([(380,375),(380+150*q,375)],fill=GR,width=11); d.line([(500,250),(500-110*q,250+125*q)],fill=GR,width=11)
        ell(d,395,375,13,13,YE,DARK,3)
        tag(d,480,85,"DÂY 3 ĐIỂM: HÌNH CHỮ V",pop(c.p,0.2),GR,WHITE,38)
    else: tag(d,480,85,"NGƯỜI NGỒI TRONG XE",pop(c.p,0.2),YE,NAVY,38)

def v_stat(d,c,num,lab,sub=None,col=YE):
    txt(d,480,190,num,150*pop(c.p),col,8,NAVY,maxw=880)
    tag(d,480,320,lab,pop(c.p,0.35),WHITE,NAVY,40)
    if sub: tag(d,480,395,sub,pop(c.p,0.7),GR,WHITE,34)

def v_two(d,c,a,b,ta,tb):
    for i,(lab,tl,cl) in enumerate(((a,ta,BL),(b,tb,GR))):
        q=pop(c.p,i*0.5)
        if q>0:
            card(d,250+i*460,250,400,300,WHITE,q)
            txt(d,250+i*460,170,lab,38*q,NAVY,maxw=360); txt(d,250+i*460,260,tl,44*q,cl,3,WHITE,maxw=360)
    tag(d,480,90,"SO SÁNH",pop(c.p,0.1),YE,NAVY,34)

def v_carshow(d,c,s,col=BL,old=False):
    d.rectangle([0,420,960,540],fill=(60,64,80))
    car_side(d,480,430,2.4,c.t,col=col,old=old,spin=3)
    tag(d,480,90,s,pop(c.p,0.2),YE,NAVY,40)

def v_line(d,c,k):
    d.rectangle([0,380,960,540],fill=(50,56,76)); d.rectangle([0,376,960,386],fill=(90,98,120))
    n=7 if k else 0
    for i in range(7):
        x=(i*150+c.gt*60)%1100-80
        if k==0: break
        car_side(d,x,372,0.9,c.t,col=(30,30,40) if i%2==0 else (60,60,70),old=True,spin=2)
    for i in range(8):
        wx=60+i*120; ph=math.sin(c.t*4+i)*4
        person(d,wx,380,0.62,ORG if i%2 else BL,c.t)
        d.line([(wx+12,300+ph),(wx+34,320+ph)],fill=DARK,width=3)
    if k==0: tag(d,480,90,"TRƯỚC: XE ĐỨNG YÊN, NGƯỜI ĐI LẠI",pop(c.p,0.2),RD,WHITE,34)
    else: tag(d,480,90,"SAU: XE CHẠY, NGƯỜI ĐỨNG YÊN",pop(c.p,0.2),GR,WHITE,36)

def v_hours(d,c):
    h=ease(c.p/1.2)
    d.rounded_rectangle([140,150,140+700*h,230],18,fill=RD,outline=DARK,width=3); txt(d,490,190,"TRƯỚC: 12,5 GIỜ / XE",34,WHITE,3)
    w=700*93/750*h
    d.rounded_rectangle([140,290,140+w,370],18,fill=GR,outline=DARK,width=3)
    if h>0.9: txt(d,140+w+160,330,"SAU: 93 PHÚT",36,WHITE,3,anchor="mm")
    tag(d,480,90,"LẮP KHUNG XE (THEO HENRY FORD)",pop(c.p,0.1),YE,NAVY,32)

def v_prices(d,c,vals):
    mx=max(v for _,v,_ in vals)
    for i,(lab,v,cl) in enumerate(vals):
        cl={"RD":RD,"GR":GR}.get(cl,cl)
        q=ease((c.p-i*0.4)/0.8)
        if q<=0: continue
        h=230*v/mx*q; x=200+i*230
        d.rounded_rectangle([x-70,440-h,x+70,440],14,fill=cl,outline=DARK,width=3)
        txt(d,x,440-h-26,f"${v}",36,WHITE,3); txt(d,x,468,lab,26,WHITE)
    tag(d,480,85,"GIÁ MỘT CHIẾC MODEL T (USD)",pop(c.p,0.1),YE,NAVY,34)
