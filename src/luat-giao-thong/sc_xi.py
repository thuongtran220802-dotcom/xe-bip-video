from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'cm':(6,1.1,1),'xi':(8,1.12,4),'be':(1,1.0,3),'me':(1,1.0,-1)}
HEAD='THẦY BÓI ĐOÁN ĐƯỜNG'
FINE_TAGS=('fine','fine2','lane','car','acc')
SOFT=('behind','kid','mom','heart')
ST=Street(False,57);SN=Street(True,58)
OR='#ff9a1a'
def owl(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-210,60),ra=(210,60),bl=0,t=0,hat=1):
    """thầy bói Cú Mèo, gốc = giữa mặt"""
    g.push(x,y,rot,s)
    for sx in(-1,1):
        for k in(-1,0,1):g.ln([(sx*56,392),(sx*56+k*22,412)],'#ff9a2a',13,3)
    g.blob([(-130,40),(-170,200),(-130,360),(0,400),(130,360),(170,200),(130,40)],'#7a4a9a',7)
    g.blob([(-78,130),(-92,250),(0,350),(92,250),(78,130),(0,100)],'#f0d8b0',4)
    for j in range(3):
        for i in range(3-(j==2)):g.ln([(-52+i*42+(j==2)*20,176+j*48),(-36+i*42+(j==2)*20,192+j*48),(-20+i*42+(j==2)*20,176+j*48)],'#c89a68',6)
    for sx,p in((-1,la),(1,ra)):
        ax,ay=sx*118,170;dx,dy=p[0]-ax,p[1]-ay;q=math.hypot(dx,dy) or 1;nx,ny=-dy/q,dx/q
        g.blob([(ax-dx*.1,ay-dy*.1),(ax+dx*.4+nx*52,ay+dy*.4+ny*52),(p[0]+nx*34,p[1]+ny*34),(p[0]+dx*.12,p[1]+dy*.12),(p[0]-nx*34,p[1]-ny*34),(ax+dx*.4-nx*52,ay+dy*.4-ny*52)],'#5e3480',6)
    for sx in(-1,1):g.poly([(sx*70,-110),(sx*150,-190),(sx*146,-60)],'#5e3480',6)
    g.ell(0,0,168,146,'#8a58ac',7)
    for sx in(-1,1):g.ell(sx*66,-4,76,80,'#f6e4c4',5);eye(g,sx*62,-4,56,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#d88a1a')
    k={'angry':.4,'sad':-.4,'sly':.25}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*66-40,-86+sx*k*36),(sx*66+40,-86-sx*k*36)],'#3a1a50',15)
    h=8+o*46;g.poly([(-30,44),(30,44),(0,84+h*.2)],'#ffb52e',5);g.poly([(-22,64+h*.4),(22,64+h*.4),(0,72+h)],'#e88a1a',4)
    if hat:
        g.blob([(-150,-88),(-130,-170),(-50,-222),(50,-222),(130,-170),(150,-88),(0,-112)],'#e8b83a',7)
        for i in(-1,0,1):g.ln([(i*96,-100),(i*56,-168),(i*14,-216)],'#b8851a',7)
        g.ell(0,-128,30,34,'#e8265a',6);g.ell(-9,-140,8,9,'#ffffff',0,soft=False,al=.8);g.blob([(-14,-160),(-34,-250),(0,-300),(34,-250),(14,-160)],'#4ac0b0',5)
    g.pop()
def xi(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-170,70),ra=(170,70),bl=0,on=0,web=0,t=0,legs=1):
    """bé Xi Nhan: bóng đèn cam trong viền crôm"""
    g.push(x,y,rot,s)
    if on:g.glow(0,0,430,OR,.75)
    if legs:
        for sx in(-1,1):g.ln([(sx*40,110),(sx*44,190)],'#4a4e5a',18,4);g.ell(sx*54,196,34,17,'#e8453c',5)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*100,50),p,sx*-16,'#4a4e5a',18);g.ell(p[0],p[1],25,25,'#ffffff',4)
    g.blob([(-150,0),(-124,-92),(0,-128),(124,-92),(150,0),(124,92),(0,128),(-124,92)],'#c9d2de',7)
    c=OR if on else '#b8703a';g.blob([(-126,0),(-104,-76),(0,-106),(104,-76),(126,0),(104,76),(0,106),(-104,76)],c,5)
    if on:g.blob([(-104,-10),(-86,-64),(0,-88),(86,-64),(104,-10),(0,-34)],'#ffe08a',0)
    for sx in(-1,1):eye(g,sx*44,-22,36,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    k={'angry':.35,'sad':-.35}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*44-24,-72+sx*k*26),(sx*44+24,-72-sx*k*26)],'#5a2a10',11)
    mouth(g,0,44,66,o,mood)
    if web:
        g.c.save();g.c.set_line_cap(1)
        for a in(.2,.55,.95,1.35):g.ln([(-150,-128),(-150+cos(a)*230,-128+sin(a)*230)],'#ffffff',4)
        for r_ in(70,120,170,215):
            p=[(-150+cos(a)*r_*(1-.06*(i%2)),-128+sin(a)*r_*(1-.06*(i%2))) for i,a in enumerate((.2,.375,.55,.75,.95,1.15,1.35))];g.ln(p,'#ffffff',3)
        g.c.restore()
    g.pop()
def spider(g,x,y,s,t,lk=(0,0)):
    g.push(x,y,0,s)
    for sx in(-1,1):
        for i in range(4):a=-.6+i*.42;q=sin(t*7+i)*6;g.ln([(sx*30,0),(sx*(80+i*4),-40+i*24+q),(sx*(104-i*2),10+i*30+q)],'#2a2040',9)
    g.ell(0,0,54,48,'#4a3a6a',5);[eye(g,sx*20,-8,18,lk) for sx in(-1,1)];mouth(g,0,20,26,.3,'smile');g.ell(0,-54,34,10,'#1a1428',3);g.box(-20,-92,40,40,6,'#1a1428',3);g.pop()
def ballc(g,x,y,s,t,k=1):
    """quả cầu tiên tri; bên trong vẽ sau"""
    g.push(x,y,0,s);g.glow(0,0,420,'#b07aff',.6);g.blob([(-130,160),(-170,250),(170,250),(130,160)],'#e8b83a',7);g.ell(0,0,200,200,'#7a5ae0',7);g.ell(-70,-90,44,26,'#ffffff',0,soft=False,al=.7);g.pop()
def tent(g,t):
    g.lin(0,0,0,H,(0,'#2a1050'),(1,'#7a2a7a'));g.c.paint()
    for i in range(7):
        a=i*180-90;g.poly([(540,-260),(a,1250),(a+90,1250)],'#5a1a6a' if i%2 else '#8a2a5a',0,soft=False)
    r=random.Random(5);[star(g,60+r.random()*960,230+r.random()*800,10+r.random()*14,'#ffd83a',2,t+i) for i in range(20)]
    g.c.rectangle(0,1250,W,H);g.lin(0,1250,0,H,(0,'#4a1a5a'),(1,'#20082e'));g.c.fill()
def table(g,y=1210):
    g.blob([(60,y),(540,y-40),(1020,y),(1080,y+700),(0,y+700)],'#c8265a',8);[g.ell(70+i*157,y+76-abs(i-3)*0,30,30,'#ffd83a',4) for i in range(7)]
def rear(g,x,y,s,L=0,R=0,mood=None,col='#e8453c',shirt='#2f9be8',hel='#ffcf2e',st='#e8453c',tilt=0,kid=False,t=0,girl=False,arm=0):
    """xe máy nhìn từ sau, gốc = mặt đất"""
    g.shadow(x,y+4,150*s,24*s);g.push(x,y,tilt,s)
    g.box(-30,-150,60,152,26,'#22232c',5);[g.ln([(-22,-126+i*26),(22,-126+i*26)],'#4a4c5a',5) for i in range(5)]
    for sx in(-1,1):shoe(g,sx*112-18,-92);limb(g,(sx*62,-250),(sx*112,-104),sx*-30,'#3a4a80' if not girl else '#f5f0ff',40)
    g.blob([(-92,-250),(-70,-300),(70,-300),(92,-250),(78,-150),(40,-120),(-40,-120),(-78,-150)],col,6);g.box(-44,-140,88,58,8,'#f4f4f0',4);g.tx('TÈO' if shirt=='#2f9be8' else 'AN',0,-98,34,'#2a2040')
    g.box(-44,-232,88,42,18,'#d81a2a',5)
    for sx,on in((-1,L),(1,R)):
        g.ln([(sx*70,-214),(sx*120,-214)],'#4a4e5a',12,3);g.ell(sx*142,-214,34,28,OR if on else '#9a6234',5)
        if on:g.glow(sx*142,-214,230,OR,.95);g.ell(sx*142,-214,20,16,'#fff2b0',0,soft=False)
    for sx in(-1,1):g.ln([(sx*60,-430),(sx*156,-460)],'#33343f',18,4);g.ln([(sx*136,-462),(sx*160,-540)],'#7d8797',8);g.ell(sx*168,-556,40,28,'#a9c4dc',5);limb(g,(sx*56,-520),(sx*140,-460),sx*-26,shirt,34)
    g.blob([(-74,-560),(0,-580),(74,-560),(82,-420),(72,-290),(0,-276),(-72,-290),(-82,-420)],shirt,6)
    if girl:g.blob([(-66,-640),(-80,-520),(-50,-430),(0,-410),(50,-430),(80,-520),(66,-640)],'#2b1a22',5)
    g.ell(0,-640,98,92,SK,5);g.blob([(-112,-640),(-104,-720),(-56,-772),(0,-784),(56,-772),(104,-720),(112,-640),(60,-606),(0,-598),(-60,-606)],hel,6);g.blob([(-20,-782),(20,-782),(24,-604),(-24,-604)],st,0)
    if kid:
        g.blob([(-52,-440),(0,-456),(52,-440),(58,-290),(0,-280),(-58,-290)],'#ffb52e',5);[g.ln([(sx*44,-410),(sx*78,-350)],'#ffb52e',24,3) for sx in(-1,1)];g.blob([(-74,-490),(-60,-560),(0,-584),(60,-560),(74,-490),(0,-462)],'#4ad0a0',5);[g.ell(sx*56,-572,18,20,'#4ad0a0',4) for sx in(-1,1)]
    g.pop()
def rroad(g,off,t,night=False):
    """đường nhìn về phía trước, ngã tư ở xa"""
    g.lin(0,0,0,900,(0,'#3fa9f0' if not night else '#1a1448'),(1,'#d8f3ff' if not night else '#a0508a'));g.c.paint();[cloud(g,(i*430+t*20)%1500-200,260+i*110,.9,a=.8 if not night else .2) for i in range(3)]
    r=random.Random(12);cs=['#f6c95a','#ef8a6a','#7ec8b8','#f2a7bd','#9ab4ee']
    for sx in(-1,1):
        for i in range(4):
            w=250-i*48;x=540+sx*(560-i*118);h=620-i*110;g.box(x-w/2,880-h,w,h+40,8,cs[(i+(sx>0)*2)%5] if not night else dk(cs[(i+(sx>0)*2)%5],.6),5)
            for a in range(2):
                for b in range(3):g.box(x-w*.36+a*w*.42,880-h+40+b*h*.22,w*.28,h*.13,5,'#a8dcf2' if not night else '#ffdf8a',3)
    g.c.rectangle(0,880,W,H);g.col('#c8bfb4' if not night else '#4a4470');g.c.fill();g.poly([(430,880),(650,880),(1300,1920),(-220,1920)],'#5d6272' if not night else '#30305a',0,soft=False)
    for i in range(7):
        q=((i/7+off)%1)**2.2;q2=min(1,((i/7+off)%1+.07))**2.2;y=880+q*1060;y2=880+q2*1060;w=4+q*22;g.poly([(540-w,y),(540+w,y),(540+w*1.3,y2),(540-w*1.3,y2)],'#fff6da',0,soft=False)
def arrow(g,x,y,s,dr,c,rot=0):
    g.push(x,y,rot);g.c.scale(s*dr,s);g.poly([(-90,-28),(10,-28),(10,-76),(104,0),(10,76),(10,28),(-90,28)],c,7);g.pop()
def topb(g,x,y,c,rot=0,k=1.3,L=0,R=0,hel='#ffcf2e',sh='#2f9be8'):
    g.push(x,y,rot,k);g.shadow(8,10,50,100,.4);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,c,5);g.ln([(-56,-58),(56,-58)],'#33343f',13);g.ell(0,-5,52,38,sh,4);g.ell(0,-12,33,35,hel,5)
    for sx,on in((-1,L),(1,R)):
        if on:g.glow(sx*42,60,80,OR,1);g.glow(sx*46,-60,70,OR,1);g.ell(sx*42,60,13,13,'#ffd070',3);g.ell(sx*46,-62,13,13,'#ffd070',3)
    g.pop()
def topmap(g):
    g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#4fa860'));g.c.paint();g.c.rectangle(280,0,520,H);g.c.rectangle(0,600,W,460);g.col('#565b6c');g.c.fill()
    for y in list(range(0,580,120))+list(range(1090,1900,120)):g.c.rectangle(533,y,14,64);g.col('#ffd83a');g.c.fill()
    for x in list(range(0,260,110))+list(range(830,1080,110)):g.c.rectangle(x,823,60,14);g.col('#ffd83a');g.c.fill()
def draw(g,n,t,d,T,o):
    te,cm,xo,be,me,nu=(o(k) for k in('teo','cm','xi','be','me','nu'));bl=1 if T%3.1<.12 else 0;nh=int(T*3)%2
    if n=='hook':
        tent(g,t);title(g,'ANH TÈO',t,'#fff',275,100,14);title(g,'RẼ ĐI ĐÂU?!',max(0,t-.4),'#ffd83a',420,140,16)
        owl(g,540,790,1.15,cm,'n',(sin(t*2)*.4,.5),sin(t*3)*.03,la=(-210,200+sin(t*6)*30),ra=(210,200-sin(t*6)*30),bl=bl,t=t);table(g,1230);ballc(g,540,1180,.78,t);head(g,540,1190,.72,0,mood='sly',lk=(sin(t*4)*.9,0))
        arrow(g,170,1010,.9+.1*sin(t*8),-1,'#3ad07a');arrow(g,910,1010,.9-.1*sin(t*8),1,'#ff5a6a')
    elif n=='never':
        rroad(g,t*.9,t);rear(g,540,1440+sin(t*22)*3,1.12,tilt=sin(t*4)*.05,t=t);title(g,'XI NHAN ĐÂU?',t,'#fff',310,120,15)
        if t>d*.4:
            for sx in(-1,1):
                k=back((t-d*.4)/.3);g.push(540+sx*160,1200,0,k);g.c.new_path();g.c.arc(0,0,84,0,2*pi);g.col('#ffd83a');g.c.set_line_width(13);g.c.stroke();g.tx('?',0,-104,100,'#ffd83a',F1,10);g.pop()
    elif n in('why','ask','how'):
        ST.draw(g,{'why':300,'ask':1400,'how':800}[n],t);g.push(540,1000,0,1.35);g.c.translate(-450,-950)
        ride(g,450,te,0,{'why':'sly' if te<.1 else 'n','ask':'sad','how':'n'}[n],lk=(.7,-.4),bl=bl,sweat=t if n=='ask' else 0);g.pop()
        if n=='why':
            k=back((t-.2)/.3) if t>.2 else 0;bubble(g,760,410,520,210,max(k,.001),(-200,200));g.tx('TÔI BIẾT',0,-12,76,'#1b6ab0');g.tx('LÀ ĐƯỢC!',0,68,76,'#e8263c');g.pop()
        elif n=='ask':title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',310,104,14)
        else:title(g,'RẼ SAO CHO ĐÚNG?',t,'#fff',310,100,14);[g.tx('?',760+i*110,520-20*sin(t*5+i),110,'#ffd83a',F1,11) for i in range(2)]
    elif n in('ball','guess'):
        tent(g,t);owl(g,540,560,1.0,cm,'n' if n=='ball' else 'smile' if cm<.1 else 'n',(sin(t*3)*.7,.8) if n=='ball' else(-.7,.4),sin(t*4)*.04,la=(-250,300+sin(t*9)*40),ra=(250,300-sin(t*9)*40),bl=bl,t=t);table(g,1290);ballc(g,540,1090,1.15,t)
        if n=='ball':
            a=t*5
            for sx,c in((-1,'#3ad07a'),(1,'#ff5a6a')):arrow(g,540+sx*105,1090,.85*(1+.18*sin(a+(sx>0)*pi)),sx,c)
            for i in range(8):q=i*.785+t*1.6;star(g,540+cos(q)*330,1090+sin(q)*230,22,rot=t*3)
            title(g,'ÚM BA LA!',t,'#ffd83a',290,120,14)
        else:arrow(g,540,1090,1.6*back(t/.3)+.001,-1,'#3ad07a');title(g,'RẼ TRÁI!',t,'#3ae08a',335,150,16)
    elif n=='turn':
        q=ease(t/(d*.8));topmap(g);a=q*pi/2;R_=215
        for i,(x,y,c) in enumerate(((400,1640,'#36b86a'),(650,1560,'#ff7fae'))):topb(g,x,y-40*q,c,sin(t*30)*.05*(q>.3),1.25,sh='#8a5ae0',hel='#ffffff')
        if q<.5:x,y,ro=600,1330-q*2*400,0
        else:p=(q-.5)*2;x,y,ro=600+p*380,930-60*sin(p*pi/2),p*pi/2
        topb(g,x,y,'#e8453c',ro,1.45);title(g,'RẼ PHẢI NHÉ!',t,'#ff5a6a',330,122,15)
        g.push(180,480,-.1,1);owl(g,0,0,.5,0,'shock',(.7,.7),t=t);g.pop()
        if t>.5:arrow(g,880,1180,1.0*back((t-.5)/.3)+.001,1,'#ff5a6a')
    elif n=='brake':
        ST.draw(g,1500,t);j=max(0,1-t/.8);sh=sin(t*60)*8*j
        g.push(sh,0);ride(g,870,0,0,'shock',lk=(.7,-.6),s=.78,col='#36b86a',tilt=.12*j,y=GY-20,who='nu');ride(g,560,0,0,'shock',lk=(.8,-.7),s=.86,col='#8a5ae0',tilt=.14*j,y=GY+50);smoke(g,420,1330,t,7)
        person(g,190,1440,1.02,0,who='nu',shirt='#ffb52e',mood='shock',lk=(.6,-.9),lh=(-130,-150),rh=(130,-150),sweat=t);g.pop()
        g.ln([(50,1130),(330,1090)],'#a8743a',16,4)
        for i in range(15):
            q=(t*.75+i/15)%1;x=190+(i-7)*66+sin(i*7)*40;y=1040-sin(q*pi)*(560+(i%4)*70);g.push(x+q*60,y,q*8+i);g.box(-34,-26,68,52,8,'#fff8e4',5);g.pop()
        title(g,'MƯA ĐẬU HŨ!',t,'#fff',310,130,15);tag(g,'KÉTTTT!',800,470,'#e8263c',t,66)
    elif n=='xi':
        rays(g,t,'#2a6a9a','#3a80b4');title(g,'TÔI LÀ XI NHAN!',t,'#ffd83a',310,112,15);xi(g,540,860,2.05,xo,'sad' if xo<.1 or t>d*.5 else 'n',(0,-.1),sin(t*4)*.04,la=(-190,20+sin(t*8)*30),ra=(190,20-sin(t*8)*30),bl=bl,web=1)
        if t>d*.45:tag(g,'3 NĂM – 0 LẦN NHÁY',540,440,'#e8263c',t-d*.45,66)
    elif n=='web':
        g.lin(0,0,0,H,(0,'#3a3a5a'),(1,'#6a5a7a'));g.c.paint();xi(g,370,980,1.7,xo,'sad',(.7,.1),0,la=(-170,90),ra=(150,110),bl=bl,web=1);g.ln([(800,0),(800,720+sin(t*3)*20)],'#ffffff',5);spider(g,800,760+sin(t*3)*20,1.7,t,(-.5,.4))
        if t>d*.45:k=back((t-d*.45)/.3);g.push(800,1060,.05+sin(t*5)*.03,k);g.box(-190,-130,380,260,14,'#d8263c',8);g.box(-168,-108,336,216,8,'#e8453c',4);star(g,0,-46,36);g.tx('SỔ ĐỎ',0,48,72,'#ffd83a');g.tx('chủ hộ: cô Nhện',0,92,36,'#ffe8b0',F2);g.pop()
        title(g,'NHỆN XÂY NHÀ!',t,'#fff',310,112,14)
    elif n in('fine','fine2','lane','car','acc'):
        rays(g,t,*{'fine':('#6a2a9a','#8440b8'),'fine2':('#2a4aa0','#3c60bc'),'lane':('#1a7a7a','#249494'),'car':('#c8561a','#e07030'),'acc':('#8a1428','#aa2238')}[n])
        a={'fine':('XE MÁY RẼ KHÔNG BÁO HIỆU','chuyển hướng không bật xi nhan','600–800K','NGHỊ ĐỊNH 168/2024'),'fine2':('TẮT KHI CHƯA RẼ XONG','xe máy, báo hiệu không liên tục','600–800K','PHẠT Y NHƯ KHÔNG BẬT'),'lane':('XE MÁY CHUYỂN LÀN','không có tín hiệu báo trước','200–400K','NHỚ BẬT XI NHAN'),'car':('Ô TÔ RẼ KHÔNG BÁO HIỆU','chuyển hướng không bật xi nhan','800K–1 CỦ','NGHỊ ĐỊNH 168/2024'),'acc':('RẼ SAI GÂY TAI NẠN','xe máy chuyển hướng sai quy định','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.62,{'fine':'#4a1270','fine2':'#1a2e70','lane':'#0e5050','car':'#8a3208','acc':'#5a0614'}[n],540)
        owl(g,230,1090,.72,cm,'angry' if n=='acc' else 'n',(.7,-.3),sin(t*4)*.03,ra=(230,20+sin(t*9)*24),bl=bl,t=t)
        if n in('fine','fine2'):rear(g,760,1440,.72,0,1 if n=='fine2' and t<d*.4 and nh else 0,tilt=.05*sin(t*3))
        elif n=='lane':
            q=ease((t-.5)/1.2);g.box(520,1000,470,430,30,'#565b6c',7);[g.c.rectangle(748,1016+i*86,14,46) for i in range(5)];g.col('#ffffff');g.c.fill();topb(g,640+q*230,1230,'#e8453c',.35*sin(q*pi),1.25)
        elif n=='car':
            g.push(760,1420,0,1.05);g.shadow(0,4,240,26);[g.box(sx*150-34,-70,68,80,14,'#22232c',4) for sx in(-1,1)];g.blob([(-140,-200),(-110,-330),(110,-330),(140,-200)],'#5a8ae0',6);g.box(-104,-314,208,100,18,'#a8dcf2',5);g.box(-206,-214,412,170,44,'#5a8ae0',7)
            for sx in(-1,1):g.box(sx*152-40,-176,80,48,14,'#d81a2a',5);g.box(sx*152-24,-122,48,26,8,'#9a6234',4)
            g.box(-60,-150,120,48,8,'#ffffff',4);g.tx('?',150,-240,130,'#ffd83a',F1,12);g.pop()
        else:person(g,760,1440,.95,0,mood='sad',lh=(-122,-170),rh=(122,-170),lk=(-.3,-.5),sweat=t);[star(g,760+cos(t*4+i*1.57)*150,1010+sin(t*4+i*1.57)*36,24) for i in range(4)]
    elif n=='steps':
        rays(g,t,'#1b8a5a','#2aa870');title(g,'RẼ ĐÚNG 4 BƯỚC',t,'#ffd83a',285,104,14)
        for i,(s_,a,c) in enumerate((('NHÌN TRƯỚC, NHÌN SAU',.02,'#2f7ad8'),('BẬT XI NHAN SỚM',.27,'#e88a0a'),('ĐI CHẬM LẠI',.52,'#8a4ad0'),('AN TOÀN MỚI RẼ',.72,'#1b9a5a'))):
            if t>d*a:k=back((t-d*a)/.28);g.push(560,410+i*142,0,k);g.box(-420,-60,860,120,34,'#ffffff',6,soft=False);g.ell(-400,0,64,64,c,6);g.tx(str(i+1),-400,28,80,'#fff',F3);g.tx(s_,-310,22,60,'#2a2040',al='l',maxw=720);g.pop()
        on=t>d*.27 and nh;xi(g,270,1170,.95,xo,'smile' if xo<.1 else 'n',(.4,-.6),sin(t*6)*.05,ra=(180,-60+sin(t*9)*20),on=on,bl=bl);rear(g,800,1430,.6,0,on)
    elif n=='keep':
        topmap(g);q=ease((t-.2)/(d*.8))
        if q<.45:x,y,ro=600,1420-q/.45*500,0
        else:p=(q-.45)/.55;x,y,ro=600+p*400,920-60*sin(min(1,p*1.4)*pi/2),min(1,p*1.6)*pi/2
        topb(g,x,y,'#e8453c',ro,1.6,0,nh);title(g,'NHÁY TỚI KHI RẼ XONG',t,'#ffd83a',330,84,14);xi(g,190,480,.75,xo,'n',(.8,.6),0,on=nh,bl=bl)
        for i,(x,y) in enumerate(((400,1660),(660,1700))):topb(g,x,y,('#36b86a','#ff7fae')[i],0,1.2,sh='#8a5ae0',hel='#ffffff')
    elif n=='behind':
        tent(g,t);g.col('#0a0420',.35);g.c.paint();owl(g,540,560,1.0,cm,'sad' if cm<.1 else 'n',(0,.6),0,la=(-240,330),ra=(240,330),bl=bl,t=t);table(g,1290);ballc(g,540,1090,1.2,t);g.c.save();g.c.arc(540,1090,226,0,2*pi);g.c.clip();g.col('#ffd9a0',.75);g.c.paint();rear(g,540,1300,.5,girl=True,shirt='#4aa89a',hel='#ffffff',st='#4aa89a',col='#5a8ae0',kid=True);g.c.restore()
    elif n in('kid','mom'):
        g.lin(0,0,0,H,(0,'#ffb88a'),(1,'#ffe8c0'));g.c.paint();g.glow(780,480,600,'#ffffff',.6);[tree(g,(i*420-t*160)%1700-250,1330,1.35) for i in range(4)];g.c.rectangle(0,1330,W,H);g.col('#6b7080');g.c.fill()
        def crew():
            g.push(-86,-4);rider(g,0,'nu',col='#ffb52e',rh=(130,-60),helmet=True)() if 0 else None;g.pop()
            g.push(-262,-258,-.1,.62);g.c.translate(120,262);rider(g,be,'teo',col='#ffb52e',mood='sad' if n=='mom' else 'n',lk=(.7,-.5),rh=(190,-90),bl=bl)();g.pop()
            g.push(62,0);rider(g,me,'nu',col='#4aa89a',mood='sad' if me<.1 else 'n',lk=(.8,-.1) if n=='kid' else(-.7,.4),rh=(190,-122),bl=bl)();g.pop()
        g.push(540,1010,0,1.5);g.c.translate(-455,-940);bike(g,470,1290+sin(t*20)*2,1.0,T*12,'#5a8ae0',rider=crew);g.pop()
        if n=='kid':
            for sx in(-1,1):arrow(g,540+sx*170,400,.95*back(t/.3)+.001,sx,'#ffffff');
            g.tx('?',540,450,150,'#e8564a',F1,12)
        else:heart(g,560,420,2.2*back(t/.4)*(1+.06*sin(t*7)),'#ff5a7a',4)
    elif n=='heart':
        rroad(g,.15*t,t,True);g.col('#0a0830',.35);g.c.paint();rear(g,540,1380,.98,nh,0);title(g,'MỘT ÁNH ĐÈN NHỎ',max(0,t-d*.5),'#ffd83a',330,100,14) if t>d*.5 else title(g,'KHÔNG AI ĐỌC ĐƯỢC Ý NGHĨ',t,'#fff',330,72,13)
        for i in range(3):q=(t*.45+i/3)%1;heart(g,390-q*130+sin(t*3+i)*16,1130-q*480,.7+.4*q,hx('#ff8aa0',1-q),0)
    elif n=='on':
        g.lin(0,0,0,H,(0,'#2a5a9a'),(1,'#8ac0e8'));g.c.paint();q=ease((t-d*.45)/.25);person(g,350,1560,1.55,te,mood='smile' if te<.1 else 'n',lk=(.8,.1),lh=(-70,20),rh=(170,-20),bl=bl)
        g.box(650,850,330,420,50,'#33343f',9);g.box(710,960,210,90,40,'#1a1a22',6);g.ell(815+q*62-10,1005,44,36,OR if q>.5 else '#c9d2de',6);arrow(g,735,905,.32,-1,'#8a90a0');arrow(g,895,905,.32,1,'#3ae08a' if q>.5 and nh else '#8a90a0');g.tx('XI NHAN',815,1240,58,'#ffffff');g.push(700+q*160,1080);g.ell(0,30,42,52,SK,6);g.ln([(0,20),(0,-46)],SK,36,5);g.pop()
        if q>.5:title(g,'TÁCH!',t-d*.45-.12,'#ffd83a',370,190,18);g.glow(815,1000,420,OR,.35)
    elif n=='joy':
        rays(g,t,'#ff8a1a','#ffa838');j=abs(sin(t*8))*80;xi(g,540,920-j,1.95,xo,'smile' if xo<.1 else 'n',(0,0),sin(t*8)*.09,la=(-190,-90),ra=(190,-90),on=nh,bl=bl);title(g,'TÁCH TÁCH!',t,'#fff',310,140,16);r=random.Random(3)
        for i in range(40):q=(t*.5+r.random())%1;g.push(r.random()*W,-40+q*1400,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
    elif n=='jobless':
        ST.draw(g,700,t);owl(g,430,790,1.12,cm,'sad',(.4,.4),sin(t*2)*.03,la=(-200,240),ra=(210,220),bl=bl,t=t);k=back(t/.35);g.push(800,1130,.05,k);g.box(-210,-170,420,340,18,'#e8c08a',9);g.tx('THẦY BÓI',0,-80,64,'#5a2a10');g.tx('THẤT NGHIỆP',0,-4,62,'#e8263c');g.tx('nhận đuổi chuột',0,74,46,'#5a2a10',F2);g.tx('0 đồng!',0,130,44,'#1b8a5a');g.pop()
        g.ell(300,1390,90,26,'#c8a060',6);title(g,'HẾT NGHỀ RỒI!',t,'#fff',310,116,14)
    elif n in('house','propose'):
        g.lin(0,0,0,H,(0,'#8fd3f5'),(1,'#fff0d8'));g.c.paint();cloud(g,240,330,1.1);cloud(g,820,250,.9);g.box(520,560,620,760,10,'#ffe0b0',8);g.poly([(450,580),(840,360),(1200,580)],'#e8564a',9);g.box(640,860,210,460,12,'#8a5a3a',8);g.ell(820,1100,13,13,'#ffd83a',4);g.box(900,760,170,180,10,'#a8dcf2',7);g.c.rectangle(0,1310,W,H);g.col('#c8b8a0');g.c.fill();tree(g,90,1310,1.4)
        if n=='house':
            q=ease(t/.7);ride(g,40+q*250,0,T*9*(q<1),'smile',lk=(.8,0),s=.95,y=1400);g.glow(40+q*250+230,1100,170,OR,.95*nh);person(g,800,1440,1.12,nu,who='nu',helmet=False,mood='n' if nu else 'shock',lk=(-.8,0),lh=(-90,-100),rh=(70,20),bl=bl);title(g,'RẼ VÀO NHÀ EM?',t,'#fff',300,100,14)
        else:
            person(g,320,1470,1.3,te,mood='smile' if te<.1 else 'n',lk=(.8,-.2),lh=(-70,20),rh=(150,-60),helmet=False,bl=bl);hx0,hy=320+195,1470-1.3*310
            [(g.ln([(hx0,hy),(hx0+a,hy+b)],'#3a9a4a',8),g.ell(hx0+a,hy+b,32,32,c,4)) for a,b,c in((-44,-80,'#ff4a6a'),(0,-116,'#ffd83a'),(46,-80,'#ff8ac0'),(0,-60,'#ffffff'))]
            person(g,810,1470,1.18,0,who='nu',helmet=False,mood='shock' if t<d*.65 else 'smile',lk=(-.8,0),lh=(-108,-90),rh=(112,-90),bl=bl);title(g,'HỎI CƯỚI!!!',max(0,t-d*.45),'#ff4a7a',335,150,16) if t>d*.45 else None
            [heart(g,560+sin(i*2+t)*300,1000-((t*.35+i/8)%1)*600,.8+.5*(i%3)*.5,'#ff6a8a') for i in range(8)] if t>d*.5 else None
    elif n=='wow':
        tent(g,t);sh=sin(t*50)*6*(t<1);owl(g,540+sh,680,1.35,cm,'shock',(0,0),sin(t*20)*.03,la=(-230,-90),ra=(230,-90),t=t);table(g,1290);g.push(540,1190,0,1.05);[g.poly([(cos(a)*30,sin(a)*30),(cos(a+.5)*170,sin(a+.5)*130),(cos(a+.9)*150,sin(a+.9)*150)],'#8a6ae8',5) for a in np.arange(0,6.2,1.05)];g.pop()
        title(g,'BÓI KHÔNG RA!',t,'#ffd83a',290,120,15)
    elif n=='wink':
        g.lin(0,0,0,H,(0,'#4a3a8a'),(1,'#e88a6a'));g.c.paint();xi(g,540,900,2.1,xo,'dizzy',(t,0),sin(t*3)*.07,la=(-180,120),ra=(180,120),on=nh,bl=0);title(g,'RẼ XONG THÌ TẮT!',t,'#fff',310,108,14);[g.ell(290+i*250*2,800+((t*1.3+i*.4)%1)*240,16,24,'#6fc8ff',4) for i in range(2)]
    elif n=='cta':
        rays(g,t,'#5a2a9a','#7440bc');title(g,'RẼ LÀ PHẢI BÁO!',t,'#fff',285,112,14);title(g,'BẬT XI NHAN NHÉ',max(0,t-.6),'#ffd83a',425,108,14)
        owl(g,310,860,.95,cm,'smile' if cm<.1 else 'n',(.2,0),sin(t*4)*.03,la=(-210,100),ra=(220,0+sin(t*8)*30),bl=bl,t=t);xi(g,780,1130,1.05,0,'smile',(0,0),sin(t*6)*.08,la=(-170,-60),ra=(170,-60),on=nh)
        if t>2.2:tag(g,'GỬI NGƯỜI HAY QUÊN XI NHAN',540,570,'#e0522a',t-2.2,50)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np;tick=lambda:np.concatenate([s.beep(1500,.025),np.zeros(int(.14*s.sr)),s.beep(1100,.025)])
    skid=lambda:s.bp(s.R.normal(size=int(.7*s.sr)),1800,3200)*np.exp(-s.T(.7)*4)
    chime=lambda:np.concatenate([s.ding(1568,.18),s.ding(1318,.18),s.ding(1976,.6)])
    A('hook',.02,chime(),.22);A('hook',.4,s.pop(),.3);A('never',0,s.motor(d('never'),90,110),.22);A('never',d('never')*.4,s.boing(),.25);A('why',.2,s.pop(),.3);[A('ball',.1+k*.35,s.ding(1100+k*130,.4),.12) for k in range(8)];A('guess',.03,s.up(),.25);A('turn',0,s.motor(d('turn'),100,160),.28);A('turn',.45,s.buzz(.3,120),.2);A('brake',0,skid(),.45);A('brake',.4,s.boing(),.25);[A('brake',1+k*.35,s.pop(),.15) for k in range(6)]
    A('xi',.05,s.pop(),.3);A('xi',d('xi')*.45,s.down(),.18);A('web',d('web')*.45,s.thud(),.35);A('ask',.05,s.sw(400,900,.2),.2);A('how',.05,s.sw(400,900,.2),.2)
    for n in('fine','fine2','lane','car','acc'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(5)];A(n,d(n)*.62,s.buzz(.35,115) if n=='acc' else s.pop(),.22)
    [A('steps',d('steps')*a,s.ding(1046+130*i),.22) for i,a in enumerate((.02,.27,.52,.72))]
    for n in('keep','heart','joy','wink'):[A(n,.1+k*.667,tick(),.14 if n!='heart' else .08) for k in range(int(d(n)/.667))]
    A('behind',.05,s.ding(784,1),.2);A('on',d('on')*.45,s.beep(2200,.03),.5);A('on',d('on')*.45+.05,s.up(),.25);A('joy',.03,s.up(),.22);A('jobless',.03,s.down(),.28);A('house',0,s.motor(.8,120,70),.2);A('propose',d('propose')*.45,s.up(),.28);A('wow',.02,s.thud(),.4);A('wow',.1,s.bp(s.R.normal(size=int(.6*s.sr)),3000,9000)*np.exp(-s.T(.6)*7),.35);A('cta',.02,chime(),.2);A('cta',2.2,s.pop(),.3)
