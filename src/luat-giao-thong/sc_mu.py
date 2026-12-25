from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
from sc_nguoc import mirror
VOICES={'mu':(6,1.1,1.5)}
HEAD='MŨ BẢO HIỂM KỂ CHUYỆN'
FINE_TAGS=('fine','fine2','both','kid')
SOFT=('flip','note','letter','sorry')
ST=Street(False,23)
Y_='#ffcf2e'
def mu(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-190,70),ra=(190,70),bl=0,legs=True,arms=True,strap=0,sweat=0,face=True):
    """nhân vật mũ bảo hiểm, gốc = giữa mặt, rộng ~320, cao ~300. strap=1: quai đã cài"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):g.ln([(sx*56,100),(sx*58,196)],'#33343f',20,4);g.ell(sx*66,204,36,19,'#ffffff',5)
    if strap:g.ln([(-120,80),(0,230),(120,80)],'#33343f',16,3);g.box(-26,176,52,34,8,'#e8263c',5)
    else:
        w=sin(x*.01+rot*9)*8
        for sx in(-1,1):g.ln([(sx*124,80),(sx*(140+w),130),(sx*(122+w),176)],'#33343f',15,3);g.box(sx*(122+w)-17,166,34,30,7,'#e8263c' if sx>0 else '#c8ccd8',4)
    if arms:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*140,30),p,sx*-18,'#33343f',18);g.ell(p[0],p[1],25,25,'#ffffff',4)
    g.blob([(-158,70),(-164,-30),(-112,-130),(0,-172),(112,-130),(164,-30),(158,70),(80,96),(0,102),(-80,96)],Y_,8)
    g.c.save();g.blob([(-34,-166),(0,-172),(34,-166),(40,-110),(-40,-110)],'#e8453c',0);g.c.restore();g.ell(-84,-100,34,17,'#ffffff',0,soft=False,al=.6)
    g.blob([(-168,64),(-90,84),(0,92),(90,84),(168,64),(150,104),(0,132),(-150,104)],'#e8a91e',6)
    if face:
        for sx in(-1,1):eye(g,sx*54,-38,40,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#2a5a3a')
        t={'angry':.36,'sad':-.36,'sly':.15}.get(mood,0)
        for sx in(-1,1):g.ln([(sx*54-28,-94+sx*t*30),(sx*54+28,-94-sx*t*30)],'#7a4a0a',12)
        g.glow(-92,18,28,'#ff5a3a',.6);g.glow(92,18,28,'#ff5a3a',.6);mouth(g,0,36,72,o,mood)
    if sweat:
        for i in range(4):q=(sweat*1.3+i*.25)%1;g.ell(-170+i*112,-130+q*220,9,15,'#3a9af0',3)
    g.pop()
def cal(g,s,t,c='#e8263c'):
    k=back(t/.3);g.push(200,330,-.06,k);g.box(-130,-110,260,230,22,'#ffffff',8,soft=False);g.box(-130,-110,260,70,22,c,0);g.tx('LỊCH',0,-58,46);g.tx(s,0,70,86,'#2a2040',maxw=230);g.pop()
def room(g,t,a='#8fd8c8',b='#4aa898',f='#c98a5a'):
    g.lin(0,0,0,1250,(0,a),(1,b));g.c.paint();r=random.Random(4)
    for i in range(6):
        for j in range(7):g.ell(i*200+(j%2)*100+20,120+j*160,12,12,'#ffffff',0,soft=False,al=.22)
    g.c.rectangle(0,1200,W,H);g.lin(0,1200,0,H,(0,f),(1,dk(f,.35)));g.c.fill();g.c.rectangle(0,1186,W,20);g.col('#ffffff');g.c.fill()
    for y in(1300,1440,1640):g.ln([(0,y),(W,y)],dk(f,.3),4)
def mango(g,x,y,s,r=0,c='#ffb52e'):
    g.push(x,y,r,s);g.blob([(-60,0),(-40,-52),(20,-60),(64,-20),(50,34),(0,56),(-46,40)],c,5);g.ell(-18,-28,16,9,'#fff',0,soft=False,al=.6);g.ln([(20,-58),(26,-80)],'#6a4a2a',8,2);g.blob([(26,-76),(60,-104),(84,-86),(54,-68)],'#4aa84a',3);g.pop()
def hen(g,x,y,s,t,o=0,bl=0):
    b=abs(sin(t*5))*6;g.push(x,y-b,0,s);g.blob([(-150,-20),(-190,-110),(-120,-96),(-40,-100),(40,-160),(110,-120),(124,-20),(60,50),(-70,54)],'#ffffff',6);g.blob([(-80,-30),(0,-56),(30,-10),(-40,24)],'#e8e0d8',4)
    g.blob([(50,-150),(60,-250),(120,-270),(160,-220),(140,-130)],'#ffffff',6);[g.ell(82+i*26,-272-(i==1)*10,17,22,'#e8263c',4) for i in range(3)]
    eye(g,108,-214,18,(.3,sin(t*3)*.4),bl);g.poly([(144,-216),(194,-200),(144,-184)],'#ffa52e',4);g.ell(148,-166,12,20,'#e8263c',4);g.pop()
def melon(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,hat=0,hx_=0,hy=0,hr=0,bl=0):
    g.push(x,y,rot,s);g.ell(0,0,170,160,'#3aa84a',8)
    for i in(-2,-1,0,1,2):g.ln([(i*34,-150+abs(i)*12),(i*72,0),(i*34,150-abs(i)*12)],'#1b6a30',12)
    g.ell(0,16,108,86,'#8fe08a',0,soft=False,al=.55)
    for sx in(-1,1):eye(g,sx*46,-6,32,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    mouth(g,0,64,60,o,mood)
    if hat==1:g.ln([(-150,-30),(-90,140),(0,176)],'#33343f',14,3);g.ln([(150,-30),(90,140),(0,176)],'#33343f',14,3);g.box(-28,160,56,34,8,'#e8263c',5)
    if hat:
        g.push(hx_,hy-(186 if hat==2 else 160),hr,1.1);mu(g,0,0,1,legs=False,arms=False,face=False,strap=0 if hat==2 else 1) if hat==2 else hat0(g);g.pop()
    g.pop()
def hat0(g):
    g.blob([(-158,50),(-164,-30),(-112,-130),(0,-172),(112,-130),(164,-30),(158,50),(80,76),(0,82),(-80,76)],Y_,8);g.blob([(-34,-166),(0,-172),(34,-166),(40,-20),(36,70),(-36,70),(-40,-20)],'#e8453c',0);g.ell(-84,-90,34,17,'#ffffff',0,soft=False,al=.6);g.blob([(-168,44),(-90,64),(0,72),(90,64),(168,44),(150,84),(0,112),(-150,84)],'#e8a91e',6)
def paper(g,x,y,rot,k,lines,sz=54,w=560,c='#fff7e0',tc='#3a2a50'):
    h=110+len(lines)*sz*1.45;g.push(x,y,rot,k);g.box(-w/2,-h/2,w,h,14,c,7,soft=False)
    for i,l in enumerate(lines):g.tx(l,0,-h/2+60+sz*.7+i*sz*1.45,sz if i else sz*1.12,tc if i else '#e8263c',maxw=w-60)
    g.pop()
def lab(g,t):
    g.lin(0,0,0,H,(0,'#2a4a8a'),(1,'#5a8ac8'));g.c.paint()
    for i in range(1,8):g.c.rectangle(i*140,0,3,1200);g.col('#ffffff',.12);g.c.fill();g.c.rectangle(0,i*160,W,3);g.col('#ffffff',.12);g.c.fill()
    g.c.rectangle(0,1200,W,H);g.lin(0,1200,0,H,(0,'#d5dbe8'),(1,'#8a94ac'));g.c.fill()
    for i in range(14):g.poly([(i*90-20,1200),(i*90+30,1200),(i*90+4,1236),(i*90-46,1236)],'#ffd83a' if i%2 else '#2a2a3a',0,soft=False)
def cart(g,x,y,a):
    g.shadow(x,y+62,240,24);g.box(x-220,y-30,440,64,18,'#e8453c',7);[wheel(g,x+q,y+44,40,a) for q in(-140,140)]
def draw(g,n,t,d,T,o):
    te,m,co,nu=o('teo'),o('mu'),o('co'),o('nu');bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#0e8a8a','#18a8a4');title(g,'CÁI MŨ BẢO HIỂM',t,'#fff',285,104,14);title(g,'XIN NGHỈ VIỆC!',max(0,t-.5),'#ffd83a',428,126,14)
        k=back((t-.2)/.35) if t>.2 else 0;mu(g,430,850,1.6,m,'angry',(.3,.1),sin(t*5)*.04,la=(-200,40+sin(t*9)*30),ra=(250,20));paper(g,430+1.6*250+60,870,.08+sin(t*4)*.04,k,['ĐƠN','NGHỈ','VIỆC'],60,300)
        person(g,900,1480,.6,0,mood='shock',lk=(-.7,-.6),helmet=False,lh=(-125,-150),rh=(125,-150))
    elif n=='quit':
        room(g,t);person(g,360,1480,1.55,te,mood='shock' if te<.1 else 'n',lk=(.8,.1),lh=(-120,-30+sin(t*9)*12),rh=(130,-40-sin(t*9)*12),helmet=False,bl=bl);g.box(690,1090,330,40,10,'#b87a4a',6);g.box(720,1130,30,300,6,'#9a5f36',5);g.box(960,1130,30,300,6,'#9a5f36',5);mu(g,855,930,.78,0,'angry',(-.7,-.2),0,la=(-110,130),ra=(110,130));[g.tx('?',470+i*110,400-18*sin(t*6+i),120,'#ffd83a',F1,10) for i in range(3)]
    elif n=='mango':
        rays(g,t,'#ff8a2e','#ffa24a',cy=900);cal(g,'THỨ 2',t);title(g,'GIỎ XOÀI?!',max(0,t-.4),'#fff',540,130,14) if 0 else None;mx,my=560,930;g.push(mx,my,sin(t*6)*.03)
        for i in range(7):
            q=clamp((t-.5-i*.22)/.25)
            if q>0:mango(g,(-150,-50,60,160,-90,20,120)[i],(-150,-176,-172,-146,-232,-262,-226)[i]-(1-q)*600,1.15,i*.7,'#ffb52e' if i%3 else '#a8d84a')
        g.c.save();g.c.scale(1.7,-1.55);hat0(g);g.c.restore()
        for sx in(-1,1):g.ln([(sx*250,40),(sx*210,-300),(0,-420)],'#33343f',16,3)
        for sx in(-1,1):eye(g,sx*84,70,58,(sin(t*3)*.4,-.7),0,0,'sad');g.ln([(sx*84-44,-4+sx*-12),(sx*84+44,-4+sx*12)],'#7a4a0a',15)
        mouth(g,0,176,92,m,'sad');g.pop();tag(g,'GIỎ ĐỰNG XOÀI',650,330,'#e0522a',max(0,t-1.6),66)
    elif n=='stool':
        g.lin(0,0,0,1000,(0,'#7fd0f5'),(1,'#d8f3ff'));g.c.paint();g.c.rectangle(0,960,W,H);g.lin(0,960,0,H,(0,'#3a9ad8'),(1,'#1b5a9a'));g.c.fill()
        for i in range(8):x=(i*190+t*30)%1300-100;g.ln([(x,1040+(i%3)*110),(x+90,1040+(i%3)*110)],'#a8e0ff',7)
        g.blob([(-60,1210),(120,1150),(420,1160),(600,1230),(640,1420),(300,1960),(-200,1960)],'#6ab84a',7);tree(g,90,1190,1.25);cal(g,'THỨ 3',t);j=sin(t*3)*6
        mu(g,370,1265,1.3,m,'sad',(-.3,-.8),0,la=(-200,90),ra=(200,90),legs=False,sweat=t);g.push(370,1385+j*.3,0,1.1);g.pop()
        g.push(370,1075+j,0,1.0);limb(g,(-20,-10),(190,10),-10,'#3a4a80',44);limb(g,(190,10),(226,150),6,'#3a4a80',38);shoe(g,232,156);g.blob([(-62,-130),(0,-146),(62,-130),(66,-20),(56,20),(-56,20),(-66,-20)],'#2f9be8',5);head(g,0,-226,1,0,mood='smile',lk=(.8,.3),helmet=False);limb(g,(44,-110),(160,-70),-16,'#3fa8f0',30);hand(g,160,-70);g.pop()
        rx,ry=370+160,1075-70+j;g.ln([(rx-30,ry+30),(rx+330,ry-330)],'#8a5a2a',12,3);g.ln([(rx+330,ry-330),(rx+340,1220)],'#ffffff',4);g.ell(rx+340,1220+sin(t*5)*10,18,24,'#e8263c',4);tag(g,'GHẾ CÂU CÁ',690,330,'#1b6ae0',max(0,t-.7),70)
    elif n=='hen':
        g.lin(0,0,0,H,(0,'#ffe0a0'),(1,'#e8a85a'));g.c.paint();[g.box(i*180-20,120,160,1080,8,mix('#d89a5a','#c08040',i%2),5,soft=False) for i in range(7)];g.c.rectangle(0,1200,W,H);g.col('#b87a3a');g.c.fill();r=random.Random(5);[g.ln([(x:=r.random()*W,y:=1230+r.random()*300),(x+50,y+r.random()*30-15)],'#f0cf7a',7) for _ in range(40)]
        cal(g,'THỨ 4',t);g.push(560,1050,sin(t*8)*.02);hen(g,0,-120,1.75,t,bl=bl);r=random.Random(3);[g.ln([(-300+i*30,-60+r.random()*50),(-330+i*32,-130+r.random()*50)],'#f0cf7a',10,2) for i in range(20)]
        g.c.save();g.c.scale(1.9,-1.4);hat0(g);g.c.restore()
        for sx in(-1,1):eye(g,sx*84,60,56,(0,-.9),0,0,'shock');
        mouth(g,0,164,86,m,'shock');g.pop();q=clamp((t-d*.62)/.25)
        for i in range(3):
            if t>d*(.55+i*.1):g.ell(230+i*130,1350,50,64,'#fff4e0',5)
        tag(g,'CỤC TÁC!',560,340,'#e8263c',t-d*.55,70) if t>d*.55 else None
    elif n in('thu','mirror'):
        ST.draw(g,T*600,t);dash(g,t,8)
        if n=='thu':
            s=1.12;x=500;y=GY+sin(t*25)*3;ride(g,x,te,T*18,'sly' if te<.1 else 'n',lk=(.7,0),s=s,y=y,helmet=False,bl=bl);sw=sin(t*8)*.35;g.push(x+s*160,y-s*470,sw);g.ln([(0,-10),(0,40)],'#33343f',12);mu(g,0,100,.36*s,0,'sad',(-.6,-.3),legs=False,arms=False);g.pop();cal(g,'THỨ 5',t)
        else:
            sw=sin(t*5)*.16;g.push(560,1000,0,1);g.ln([(-20,380),(60,-250)],'#5a6070',34,6);g.ell(70,-330,190,140,'#33343f',8);g.ell(70,-330,164,116,'#a8d8f0',4)
            for sx in(-1,1):eye(g,70+sx*50,-350,28,(0,.8),bl)
            mouth(g,70,-290,44,0,'n');g.push(40,-190,sw);g.ln([(-60,0),(-150,170)],'#33343f',16,3);g.ln([(60,0),(150,170)],'#33343f',16,3);mu(g,0,250,1.2,m,'angry',(.1,-.8),legs=False,arms=False);g.pop();g.pop();title(g,'GƯƠNG LÀM GÌ CÓ ĐẦU!',max(0,t-d*.45),'#ffd83a',330,84,13) if t>d*.45 else None
    elif n=='hair':
        room(g,t,'#ffb0c8','#e87aa0');g.ell(540,760,430,470,'#c98a4a',12);g.ell(540,760,390,430,'#cfeefa',5);g.c.save();g.c.translate(540,760);g.c.scale(390,430);g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip();person(g,540,1640,2.3,te,mood='smile' if te<.1 else 'n',lk=(sin(t*2)*.5,-.4),lh=(-60,60),rh=(110+sin(t*9)*14,-190),helmet=False,rot=sin(t*3)*.06,bl=bl);cx,cy=540+2.3*(110+sin(t*9)*14),1640-2.3*440
        g.box(cx-20,cy-60,34,170,8,'#e8263c',5);[g.box(cx-62,cy-54+i*22,46,11,3,'#e8263c',2) for i in range(7)];g.c.restore();[star(g,(210,880,850)[i],(430,480,1010)[i],34+12*sin(t*6+i),rot=t+i) for i in range(3)];tag(g,'MÁI TÓC 20 NGHÌN',540,1270,'#8a3ae0',max(0,t-d*.5),60) if t>d*.5 else None
    elif n=='head':
        rays(g,t,'#3a2a7a','#4e3a98');h=t>d*.5;q=ease((t-.4)/(d*.35));g.push(290,760,0,1.5);head(g,0,0,1,0,mood='smile',helmet=False);[g.ln([(-60+i*20,-116),(-66+i*22,-120-q*90-(i%2)*20)],'#2b1a22',12) for i in range(7)];g.pop();tag(g,'TÓC: MỌC LẠI',290,1010,'#1b9a5a',t,46)
        if h:
            k=back((t-d*.5)/.3);g.push(800,760,0,k*1.5);g.c.new_path();g.c.set_dash([24,18]);g.c.arc(0,0,100,0,2*pi);g.col('#ffffff');g.c.set_line_width(8);g.c.stroke();g.c.set_dash([]);g.tx('?',0,46,140,'#ff5a6a',F1,9);g.pop();tag(g,'ĐẦU: KHÔNG!',800,1010,'#e8263c',t-d*.5,46)
        mu(g,540,1270,.62,m,'angry',(0,-.4),0);title(g,'CÁI NÀO MỌC LẠI?',t,'#fff',330,98,13)
    elif n=='wear':
        room(g,t);q=ease((t-.1)/.4);person(g,540,1560,1.9,te,mood='sly' if te<.1 else 'n',lk=(.3,-.2),lh=(-150,-150),rh=(150,-150),helmet=False,bl=bl);hy=1560-1.9*376;g.push(540,hy-205-(1-q)*420,-.03,1.9*.66);mu(g,0,0,1,0,'sly',(0,.4),legs=False,arms=False);g.pop()
    elif n=='strap':
        rays(g,t,'#c0392b','#d9503f');title(g,'CHƯA CÀI QUAI!',t,'#ffd83a',330,120,14);sw=sin(t*7);mu(g,540,760,1.75,m,'angry',(0,.5),sin(t*4)*.03,legs=False,la=(-230,150),ra=(230,150))
        for sx in(-1,1):g.push(540+sx*212,1060,sw*.2);g.glow(0,60,120,'#ffd83a',.6+.3*sw);g.pop()
        for sx in(-1,1):g.poly([(540+sx*330,1310),(540+sx*250,1210),(540+sx*280,1300)],'#ffd83a',5)
        g.ln([(300,1290),(360,1170)],'#ffd83a',18,5);g.ln([(780,1290),(720,1170)],'#ffd83a',18,5)
    elif n=='itch':
        room(g,t,'#9ab8f0','#5a7ac8');person(g,540,1640,2.1,te,mood='sad' if te>.1 else 'dizzy' if 0 else 'n',lk=(.2,.6),lh=(-72+sin(t*22)*12,-24),rh=(72+sin(t*22+2)*12,-24),helmet=False,rot=sin(t*6)*.08,bl=bl);hy=1640-2.1*376;mu(g,540,hy-250,1.25,0,'angry',(0,.7),sin(t*6)*.08,legs=False,arms=False);title(g,'NGỨA CỔ LẮM!',t,'#fff',300,100,13)
    elif n=='lab':
        lab(g,t);title(g,'THÍ NGHIỆM DƯA HẤU',t,'#ffd83a',310,92,13);g.box(90,1040,900,60,14,'#e8ecf5',7);g.box(140,1100,40,220,6,'#aab4c8',5);g.box(900,1100,40,220,6,'#aab4c8',5)
        for i,x in enumerate((280,800)):
            q=back((t-.3-i*.35)/.35) if t>.3+i*.35 else 0;melon(g,x,880-abs(sin(t*4+i))*20*(q>=1),.92*max(q,.001),0,'n' if i else 'shock',(-.5+i,-.5),bl=bl);g.box(x-60,1046,120,48,10,['#e8263c','#1b9a5a'][i],4);g.tx('SỐ '+'12'[i],x,1084,38)
        mu(g,540,740,.7,m,'sly',(0,.2),0,la=(-200,-20+sin(t*8)*20),ra=(200,-20-sin(t*8)*20));g.box(480,800,120,0.1,0,'#fff',0) if 0 else None
    elif n in('melon1','melon2'):
        lab(g,t);a=n=='melon1'
        if a:
            st=d*.52;q=clamp(t/st);x=130+q*430;hit=t>st;u=max(0,t-st);tag(g,'KHÔNG CÀI QUAI',540,300,'#e8263c',t,70);cart(g,x,1140,x*.03);melon(g,x,960,.9,0,'n' if not hit else 'shock',(.6,0) if not hit else (.9,-.5),.0+(.18*math.exp(-3*u)*cos(u*14) if hit else 0),hat=2,hx_=u*900,hy=-u*760+u*u*560,hr=u*5)
            g.box(860 if not hit else 860,1010,50,200,8,'#e8263c',6);smoke(g,x-200,1180,t) if hit and u<.8 else None
            if hit:title(g,'MŨ BAY!!!',u,'#ffd83a',490,130,15)
        else:
            st=d*.42;tag(g,'CÀI QUAI VỪA KHÍT',540,300,'#1b9a5a',t,66);u=t-st;y=720 if t<st*.75 else 720+ease((t-st*.75)/(st*.25))*310;b=abs(sin(u*8))*70*math.exp(-3*u) if u>0 else 0;sq=1
            g.box(330,880,420,40,8,'#e8ecf5',6) if t<st*.75 else None;melon(g,540,y-b,1.05,0,'shock' if t<st else 'smile',(0,.8) if t<st else (0,0),(sin(u*9)*.12*math.exp(-2*u) if u>0 else 0),hat=1)
            if 0<u<.5:
                for i in range(8):aa=i*pi/4;g.ln([(540+cos(aa)*(230+u*200),1010+sin(aa)*(200+u*160)),(540+cos(aa)*(290+u*260),1010+sin(aa)*(260+u*200))],'#ffd83a',14,4)
            if u>d*.2:title(g,'DƯA VẪN CƯỜI!',u-d*.2,'#ffd83a',475,112,14);heart(g,860,760,1.6+.15*sin(t*7));heart(g,220,820,1.2+.15*sin(t*7+1))
    elif n in('fine','fine2','both','kid'):
        c={'fine':('#d8561a','#ee7032'),'fine2':('#8a3ac0','#a252d8'),'both':('#1b5a9a','#2a74ba'),'kid':('#0e8a6a','#1aa680')}[n];rays(g,t,*c)
        if n in('fine','fine2'):
            if n=='fine':panel(g,t,'KHÔNG ĐỘI MŨ','người đi xe máy','400–600K','NGHỊ ĐỊNH 168/2024',d*.55,'#b8321a',540)
            else:panel(g,t,'KHÔNG CÀI QUAI','đội mũ mà không cài quai đúng cách','400–600K','PHẠT Y NHƯ KHÔNG ĐỘI!',d*.55,'#5a1a8a',540)
            lamp(g,250,1130,.5,'d',co,mood='angry',lk=(.6,-.6),ra=(240,40+sin(t*8)*20),pole=700,t=t);h=n=='fine2';person(g,800,1480,.95,0,mood='shock',lk=(-.3,-1),lh=(-125,-150),rh=(125,-150),sweat=t,helmet=False)
            if h:mu(g,800,1480-.95*376-112,.62,0,'sly',(0,.5),.18+sin(t*4)*.06,legs=False,arms=False)
        elif n=='both':
            title(g,'2 NGƯỜI, 2 LẦN PHẠT',t,'#ffd83a',300,96,13);g.shadow(540,1330,430,40)
            def rd():
                g.push(-215,-262);limb(g,(14,-14),(130,30),-10,'#f5f0ff',40);g.blob([(-52,-140),(0,-156),(52,-140),(58,-40),(50,12),(-50,12),(-58,-40)],'#ff7fae',5);head(g,4,-232,.95,0,mood='shock',lk=(.7,-.5),who='nu',helmet=False);g.pop();rider(g,0,mood='shock',lk=(.7,-.5),helmet=False)()
            bike(g,520,1330,1.12,0,'#e8453c',rider=rd)
            for i,(x,s,a) in enumerate(((760,'NGƯỜI LÁI',.42),(290,'NGƯỜI NGỒI SAU',.62))):
                if t>d*a:g.push(x,500+i*0,(-1)**i*.04,back((t-d*a)/.3));g.box(-220,-80,440,170,26,'#fff7e6',7,soft=False);g.tx(s,0,-20,48,'#5a3a50',maxw=400);g.tx('400–600K',0,62,76,'#e8263c',F3);g.pop()
            lamp(g,960,1040,.36,'d',co,mood='angry',lk=(-.8,0),pole=900,t=t)
        else:
            tag(g,'TỪ 6 TUỔI TRỞ LÊN',540,300,'#e8263c',t,76);title(g,'PHẢI CÓ MŨ!',max(0,t-.5),'#ffd83a',495,120,14);person(g,330,1440,1.25,0,mood='smile',lk=(.7,.4),rh=(150,-130),lh=(-90,50),bl=bl);k=ease((t-d*.35)/.5);person(g,760,1440,.78,0,mood='smile' if k>.9 else 'sad',lk=(0,0) if k>.9 else(-.5,-.4),shirt='#ff9a2a',helmet=k>.98,lh=(-90,40),rh=(95,-60 if k>.9 else 60))
            if k<=.98:g.push(760,1440-.78*376-150-(1-k)*230,0,.55);mu(g,0,0,1,0,'smile',legs=False,arms=False);g.pop()
            lamp(g,960,900,.36,'d',co,mood='n',lk=(-.8,.4),pole=1000,t=t)
    elif n=='fake':
        rays(g,t,'#5a7ae0','#7290f0');person(g,440,1500,1.6,te,mood='smile' if te<.1 else 'n',lk=(.8,.1),rh=(170,-100),lh=(-90,50),helmet=False,bl=bl);x,y=440+1.6*170,1500-1.6*(150+200);g.push(x+60,y-110,sin(t*7)*.12,1.5);g.blob([(-120,30),(-110,-50),(0,-96),(110,-50),(120,30),(0,46)],'#8fe0f0',6);g.blob([(70,10),(180,30),(190,50),(80,46)],'#5ab8d0',5);g.ell(-40,-46,26,12,'#ffffff',0,soft=False,al=.7);g.pop();g.push(x+110,y-330,.08,back((t-.7)/.3) if t>.7 else 0);g.box(-150,-60,300,116,24,'#ffd83a',7);g.tx('NHẸ TÊNH!',0,20,56,'#5a2a10',maxw=270);g.pop()
    elif n=='std':
        a=t<d*.36
        if a:rays(g,t,'#a81230','#cc1f40');title(g,'CÁI BÁT ÚP ĐẦU!',t,'#ffd83a',330,112,14);person(g,540,1580,1.9,0,mood='sad',lk=(0,-.9),helmet=False,lh=(-60,0),rh=(60,0));g.push(540,1580-1.9*376-170,.04*sin(t*9),1.9);g.blob([(-130,60),(-104,-30),(-50,-74),(50,-74),(104,-30),(130,60)],'#ffffff',6);g.box(-46,-90,92,22,8,'#e8e8f0',4);[g.ell(-80+i*40,24,13,13,'#2f6ae0',0) for i in range(5)];g.pop()
        else:
            u=t-d*.36;D=d*.64;rays(g,t,'#1b9a5a','#2ab46e');mu(g,540,1010,1.35,m,'n',(0,-.4),sin(t*4)*.03,strap=1,la=(-230,-60),ra=(230,-60))
            for i,(s,q) in enumerate((('ĐẠT CHUẨN',.03),('VỪA ĐẦU',.34),('QUAI CHẮC CHẮN',.6))):
                if u>D*q:g.push(540,290+i*142,0,back((u-D*q)/.3));g.box(-390,-60,780,120,32,'#ffffff',7,soft=False);g.ln([(-330,0),(-305,28),(-262,-30)],'#1b9a5a',18);g.tx(s,40,26,72,'#1b5a3a',maxw=580);g.pop()
    elif n in('flip','note'):
        g.lin(0,0,0,H,(0,'#4a3a7a'),(1,'#a86a8a'));g.c.paint();g.glow(540,860,640,'#ffd8a0',.65)
        if n=='flip':q=ease((t-d*.62)/.7);g.push(540,860,q*pi*.96);mu(g,0,0,1.7,m,'sad',(0,.3) if q<.1 else (0,-.4),0,strap=0,legs=False,arms=q<.05);g.pop()
        else:
            person(g,540,1790,2.0,te,mood='n',lk=(-.1,.8),lh=(-105,-40),rh=(105,-40),helmet=False,bl=bl);g.push(540,1390,0);g.c.save();g.c.scale(1.45,-1.1);hat0(g);g.c.restore();g.ell(0,-80,210,46,'#5a3a1a',6);g.pop();q=back((t-.3)/.4) if t>.3 else 0;paper(g,540,1270-q*60,-.05,max(q,.001),[''],70,230);heart(g,540,1275-q*60,1.5*max(q,.001))
            heart(g,540,560,1.3+.1*sin(t*5),'#ff7a9a')
    elif n=='letter':
        g.lin(0,0,0,H,(0,'#ffc8a8'),(1,'#ff9ab0'));g.c.paint();g.glow(540,700,700,'#fff6d0',.8);k=back(t/.4);g.push(540,640,-.02,k);g.box(-440,-330,880,660,20,'#fff9e6',9,soft=False)
        for i in range(5):g.ln([(-390,-150+i*112),(390,-150+i*112)],'#f0cfa8',4)
        for i,(s,a) in enumerate((('Anh nhớ đội mũ,',.02),('cài quai vào nhé.',.24),('Cả nhà mình,',.5),('chỉ có một anh thôi.',.68))):
            if t>d*a:g.c.save();g.c.rectangle(-420,-400,840*clamp((t-d*a)/(d*.17)),800);g.c.clip();g.tx(s,0,-170+i*122,72,'#c8304a' if i>1 else '#3a2a50',maxw=780);g.c.restore()
        heart(g,370,270,1.1);g.pop();person(g,540,1500,1.0,nu,who='nu',mood='smile' if nu<.1 else 'n',lk=(0,-.3),helmet=False,bl=bl,lh=(-40,-20),rh=(40,-20))
    elif n=='sorry':
        g.lin(0,0,0,H,(0,'#ffb870'),(1,'#ff7a7a'));g.c.paint();g.glow(540,900,700,'#fff0b0',.8);person(g,540,1760,1.9,te,mood='sad' if te<.1 else 'n',lk=(0,.6),lh=(-110,-20),rh=(110,-20),helmet=False,bl=bl);mu(g,540,1370,.95,0,'sad' if t<d*.6 else 'smile',(0,-.8) if t<d*.6 else (0,0),sin(t*2)*.05,legs=False,la=(-180,-20),ra=(180,-20));heart(g,540,430,1.8+.15*sin(t*6))
    elif n=='click':
        cl=t>d*.72;rays(g,t,'#1b8ae0','#38a2f4')
        if t<d*.36:
            mu(g,540,850,1.6,m,'smile' if m<.1 else 'n',(0,0),sin(t*9)*.05,la=(-230,-40),ra=(230,-40));q=t/(d*.36)
            for sx in(-1,1):g.push(540+sx*(400+q*60),760+q*120,sx*(.2+q*.6));g.poly([(-90,-120),(90,-120),(90,120),(-90,120)] if 0 else [(-80,-120),(80,-100),(60,-30),(84,30),(64,120),(-80,120)],'#fff7e0',6,soft=False);[g.ln([(-50,-70+i*44),(40,-70+i*44)],'#c0a890',8) for i in range(4)];g.pop()
            title(g,'XÉ ĐƠN!',t,'#ffd83a',330,150,15)
        else:
            q=ease((t-d*.36)/(d*.36));g.push(540,900,0,1);head(g,0,-30,2.8,0,mood='smile',lk=(0,0) if cl else(.0,.6));g.pop();gap=(1-q)*190
            g.box(540-150-gap,1200,150,90,18,'#c8ccd8',8);g.box(540+gap,1200,150,90,18,'#e8263c',8);g.ln([(540-150-gap,1245),(330-gap,1130)],'#33343f',24,4);g.ln([(690+gap,1245),(750+gap,1130)],'#33343f',24,4)
            if cl:
                u=t-d*.72;[g.ln([(540+cos(a)*(130+u*160),1245+sin(a)*(80+u*110)),(540+cos(a)*(190+u*220),1245+sin(a)*(130+u*150))],'#ffd83a',16,4) for a in np.arange(.3,6.5,.78)] if u<.5 else None;title(g,'TÁCH!',u,'#ffd83a',345,150,16)
    elif n in('sleep','promise'):
        g.lin(0,0,0,H,(0,'#1a1a4e'),(1,'#3a2a6a'));g.c.paint();(g.box(660,240,300,340,20,'#0c1030',10),g.ell(810,390,64,64,'#fff3c4',0),g.glow(810,390,170,'#fff0b0',.5),[g.ell(700+i*47,290+(i*83)%250,4,4,'#fff',0,soft=False) for i in range(6)]) if n=='sleep' else None;g.c.rectangle(0,1200,W,H);g.col('#4a3260');g.c.fill()
        if n=='sleep':
            g.box(20,1010,820,80,30,'#ffffff',6);g.box(0,1070,860,220,24,'#8a5a3a',8);g.box(40,860,230,160,40,'#ffffff',7);g.push(215,900,-pi/2+.12);head(g,0,0,1.05,0,mood='n',bl=1);g.pop();g.blob([(300,1000),(330,870),(560,840),(800,900),(850,1080),(560,1100),(300,1090)],'#ff8a5a',7);[g.tx('Z',300+i*80,720-i*90-10*sin(t*3+i),60+i*26,'#bfe0ff',F1,6) for i in range(3)];person(g,930,1440,1.05,nu,who='nu',mood='angry' if nu>.1 else 'n',lk=(-.9,.1),helmet=False,lh=(-150,-40+sin(t*10)*16),rh=(70,-10),bl=bl)
        else:
            g.box(60,860,960,420,60,'#8a5a3a',9);g.box(170,880,740,260,70,'#ffffff',7);head(g,540,850,2.1,te,mood='n' if te>.1 else 'smile',lk=(-.4,-.1) if te>.1 else (0,0),bl=bl);g.blob([(20,1120),(200,1050),(540,1080),(880,1050),(1060,1120),(1090,1900),(-20,1900)],'#ff8a5a',8);[hand(g,540+sx*170,1090,44) for sx in(-1,1)];title(g,'ĐÃ HỨA RỒI!',t,'#ffd83a',330,120,14)
            for i in(0,2):heart(g,210+i*330,560-20*sin(t*4+i),1)
    elif n=='cta':
        rays(g,t,'#0e8a8a','#18a8a4');title(g,'ĐỘI MŨ RỒI',t,'#fff',285,106,14);title(g,'CÀI QUAI CHƯA?',max(0,t-.6),'#ffd83a',438,126,14);mu(g,540,960,1.55,m,'n' if m>.1 else 'smile',(sin(t*2)*.3,0) if m>.1 else (0,0),sin(t*4)*.04,la=(-230,-60+sin(t*8)*40),ra=(230,-60-sin(t*8)*40),strap=1)
        if t>2.4:tag(g,'GỬI NGƯỜI HAY TREO MŨ Ở GƯƠNG',540,585,'#e0522a',t-2.4,48)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1]
    A('hook',.05,s.boing(),.3);A('hook',.5,s.thud(),.45);A('quit',.05,s.pop(),.3);[A('mango',.6+k*.22,s.pop(),.25) for k in range(7)];A('stool',.3,s.thud(),.45);A('stool',.7,s.boing(),.25)
    [A('hen',.3+k*.35,s.sw(500,900,.12),.2) for k in range(3)];[A('hen',d('hen')*(.55+k*.1),s.pop(),.3) for k in range(3)];A('thu',0,s.motor(d('thu'),100,150),.22);A('mirror',0,s.motor(d('mirror'),110,130),.16);A('mirror',d('mirror')*.45,s.boing(),.25)
    [A('hair',.3+k*.35,s.whoosh(.2,2000,6000),.18) for k in range(5)];A('head',d('head')*.5,s.buzz(),.2);A('wear',.4,s.thud(),.4);A('strap',.05,s.buzz(.4,120),.2);[A('itch',.2+k*.18,s.whoosh(.1,1500,5000),.2) for k in range(8)]
    A('lab',.3,s.pop(),.3);A('lab',.65,s.pop(),.3);q=d('melon1')*.52;A('melon1',0,s.motor(q,80,190),.22);A('melon1',q,s.bp(s.R.normal(size=int(.5*s.sr)),1800,3200)*s.np.exp(-s.T(.5)*5),.35);A('melon1',q+.1,s.sw(500,1800,.7,2),.2)
    q=d('melon2')*.42;A('melon2',q-.2,s.whoosh(.25),.3);A('melon2',q,s.thud(),.8);A('melon2',q+d('melon2')*.2,s.up(),.2)
    for n in('fine','fine2'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.12) for k in range(4)];A(n,d(n)*.55,s.buzz(.35,120),.2)
    [A('both',d('both')*a,s.thud(),.45) for a in(.42,.62)];A('kid',.05,s.pop(),.3);A('kid',d('kid')*.35+.5,s.ding(),.22);A('fake',.7,s.pop(),.3);A('std',.05,s.boing(),.3);[A('std',d('std')*(.36+.64*a),s.ding(1318+300*i),.2) for i,a in enumerate((.03,.34,.6))]
    A('flip',d('flip')*.62,s.whoosh(.6,300,1500),.3);A('note',.3,s.ding(1568),.2);[A('letter',.4+k*.95,s.sw(90,50,.16),.35) for k in range(4)];A('sorry',d('sorry')*.6,s.ding(),.2)
    A('click',.05,s.bp(s.R.normal(size=int(.4*s.sr)),1500,7000)*s.np.exp(-s.T(.4)*5),.5);A('click',d('click')*.72,s.shutter(),.8);A('click',d('click')*.72+.08,s.ding(1760),.25)
    [A('sleep',.1+k*.7,s.sw(220,130,.5,2),.14) for k in range(3)];A('promise',.05,s.boing(),.25);A('cta',.05,s.up(),.2);A('cta',2.4,s.pop(),.3)
