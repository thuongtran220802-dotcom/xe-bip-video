from lib import *
from sc_den import title,dash,smoke,tag
from sc_dt import panel
VOICES={'be':(1,1.05,4),'ct':(9,1.1,0),'go':(1,1.0,-1),'gn':(2,1.15,0)}
HEAD='BÉ BON TUYỂN VỆ SĨ'
FINE_TAGS=('f1','f2')
SOFT=('brake','safe','heart','hug')
DS=Street(False,91)
SB='#3a8ae8';DU='#9ab83a'
def arm(g,a,p,b,c,w=30,hc='#ffffff'):limb(g,a,p,b,c,w);g.ell(p[0],p[1],w*.85,w*.85,hc,5)
def capp(g,x,y,s,t,sh=1):
    """mũ chong chóng + kính đen, toạ độ tâm đầu"""
    g.push(x,y,0,s);g.blob([(-108,-40),(-98,-100),(-44,-142),(44,-142),(98,-100),(108,-40),(0,-62)],'#e8453c',6);g.blob([(-36,-143),(36,-143),(46,-56),(-46,-56)],'#ffd83a',0);g.ln([(0,-142),(0,-176)],'#4a4a5a',8);w=cos(t*16)
    g.ell(-44*w,-180,46*abs(w)+4,13,'#5ad0ff',4);g.ell(44*w,-180,46*abs(w)+4,13,'#ff7ad0',4);g.ell(0,-180,10,10,'#ffd83a',3)
    if sh:[g.box(sx*46-38+4,-36,76,54,20,'#1a1626',5) for sx in(-1,1)];g.ln([(-8,-22),(16,-22)],'#1a1626',10);[g.ln([(a,-26),(a+20,-2)],'#8a86c0',7) for a in(-64,28)]
    g.pop()
def bon(g,x,y,s,o=0,mood='smile',lk=(.01,0),t=0,sh=1,bl=0,**k):
    """bé Bon đứng; gốc mặt đất"""
    person(g,x,y,s,o,shirt='#ffb52e',helmet=False,mood=mood,lk=lk,bl=bl,**k);capp(g,x,y-376*s,s,t,sh)
def teddy(g,x,y,s,o=0,bl=0):
    g.push(x,y,0,s);c='#b8783a';[g.ell(sx*66,-196,34,34,c,5) or g.ell(sx*66,-196,18,18,'#e8b88a',0) for sx in(-1,1)];[g.ell(sx*62,-8,36,30,c,5) for sx in(-1,1)];g.ell(0,-52,74,70,c,5);g.ell(0,-46,44,44,'#e8b88a',0);[g.ell(sx*78,-70,24,38,c,5) for sx in(-1,1)];g.ell(0,-144,86,74,c,5);g.ell(0,-120,38,28,'#f0cda0',4);g.ell(0,-134,13,9,'#3a1a14',0);[eye(g,sx*36,-158,16,(0,0),bl) for sx in(-1,1)];g.ln([(-12,-112),(0,-106),(12,-112)],'#3a1a14',5);g.pop()
def gn(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,la=None,ra=None,t=0,rot=0,kid=None,bear=0,legs=1,medal=0,straps=1):
    """Ghế Nhí. gốc mặt đất, cao ~760, rộng ~460. kid=dict(o,mood,lk,sh,hug) ngồi trong ghế"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):limb(g,(sx*90,-70),(sx*96,-14),0,'#2a4a8a',34);g.blob([(sx*96-44,4),(sx*96-36,-34),(sx*96+30,-36),(sx*96+62,4)],'#ffd83a',5)
    la=la or(-280,-250);ra=ra or(280,-250);arm(g,(-170,-330),la,22,'#2a6ac0',34);arm(g,(170,-330),ra,-22,'#2a6ac0',34)
    g.blob([(-190,-90),(-210,-380),(-180,-470),(180,-470),(210,-380),(190,-90),(0,-60)],SB,9)
    g.blob([(-130,-150),(-146,-380),(-110,-450),(110,-450),(146,-380),(130,-150)],'#ffe9c8',5)
    g.blob([(-236,-90),(-230,-180),(-150,-190),(0,-160),(150,-190),(230,-180),(236,-90),(190,-50),(-190,-50)],li(SB,.12),8)
    g.blob([(-196,-480),(-226,-640),(-170,-760),(0,-800),(170,-760),(226,-640),(196,-480),(0,-456)],SB,9);g.blob([(-140,-510),(-164,-640),(-120,-724),(0,-750),(120,-724),(164,-640),(140,-510),(0,-492)],'#ffe9c8',5)
    for sx in(-1,1):eye(g,sx*56,-640,37,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.glow(sx*104,-588,30,'#ff6a7a',.6);k={'angry':.4,'sad':-.4}.get(mood,0);g.ln([(sx*56-26,-696+sx*k*26),(sx*56+26,-696-sx*k*26)],'#2a4a8a',11)
    mouth(g,0,-556,66,o,mood)
    if bear:teddy(g,0,-130,1.15)
    if kid is not None:
        for sx in(-1,1):limb(g,(sx*44,-150),(sx*64,-60),sx*-10,'#3a4a80',44);shoe(g,sx*64-6,-50)
        g.blob([(-64,-300),(0,-316),(64,-300),(70,-180),(0,-140),(-70,-180)],'#ffb52e',5)
        head(g,0,-352,.72,kid.get('o',0),kid.get('lk',(.01,0)),kid.get('mood','smile'),kid.get('bl',0),helmet=False);capp(g,0,-352,.72,t,kid.get('sh',0))
        if kid.get('hug'):teddy(g,0,-140,.62);[limb(g,(sx*62,-270),(sx*26,-186),sx*26,li('#ffb52e',.1),26) or hand(g,sx*26,-186,17) for sx in(-1,1)]
    if straps:
        u=-120 if (bear or kid) else -150
        if not(kid and kid.get('hug')):
            for sx in(-1,1):g.ln([(sx*58,-430 if not(kid or bear) else -290),(sx*36,-240),(0,u)],'#2b2c3a',19,3)
            g.ln([(-120,-130),(0,u),(120,-130)],'#2b2c3a',19,3);g.box(-30,u-28,60,56,14,'#e8263c',5);g.ell(0,u,11,11,'#ffd0d0',0)
        else:g.ln([(-120,-120),(0,-104),(120,-120)],'#2b2c3a',19,3);[g.ln([(sx*52,-292),(sx*48,-215)],'#2b2c3a',17,3) for sx in(-1,1)];g.box(-28,-128,56,48,14,'#e8263c',5)
    if medal:star(g,150,-400,52,'#ffd83a',5);g.tx('1',150,-382,52,'#b8242a')
    g.pop()
def cta_(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,rot=0,t=0,tears=0,num=0,legs=1):
    """Cánh Tay cơ bắp. gốc mặt đất, cao ~650"""
    g.push(x,y,rot,s);b=sin(t*6)*8
    if legs:
        for sx in(-1,1):limb(g,(sx*60-20,-120),(sx*66-20,-16),0,SK,30);shoe(g,sx*66-24,-6)
    g.ln([(-160,-190),(120,-180)],SK,150,6);g.ln([(124,-190),(96,-440)],SK,112,6);g.ell(-10,-270-b*.5,150,128+b,SK,6);g.ln([(-90,-200),(110,-190)],SK,120)
    g.blob([(-250,-290),(-130,-300),(-110,-190),(-130,-96),(-250,-100),(-276,-190)],'#2f9be8',7);g.ln([(-130,-290),(-112,-190),(-132,-104)],'#ffffff',12)
    g.ell(92,-512,92,80,SK,6);[g.ln([(40+i*34,-574),(36+i*34,-520)],dk(SK,.3),6) for i in(0,1,2,3)];g.ln([(30,-486),(110,-474)],dk(SK,.3),30,3);g.ln([(30,-486),(110,-474)],SK,26)
    g.ln([(48,-400),(160,-408)],'#e8263c',34,5)
    for sx in(-1,1):eye(g,sx*52-14,-280,36,lk,bl,0,mood);k={'angry':.4,'sad':-.4,'sly':.2}.get(mood,0);g.ln([(sx*52-40,-334+sx*k*26),(sx*52+12,-334-sx*k*26)],'#3a2018',12)
    mouth(g,-14,-204,70,o,mood)
    if tears:
        for i in range(4):q=(t*1.3+i*.25)%1;[g.ell(-14+sx*(70+q*46),-250+q*q*240-q*40,13,20,'#6fc8ff',3) for sx in(-1,1)]
    g.pop()
def goi(g,x,y,s,o=0,mood='n',lk=(0,0),lid=0,bl=0,rot=0,t=0,sq=0,legs=1):
    """Gối Ôm. gốc = giữa"""
    g.push(x,y,rot,s*(1+sq*.2),s*(1-sq*.15))
    if legs:[limb(g,(sx*70,120),(sx*76,236),0,'#c89ae8',26) or g.ell(sx*80,246,36,20,'#8a5ae0',5) for sx in(-1,1)]
    [limb(g,(sx*190,10),(sx*256,70+sin(t*3+sx)*14),sx*-10,'#c89ae8',26) for sx in(-1,1)]
    g.blob([(-240,-180),(-120,-150),(0,-164),(120,-150),(240,-180),(210,0),(240,180),(120,150),(0,164),(-120,150),(-240,180),(-210,0)],'#e0b8ff',8)
    for i in range(7):star(g,[-160,150,-120,130,0,-170,170][i],[-90,-100,100,100,-112,20,20][i],17,'#ffffff',0,i)
    for sx in(-1,1):eye(g,sx*62,-26,36,lk,1 if bl or lid>=1 else 0,0,mood);g.glow(sx*112,26,34,'#ff6aa0',.7)
    if 0<lid<1:
        for sx in(-1,1):g.blob([(sx*62-40,-30-8),(sx*62-34,-68),(sx*62,-78),(sx*62+34,-68),(sx*62+40,-38)],'#d0a0f4',4)
    mouth(g,0,58,62,o,mood);g.pop()
def duri(g,x,y,s,rot=0,mood='n',lk=(0,0),belt=0):
    """quả sầu riêng, gốc = giữa"""
    g.push(x,y,rot,s);g.ln([(0,-130),(16,-196)],'#8a5a2a',26,5);p=[]
    for i in range(44):a=i*pi/22;r=1 if i%2 else .84;p.append((cos(a)*132*r,sin(a)*152*r))
    g.poly(p,DU,6)
    for i in range(26):
        a=i*2.4;q=sqrt_(i/26)*96;X=cos(a)*q;Y=sin(a)*q*1.1
        if abs(Y+10)>46 or abs(X)>84:g.poly([(X-13,Y+9),(X,Y-15),(X+13,Y+9)],dk(DU,.1),3)
    for sx in(-1,1):eye(g,sx*36,-22,27,lk,0,0,mood)
    mouth(g,0,32,46,0,mood)
    if belt:g.ln([(-60,-140),(138,40)],'#2b2c3a',26,4);g.ln([(-130,104),(130,104)],'#2b2c3a',28,4);g.box(96,70,50,54,10,'#e8263c',4)
    g.pop()
def sqrt_(v):return v**.5
def stage(g,t,c=('#3a1a7a','#7a3ab0')):
    g.lin(0,0,0,H,(0,c[0]),(1,c[1]));g.c.paint()
    for i in range(12):x=i*98-20;g.box(x,-40,84,1290,30,'#c8304a' if i%2 else '#a8203a',5)
    g.c.rectangle(0,1230,W,H);g.lin(0,1230,0,H,(0,'#e8b060'),(1,'#8a5a2a'));g.c.fill();[g.ln([(540+(i-4)*150,1230),(540+(i-4)*260,H)],'#b8803a',5) for i in range(9)]
    for i in range(10):g.glow(50+i*109,215,60,'#ffe68a',.5+.4*sin(t*7+i*2));g.ell(50+i*109,215,15,15,'#fff3b0',0)
def spotl(g,x):g.c.new_path();g.c.move_to(x-70,0);g.c.line_to(x+70,0);g.c.line_to(x+360,1400);g.c.line_to(x-360,1400);g.c.close_path();g.lin(0,0,0,1400,(0,hx('#fff3b0',.5)),(1,hx('#fff3b0',.12)));g.c.fill();g.ell(x,1400,350,46,'#fff3b0',0,soft=False,al=.35)
def num(g,x,y,n,t):g.push(x,y,sin(t*3)*.06,back(t/.3));g.ell(0,0,92,92,'#ffffff',9);g.tx('SỐ',0,-30,34,'#3a2a50');g.tx(str(n),0,70,92,'#e8263c',F3);g.pop()
def milk(g,x,y,s,r=0):g.push(x,y,r,s);g.poly([(-44,-150),(0,-186),(44,-150)],'#5ab8f0',5);g.box(-46,-152,92,152,6,'#ffffff',5);g.box(-46,-96,92,54,0,'#5ab8f0',0);g.tx('SỮA',0,-55,40,'#fff');g.pop()
def cut(g,t,shake=0,v=0):
    """trong ô tô nhìn ngang, đầu xe bên phải. mặt ghế y=1180"""
    DS.draw(g,v,t);x=shake
    g.blob([(-260+x,1420),(-260+x,560),(-60+x,470),(660+x,470),(800+x,560),(960+x,930),(1180+x,980),(1180+x,1420)],'#e8453c',10)
    g.blob([(-240+x,1340),(-240+x,620),(-40+x,540),(640+x,540),(744+x,610),(880+x,960),(900+x,1340)],'#3a3650',7)
    g.c.save();g.poly([(-240+x,900),(-240+x,620),(300+x,600),(300+x,900)],'#a8e0f8',7);g.poly([(340+x,900),(340+x,600),(640+x,600),(700+x,640),(790+x,900)],'#a8e0f8',7);g.c.restore()
    g.blob([(770+x,930),(900+x,950),(920+x,1330),(820+x,1330),(740+x,1060)],'#55506e',7);g.box(-240+x,1300,1160,60,10,'#2a2740',6)
    g.blob([(60+x,1300),(30+x,820),(70+x,740),(170+x,750),(210+x,830),(230+x,1130),(430+x,1140),(500+x,1180),(500+x,1290),(460+x,1310)],'#c8946a',8)
    [wheel(g,a+x,1400,92,t*(8 if v else 0)) for a in(-80,1010)]
def inside(g,t,te=0,mood='n',lk=(0,0),belt=0,du=1,dbelt=1,kid=None,gk=None,bl=0,rh=(70,30),sh=1,tm=None,gno=0,gnm='n'):
    """nhìn từ kính trước vào: người lái bên phải khung hình"""
    g.lin(0,0,0,H,(0,'#8ad8f6'),(1,'#d8f4ff'));g.c.paint();g.box(-60,440,1200,1500,90,'#4a4560',10);g.box(150,520,780,330,60,'#a8e0f8',7);[cloud(g,(i*330+t*60)%900+130,640+i*50,.7) for i in range(2)]
    g.box(40,900,1000,560,60,'#8a6a5a',8)
    gn(g,540,1290,.86,gno,gnm,(0,.1),bl,la=(-240,-200),ra=(240,-200),t=t,kid=kid or dict(hug=1,sh=sh,bl=bl),legs=0)
    for x in(190,890):g.box(x-176,960,352,760,60,'#c8946a',9);g.box(x-96,850,192,136,40,'#b8845a',8)
    if du:duri(g,190,1150,.98,0,'smile',(.4,-.2),dbelt)
    person(g,890,1740,1.42,te,mood=mood,lk=lk,helmet=False,lh=(-70,30),rh=rh,bl=bl)
    if belt:g.ln([(820,1310),(980,1560)],'#2b2c3a',34,4)
    g.box(-60,1440,1200,600,60,'#2e2b40',9);g.c.new_path();g.c.arc(890,1480,150,0,2*pi);g.col('#1a1826');g.c.set_line_width(34);g.c.stroke()
def conf(g,t,n=34):
    r=random.Random(3)
    for i in range(n):x=r.random()*W;y=(r.random()*1500+t*(260+r.random()*240))%1500;g.push(x,y,t*4+i);g.box(-13,-8,26,16,3,['#ffd83a','#5ad0ff','#ff7ad0','#7ae07a'][i%4],0,soft=False);g.pop()
def ba_(g,x,y,s,bl=0,**k):
    person(g,x,y,s,0,who='nu',shirt='#8a5ab0',helmet=False,mood='smile',bl=bl,**k);hy=y-s*376;g.ell(x,hy-s*128,s*46,s*36,'#e8e4ee',5);g.blob([(x+a*s,hy+b*s) for a,b in((-104,-10),(-94,-84),(-40,-126),(30,-128),(90,-88),(104,-10),(76,-56),(10,-74),(-76,-50))],'#e8e4ee',5)
def draw(g,n,t,d,T,o):
    be,ct,go,gh,te=(o(k) for k in('be','ct','go','gn','teo'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        stage(g,t);spotl(g,540);bon(g,540,1480,1.6,be,t=t,lh=(-130,-40),rh=(140,-110+sin(t*10)*20));g.box(90,1190,900,260,30,'#8a4ab8',9);g.box(60,1160,960,60,20,'#a86ad8',8);g.tx('SẾP BON',540,1350,104,'#ffd83a',ol=9)
        [milk(g,190+i*110,1162,.95,sin(t*6+i)*.05) for i in range(3)] if 0 else None;title(g,'TUYỂN VỆ SĨ!',t,'#ffd83a',300,140,18);tag(g,'LƯƠNG: 3 HỘP SỮA',540,440,'#1b7ad0',t-.5,70) if t>.5 else None
    elif n=='intro':
        rays(g,t,'#ff8a2a','#ffa850');bon(g,540,1420,1.62,be,t=t,lh=(-120,10),rh=(130,-120+sin(t*8)*20));title(g,'BÉ BON, 4 TUỔI',t,'#fff',300,124,17);tag(g,'SẾP LỚN CỦA Ô TÔ',540,430,'#e8267a',t-d*.5,64) if t>d*.5 else None
    elif n in('arm','pillow','seat'):
        stage(g,t);spotl(g,560)
        if n=='arm':cta_(g,500,1410,1.35,ct,'sly' if ct<.1 else 'n',(0,0),bl,t=t);duri(g,930,1240,.95,sin(t*4)*.1,'shock',(-.7,-.3));title(g,'CÁNH TAY BỐ TÈO',t,'#ffd83a',300,112,16);num(g,160,560,1,t)
        elif n=='pillow':goi(g,560,960,1.5,go,'n',(0,.3),.5,bl if t<d*.75 else 1,sin(t*2)*.08,t);title(g,'GỐI ÔM',t,'#ffd83a',300,150,18);num(g,160,560,2,t)
        else:gn(g,560,1410,1.15,gh,'smile' if gh<.1 else 'n',(0,0),bl,la=(-290,-360),ra=(290,-420+sin(t*9)*24),t=t);title(g,'GHẾ NHÍ',t,'#ffd83a',300,150,18);num(g,140,560,3,t)
    elif n=='test':
        rays(g,t,'#2a5ab0','#3e70c8');q=ease((t-d*.5)/.12);bon(g,360,1440,1.55,be,t=t,lh=(-110,-60),rh=(185,-130+q*60),lk=(.6,.2));g.box(600,1190,400,210,30,'#4a4a5a',9);g.ell(800,1180-(1-q)*36+10,150,58,'#e8263c',9);g.ell(800,1160-(1-q)*36+10,150,54,'#ff4a4a',6);g.tx('PHANH GẤP',800,1330,64,'#ffd83a',maxw=350);title(g,'THI VÒNG MỘT!',t,'#fff',300,130,17);tag(g,'KÍÍÍT!',800,800,'#e8263c',t-d*.55,90) if t>d*.55 else None
    elif n=='fly':
        q=ease((t-.25)/.5);cut(g,t,-20*sin(min(t,.8)*28)*(t<.8)+18*q);cta_(g,270,1180,.72,ct,'shock' if ct<.1 else 'sad',(.7,0),0,.25*q,t,legs=0);duri(g,420+q*350,860-sin(q*pi)*170+q*60,.72,q*6.283,'shock');title(g,'BAY MẤT RỒI!',t,'#ffd83a',300,136,17);dash(g,t,6)
    elif n=='why':
        q=(t/(d*.5))%1;cut(g,t,0);e=ease(q/.35);duri(g,330+e*380,960-sin(e*pi)*60,.7,e*.25,'shock');g.push(560,680,0,1);g.ln([(-170,0),(120,0)],'#ffd83a',34,7);g.poly([(110,-54),(210,0),(110,54)],'#ffd83a',7);g.pop();tag(g,'NGƯỜI VẪN LAO TỚI',540,560,'#e8263c',t,54);tag(g,'XE DỪNG',880,1240,'#1b7ad0',t,54);gn(g,130,1420,.5,gh,'n',(.6,-.3),bl,ra=(290,-420),t=t);title(g,'KHÔNG GIỮ NỔI!',t,'#fff',300,122,16)
    elif n=='pillow2':
        g.lin(0,0,0,H,(0,'#8ad8f6'),(1,'#d8f4ff'));g.c.paint();g.box(-60,1180,1200,900,60,'#e8453c',10);g.blob([(60,1200),(170,520),(300,470),(780,470),(910,520),(1020,1200)],'#22232c',9);g.blob([(110,1170),(206,560),(320,520),(760,520),(874,560),(970,1170)],'#7ab8d8',5)
        q=ease(t/.22);goi(g,540,850,.5+q*.95,go,'dizzy',(0,0),0,0,sin(t*3)*.06,t,sq=1.5*(1-ease((t-.2)/.5))+.1,legs=0);[g.poly([(230+i*330,520),(290+i*330,520),(170+i*330,1180),(110+i*330,1180)],hx('#ffffff',.28),0,soft=False) for i in range(3)];[star(g,540+cos(t*4+i*1.57)*330,600+sin(t*4+i*1.57)*60,28,'#ffd83a',4,t) for i in range(4)];title(g,'BẸP!!!',t,'#ffd83a',310,170,18)
    elif n=='bear':
        cut(g,t,0);gn(g,330,1180,.78,0,'smile',(.01,0),bl,t=t,bear=1,legs=0,la=(-220,-210),ra=(220,-210));bon(g,800,1440,1.35,be,mood='n' if be>.1 else 'shock',lk=(-.8,-.2),t=t,sh=0,lh=(-130,-110),rh=(100,0),bl=bl);title(g,'VẪN NGỒI YÊN?!',t,'#fff',300,120,16)
    elif n=='belt':
        rays(g,t,'#1b8a8a','#2aa8a0');gn(g,540,1410,1.28,gh,'smile' if gh<.1 else 'n',(0,0),bl,t=t,bear=1,la=(-290,-300),ra=(290,-300));title(g,'GIỮ CHẮC NHỜ DÂY',t,'#ffd83a',290,106,16)
        for i,(s,x,y,c) in enumerate((('VAI',190,900,'#e8267a'),('HÔNG',900,1130,'#8a5ae0'),('GẮN VÀO XE',800,1330,'#1b7ad0'))):
            if t>d*(.28+i*.2):tag(g,s,x,y,c,t-d*(.28+i*.2),58)
    elif n=='front':
        inside(g,t,te,'smile' if te<.1 else 'n',(-.8,-.1),1,0,0,kid=dict(hug=1,sh=1),bl=bl,rh=(70,30),gno=0,gnm='shock');tag(g,'NGỒI ĐÂY NÈ!',200,1060,'#e08a00',t,52);g.push(200,1190+sin(t*7)*14);g.ln([(0,-60),(0,50)],'#ffd83a',30,6);g.poly([(-50,40),(50,40),(0,110)],'#ffd83a',6);g.pop();title(g,'NGỒI GHẾ TRƯỚC?',t,'#fff',300,112,16)
    elif n=='rule':
        rays(g,t,'#d8362e','#ee5548');y0=1400;g.box(70,y0-760,80,760,10,'#ffd83a',7);[g.ln([(70,y0-i*50),(70+(54 if i%5==0 else 32),y0-i*50)],'#5a3a10',6) for i in range(1,15)]
        bon(g,310,y0,1.16,0,t=t,sh=0,bl=bl,lh=(-80,20),rh=(80,20));g.ln([(60,y0-700),(520,y0-700)],'#ffffff',12,5);tag(g,'1 MÉT 35',390,y0-770,'#1b7ad0',t,62);gn(g,790,y0,.95,gh,'angry',(-.5,0),bl,la=(-290,-400),ra=(280,-440+sin(t*9)*22),t=t);title(g,'DƯỚI 10 TUỔI',t,'#ffd83a',290,120,16);title(g,'VÀ CAO DƯỚI 1,35 M',max(0,t-d*.25),'#fff',410,86,14) if t>d*.25 else None
        if t>d*.62:tag(g,'KHÔNG NGỒI HÀNG GHẾ LÁI!',540,520,'#8a1a2a',t-d*.62,56)
    elif n in('f1','f2'):
        rays(g,t,*(('#c2387a','#d8528e') if n=='f1' else('#b8781a','#d8942e')))
        panel(g,t,*(('BÉ NGỒI CÙNG HÀNG GHẾ LÁI','dưới 10 tuổi và cao dưới 1,35 mét','800 NGHÌN – 1 CỦ','TRỪ XE CHỈ CÓ 1 HÀNG GHẾ') if n=='f1' else('KHÔNG CÓ THIẾT BỊ AN TOÀN CHO BÉ','trừ xe kinh doanh chở khách','CẢNH CÁO','NGHỊ ĐỊNH 238/2026')),d*.6,'#6a1240' if n=='f1' else '#5a3a08',570)
        gn(g,270,1410,.62,gh,'n',(.6,-.5),bl,ra=(300,-470+sin(t*9)*26),t=t);person(g,780,1420,.98,0,mood='shock',lk=(-.3,-.8),helmet=False,lh=(-110,-60),rh=(110,-60),sweat=t,bl=bl)
    elif n=='ask':
        rays(g,t,'#5a3ab0','#7452c8');person(g,540,1640,2.0,te,mood='n',lk=(0,-.5),lh=(-140,-50),rh=(140,-50),bl=bl,helmet=False);title(g,'KHÔNG CÓ GHẾ THÌ SAO?',t,'#ffd83a',310,100,16)
    elif n=='warn':
        g.lin(0,0,0,H,(0,'#2a1a4a'),(1,'#6a2a4a'));g.c.paint();g.glow(540,900,600,'#ffb84a',.35);g.push(540,760,sin(t*2)*.02,back(t/.35));g.blob([(0,-330),(50,-300),(350,220),(320,270),(0,280),(-320,270),(-350,220),(-50,-300)],'#ffd83a',12);g.box(-30,-150,60,250,26,'#2a1a30',0);g.ell(0,180,38,38,'#2a1a30',0);g.pop();gn(g,540,1420,.42,gh,'sad' if gh<.1 else 'n',(0,-.4),bl,t=t);title(g,'TAI NẠN KHÔNG BÁO TRƯỚC',t,'#fff',310,90,15)
    elif n=='brake':
        g.push(0,0);inside(g,t,te,'shock' if te<.1 else 'sad',(-.9,-.2),1,1,1,bl=bl,sh=0);g.pop();g.c.rectangle(0,0,W,H);g.col('#ff9a50',.14);g.c.fill();heart(g,690,1330,1.0+.25*abs(sin(t*7)),'#ff3b55');title(g,'PHANH GẤP…',t,'#fff',310,120,16)
    elif n=='safe':
        g.lin(0,0,0,H,(0,'#ffcf8a'),(1,'#ff9a7a'));g.c.paint();g.box(-60,430,1200,1500,90,'#6a5060',10);g.box(90,500,900,380,60,'#ffe4b0',7);g.glow(540,760,520,'#fff3c0',.6);g.box(-40,960,1160,560,60,'#a87a5a',9)
        gn(g,540,1410,1.28,0,'smile',(0,0),0,la=(-280,-300),ra=(280,-300),t=t,kid=dict(o=te if t>d*.5 else 0,hug=1,sh=0,bl=bl,lk=(.01,-.2)),legs=0)
        if t>d*.52:g.push(0,0);bubble(g,540,330,800,170,back((t-d*.52)/.3),(0,0));g.tx('SẮP TỚI NHÀ BÀ CHƯA?',0,26,66,'#3a2a50',maxw=720);g.pop();g.pop()
        else:title(g,'BÉ VẪN NGỒI ĐÓ',t,'#fff',310,110,16)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*1500,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.glow(540,860,600,'#ffc88a',.5);q=ease((t-d*.5)/.5);heart(g,540,850,7.2+.25*sin(t*4),'#ff5a78',2);x=(1-q)*230;g.ln([(-40,860),(330-x,860)],'#2b2c3a',74,6);g.ln([(1120,860),(750+x,860)],'#2b2c3a',74,6);g.box(560+x,790,210,140,26,'#e8263c',9);g.box(620+x,826,90,68,14,'#ffffff',5);g.box(310-x,816,180,88,14,'#d8dee8',8) if q<.98 else g.box(330,816,240,88,14,'#d8dee8',8)
        if q>.9:[g.ln([(560+cos(a)*190,860+sin(a)*140),(560+cos(a)*270,860+sin(a)*200)],'#ffd83a',16,4) for a in(-2.2,-1.57,-.9,.9,1.57,2.2)];tag(g,'TÁCH!',560,1160,'#1fa050',t-d*.5-.45,90)
        title(g,'CÀI DÂY LÀ YÊU THƯƠNG',t,'#ffd83a',330,90,15)
    elif n=='win':
        stage(g,t);spotl(g,540);gn(g,400,1410,1.1,0,'smile',(0,0),0,la=(-280,-520+sin(t*12)*20),ra=(280,-520-sin(t*12)*20),t=t,medal=1);bon(g,850,1420,1.2,be,t=t,lh=(-110,-110+sin(t*14)*20),rh=(110,-110-sin(t*14)*20));conf(g,t);title(g,'TRÚNG TUYỂN!',t,'#ffd83a',300,140,18)
    elif n=='cry':
        g.lin(0,0,0,H,(0,'#3a4a78'),(1,'#1a2040'));g.c.paint();[g.ln([((i*97+t*60)%1180-50,(i*331+t*1300)%1500),((i*97+t*60)%1180-66,(i*331+t*1300)%1500+70)],hx('#a8d0ff',.5),5) for i in range(26)];g.ell(540,1400,420,50,'#5a6a9a',0,soft=False,al=.6);cta_(g,540,1400,1.5,ct,'sad',(0,.3),bl,sin(t*9)*.02,t,tears=1);title(g,'MẤT VIỆC RỒI SAO?',t,'#fff',310,108,16)
    elif n=='hug':
        DS.draw(g,500,t);g.c.rectangle(0,0,W,H);g.col('#ffb060',.16);g.c.fill();ba_(g,860,1410,.98,bl,lk=(-.6,0),lh=(-120,-70),rh=(90,10))
        person(g,370,1430,1.4,0,mood='smile',lk=(.01,0),helmet=False,lh=(-90,20),rh=(90,20));bon(g,510,1300,.98,be,t=t,sh=0,lh=(-100,-60),rh=(100,-90+sin(t*9)*18),bl=bl);limb(g,(290,1060),(560,1160),30,'#5ab8ff',52);hand(g,566,1160,34);heart(g,720,760-abs(sin(t*4))*26,1.3);title(g,'ÔM TÔI NHÉ!',t,'#ffd83a',310,136,17)
    elif n=='go2':
        inside(g,t,te,'smile' if te<.1 else 'n',(0,0),0,1,1,bl=bl,sh=1);title(g,'XE CHẠY THÔI!',t,'#ffd83a',300,130,17);tag(g,'SẦU RIÊNG: ĐÃ CÀI DÂY',540,480,'#1fa050',t-.5,54) if t>.5 else None
    elif n=='wait':
        rays(g,t,'#d8362e','#ee5548');gn(g,500,1410,1.13,gh,'angry',(0,0),bl,la=(-280,-250),ra=(300,-560),t=t,rot=sin(t*40)*.01*(t<.5));g.push(500+340,1410-635,0,1.5*back(t/.25));g.blob([(-60,60),(-66,-20),(-50,-90),(-24,-100),(0,-112),(26,-100),(52,-84),(62,-10),(50,60)],'#ffffff',7);[g.ln([(q,-90),(q,-30)],'#b8c0d0',5) for q in(-24,2,28)];g.pop();title(g,'CHƯA ĐƯỢC!',t,'#fff',300,150,18);tag(g,'CÒN 1 EM BÉ CHƯA CÀI DÂY',540,420,'#8a1a2a',t-d*.35,58) if t>d*.35 else None
    elif n=='where':
        inside(g,t,te,'n',(sin(t*6)*.9,-.1),0,1,1,bl=0,sh=1);title(g,'EM BÉ NÀO?',t,'#ffd83a',300,140,17)
    elif n=='dad':
        rays(g,t,'#ff8a2a','#ffa850');g.push(620,1400,sin(t*6)*.03,back(t/.3)+.001)
        g.blob([(-240,-60),(-280,-520),(-200,-760),(200,-760),(280,-520),(240,-60)],SB,10);g.blob([(-180,-120),(-214,-520),(-150,-700),(150,-700),(214,-520),(180,-120)],'#ffe9c8',5)
        for sx in(-1,1):limb(g,(sx*70,-110),(sx*150,-30),sx*-14,'#3a4a80',62);shoe(g,sx*160-6,-16)
        g.blob([(-100,-330),(0,-350),(100,-330),(110,-130),(0,-90),(-110,-130)],'#2f9be8',6);head(g,0,-490,1.55,0,(0,.25),'shock',bl,helmet=False);g.blob([(-96,-330),(96,-330),(70,-200),(0,-176),(-70,-200)],'#ffffff',6);heart(g,0,-250,.8);g.ell(8,-400,58,46,'#ff8fc0',6);g.ell(8,-400,24,20,'#ffd83a',5);g.box(-270,-130,540,90,40,li(SB,.15),8);g.pop()
        bon(g,170,1440,1.05,be,t=t,lh=(-80,10),rh=(140,-90),lk=(.8,0));title(g,'LÀ BỐ ĐÓ!!!',t,'#fff',310,160,18)
    elif n=='cta':
        rays(g,t,'#1b6ab8','#2f86d8');title(g,'XE CHƯA CHẠY',t,'#fff',285,104,15);title(g,'NGƯỜI LỚN, TRẺ NHỎ CÀI DÂY!',max(0,t-.5),'#ffd83a',405,84,14);gn(g,400,1410,.98,gh,'smile' if gh<.1 else 'n',(0,0),bl,la=(-280,-380),ra=(290,-480+sin(t*9)*30),t=t,kid=dict(sh=1));cta_(g,860,1410,.72,0,'smile',(0,0),bl,t=t)
        if t>2.0:tag(g,'GỬI CHO BỐ MẸ CÓ CON NHỎ',540,540,'#e8267a',t-2.0,54)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];mag=lambda:s.np.concatenate([s.ding(1046*2**(k/12),.12) for k in(0,4,7,12)])
    A('hook',.03,s.up(),.28);A('hook',.5,s.pop(),.3);A('intro',.05,mag(),.2)
    for n in('arm','pillow','seat'):A(n,.03,s.ding(1568),.3)
    A('arm',.4,s.thud(),.35);A('pillow',d('pillow')*.75,s.sw(500,230,.5,2),.15);A('test',d('test')*.5,s.thud(),.5);A('test',d('test')*.53,s.sw(1900,1500,.5,2),.16);A('fly',.2,s.whoosh(.5,300,2500),.5);A('fly',.75,s.thud(),.5)
    A('why',.1,s.whoosh(.5,300,2000),.35);A('why',d('why')*.5,s.whoosh(.5,300,2000),.35);A('pillow2',.15,s.boing(),.4);A('bear',.05,s.pop(),.3);[A('belt',d('belt')*(.28+i*.2),s.pop(),.35) for i in range(3)];A('front',.05,s.up(),.2);A('rule',.03,s.buzz(.3),.3);A('rule',d('rule')*.62,s.thud(),.4)
    for n in('f1','f2'):A(n,.05,s.thud(),.5);A(n,d(n)*.6,s.pop(),.25)
    [A('f1',.9+k*.16,s.coin(),.11) for k in range(4)];A('ask',.05,s.sw(400,900,.2),.2);A('warn',.05,s.sw(200,90,.8,3),.4);[A('brake',.3+k*.55,s.sw(90,50,.16),.45) for k in range(int(d('brake')/.55)-1)];A('safe',d('safe')*.5,s.ding(1318,1),.2);A('heart',d('heart')*.5+.4,s.beep(2200,.03),.3);A('heart',d('heart')*.5+.45,s.ding(1046,1.2),.25)
    A('win',.02,mag(),.25);[A('win',.3+k*.13,s.whoosh(.08,1500,5000),.3) for k in range(12)];A('cry',.05,s.down(),.25);A('hug',.1,s.ding(1318,1),.2);A('go2',0,s.motor(d('go2'),60,110),.2);A('wait',.02,s.horn(.4),.25);A('where',.05,s.pop(),.2);A('dad',.03,mag(),.3);A('dad',.1,s.boing(),.3);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
