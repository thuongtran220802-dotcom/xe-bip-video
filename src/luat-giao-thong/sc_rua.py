from lib import *
from sc_den import title,dash,smoke,tag
from sc_dt import panel
VOICES={'ke':(1,1.1,0),'rua':(9,1.12,-1)}
HEAD='CỔ TÍCH ĐƯỜNG PHỐ'
FINE_TAGS=('f1','f2','car','acc')
SOFT=('shell','heart','sorry')
GR='#5aa84a';SH='#b0743a';SKR='#9ad06a'
def mirror(g,x):g.c.translate(x,0);g.c.scale(-1,1)
class Land:
    """đồng quê truyện tranh: đồi, tre, hàng rào, đường"""
    def __init__(s):
        r=random.Random(21)
        def far(g):
            for k,(c,y,a) in enumerate((('#a8dcc0',860,110),('#7cc890',960,90),('#58b070',1060,70))):
                p=[(x,y+a*sin(x/1440*2*pi*(k+1)+k*2)) for x in range(0,1461,40)];g.poly(p+[(1460,1300),(0,1300)],c,0,soft=False)
            for i in range(9):x=60+i*160;g.ell(x,1010+(i%3)*30,44,54,['#e88aa8','#f2b04a','#4a9a5a'][i%3],4)
        s.far=tile(1440,far)
        def near(g):
            g.lin(0,1120,0,1240,(0,'#8ad05a'),(1,'#5aa83a'));g.c.rectangle(0,1130,2160,110);g.c.fill()
            for i in range(24):g.box(i*90+10,1100,22,104,8,'#fff6e6',4)
            g.c.rectangle(0,1126,2160,16);g.col('#fff6e6');g.c.fill();g.c.rectangle(0,1164,2160,16);g.c.fill()
            for x in(240,980,1720):tree(g,x,1180,1.15)
            for x in(600,1340):
                for j in range(5):g.ln([(x+j*22,1180),(x+j*22+(j-2)*8,820+abs(j-2)*36),(x+j*22+(j-2)*44,760+abs(j-2)*50)],'#5a9a3a',13,3);[g.poly([(x+j*22+(j-2)*8,860+q*60),(x+j*22+70*sx,830+q*60),(x+j*22+20*sx,876+q*60)],'#7ac04a',3) for q in range(3) for sx in(-1,1)]
            for x,c in((420,'#f6c95a'),(1560,'#f2a7bd')):g.box(x-100,960,200,230,8,c,6);g.poly([(x-140,970),(x,850),(x+140,970)],'#d8543a',6);g.box(x-30,1080,60,110,6,'#7a4a3a',5);g.box(x+44,1010,40,46,6,'#a8dcf2',4);g.box(x-84,1010,40,46,6,'#a8dcf2',4)
            for i in range(40):g.ell(r.random()*2160,1206+r.random()*26,7,7,['#ff7fae','#ffd83a','#ffffff'][i%3],0)
        s.near=tile(2160,near)
        def road(g):
            g.lin(0,1236,0,H,(0,'#7d8296'),(1,'#525668'));g.c.rectangle(0,1236,1080,H);g.c.fill();g.c.rectangle(0,1236,1080,12);g.col('#fff');g.c.fill()
            for a in(0,360,720):g.poly([(a+40,1392),(a+230,1392),(a+215,1412),(a+20,1412)],'#fff6da',0,soft=False)
        s.road=tile(1080,road)
    def draw(s,g,off,t):
        g.lin(0,0,0,1200,(0,'#6ac4f4'),(1,'#fff0c8'));g.c.paint();g.glow(860,360,330,'#fff3a0',.9);g.ell(860,360,80,80,'#ffe25a',0)
        for i,(y,k) in enumerate(((270,1.2),(450,.8),(190,.7))):cloud(g,(i*470+t*14-off*.05)%1500-200,y,k)
        scroll(g,s.far,off*.2,1440);scroll(g,s.near,off*.62,2160);scroll(g,s.road,off,1080)
def note(g,x,y,s):g.push(x,y,sin(y*.03)*.15,s);g.ln([(14,0),(14,-62),(40,-48)],'#ffffff',10,5);g.ell(0,2,18,14,'#ffffff',5,soft=False);g.pop()
LD=Land()
def ears(g,t=0,fl=0):
    """tai thỏ gắn trên mũ, gốc = giữa đầu"""
    for sx in(-1,1):
        g.push(sx*46,-134,sx*.16-fl*.7+sin(t*9+sx)*.07);g.blob([(-28,10),(-34,-90),(0,-176),(34,-90),(28,10)],'#ffffff',5);g.blob([(-13,-6),(-16,-84),(0,-134),(16,-84),(13,-6)],'#ffb0c8',0);g.pop()
def tho(g,x,o=0,a=0,mood='n',lk=(.6,0),s=.98,y=GY+20,tilt=0,t=0,fl=0,**k):
    f=rider(g,o,'teo',mood=mood,lk=lk,**k)
    def r():g.push(-112,-508);ears(g,t,fl);g.pop();f()
    bike(g,x,y,s,a,'#e8453c',rider=r,tilt=tilt)
def teo(g,x,y,s,o=0,t=0,**k):
    g.push(x,y,0,s);g.push(0,-376,k.get('lean',0));ears(g,t);g.pop();g.pop();person(g,x,y,s,o,**k)
def shell(g,s=1):
    g.blob([(-130,60),(-140,-40),(-80,-130),(20,-150),(110,-100),(138,0),(110,70),(0,92)],SH,7)
    for x,y in((-60,-50),(20,-80),(74,-20),(-10,0),(-80,24),(50,44)):g.poly([(x+cos(i*pi/3)*34,y+sin(i*pi/3)*32) for i in range(6)],'#d89a55',4)
def rhead(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,rot=0,helmet=True):
    """đầu cụ Rùa"""
    g.push(x,y,rot,s);g.blob([(-96,-10),(-66,-88),(0,-106),(66,-88),(96,-10),(92,52),(50,92),(0,100),(-50,92),(-92,52)],SKR,6)
    for sx in(-1,1):
        eye(g,sx*40,-12,30,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.c.new_path();g.c.arc(sx*42,-10,40,0,2*pi);g.col('#7a4a2a');g.c.set_line_width(7);g.c.stroke()
        g.blob([(sx*16,-58),(sx*46,-78),(sx*76,-58),(sx*46,-60)],'#ffffff',4);g.glow(sx*62,38,26,'#ff7a6a',.5)
    g.ln([(-4,-12),(4,-12)],'#7a4a2a',7);g.ell(-9,24,4,5,'#4a7a2a',0);g.ell(9,24,4,5,'#4a7a2a',0)
    mouth(g,0,52,62,o,'smile' if mood=='smile' else mood)
    g.blob([(-30,92),(-22,150),(0,190),(22,150),(30,92),(0,104)],'#ffffff',5)
    if helmet:g.blob([(-108,-34),(-104,-92),(-58,-142),(0,-154),(58,-142),(104,-92),(108,-34),(60,-60),(0,-68),(-60,-60)],'#4a90e0',6);g.ell(-50,-108,24,11,'#fff',0,soft=False,al=.55);g.ln([(-94,-34),(-88,40),(-30,92)],'#33343f',7);g.ln([(94,-34),(88,40),(30,92)],'#33343f',7)
    g.pop()
def cu(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,lh=(-150,40),rh=(150,40),cane=1,walk=None,helmet=True,rot=0):
    """cụ Rùa đứng, gốc = mặt đất"""
    g.push(x,y,0,s);g.shadow(0,4,150,22);a=sin(walk)*22 if walk is not None else 0
    g.push(0,-190,0,1.12);shell(g);g.pop()
    for sx in(-1,1):g.blob([(sx*20,-90),(sx*76,-90),(sx*84+sx*a*.4,-6),(sx*26+sx*a*.4,-6)],SKR,6)
    g.blob([(-84,-270),(0,-292),(84,-270),(92,-150),(66,-74),(0,-62),(-66,-74),(-92,-150)],'#f6e3a8',6);[g.ln([(-80+i*3,-230+i*44),(80-i*3,-230+i*44)],'#d8bd78',5) for i in range(4)]
    if cane:g.ln([(rh[0],-6),(rh[0],rh[1]-300),(rh[0]-34,rh[1]-324)],'#8a5a2a',15,3)
    for p,sx in((lh,-1),(rh,1)):limb(g,(sx*70,-236),(p[0],p[1]-260),sx*-14,SKR,34);g.ell(p[0],p[1]-260,24,24,SKR,4)
    rhead(g,0,-356,1.05,o,mood,lk,bl,rot,helmet);g.pop()
def cuxe(g,x,o=0,a=0,mood='smile',lk=(.6,0),s=.98,y=GY+20,bl=0,wave=None):
    """cụ Rùa chạy xe"""
    def r():
        g.push(-120,-262);g.push(-62,-70,-.25,.92);shell(g);g.pop();limb(g,(14,-14),(140,24),-8,SKR,46);limb(g,(140,24),(150,134),4,SKR,40);g.box(118,122,80,26,12,'#8a5a3a',4)
        g.blob([(-30,-150),(30,-156),(64,-100),(56,4),(-20,14)],'#f6e3a8',6);[g.ln([(-20,-110+i*36),(56,-114+i*36)],'#d8bd78',5) for i in range(3)]
        rhead(g,40,-244,1,o,mood,lk,bl);p=wave or(238,-122);limb(g,(40,-124),p,-22,SKR,32);g.ell(p[0],p[1],22,22,SKR,4);g.pop()
    bike(g,x,y,s,a,'#4ab06a',rider=r)
def book(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,rot=0,la=(-250,90),ra=(250,90),legs=True):
    """cô Sách Cổ Tích"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):g.ln([(sx*60,210),(sx*66,300)],'#5a3a8a',22,4);g.ell(sx*76,308,42,20,'#ffd83a',5)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*150,70),p,sx*-20,'#7a4ab8',26);g.ell(p[0],p[1],27,27,'#fff',4)
    g.box(-150,-220,330,440,16,'#fff6dc',6);[g.ln([(168,-196+i*9),(168,-192+i*9)],'#d8c8a0',14) for i in range(44)];g.box(-176,-226,330,450,24,'#8a4ad0',8);g.box(-176,-226,44,450,20,'#6a34a8',5)
    g.box(-112,-204,246,408,18,'#9a5ae0',4);[star(g,q,w,18,'#ffd83a',3) for q,w in((-84,-176),(106,-176),(-84,176),(106,176))]
    g.tx('CỔ TÍCH',10,-126,52,'#ffd83a',F1)
    for sx in(-1,1):eye(g,10+sx*48,-34,36,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.ln([(10+sx*78,-58),(10+sx*98,-76)],'#2a1530',7);g.glow(10+sx*78,24,30,'#ff6a9a',.6)
    k={'sad':-.35,'angry':.3}.get(mood,0);[g.ln([(10+sx*48-24,-88+sx*k*26),(10+sx*48+24,-88-sx*k*26)],'#3a1a5a',9) for sx in(-1,1)]
    mouth(g,10,60,74,o,mood,'#ff4a7a');g.ln([(60,224),(64,300),(50,330)],'#e8263c',16,3);g.pop()
def sign40(g,x,y,s,n='40'):
    g.push(x,y,0,s);g.ln([(0,0),(0,-330)],'#aab4c4',22,5);g.ell(0,-420,118,118,'#e01e2e',7,soft=False);g.ell(0,-420,88,88,'#ffffff',0,soft=False);g.tx(n,0,-380,112,'#1a1a28',F3);g.pop()
def dial(g,x,y,s,v,t,lim=40):
    """đồng hồ tốc độ"""
    g.push(x,y,0,s);g.ell(0,0,190,190,'#262b3c',9);A=lambda q:pi*.8+q/100*pi*1.4
    for a,b,c in((0,lim,'#2ac46a'),(lim,100,'#ff3b45')):g.c.new_path();g.c.arc(0,0,158,A(a),A(b));g.col(c);g.c.set_line_width(20);g.c.stroke()
    for i in range(0,101,20):g.tx(str(i),cos(A(i))*112,sin(A(i))*112+13,36,'#fff')
    a=A(v+sin(t*40)*(1.5 if v>lim else .3));g.ln([(-cos(a)*24,-sin(a)*24),(cos(a)*138,sin(a)*138)],'#ffb52e',13,3);g.ell(0,0,24,24,'#fff',4);g.tx(f'{int(v)}',0,112,72,'#ff5a60' if v>lim else '#4af08a',F3);g.tx('km/h',0,146,28,'#fff');g.pop()
def page(g,t,c='#fff3d4'):
    """nền trang sách"""
    g.lin(0,0,0,H,(0,'#8a4ad0'),(1,'#4a2a8a'));g.c.paint();g.box(30,190,1020,1660,40,'#e8d4a0',8);g.box(52,206,976,1620,30,c,4)
    for i in range(6):star(g,(110+i*175),[262,250,270][i%3]+8*sin(t*2+i),17,['#ffb52e','#ff7fae','#6ac4f4'][i%3],3,t+i)
def dep(g,x,y,s,r,t,face=True):
    g.push(x,y,r,s);g.box(-110,-20,230,56,26,'#f3e3b0',6);g.blob([(-20,-14),(30,-80),(90,-66),(108,-10)],'#e8cf86',6)
    if face:[eye(g,-60+i*48,-40,24,(.7,0),0,0,'shock') for i in(0,1)]
    g.pop()
def draw(g,n,t,d,T,o):
    te,ke,ru,co,nu=(o(k) for k in('teo','ke','rua','co','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#7a3ac0','#9a5ae0');title(g,'RÙA ĐUA VỚI',t,'#fff',290,124,15);title(g,'TÈO PHÓNG NHANH!',max(0,t-.35),'#ffd83a',425,104,15)
        g.ell(540,1440,620,150,'#5ab04a',7);book(g,540,720,.62,ke,'n',(sin(t*2)*.5,.4),bl,sin(t*3)*.04,la=(-260,-10+sin(t*8)*30),ra=(270,0))
        cuxe(g,300,0,T*4,'smile',s=.86,y=1360,bl=bl);tho(g,820,0,T*20,'sly',s=.86,y=1420,t=t,fl=.25,lk=(-.7,-.1),tilt=-.04)
    elif n=='cast':
        page(g,t);g.glow(540,900,480,'#ffe08a',.8);cu(g,540,1420,1.75,0,'smile',(.1,0),bl,rh=(160,40))
        if t>d*.22:tag(g,'100 TUỔI',300,520,'#8a4ad0',t-d*.22,72)
        if t>d*.6:tag(g,'0 LẦN QUÁ TỐC ĐỘ',540,360,'#1b9a5a',t-d*.6,70)
    elif n=='laugh':
        LD.draw(g,300,t);teo(g,430,1500,1.6,te,t,mood='smile' if te<.1 else 'sly',lk=(.6,.2),lh=(-110,40),rh=(120,-60+sin(t*10)*20),bl=bl)
        g.push(850,1010,0,1.5);g.ell(0,10,118,34,'#e8f4ff',5);g.blob([(-116,14),(-80,90),(0,110),(80,90),(116,14)],'#4a90e0',6);g.ell(0,8,100,24,'#f0c878',4);[g.ln([(-60+i*28,6),(-40+i*28,-8),(-24+i*28,8)],'#fff6e0',9,2) for i in range(4)];[g.ell(-40+i*40,-2,16,8,'#b05a4a',3) for i in range(3)]
        for i in range(3):q=(t*.6+i/3)%1;g.ell(-40+i*40+sin(q*6)*12,-30-q*140,22*(1-q*.4),22*(1-q*.4),'#fff',0,soft=False,al=.5*(1-q))
        g.pop();title(g,'ĂN PHỞ XONG VẪN THẮNG?',t,'#ffd83a',330,80,14)
    elif n=='goal':
        LD.draw(g,300,t);cu(g,330,1500,1.55,ru,'smile' if ru<.1 else 'n',(.6,0),bl,rh=(150,40),lh=(-150,-60+sin(t*7)*20));teo(g,810,1500,1.25,0,t,mood='sly',lk=(-.7,-.1),bl=bl)
        k=back((t-.3)/.3) if t>.3 else 0;bubble(g,620,480,680,230,k,(-190,190));g.tx('TỚI CHỢ AN TOÀN TRƯỚC',0,-14,50,'#1b7a4a');g.tx('= THẮNG',0,72,84,'#e8263c');g.pop()
    elif n=='start':
        LD.draw(g,300,t);[g.box(480+i*0+(j%2)*44,1250+j*30,44,30,2,'#fff' ,0) for i in(0,) for j in range(8)]
        cuxe(g,650,0,0,'smile',s=.8,y=1310,bl=bl);tho(g,300,0,0,'angry',s=.95,y=1430,t=t,lk=(.9,0),tilt=-.03*abs(sin(t*20)));smoke(g,40,1400,t,6)
        book(g,890,680,.56,ke,'n',(-.6,.3),bl,la=(-240,60),ra=(230,-190-sin(t*12)*20));g.push(890+.56*230,680-.56*200,sin(t*12)*.2-.7);g.ln([(0,0),(0,-150)],'#8a5a2a',10,2);[g.box((i%3)*36,-150+(i//3)*32,36,32,0,'#111' if i%2 else '#fff',2) for i in range(9)];g.pop()
        a=min(3,int(t/(d*.22)));title(g,('BA!','HAI!','MỘT!','XUẤT PHÁT!')[a],t-a*d*.22,'#ffd83a' if a<3 else '#4af08a',380,190 if a<3 else 140,18)
    elif n in('zoom','slip'):
        if n=='zoom':
            LD.draw(g,300+t*1500,t);dash(g,t,20);sx=900-t*1500
            sign40(g,(1500-t*1500)%2600-300,1240,1.0);smoke(g,190,1290,t,8);tho(g,430+sin(t*3)*30,te,T*26,'shock' if te>.1 else 'sly',s=1.05,y=1330+sin(t*26)*4,t=t,fl=1.0,tilt=-.07)
            dial(g,820,500,.95,40+30*ease(t/(d*.6)),t);title(g,'LỐ RỒI!',max(0,t-d*.55),'#ff4a55',340,110,15,w=430) if False else None
            if t>d*.5:tag(g,'BIỂN 40 MÀ CHẠY 70!',540,240,'#e8263c',t-d*.5,64)
        else:
            LD.draw(g,900+t*620,t);dash(g,t,8)
            def r():
                rider(g,0,'nu',col='#4aa89a',mood='shock',lk=(.8,0))();dep(g,-250,-300,.62,-.08+sin(t*12)*.05,t);dep(g,-262,-362,.62,.04+sin(t*12+1)*.05,t)
            bike(g,560,1360+sin(t*20)*3,1.2,T*18,'#36a86a',rider=r);smoke(g,230,1330,t,6)
            k=back((t-.2)/.3) if t>.2 else 0;bubble(g,330,560,460,170,k,(-60,200));g.tx('THEO XE THỎ KIA!',0,20,48,'#e8263c',maxw=420);g.pop();title(g,'DÉP RỚT RỒI!',t,'#ffd83a',330,120,15)
    elif n=='slow':
        LD.draw(g,300+t*260,t);sign40(g,1010-t*160,1240,1.05);cuxe(g,430,ru,T*7,'smile' if ru<.1 else 'n',s=1.15,y=1390,bl=bl)
        [note(g,640+i*110,680-((t*60+i*50)%180),1.1) for i in range(3)];dial(g,260,480,.72,40,t);tag(g,'ĐÚNG 40!',700,400,'#1b9a5a',t-.4 if t>.4 else 0,80)
    elif n=='math':
        page(g,t);g.tx('QUÃNG ĐƯỜNG 5 KM',540,390,76,'#5a2a8a')
        for i,(s_,m,c,w,a) in enumerate((('60 km/h','5 phút','#e8453c',400,.18),('40 km/h','7 phút rưỡi','#1b9a5a',600,.45))):
            y=520+i*190
            if t>d*a:q=ease((t-d*a)/.5);g.tx(s_,130,y,58,c,al='l');g.box(130,y+22,820,76,30,'#ead9b0',4);g.box(130,y+22,max(70,w*q*1.3),76,30,c,5);g.tx(m,170,y+78,50,'#fff',al='l')
        cu(g,310,1490,.8,ru,'n',(.6,-.4),bl,rh=(150,-70+sin(t*7)*24),cane=0);tag(g,'CHỈ SỚM HƠN 2 PHÚT RƯỠI',540,890,'#8a4ad0',t-d*.62,62) if t>d*.62 else None;teo(g,790,1490,.74,0,t,mood='shock' if t>d*.6 else 'n',lk=(-.4,-.7),lh=(-90,40),rh=(100,40),bl=bl)
    elif n=='caught':
        LD.draw(g,1700,t);z=back(t/.35);g.shadow(820,1246,130,20);lamp(g,820,590,.8,'d',co,mood='angry',lk=(-.8,.5),pole=330,la=(-300,120+sin(t*10)*16),ra=(180,300),bl=bl,t=t)
        x=120+back(t/.45)*190;tho(g,x,0,0,'shock',s=1.0,y=1390,t=t,tilt=.08*(1-ease(t/.6)),lk=(.7,-.6),sweat=t);smoke(g,60,1370,t,7) if t<.9 else None
        title(g,'DỪNG LẠI!',t,'#ff4a55',300,130,16,w=560)
    elif n=='ask':
        LD.draw(g,1700,t);teo(g,540,1660,2.0,te,t,mood='sad' if te<.1 else 'n',lk=(.4,-.6),lh=(-110,-50),rh=(110,-50),sweat=t,bl=bl);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',300,104,15)
    elif n in('f1','f2','car','acc'):
        rays(g,t,*{'f1':('#1b6a9a','#2a84ba'),'f2':('#a81a3a','#c83450'),'car':('#c8561a','#e07030'),'acc':('#4a1a5a','#6a2a7a')}[n])
        a={'f1':('XE MÁY QUÁ TỐC ĐỘ','chạy quá từ 10 đến 20 km/h','800K–1 CỦ','NGHỊ ĐỊNH 168/2024'),'f2':('XE MÁY QUÁ TỐC ĐỘ','chạy quá trên 20 km/h','6–8 CỦ','TRỪ 4 ĐIỂM BẰNG LÁI'),'car':('Ô TÔ QUÁ TỐC ĐỘ','chạy quá trên 35 km/h','12–14 CỦ','TRỪ 6 ĐIỂM BẰNG LÁI'),'acc':('XE MÁY GÂY TAI NẠN','vì chạy quá tốc độ','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.68,{'f1':'#0e3a5a','f2':'#5a0a1e','car':'#8a3208','acc':'#2a0a3a'}[n],560)
        lamp(g,270,1090,.6,'d',co,mood='angry' if n!='f1' else 'n',lk=(.6,-.4),ra=(230,60+sin(t*9)*30),pole=500,bl=bl,t=t)
        if n=='car':
            from sc_nguoc import bigcar
            bigcar(g,760,1420,.78,'#5a8ae0',t*8)
        else:teo(g,790,1450,.8,0,t,mood={'f1':'n','f2':'shock','acc':'sad'}[n],lk=(-.3,-.8),lh=(-122,-170) if n=='f2' else(-90,40),rh=(122,-170) if n=='f2' else(90,40),sweat=t,bl=bl)
    elif n in('pass','bye'):
        LD.draw(g,1700,t);g.shadow(880,1246,100,18);lamp(g,880,690,.62,'d',0,mood='n',lk=(-.8,.5),pole=290,t=t,bl=bl);teo(g,650,1270,.86,0,t,mood='sad' if n=='pass' else 'shock',lk=(-.8,.2),bl=bl)
        if n=='pass':cuxe(g,-120+(t/d)*560,0,T*5,'smile',s=1.12,y=1480,bl=bl);title(g,'THONG THẢ…',t,'#ffd83a',330,120,15)
        else:cuxe(g,440+(t/d)*160,ru,T*5,'smile' if ru<.1 else 'n',s=1.3,y=1500,lk=(-.1,-.2),wave=(250,-255+sin(t*12)*26));tag(g,'CỤ ĐI TRƯỚC NHA!',540,330,'#1b9a5a',t,76)
    elif n=='chase':
        LD.draw(g,2300+t*300,t);cuxe(g,770,0,T*6,'smile',s=.9,y=1330,lk=(-.4,0),bl=bl);tho(g,300,te,T*6,'n' if te else 'shock',s=1.05,y=1450,t=t,lk=(.8,-.1),bl=bl)
        for i in range(3):g.tx('?',250+i*110,560-20*sin(t*5+i),90,'#fff',F1,9)
    elif n=='brake':
        page(g,t);g.tx('QUÃNG ĐƯỜNG PHANH',540,390,76,'#5a2a8a')
        for i,(s_,w,c,a,l) in enumerate((('chạy 30 km/h',190,'#1b9a5a',.1,'1'),('chạy 60 km/h',760,'#e8263c',.42,'gấp 4 lần!'))):
            y=520+i*300
            if t>d*a:
                q=ease((t-d*a)/(.4+i*.7));g.box(130,y+20,840,170,20,'#6b7080',5);g.tx(s_,130,y,54,c,al='l');g.box(150,y+92,max(30,w*q),44,8,c,4);g.push(150+w*q,y+176,0,.22);bike(g,0,0,1,0,'#e8453c',rider=rider(g,0,'teo',mood='shock'));g.pop()
                if q>.95 and i:tag(g,l,560,y+240,'#e8263c',t-d*a-1.1 if t>d*a+1.1 else 0,64)
        cu(g,300,1510,.8,ru,'n',(.6,-.4),bl,rh=(170,-120+sin(t*7)*20));tag(g,'NHANH GẤP 2 → PHANH DÀI GẤP 4',540,1340,'#8a4ad0',t-d*.6,50) if t>d*2 else None
    elif n=='shell':
        g.lin(0,0,0,H,(0,'#ffb070'),(1,'#ffe8c0'));g.c.paint();g.glow(540,760,640,'#ffffff',.6);g.ell(540,1560,760,220,'#7ac05a',6)
        cu(g,330,1500,1.6,ru,'n',(.5,.05),bl,rh=(150,40),lh=(-60,-10));teo(g,800,1500,1.35,0,t,mood='sad',lk=(-.4,.5),lh=(-40,-10),rh=(100,50),bl=bl)
        if t>.2 and t<d*.5:tag(g,'MAI RÙA CỨNG',330,460,'#8a5a2a',t-.2,62)
        if t>=d*.55:tag(g,'CHÁU: ÁO MỎNG',700,460,'#2f7ac8',t-d*.55,62)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#1a1a4a'),(1,'#7a3a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*800,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.glow(540,900,620,'#ffc070',.5);g.box(130,640,820,640,30,'#8a5a4a',8);g.box(170,680,740,560,16,'#ffdf9a',4);g.poly([(80,660),(540,420),(1000,660)],'#b0443a',8)
        # mâm cơm, một ghế trống
        person(g,300,1190,.8,0,who='nu',helmet=False,mood='smile' if t<d*.5 else 'sad',lk=(.4,.2),bl=bl);person(g,770,1190,.62,0,shirt='#ffb52e',helmet=False,mood='smile' if t<d*.5 else 'sad',lk=(-.5,.1),bl=bl)
        g.box(330,1090,420,34,14,'#a86a3a',6);[g.box(x,1120,24,110,6,'#8a5230',4) for x in(360,696)];[g.ell(x,1082,34,14,c,4) for x,c in((410,'#fff'),(540,'#8ad05a'),(670,'#fff'))]
        [g.ln([(540+i*20,1060-(t*30+i*20)%60),(546+i*20,1030-(t*30+i*20)%60)],'#ffffff',5) for i in(-1,0,1)]
        g.box(490,830,100,20,6,'#6a4a3a',4) if False else None;k=1 if t<d*.48 else 1-ease((t-d*.48)/.6)
        g.c.push_group();person(g,540,1080,.74,0,helmet=False,mood='smile',bl=bl);g.c.pop_group_to_source();g.c.paint_with_alpha(.12+.88*k)
        g.box(330,1090,420,34,14,'#a86a3a',6);[g.ell(x,1082,34,14,c,4) for x,c in((410,'#fff'),(540,'#8ad05a'),(670,'#fff'))]
        title(g,'SỚM VÀI PHÚT',t,'#fff',290,84,13) if t<d*.42 else title(g,'THIẾU MỘT NGƯỜI…',t-d*.42,'#ffd83a',290,96,14)
    elif n=='sorry':
        LD.draw(g,3000+t*240,t);tho(g,440,te,T*6,'n' if te else 'smile',s=1.2,y=1400,t=t,bl=bl);sign40(g,1020-t*150,1240,1.0);dial(g,270,470,.72,70-30*ease(t/1.2),t);heart(g,700,560-((t*.5)%1)*100,1.7,hx('#ff5a7a',1-((t*.5)%1)*.8),0)
    elif n=='finish':
        LD.draw(g,3600,t)
        for x in(330,930):g.ln([(x,1250),(x,560)],'#e8453c',30,5)
        g.box(290,470,680,150,20,'#e8453c',7);g.tx('CHỢ LÀNG – ĐÍCH',630,570,74,'#fff',maxw=620);book(g,150,860,.4,ke,'smile' if ke<.1 else 'n',(.7,.3),bl,ra=(260,-120+sin(t*10)*40));q=ease(t/(d*.6));cuxe(g,60+q*560,0,t*6,'smile',s=1.05,y=1400,bl=bl);r=random.Random(3)
        for i in range(44):q=(t*.4+r.random())%1;g.push(r.random()*W,-40+q*1400,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
        title(g,'VỀ NHẤT!!!',max(0,t-d*.35),'#ffd83a',330,150,17) if t>d*.35 else None
    elif n in('secret','easy'):
        LD.draw(g,3600,t)
        if n=='secret':teo(g,370,1560,1.6,te,t,mood='n',lk=(.8,-.1),lh=(-100,40),rh=(60,-60),bl=bl);cu(g,840,1520,1.2,0,'smile',(-.7,.1),bl,rh=(140,40));title(g,'BÍ QUYẾT SỐNG THỌ?',t,'#ffd83a',320,92,15)
        else:sign40(g,830,1480,1.85);cu(g,370,1560,1.75,ru,'smile' if ru<.1 else 'n',(.3,0),bl,lh=(-150,40),rh=(190,-120+sin(t*8)*16),cane=0);title(g,'40 THÌ CHẠY 40!',t,'#4af08a',320,112,15)
    elif n in('cup','three'):
        g.lin(0,0,0,H,(0,'#3a1a7a'),(1,'#c05ab0'));g.c.paint()
        for i in range(5):g.push(100+i*220,-20,sin(t*1.2+i)*.22);g.poly([(-16,0),(16,0),(130,1300),(-130,1300)],hx('#fff6c0',.14),0,soft=False);g.pop()
        g.c.rectangle(0,1330,W,H);g.col('#e8506a');g.c.fill()
        bx=770;g.box(bx-160,1130,320,230,12,'#ffd83a',8);g.tx('1',bx,1300,150,'#c8561a',F3)
        def cupg(x,y,s):g.push(x,y,0,s);[g.ln([(sx*60,-120),(sx*130,-100),(sx*50,-40)],'#ffcf2e',18,4) for sx in(-1,1)];g.blob([(-76,-150),(76,-150),(56,-40),(0,-6),(-56,-40)],'#ffcf2e',7);g.box(-16,-10,32,40,4,'#e8a91e',4);g.box(-60,26,120,30,8,'#a86a3a',5);star(g,0,-90,28,'#fff',3);g.pop()
        cupg(bx,1070,1.0);[star(g,bx+cos(i*1.05+t)*190,1000+sin(i*1.05+t)*150,16,rot=t*2) for i in range(6)]
        if n=='cup':person(g,bx-20,820,.01,0) if False else None;person(g,960,1600,1.15,nu,who='nu',helmet=False,mood='smile' if nu<.1 else 'n',lk=(-.7,0),lh=(-130,-90+sin(t*8)*16),bl=bl);cu(g,170,1540,1.1,0,'smile',(.8,-.2),bl,walk=t*2);title(g,'CÚP VÀNG!',t,'#ffd83a',330,150,16)
        else:
            q=t/d;a=min(2,int(q*3.4));cu(g,200+q*200,1560,1.2,0,'smile',(.8,-.1),bl,walk=t*3);person(g,980,1600,1.0,0,who='nu',helmet=False,mood='n',lid=.5,lk=(-.6,.2),bl=bl);teo(g,860,1680,.9,0,t,mood='n',lid=.55,lk=(-.6,0))
            title(g,f'NGÀY THỨ {a+1}…',t-a*d/3.4,'#ffd83a',330,130,16);[g.tx('z',900+i*36,1060-((t*50+i*50)%150),50+i*8,'#fff',ol=5) for i in range(3)]
    elif n=='cta':
        rays(g,t,'#7a3ac0','#9a5ae0');title(g,'CHẬM MỘT CHÚT',t,'#fff',285,108,14);title(g,'VỀ ĐỦ CẢ NHÀ!',max(0,t-.6),'#ffd83a',425,118,15)
        book(g,300,910,.86,ke,'smile' if ke<.1 else 'n',(.2,0),bl,sin(t*4)*.03,ra=(250,0+sin(t*8)*30));cu(g,760,1420,1.25,0,'smile',(0,0),bl,rh=(150,40),lh=(-150,-150+sin(t*9)*30))
        if t>2.0:tag(g,'GỬI NGƯỜI HAY PHÓNG NHƯ THỎ',540,570,'#e0522a',t-2.0,50)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    harp=lambda:np.concatenate([s.ding(f,.09) for f in(784,988,1175,1568,1976)]+[s.ding(2349,.7)])
    A('hook',.02,harp(),.3);A('cast',d('cast')*.22,s.pop(),.3);A('cast',d('cast')*.6,s.ding(1318),.22);A('laugh',.05,s.boing(),.2);A('goal',.3,s.pop(),.25)
    [A('start',d('start')*.22*i,s.beep(900 if i<3 else 1500,.14 if i<3 else .4),.2) for i in range(4)];A('start',0,s.motor(d('start'),60,150),.25)
    A('zoom',0,s.motor(d('zoom'),130,240),.32);A('zoom',.2,s.whoosh(.7,300,2600),.4);A('zoom',d('zoom')*.5,s.buzz(),.2);A('slip',0,s.motor(d('slip'),90,110),.2);A('slip',.05,s.boing(),.3);A('slow',0,s.motor(d('slow'),60,64),.16);A('slow',.4,s.ding(1568),.2)
    A('math',d('math')*.18,s.pop(),.25);A('math',d('math')*.45,s.pop(),.25);A('math',d('math')*.68,s.down(),.22);A('caught',0,s.bp(s.R.normal(size=int(.5*s.sr)),1800,3200)*np.exp(-s.T(.5)*5),.35);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2','car','acc'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.68,s.pop(),.25)
    A('pass',0,s.motor(d('pass'),60,66),.16);A('bye',0,s.motor(d('bye'),60,80),.14);A('bye',.1,s.horn(.25),.12);A('chase',.05,s.pop(),.2);A('brake',d('brake')*.1,s.pop(),.25);A('brake',d('brake')*.42,s.whoosh(1.0,1200,3000),.3)
    [A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(6)];A('shell',.2,s.ding(700,1),.12);A('sorry',0,s.motor(d('sorry'),100,60),.14);A('finish',d('finish')*.35,s.up(),.3);A('secret',.05,s.pop(),.2);A('easy',.03,s.ding(1568),.22);A('cup',.03,s.up(),.28)
    [A('three',d('three')/3.4*i,s.thud(),.3) for i in range(3)];[A('three',.2+k*.5,s.beep(2400,.02),.2) for k in range(7)];A('cta',.02,harp(),.28);A('cta',2.0,s.pop(),.3)
