from lib import *
from sc_den import title,dash,smoke,tag,ride,licence
from sc_dt import panel
VOICES={'mi':(6,1.12,1),'bien':(9,1.1,-1)}
HEAD='BÌNH LUẬN GIAO THÔNG'
FINE_TAGS=('fine','yellow','red','car','high')
SOFT=('nu','sorry','heart')
ST=Street(False,17)
def mic(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-170,60),ra=(170,60),bl=0,cheek=0):
    """chú Mi-crô bình luận viên, gốc = giữa đầu"""
    g.push(x,y,rot,s)
    for sx in(-1,1):g.ln([(sx*34,300),(sx*46,372)],'#33343f',20,4);g.ell(sx*58,380,36,18,'#e8453c',5)
    g.poly([(-62,110),(62,110),(46,310),(-46,310)],'#3a4258',7);g.box(-20,170,40,64,14,'#ffd83a',4);g.poly([(-44,122),(0,146),(44,122),(44,164),(0,146),(-44,164)],'#e8263c',4)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*54,160),p,sx*-18,'#33343f',18);g.ell(p[0],p[1],25,25,'#ffffff',4)
    g.ell(0,0,126+cheek*14,126,'#c3ccda',8)
    g.c.save();g.c.arc(0,0,118,0,2*pi);g.c.clip()
    for i in range(-6,7):g.ln([(i*24-60,-130),(i*24+60,130)],'#aab4c6',4);g.ln([(i*24+60,-130),(i*24-60,130)],'#aab4c6',4)
    g.c.restore();g.box(-122,84,244,36,14,'#ffb52e',6)
    for sx in(-1,1):eye(g,sx*46,-26,38,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#1b6ae0')
    t={'angry':.36,'sad':-.36}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*46-26,-82+sx*t*28),(sx*46+26,-82-sx*t*28)],'#2a3048',12)
    mouth(g,0,42,78,o,mood);g.pop()
def sign(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-190,120),ra=(190,120),pole=420,bl=0):
    """bác Biển Cấm Ngược Chiều"""
    g.push(x,y,rot,s);g.ln([(0,120),(0,pole)],'#9aa4b4',30,5)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*14,200),p,sx*-26,'#9aa4b4',20);g.ell(p[0],p[1],25,25,'#ffffff',4)
    g.ell(0,0,170,170,'#ffffff',7,soft=False);g.ell(0,0,154,154,'#e01e2e',0);g.box(-118,22,236,62,10,'#ffffff',0,soft=False)
    for sx in(-1,1):eye(g,sx*50,-46,38,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    t={'angry':.36,'sad':-.36}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*50-30,-102+sx*t*28),(sx*50+30,-102-sx*t*28)],'#5a0a14',14)
    g.blob([(-64,10),(-20,-6),(0,4),(20,-6),(64,10),(30,24),(0,16),(-30,24)],'#f4f0ea',4);mouth(g,0,52,56,o,'n' if mood=='smile' else mood);g.pop()
def bread(g,x,y,r,s):
    g.push(x,y,r,s);g.blob([(-130,0),(-90,-46),(0,-58),(90,-46),(130,0),(90,40),(0,50),(-90,40)],'#e0a050',6)
    g.blob([(-104,2),(0,-14),(104,2),(60,20),(-60,20)],'#7ac05a',4);g.ln([(-80,8),(80,8)],'#e8453c',9)
    for i in(-1,0,1):g.ln([(i*46-14,-24),(i*46+16,-44)],'#fff0c8',8)
    g.pop()
def studio(g,t):
    g.lin(0,0,0,H,(0,'#122a5a'),(1,'#1a4a8a'));g.c.paint()
    for i in range(6):
        a=sin(t*1.2+i)*.25;g.push(90+i*180,-20,a);g.c.new_path();g.c.move_to(-16,0);g.c.line_to(16,0);g.c.line_to(130,1100);g.c.line_to(-130,1100);g.c.close_path();g.lin(0,0,0,1100,(0,hx('#fff6c0',.34)),(1,hx('#fff6c0',0)));g.c.fill();g.pop()
    r=random.Random(5)
    for j in range(3):
        for i in range(12):g.ell(i*98+(j%2)*46,760+j*62-abs(sin(t*5+i*1.7+j))*20,36,40,['#e8453c','#ffb52e','#36b86a','#2f9be8','#9a5ae0'][(i*3+j)%5],4)
    g.box(-20,930,1120,60,0,'#ffd83a',6);g.c.rectangle(0,985,W,H);g.lin(0,985,0,H,(0,'#2f9a5a'),(1,'#1a6a3e'));g.c.fill()
    for i in range(8):g.c.rectangle(i*280-(0),985,140,935);g.col('#ffffff',.05);g.c.fill()
def desk(g,y=1180):
    g.box(60,y,960,60,20,'#ffffff',7);g.box(90,y+56,900,210,14,'#1b3a7a',7);g.tx('TRỰC TIẾP',540,y+185,84,'#ffd83a',F3)
def mirror(g):g.c.translate(W,0);g.c.scale(-1,1)
def nubike(g,x,s,o,t,mood='n',lk=(-.0,0),light=1,y=GY,a=0,bag=True):
    """Nụ đi xe hướng sang trái"""
    g.push(x,y);g.c.scale(-1,1);bike(g,0,0,s,a,'#ff7fae',rider=rider(g,o,'nu',mood=mood,lk=(-lk[0],lk[1])),light=light)
    if bag:
        g.push(200*s,-190*s,sin(t*5)*.05,s);g.box(-46,-10,92,96,14,'#fff6e0',5);bread(g,6,-20,-1.1,.6);g.pop()
    g.pop()
def bigcar(g,x,y,s,c,t,dr=True,mood='shock'):
    g.shadow(x,y+5,330*s,34*s);g.push(x,y,0,s);g.blob([(-190,-190),(-130,-330),(110,-330),(190,-190)],c,7);g.box(-112,-306,106,110,16,'#2a2a5a',5);g.box(14,-306,120,110,16,'#a8dcf2',5)
    if dr:g.c.save();g.c.rectangle(14,-302,120,102);g.c.clip();head(g,70,-236,.5,0,mood=mood,lk=(.7,.1),helmet=False);g.c.restore()
    g.box(-300,-200,600,140,50,c,7);g.ell(292,-140,16,26,'#fff9d0',4);wheel(g,-180,-56,60,t);wheel(g,180,-56,60,t);g.pop()
def arrows(g,t,y,n=4,dir=-1,c='#ffffff'):
    for i in range(n):
        x=(i*330+dir*t*260)%1320-120;g.push(x,y);g.c.scale(dir,1);g.poly([(-90,-14),(20,-14),(20,-40),(96,0),(20,40),(20,14),(-90,14)],c,0,soft=False);g.pop()
def draw(g,n,t,d,T,o):
    te,mi,bi,nu=o('teo'),o('mi'),o('bien'),o('nu');bl=1 if T%3.1<.12 else 0
    if n=='hook':
        studio(g,t);title(g,'CHUNG KẾT GIẢI',t,'#fff',275,96,14);title(g,'ĐI NGƯỢC CHIỀU!',max(0,t-.5),'#ffd83a',420,116,14)
        mic(g,380,840,1.25,mi,'n',(.2,0),sin(t*7)*.05,la=(-190,20+sin(t*11)*40),ra=(190,-20-sin(t*11)*50));sign(g,830,960,.85,0,'n',(-.7,0),0,pole=560,bl=bl);desk(g)
    elif n=='intro':
        rays(g,t,'#1b8a5a','#2aa870');k=back(t/.35);g.push(540,770,-.02,k);g.box(-430,-480,860,960,50,'#fff7e6',10,soft=False);g.box(-430,-480,860,130,50,'#e8453c',0);g.tx('VẬN ĐỘNG VIÊN TÈO',0,-390,66)
        g.c.save();g.c.rectangle(-400,-340,370,520);g.c.clip();g.col('#8fd3f5');g.c.paint();person(g,-215,330,1.25,0,mood='sly',lk=(sin(t*2)*.6,0),lh=(-70,20),rh=(70,20),bl=bl);g.c.restore()
        for i,(a,b) in enumerate((('Sở trường','đi tắt'),('Sở đoản','nhìn biển báo'),('Mục tiêu','bánh mì'))):
            if t>.4+i*.45:g.tx(a+':',0,-250+i*150,42,'#8a6a5a',F2,al='l');g.tx(b,0,-190+i*150,56,'#2a2040',al='l',maxw=400)
        if t>d*.55:bread(g,-225,320,-.1,1.15);g.tx('cách 50 m',185,345,72,'#e8263c')
        g.pop()
    elif n=='why':
        ST.draw(g,900,t);ride(g,430,te,0,'sly' if te<.1 else 'n',lk=(.7,-.4),s=.98,bl=bl)
        q=back(t/.3);g.push(540,400,0,q);g.box(-470,-200,940,400,40,'#ffffff',8,soft=False);g.ln([(-380,130),(-380,-130),(375,-130),(375,80)],'#36b86a',18,3);g.tx('đúng chiều: 1 km',0,-52,60,'#1b8a5a');g.ln([(-330,140),(290,140)],'#e8263c',18,3);g.tx('ngược chiều: 50 m',0,96,60,'#e8263c');bread(g,372,136,0,.5);g.pop()
    elif n=='expert':
        studio(g,t);sign(g,540,720,1.5,bi,'n' if t<d*.55 else 'angry',(0,0),sin(t*3)*.03,la=(-230,140),ra=(220,-40+sin(t*8)*30),pole=500,bl=bl);desk(g);tag(g,'BÁC BIỂN CẤM',540,300,'#e01e2e',t,76)
        if t>d*.6:
            k=back((t-d*.6)/.3);g.push(910,900,.2+sin(t*6)*.08,k);g.box(-50,-74,100,148,12,'#ffd83a',6);g.pop()
    elif n in('start','dodge','odd','only'):
        ST.draw(g,T*760,t);arrows(g,t,1420,c='#fff6da')
        if n=='start':
            x=1250-t*330;sign(g,x,760,.8,0,'shock',(-.8 if x>330 else .8,.2),pole=560);dash(g,t,10);ride(g,330,0,T*18,'sly',lk=(.8,0),s=1.02,y=GY+sin(t*25)*3,tilt=-.04,bl=0);smoke(g,80,1240,t);title(g,'XUẤT PHÁT!' if t<d*.4 else 'ĐƯỜNG MỘT CHIỀU!',t if t<d*.4 else t-d*.4,'#ffd83a',320,112 if t<d*.4 else 98,14)
        elif n=='dodge':
            ride(g,300,0,T*18,'n',lk=(.8,-.2),s=.95,y=GY+sin(t*25)*3,bl=0)
            x=1500-t*620;yy=1420
            if x>-400:
                g.shadow(x,yy,300,30);g.push(x,yy);wheel(g,-150,-60,60,-t*9);wheel(g,170,-60,60,-t*9);g.box(-250,-210,330,130,14,'#2f8ad8',7);[g.ell(-200+i*76,-236,44,40,'#ff9a2a',5) for i in range(4)];g.ln([(80,-120),(170,-60)],'#5a6070',18,4);person(g,170,-30,.82,0,mood='shock',lk=(-.8,0),lh=(-110,-20),rh=(60,30),shirt='#36a06a');g.ln([(80,-120),(76,-230),(110,-236)],'#5a6070',16,4);g.pop()
            x=1500-max(0,t-d*.42)*620;yy=1440
            if t>d*.42 and x>-300:
                for i in range(7):a=-.6+i*.2;bx,by=x+sin(a)*300,yy-600-cos(a)*110-(i%2)*70;g.ln([(x-60,yy-300),(bx,by+50)],'#ffffff',4);g.ell(bx,by,54,64,['#ff5a6a','#ffd83a','#4ad07a','#5ab0ff','#c07aff'][i%5],5)
                person(g,x,yy,.95,0,mood='shock',lk=(-.8,0),walk=t*14,lh=(-65,-90),rh=(80,40),helmet=False,shirt='#f29a2e')
            title(g,'TRÁNH TRÁI!' if t<d*.42 else 'TRÁNH PHẢI!',t if t<d*.42 else t-d*.42,'#fff',320,124,14)
        elif n=='odd':
            g.push(540,1000,0,1.35);g.c.translate(-430,-960);ride(g,430,te,T*18,'n',lk=(sin(t*3)*.8,-.1),s=1.05,y=GY+sin(t*25)*3,bl=bl);g.pop()
            for i in range(3):g.tx('?',560+i*150,480-22*sin(t*5+i),110,'#ffd83a',F1,10)
        else:
            ride(g,250,0,T*18,'shock',lk=(.9,-.3),s=.85,sweat=t,bl=0);sign(g,760,760,1.35,bi,'angry',(-.7,.4),sin(t*9)*.05*(bi>.1),la=(-260,150+sin(t*12)*20),ra=(200,60),pole=440);title(g,'CÓ MỖI CẬU NGƯỢC!',t,'#ffd83a',330,96,14)
    elif n in('replay','speed','blink'):
        tt=t;g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#3f9850'));g.c.paint();g.c.rectangle(0,560,W,560);g.col('#565b6c');g.c.fill()
        for y in(574,1092):g.c.rectangle(0,y,W,14);g.col('#fff');g.c.fill()
        arrows(g,t*.3,680,c='#c8ccd8')
        q={'replay':.1+t*.03,'speed':.2+.3*t/d,'blink':.62+.16*ease(t/.7)}[n]
        def top(x,c,h,fl):
            g.push(x,860,fl*pi/2,1.7);g.shadow(8,10,50,100,.4);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,c,5);g.ln([(-56,-58),(56,-58)],'#33343f',13);g.ell(0,-5,52,38,h[0],4);g.ell(0,-12,33,35,h[1],5);g.pop()
        xa,xb=q*W*.55+30,W-q*W*.55-30
        if n!='replay':
            for sx,xx in((1,xa),(-1,xb)):[g.ln([(xx-sx*(190+i*10),800+i*40),(xx-sx*(330+i*10),800+i*40)],'#fff',7) for i in range(4)]
        top(xa,'#e8453c',('#2f9be8','#ffcf2e'),1);top(xb,'#ff7fae',('#ff7fae','#ffffff'),-1)
        if n=='replay':
            title(g,'QUAY CHẬM',t,'#fff',330,130,14);g.ell(110,250,34,34,'#e8263c' if int(t*3)%2 else '#7a1020',4);mic(g,540,1260,.62,mi,'n',(0,-.7),sin(t*6)*.05)
        elif n=='speed':
            for x,c in((200,'#e8453c'),(880,'#ff7fae')):g.push(x,1190,0,back((t-.6)/.3) if t>.6 else 0);g.box(-150,-60,300,120,26,c,7);g.tx('40 km/h',0,22,62);g.pop()
            title(g,'LAO LẠI GẦN NHAU',t,'#fff',290,88,13)
            if t>d*.66:title(g,'NHANH GẤP ĐÔI!',t-d*.66,'#ffd83a',430,118,14)
            sign(g,540,1230,.42,bi,'n',(0,-.7),pole=300)
        else:
            g.glow(540,860,260,'#ff3030',.6+.3*sin(t*20));title(g,'HẾT ĐƯỜNG TRÁNH!',t,'#ff4a55',340,108,15);sign(g,540,1230,.42,bi,'angry',(0,-.7),pole=300)
    elif n=='fine':
        studio(g,t);panel(g,t,'XE MÁY ĐI NGƯỢC CHIỀU','đường một chiều, đường có biển cấm','4–6 CỦ','NGHỊ ĐỊNH 168/2024',d*.62,'#e01e2e',540);mic(g,250,1080,.72,mi,'n',(.4,-.5),sin(t*6)*.05,ra=(190,-60+sin(t*9)*20));person(g,800,1470,.95,0,mood='shock',lk=(-.3,-1),lh=(-125,-150),rh=(125,-150),sweat=t)
    elif n in('yellow','red'):
        y=n=='yellow';rays(g,t,*(('#c98a10','#e0a32a') if y else ('#a81230','#cc1f40')));k=back(t/.35);c='#ffd83a' if y else '#e8263c'
        if y:
            sign(g,300,900,1.1,bi,'angry',(.6,.2),0,la=(-180,160),ra=(250,0+sin(t*7)*14),pole=600);g.push(300+1.1*250,900-110,.12,k);g.box(-90,-130,180,260,24,c,9);g.pop()
            person(g,810,1470,.95,0,mood='shock',lk=(-.8,-.7),sweat=t);title(g,'THẺ VÀNG!',t,'#fff',310,140,15)
            if t>d*.4:title(g,'−2 ĐIỂM BẰNG LÁI',t-d*.4,'#e8263c',470,96,14)
        else:
            panel(g,t,'GÂY TAI NẠN = THẺ ĐỎ','xe máy đi ngược chiều','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI',d*.7,'#7a0a1e',540);mic(g,270,1080,.72,mi,'angry',(.5,-.4),0,ra=(210,-120));g.push(270+.72*210,1080-.72*120-80,.12,k);g.box(-60,-90,120,180,18,c,7);g.pop();person(g,800,1470,.95,0,mood='sad',lk=(-.6,-.6))
    elif n in('car','high'):
        if n=='car':rays(g,t,'#1b5a9a','#2a74ba');panel(g,t,'Ô TÔ ĐI NGƯỢC CHIỀU','đường một chiều, đường có biển cấm','18–20 CỦ','TRỪ 4 ĐIỂM BẰNG LÁI',d*.68,'#143a6a',540);bigcar(g,420,1395,1.05,'#36a06a',t*8);sign(g,890,1040,.62,bi,'angry',(-.6,.4),pole=560)
        else:
            g.lin(0,0,0,H,(0,'#f08a4a'),(1,'#7a3a6a'));g.c.paint();g.c.rectangle(0,1000,W,H);g.col('#4a4e60');g.c.fill();g.box(-20,985,1120,34,0,'#d5dbe4',5);[g.box(i*180-(t*600)%180,1010,24,70,4,'#aab4c4',4) for i in range(8)];arrows(g,t*2,1130,c='#fff6da')
            panel(g,t,'Ô TÔ NGƯỢC CHIỀU CAO TỐC','đường cao tốc','30–40 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI',d*.72,'#3a1a4a',540);bigcar(g,330,1395,.95,'#8a5ae0',t*20);smoke(g,60,1360,t);sign(g,900,1040,.62,bi,'shock' if bi<.1 else 'angry',(-.6,.4),pole=560)
    elif n=='bread':
        rays(g,t,'#8a5ae0','#a67af0');g.glow(540,560,420,'#ffe48a',.8);bread(g,540,600,sin(t*2)*.08,2.6);g.push(790,470,.2,back((t-.5)/.3) if t>.5 else 0);g.box(-150,-60,300,120,18,'#e8263c',7);g.tx('4–6 CỦ/Ổ',0,20,58,maxw=270);g.pop();person(g,540,1480,1.15,te,mood='shock' if te<.1 else 'sad',lk=(0,-1),lh=(-140,-150),rh=(140,-150),sweat=t);title(g,'ĐẮT NHẤT THẾ GIỚI!',max(0,t-d*.5),'#ffd83a',320,96,14)
    elif n=='light':
        ST.draw(g,T*500,t);ride(g,260,0,T*16,'shock',lk=(1,-.1),s=.9,sweat=t,bl=0);z=ease(t/d);g.glow(930,900,260+z*460,'#fffbe0',.95);g.glow(930,900,120+z*160,'#ffffff',1);mic(g,520,560,.62,mi,'shock',(.8,.3),sin(t*20)*.05,la=(-150,-60),ra=(150,-60));title(g,'AI ĐANG TỚI?!',t,'#ffd83a',320,112,14)
    elif n in('stop','gap'):
        ST.draw(g,3000,t);g.push(540,1000,0,1.0 if n=='stop' else 1.0)
        g.pop()
        if n=='stop':j=(1-clamp(t/.8));ride(g,240-j*120,0,0,'shock',lk=(1,-.2),s=.86,tilt=.1*j,sweat=t,bl=0);nubike(g,850+j*140,.86,nu,t,'shock',(-1,0),light=.8);smoke(g,120,1270,t,6);smoke(g,1120,1270,t,4);title(g,'KÉÉÉT!!!',t,'#ffd83a',340,160,16)
        else:
            ride(g,240,0,0,'shock',lk=(1,-.2),s=.86,sweat=t,bl=0);nubike(g,850,.86,0,t,'shock',(-1,0),light=0);x0,x1=240+.86*292,850-.86*292
            g.ln([(x0,1080),(x1,1080)],'#ffd83a',12,4);[g.ln([(x,1050),(x,1110)],'#ffd83a',12,4) for x in(x0,x1)];title(g,'CÒN 1 GANG TAY!',t,'#fff',330,110,14);mic(g,545,640,.7,mi,'shock',(0,.8),sin(t*16)*.04,la=(-160,-80+sin(t*20)*20),ra=(160,-80-sin(t*20)*20))
    elif n in('nu','sorry'):
        g.lin(0,0,0,1300,(0,'#ffb0a0'),(1,'#fff0c8'));g.c.paint();g.glow(540,760,560,'#fff3a0',.8);g.c.rectangle(0,1200,W,H);g.col('#6b7080');g.c.fill();tree(g,110,1200,1.3);tree(g,980,1200,1.2)
        person(g,310,1440,1.2,te,mood='sad',lk=(.6,.4) if n=='sorry' else(.8,0),lh=(-50,-10),rh=(60,-20),rot=.05,bl=bl,sweat=t if n=='nu' else 0)
        q=ease((t-.4)/.5) if n=='nu' else 1;person(g,790,1440,1.15,nu,who='nu',mood='sad' if nu<.1 else 'n',lk=(-.8,0),lh=(-150,60-q*50),rh=(95,60),bl=bl);bread(g,790-1.15*170,1440-1.15*(190+q*50)-20,-.12,.8)
        if n=='nu':tag(g,'BÁNH MÌ CHO ANH TÈO',540,320,'#e0522a',max(0,t-.5),60)
        else:heart(g,540,640,1.6+.12*sin(t*6),'#ff3b55')
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#5a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*600,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(40)]
        for i,(x,c,lab) in enumerate(((190,'#f6c95a','CON'),(540,'#ef8a6a','MẸ'),(890,'#7ec8b8','VỢ'))):
            k=back((t-i*d*.17)/.4) if t>i*d*.17 else 0;g.glow(x,760,230,'#ffd88a',.7*min(1,k));g.push(x,900,0,k);g.box(-130,-230,260,230,8,c,6);g.poly([(-160,-226),(0,-350),(160,-226)],'#c8443a',7);g.box(-70,-190,140,130,8,'#fff3c0',6)
            g.c.save();g.c.rectangle(-66,-186,132,122);g.c.clip();head(g,0,-105,.52,0,mood='smile',who='nu' if i else 'teo',helmet=False);g.c.restore();g.tx(lab+' ĐANG CHỜ',0,58,44,'#ffe48a',maxw=300);g.pop()
        g.c.rectangle(0,1060,W,H);g.col('#2a2a4a');g.c.fill();arrows(g,t*.5,1410,c='#5a5a80');x=1200-t/d*900;nubike(g,x,.5,0,t,'smile',(-.5,0),light=.7,y=1375,a=-t*10);sign(g,150,1130,.5,bi,'sad',(.6,.1),pole=420);title(g,'AI CŨNG CÓ NGƯỜI CHỜ',t,'#fff',330,84,13)
    elif n=='turn':
        ST.draw(g,3000-max(0,t-1)*500,t);arrows(g,t,1420,c='#fff6da');sign(g,935,740,.72,0,'smile',(0,0),pole=660)
        k=cos(ease((t-.5)/.6)*pi);k=k if abs(k)>.08 else .08;g.push(400,GY);g.c.scale(k,1);ride(g,0,te,-t*12,'n',lk=(.6,0),s=1.0,y=0,bl=bl);g.pop();tag(g,'QUAY ĐẦU, ĐI ĐÚNG CHIỀU',540,310,'#1b8a5a',t,62)
    elif n=='win':
        studio(g,t);r=random.Random(3)
        for i in range(50):q=(t*.5+r.random())%1;g.push(r.random()*W,-40+q*1250,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
        g.box(290,1190,500,240,16,'#ffd83a',8);g.tx('1',540,1370,150,'#a86a10',F3);person(g,540,1190,1.0,0,mood='smile',lk=(0,0),lh=(-130,-160+sin(t*12)*14),rh=(130,-160-sin(t*12)*14));mic(g,170,980,.6,mi,'n',(.6,0),sin(t*8)*.06,ra=(170,-80));title(g,'ĐÚNG CHIỀU THẮNG!',t,'#ffd83a',300,102,14)
        if t>d*.6:tag(g,'CHỈ MẤT THÊM 2 PHÚT',540,440,'#1b8a5a',t-d*.6,62)
    elif n=='deal':
        rays(g,t,'#1ea860','#35bf76');sign(g,540,960,1.25,bi,'smile',(0,0),sin(t*3)*.04,la=(-300,-60),ra=(300,-60),pole=600);g.push(165,790,-.05,1);g.ell(0,0,110,110,'#fff',8,soft=False);a=t*3;g.ln([(0,0),(cos(a)*72,sin(a)*72)],'#e8263c',10);g.tx('2 phút',10,215,64,ol=9);g.pop();heart(g,915,790,2.3+.15*sin(t*7),'#ff3b55');g.tx('cả đời',905,1005,64,ol=9);title(g,'QUÁ LỜI!',max(0,t-d*.6),'#ffd83a',330,150,15)
    elif n in('where','ate'):
        studio(g,t)
        if n=='where':person(g,540,1500,1.5,te,mood='n',lk=(sin(t*4),.2),lh=(-120,-20),rh=(120,-20),bl=bl);[g.tx('?',250+i*290,480-20*sin(t*5+i),130,'#ffd83a',F1,10) for i in range(3)]
        else:
            c=.7*abs(sin(t*10))*(t<d*.35 or mi<.1);mic(g,540,800,1.7,mi,'smile' if t>d*.75 else 'sly',(sin(t*2)*.6,-.2),sin(t*3)*.03,la=(-170,90),ra=(190,20),cheek=1+c);bread(g,540+1.7*190,800+20,-.5,.62);r=random.Random(int(t*8));[g.ell(540+(r.random()-.5)*330,900+r.random()*330,9,7,'#e0a050',3) for i in range(14)];title(g,'NGON QUÁ!',max(0,t-d*.5),'#ffd83a',330,140,15)
    elif n=='cta':
        rays(g,t,'#c01828','#e02e3e');title(g,'NGƯỢC MỘT TÍ',t,'#fff',265,100,14);title(g,'HẠI CẢ ĐỜI!',max(0,t-.6),'#ffd83a',428,136,14);sign(g,770,960,1.0,0,'n' if t<2.5 else 'smile',(0,0) if t>=2.5 else(-.6,0),pole=560,ra=(170,-80+sin(t*8)*20),bl=bl);mic(g,320,860,1.15,mi,'n',(.1,0),sin(t*6)*.05,la=(-180,-40+sin(t*9)*30),ra=(180,-40-sin(t*9)*30))
        if t>2.6:tag(g,'GỬI NGƯỜI HAY "NGƯỢC MỘT TÍ"',540,565,'#1b6ae0',t-2.6,48)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def crowd(D,v=1):t=s.T(D);return s.bp(s.R.normal(size=len(t)),500,1800)*np.sin(np.pi*t/D)**.6*(1+.3*np.sin(2*np.pi*3*t))*v
    def whistle(D=.45):t=s.T(D);return np.sin(2*np.pi*2700*t+6*np.sin(2*np.pi*28*t))*np.minimum(1,np.minimum(t*40,(D-t)*20))
    sq=lambda D=.6:s.bp(s.R.normal(size=int(D*s.sr)),1800,3200)*np.exp(-s.T(D)*5)
    A('hook',0,crowd(d('hook')),.4);A('hook',.05,whistle(),.14);A('hook',.5,s.thud(),.4);[A('intro',.4+k*.45,s.pop(),.3) for k in range(3)];A('why',.05,s.pop(),.25);A('expert',.05,s.ding(880),.2);A('expert',d('expert')*.6,s.boing(),.22)
    A('start',.05,whistle(.6),.16);A('start',.2,s.motor(d('start')-.2,80,170),.28);A('dodge',0,s.motor(d('dodge'),150,170),.2)
    for a in(.1,.45,.75):A('dodge',d('dodge')*a,s.horn(.4),.2)
    A('odd',0,s.motor(d('odd'),130,140),.15);A('only',.05,s.thud(),.45);[A('only',.3+k*.5,s.horn(.3),.12) for k in range(3)]
    A('replay',.05,s.sw(900,200,.8,2),.2);A('speed',d('speed')*.66,s.thud(),.45);A('speed',.6,s.pop(),.3);0
    A('fine',.05,s.thud(),.5);[A('fine',.9+k*.16,s.coin(),.11) for k in range(6)];A('yellow',.05,whistle(),.16);A('yellow',d('yellow')*.4,s.buzz(.35,130),.22);A('red',.05,whistle(.7),.16);A('red',d('red')*.7,s.buzz(.4,95),.25);A('car',.05,s.horn(.35),.18);A('car',d('car')*.68,s.buzz(.35,120),.2);A('high',.05,s.whoosh(.8,100,1500),.5);A('high',d('high')*.72,s.buzz(.4,95),.22)
    A('bread',.05,s.up(),.18);A('bread',.5,s.coin(),.15);A('light',0,s.motor(d('light'),100,170),.22);A('light',.2,s.sw(300,900,d('light')-.3,1),.1)
    A('stop',0,sq(.9),.7);A('stop',.1,s.horn(.6),.2);A('gap',.1,crowd(1.6),.45);[A('gap',.3+k*.4,s.sw(90,50,.16),.5) for k in range(5)]
    [A('heart',d('heart')*.17*k,s.ding(1318),.15) for k in range(3)];A('turn',.5,s.whoosh(.5),.35);A('turn',1.0,s.motor(d('turn')-1,90,150),.22);A('win',0,crowd(d('win')),.5);A('win',.05,s.up(),.22);A('win',d('win')*.6,s.pop(),.3);A('deal',d('deal')*.6,s.up(),.2);A('where',.1,s.boing(),.22)
    [A('ate',.1+k*.22,s.bp(s.R.normal(size=int(.06*s.sr)),900,4000)*np.exp(-s.T(.06)*50),.3) for k in range(4)];A('ate',d('ate')*.5,s.boing(),.25);A('cta',.05,whistle(),.12);A('cta',.6,s.up(),.2);A('cta',2.6,s.pop(),.3)
