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

def v_drops(d,c,s):
    d.rectangle([0,0,960,540],fill=(70,90,120))
    for i in range(80):
        x=(i*83)%960; y=(i*47+c.t*420)%540
        d.line([(x,y),(x-6,y+22)],fill=(190,215,240),width=3)
    d.rectangle([0,430,960,540],fill=(50,56,76))
    car_side(d,480,440,2.2,c.t,col=BL,old=False,spin=3)
    tag(d,480,90,s,pop(c.p,0.2),YE,NAVY,36)
