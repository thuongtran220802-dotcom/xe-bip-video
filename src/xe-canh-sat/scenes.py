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
        s=0.8+0.2*math.sin(t*5); text_c(d,(640,230),"?",int(200*s),YEL,DARK,8)
    if t>te:
        p=min(1,(t-te)/2.2); x=1250-(1250-690)*(1-(1-p)**2)
        police(d,x,G,1.6,t,speed=6 if p<1 else 0,dirn=-1)
    return im,d
def sc_meet(t,T,lt,sid):
    im,d=background(t); tree(d,880,410)
    bip(d,230,G,1.5,t); police(d,700,G,1.6,t,dirn=-1)
    label(d,"HÔM NAY BÉ HỌC",size=40)
    for i,(s,col) in enumerate([("1  MÀU XANH DƯƠNG",PBLUE),("2  SỐ 113",RED)]):
        p=pop(t,lt[2]+i*2.2)
        if p>0:
            cy=150+i*90; card(d,W/2,cy,420,70,col,p); text_c(d,(W/2,cy),s,int(36*p),WHITE,DARK,3)
    return im,d
def sc_blue(t,T,lt,sid):
    im,d=background(t)
    police(d,260,G,1.4,t)
    label(d,"MÀU XANH DƯƠNG",col=WHITE,size=48,fill=PBLUE)
    items=[("BẦU TRỜI",skyc,560),("BIỂN CẢ",wave,700),("VIỆT QUẤT",blueberry,850)]
    for i,(nm,fn,x) in enumerate(items):
        p=pop(t,lt[2]+i*2.6)
        if p>0:
            card(d,x,300,130,170,(255,255,255),p)
            if fn is wave: wave(d,x,262,0.9*p,t)
            elif fn is skyc: skyc(d,x,290,1.0*p)
            else: blueberry(d,x,290,1.0*p)
            text_c(d,(x,372),nm,int(18*p),PBLUE,WHITE,0)
    return im,d
def sc_light(t,T,lt,sid):
    im,d=background(t); tree(d,880,410)
    police(d,330,G,1.8,t)
    label(d,"ĐÈN VÀ CÒI HÚ",size=46,fill=(220,50,60))
    for k in range(4):
        p=((t*0.9+k/4)%1); r=40+170*p
        d.arc([330-r,250-r,330+r,250+r],200,340,fill=(255,200-int(120*p),60),width=6)
    qb=lt[2]+2
    xb=720+(0 if t<qb else min(120,(t-qb)*80)); y=G if t<qb else G+min(40,(t-qb)*40)
    bip(d,xb,min(y,520),1.2,t)
    if t>lt[3]-0.5: text_c(d,(xb,300),"NHƯỜNG ĐƯỜNG!",32,YEL,DARK,4)
    return im,d
def sc_job(t,T,lt,sid):
    im,d=background(t); police(d,230,G,1.6,t); bip(d,700,G,1.3,t); kid(d,860,G,1.3,t)
    label(d,"XE CẢNH SÁT GIÚP GÌ?",size=40,fill=PBLUE)
    for i,s in enumerate(["GIỮ AN TOÀN","TÌM BẠN BỊ LẠC"]):
        p=pop(t,lt[0]+0.8+i*3.0)
        if p>0: card(d,W/2,140+i*80,380,64,(60,170,80),p); text_c(d,(W/2,140+i*80),s,int(32*p),WHITE,DARK,3)
    return im,d
def sc_quiz1(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ÔN LẠI NÀO",size=44,fill=(120,90,220))
    card(d,480,200,420,100,WHITE); card(d,480,340,420,100,WHITE)
    text_c(d,(480,200),"XE CẢNH SÁT MÀU GÌ?",30,DARK,WHITE,0)
    text_c(d,(480,340),"TIẾNG CÒI KÊU SAO?",30,DARK,WHITE,0)
    for i,(s,tt) in enumerate([("XANH DƯƠNG",lt[1]+1.2),("VI VU VI VU",lt[2]+3.0)]):
        p=pop(t,tt)
        if p>0:
            cy=200+i*140; card(d,810,cy,230,80,(60,170,80),p); text_c(d,(810,cy),s,int(24*p),WHITE,DARK,3)
    return im,d
def sc_lost(t,T,lt,sid):
    im,d=background(t); house(d,200,420,1.2); tree(d,880,410)
    bip(d,320,G,1.5,t,mouth="o"); kid(d,620,G,1.7,t,sad=True)
    if t>lt[2]: text_c(d,(620,230),"MẸ ƠI!",40,RED,WHITE,5)
    return im,d
def sc_rules(t,T,lt,sid):
    im,d=background(t,road=False); d.rectangle([0,0,W,H],fill=(220,236,255))
    label(d,"NẾU BÉ BỊ LẠC",size=44,fill=PBLUE)
    cx=[180,480,780]
    for i in range(3):
        p=pop(t,lt[1+i]-0.2)
        if p<=0: continue
        card(d,cx[i],290,250,300,(255,255,255),p)
        if i==0:
            kid(d,cx[i],350,1.2,t); text_c(d,(cx[i],410),"ĐỨNG YÊN",26,DARK,WHITE,0)
        if i==1:
            police(d,cx[i]-20,340,0.8,t); kid(d,cx[i]+70,350,0.9,t); text_c(d,(cx[i],410),"NHỜ CHÚ CẢNH SÁT",18,DARK,WHITE,0)
        if i==2:
            rr(d,[cx[i]-80,230,cx[i]+80,300],14,(255,255,255),DARK,3)
            text_c(d,(cx[i],252),"MẸ: LAN",24,RED,WHITE,0); text_c(d,(cx[i],283),"ĐT: 09xx...",22,PBLUE,WHITE,0)
            text_c(d,(cx[i],410),"NÓI TÊN VÀ SỐ ĐT",18,DARK,WHITE,0)
    return im,d
def sc_call(t,T,lt,sid):
    im,d=background(t); bip(d,170,G,1.3,t); police(d,800,G,1.2,t,dirn=-1)
    rr(d,[360,110,600,440],34,(40,40,60),DARK,4); rr(d,[375,150,585,400],14,(200,235,255),DARK,2)
    label(d,"GỌI SỐ CẢNH SÁT",size=40,fill=PBLUE)
    for i,ch in enumerate("113"):
        p=pop(t,lt[1]+1.4+i*1.1,0.35)
        if p>0: text_c(d,(430+i*60,275),ch,int(110*p),PBLUE,WHITE,4)
    if t>lt[2]:
        s=1+0.08*math.sin(t*6); text_c(d,(480,380),"113",int(46*s),RED,WHITE,3)
    return im,d
def sc_go(t,T,lt,sid):
    sc=t*350
    im,d=background(t,scroll=sc*0.4)
    house(d,700-(sc*0.1)%1200+300,420,1.0)
    x=-250+t*(1300/T)
    for cx,col in [(520,(60,180,90)),(850,(250,170,40))]:
        near=max(0,min(1,(x-(cx-420))/200)); yy=G+near*45*(1 if x<cx+300 else 0)
        if x>cx+300: yy=G+max(0,(1-(x-cx-300)/200))*45
        bip(d,cx,min(yy,525),1.2,t,color=col)
    police(d,x,G,1.6,t,speed=12)
    label(d,"XE CẢNH SÁT LÊN ĐƯỜNG!",size=38,fill=PBLUE)
    return im,d
def sc_help(t,T,lt,sid):
    im,d=background(t); tree(d,880,410)
    police(d,260,G,1.6,t); kid(d,620,G,1.7,t,sad=t<lt[1])
    if t>lt[1]: rr(d,[670,200,880,260],14,(255,255,255),DARK,3); text_c(d,(775,230),"MẸ TÊN LAN!",24,RED,WHITE,0)
    if t>lt[2]: text_c(d,(500,150),"ALO!",50,PBLUE,WHITE,5)
    return im,d
def sc_cheer(t,T,lt,sid):
    im,d=background(t); label(d,"HOAN HÔ!",size=64,fill=(255,120,30))
    police(d,280,G,1.5,t); bip(d,820,G,1.3,t); kid(d,560,G,1.5,t)
    d.line([(620,G-40),(660,G-45)],fill=(255,215,175),width=5)
    kid(d,670,G,1.7,t,col=(230,80,120))
    for i in range(24):
        x=(i*83+40)%W; y=((t*90+i*53)%(H+60))-30
        star(d,x,y,12+(i%3)*4,[(255,80,80),(255,210,50),(70,200,120),(80,150,255)][i%4],t+i)
    return im,d
def sc_safe(t,T,lt,sid):
    im,d=background(t,road=False); d.rectangle([0,0,W,H],fill=(220,236,255))
    label(d,"BÉ NHỚ NHÉ",size=48,fill=PBLUE)
    cx=[165,400,635,870]
    for i in range(4):
        p=pop(t,lt[i]+0.2)
        if p<=0: continue
        card(d,cx[i],290,200,300,WHITE,p)
        if i==0:
            kid(d,cx[i]-25,350,1.0,t); kid(d,cx[i]+30,350,1.3,t,col=(230,80,120)); text_c(d,(cx[i],405),"NẮM TAY BỐ MẸ",17,DARK,WHITE,0)
        if i==1:
            police(d,cx[i],335,0.75,t); text_c(d,(cx[i],405),"LẠC: ĐỨNG YÊN",17,DARK,WHITE,0)
        if i==2:
            rr(d,[cx[i]-40,230,cx[i]+40,340],14,DARK); rr(d,[cx[i]-30,245,cx[i]+30,320],6,(200,235,255))
            text_c(d,(cx[i],283),"113",28,PBLUE,WHITE,2); text_c(d,(cx[i],405),"NHỚ SỐ 113",19,DARK,WHITE,0)
        if i==3:
            text_c(d,(cx[i],270),"BỐ MẸ",36,(60,120,220),WHITE,0); text_c(d,(cx[i],315),"+ BÉ",36,RED,WHITE,0)
            text_c(d,(cx[i],405),"CÙNG TẬP NHỚ SỐ ĐT",15,DARK,WHITE,0)
    return im,d
def sc_song(t,T,lt,sid):
    im,d=background(t,scroll=t*160)
    police(d,360,G,1.6,t,speed=10); bip(d,780,G,1.2,t,speed=10)
    for i in range(5):
        x=(i*200+t*60)%1000-20; y=130+40*math.sin(t*3+i)
        ell(d,x,y,13,10,(255,120,160)); d.line([(x+12,y),(x+12,y-40)],fill=DARK,width=4)
    label(d,"BÀI HÁT XE CẢNH SÁT",size=40,fill=(230,70,120))
    return im,d
def sc_quiz2(t,T,lt,sid):
    im,d=background(t); bip(d,150,G,1.3,t)
    label(d,"ĐỐ VUI CUỐI CÙNG",size=44,fill=(120,90,220))
    qs=[("XE CẢNH SÁT MÀU GÌ?","XANH DƯƠNG",PBLUE),("SỐ GỌI CẢNH SÁT?","113",RED),("NGHE CÒI THÌ SAO?","NHƯỜNG ĐƯỜNG",(60,170,80))]
    for i,(q,a,col) in enumerate(qs):
        cy=180+i*105
        pq=pop(t,lt[i])
        if pq>0: card(d,500,cy,440,84,WHITE,pq); text_c(d,(500,cy),q,int(28*pq),DARK,WHITE,0)
        pa=pop(t,lt[i]+3.4 if i<2 else lt[2]+4.2)
        if pa>0: card(d,830,cy,230,84,col,pa); text_c(d,(830,cy),a,int((26 if len(a)<8 else 19)*pa),WHITE,DARK,3)
    return im,d
def sc_bye(t,T,lt,sid):
    im,d=background(t); bip(d,170,G,1.3,t); police(d,790,G,1.4,t,dirn=-1)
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
