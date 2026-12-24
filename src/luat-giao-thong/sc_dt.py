from lib import *
from sc_den import title,dash,smoke,tag,ride,licence,rays as _r
VOICES={'dt':(6,1.1,2),'oga':(9,1.08,-1.5)}
HEAD='TÒA ÁN ĐỒ VẬT'
FINE_TAGS=('fine','lic1','acc','car')
SOFT=('mom','sorry','heart')
ST=Street(False,11)
def phone(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-150,60),ra=(150,60),bl=0,sweat=0,legs=True,scr='#7fd8ff',arms=True):
    """nhân vật điện thoại, gốc = giữa mặt máy, cao ~340"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):g.ln([(sx*44,160),(sx*48,232)],'#33343f',20,4);g.ell(sx*56,240,34,18,'#ffffff',5)
    if arms:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*96,30),p,sx*-18,'#33343f',18);g.ell(p[0],p[1],24,24,'#ffffff',4)
    g.box(-108,-180,216,360,38,'#3a2f6a',8);g.box(-92,-160,184,320,24,scr,4);g.box(-28,-172,56,12,6,'#15102e',0)
    for sx in(-1,1):eye(g,sx*42,-50,36,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#5a2a9a')
    t={'angry':.36,'sad':-.36}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*42-24,-104+sx*t*28),(sx*42+24,-104-sx*t*28)],'#2a1a5a',11)
    g.glow(-62,12,26,'#ff4a7a',.6);g.glow(62,12,26,'#ff4a7a',.6);mouth(g,0,48,66,o,mood)
    for i in range(3):g.ell(-44+i*44,126,13,13,['#ff6a7a','#ffd83a','#4ad07a'][i],3)
    if sweat:
        for i in range(5):q=(sweat*1.3+i*.21)%1;g.ell(-120+i*60,-150+q*300,9,15,'#3a9af0',3)
    g.pop()
def room(g,t,a='#8a5632',b='#5a321e'):
    g.lin(0,0,0,H,(0,a),(1,b));g.c.paint()
    for i in range(6):g.box(i*190-30,170,170,800,12,mix(a,b,.45),5,soft=False);g.box(i*190-8,196,126,748,8,mix(a,b,.25),3,soft=False)
    g.lin(0,1180,0,H,(0,'#a87048'),(1,'#6a3e26'));g.c.rectangle(0,1180,W,H);g.c.fill()
    for i in range(7):g.ln([(540+(i-3)*150,1180),(540+(i-3)*430,1920)],'#7a4a2e',5)
    g.glow(540,480,620,'#ffe0a0',.45)
def scales(g,x,y,s,t):
    g.push(x,y,0,s);r=sin(t*2)*.1;g.ln([(0,-90),(0,80)],'#ffc93a',14,4);g.box(-50,76,100,20,8,'#ffc93a',4);g.push(0,-80,r);g.ln([(-110,0),(110,0)],'#ffc93a',12,4)
    for sx in(-1,1):g.ln([(sx*110,0),(sx*150,80)],'#ffe48a',4);g.ln([(sx*110,0),(sx*70,80)],'#ffe48a',4);g.blob([(sx*110-50,78),(sx*110+50,78),(sx*110+26,108),(sx*110-26,108)],'#ffc93a',4)
    g.pop();g.pop()
def judge(g,t,o,mood='n',x=540,y=560,s=.66,bang=0,lk=(0,.3)):
    """Cô Đèn làm chánh án sau bàn; bang: thời điểm gõ búa"""
    k=abs(sin(t*13)) if t<bang else 0
    ra=(300,150-k*150);lamp(g,x,y,s,'d',o,mood=mood,lk=lk,la=(-250,300),ra=ra,pole=100,t=t)
    hx_,hy=x+s*ra[0],y+s*ra[1];g.push(hx_,hy,-.7+(1-k)*.9 if bang else -.2);g.ln([(0,10),(0,-110)],'#c98a4a',15,4);g.box(-56,-160,112,58,14,'#9a5a2e',6);g.pop()
    by=y+330*s;g.box(x-410,by,820,64,16,'#c07a42',8);g.box(x-370,by+60,740,260,12,'#9a5a30',8);g.box(x-330,by+90,660,190,8,'#84491f',4)
def scene_road(g,t,T,v=700):ST.draw(g,T*v,t)
def panel(g,t,head_,sub,big,small,t2,hc='#3a1a4a',y=560,bc='#e8263c'):
    sh=sin(t*50)*5*(t<.35);g.push(540+sh,y,-.02,back(t/.3));g.box(-450,-330,900,650,56,'#fff7e6',10,soft=False);g.box(-450,-330,900,126,56,hc,0);g.tx(head_,0,-245,66,'#ffd83a',maxw=820)
    g.tx(sub,0,-150,48,'#5a3a50',F2,maxw=820);g.tx(big,0,74,156,bc,F3,maxw=820)
    if t>t2:g.push(0,206,.02,back((t-t2)/.25));w=min(820,g.tw(small,62)+80);g.box(-w/2,-64,w,126,26,hc,7);g.tx(small,0,20,62,maxw=w-50);g.pop()
    g.pop()
def duck(g,x,y,s,t,o=0,mood='n',mom=False,lk=(0,0)):
    c='#ffffff' if mom else '#ffd83a';b=abs(sin(t*9))*8;g.push(x,y-b,0,s)
    for sx in(-1,1):g.ln([(sx*24,-20),(sx*24,b)],'#ff8a2a',10,2);g.ell(sx*24+8,b+2,22,9,'#ff8a2a',3)
    g.blob([(-110,-110),(-60,-60),(-50,-100),(40,-110),(84,-60),(50,-10),(-50,-10),(-100,-60)],c,5);g.blob([(-40,-70),(20,-84),(36,-44),(-20,-30)],dk(c,.08),4)
    g.ell(56,-150,56,54,c,5)
    if mom:g.blob([(4,-170),(20,-220),(70,-226),(110,-176),(60,-190)],'#e8453c',5);g.ell(10,-160,14,18,'#e8453c',4)
    eye(g,44,-158,17,lk,0,0,mood);eye(g,82,-158,17,lk,0,0,mood);h=6+o*26;g.blob([(66,-134),(130,-136-h*.3),(138,-126),(72,-122)],'#ff9a2a',4);g.blob([(68,-122),(128,-122+h),(72,-112+h*.4)],'#e87a1a',4);g.pop()
def pothole(g,x,y,s,o,t,mood='sad',lk=(0,0)):
    g.push(x,y,0,s);g.blob([(-330,0),(-250,-120),(-60,-150),(160,-140),(320,-60),(340,60),(200,150),(-40,160),(-260,120)],'#6a6e7c',10)
    g.blob([(-280,0),(-210,-94),(-40,-116),(150,-106),(270,-40),(280,46),(170,112),(-40,122),(-220,90)],'#2c2e3a',6)
    for sx in(-1,1):eye(g,sx*86,-40,52,lk,1 if t%2.6<.12 else 0,0,mood);g.ln([(sx*86-44,-112-sx*14),(sx*86+44,-112+sx*14)],'#c8ccd8',14)
    mouth(g,0,54,100,o,mood)
    g.push(190,30,.5);g.box(-60,-18,120,36,16,'#ffc9a0',4);g.box(-18,-14,36,28,4,'#ffe6d0',2);g.pop();g.push(-190,20,-.4);g.box(-56,-18,112,36,16,'#ffc9a0',4);g.pop();g.pop()
def txt_ride(g,x,s,te,t,T,ph='shock',lk=(.5,.6),blind=False,o=0,mood='smile',y=GY):
    """Tèo một tay lái, một tay cầm nhân vật điện thoại"""
    yy=y+sin(t*25)*3;hnd=(150,-196);ride(g,x,te,T*20,mood,lk=lk,s=s,y=yy,bl=0,col='#36a06a')
    hx_,hy=x+s*(-120+hnd[0]),yy+s*(-262+hnd[1]);limb(g,(x+s*(-120-30),yy+s*(-262-120)),(hx_,hy+20),18,'#2f9be8',30*s);phone(g,hx_+16,hy-60,.42*s,o,ph,(-.6,-.2),.1+sin(t*6)*.08,legs=False,arms=False,sweat=t if ph=='shock' else 0);hand(g,hx_-4,hy+18,24)
    if blind:
        X,Y=x+s*(-112),yy+s*(-508);g.push(X+6,Y-8,-.03,s);g.box(-104,-34,212,62,14,'#e8453c',5);g.poly([(-104,-20),(-190,-40+sin(t*20)*16),(-196,6+sin(t*20+1)*16),(-104,16)],'#e8453c',4);g.pop()
def draw(g,n,t,d,T,o):
    te,co,dt,vt,og=o('teo'),o('co'),o('dt'),o('nu'),o('oga');bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#5a2ab0','#7a42d8');title(g,'CÁI ĐIỆN THOẠI',t,'#fff',285,104,14);title(g,'KIỆN ÔNG CHỦ!',max(0,t-.6),'#ffd83a',425,128,14)
        person(g,880,1440,.95,0,mood='shock',lk=(-.8,-.1),lh=(-120,-130),rh=(120,-130),sweat=t);phone(g,410,960,1.55,dt,'angry',(.5,.1),sin(t*5)*.04,la=(-170,-60+sin(t*9)*30),ra=(215,-20+sin(t*14)*16))
    elif n=='court':
        room(g,t);scales(g,170,420,.9,t);scales(g,910,420,.9,t+1);judge(g,t,co,'angry',bang=1.6,s=.82,y=520);title(g,'CỐC! CỐC! CỐC!' if t<1.6 else 'KHAI TÒA!',t if t<1.6 else t-1.6,'#ffd83a',300,96,13)
        phone(g,200,1330,.6,0,'angry',(.8,-.3));person(g,880,1450,.8,0,mood='shock',lk=(-.4,-.6),lh=(-60,-20),rh=(60,-20))
        for i in range(4):duck(g,400+i*90,1400,.4,t+i,lk=(0,-.6))
    elif n=='dock':
        room(g,t);person(g,540,1450,1.6,te,mood='shock' if te<.1 else 'n',lk=(sin(t*3)*.5,-.2),lh=(-130,-130+sin(t*12)*10),rh=(130,-130-sin(t*12)*10),sweat=t,bl=bl)
        g.box(190,1130,700,56,14,'#c07a42',8);[g.box(220+i*106,1186,40,260,8,'#9a5a30',6) for i in range(7)];tag(g,'BỊ KIỆN: ANH TÈO',540,300,'#e8263c',t,66)
    elif n=='evid':
        scene_road(g,t,T);dash(g,t,8);txt_ride(g,470,1.12,0,t,T,'shock',o=dt);tag(g,'SÁNG NAY...',540,270,'#5a2ab0',t,64)
        for i in range(5):q=(t*.7+i/5)%1;heart(g,660+sin(i*3+t*2)*90,740-q*300,.8*(1-q*.4),'#ff5a8a')
        if t>2:g.tx('1 TAY LÁI',250,470,62,'#fff',F1,10);g.tx('1 TAY BẤM!',790,470,62,'#ffd83a',F1,10)
    elif n=='three':
        rays(g,t,'#ff9d2e','#ffc23e');person(g,470,1950,2.05,te,mood='sly',lk=(.6,-.2),lh=(-90,40),rh=(160,-110),rot=sin(t*3)*.05,bl=bl)
        hx_,hy=470+2.05*160,1950-2.05*(150+210)
        for dx in(-34,2,38):g.ln([(hx_+dx*.6,hy-20),(hx_+dx*1.3,hy-120)],SK,30,5)
        title(g,'CÓ 3 GIÂY THÔI!',t,'#fff',330,112,14)
    elif n=='calc':
        g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#3f9850'));g.c.paint();g.c.rectangle(0,640,W,420);g.col('#565b6c');g.c.fill()
        for y in(650,1034):g.c.rectangle(0,y,W,14);g.col('#fff');g.c.fill()
        for x in range(0,1100,150):g.c.rectangle(x,842,80,14);g.col('#ffd83a');g.c.fill()
        q=ease((t-.5)/(d*.72));x=110+q*760;g.ln([(110,950),(x,950)],'#e8263c',20,4)
        for i,m in enumerate(('0','11 m','22 m','33 m')):
            X=110+i*253;g.ln([(X,915),(X,985)],'#fff',10,4)
            if q>=i/3-.01:g.tx(m,X,1150,58,'#fff',F1,9);g.tx(f'giây {i}' if i else 'bắt đầu',X,1210,36,'#eaffea',F2,5)
        g.push(x,950,pi/2,1.35);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,'#36a06a',5);g.ell(0,-5,52,38,'#2f9be8',4);g.ell(0,-12,33,35,'#ffcf2e',5);g.pop()
        title(g,'40 KM/H × 3 GIÂY',t,'#fff',300,96,13)
        if t>d*.62:title(g,'= HƠN 30 MÉT!',t-d*.62,'#ffd83a',470,132,14)
        lamp(g,170,1290,.36,'d',co,mood='angry',lk=(.6,-.8),pole=700,t=t)
    elif n=='blind':
        scene_road(g,t,T,1100);dash(g,t,16);txt_ride(g,460,1.12,0,t,T,'shock',lk=(0,0),blind=True,o=dt,mood='n');title(g,'NHƯ NHẮM MẮT',t,'#fff',290,104,14);title(g,'CHẠY 30 MÉT!',max(0,t-.6),'#ffd83a',420,112,14)
    elif n in('w1','w2'):
        room(g,t);judge(g,t,co,'n',bang=.6,s=.78,y=480,lk=(.6,.3));k=back((t-.5)/.3) if t>.5 else 0
        g.push(540,1220,0,k);g.box(-400,-110,800,230,30,'#fff6e0',9,soft=False);g.tx('NHÂN CHỨNG '+n[1],0,-24,70,'#8a3a1a');g.tx('ANH Ổ GÀ' if n=='w1' else 'CHỊ VỊT',0,80,96,'#e8263c');g.pop()
    elif n=='oga':
        g.lin(0,0,0,H,(0,'#7a8094'),(1,'#4a4e5e'));g.c.paint();r=random.Random(2)
        for i in range(90):g.ell(r.random()*W,r.random()*H,5,4,'#9aa0b2',0,soft=False,al=.6)
        for y in range(-60,H,330):g.c.rectangle(60,y,26,190);g.col('#fff');g.c.fill();g.c.rectangle(994,y,26,190);g.fill if 0 else g.col('#fff');g.c.fill()
        hit=t>d*.62;j=sin(t*60)*12*(hit and t<d*.62+.4);pothole(g,540+j,900,1.42,og,t,'sad' if not hit else 'shock',(0,-.8 if hit else 0))
        if hit:
            q=clamp((t-d*.62)/.16);y=-200+q*760-abs(sin((t-d*.62)*9))*60*math.exp(-3*(t-d*.62));wheel(g,540,y,210,t*9)
            title(g,'BỐP!',t-d*.62,'#ffd83a',1330,150,16)
        else:title(g,'AI CŨNG TRÁNH...',t,'#fff',330,92,13)
    elif n=='vit':
        ST.draw(g,2000,t);[g.poly([(60+i*150,1250),(150+i*150,1250),(120+i*150,1390),(10+i*150,1390)],'#ffffff',0,soft=False) for i in range(8)]
        s=t<d*.5;duck(g,760,1370,1.25,t if s else 0,vt,'n' if s else 'shock',True,(-.5,0))
        for i in range(6):duck(g,570-i*88,1385+(i%2)*14,.5,t+i*.4 if s else .3*i,0,'n' if s else 'shock',lk=(.4,-.2))
        if not s:
            q=t-d*.5;x=760+min(q*70,130);y=1020-abs(sin(q*7))*130;heart(g,x,y,2.3,'#ff3b55',3);[g.ln([(x+sx*60,y-20),(x+sx*130,y-70+sin(t*30)*24)],'#fff',16,4) for sx in(-1,1)];title(g,'THÓT TIM!',q,'#ffd83a',330,124,14)
        else:tag(g,'6 VỊT CON + 1 VỊT MẸ',540,300,'#e08a00',t,58)
    elif n=='ask':
        room(g,t);person(g,540,1560,1.75,te,mood='sad',lk=(.4,-.6) if t>1.4 else (-.7,.5),lh=(-30,-40),rh=(30,-40),sweat=t,bl=bl,rot=.06);duck(g,150,1400,.75,0,0,'angry',True,(.6,-.3))
    elif n in('fine','acc'):
        a=n=='acc';rays(g,t,*(('#a81230','#cc1f40') if a else ('#d8561a','#ee7032')))
        if not a:[bill(g,60+i*200,1400-((t*300+i*270)%1500),t*4+i,1.3) for i in range(6)]
        if a:panel(g,t,'NẾU GÂY TAI NẠN','xe máy, cầm và dùng điện thoại','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI',d*.66)
        else:panel(g,t,'XE MÁY','cầm và dùng điện thoại khi đang chạy','800K–1 CỦ','NGHỊ ĐỊNH 168/2024',d*.5)
        lamp(g,250,1130,.5,'d',co,mood='angry',lk=(.6,-.6),ra=(240,40+sin(t*8)*20),pole=700,t=t);person(g,800,1480,.95,0,mood='shock',lk=(-.3,-1),lh=(-125,-150),rh=(125,-150),sweat=t)
    elif n=='lic1':
        rays(g,t,'#3a5ae0','#5272f0');m=t>d*.42;licence(g,540,680,1.05,-.03+(sin(t*60)*.02 if m and t<d*.42+.4 else 0),8 if m else 12,(t-d*.42) if m else t,pop=(8,9,10,11) if m else ())
        if m:title(g,'−4 ĐIỂM!',t-d*.42,'#ff4a55',310,130,15)
        phone(g,250,1280,.7,0,'angry',(.6,-.6),la=(-130,-60),ra=(170,-110+sin(t*9)*20));person(g,800,1480,.9,0,mood='sad',lk=(-.3,-1))
    elif n=='car':
        rays(g,t,'#1b5a9a','#2a74ba');panel(g,t,'Ô TÔ','cầm và dùng điện thoại khi đang lái','4–6 CỦ','TRỪ 4 ĐIỂM BẰNG LÁI',d*.7,'#143a6a',540)
        g.shadow(540,1400,440,40);g.push(540+sin(t*30)*2,1395,0,1.35);g.blob([(-190,-190),(-130,-330),(110,-330),(190,-190)],'#e8453c',7);g.box(-112,-306,106,110,16,'#2a2a5a',5);g.box(14,-306,120,110,16,'#a8dcf2',5)
        g.c.save();g.c.rectangle(14,-302,120,102);g.c.clip();head(g,56,-226,.5,0,mood='shock',lk=(.6,.5),helmet=False);g.pop() if 0 else None;g.c.restore();phone(g,150,-250,.2,0,'shock',legs=False,arms=False)
        g.box(-300,-200,600,140,50,'#e8453c',7);g.ell(292,-140,16,26,'#fff9d0',4);wheel(g,-180,-56,60,t*8);wheel(g,180,-56,60,t*8);g.pop()
    elif n=='map':
        g.lin(0,0,0,H,(0,'#cfeeda'),(1,'#a0d8b8'));g.c.paint()
        for y in(330,640,950):g.ln([(-20,y),(1100,y+60)],'#ffffff',46,3)
        for x in(200,560,900):g.ln([(x,200),(x-40,1200)],'#ffffff',46,3)
        g.ln([(170,1000),(190,650),(545,670),(560,340),(900,360)],'#2f7bea',24,4);b=abs(sin(t*5))*30;g.push(900,350-b,0,1.2);g.blob([(-56,-110),(0,-160),(56,-110),(40,-50),(0,0),(-40,-50)],'#e8263c',6);g.ell(0,-100,24,24,'#fff',3);g.pop()
        person(g,540,1530,1.45,te,mood='n',lk=(.5,-.7),rh=(110,-190),lh=(-80,40),helmet=True,bl=bl)
    elif n=='park':
        ph=t>d*.23;ST.draw(g,2000+(min(0,t-d*.55))*500 if ph else 2000,t)
        if not ph:
            g.box(130,360,820,560,34,'#1c2440',9);g.box(166,396,748,488,18,'#cfeeda',4);g.ln([(240,800),(420,620),(620,680),(840,480)],'#2f7bea',22,4);g.ell(240,800,24,24,'#fff',5);g.ell(840,480,30,30,'#e8263c',5);tag(g,'1. XEM ĐƯỜNG TRƯỚC KHI ĐI',540,290,'#1b8a5a',t,56);person(g,540,1530,1.2,0,mood='n',lk=(.2,-.9),rh=(110,-150))
        else:
            q=t-d*.23;st=t>d*.55;tag(g,'2. TẤP VÀO, DỪNG HẲN',540,290,'#1b8a5a',q,60)
            ride(g,430,0,0 if st else T*14,'smile' if st else 'n',lk=(.4,.2) if st else(.6,0),col='#36a06a',s=1.05)
            g.push(900,1120,0,.9);g.ln([(0,150),(0,-240)],'#9aa4b4',22,4);g.box(-90,-400,180,180,24,'#1b6ae0',8);g.tx('P',0,-258,150);g.pop()
            if t>d*.78:tag(g,'3. RỒI MỚI CẦM MÁY',540,430,'#e08a00',t-d*.78,60);phone(g,640,820,.5,0,'smile',legs=False,la=(-130,-60),ra=(140,-90+sin(t*12)*20))
        lamp(g,130,1190,.36,'x',co,mood='smile' if co<.1 else 'n',lk=(.7,-.4),pole=700,t=t)
    elif n=='reveal':
        room(g,t,'#5a3a6a','#2a1a3a');g.glow(540,860,560,'#fff0b0',.7);phone(g,540,850,1.7,dt,'n',(0,0),sin(t*3)*.03,la=(-190,-120),ra=(190,-190+sin(t*7)*20));g.push(540+1.7*190+30,850-1.7*190-60,.1+sin(t*5)*.1);g.box(-80,-54,160,108,12,'#fff',6,soft=False);g.ln([(-76,-50),(0,14),(76,-50)],'#e8263c',7);g.pop();title(g,'KHOAN ĐÃ!',t,'#ffd83a',330,128,14)
    elif n=='unread':
        room(g,t);person(g,400,1530,1.6,te,mood='shock' if te<.1 else 'n',lk=(.8,-.1),lh=(-70,30),rh=(110,-20),bl=bl);phone(g,860,980,.95,0,'sad',(-.6,.2));k=back((t-.2)/.3) if t>.2 else 0;g.push(860,640,0,k*(1+.05*sin(t*8)));g.ell(0,0,74,74,'#e8263c',7);g.tx('1',0,32,96);g.pop()
    elif n=='mom':
        g.lin(0,0,0,H,(0,'#5a3a2a'),(1,'#8a5a3a'));g.c.paint();g.glow(540,700,900,'#ffd88a',.75)
        k=back(t/.4);g.push(540,520,0,k);g.box(-440,-330,880,640,50,'#3a2f6a',10);g.box(-410,-300,820,580,30,'#f4f0ff',4,soft=False);g.box(-410,-300,820,96,30,'#5ab07a',0);g.tx('MẸ',0,-228,66)
        for i,(a,s,c) in enumerate(((.1,'Con đang chạy xe','#d8f5e2'),(.42,'thì đừng trả lời nhé!','#d8f5e2'),(.7,'Về nhà rồi gọi mẹ','#ffe0ea'))):
            if t>d*a:q=back((t-d*a)/.3);g.push(-370,-120+i*138,0,q);g.box(0,-56,730,112,34,c,4,soft=False);g.tx(s,36,20,56,'#2a2040',al='l',maxw=660);g.pop()
        g.pop();heart(g,880,790,1.1+.08*sin(t*6),'#ff3b55')
        mum(g,540,1240,1.25,t);phone(g,900,1290,.62,dt,'sad' if dt>.05 else 'smile',(-.6,-.3) if dt>.05 else (0,0))
    elif n=='sorry':
        g.lin(0,0,0,H,(0,'#2a2a6a'),(1,'#7a4a8a'));g.c.paint();g.glow(540,900,620,'#ffb0c0',.5);person(g,540,1900,2.2,te,mood='sad',lk=(0,.4),lh=(-40,-60),rh=(40,-60),rot=.05,bl=bl)
        for sx in(-1,1):
            for i in range(2):q=(t*.6+i/2)%1;g.ell(553+sx*92,1040+q*200,13,20,'#6fc8ff',3)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#c0607a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.glow(700,980,420,'#ffd88a',.8);g.box(500,760,440,480,10,'#f6c95a',8);g.poly([(450,770),(720,560),(990,770)],'#c8443a',8);g.box(650,960,150,280,10,'#fff0b8',7);g.box(540,850,90,100,8,'#fff0b8',6);g.box(825,850,90,100,8,'#fff0b8',6)
        g.c.rectangle(0,1236,W,H);g.col('#3a5a4a');g.c.fill();mum(g,850,1300,.72,t);person(g,130+ease(t/d)*330,1400,.95,0,walk=t*7 if t<d*.97 else None,mood='smile',lk=(.8,0),rh=(130,-150+sin(t*9)*20),helmet=True)
        title(g,'VỀ NHÀ AN TOÀN',max(0,t-d*.35),'#fff',330,100,13);heart(g,540,460,1.5+.1*sin(t*6),'#ff3b55') if t>d*.5 else None
    elif n=='trunk':
        ST.draw(g,2000,t);bike(g,600,GY,1.2,0,'#36a06a');q=ease((t-.9)/.6);bx,by=600-1.2*170,GY-1.2*268
        g.push(bx+1.2*130,by,.0);g.push(0,0,-.0+1.0*(1 if t<d*.8 else 1-ease((t-d*.8)/.2)));g.blob([(-250,-20),(-150,-46),(0,-34),(20,-4),(-100,10),(-240,10)],'#3a2c38',6);g.pop();g.pop()
        person(g,170,1430,1.15,te,mood='smile' if te<.1 else 'n',lk=(.7,.1),rh=(150,-60),lh=(-80,40));px=170+1.15*150+q*70
        if t<d*.8:phone(g,px+30,770+q*170,.55,0,'smile',(0,0),q*.3,legs=False)
        tag(g,'ĐIỆN THOẠI → CỐP XE',540,300,'#1b8a5a',max(0,t-d*.45),62)
    elif n=='dark':
        if t<d*.2:room(g,t,'#36a06a','#1a5a3a');phone(g,540,860,1.6,dt,'smile',(0,0) if dt<.1 else(0,.1),la=(-170,-60),ra=(170,-60))
        else:
            g.col('#0c0a1c');g.c.paint();q=t-d*.2;g.glow(540,860,560,'#7fd8ff',.5+.15*sin(t*9));phone(g,540+sin(t*40)*4,860,1.6,dt,'shock',(sin(t*5)*.8,0),sin(t*8)*.04,la=(-190,-130+sin(t*22)*24),ra=(190,-130-sin(t*22)*24),sweat=t)
            title(g,'CHO TÔI RA!',q,'#ffd83a',330,120,14)
            if t>d*.62:
                k=back((t-d*.62)/.3)
                for x,r in((180,-.3),(900,.3)):
                    g.push(x,1170,r+sin(t*5)*.06,k*1.3);g.blob([(-50,-150),(40,-150),(44,-20),(110,30),(100,76),(-10,70),(-52,10)],'#e8e0d0',6);g.box(-54,-160,100,40,10,'#e8453c',5);[g.ln([(-20+i*46,-190-j*0),(-34+i*46,-225),(-14+i*46,-265+sin(t*6+i)*10)],'#9ad04a',9) for i in range(3) for j in(0,)];eye(g,-22,-80,15);eye(g,18,-80,15);g.pop()
    elif n=='verdict':
        room(g,t);judge(g,t,co,'smile' if co<.1 else 'n',bang=.7,s=.6,y=910)
        for i,(s,c,a) in enumerate((('TAY: LÁI XE','#2f9be8',.18),('MẮT: NHÌN ĐƯỜNG','#1b9a5a',.45),('ĐIỆN THOẠI: ĐỂ SAU','#e8263c',.72))):
            if t>d*a:g.push(540,290+i*150,0,back((t-d*a)/.3));g.box(-430,-64,860,128,34,c,8);g.tx(s,0,26,74,maxw=800);g.pop()
    elif n=='cta':
        rays(g,t,'#5a2ab0','#7a42d8');title(g,'ĐANG LÁI XE',t,'#fff',265,100,14);title(g,'ĐỪNG BẤM MÁY!',max(0,t-.6),'#ffd83a',428,120,14);phone(g,540,970,1.5,dt,'n' if t<d*.6 else 'angry',(sin(t*2)*.4,0),sin(t*4)*.04,la=(-200,-100+sin(t*8)*30),ra=(200,-100-sin(t*8)*30))
        if t>2.4:tag(g,'GỬI NGƯỜI HAY BẤM ĐIỆN THOẠI',540,560,'#e0522a',t-2.4,48)
def mum(g,x,y,s,t):
    g.push(x,y,sin(t*1.4)*.02,s);g.blob([(-90,-40),(0,-70),(90,-40),(120,140),(-120,140)],'#3a9a8a',5);g.blob([(-98,-190),(-60,-292),(0,-312),(60,-292),(98,-190),(104,-90),(70,-60),(-70,-60),(-104,-90)],'#5a4a52',5);g.ell(0,-322,44,36,'#5a4a52',5);g.blob([(-78,-190),(-40,-250),(0,-226),(40,-250),(78,-190),(66,-104),(0,-74),(-66,-104)],SK,5)
    bl=1 if t%2.3<.14 else 0
    for sx in(-1,1):eye(g,sx*30,-172,21,(0,.1),bl,0,'n');g.ln([(sx*30-18,-206),(sx*30+18,-206)],'#4a3a40',7)
    mouth(g,0,-118,40,0,'smile');g.pop()
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];kn=lambda:s.np.concatenate([s.thud()])
    A('hook',.05,s.boing(),.3);A('hook',.6,s.thud(),.45);[A('court',.1+k*.48,s.thud(),.6) for k in range(3)];A('court',1.6,s.ding(880),.2);A('dock',.05,s.pop(),.3)
    A('evid',0,s.motor(d('evid'),90,130),.22);[A('evid',.4+k*.6,s.pop(),.18) for k in range(5)];[A('three',.2+k*.35,s.beep(1200,.07),.14) for k in range(3)]
    [A('calc',.5+k*d('calc')*.24,s.ding(880+k*220),.18) for k in range(4)];A('calc',d('calc')*.62,s.thud(),.4);A('blind',0,s.motor(d('blind'),130,190),.25);A('blind',.6,s.buzz(),.15)
    for w in('w1','w2'):[A(w,.05+k*.22,s.thud(),.45) for k in range(2)]
    q=d('oga')*.62;A('oga',q+.12,s.thud(),.9);A('oga',q+.4,s.boing(),.25)
    [A('vit',.2+k*.3,s.sw(700,1000,.08),.14) for k in range(6)];q=d('vit')*.5;[A('vit',q+k*.45,s.boing(),.2) for k in range(4)]
    A('fine',.05,s.thud(),.5);[A('fine',.9+k*.16,s.coin(),.12) for k in range(6)];A('lic1',d('lic1')*.42,s.buzz(.4,110),.25);A('acc',.05,s.thud(),.55);A('acc',d('acc')*.66,s.buzz(.4,95),.25);A('car',.05,s.horn(.35),.18);A('car',d('car')*.7,s.buzz(.35,120),.2)
    A('map',.1,s.ding(),.18);A('park',.05,s.pop(),.3);A('park',d('park')*.23,s.pop(),.3);A('park',d('park')*.78,s.up(),.2);A('reveal',.03,s.up(),.2);A('unread',.2,s.ding(1568),.25)
    [A('mom',d('mom')*a,s.ding(1318),.2) for a in(.1,.42,.7)];[A('heart',.4+k*.95,s.sw(90,50,.16),.4) for k in range(4)]
    A('trunk',.9,s.whoosh(),.3);A('trunk',d('trunk')*.95,s.thud(),.5);A('dark',d('dark')*.2,s.down(),.25);A('dark',d('dark')*.62,s.boing(),.3)
    [A('verdict',.05+k*.24,s.thud(),.55) for k in range(3)];[A('verdict',d('verdict')*a,s.pop(),.35) for a in(.18,.45,.72)];A('cta',.05,s.up(),.2);A('cta',2.4,s.pop(),.3)
