from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
from sc_nguoc import bigcar
from sc_guong import mirror,rear,bikef
VOICES={'sp':(9,1.1,-1),'ba':(1,1.05,-1),'gh':(6,1.03,1)}
HEAD='VÕ LÂM PHÁI MỞ CỬA'
FINE_TAGS=('f1','f2')
SOFT=('ship','home','heart')
ST=Street(False,66)
RED='#d8362e'
def sp(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-270,130),ra=(270,130),bl=0,t=0,arms=1,legs=1,c=RED):
    """sư phụ Cánh Cửa: cửa ô tô, râu bạc, búi tóc. gốc = giữa mặt (ô kính)"""
    g.push(x,y,rot,s);sw=sin(t*2.4)*10
    if legs:
        for sx in(-1,1):limb(g,(sx*70,330),(sx*76,430),0,'#f4e8d0',44);g.blob([(sx*76-40,456),(sx*76-34,424),(sx*76+26,422),(sx*76+58,456)],'#3a3040',5)
    if arms:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*170,150),p,sx*-26,'#f4e8d0',52);g.ell(p[0],p[1],34,34,SK,5)
    g.blob([(-190,-60),(-120,-190),(60,-206),(170,-190),(196,-60),(200,250),(160,350),(-150,350),(-196,250)],c,9)
    g.blob([(-150,-66),(-96,-160),(56,-172),(140,-160),(158,-60),(158,56),(-156,56)],'#cfeefa',6)
    g.poly([(-80,-140),(-40,-150),(-110,40),(-146,40)],hx('#ffffff',.5),0,soft=False)
    g.ln([(-186,110),(192,110)],dk(c,.35),8);g.box(80,140,92,34,16,'#e8edf4',5);g.box(92,150,66,12,6,'#8d96a5',0)
    g.ell(0,-232,44,38,'#ffffff',5);g.ln([(-76,-236),(76,-250)],'#a8683a',13,4);g.blob([(-70,-190),(-40,-216),(40,-218),(76,-194),(0,-184)],'#ffffff',5)
    for sx in(-1,1):eye(g,sx*58,-46,40,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.glow(sx*108,10,30,'#ff6a5a',.6)
    k={'angry':.45,'sad':-.4}.get(mood,0)
    for sx in(-1,1):g.blob([(sx*26,-98+k*30),(sx*70,-122-k*10),(sx*118,-108-k*26),(sx*160,-72+sw*.6),(sx*112,-88-k*16),(sx*66,-96)],'#ffffff',4)
    g.blob([(-66,44),(0,30),(66,44),(96,110),(60,230),(14+sw,330),(-14+sw,330),(-60,230),(-96,110)],'#ffffff',6);[g.ln([(q,120),(q*.7+sw*.7,250)],'#d8dce8',6) for q in(-44,0,44)]
    g.blob([(-100,34),(-50,14),(0,28),(50,14),(100,34),(120,66),(54,50),(0,46),(-54,50),(-120,66)],'#ffffff',5);mouth(g,0,76,66,o,mood)
    g.pop()
def mount(g,t,c=('#ffb87a','#fff0c8')):
    g.lin(0,0,0,1200,(0,c[0]),(1,c[1]));g.c.paint();g.glow(770,520,380,'#fff6d0',.8);g.ell(770,520,120,120,'#ff7a4a',0)
    for y,cc,sd in((860,'#d8a08a',1),(980,'#a87a8a',2),(1100,'#6a5a7a',3)):
        r=random.Random(sd);p=[(-100,1400)]
        for i in range(8):p.append((-100+i*185,y-(r.random()*230 if i%2 else -30)))
        g.blob(p+[(1250,1400)],cc,0)
    [cloud(g,(i*430+t*22)%1500-200,900+(i%2)*110,1.3,'#ffffff',.55) for i in range(4)];g.c.rectangle(0,1220,W,H);g.lin(0,1220,0,H,(0,'#c8a070'),(1,'#7a5a40'));g.c.fill();[g.ln([(0,1300+i*110),(W,1300+i*110)],'#a87c50',4) for i in range(6)]
def bamboo(g,xs,t):
    for i,x in enumerate(xs):
        q=sin(t*1.5+i)*8;[g.box(x-17+q*(1-k/7),1230-(k+1)*165,34,160,10,'#6ab04a',5) for k in range(7)];[g.push(x+q*(1-k/7),1230-k*165,sx*.9) or (g.blob([(0,0),(-14,-60),(0,-130),(14,-60)],'#4a9a3a',3),g.pop()) for k in(3,5) for sx in(-1,1)]
def dojo(g,t):
    g.lin(0,0,0,1240,(0,'#8a3a2a'),(1,'#d8885a'));g.c.paint();[g.box(a,360,250,800,6,'#fff3d8',9) or [g.ln([(a+q,360),(a+q,1160)],'#8a5030',7) for q in(83,166)] or [g.ln([(a,360+q),(a+250,360+q)],'#8a5030',7) for q in(200,400,600)] for a in(-60,220,610,890)]
    g.box(-60,1200,1200,800,0,'#c88a50',8);[g.ln([(540+(i-4)*160,1200),(540+(i-4)*290,H)],'#9a6030',5) for i in range(9)]
    for sx in(-1,1):x=540+sx*430;g.ln([(x,-20),(x,430)],'#3a2020',8);g.glow(x,500,170,'#ffb84a',.6);g.ell(x,500,70,84,'#e8362e',7);g.box(x-40,408,80,20,6,'#ffd83a',4);g.box(x-40,574,80,20,6,'#ffd83a',4)
def tcar(g,x,y,s,a,c='#ffb52e',drv=1,mood=0):
    """ô tô nhìn từ trên, đầu xe hướng lên, cửa lái bên trái mở góc a"""
    g.push(x,y,0,s);[g.box(sx*92-15,b,30,66,10,'#22232c',4) for sx in(-1,1) for b in(-150,90)];g.box(-94,-210,188,420,54,c,8);g.box(-72,-104,144,64,18,'#a8dcf2',5);g.box(-66,-34,132,130,12,li(c,.25),5);g.box(-70,112,140,46,14,'#a8dcf2',5);[g.ell(sx*62,-196,20,12,'#fff9d0',3) for sx in(-1,1)]
    if drv:g.ell(-32,-18,34,34,'#2b1a22',5);g.ell(-32,-24,20,14,SK,0)
    g.push(-94,-70,-0+a);g.box(-10,0,20,136,8,dk(c,.12),6);g.pop();g.pop()
def tbike(g,x,y,k,c,hat=0,box=0,hc='#ffcf2e',sh='#2f9be8'):
    g.push(x,y,0,k);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,c,5);g.ln([(-56,-58),(56,-58)],'#33343f',13);[g.ell(sx*62,-74,17,12,'#cfeefa',4) for sx in(-1,1)]
    if box:g.box(-52,34,104,84,10,'#3a9ae0',5)
    g.ell(0,-5,52,38,sh,4)
    if hat:g.ell(0,-12,56,56,'#ecd08a',5);[g.ell(0,-12,q,q,'#c8a458',0,soft=False,al=.25) for q in(40,24)];g.ell(0,-12,6,6,'#a88040',0)
    else:g.ell(0,-12,33,35,hc,5)
    g.pop()
def troad(g,off):
    g.col('#8ac878');g.c.paint();g.c.rectangle(90,0,860,H);g.col('#5a5f70');g.c.fill();[g.c.rectangle(q,0,16,H) or (g.col('#fff'),g.c.fill()) for q in(110,)];g.c.rectangle(934,0,150,H);g.col('#c8bfb4');g.c.fill();[g.c.rectangle(928,y,18,60) or (g.col('#d8443a' if (y//60)%2 else '#fff'),g.c.fill()) for y in range(0,H,60)];[g.c.rectangle(452,y+off%170-170,16,90) or (g.col('#fff'),g.c.fill()) for y in range(0,H+200,170)];[g.ell(20,y+off%430-200,80,76,'#4aa84a',5) for y in range(0,H+300,430)]
def eggs(g,x,y,s,n=3):
    for i in range(n):
        g.box(x-105*s,y-(i+1)*62*s,210*s,60*s,8*s,'#c99a62',5);[g.ell(x+(-78+q*39)*s,y-(i+1)*62*s,19*s,24*s,'#fff3e0',4) for q in range(5)]
def ba(g,x,y,s,o,t,mood='n',lk=(.3,0),bl=0):
    ride(g,x,o,t*9,mood,lk=lk,who='nu',s=s,y=y+sin(t*24)*3,col='#3aa88a',bl=bl);eggs(g,x-275*s,y-296*s+sin(t*24)*4,s*1.02,3)
def ship(g,x,y,s,o,t,mood='n',lk=(.4,0),bl=0,v=9):
    ride(g,x,o,t*v,mood,lk=lk,s=s,y=y+(sin(t*24)*3 if v else 0),col='#2f9be8',bl=bl);g.box(x-385*s,y-500*s,210*s,206*s,14*s,'#2f7fd8',7);g.tx('HÀNG',x-280*s,y-400*s,58*s,'#fff');g.tx('DỄ VỠ',x-280*s,y-340*s,46*s,'#ffd83a')
def seat(g,t,far,o,mood,lk,q=1,lean=0,bl=0):
    """trong xe, nhìn từ phía trước: cửa ở bên phải khung hình"""
    g.lin(0,0,0,H,(0,'#8ad0ee'),(1,'#4a6a8a'));g.c.paint();g.box(-60,480,1200,1500,60,'#4a4458',10);g.box(120,560,520,900,110,'#7a5a48',9);g.box(240,470,280,170,60,'#8a6a56',8)
    g.box(830,430,320,1100,40,RED,10);g.box(860,470,280,340,30,'#cfeefa',7);g.box(850,1130,150,54,24,'#e8edf4',6)
    person(g,400,1700,2.0,o,mood=mood,lk=lk,helmet=False,lh=(-90,70) if far else(-90,60),rh=(90,70),lean=lean,bl=bl);hx_,hy=880,1160
    b=(380-130+lean*330,1700-2.0*265) if far else(380+130,1700-2.0*265)
    p=(b[0]+(hx_-b[0])*q,b[1]+90+(hy-b[1]-90)*q);limb(g,b,p,-14 if far else -20,'#5ab8ff' if far else '#2f9be8',62);hand(g,p[0],p[1],46)
def mark(g,x,y,ok,k,s=1):
    g.push(x,y,0,s*k);g.ell(0,0,84,84,'#1fb457' if ok else '#e8263c',8);g.ln([(-36,0),(-8,30),(40,-30)] if 0 else ([(-36,4),(-8,32)] if ok else [(-32,-32),(32,32)]),'#fff',20);g.ln([(-8,32),(42,-30)] if ok else [(32,-32),(-32,32)],'#fff',20);g.pop()
def girl(g,x,y,s,**k):
    person(g,x,y,s,0,who='nu',shirt='#ffb52e',helmet=False,mood='smile',**k)
def draw(g,n,t,d,T,o):
    te,sf,bb,gh,nu=(o(k) for k in('teo','sp','ba','gh','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        mount(g,t);bamboo(g,(60,1010),t);r=random.Random(4)
        for i in range(12):q=(t*.55+r.random())%1;a=i*2.4;bill(g,540+cos(a)*q*760,900+sin(a)*q*620,q*7+i,1.4)
        sp(g,540,900+sin(t*6)*8,1.15,sf,'angry',(0,0),sin(t*5)*.06,la=(-290,-90+sin(t*10)*24),ra=(290,40-sin(t*10)*24),t=t);title(g,'TUYỆT CHIÊU',t,'#fff',285,120,17);title(g,'BAY 22 CỦ!!!',max(0,t-.45),'#ffd83a',435,146,18)
    elif n=='move':
        troad(g,0);q=ease((t-d*.38)/.14);tcar(g,770,820,1.5,1.15*q);y=1500-ease(t/(d*.42))*300+(0);tbike(g,470,y+30,1.35,'#8a5ae0',hc='#ff8fc0',sh='#ff7fae')
        if q>0:tag(g,'RẦM!',400,600,'#e8263c',t-d*.38,96);[g.ln([(470+cos(a)*110,y-120+sin(a)*40),(470+cos(a)*170,y-120+sin(a)*80)],'#ffd83a',14,4) for a in(-2.4,-1.57,-.7)]
        title(g,'MỞ CỬA KHÔNG NHÌN!',t,'#fff',310,96,16)
    elif n=='intro':
        dojo(g,t);sp(g,540,830,1.2,sf,'smile' if sf<.1 else 'n',(0,0),sin(t*2)*.03,la=(-60,210),ra=(60,210),t=t,bl=bl);g.box(170,215,740,150,20,'#5a2a1a',9);g.tx('PHÁI MỞ CỬA',540,322,100,'#ffd83a',maxw=690)
        if t>d*.5:tag(g,'30 NĂM CHƯA ĐẬP TRÚNG AI',540,1370,'#1b8a5a',t-d*.5,52)
    elif n=='kick':
        dojo(g,t);q=ease((t-d*.5)/.16);u=max(0,t-d*.5);g.push(790+u*420,1000-u*260,u*4);g.box(-130,-300,260,600,16,'#a8683a',9);g.ell(80,10,20,20,'#ffd83a',5);g.pop()
        person(g,360,1500,1.5,te,mood='angry' if te>.1 or q else 'sly',lk=(.8,0),helmet=False,lean=-.22*q,lh=(-150,-40),rh=(130,-70));limb(g,(385,1310),(385+q*250,1420-q*330),-10,'#3a4a80',60) if q else None
        if q:shoe(g,640,1090,-.9);tag(g,'BỐP!!!',700,640,'#e8263c',u,110)
        title(g,'ĐẠP MỘT PHÁT!',t,'#ffd83a',300,110,16)
    elif n=='stop':
        rays(g,t,'#d8362e','#ee5548');sp(g,400,860,1.25,sf,'angry',(.5,.1),sin(t*40)*.01*(t<.5),la=(-250,190),ra=(330,-90),t=t);g.push(400+330*1.25,860-90*1.25,0,1.4*back(t/.25));g.blob([(-60,60),(-66,-20),(-50,-90),(-24,-100),(0,-112),(26,-100),(52,-84),(62,-10),(50,60)],SK,7);[g.ln([(q,-90),(q,-30)],dk(SK,.2),5) for q in(-24,2,28)];g.pop();person(g,860,1500,1.05,0,mood='shock',lk=(-.8,-.4),helmet=False,lh=(-110,-110),rh=(110,-110),sweat=t);title(g,'DỪNG TAY!',t,'#fff',310,160,18)
    elif n=='egg':
        ST.draw(g,T*350,t);ba(g,560,1400,1.25,bb,t,'n' if bb>.1 else 'smile',bl=bl);title(g,'300 QUẢ TRỨNG!',t,'#ffd83a',300,116,16)
    elif n=='ask':
        dojo(g,t);person(g,350,1560,1.7,te,mood='sad' if te<.1 else 'n',lk=(.7,-.3),helmet=False,lh=(-120,-60),rh=(120,-60),sweat=t,bl=bl);sp(g,830,830,.72,0,'sly',(-.7,.1),0,t=t);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',290,108,16)
    elif n in('f1','f2'):
        rays(g,t,*(('#1b7a7a','#2a9696') if n=='f1' else('#b01a3a','#cc3450')));panel(g,t,*(('LÁI Ô TÔ MỞ CỬA ẨU','mở cửa, để cửa mở không bảo đảm an toàn','4–6 CỦ','NGHỊ ĐỊNH 168/2024') if n=='f1' else('MỞ CỬA GÂY TAI NẠN','áp dụng cho người lái ô tô','20–22 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI')),d*(.6 if n=='f1' else .66),'#0a4040' if n=='f1' else '#5a0a1e',570)
        sp(g,250,1120,.66,sf,'angry' if n=='f2' else 'n',(.6,-.4),sin(t*4)*.03,la=(-240,150),ra=(270,-60+sin(t*9)*26),bl=bl,t=t,legs=0)
        if n=='f1':bigcar(g,760,1390,.85,'#ffb52e',0,mood='shock')
        else:
            for i in range(12):lost=i>=2 and t>d*.68;heart(g,600+(i%4)*110,1040+(i//4)*105+(ease((t-d*.68)/.5)*30 if lost else 0),.95,'#ff3b55' if not lost else '#6a4a5a')
    elif n=='book':
        mount(g,t);bamboo(g,(40,1040),t);k=ease(t/.5);g.glow(540,800,560,'#fff0a0',.7);g.box(200,800-k*330,680,k*660+1,10,'#fff3d0',8);[g.box(160,800+sx*k*330-28,760,56,26,'#a8482a',8) for sx in(-1,1)]
        if k>.95:
            g.tx('BÍ KÍP MỞ CỬA',540,590,76,'#a8281e',maxw=600)
            for i,a in enumerate(('MẮT THẦN','TAY XA','HÉ CỬA')):
                if t>.5+i*.3:g.push(540,710+i*140,0,back((t-.5-i*.3)/.25));g.ell(-230,-20,46,46,RED,5);g.tx(str(i+1),-230,2,62);g.tx(a,-150,8,84,'#3a2030',al='l',maxw=430);g.pop()
        sp(g,170,1230,.5,sf,'n',(.5,-.5),0,t=t,bl=bl,legs=0);title(g,'GIA TRUYỀN!',t,'#ffd83a',310,130,17)
    elif n=='s1':
        g.lin(0,0,0,H,(0,'#6ac0f0'),(1,'#2a6aa8'));g.c.paint();title(g,'1. MẮT THẦN',t,'#ffd83a',300,130,17);k=0 if t<d*.42 else(1 if t<d*.68 else 2);head(g,540,1090,2.0,0,((-.9,-.6),(0,-.3),(.9,.1))[k],'n',helmet=False,rot=(-.06,0,.08)[k]);[g.glow(540+sx*82,1075,120,'#7af0ff',.35+.2*sin(t*9)) for sx in(-1,1)]
        for i,(x,s_) in enumerate(((200,'GƯƠNG'),(540,'TRƯỚC'),(880,'SAU'))):
            on=i==k;g.push(x,590,0,1.12 if on else .9);g.box(-150,-120,300,240,36,'#ffd83a' if on else '#dfeaf4',8);g.tx(s_,0,100,54,'#3a2a50')
            if i==0:g.ell(0,-22,96,62,'#2a2c3a',6);g.ell(0,-22,78,46,'#bfeaff',3)
            else:g.poly([(0,-100),(60,-30),(26,-30),(26,36),(-26,36),(-26,-30),(-60,-30)] if i==1 else [(0,42),(60,-30),(26,-30),(26,-96),(-26,-96),(-26,-30),(-60,-30)],'#1b7ad0',5)
            g.pop()
    elif n=='s2':
        a=t<d*.42;u=t if a else t-d*.42;seat(g,t,not a,0,'n' if a else 'smile',(.6,.3),ease(u/.35),.0 if a else .14,bl);title(g,'2. TAY XA',t,'#ffd83a',300,140,17);mark(g,960,900,not a,back((u-.3)/.25) if u>.3 else 0,1.1);tag(g,'TAY GẦN CỬA' if a else 'TAY XA CỬA',330,440,'#e8263c' if a else '#1fa050',u,56)
    elif n=='twist':
        q=ease((t-.4)/(d*.4));seat(g,t,1,0,'shock' if q>.9 and t<d*.7 else 'n',(q*.95,.05),1,.14+.1*q,0)
        if q>.5:
            g.c.new_path();g.c.move_to(640,800);g.c.line_to(1120,560);g.c.line_to(1120,900);g.c.close_path();g.col('#7af0ff',.4);g.c.fill();g.push(1000,700,0,.0001);g.pop();g.c.save();g.rr(862,472,276,336,28);g.c.clip();bikef(g,960,860,.42*(.8+q*.3),t);g.c.restore()
        title(g,'NGƯỜI TỰ XOAY',t,'#fff',290,108,16);title(g,'MẮT TỰ NHÌN!',max(0,t-d*.45),'#ffd83a',415,118,16) if t>d*.45 else None
    elif n=='s3':
        troad(g,0);a=.22*ease((t-.3)/.3)+.95*ease((t-d*.68)/.5);tcar(g,770,840,1.5,a);y=1750-t/(d*.62)*1750;tbike(g,430,y,1.35,'#2f9be8',box=1);tbike(g,300,y+430,1.35,'#3aa88a',hc='#ff8fc0',sh='#8a5ab0');title(g,'3. HÉ CỬA',t,'#ffd83a',300,140,17);tag(g,'HÉ… CHỜ' if t<d*.68 else 'AN TOÀN → MỞ!',330 if t<d*.68 else 420,1290,'#e08a00' if t<d*.68 else '#1fa050',t if t<d*.68 else t-d*.68,66)
    elif n=='kids':
        g.lin(0,0,0,H,(0,'#8ad0ee'),(1,'#4a6a8a'));g.c.paint();g.box(-60,520,1200,1500,60,'#4a4458',10);g.box(60,640,640,900,110,'#7a5a48',9);g.box(830,430,320,1100,40,RED,10);g.box(860,470,280,340,30,'#cfeefa',7);g.box(850,930,150,54,24,'#e8edf4',6)
        person(g,310,1560,1.45,0,who='teo',shirt='#ffb52e',mood='smile' if t<d*.6 else 'shock',lk=(.8,.1),helmet=False,rh=(70,60),bl=bl);q=ease(t/(d*.4))*.88 if t<d*.6 else .5;p=(385+(850-385)*q,1180-220*q);limb(g,(385,1180),p,20,'#ffc85a',46);hand(g,p[0],p[1],36)
        if t>d*.5:mark(g,925,860,False,back((t-d*.5)/.3),1.2)
        sp(g,650,680,.5,sf,'angry' if t>d*.45 else 'n',(-.3,.6),0,t=t,bl=bl,legs=0,arms=0) if 0 else None;title(g,'GHẾ SAU CŨNG PHẢI NHÌN' if t<d*.45 else 'BÉ KHÔNG TỰ MỞ CỬA!',t if t<d*.45 else t-d*.45,'#fff' if t<d*.45 else '#ffd83a',310,84,15)
    elif n=='ship':
        a=t<d*.3
        if a:ST.draw(g,T*300,t);g.c.rectangle(0,0,W,H);g.col('#ff9a50',.2);g.c.fill();ship(g,520,1400,1.35,gh,t,'smile' if gh<.1 else 'n',bl=bl)
        else:
            u=t-d*.3;troad(g,0);tcar(g,770,860,1.5,.2);y=1650-u/(d*.7)*1500;tbike(g,440,y,1.45,'#2f9be8',box=1);tag(g,'CHỜ ANH ẤY QUA ĐÃ',430,1330,'#1fa050',u-.5,60) if u>.5 else None;g.c.rectangle(0,0,W,H);g.col('#ff9a50',.16);g.c.fill()
    elif n=='home':
        g.lin(0,0,0,1240,(0,'#ffe0a8'),(1,'#ffc078'));g.c.paint();g.box(690,380,280,330,14,'#8a5a3a',9);g.box(712,402,236,286,8,'#22265a',5);g.ell(860,480,34,34,'#fff0b0',0);g.ln([(540,0),(540,330)],'#5a3a2a',8);g.poly([(430,420),(480,320),(600,320),(650,420)],'#e8553a',7);g.glow(540,520,520,'#fff3b0',.7);g.c.rectangle(0,1240,W,H);g.col('#b87848');g.c.fill()
        person(g,280,1470,1.3,gh,shirt='#2f7fd8',helmet=False,mood='smile' if gh<.1 else 'n',lk=(.7,.1),lh=(-60,20),rh=(120,-30),bl=bl);girl(g,820,1470,1.05,lk=(-.7,0),lh=(-120,-120+sin(t*9)*20),rh=(70,10),bl=bl);g.box(330,1210,480,40,14,'#a8683a',7);[g.box(q,1250,30,190,6,'#8a5030',5) for q in(370,740)]
        for i,(x,c) in enumerate(((440,'#e8453c'),(570,'#6ac05a'),(700,'#fff'))):g.poly([(x-52,1160),(x+52,1160),(x+30,1208),(x-30,1208)],'#5ab0e8',5);g.ell(x,1158,46,20,c,4);[g.ln([(x-10+q*20,1130-((t*40+q*20)%50)),(x-6+q*20,1100-((t*40+q*20)%50))],hx('#ffffff',.6),7) for q in(0,1)]
        title(g,'CHỈ 3 GIÂY THÔI',t,'#c8361e',300,110,15) if 0 else title(g,'CHỈ 3 GIÂY THÔI',t,'#fff',300,110,16)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#5a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*900,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)];g.c.rectangle(0,1240,W,H);g.col('#2a2a4a');g.c.fill()
        g.box(480,520,660,740,8,'#8a5a4a',8);g.poly([(420,550),(580,360),(1160,360),(1160,550)],'#a8403a',8);q=ease(t/(d*.4));g.glow(780,960,300+380*q,'#ffd070',.75*q);g.box(640,700,270,550,8,'#ffe098',8);girl(g,775,1250,.85,lk=(-.4,.1),lh=(-100,-100+sin(t*9)*20),rh=(60,0),bl=bl)
        g.push(640,700);w=270*(1-q*.75);g.poly([(0,0),(w,0) if q<.1 else (-w*.0-110*q,-30*q),(-110*q,550+40*q) if q>=.1 else(w,550),(0,550)],'#7a4a30',7);g.pop()
        ship(g,300-80*(1-ease(t/(d*.6))),1400,.85,0,0,'smile',lk=(.8,-.1),v=0);sp(g,190,560,.45,sf,'sad' if sf<.1 else 'n',(.6,.5),0,t=t,bl=bl,legs=0,arms=0)
    elif n=='vow':
        mount(g,t,('#7ac0f0','#fff0d0'));bamboo(g,(50,1030),t);a=int(t*3)%2;person(g,540,1450,1.7,te,mood='angry' if te>.1 else 'n',lk=(0,0),helmet=False,lh=(-150,-60) if a else(-60,-160),rh=(60,-160) if a else(150,-60),bl=0);X,Y=540,1450-376*1.7;g.box(X-170,Y-120,340,44,16,RED,6);g.poly([(X+160,Y-110),(X+270,Y-140+sin(t*12)*20),(X+276,Y-86+sin(t*12+1)*20),(X+160,Y-84)],RED,5);[g.ln([(540+sx*(330+k*30),860+k*60),(540+sx*(410+k*30),850+k*60)],'#fff',10) for sx in(-1,1) for k in range(3)];title(g,'LUYỆN CÔNG!',t,'#ffd83a',300,140,17)
    elif n in('fridge','pot'):
        g.lin(0,0,0,1240,(0,'#a8e0d0'),(1,'#e0f4e8'));g.c.paint();[g.ln([(a,0),(a,1240)],'#c8ece0',5) for a in range(0,1100,120)];[g.ln([(0,b),(W,b)],'#c8ece0',5) for b in range(0,1240,120)];g.c.rectangle(0,1240,W,H);g.col('#c89a6a');g.c.fill()
        if n=='fridge':
            op=ease((t-d*.8)/.3);g.box(620,520,360,880,30,'#e8f0f8',9)
            if op>0:g.box(646,860,308,510,12,'#fff8d0',6);[g.box(660,1010+k*150,280,10,3,'#a8c0d0',3) for k in(0,1)];[g.ell(710+k*70,980,30,30,c,4) for k,c in enumerate(('#e8453c','#6ac05a','#ffb52e'))]
            else:g.box(640,850,320,530,16,'#dfe8f2',6)
            g.box(640,540,320,280,16,'#dfe8f2',6);[g.box(664,b,22,120,8,'#8d96a5',4) for b in(640,900)]
            person(g,320,1450,1.55,0,mood='shock' if sin(t*5)>0 else 'sly',lk=(cos(t*5),0),helmet=False,lh=(-90,-20),rh=(140,-60));[g.tx(a,x,760,110,'#e8263c','DejaVu Sans',9) for a,x in(('◄',90),('►',560)) if (cos(t*5)<0)==(x==90)];title(g,'NHÌN TRƯỚC, NHÌN SAU…',t,'#fff',300,88,15);person(g,0,0,.001,who='nu') if 0 else None
        else:
            g.push(0,130);g.box(560,1130,560,60,12,'#a8683a',8);g.box(590,1190,500,260,8,'#c98a5a',7);g.box(680,930,300,200,60,'#ff8a9a',8);g.box(790,1010,80,60,14,'#fff',5);q=ease((t-.3)/.5);g.push(830,930-q*70,.12*q);g.blob([(-160,0),(-130,-60),(0,-84),(130,-60),(160,0)],'#ffffff',7);g.ell(0,-88,24,18,'#5a5a68',5);g.pop();g.pop();[smoke(g,860+i*50,980,t+i*.3,3) for i in(0,1)] if q>.5 else None
            le=.3+.04*sin(t*20);person(g,330,1480,1.6,0,mood='dizzy' if t>d*.55 else 'n',lk=(.6,0),helmet=False,lean=le,lh=(-40,60),rh=(80,60),sweat=t);p=(812,972-q*70);limb(g,(310,1130),p,-6,'#5ab8ff',50);hand(g,p[0],p[1],36);title(g,'TAY XA!',t,'#ffd83a',300,150,17);tag(g,'RẮC!',330,520,'#e8263c',t-d*.6,90) if t>d*.6 else None
    elif n=='date':
        g.lin(0,0,0,H,(0,'#ff9a6a'),(1,'#5a3a7a'));g.c.paint();g.box(60,430,960,760,10,'#fff0d0',9);g.box(40,400,1000,140,16,'#d8362e',8);g.tx('PHỞ NGON',540,500,100,'#ffd83a');g.box(120,620,380,560,8,'#ffdf8a',7);g.c.rectangle(0,1190,W,H);g.col('#5a5f70');g.c.fill()
        person(g,310,1230,.85,0,who='nu',helmet=False,mood='sad' if t>d*.5 else 'smile',lk=(.8,.3));cx=640;g.shadow(cx,1450,400,36);g.push(cx,1440,0,1.35);g.blob([(-190,-190),(-130,-370),(130,-370),(200,-190)],'#ffb52e',8);g.box(-100,-346,230,150,20,'#bfeaff',6);g.c.save();g.c.rectangle(-96,-342,222,144);g.c.clip();head(g,16,-250,.8,te,(cos(t*7),sin(t*3.5)*.6),'n',helmet=False);g.c.restore();g.box(-300,-200,600,140,50,'#ffb52e',8);g.ell(292,-140,16,26,'#fff9d0',4);wheel(g,-180,-56,60,0);wheel(g,180,-56,60,0);g.pop()
        g.push(870,760,0,1);g.ell(0,0,120,120,'#fff',9,soft=False);g.ln([(0,0),(sin(t*9)*90,-cos(t*9)*90)],'#e8263c',10);g.ln([(0,0),(sin(t*.75)*56,-cos(t*.75)*56)],'#222',14);g.pop();title(g,'NHÌN… NHÌN… NHÌN…',t,'#fff',300,100,15)
    elif n=='closed':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#3a2a5a'));g.c.paint();g.ell(880,300,60,60,'#fff3c4',0);g.box(60,430,960,810,10,'#a89a98',9);g.box(40,400,1000,140,16,'#7a2a2a',8);g.tx('PHỞ NGON',540,500,100,'#b89a5a');g.box(110,590,860,640,6,'#8d96a5',7);[g.ln([(110,630+i*44),(970,630+i*44)],'#6a7280',6) for i in range(14)];g.c.rectangle(0,1230,W,H);g.col('#3a3e52');g.c.fill()
        g.push(765,790,.04*sin(t*3));g.box(-230,-80,460,160,16,'#fff3d0',8);g.tx('ĐÓNG CỬA',0,30,84,'#e8263c');g.pop();person(g,290,1470,1.45,nu,who='nu',helmet=False,mood='angry' if nu<.1 else 'n',lk=(.4,-.1),lh=(-100,-60),rh=(120,-100+sin(t*10)*20),bl=bl);person(g,850,1470,1.1,0,mood='sad',helmet=False,lk=(-.7,-.1),sweat=t);[g.tx('ỌT…',985+i*20,1330-((t*70+i*60)%150),48,hx('#ffd83a',.9),ol=7) for i in range(2)]
    elif n=='duh':
        rays(g,t,'#d8362e','#ee5548');sp(g,430,880,1.25,sf,'angry',(.3,0),sin(t*12)*.03,la=(-270,-120),ra=(270,-120),t=t);person(g,890,1500,1.05,0,mood='shock',lk=(-.8,-.4),helmet=False,sweat=t);title(g,'3 GIÂY!',t,'#7af0a0',290,130,17);title(g,'KHÔNG PHẢI 3 TIẾNG!',max(0,t-d*.5),'#ffd83a',425,90,15) if t>d*.5 else None
    elif n=='cta':
        mount(g,t);bamboo(g,(50,1030),t);title(g,'NHÌN 3 GIÂY',t,'#fff',285,122,16);title(g,'RỒI MỚI MỞ CỬA!',max(0,t-.5),'#ffd83a',420,108,16);sp(g,370,970,1.0,sf,'smile' if sf<.1 else 'n',(.1,0),sin(t*3)*.03,la=(-250,110),ra=(270,-60+sin(t*9)*36),t=t,bl=bl);person(g,840,1430,1.1,0,mood='smile',helmet=False,lh=(-60,0),rh=(60,0))
        if t>2.0:tag(g,'GỬI NGƯỜI HAY MỞ CỬA CÁI RẦM',540,545,'#1b7ad0',t-2.0,50)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def gong(L=1.6):t=s.T(L);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((110,2),(166,3),(247,4),(331,6)))*.5
    def wood():return s.sw(900,500,.07)
    A('hook',.0,gong(),.4);[A('hook',.5+k*.4,s.whoosh(.2,500,3000),.35) for k in range(5)];[A('hook',.6+k*.17,s.coin(),.1) for k in range(8)];A('move',.05,s.motor(d('move')*.4,120,160),.2);A('move',d('move')*.38,s.thud(),.65);A('move',d('move')*.44,s.horn(.4),.22);A('intro',.02,gong(),.35);A('intro',d('intro')*.5,s.pop(),.3);A('kick',d('kick')*.45,s.whoosh(.2,500,3000),.5);A('kick',d('kick')*.5,s.thud(),.7);A('stop',.02,gong(1),.4);A('stop',.05,s.thud(),.45)
    A('egg',0,s.motor(d('egg'),80,95),.15);A('egg',.1,s.beep(1500,.12),.2);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.66,s.pop(),.25)
    A('f2',d('f2')*.68,s.down(),.2);A('book',.05,s.whoosh(.5,300,2000),.35);[A('book',.5+k*.3,wood(),.4) for k in range(3)];[A(n,.02,gong(1.1),.3) for n in('s1','s2','s3')];[A('s1',d('s1')*q,s.pop(),.28) for q in(.42,.68)];A('s2',.3,s.buzz(.3),.16);A('s2',d('s2')*.42+.3,s.ding(1318),.26);A('twist',.4,s.whoosh(.6,300,1800),.35);A('twist',d('twist')*.45,s.ding(1568),.22);A('s3',.3,wood(),.4);A('s3',d('s3')*.12,s.motor(d('s3')*.5,110,90),.15);A('s3',d('s3')*.68,s.up(),.22)
    A('kids',d('kids')*.5,s.buzz(.3),.17);A('ship',.05,s.motor(d('ship')*.9,85,80),.1);A('home',.1,s.ding(1046,1.2),.24);A('heart',.1,s.ding(784,1.4),.22);[A('heart',.4+k*.95,s.sw(90,50,.16),.4) for k in range(6)];[A('fridge',.2+k*.62,s.boing(),.16) for k in range(5)];A('fridge',d('fridge')*.8,s.ding(1318),.2);A('pot',.3,s.pop(),.3);A('pot',d('pot')*.6,wood(),.7);A('pot',d('pot')*.62,s.down(),.2)
    [A('date',.1+k*.2,s.beep(1500,.03),.13) for k in range(20)];A('date',d('date')*.85,s.up(),.2);A('closed',.02,s.down(),.28);A('duh',.02,gong(1.2),.35);A('duh',d('duh')*.5,s.boing(),.25);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
