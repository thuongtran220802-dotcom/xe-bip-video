import math
from common import *

BL=(40,130,235); BLD=(25,85,170); MET=(190,198,215)
def said_end(c,i): return c.t>=c.lt[i]+c.ld[i]
def clamp(v): return max(0.0,min(1.0,v))
def ease(t,t0,dur): p=clamp((t-t0)/dur); return p*p*(3-2*p)

# ---------- nhân vật mới ----------
def robot(d,x,y,s,t,legs=1,arms=1,head=1,siren=1,hl=None,hr=None,talk=False,dance=0.0):
    """Bíp biến hình. (x,y)=đất; hl/hr = vị trí bàn tay (toạ độ màn hình)."""
    if legs<=0 and arms<=0 and head<=0:
        bip_(d,x,y,s*1.35,t,0,1,talk); return
    bob=math.sin(t*3)*1.5*s
    ell(d,x,y,75*s,10*s,(60,70,60))
    hip=y-24*s-62*s*legs
    for sg in (-1,1):
        lx=x+sg*30*s
        if legs>0:
            d.rounded_rectangle([lx-14*s,hip-4*s,lx+14*s,y-20*s],9*s,fill=BLD,outline=DARK,width=2)
            d.rounded_rectangle([lx-18*s,y-48*s,lx+18*s,y-22*s],8*s,fill=BL,outline=DARK,width=2)
        wheel(d,lx+sg*4*s,y-19*s,19*s,t,6 if legs<1 else 0)
    top=hip-92*s+bob
    # tay
    if arms>0:
        for sg,hand_ in ((-1,hl),(1,hr)):
            sx,sy=x+sg*56*s,top+22*s
            if hand_ is None:
                sw=math.sin(t*5+sg)*dance
                hand_=(sx+sg*42*s*arms,sy+(52-90*abs(sw))*s*arms) if dance else (sx+sg*34*s*arms,sy+62*s*arms)
            else: hand_=(sx+(hand_[0]-sx)*arms,sy+(hand_[1]-sy)*arms)
            d.line([(sx,sy),hand_],fill=DARK,width=22*s); d.line([(sx,sy),hand_],fill=MET,width=16*s)
            ell(d,sx,sy,15*s,15*s,BLD,DARK,2)
            ell(d,hand_[0],hand_[1],17*s,17*s,YE,DARK,3)
    # thân
    d.rounded_rectangle([x-58*s,top,x+58*s,hip+bob+6*s],18*s,fill=BL,outline=DARK,width=3)
    d.rounded_rectangle([x-42*s,top+12*s,x+42*s,top+52*s],10*s,fill=(190,230,255),outline=DARK,width=2)
    if head<=0:
        eyes(d,x,top+30*s,s,1,blink=(t*1.3)%4<0.12)
    else:
        star(d,x,top+32*s,17*s,YE)
    for sg in (-1,1): ell(d,x+sg*38*s,hip-16*s+bob,9*s,8*s,YE,DARK,2)
    d.rounded_rectangle([x-20*s,hip-22*s+bob,x+20*s,hip-10*s+bob],5*s,fill=WHITE,outline=DARK,width=2)
    if head>0:
        hy=top-58*s*head
        d.rounded_rectangle([x-44*s,hy,x+44*s,hy+60*s],20*s,fill=BL,outline=DARK,width=3)
        d.rounded_rectangle([x-35*s,hy+9*s,x+35*s,hy+52*s],14*s,fill=(215,240,255),outline=DARK,width=2)
        eyes(d,x,hy+25*s,s*0.95,1,blink=(t*1.3)%4<0.12)
        if talk and int(t*7)%2==0: ell(d,x,hy+44*s,8*s,6*s,(120,30,40))
        else: d.arc([x-12*s,hy+32*s,x+12*s,hy+50*s],20,160,fill=DARK,width=3*s)
        if siren>0:
            on=int(t*5)%2==0
            d.rounded_rectangle([x-18*s,hy-14*s*siren,x,hy+1],6*s,fill=(255,60,60) if on else (255,180,180),outline=DARK,width=2)
            d.rounded_rectangle([x,hy-14*s*siren,x+18*s,hy+1],6*s,fill=(180,200,255) if on else (60,110,255),outline=DARK,width=2)

def ambulance(d,x,y,s,t,speed=0,dirn=1,talk=False):
    y=y+(math.sin(t*9)*1.5*s if speed else 0)
    X=lambda v:x+dirn*v*s
    def box(a,b,c,e):
        p,q=sorted((X(a),X(c))); return [p,y+b*s,q,y+e*s]
    ell(d,x,y,112*s,9*s,(60,70,60))
    d.rounded_rectangle(box(-108,-112,44,-24),12*s,fill=WHITE,outline=DARK,width=3)
    d.rounded_rectangle(box(40,-90,108,-24),16*s,fill=WHITE,outline=DARK,width=3)
    d.rectangle(box(-106,-52,106,-40),fill=RD)
    cx=X(-48)
    d.rectangle([cx-9*s,y-104*s,cx+9*s,y-60*s],fill=RD); d.rectangle([cx-22*s,y-91*s,cx+22*s,y-73*s],fill=RD)
    text_c(d,(X(10),y-84*s),"115",int(24*s),RD,WHITE,0)
    d.rounded_rectangle(box(48,-84,96,-56),9*s,fill=(190,230,255),outline=DARK,width=2)
    eyes(d,X(72),y-70*s,s*0.75,dirn,blink=(t*1.1)%5<0.12)
    if talk and int(t*7)%2==0: ell(d,X(88),y-33*s,7*s,6*s,(120,30,40))
    else: d.arc([X(84)-14*s,y-46*s,X(84)+14*s,y-28*s],20,160,fill=DARK,width=3*s)
    on=int(t*6)%2==0
    d.rounded_rectangle(box(-6,-126,16,-110),5*s,fill=(255,60,60) if on else (255,180,180),outline=DARK,width=2)
    d.rounded_rectangle(box(-30,-126,-8,-110),5*s,fill=(180,200,255) if on else (60,110,255),outline=DARK,width=2)
    wheel(d,X(-68),y-18*s,20*s,t,speed*dirn); wheel(d,X(66),y-18*s,20*s,t,speed*dirn)

def cat(d,x,y,s,t,happy=False):
    """(x,y) = chỗ ngồi"""
    col=(255,165,60)
    d.arc([x+8*s,y-42*s,x+46*s,y+2*s],270,90,fill=col,width=9*s)
    ell(d,x,y-18*s,21*s,19*s,col,DARK,2)
    hx,hy=x-2*s,y-46*s
    for sg in (-1,1): d.polygon([(hx+sg*22*s,hy-4*s),(hx+sg*19*s,hy-30*s),(hx+sg*4*s,hy-16*s)],fill=col,outline=DARK,width=2)
    ell(d,hx,hy,23*s,20*s,col,DARK,2)
    for sg in (-1,1):
        ex=hx+sg*9*s
        if happy: d.arc([ex-5*s,hy-7*s,ex+5*s,hy+3*s],180,360,fill=DARK,width=3*s)
        else: ell(d,ex,hy-3*s,5*s,6*s,DARK); ell(d,ex-1*s,hy-5*s,2*s,2*s,WHITE)
        for k in (0,1): d.line([(hx+sg*13*s,hy+(5+k*4)*s),(hx+sg*34*s,hy+(2+k*8)*s)],fill=DARK,width=1.5*s)
    ell(d,hx,hy+5*s,3*s,2.5*s,PINK)
    d.arc([hx-7*s,hy+4*s,hx+7*s,hy+14*s],20,160,fill=DARK,width=2*s)

def bigtree(d,x,base=430):
    d.rectangle([x-20,base-200,x+20,base],fill=(130,85,45),outline=DARK,width=2)
    d.line([(x,base-150),(x-95,base-185)],fill=(130,85,45),width=14)
    for dx,dy,r in [(0,-250,72),(-62,-222,48),(64,-224,50),(30,-285,46),(-36,-282,44)]:
        ell(d,x+dx,base+dy,r,r*.85,(62,165,75))

def bubble(d,cx,cy,txt,col=WHITE,fg=DARK,size=28,p=1):
    if p<=0.02: return
    w=d.textlength(txt,font=font(size))+50
    card(d,cx,cy,w,size+36,col,p)
    if p>0.9: text_c(d,(cx,cy),txt,size,fg,WHITE if fg==DARK else DARK,0 if fg==DARK else 3)

def phone(d,x,y,s,digits="",hl=None):
    d.rounded_rectangle([x-105*s,y-185*s,x+105*s,y+185*s],28*s,fill=(55,60,80),outline=DARK,width=3)
    d.rounded_rectangle([x-90*s,y-165*s,x+90*s,y-95*s],10*s,fill=(215,245,255))
    if digits: text_c(d,(x,y-130*s),digits,int(46*s),RD,WHITE,0)
    keys="123456789*0#"
    for i,k in enumerate(keys):
        kx=x+((i%3)-1)*58*s; ky=y-55*s+(i//3)*62*s
        on=hl==k
        ell(d,kx,ky,(27 if on else 24)*s,(27 if on else 24)*s,YE if on else WHITE,DARK,3 if on else 1)
        text_c(d,(kx,ky),k,int(26*s),DARK,WHITE,0)

def bike(d,x,y):
    for dx in (-40,40):
        ell(d,x+dx,y,28,13,None,DARK,6)
    d.line([(x-40,y),(x-5,y-18),(x+40,y),(x+5,y+4),(x-40,y)],fill=RD,width=7)
    d.line([(x-5,y-18),(x-20,y-30)],fill=DARK,width=5)

# ---------- cảnh ----------
def sc_hook(c):
    t=c.t; im,d=side(t); bigtree(d,790)
    cat(d,710,247,1.1,t)
    na(d,890,G,1.0,t,sad=True)
    if not said(c,2):
        x,mv=approach(t,0,1.2,-160,240); bip_(d,x,G,1.8,t,8 if mv else 0,1,talking(c,"b"))
        card(d,370,70,620,76,WHITE); text_c(d,(370,70),"AI CỨU ĐƯỢC MÈO CON?",40,RD,WHITE,0)
        s=1+0.15*math.sin(t*6); text_c(d,(470,220),"?",int(190*s),YE,DARK,9)
        bubble(d,760,110,"Meo! Meo!",size=26)
    else:
        m=ease(t,c.lt[2],0.8)
        robot(d,300,G,1.25*(1+0.12*math.sin(clamp((t-c.lt[2])/0.8)*math.pi)),t,m,m,m,m,talk=talking(c,"b"))
        if not said(c,3):
            p=pop(t,c.lt[2]); confetti(d,t,28); card(d,430,75,520,90,RD,p); text_c(d,(430,75),"RÔ BỐT CỨU HỘ!",int(44*p) or 1,WHITE,DARK,4)
        else: label(d,"RÔ BỐT CỨU HỘ BÍP",RD,42,cx=420)
    return im,d
def station(d):
    d.rectangle([300,190,700,385],fill=(255,240,220),outline=DARK,width=3)
    d.polygon([(280,190),(500,100),(720,190)],fill=RD,outline=DARK,width=3)
    d.rounded_rectangle([360,200,640,245],10,fill=WHITE,outline=RD,width=4); text_c(d,(500,222),"TRẠM CỨU HỘ",28,RD,WHITE,0)
    for x in (340,520): d.rectangle([x,270,x+140,385],fill=(150,160,180),outline=DARK,width=3)
def sc_meet(c):
    t=c.t; im,d=side(t); station(d)
    x,mv=approach(t,0,2,-120,150); bip_(d,x,G,1.45,t,6 if mv else 0,1,talking(c,"b"))
    ambulance(d,770,G,1.3,t,0,-1,talking(c,"a"))
    label(d,"HÔM NAY BÉ HỌC",ORG,40,cx=420)
    for i,(s,col,ix) in enumerate([("1  GỌI NGƯỜI LỚN GIÚP",PUR,5),("2  SỐ CỨU THƯƠNG: 115",RD,6)]):
        p=pop(t,c.lt[ix])
        if p>0:
            cy=145+i*88; card(d,460,cy,470,72,col,p); text_c(d,(460,cy),s,int(31*p) or 1,WHITE,DARK,3)
    return im,d
def sc_transform(c):
    t=c.t; im,d=bg("blue")
    pr=lambda i: ease(t,c.lt[i],0.9)
    legs,arms,head,sir=pr(2),pr(3),pr(4),pr(5)
    n=sum(1 for i in range(1,6) if said(c,i))
    if said(c,8):
        kl=int((t-c.lt[8])*1.6)%2
        hl=(365,150) if said(c,9) or kl==0 else None
        hr=(595,150) if (said(c,9) and t>c.lt[9]+c.ld[9]*0.35) or (not said(c,9) and kl==1) else None
        robot(d,480,450,1.35,t,1,1,1,1,hl,hr,talking(c,"b"))
    elif n==0: bip_(d,480,440,2.6,t,0,1,talking(c,"b"))
    else:
        if n==1 and legs<=0:
            bip_(d,480,440+abs(math.sin(t*12))*-8,2.6,t,14,1,False)
        else: robot(d,480,450,1.45,t,max(legs,0.02),arms,head,sir,talk=talking(c,"b"),dance=1.0 if said(c,7) else 0)
    if n and not said(c,6):
        p=pop(t,c.lt[n]); ell(d,150,250,80*p,80*p,RD,WHITE,6); text_c(d,(150,250),str(n),int(100*p) or 1,WHITE,DARK,6)
        text_c(d,(815,250),["BÁNH XE","ĐÔI CHÂN","ĐÔI TAY","CÁI ĐẦU","CÒI HÚ"][n-1],40,YE,DARK,6)
    label(d,"BIẾN HÌNH!" if said(c,6) else "ĐẾM CÙNG BÍP",RD if said(c,6) else PUR,44)
    if said(c,6): confetti(d,t,26)
    return im,d
def sc_cat(c):
    t=c.t; im,d=side(t); bigtree(d,760)
    perch=(680,247); 
    robx,mv=approach(t,c.lt[4],3.5,330,520)
    if not said(c,4): robx,mv=330,False
    k=sum(ease(t,c.lt[i],0.9) for i in (6,7,8))
    down=ease(t,c.lt[10],c.ld[10]+1.5)
    shoulder=(robx+56*1.05,G-178*1.05)
    rest=(shoulder[0]+36,shoulder[1]+65)
    hand_=(rest[0]+(perch[0]-rest[0])*k/3, rest[1]+(perch[1]+8-rest[1])*k/3)
    low=(shoulder[0]+85,G-70)
    if down>0: hand_=(perch[0]+(low[0]-perch[0])*down, perch[1]+8+(low[1]-perch[1]-8)*down)
    done=said(c,11)
    robot(d,robx,G,1.05,t,hr=None if done else hand_,talk=talking(c,"b"))
    nx,_=approach(t,c.lt[1]-1.2,1.2,-60,150)
    na(d,nx,G,1.05,t,sad=not said(c,11))
    if done: cat(d,nx+85,G,1.0,t,True)
    elif t>=c.lt[9]+c.ld[9]*0.6 or down>0: cat(d,hand_[0]+4,hand_[1]-10,1.0,t,down>0.9)
    else: cat(d,perch[0]+math.sin(t*25)*(1.5 if said(c,2) else 0),perch[1],1.0,t)
    label(d,"NHIỆM VỤ 1: CỨU MÈO",RD,38,cx=380)
    if said(c,2) and not said(c,4): bubble(d,560,160,"Meo! Meo!",p=pop(t,c.lt[2]))
    if said(c,4) and not said(c,6): bubble(d,330,130,"ĐỪNG TỰ TRÈO CÂY!",RD,WHITE,30,pop(t,c.lt[4]))
    n=sum(1 for i in (6,7,8) if said(c,i))
    if n and not said(c,9): text_c(d,(420,170),str(n),int(120*min(1,pop(t,c.lt[5+n]))) or 1,YE,DARK,8)
    if done: confetti(d,t,24)
    return im,d
def sc_catq(c):
    t=c.t; im,d=bg("cream")
    label(d,"BÉ NHỚ KHÔNG?",PUR,44)
    if not said(c,4):
        bigtree(d,200); cat(d,120,247,1.1,t); na(d,330,430,1.3,t,sad=True)
        if not said(c,2):
            card(d,660,160,470,84,WHITE); text_c(d,(660,160),"CÓ NÊN TỰ TRÈO CÂY?",32,DARK,WHITE,0)
            if said(c,1): check(d,660,310,1.3*pop(t,c.lt[1]),False)
            else: text_c(d,(660,310),"?",int(150+15*math.sin(t*8)),YE,DARK,8)
        else:
            card(d,660,160,470,84,WHITE); text_c(d,(660,160),"BẠN NA NÊN LÀM GÌ?",32,DARK,WHITE,0)
            if said(c,3): bubble(d,660,310,"GỌI NGƯỜI LỚN!",GR,WHITE,40,pop(t,c.lt[3]))
            else: text_c(d,(660,310),"?",int(150+15*math.sin(t*8)),YE,DARK,8)
    else:
        card(d,480,190,760,170,PUR)
        text_c(d,(480,155),"GẶP NGUY HIỂM",54,WHITE,DARK,5)
        text_c(d,(480,230),"GỌI NGƯỜI LỚN!",int(58+4*math.sin(t*9)),YE,DARK,6)
        mom(d,220,455,1.05,t); na(d,740,455,1.15,t); robot(d,480,462,0.66,t,talk=talking(c,"b"),dance=1.0)
    return im,d
def sc_tow(c):
    t=c.t; im,d=side(t); tree(d,60,398)
    pulls=[c.lt[i]+c.ld[i]-0.5 for i in (4,6,8)]
    prog=sum(u*ease(t,a,1.0) for a,u in zip(pulls,(0.18,0.17,0.65)))
    effort=any(a<=t<a+1.0 for a in pulls)
    x=720-90*prog; yy=G+34*(1-prog)
    ell(d,720,470,150,26,(120,80,45),DARK,3)
    rx=250-90*prog
    dump(d,x,yy,1.15,t,speed=6 if effort else 0,dirn=-1,load=0.8)
    if prog<0.9: ell(d,720,478,140,17,(140,95,55)); 
    hand_=(rx+125,G-105)
    robot(d,rx,G,1.05,t,hr=hand_,talk=talking(c,"b"))
    if said(c,3): d.line([hand_,(x-108,yy-48)],fill=(230,180,60),width=7)
    nx=110 if not said(c,4) else 60
    label(d,"NHIỆM VỤ 2: KÉO XE",ORG,40,cx=390)
    for i in (4,6,8):
        a=c.lt[i]
        if a<=t<a+c.ld[i]+1.6:
            f=(t-a)/c.ld[i]
            w="MỘT" if f<0.3 else "HAI" if f<0.52 else "BA" if f<0.75 else "KÉO!"
            text_c(d,(420,190),w,int(90+10*math.sin(t*14)),YE if w!="KÉO!" else RD,WHITE if w=="KÉO!" else DARK,8)
    if said(c,9): confetti(d,t,28)
    return im,d
def sc_fall(c):
    t=c.t; im,d=bg("street"); clouds(d,t,25)
    hurt=True
    na(d,520,462,1.05,t,sad=True); d.line([(505,462),(560,468)],fill=DARK,width=9)
    bike(d,640,462)
    rx,mv=approach(t,c.lt[2]-1.5,1.8,-120,270)
    if t<c.lt[2]-1.5: rx=-200
    robot(d,rx,478,0.9,t,talk=talking(c,"b"))
    if said(c,5):
        mx,mv=approach(t,c.lt[5]-0.6,1.4,1050,420 if False else 780)
        mom(d,mx,475,1.05,t,talking(c,"m"),mv)
    label(d,"NHIỆM VỤ 3: BẠN BỊ NGÃ",RD,36,y=45,cx=480)
    if said(c,1) and not said(c,2): bubble(d,520,260,"Hu hu! Đau quá!",p=pop(t,c.lt[1]))
    if said(c,3) and not said(c,5): bubble(d,520,260,"NGỒI YÊN NHÉ!",GR,WHITE,30,pop(t,c.lt[3]))
    if said(c,8):
        card(d,480,150,520,90,WHITE); text_c(d,(480,150),"SỐ CỨU THƯƠNG LÀ?",36,RD,WHITE,0)
        if said(c,9): bubble(d,480,260,"115",RD,WHITE,80,pop(t,c.lt[9]))
        else: text_c(d,(480,260),str(max(1,3-int(max(0,t-c.lt[8]-c.ld[8])))),90,YE,DARK,7)
    return im,d
def sc_call(c):
    t=c.t; im,d=bg("cream")
    n=0; hl=None
    for k,i in enumerate((1,2,3)):
        if said(c,i):
            n=k+1
            if t<c.lt[i]+c.ld[i]+0.4: hl="115"[k]
    for i in (4,5):
        if c.lt[i]<=t<c.lt[i]+c.ld[i]+2.5:
            f=(t-c.lt[i])/c.ld[i]
            if f>0.4: hl="1" if f<0.82 else "5"
    phone(d,220,285,1.1,"115"[:n],hl)
    label(d,"GỌI CỨU THƯƠNG: 115",RD,38,cx=590)
    if not said(c,6):
        robot(d,780,468,0.95,t,talk=False,dance=1.0 if said(c,4) else 0)
        if n: 
            for k in range(n):
                p=pop(t,c.lt[1+k]); card(d,430+k*95,200,82,110,RD,p); text_c(d,(430+k*95,200),"115"[k],int(72*p) or 1,WHITE,DARK,4)
    else:
        mom(d,800,465,1.45,t,talking(c,"m"))
        items=[("CÓ CHUYỆN GÌ?",6),("ĐANG Ở ĐÂU?",7),("NGHE DẶN, LÀM THEO",9)]
        for k,(s,i) in enumerate(items):
            p=pop(t,c.lt[i])
            if p>0: card(d,545,140+k*90,410,70,WHITE,p); text_c(d,(545,140+k*90),s,int(24*p) or 1,DARK,WHITE,0)
    return im,d
def sc_amb(c):
    t=c.t; im,d=side(t,cl=True); tree(d,900,398)
    y=ease(t,c.lt[1],2.0)
    police(d,840,418-4*y,0.62,t,0,-1,lights=False)
    x,mv=approach(t,0.3,c.lt[3]-0.3,1200,620)
    robx=130
    robot(d,robx,G-12*ease(t,c.lt[2],1.0),0.82,t,talk=talking(c,"b"))
    na(d,330,G,1.05,t,sad=not said(c,5)); mom(d,255,G,0.95,t,talking(c,"m"))
    ambulance(d,x,G+12,1.35,t,6 if mv else 0,-1,talking(c,"a"))
    if said(c,4):
        d.rounded_rectangle([318,G-30,344,G-14],4,fill=WHITE,outline=DARK,width=2)
    label(d,"XE CỨU THƯƠNG ĐẾN",RD,38,cx=420)
    if said(c,1) and not said(c,3): bubble(d,480,160,"NHƯỜNG ĐƯỜNG CHO XE CỨU THƯƠNG",ORG,WHITE,30,pop(t,c.lt[1]))
    if said(c,0) and not said(c,3): bubble(d,740,250,"Ò e! Ò e!",size=30)
    return im,d
def sc_steps(c):
    t=c.t; im,d=bg("mint")
    label(d,"GẶP TAI NẠN: 3 BƯỚC",(30,150,65),40)
    cur=2 if said(c,5) else 1 if said(c,3) else 0
    if said(c,7): cur=-1
    for i,(x,ttl,ix) in enumerate([(175,"BÌNH TĨNH",1),(480,"GỌI NGƯỜI LỚN",3),(785,"GỌI 115",5)]):
        p=pop(t,c.lt[ix])
        if p<=0: continue
        if cur==i or (cur==-1 and int(t*2.5)%3==i): rr(d,[x-148,102,x+148,434],30,ORG)
        card(d,x,268,280,316,WHITE,p)
        if p<0.98: continue
        ell(d,x-108,142,28,28,PUR,DARK,3); text_c(d,(x-108,142),str(i+1),32,WHITE,DARK,2)
        if i==0:
            br=1+0.12*math.sin(t*2)
            ell(d,x,255,62*br,62*br,(190,225,255)); na(d,x,365,1.15,t)
        elif i==1:
            na(d,x-30,365,1.1,t); 
            for k in range(3): d.arc([x-30+10*k,200-10*k,x+40+18*k,280+10*k],300,60,fill=ORG,width=6)
        else: phone(d,x,262,0.55,"115")
        text_c(d,(x,402),ttl,27,DARK,WHITE,0)
    return im,d
def sc_joke(c):
    t=c.t; im,d=bg("pink")
    label(d,"KHÔNG GỌI ĐÙA!",RD,46)
    phone(d,230,285,1.05,"115")
    if said(c,1): check(d,330,400,1.2*pop(t,c.lt[1]),False)
    else: text_c(d,(380,200),"?",int(130+12*math.sin(t*8)),YE,DARK,8)
    ambulance(d,680,330,1.2,t,0,-1,talking(c,"a"))
    if said(c,2) and not said(c,5): bubble(d,660,130,"Số 115 chỉ để cứu người",size=28,p=pop(t,c.lt[2]))
    if said(c,4): bubble(d,720,410,"KHÔNG GỌI ĐÙA!",GR,WHITE,36,pop(t,c.lt[4]))
    if said(c,5): bubble(d,660,130,"Tập gọi bằng điện thoại đồ chơi",size=26,p=pop(t,c.lt[5]))
    bip_(d,450,452,0.85,t,0,1,talking(c,"b"))
    return im,d
def sc_game(c):
    t=c.t; im,d=bg("blue")
    label(d,"AI SẼ ĐẾN GIÚP?",PUR,44)
    ans={4:1,6:2,8:0,10:2}
    cur=None
    for q in ans:
        if said(c,q): cur=q
    shown=cur is not None and said(c,cur+1)
    for i,(x,num,nm,col) in enumerate([(175,"113","CẢNH SÁT",(40,90,200)),(480,"114","CỨU HỎA",RD),(785,"115","CỨU THƯƠNG",(30,150,65))]):
        p=pop(t,c.lt[1+i])
        if p<=0: continue
        win=shown and ans[cur]==i
        if win: rr(d,[x-150,175,x+150,450],30,ORG)
        card(d,x,312,278,255,WHITE,p)
        if p<0.98: continue
        ell(d,x,225,52,34,col,DARK,3); text_c(d,(x,225),num,38,WHITE,DARK,3)
        hop=abs(math.sin(t*8))*12 if win else 0
        if i==0: police(d,x,375-hop,0.85,t,0,1,lights=win)
        elif i==1: truck(d,x+5,375-hop,0.82,t,0,1,lights=win)
        else: ambulance(d,x,375-hop,0.9,t)
        text_c(d,(x,410),nm,28,col,WHITE,0)
    if cur is not None:
        q={4:"NHÀ BỊ CHÁY, GỌI SỐ NÀO?",6:"CÓ NGƯỜI BỊ NGẤT, GỌI SỐ NÀO?",8:"CÓ KẺ TRỘM, GỌI SỐ NÀO?",10:"BỊ THƯƠNG NẶNG, GỌI SỐ NÀO?"}[cur]
        card(d,480,128,640,62,YE); text_c(d,(480,128),q,28,DARK,WHITE,0)
        if not shown: text_c(d,(930,130),str(max(1,3-int(max(0,t-c.lt[cur]-c.ld[cur])))),50,RD,WHITE,6)
    return im,d
def vig(d,i,t):
    d.rectangle([222,320,738,388],fill=(214,205,195))
    if i==0:
        x=330+((t*90)%180); na(d,x,372,1.2,t*1.6,walk=True); mom(d,660,372,0.95,t)
        bubble(d,480,135,"Mẹ ơi!",size=28)
    elif i==1:
        bigtree(d,480,388); na(d,478,250+math.sin(t*5)*4,0.9,t,sad=True); cat(d,385,205,0.9,t)
    elif i==2:
        phone(d,520,240,0.62,"115"); na(d,340,375,1.3,t); bubble(d,330,150,"Hi hi!",size=28)
    else:
        d.rectangle([222,320,738,388],fill=(86,90,106))
        ambulance(d,310+((t*120)%300),375,0.95,t,6,1); police(d,660,335,0.55,t,0,1,lights=False)
def sc_tf(c):
    t=c.t; im,d=bg("blue")
    label(d,"ĐÚNG HAY SAI?",PUR,44)
    cur=None
    for i,q in enumerate([1,3,5,7]):
        if said(c,q): cur=(i,q)
    if cur is None:
        robot(d,480,440,1.0,t,talk=talking(c,"b")); check(d,240,240,1,True); check(d,720,240,1,False); return im,d
    i,q=cur
    rr(d,[210,95,750,400],30,WHITE,DARK,4)
    vig(d,i,t)
    robot(d,100,455,0.6,t)
    if said(c,q+1):
        p=pop(t,c.lt[q+1]); ok=i in (0,3)
        check(d,830,185,1.2*p,ok); text_c(d,(840,300),"ĐÚNG" if ok else "SAI",int(52*p) or 1,GR if ok else RD,WHITE,6)
    else: text_c(d,(850,220),"?",int(130+12*math.sin(t*8)),YE,DARK,8)
    return im,d
VERSE={1:("RÔ BỐT CỨU HỘ",BL),2:("GIÚP BẠN BÈ",PINK),3:("GỌI NGƯỜI LỚN NGAY",PUR),4:("ĐỪNG SỢ NHÉ",GR),
 5:("115 LÀ CỨU THƯƠNG",RD),6:("Ò E Ò E",(40,90,200)),7:("NHƯỜNG ĐƯỜNG",ORG),8:("BÉ NGOAN BÉ GIỎI",PINK),
 10:("RÔ BỐT CỨU HỘ",BL),11:("GIÚP BẠN BÈ",PINK),12:("GỌI NGƯỜI LỚN NGAY",PUR),13:("115 LÀ CỨU THƯƠNG",RD)}
def sc_song(c):
    t=c.t; im,d=side(t)
    cur=None
    for i in VERSE:
        if said(c,i): cur=i
    hop=lambda ph: abs(math.sin(t*5.5+ph))*16
    ax=640+((t*60)%60) if cur in (6,7) else 660
    ambulance(d,ax,G-hop(1.6),0.95,t,6 if cur in (6,7) else 0,-1,talking(c,"n"))
    robot(d,150,G-hop(0),0.9,t,talk=talking(c,"b"),dance=1.0)
    mom(d,330,G-hop(0.8),0.95,t,talking(c,"n")); na(d,430,G-hop(2.4),1.1,t)
    cat(d,860,G-hop(3.1),1.1,t,True)
    for i in range(7):
        x=(i*150+t*70)%1010-30; y=125+30*math.sin(t*3+i)
        col=[RD,YE,GR,PUR][i%4]
        ell(d,x,y,13,10,col,DARK,2); d.line([(x+12,y),(x+12,y-40),(x+26,y-32)],fill=col,width=5)
    label(d,"BÀI VÈ CỨU HỘ",PINK,38,cx=420)
    if cur:
        s,col=VERSE[cur]; card(d,420,150,560,80,col); text_c(d,(420,150),s,int(40+3*math.sin(t*11)),WHITE,DARK,4)
    return im,d
def sc_parents(c):
    t=c.t; im,d=bg("mint")
    label(d,"BỐ MẸ CÙNG BÉ",(30,150,65),42)
    mom(d,105,455,1.7,t,talking(c,"m")); na(d,860,455,1.7,t)
    for i,tx in enumerate(["DẠY CON SỐ BỐ MẸ, ĐỊA CHỈ NHÀ","TẬP GỌI BẰNG ĐIỆN THOẠI ĐỒ CHƠI","DÁN SỐ 113 · 114 · 115","KHEN CON KHI BIẾT NHỜ GIÚP"]):
        p=pop(t,c.lt[i])
        if p<=0: continue
        y=135+i*86; card(d,490,y,540,70,WHITE,p)
        if p>0.9: check(d,255,y,0.42,True); text_c(d,(510,y),tx,23,DARK,WHITE,0)
    return im,d
def sc_quiz(c):
    t=c.t; im,d=bg("pink")
    label(d,"ĐỐ VUI CUỐI CÙNG",PUR,42)
    for i,(q,a,col,qi) in enumerate([("GẶP NGUY HIỂM GỌI AI?","NGƯỜI LỚN",PUR,0),("SỐ GỌI CỨU THƯƠNG?","115",RD,2),("BÍP BIẾN THÀNH GÌ?","RÔ BỐT CỨU HỘ",BL,4)]):
        y=140+i*105
        pq=pop(t,c.lt[qi])
        if pq>0: card(d,330,y,430,82,WHITE,pq); text_c(d,(330,y),q,int(25*pq) or 1,DARK,WHITE,0)
        pa=pop(t,c.lt[qi+1])
        if pa>0: card(d,715,y,290,82,col,pa); text_c(d,(715,y),a,int(28*pa) or 1,WHITE,DARK,3)
    robot(d,900,462,0.55,t,talk=talking(c,"b"))
    if said(c,6): confetti(d,t); text_c(d,(480,440),"100 ĐIỂM!",54,YE,DARK,7)
    return im,d
def sc_bye(c):
    t=c.t; im,d=side(t)
    ambulance(d,850,G,1.0,t,0,-1,talking(c,"a"))
    m=1-ease(t,c.lt[1]+c.ld[1]*0.55,1.0)
    robot(d,140,G,1.0,t,m,m,m,m,talk=talking(c,"b"))
    mom(d,620,G,0.95,t); na(d,700,G,1.05,t)
    label(d,"ĐĂNG KÝ KÊNH XE CỦA CHÍP",RD,34,cx=420)
    p=pop(t,c.lt[2])
    if p>0:
        a=math.sin(t*9)*0.25*(1 if (t*1.5)%2<1 else 0.2); cx,cy=400,235
        pts=[(cx-55,cy+36),(cx-42,cy-36),(cx,cy-66),(cx+42,cy-36),(cx+55,cy+36)]
        d.polygon([(x+a*(cy-y)*0.6,y) for x,y in pts],fill=YEL,outline=DARK,width=3)
        ell(d,cx,cy+52,17,14,YEL,DARK,2)
        rr(d,[cx-130,310,cx+130,375],28,RD,DARK,3); text_c(d,(cx,342),"ĐĂNG KÝ",38,WHITE,DARK,3)
    return im,d
FN={k[3:]:v for k,v in globals().items() if k.startswith("sc_")}
def caption(d,c):
    txt=None
    for i,(a,b) in enumerate(zip(c.lt,c.ld)):
        if a-0.1<=c.t<=a+b+0.6: txt=LINES[c.sid][i]
    if not txt: return
    f=font(23); lines=[]; cur=""
    for w in txt.split():
        if d.textlength((cur+" "+w).strip(),font=f)>840: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    h=31*len(lines)+14; top=540-h-9
    rr(d,[50,top,910,531],16,WHITE,DARK,2)
    for i,l in enumerate(lines): d.text((480,top+7+16+i*31),l,font=f,fill=DARK,anchor="mm")
def frame(sid,t,T,lt,ld):
    c=C(sid,t,T,lt,ld)
    im,d=FN[sid](c)
    caption(d,c)
    return im
