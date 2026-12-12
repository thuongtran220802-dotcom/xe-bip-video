import math
from art import *
from script import SCENES
LINES={s["id"]:[l[1] for l in s["lines"]] for s in SCENES}
LABEL={s["id"]:s["label"] for s in SCENES}
G=452
ORG=(255,140,40)
def label(d,s,col=(255,255,255),y=52,size=44,fill=None):
    if not s: return
    tw=d.textlength(s,font=font(size))
    rr(d,[W/2-tw/2-26,y-34,W/2+tw/2+26,y+34],26,fill or ORG,DARK,3)
    text_c(d,(W/2,y),s,size,col,DARK,3)
def card(d,cx,cy,w,h,col,p=1):
    w*=p;h*=p
    rr(d,[cx-w/2,cy-h/2,cx+w/2,cy+h/2],24*p,col,DARK,3)
def sc_hook(t,T,lt,sid):
    im,d=background(t,scroll=0)
    house(d,820,420,1.0); tree(d,100,410)
    bx=min(300,-150+(t/2.5)*450) if t<2.5 else 300
    bip(d,bx,G,1.5,t,speed=6 if t<2.5 else 0,mouth="smile")
    te=lt[-1]-1.2
    if t<te+1.5:
        s=0.8+0.2*math.sin(t*5); text_c(d,(640,230),"?",int(200*s),YEL,DARK,8)
    if t>te:
        p=min(1,(t-te)/2.2); x=1250-(1250-700)*(1-(1-p)**2)
        dump(d,x,G,1.5,t,speed=6 if p<1 else 0,dirn=-1,tilt=0 if p<1 else min(1,(t-te-2.2)/1.5)*0.9,load=1)
    return im,d
def sc_meet(t,T,lt,sid):
    im,d=background(t); tree(d,900,410)
    bip(d,150,G,1.3,t); dump(d,430,G,1.2,t,dirn=-1,load=0.8); digger(d,780,G,1.0,t,phase=(t*0.25)%1,dirn=-1)
    label(d,"HÔM NAY BÉ HỌC",size=40)
    for i,(s,col) in enumerate([("1  MÀU VÀNG",(230,150,10)),("2  ĐẾM 1 ĐẾN 5",(60,170,80))]):
        p=pop(t,lt[2]+i*2.2)
        if p>0:
            cy=130+i*80; card(d,W/2,cy,400,66,col,p); text_c(d,(W/2,cy),s,int(34*p),WHITE,DARK,3)
    return im,d
def sc_yellow(t,T,lt,sid):
    im,d=background(t)
    dump(d,170,G,1.0,t,load=0.6); digger(d,160,G-95,0.0001,t) if False else None
    label(d,"MÀU VÀNG",col=DARK,size=50,fill=YEL)
    items=[("QUẢ CHUỐI",banana,520),("MẶT TRỜI",sun,680),("HOA HƯỚNG DƯƠNG",sunflower,850)]
    for i,(nm,fn,x) in enumerate(items):
        p=pop(t,lt[2]+i*2.6)
        if p>0:
            card(d,x,290,150,180,WHITE,p)
            if fn is sunflower: sunflower(d,x,260,0.9*p)
            elif fn is sun: sun(d,x,265,1.0*p)
            else: banana(d,x,275,1.0*p)
            text_c(d,(x,360),nm,int(12*p),(180,110,0),WHITE,0)
    return im,d
def sc_digger(t,T,lt,sid):
    im,d=background(t); tree(d,900,410)
    ph=(t*0.35)%1
    e=digger(d,640,G,1.5,t,phase=ph,dirn=-1,bucket_full=(ph>0.4))
    sand(d,200,G,1.2)
    bip(d,150,G+60 if False else G,0.0001,t) if False else None
    label(d,"BÁC MÁY XÚC",size=44,fill=ORG)
    if t>lt[1]: text_c(d,(250,230),"ÙM ÙM ÙM!",40,YEL,DARK,5)
    return im,d
def sc_dump(t,T,lt,sid):
    im,d=background(t); tree(d,900,410)
    k=max(0,min(1,(t-lt[1]-2.0)/2.0)) if t>lt[1]+2.0 else 0
    k=min(k,1)-(0 if t<lt[1]+6.5 else min(1,(t-lt[1]-6.5)/1.5))
    dump(d,520,G,1.8,t,dirn=-1,tilt=k,load=1.0 if k<0.6 else 0.3)
    if k>0.5: sand(d,170,G,1.2+0.3*k)
    label(d,"CHÚ XE BEN",size=44,fill=ORG)
    return im,d
def sc_quiz1(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ÔN LẠI NÀO",size=44,fill=(120,90,220))
    card(d,480,200,440,100,WHITE); card(d,480,340,440,100,WHITE)
    text_c(d,(480,200),"XE BEN, MÁY XÚC MÀU GÌ?",26,DARK,WHITE,0)
    text_c(d,(480,340),"QUẢ CHUỐI MÀU GÌ?",28,DARK,WHITE,0)
    for i,(s,tt) in enumerate([("MÀU VÀNG",lt[1]+1.2),("MÀU VÀNG",lt[2]+3.0)]):
        p=pop(t,tt)
        if p>0:
            cy=200+i*140; card(d,810,cy,230,80,YL,p); text_c(d,(810,cy),s,int(26*p),DARK,WHITE,0)
    return im,d
def sc_count(t,T,lt,sid):
    im,d=background(t); tree(d,900,410)
    n=sum(1 for k in range(1,6) if t>=lt[k])
    ph=0.0
    if t>=lt[1]:
        step=(lt[2]-lt[1]); ph=((t-lt[1])/step)%1 if t<lt[5]+step else 0.0
    digger(d,720,G,1.4,t,phase=ph,dirn=-1,bucket_full=(0.4<ph<0.9))
    for i in range(n): sand(d,110+i*60,G,0.55)
    label(d,"ĐẾM TỪ 1 ĐẾN 5",size=42,fill=(60,170,80))
    if n>0:
        s=1+0.15*math.sin(min(1,(t-lt[n])*4)*math.pi) if t-lt[n]<0.5 else 1
        text_c(d,(300,220),str(n),int(150*s),(230,60,60),WHITE,8)
    return im,d
def sc_count2(t,T,lt,sid):
    im,d=background(t)
    label(d,"ĐẾM XE BEN",size=44,fill=(60,170,80))
    base=lt[1]+1.0; step=1.5
    for i in range(5):
        x=120+i*180
        px=x+ (0 if t>base else 0)
        dump(d,px,G+20,0.62,t,dirn=1,load=0.8)
        if t>=base+i*step:
            p=pop(t,base+i*step)
            text_c(d,(px,230),str(i+1),int(70*p),(230,60,60),WHITE,6)
    if t>lt[2]: text_c(d,(480,150),"5 XE BEN",44,DARK,YEL,6)
    return im,d
def sc_story(t,T,lt,sid):
    im,d=background(t); house(d,150,420,1.1); tree(d,860,410)
    d.rectangle([380,396,900,404],fill=(235,235,235))
    sign=pop(t,lt[1]); 
    digger(d,300,G,1.0,t,phase=(t*0.2)%1,dirn=1); dump(d,640,G,1.0,t,dirn=-1,load=0.7); bip(d,800,G+60,1.0,t,dirn=-1) if False else bip(d,860,G,1.0,t,dirn=-1)
    if sign>0:
        card(d,500,150,420,80,WHITE,sign); text_c(d,(500,150),"SÂN CHƠI MỚI",int(36*sign),(60,170,80),WHITE,0)
    return im,d
def sc_build(t,T,lt,sid):
    im,d=background(t)
    d.rectangle([0,440,W,H],fill=(215,185,120))
    digger(d,230,G+10,1.2,t,phase=(t*0.3)%1,dirn=1,bucket_full=True)
    k=0 if t<lt[1] else min(1,(t-lt[1])/6)
    dump(d,700,G+10,1.3,t,dirn=-1,tilt=0.8*(0 if t<lt[1]+1 else min(1,(t-lt[1]-1)/1.5)),load=1)
    label(d,"CÙNG NHAU LÀM VIỆC",size=40,fill=ORG)
    kid_t=lt[2]
    if t>kid_t:
        hardhat(d,480,300,1.2); text_c(d,(480,350),"MỖI NGƯỜI MỘT VIỆC",24,DARK,YEL,4)
    return im,d
def sc_cheer(t,T,lt,sid):
    im,d=background(t); label(d,"HOAN HÔ!",size=64,fill=(255,120,30))
    slide(d,150,G,1.2); swing(d,380,G,t,1.0)
    kid(d,560,G,1.5,t); kid(d,660,G,1.5,t,col=(230,80,120)); bip(d,840,G,1.1,t,dirn=-1)
    for i in range(24):
        x=(i*83+40)%W; y=((t*90+i*53)%(H+60))-30
        star(d,x,y,12+(i%3)*4,[(255,80,80),(255,210,50),(70,200,120),(80,150,255)][i%4],t+i)
    return im,d
def sc_safe(t,T,lt,sid):
    im,d=background(t,road=False); d.rectangle([0,0,W,H],fill=(255,244,200))
    label(d,"BÉ NHỚ NHÉ",size=48,fill=(220,50,60))
    cx=[140,370,600,830]
    for i in range(4):
        p=pop(t,lt[i]+0.2)
        if p<=0: continue
        card(d,cx[i],290,200,300,WHITE,p)
        if i==0:
            rr(d,[cx[i]-70,230,cx[i]+70,300],8,(255,255,255),RED,4); text_c(d,(cx[i],265),"CẤM VÀO",26,RED,WHITE,0)
            text_c(d,(cx[i],405),"KHÔNG VÀO CÔNG TRƯỜNG",13,DARK,WHITE,0)
        if i==1:
            digger(d,cx[i]+20,340,0.5,t,phase=(t*0.2)%1,dirn=-1); kid(d,cx[i]-50,350,0.9,t); text_c(d,(cx[i],405),"ĐỨNG XA, NẮM TAY BỐ MẸ",12,DARK,WHITE,0)
        if i==2:
            hardhat(d,cx[i],290,2.0); text_c(d,(cx[i],405),"MŨ BẢO HỘ MÀU VÀNG",14,DARK,WHITE,0)
        if i==3:
            text_c(d,(cx[i],270),"BỐ MẸ",36,(60,120,220),WHITE,0); text_c(d,(cx[i],315),"+ BÉ",36,RED,WHITE,0)
            text_c(d,(cx[i],405),"CÙNG ĐỨNG XEM TỪ XA",14,DARK,WHITE,0)
    return im,d
def sc_song(t,T,lt,sid):
    im,d=background(t,scroll=t*160)
    dump(d,300,G,1.3,t,speed=10,dirn=1,load=0.8); digger(d,720,G,1.1,t,phase=(t*0.5)%1,dirn=-1)
    for i in range(5):
        x=(i*200+t*60)%1000-20; y=130+40*math.sin(t*3+i)
        ell(d,x,y,13,10,(255,210,60)); d.line([(x+12,y),(x+12,y-40)],fill=DARK,width=4)
    label(d,"BÀI HÁT XE BEN MÁY XÚC",size=36,fill=(230,70,120))
    return im,d
def sc_quiz2(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ĐỐ VUI CUỐI CÙNG",size=44,fill=(120,90,220))
    qs=[("XE BEN, MÁY XÚC MÀU GÌ?","MÀU VÀNG",(230,150,10)),("MÁY XÚC XÚC MẤY LẦN?","5 LẦN",(60,170,80)),("THẤY XE CÔNG TRÌNH?","ĐỨNG XA",RED)]
    for i,(q,a,col) in enumerate(qs):
        cy=180+i*105
        pq=pop(t,lt[i])
        if pq>0: card(d,500,cy,440,84,WHITE,pq); text_c(d,(500,cy),q,int(24*pq),DARK,WHITE,0)
        pa=pop(t,lt[i]+3.4 if i<2 else lt[2]+4.2)
        if pa>0: card(d,830,cy,230,84,col,pa); text_c(d,(830,cy),a,int(26*pa),WHITE,DARK,3)
    return im,d
def sc_bye(t,T,lt,sid):
    im,d=background(t); bip(d,170,G,1.3,t); dump(d,790,G,1.2,t,dirn=-1)
    label(d,"ĐĂNG KÝ KÊNH XE CỦA CHÍP",size=36,fill=RED)
    p=pop(t,lt[1])
    if p>0:
        a=math.sin(t*9)*0.25*(1 if (t*1.5)%2<1 else 0.2)
        cx,cy=480,300
        pts=[(cx-45,cy+30),(cx-35,cy-30),(cx,cy-55),(cx+35,cy-30),(cx+45,cy+30)]
        d.polygon([(x+a*(cy-y)*0.6,y) for x,y in pts],fill=YEL,outline=DARK)
        ell(d,cx,cy+44,14,12,YEL,DARK)
        rr(d,[cx-110,360,cx+110,416],24,RED,DARK,3); text_c(d,(cx,388),"ĐĂNG KÝ",34,WHITE,DARK,3)
    return im,d
FN={k[3:]:v for k,v in globals().items() if k.startswith("sc_")}
def caption(d,t,lt,ld,sid):
    txt=None
    for i,(a,b) in enumerate(zip(lt,ld)):
        if a-0.1<=t<=a+b+0.6: txt=LINES[sid][i]
    if not txt: return
    f=font(24)
    words=txt.split(); lines=[];cur=""
    for w in words:
        if d.textlength((cur+" "+w).strip(),font=f)>820: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    h=34*len(lines)+16
    rr(d,[60,H-h-14,W-60,H-14],18,(255,255,255),DARK,2)
    for i,l in enumerate(lines): d.text((W/2,H-h-14+8+17+i*34),l,font=f,fill=DARK,anchor="mm")
def frame(sid,t,T,lt,ld):
    im,d=FN[sid](t,T,lt,sid)
    caption(d,t,lt,ld,sid)
    return im.resize((1920,1080),Image.BICUBIC)
