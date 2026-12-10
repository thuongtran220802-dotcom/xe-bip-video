import math
from art import *
from script import SCENES
LINES={s["id"]:[l[1] for l in s["lines"]] for s in SCENES}
LABEL={s["id"]:s["label"] for s in SCENES}
G=452
def label(d,s,col=(255,255,255),y=52,size=44,fill=None):
    if not s: return
    tw=d.textlength(s,font=font(size))
    rr(d,[W/2-tw/2-26,y-34,W/2+tw/2+26,y+34],26,fill or (255,140,40),DARK,3)
    text_c(d,(W/2,y),s,size,col,DARK,3)
def card(d,cx,cy,w,h,col,p=1):
    w*=p;h*=p
    rr(d,[cx-w/2,cy-h/2,cx+w/2,cy+h/2],24*p,col,DARK,3)
def sc_hook(t,T,lt,sid):
    im,d=background(t,scroll=0)
    house(d,820,420,1.0); tree(d,100,410)
    bx=min(300,-150+ (t/2.5)*450) if t<2.5 else 300
    bip(d,bx,G,1.5,t,speed=6 if t<2.5 else 0,mouth="smile")
    te=lt[-1]-1.2
    if t<te+1.5:
        s=0.8+0.2*math.sin(t*5)
        text_c(d,(640,230),"?",int(200*s),YEL,DARK,8)
    if t>te:
        p=min(1,(t-te)/2.2); x=1250-(1250-690)*(1-(1-p)**2)
        truck(d,x,G,1.45,t,speed=6 if p<1 else 0,dirn=-1)
    return im,d
def sc_meet(t,T,lt,sid):
    im,d=background(t); tree(d,880,410); 
    bip(d,230,G,1.5,t); truck(d,700,G,1.4,t,dirn=-1)
    label(d,"HÔM NAY BÉ HỌC",size=40)
    for i,(s,col) in enumerate([("1  MÀU ĐỎ",RED),("2  SỐ 114",(40,120,230))]):
        p=pop(t,lt[2]+i*2.2)
        if p>0:
            cy=150+i*90; card(d,W/2,cy,330,70,col,p); text_c(d,(W/2,cy),s,int(40*p),WHITE,DARK,3)
    return im,d
def sc_red(t,T,lt,sid):
    im,d=background(t)
    truck(d,260,G,1.2,t)
    label(d,"MÀU ĐỎ",col=WHITE,size=54,fill=RED)
    items=[("QUẢ TÁO",apple,560),("QUẢ DÂU",strawberry,700),("HOA HỒNG",rose,850)]
    for i,(nm,fn,x) in enumerate(items):
        p=pop(t,lt[2]+i*2.6)
        if p>0:
            card(d,x,300,130,170,(255,255,255),p)
            fn(d,x,290-10*math.sin(t*3+i),1.25*p)
            text_c(d,(x,372),nm,int(20*p),RED,WHITE,0)
    p=pop(t,lt[0]+3.2)
    if p>0: text_c(d,(260,190),"XE CỨU HỎA",int(34*p),RED,WHITE,5)
    return im,d
def sc_hose(t,T,lt,sid):
    im,d=background(t); tree(d,880,410); 
    truck(d,300,G,1.5,t,lights=True)
    label(d,"VÒI NƯỚC",size=50,fill=(60,150,240))
    if t>lt[1]-0.5: water(d,520,420,860,445,t)
    # hose
    d.arc([430,400,540,470],180,360,fill=(240,200,40),width=7)
    return im,d
def sc_ladder(t,T,lt,sid):
    im,d=background(t); house(d,800,440,1.5)
    p=min(1,max(0,(t-lt[0]-1.5)/5.0))
    truck(d,300,G,1.35,t,ladder=p)
    label(d,"CHIẾC THANG",size=50,fill=(255,150,40))
    if p>0.95:
        star(d,800,230,26+3*math.sin(t*6),YEL,t)
    return im,d
def sc_siren(t,T,lt,sid):
    im,d=background(t,scroll=0)
    truck(d,330,G,1.5,t)
    label(d,"ĐÈN VÀ CÒI HÚ",size=46,fill=(220,50,60))
    for k in range(4):
        p=((t*0.9+k/4)%1)
        r=40+170*p; a=int(255*(1-p))
        d.arc([330+110-r,300-r,330+110+r,300+r],-40,40,fill=(255,200-int(120*p),60),width=6)
    qb=lt[2]+2
    y=G if t<qb else G+min(40,(t-qb)*40)
    xb=700+(0 if t<qb else min(120,(t-qb)*80))
    bip(d,xb,min(y,520),1.2,t,mouth="smile")
    if t>lt[3]-0.5: text_c(d,(xb,300),"NHƯỜNG ĐƯỜNG!",32,YEL,DARK,4)
    return im,d
def sc_quiz1(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ÔN LẠI NÀO",size=44,fill=(120,90,220))
    card(d,480,200,420,100,WHITE); card(d,480,340,420,100,WHITE)
    text_c(d,(480,200),"AI PHUN NƯỚC?",36,DARK,WHITE,0)
    text_c(d,(480,340),"AI LEO LÊN CAO?",36,DARK,WHITE,0)
    for i,(s,tt) in enumerate([("VÒI NƯỚC",lt[1]+2.2),("CHIẾC THANG",lt[2]+3.6)]):
        p=pop(t,tt)
        if p>0:
            cy=200+i*140; card(d,810,cy,230,80,(60,170,80),p); text_c(d,(810,cy),s,int(26*p),WHITE,DARK,3)
    return im,d
def sc_smoke(t,T,lt,sid):
    im,d=background(t,road=True); house(d,330,420,1.5); tree(d,150,410)
    sm=min(1,t/3)
    flame(d,455,400,0.9*sm,t); smoke(d,455,380,t,sm*1.2)
    bip(d,730,G,1.5,t,mouth="o")
    if t>lt[1]-0.2: text_c(d,(730,290),"!",120,RED,DARK,6)
    return im,d
def sc_rules(t,T,lt,sid):
    im,d=background(t,road=False); d.rectangle([0,0,W,H],fill=(255,244,220))
    label(d,"THẤY LỬA THÌ LÀM GÌ?",size=42)
    cx=[180,480,780]
    for i in range(3):
        p=pop(t,lt[1+i]-0.2)
        if p<=0: continue
        card(d,cx[i],290,250,300,(255,255,255),p)
        if i==0:
            flame(d,cx[i],330,0.9*p,t); 
            ell(d,cx[i],290,70*p,70*p,None,(220,30,30),10); d.line([(cx[i]-50*p,240*p+ (1-p)*290),(cx[i]+50*p,340-(1-p)*0-(0))],fill=(220,30,30),width=10) if p>=1 else None
            text_c(d,(cx[i],410),"KHÔNG LẠI GẦN",22,DARK,WHITE,0)
        if i==1:
            x=cx[i]+((t*40)%60)-30
            ell(d,x,250,16,16,(255,200,150),DARK); d.line([(x,266),(x-10,310)],fill=BLUE,width=10); d.line([(x,280),(x+22,296)],fill=BLUE,width=7)
            d.line([(x-10,310),(x-30,340)],fill=DARK,width=8); d.line([(x-10,310),(x+14,336)],fill=DARK,width=8)
            d.polygon([(cx[i]-50,380),(cx[i]+40,380),(cx[i]+40,368),(cx[i]+70,390),(cx[i]+40,412),(cx[i]+40,400),(cx[i]-50,400)],fill=(60,170,80))
            text_c(d,(cx[i],430),"CHẠY RA NGOÀI",22,DARK,WHITE,0)
        if i==2:
            ell(d,cx[i]-30,260,18,18,(255,200,150),DARK); d.line([(cx[i]-30,278),(cx[i]-30,330)],fill=(230,120,40),width=14)
            rr(d,[cx[i]+10,230,cx[i]+100,290],14,(255,255,255),DARK,3); text_c(d,(cx[i]+55,260),"ƠI!",28,RED,WHITE,0)
            text_c(d,(cx[i],410),"BÁO NGƯỜI LỚN",22,DARK,WHITE,0)
    return im,d
def sc_call(t,T,lt,sid):
    im,d=background(t); bip(d,170,G,1.3,t); truck(d,810,G,1.0,t,dirn=-1)
    rr(d,[360,110,600,440],34,(40,40,60),DARK,4); rr(d,[375,150,585,400],14,(200,235,255),DARK,2)
    label(d,"GỌI SỐ CỨU HỎA",size=40,fill=RED)
    for i,ch in enumerate("114"):
        p=pop(t,lt[1]+1.4+i*1.1,0.35)
        if p>0:
            text_c(d,(430+i*60,275),ch,int(110*p),RED,WHITE,4)
    if t>lt[2]:
        s=1+0.08*math.sin(t*6); text_c(d,(480,380),"114",int(46*s),(30,100,220),WHITE,3)
    return im,d
def sc_go(t,T,lt,sid):
    sc=t*350
    im,d=background(t,scroll=sc*0.4)
    house(d,700-(sc*0.1)%1200+300,420,1.0)
    x=-250+t*(1300/T)*1.0
    for i,(cx,col) in enumerate([(520,(60,180,90)),(850,(250,170,40))]):
        near=max(0,min(1,(x-(cx-420))/200))
        yy=G+near*45*(1 if x<cx+300 else 0)
        if x>cx+300: yy=G+max(0,(1-(x-cx-300)/200))*45
        bip(d,cx,min(yy,525),1.2,t,speed=0,color=col)
    truck(d,x,G-8 if x<0 else G,1.5,t,speed=12)
    label(d,"XE CỨU HỎA LÊN ĐƯỜNG!",size=38,fill=RED)
    return im,d
def sc_spray(t,T,lt,sid):
    im,d=background(t); house(d,700,430,1.6); tree(d,880,420)
    fire=1.0 if t<lt[1]+1 else max(0,1-(t-lt[1]-1)/(lt[2]-lt[1]+1.5))
    flame(d,810,420,fire*1.1,t); 
    flame(d,770,330,fire*0.7,t,2)
    smoke(d,810,380,t,fire*1.1+0.1*(fire>0))
    truck(d,250,G,1.5,t)
    if t>lt[0]+1.2:
        y1=420 if fire>0.05 else 400
        water(d,430,430,780,y1,t)
    if fire<=0: star(d,700,200,30,YEL,t)
    return im,d
def sc_cheer(t,T,lt,sid):
    im,d=background(t); label(d,"HOAN HÔ!",size=64,fill=(255,120,30))
    truck(d,300,G,1.5,t,lights=True); bip(d,740,G,1.5,t)
    for i in range(24):
        x=(i*83+40)%W; y=((t*90+i*53)%(H+60))-30
        star(d,x,y,12+(i%3)*4,[(255,80,80),(255,210,50),(70,200,120),(80,150,255)][i%4],t+i)
    return im,d
def sc_safe(t,T,lt,sid):
    im,d=background(t,road=False); d.rectangle([0,0,W,H],fill=(255,244,220))
    label(d,"BÉ NHỚ NHÉ",size=48)
    cx=[165,400,635,870]
    for i in range(4):
        p=pop(t,lt[i]+0.2)
        if p<=0: continue
        card(d,cx[i],290,200,300,WHITE,p)
        if i==0:
            d.rectangle([cx[i]-6,250,cx[i]+6,330],fill=(210,170,110)); ell(d,cx[i],244,12,14,RED,DARK)
            ell(d,cx[i],290,75,75,None,(220,30,30),9); d.line([(cx[i]-52,238),(cx[i]+52,342)],fill=(220,30,30),width=9)
            text_c(d,(cx[i],405),"KHÔNG CHƠI LỬA",19,DARK,WHITE,0)
        if i==1:
            rr(d,[cx[i]-30,260,cx[i]+30,320],8,(230,230,235),DARK,3); d.rectangle([cx[i]-16,238,cx[i]-8,260],fill=DARK); d.rectangle([cx[i]+8,238,cx[i]+16,260],fill=DARK)
            ell(d,cx[i],290,75,75,None,(220,30,30),9); d.line([(cx[i]-52,238),(cx[i]+52,342)],fill=(220,30,30),width=9)
            text_c(d,(cx[i],405),"KHÔNG NGHỊCH Ổ ĐIỆN",16,DARK,WHITE,0)
        if i==2:
            rr(d,[cx[i]-40,230,cx[i]+40,340],14,DARK); rr(d,[cx[i]-30,245,cx[i]+30,320],6,(200,235,255))
            text_c(d,(cx[i],283),"114",28,RED,WHITE,2); text_c(d,(cx[i],405),"CHẠY RA, GỌI 114",19,DARK,WHITE,0)
        if i==3:
            text_c(d,(cx[i],270),"BỐ MẸ",36,(60,120,220),WHITE,0); text_c(d,(cx[i],315),"+ BÉ",36,RED,WHITE,0)
            text_c(d,(cx[i],405),"CÙNG TẬP THOÁT HIỂM",15,DARK,WHITE,0)
    return im,d
def sc_song(t,T,lt,sid):
    im,d=background(t,scroll=t*160)
    truck(d,360,G,1.5,t,speed=10); bip(d,760,G,1.2,t,speed=10)
    for i in range(5):
        x=(i*200+t*60)%1000-20; y=130+40*math.sin(t*3+i)
        ell(d,x,y,13,10,(255,120,160)); d.line([(x+12,y),(x+12,y-40)],fill=DARK,width=4)
    label(d,"BÀI HÁT XE CỨU HỎA",size=40,fill=(230,70,120))
    return im,d
def sc_quiz2(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ĐỐ VUI CUỐI CÙNG",size=44,fill=(120,90,220))
    qs=[("XE CỨU HỎA MÀU GÌ?","MÀU ĐỎ",RED),("SỐ GỌI CỨU HỎA?","114",(40,120,230)),("NGHE CÒI THÌ SAO?","NHƯỜNG ĐƯỜNG",(60,170,80))]
    for i,(q,a,col) in enumerate(qs):
        cy=180+i*105
        pq=pop(t,lt[i]); 
        if pq>0: card(d,500,cy,440,84,WHITE,pq); text_c(d,(500,cy),q,int(28*pq),DARK,WHITE,0)
        pa=pop(t,lt[i]+3.4 if i<2 else lt[2]+4.2)
        if pa>0: card(d,830,cy,230,84,col,pa); text_c(d,(830,cy),a,int((26 if len(a)<10 else 20)*pa),WHITE,DARK,3)
    return im,d
def sc_bye(t,T,lt,sid):
    im,d=background(t); bip(d,170,G,1.3,t); truck(d,790,G,1.2,t,dirn=-1)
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
