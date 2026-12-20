import math
from kit import *
from extra import *

def sstep(a,b,x):
    q=min(1,max(0,(x-a)/(b-a))); return q*q*(3-2*q)

def v_warn(d,c,s):
    q=pop(c.p)
    if q>0:
        d.polygon([(480,110),(480-130*q,110+220*q),(480+130*q,110+220*q)],fill=YE,outline=DARK,width=6)
        d.rounded_rectangle([468,110+70*q,492,110+150*q],10,fill=NAVY); ell(d,480,110+185*q,15*q,15*q,NAVY)
    tag(d,480,385,s,pop(c.p,0.3),RD,WHITE,38)

def v_year(d,c,y,sub):
    txt(d,480,190,y,190*pop(c.p),YE,10,NAVY); tag(d,480,330,sub,pop(c.p,0.4),WHITE,NAVY,40)
    d.rectangle([120,430,840,444],fill=(70,86,120)); d.rectangle([120,430,120+720*max(0.02,min(1,(int(y)-1950)/80)),444],fill=YE)
    txt(d,120,470,"1950",26,WHITE); txt(d,840,470,"2030",26,WHITE)

def topcar(d,x,y,col,ang=0):
    cs,sn=math.cos(ang),math.sin(ang)
    R=lambda px,py:(x+px*cs-py*sn,y+px*sn+py*cs)
    P=lambda pts:[R(*p) for p in pts]
    d.polygon(P([(-55,-23),(55,-23),(55,23),(-55,23)]),fill=col,outline=DARK,width=3)
    d.polygon(P([(-22,-19),(20,-19),(20,19),(-22,19)]),fill=tuple(int(v*0.8) for v in col),outline=DARK,width=2)
    d.polygon(P([(20,-17),(33,-14),(33,14),(20,17)]),fill=(195,234,255))
    d.polygon(P([(-34,-14),(-22,-17),(-22,17),(-34,14)]),fill=(195,234,255))
    for s in (-1,1): ell(d,*R(54,13*s),4,4,YE)

def crate(d,x,y):
    d.rounded_rectangle([x-22,y-22,x+22,y+22],5,fill=(214,150,70),outline=DARK,width=3)
    d.line([(x-20,y-20),(x+20,y+20)],fill=DARK,width=3); d.line([(x-20,y+20),(x+20,y-20)],fill=DARK,width=3)

def lane(d,cy):
    d.rectangle([0,cy-62,960,cy+62],fill=(86,90,106))
    for k in range(-1,9): d.rectangle([k*130+40,cy-3,k*130+110,cy+3],fill=(250,235,130))

def v_dodge(d,c,mode):
    u=min(1,max(0,(c.p-0.3)/2.4))
    spec=[(210,"lock"),(345,"abs")] if mode=="both" else [(250,mode)]
    for cy,m in spec:
        lane(d,cy); crate(d,700,cy)
        if m=="lock":
            x=110+510*(1-(1-u)**2); y=cy
            d.line([(110,cy-14),(x-40,cy-14)],fill=(40,42,52),width=5); d.line([(110,cy+14),(x-40,cy+14)],fill=(40,42,52),width=5)
            topcar(d,x,y,RD,0)
            if u>=1:
                q=pop(c.p,2.8,0.3)
                if q>0:
                    for k in range(8):
                        a=k*math.pi/4; d.polygon([(678+30*q*math.cos(a),cy+30*q*math.sin(a)),(678+14*q*math.cos(a+0.4),cy+14*q*math.sin(a+0.4)),(678+14*q*math.cos(a-0.4),cy+14*q*math.sin(a-0.4))],fill=YE)
                    txt(d,810,cy-35,"ẦM!",52*q,YE,5,NAVY)
            tag(d,160,cy-48,"BÁNH BỊ KHÓA",1,RD,WHITE,26)
        else:
            f=lambda u:(110+780*sstep(0,1,u), cy-54*(sstep(0.35,0.6,u)-sstep(0.72,0.95,u)))
            x,y=f(u); x2,y2=f(min(1,u+0.015)); ang=math.atan2(y2-y,max(0.01,x2-x))*1.4
            topcar(d,x,y,GR,ang)
            if u>=1:
                q=pop(c.p,2.8,0.3)
                if q>0: txt(d,800,cy+38,"NÉ ĐƯỢC!",42*q,GR,5,NAVY)
            tag(d,160,cy-48,"CÓ ABS",1,GR,WHITE,26)

def wheel_big(d,x,y,r,t,spin):
    ell(d,x,y,r,r,(30,32,40),DARK,4); ell(d,x,y,r*0.62,r*0.62,(190,194,205),DARK,3)
    for k in range(5):
        a=k*2*math.pi/5+t*spin
        d.line([(x,y),(x+r*0.58*math.cos(a),y+r*0.58*math.sin(a))],fill=(110,114,128),width=7)
    ell(d,x,y,r*0.14,r*0.14,(90,94,108),DARK,2)

def v_wheels(d,c):
    wheel_big(d,250,235,100,c.t,0); wheel_big(d,710,235,100,c.t,9)
    for i in range(5):
        ell(d,120-i*30-(c.t*90)%30,350+i*3,12+i*3,9+i*2,(150,154,165))
    tag(d,250,390,"KHÓA CỨNG: TRƯỢT",pop(c.p,0.2),RD,WHITE,32)
    tag(d,710,390,"VẪN QUAY: BÁM ĐƯỜNG",pop(c.p,0.6),GR,WHITE,32)
    d.line([(185,170),(315,300)],fill=RD,width=10); d.line([(185,300),(315,170)],fill=RD,width=10)

def v_pulse(d,c):
    card(d,480,255,780,270,WHITE,pop(c.p))
    if pop(c.p)<0.9: return
    pts=[]
    for i in range(0,141):
        x=110+i*5; ph=((x/52)+c.t*1.6)%1
        y=330-120*(ph/0.72) if ph<0.72 else 210+(ph-0.72)/0.28*80
        pts.append((x,y))
    d.line(pts,fill=BL,width=6)
    d.line([(100,205),(860,205)],fill=RD,width=3)
    txt(d,700,185,"NGƯỠNG BÁNH SẮP KHÓA",22,RD,maxw=300)
    tag(d,480,120,"ÉP – NHẢ – ÉP – NHẢ",1,YE,NAVY,38)
    txt(d,110,372,"ÁP LỰC PHANH",24,GRAY,maxw=200,anchor="lm")

def flowcard(d,cx,cy,k,title,sub,p,col):
    card(d,cx,cy,270,210,WHITE,p)
    if p<0.9: return
    ell(d,cx-100,cy-70,22,22,col,DARK,2); txt(d,cx-100,cy-71,str(k),28,WHITE,2)
    txt(d,cx+12,cy-70,title,34,NAVY,maxw=170)
    txt(d,cx,cy-5,sub[0],26,NAVY,maxw=240); txt(d,cx,cy+28,sub[1],26,NAVY,maxw=240)
    if len(sub)>2: txt(d,cx,cy+61,sub[2],26,NAVY,maxw=240)

def v_flow(d,c,n):
    data=[("CẢM BIẾN",("đo tốc độ quay","của từng bánh xe")),("MÁY TÍNH",("thấy một bánh","sắp khóa cứng")),("VAN PHANH",("nhả áp lực rồi","ép lại rất nhanh"))]
    for i in range(min(n,3)):
        p=pop(c.p) if i==n-1 else 1
        cx=165+i*315
        flowcard(d,cx,255,i+1,data[i][0],data[i][1],p,(BL,ORG,GR)[i])
        if i<2 and (i<n-1 or (i==n-1 and p>0.9) ) and n>i+1:
            d.polygon([(cx+148,255),(cx+168,243),(cx+168,267)],fill=YE,outline=DARK,width=2)
    if n>=3: tag(d,480,420,"LẶP LẠI NHIỀU LẦN MỖI GIÂY",pop(c.p,0.5),YE,NAVY,32)

def v_pedal(d,c):
    off=math.sin(c.t*38)*3; oy=-50
    d.rectangle([0,400,960,540],fill=(60,64,80))
    d.polygon([(420,170+oy),(520,140+oy),(560,330+oy),(450,345+oy)],fill=(70,76,92),outline=DARK,width=4)
    for k in range(5): d.line([(445+k*2,190+k*30+off+oy),(535+k*2,170+k*30+off+oy)],fill=(140,146,160),width=5)
    d.polygon([(360+off,120+oy),(600+off,70+oy),(640+off,170+oy),(380+off,215+oy)],fill=ORG,outline=DARK,width=4)
    for k in range(3):
        d.arc([300-k*20,110-k*20+oy,380+k*20,230+k*20+oy],150,210,fill=YE,width=5)
        d.arc([640-k*20,110-k*20+oy,700+k*20,230+k*20+oy],-30,30,fill=YE,width=5)
    tag(d,480,345,"BÀN ĐẠP RUNG LÀ BÌNH THƯỜNG",pop(c.p,0.3),WHITE,NAVY,34)
    tag(d,480,405,"ĐỪNG NHẢ CHÂN",pop(c.p,0.8),RD,WHITE,40)

def v_abslight(d,c):
    d.rounded_rectangle([200,140,760,300],40,fill=(30,34,46),outline=DARK,width=4)
    on=int(c.t*2)%2==0 or c.p>2
    col=(255,190,30) if on else (90,80,40)
    ell(d,480,220,56,56,None,col,8)
    d.arc([380,170,460,270],110,250,fill=col,width=8); d.arc([500,170,580,270],-70,70,fill=col,width=8)
    txt(d,480,220,"ABS",46,col,0,col)
    tag(d,480,350,"SÁNG LIÊN TỤC → NÊN KIỂM TRA",pop(c.p,0.3),YE,NAVY,36)
    tag(d,480,415,"PHANH THƯỜNG VẪN HOẠT ĐỘNG",pop(c.p,0.8),WHITE,NAVY,30)
