from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
from sc_nguoc import bigcar
VOICES={'ma':(6,1.1,2),'dd':(9,1.12,-.5),'me':(1,1.0,-1)}
HEAD='PHÒNG KHÁM ĐOM ĐÓM'
FINE_TAGS=('f1','f2','car','acc')
SOFT=('why','seen','heart','sorry')
ST=Street(True,41)
def ghost(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,t=0,la=(-190,40),ra=(190,40),hat=1,helm=0,bump=0,tan=0,sweat=0):
    """anh Ma đội nón lá, quấn khăn rằn. gốc = giữa mặt"""
    c=mix('#f4f6ff','#ff7a7a',tan);g.push(x,y+sin(t*3)*8,rot,s);g.glow(0,60,330,'#bcd0ff',.35)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*110,90),p,sx*-18,c,44);g.ell(p[0],p[1],30,28,c,4)
    b=[(-150,20),(-120,-90),(0,-140),(120,-90),(150,20),(160,210)]
    for i in range(7):b.append((160-i*53,300+(34 if i%2 else -14)+sin(t*6+i)*10))
    b.append((-160,210));g.blob(b,c,7)
    if bump:[g.ell(-120+(i%5)*58+(i//5)%2*20,-108+[0,320,350,215][i//5]-(40 if i//5==0 else 0)*0,10,10,'#c0caee',3) for i in range(20) if i//5]
    for sx in(-1,1):eye(g,sx*54,-6,42 if mood!='shock' else 50,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#4a3a8a');g.glow(sx*104,46,34,'#ff6a8a',.55)
    k={'angry':.4,'sad':-.4}.get(mood,0)
    if k:[g.ln([(sx*54-26,-66+sx*k*26),(sx*54+26,-66-sx*k*26)],'#4a4a78',11) for sx in(-1,1)]
    mouth(g,0,66,62,o,mood)
    g.blob([(-140,112),(0,140),(140,112),(146,152),(0,186),(-146,152)],'#e8485a',5);[g.ln([(-112+i*37,122+10*sin((i+1)/7*pi)),(-116+i*37,156+18*sin((i+1)/7*pi))],'#ffffff',6) for i in range(7)]
    g.poly([(60,150),(112,150),(128,240),(72,234)],'#e8485a',5)
    if hat:g.poly([(-210,-74),(0,-250),(210,-74)],'#ecd08a',7);[g.ln([(-140+i*18,-100+i*0),(-140+i*18+0,-100)],'#c8a050',1) for i in range(0)];[g.ln([(-150*q,-250+q*126+18),(150*q,-250+q*126+18)],'#c8a458',4) for q in(.35,.65,.95)];g.ell(0,-76,210,17,'#d8b868',5)
    if helm:g.blob([(-162,-50),(-150,-130),(-80,-196),(0,-210),(80,-196),(150,-130),(162,-50),(80,-72),(0,-78),(-80,-72)],'#36b86a',7);g.ell(-70,-144,34,15,'#fff',0,soft=False,al=.5);g.ln([(-140,-56),(-120,90),(-20,122)],'#33343f',9);g.ln([(140,-56),(120,90),(20,122)],'#33343f',9)
    if sweat:
        for i in range(3):q=(t*1.4+i*.33)%1;g.ell(170+i*8,-60+q*130,9,15,'#6fc8ff',3)
    g.pop()
def fly(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,t=0,la=(-190,190),ra=(190,190),on=1):
    """bác sĩ Đom Đóm. gốc = giữa mặt; cái đuôi phát sáng ở dưới"""
    g.push(x,y,rot,s);f=sin(t*30)*.12
    for sx in(-1,1):g.push(sx*70,130,sx*(.35+f));g.ell(sx*130,-20,150,62,'#d8f0ff',5,soft=False,al=.6);g.pop()
    if on:g.glow(0,400,360+22*sin(t*6),'#fff27a',.8*on)
    g.ell(0,390,104,126,'#ffe84a' if on else '#8a8a5a',7);[g.ln([(-92+i*8,350+i*44),(0,372+i*44),(92-i*8,350+i*44)],'#e0b020' if on else '#6a6a44',6) for i in range(3)]
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*84,190),p,sx*-20,'#ffffff',40);g.ell(p[0],p[1],27,27,'#7a5a3a',4)
    g.blob([(-96,130),(0,110),(96,130),(126,330),(0,350),(-126,330)],'#ffffff',7);g.ln([(0,150),(0,340)],'#c8d4e4',5);g.box(26,240,66,50,8,'#ffffff',4);g.tx('+',59,284,60,'#e8263c')
    g.ln([(-52,130),(-46,230),(0,250)],'#3a4a6a',8);g.ln([(52,130),(40,230),(0,250)],'#3a4a6a',8);g.ell(0,258,20,20,'#aab4c4',4)
    for sx in(-1,1):g.ln([(sx*40,-100),(sx*70,-180),(sx*(110+8*sin(t*5)),-196)],'#5a3a24',9);g.ell(sx*(110+8*sin(t*5)),-196,17,17,'#ffe84a',4)
    g.blob([(-128,10),(-104,-84),(0,-122),(104,-84),(128,10),(96,96),(0,124),(-96,96)],'#a8744a',7)
    for sx in(-1,1):eye(g,sx*52,-14,40,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.c.new_path();g.c.arc(sx*52,-14,52,0,2*pi);g.col('#2a3a5a');g.c.set_line_width(8);g.c.stroke();g.glow(sx*92,46,28,'#ff5a4a',.5)
    k={'angry':.4,'sad':-.4}.get(mood,0);[g.ln([(sx*52-28,-84+sx*k*26),(sx*52+28,-84-sx*k*26)],'#4a2a18',12) for sx in(-1,1)]
    mouth(g,0,64,62,o,mood);g.pop()
def clinic(g,t):
    g.lin(0,0,0,1300,(0,'#1e4a5a'),(1,'#3a8a8a'));g.c.paint();g.box(90,400,330,330,20,'#141a44',10);g.ell(330,480,44,44,'#fff3c4',0);r=random.Random(5);[g.ell(110+r.random()*290,420+r.random()*280,3,3,'#fff',0,soft=False,al=.5+.5*sin(t*3+i)) for i in range(18)];g.ln([(255,400),(255,730)],'#d8c8a8',9);g.ln([(90,565),(420,565)],'#d8c8a8',9)
    g.c.rectangle(0,1240,W,H);g.lin(0,1240,0,H,(0,'#c8a078'),(1,'#7a5a44'));g.c.fill();g.c.rectangle(0,1226,W,18);g.col('#fff0d0');g.c.fill()
    for i in range(6):q=t*.4+i*1.7;g.glow(540+sin(q)*460,600+cos(q*1.3)*340,34,'#fff27a',.8)
def bed(g):g.box(60,1290,960,90,26,'#ffffff',8);g.box(60,1330,960,60,10,'#7ad0c8',6);[g.box(x,1390,40,170,8,'#aab4c4',5) for x in(110,930)]
def dark(g,fn,a=.96,c='#0a0818'):
    g.c.save();g.c.push_group();fn();p=g.c.pop_group();g.c.set_source_rgba(*hx(c,a));g.c.mask(p);g.c.restore();g.c.new_path()
def night(g,a=.55):g.c.rectangle(0,0,W,H);g.col('#070518',a);g.c.fill()
def cone(g,x,y,L=800,a=.6,c='#fff3b0',up=.28,dn=.2):
    g.c.new_path();g.c.move_to(x,y);g.c.line_to(x+L,y-L*up);g.c.line_to(x+L,y+L*dn);g.c.close_path();g.lin(x,0,x+L,0,(0,hx(c,a)),(1,hx(c,0)));g.c.fill()
def banana(g,x,y,s,hatc=False,t=0):
    g.push(x,y,0,s)
    for i in(-1,1):g.ln([(i*30,0),(i*24,-300)],'#8ab05a',46,4)
    for i,(a,l) in enumerate(((-1.2,260),(-.55,320),(0,340),(.55,320),(1.2,260))):
        g.push(0,-290,a+sin(t*2+i)*.04);g.blob([(-14,0),(-62,-l*.4),(-46,-l*.8),(0,-l),(46,-l*.8),(62,-l*.4),(14,0)],'#4aa84a',5);g.ln([(0,-10),(0,-l*.9)],'#8ad06a',7);g.pop()
    g.pop()
def bin_(g,x,y,s):g.push(x,y,0,s);g.poly([(-90,-230),(90,-230),(70,0),(-70,0)],'#3a8a5a',7);g.box(-106,-262,212,40,14,'#2f7048',6);[g.ln([(i*40,-200),(i*32,-30)],'#2f7048',10) for i in(-1,0,1)];g.pop()
def mom(g,x,y,s,o=0,mood='smile',lk=(0,0),bl=0,**k):
    person(g,x,y,s,o,who='nu',shirt='#8a5ab0',helmet=False,mood=mood,lk=lk,bl=bl,**k);g.push(x,y-376*s,0,s);g.ell(0,-128,46,36,'#2b1a22',5);g.ln([(-64,-82),(-30,-104),(14,-112)],'#d0c8d0',9);g.pop()
def frontb(g,x,y,s,on=0,o=0,mood='n',lk=(0,0),bl=0,sweat=0,back_=None):
    """Tèo ngồi xe máy nhìn từ phía trước"""
    g.shadow(x,y+6,230*s,34*s);g.push(x,y,0,s)
    if back_:back_()
    g.blob([(-84,-560),(0,-590),(84,-560),(96,-300),(-96,-300)],'#2f9be8',6);head(g,0,-670,1.05,o,mood=mood,lk=lk,bl=bl,sweat=sweat)
    g.box(-44,-190,88,196,40,'#22232c',6);[g.ln([(-34,-160+i*40),(34,-160+i*40)],'#4a4c5a',7) for i in range(4)]
    g.ln([(-190,-420),(190,-420)],'#33343f',24,4);[limb(g,(sx*76,-530),(sx*180,-424),sx*-26,'#4aaaf0',34) for sx in(-1,1)];[g.ell(sx*184,-420,26,26,SK,4) for sx in(-1,1)]
    g.blob([(-130,-440),(0,-480),(130,-440),(120,-240),(60,-130),(-60,-130),(-120,-240)],'#e8453c',8)
    g.ell(0,-370,66,56,'#fff6c8' if on else '#5a5a68',7)
    if on:g.glow(0,-370,190+300*(on-.5),'#fff3a0',.9)
    [g.ell(sx*92,-300,24,18,'#ffb04a',4) for sx in(-1,1)];g.pop()
def nroad(g,t,off=0):
    g.lin(0,0,0,900,(0,'#0a0a2c'),(1,'#2a2a5a'));g.c.paint();r=random.Random(9);[g.ell(r.random()*W,r.random()*700,3,3,'#fff',0,soft=False,al=.5) for _ in range(50)];g.ell(860,330,70,70,'#fff3c4',0)
    g.c.rectangle(0,880,W,H);g.col('#1e3a34');g.c.fill();g.poly([(470,880),(610,880),(1180,1920),(-100,1920)],'#34344e',0,soft=False)
    for i in range(7):q=((i/7+off)%1)**2;y=880+q*1040;w=6+q*26;g.poly([(540-w/2,y),(540+w/2,y),(540+w*.7,y+20+q*110),(540-w*.7,y+20+q*110)],'#e8e0c0',0,soft=False)
def draw(g,n,t,d,T,o):
    te,ma,dd,me=(o(k) for k in('teo','ma','dd','me'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#1c1648','#2c2268');title(g,'CON MA',t,'#fff',312,150,18);title(g,'BỊ… HÙ!',max(0,t-.35),'#ffd83a',470,170,18)
        ghost(g,540+sin(t*34)*7,960,1.65,ma,'shock',(sin(t*5)*.5,0),sin(t*9)*.05,t=t,la=(-150,-20+sin(t*16)*16),ra=(150,-20-sin(t*16)*16),sweat=1);heart(g,850,720,1.5*(1+.3*max(0,sin(t*12))));heart(g,230,1130,1.0*(1+.3*max(0,sin(t*12+1))))
    elif n=='clinic':
        clinic(g,t);bed(g);ghost(g,770,1060,1.05,0,'sad',(-.8,-.2),t=t,bl=bl);fly(g,320,760,1.15,dd,'n',(.7,.2),sin(t*3)*.03,bl=bl,t=t,ra=(250,110+sin(t*8)*20));tag(g,'PHÒNG KHÁM ĐOM ĐÓM',540,300,'#1b8a7a',t,66)
    elif n in('shadow','scare'):
        ST.draw(g,300,t);night(g,.5)
        if n=='shadow':
            x=-400+(t/d)*1900;dark(g,lambda:ride(g,x,0,T*20));[g.ell(x+30+i*46,820,9,9,'#ff5a5a',0,soft=False) for i in range(0)]
            ghost(g,830,700,.8,ma,'shock',(-.9 if x<700 else .8,.5),t=t,la=(-140,-40),ra=(140,-40),hat=1);title(g,'BÓNG ĐEN?!',t,'#fff',330,130,16);[g.tx('?',x-60+i*70,740-20*sin(t*6+i),100,'#ffd83a',ol=9) for i in range(3)]
        elif t<d*.52:
            q=ease(t/(d*.4));ghost(g,540,1040-q*150,1.7,ma,'angry',(0,0),0,t=t,la=(-230,-90+sin(t*14)*20),ra=(230,-90-sin(t*14)*20));title(g,'HÙ… Ù… Ù…!',t,'#b8a8ff',330,140,16)
        else:
            u=t-d*.52;k=ease(u/.3);dark(g,lambda:frontb(g,430,1620,1.1+k*.35));[g.ell(430+sx*60,640-k*250+60,1,1,'#fff',0) for sx in(-1,1)]
            ghost(g,840+k*30,560+20*sin(t*30),.85,ma,'shock',(-.6,.5),.35,t=t,la=(-150,-120),ra=(150,-120),sweat=1);title(g,'VÈOOO!!!',u,'#ff5a60',330,170,18)
    elif n=='beam':
        ST.draw(g,300,t);night(g,.6);q=ease((t-.5)/.5);dark(g,lambda:ride(g,790,0,0,s=1.05,y=1310),.97)
        if q>0:g.c.new_path();g.c.move_to(330,960);g.c.line_to(1100,700);g.c.line_to(1100,1330);g.c.close_path();g.lin(330,0,1100,0,(0,hx('#fff27a',.8*q)),(1,hx('#fff27a',.3*q)));g.c.fill()
        fly(g,270,560,1.0,dd,'angry' if q else 'n',(.7,.5),-.25*q,t=t,on=max(.01,q),bl=bl,ra=(240,100));title(g,'BẬT ĐÈN SOI!',max(0,t-.4),'#ffd83a',300,120,16)
    elif n=='reveal':
        ST.draw(g,300,t);night(g,.3);g.glow(560,900,560,'#fff27a',.6);ride(g,560,0,0,'shock' if t<d*.6 else 'smile',(-.3,-.4),s=1.35,y=1390);fly(g,190,520,.62,dd,'shock',(.7,.6),0,t=t);ghost(g,900,560,.62,0,'shock',(-.5,.7),t=t);title(g,'LÀ ANH TÈO!',t,'#fff',300,124,16)
        if t>d*.55:tag(g,'KHÔNG BẬT ĐÈN',560,430,'#e8263c',t-d*.55,64)
    elif n=='boast':
        ST.draw(g,T*600,t);night(g,.35);ride(g,540,te,T*18,'sly' if t<d*.55 else 'n',(.5,0),s=1.35,y=1390+sin(t*25)*3,bl=1 if t>d*.55 else 0,rh=None);title(g,'TỐN ĐIỆN LẮM!' if t<d*.5 else 'NHẮM MẮT CŨNG ĐI!',t if t<d*.5 else t-d*.5,'#ffd83a',310,110,15)
    elif n=='banana':
        ST.draw(g,900,t);night(g,.35)
        if t<d*.52:banana(g,820,1330,1.5,t=t);person(g,330,1400,1.3,0,mood='smile',lk=(.7,-.2),bl=0,rh=(150,-150+sin(t*13)*26),lh=(-80,30));bubble(g,430,560,560,190,back(t/.3),(-60,190));g.tx('CHÁU CHÀO CHÚ BA!',0,22,58,'#1b6ab0',maxw=510);g.pop()
        else:
            u=t-d*.52;bin_(g,800,1370,1.5);person(g,350,1420,1.3,0,mood='sad',lk=(.7,.3),lean=.3+.08*sin(t*7),lh=(20,20),rh=(60,20));bubble(g,470,560,600,190,back(u/.3),(-60,190));g.tx('XIN LỖI ANH NHÉ!',0,22,62,'#c8561a',maxw=540);g.pop()
        ghost(g,930,470,.4,ma,'smile',(-.5,.7),t=t)
    elif n=='silent':
        ST.draw(g,900,t);night(g,.2);banana(g,860,1330,1.3,t=t);person(g,400,1560,1.75,te,mood='n' if te else 'shock',lk=(.7,-.3),lh=(-80,30),rh=(158,-170+sin(t*12)*10),bl=bl);title(g,'CHÚ BA… CHUỐI!',max(0,t-d*.3),'#ffd83a',320,112,15)
    elif n=='rule':
        g.lin(0,0,0,H,(0,'#1a1a52'),(1,'#5a3a8a'));g.c.paint();g.push(620,740,0,back(t/.35));g.ell(0,0,330,330,'#fff7e6',14,soft=False);g.c.new_path();g.c.move_to(0,0);g.c.arc(0,0,300,pi/2,1.5*pi);g.c.close_path();g.col('#2a2a6a');g.c.fill();g.c.new_path();g.c.arc(0,0,300,-pi/2,pi/2);g.col('#4a3a9a');g.c.fill()
        for i in range(12):a=i*pi/6;g.ln([(sin(a)*272,-cos(a)*272),(sin(a)*294,-cos(a)*294)],'#fff',12)
        g.tx('12',0,-206,60);g.tx('6',0,254,76,'#ffd83a');g.tx('ĐÊM',0,-90,70,'#b8a8ff');a=(clamp(t/(d*.75))*12+6)*pi/6;g.ln([(0,0),(sin(a)*180,-cos(a)*180)],'#ff5a60',22,4);g.ln([(0,0),(sin(a*12)*240,-cos(a*12)*240)],'#fff',11,3);g.ell(0,0,24,24,'#ffd83a',5);g.pop()
        title(g,'18 GIỜ → 6 GIỜ SÁNG',t,'#ffd83a',300,96,14);fly(g,150,960,.62,dd,'n',(.6,-.4),0,bl=bl,t=t,ra=(210,40+sin(t*8)*26));tag(g,'PHẢI BẬT ĐÈN XE',600,1270,'#1fa050',t-d*.55,84) if t>d*.55 else None
    elif n=='rain':
        ST.draw(g,T*300,t);night(g,.35);k=int(clamp(t/d*3,0,2.9));cone(g,760,920,700,.65);ride(g,470,0,T*12,'n',(.6,0),s=1.2,y=1350)
        if k==0:
            r=random.Random(3)
            for i in range(90):q=(t*1.6+r.random())%1;x=r.random()*1200-40;g.ln([(x-q*60,q*1500),(x-q*60-12,q*1500+56)],'#a8d8ff',5)
        else:
            for i in range(9):cloud(g,(i*190+t*60)%1400-150,560+(i%4)*220,2.4,'#dfe6f2' if k==1 else '#b09a80',.42)
        title(g,('MƯA TO','SƯƠNG MÙ','KHÓI BỤI')[k],t-k*d/3,'#fff',310,140,16);tag(g,'CŨNG PHẢI BẬT ĐÈN',540,450,'#1fa050',t-.3,60) if t>.3 else None;fly(g,170,640,.5,dd,'n',(.6,.4),0,t=t)
    elif n=='ask':
        clinic(g,t);person(g,540,1650,2.0,te,mood='sad' if te<.1 else 'n',lk=(-.4,-.6),lh=(-110,-50),rh=(110,-50),sweat=t,bl=bl);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',300,104,15)
    elif n in('f1','f2','car','acc'):
        rays(g,t,*{'f1':('#1b4a8a','#2a62aa'),'f2':('#5a2a8a','#7440aa'),'car':('#1b7a6a','#2a9a86'),'acc':('#a81a3a','#c83450')}[n])
        a={'f1':('XE MÁY KHÔNG BẬT ĐÈN','từ 18 giờ đến 6 giờ sáng hôm sau','200–400 NGHÌN','NGHỊ ĐỊNH 168/2024'),'f2':('XE MÁY HƯ ĐÈN CHIẾU SÁNG','không có đèn, hoặc đèn không sáng','400–600 NGHÌN','SỬA ĐÈN RẺ HƠN NHIỀU!'),'car':('Ô TÔ KHÔNG BẬT ĐÈN','từ 18 giờ đến 6 giờ sáng hôm sau','800K – 1 CỦ','NGHỊ ĐỊNH 168/2024'),'acc':('KHÔNG BẬT ĐÈN, GÂY TAI NẠN','áp dụng cho xe máy','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.6,{'f1':'#0e2a5a','f2':'#32104e','car':'#0a4a40','acc':'#5a0a1e'}[n],560);fly(g,240,1040,.7,dd,'angry' if n=='acc' else 'n',(.6,-.4),sin(t*4)*.03,bl=bl,t=t,ra=(230,60+sin(t*9)*30))
        if n=='f1':dark(g,lambda:ride(g,760,0,0,s=.8,y=1390),.85)
        elif n=='f2':
            g.push(760,1160,sin(t*4)*.05,1.7);g.ell(0,0,110,100,'#c9d2de',8);g.ell(0,0,84,76,'#5a5a68' if int(t*7)%5 else '#fff6c8',6);[eye(g,sx*32,-8,20,(0,.3),0,0,'dizzy') for sx in(-1,1)];mouth(g,0,38,34,0,'sad');g.push(70,-66,.5);g.box(-44,-13,88,26,12,'#ffd8b0',4);g.pop();g.pop()
        elif n=='car':bigcar(g,740,1400,.85,'#5a8ae0',0)
        else:
            for i in range(12):lost=i>=2 and t>d*.62;heart(g,600+(i%4)*110,1040+(i//4)*105+(ease((t-d*.62)/.5)*30 if lost else 0),.95,'#ff3b55' if not lost else '#6a4a5a')
    elif n=='goose':
        clinic(g,t);bed(g);ghost(g,540+sin(t*50)*6,850,1.75,ma,'shock',(0,0),0,t=t,la=(-120,90),ra=(120,90),bump=1);title(g,'MA NỔI DA GÀ!',t,'#ffd83a',310,124,16)
        for i in range(3):g.push(200+i*340,1180+sin(t*9+i)*14,0,.7);g.blob([(-60,0),(-40,-60),(20,-70),(60,-20),(40,40),(-30,44)],'#ffffff',5);g.ell(36,-60,30,28,'#ffffff',4);g.poly([(62,-62),(90,-52),(62,-44)],'#ffb02e',3);g.ell(44,-66,5,5,'#222',0);g.poly([(20,-84),(30,-104),(40,-86),(52,-100),(54,-80)],'#e8263c',3);g.pop()
    elif n=='pha':
        nroad(g,t,t*.5);q=ease((t-d*.45)/.25);frontb(g,540,1560,1.3,q*1.4,te,'sly',(0,0),bl=bl)
        if q>0:rr=q*900;g.glow(540,1080,rr+200,'#fffbe0',.75*q)
        title(g,'BẬT ĐÈN PHA!',t,'#ffd83a',300,124,16)
    elif n=='burn':
        g.lin(0,0,0,H,(0,'#fff6c0'),(1,'#ffd05a'));g.c.paint();g.glow(-60,900,900,'#ffffff',1);ghost(g,570,880,1.75,ma,'shock' if ma<.1 else 'sad',(-.2,.2),.06*sin(t*20),t=t,la=(-150,-50),ra=(150,-60),tan=ease(t/(d*.6))*.75,bl=1 if t%.5<.2 else 0);[smoke(g,430+i*150,640,t+i*.2,4) for i in range(3)];title(g,'CHÓI QUÁ!!!',t,'#e8263c',310,150,16)
    elif n=='low':
        ST.draw(g,600,t);night(g,.5);a=t>d*.5
        cone(g,430,960,640,.65 if not a else .55,up=.3 if not a else -.02,dn=.18 if not a else .42);ride(g,250,0,0,'n',(.6,0),s=.85,y=1330);g.push(W,0);g.c.scale(-1,1);ride(g,200,0,0,'shock' if not a else 'smile',(.6,0),who='nu',s=.85,col='#8a5ae0',y=1330);g.pop()
        title(g,'CHIẾU XA: CHÓI!' if not a else 'CHIẾU GẦN: ĐÚNG!',t-d*.5 if a else t,'#ff6a60' if not a else '#5af08a',310,106,15);tag(g,'GẶP XE NGƯỢC CHIỀU',540,440,'#1b6ab0',t,58);fly(g,540,640,.5,dd,'n',(0,.5),0,t=t,bl=bl)
    elif n=='why':
        nroad(g,t);person(g,400,1580,1.75,te,mood='n',lk=(.6,-.4),lh=(-80,40),rh=(80,40),bl=bl);fly(g,880,560,.7,0,'n',(-.6,.3),0,t=t,bl=bl)
    elif n=='seen':
        nroad(g,t);a=t>d*.5
        if not a:frontb(g,540,1500,1.0,.6,0,'n',(0,.2),bl=bl);title(g,'ĐỂ ANH THẤY ĐƯỜNG',t,'#fff',330,92,14)
        else:
            u=t-d*.5;[(g.glow(540,1000,130+k*90,'#fff3a0',.35),) for k in range(3)];frontb(g,540,1290,.5,.7);[(person(g,x,1590,.92,0,who=w,helmet=False,mood='smile',lk=(lx,-.4),shirt=c,bl=bl)) for x,w,c,lx in((170,'nu','#ff7fae',.6),(900,'teo','#36a06a',-.6))]
            title(g,'ĐỂ NGƯỜI KHÁC',u,'#fff',320,100,14);title(g,'NHÌN THẤY ANH',max(0,u-.4),'#ffd83a',440,110,14)
        fly(g,900 if not a else 880,640 if not a else 660,.5,dd,'n',(-.4,.4),0,t=t,bl=bl)
    elif n in('heart','sorry'):
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#5a3a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)];g.c.rectangle(0,1240,W,H);g.col('#2a3a3a');g.c.fill()
        g.box(560,620,560,640,8,'#8a6a54',8);g.poly([(500,650),(640,470),(1180,470),(1180,650)],'#a8483a',8);g.box(650,800,250,450,8,'#ffd88a',9);g.glow(775,1000,420,'#ffc860',.6);g.box(640,1240,280,30,6,'#a89888',5)
        if n=='heart':
            q=ease(t/d);x=130+q*110;g.glow(x,1130,90+q*230,'#fff3a0',.95);g.ell(x,1130,12+q*16,12+q*16,'#ffffff',0,soft=False)
            if q>.3:dark(g,lambda:ride(g,x-190*q,0,0,s=.5*q+.2,y=1130+190*q),.75)
            mom(g,775,1420,1.35,me,'smile' if q>.5 and me<.1 else 'n',(-.7,0),bl=bl,lh=(-60,20),rh=(60,20));title(g,'MẸ CHỜ ĐÈN XE CON',max(0,t-d*.4),'#ffd83a',330,92,14) if t>d*.4 else None
        else:mom(g,800,1420,1.3,0,'smile',(-.6,0),lh=(-150,-40));person(g,380,1450,1.35,te,helmet=False,mood='sad' if t<d*.5 else 'n',lk=(.6,0),rh=(130,-40),lh=(-70,30),bl=bl);heart(g,590,860,1.5*(1+.08*sin(t*6))*back(t/.4))
    elif n=='lit':
        ST.draw(g,T*700,t);night(g,.3);g.glow(850,1000,560,'#fff3a0',.6);cone(g,730,940,760,.8);ride(g,430,te,T*18,'smile',(.5,0),s=1.3,y=1390+sin(t*25)*3);title(g,'SÁNG ĐẸP QUÁ!',t,'#ffd83a',310,124,16);[star(g,760+i*70,860+((i*83)%240),26*abs(sin(t*4+i))+.5,'#fff27a',3,t) for i in range(5)]
    elif n=='mirror':
        g.lin(0,0,0,H,(0,'#141440'),(1,'#2a2a5a'));g.c.paint();q=back(t/.35);g.push(540,800,0,q);g.ln([(0,330),(-60,700)],'#5a6070',40,6);g.ell(0,0,470,350,'#2a2c3a',10);g.c.save();g.c.scale(430,310);g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip();g.lin(0,-310,0,310,(0,'#3a4a8a'),(1,'#7a6aa8'));g.c.paint()
        gx=ease((t-d*.35)/.6);ghost(g,205,40+(1-gx)*420,.95,0,'smile' if t>d*.75 else 'n',(-.3,0),t=t,ra=(170,-60+sin(t*12)*30));head(g,-170,90,1.75,te,(.6 if t>d*.4 else 0,-.1),'shock' if t>d*.45 else 'n');g.poly([(-300,-280),(-200,-300),(-420,60),(-440,-40)],hx('#ffffff',.25),0,soft=False);g.c.restore();g.pop();title(g,'AI NGỒI SAU?',max(0,t-d*.4),'#ff6a60',330,124,16) if t>d*.4 else None
    elif n in('behind','helmet','run'):
        ST.draw(g,{'behind':T*500,'run':T*1700}.get(n,400),t);night(g,.25);n!='helmet' and cone(g,770,930,700,.75)
        if n=='behind':ghost(g,300,900,.95,ma,'smile' if ma<.1 else 'n',(.6,0),t=t,la=(-170,-90+sin(t*13)*30),ra=(150,90));ride(g,560,0,T*16,'shock',(-.8,-.1),s=1.2,y=1380);title(g,'ĐI NHỜ 3 ĐÊM RỒI!',t,'#ffd83a',310,100,15)
        elif n=='run':dash(g,t,20);x=600+sin(t*7)*40;ghost(g,x-330,860+sin(t*20)*14,.9,0,'shock',(.6,0),-.35,t=t,la=(-230,-40),ra=(200,30));ride(g,x,te,T*30,'shock',(.2,-.4),tilt=-.16+sin(t*20)*.02,s=1.2,y=1380,sweat=t);smoke(g,x-330,1320,t,7);title(g,'CÓ MA!!!',t,'#ff5a60',330,180,18)
        else:
            q=ease((t-.3)/.5);ghost(g,400,850,1.35,ma,'n',(0,.1),sin(t*3)*.03,t=t,hat=0,helm=q>.6,la=(-120,110) if q>.6 else(-160,-90),ra=(120,110) if q>.6 else(160,-90),bl=bl)
            if q<=.6:g.push(400,500+q*180);g.blob([(-218,0),(-200,-110),(-100,-190),(0,-206),(100,-190),(200,-110),(218,0),(100,-24),(-100,-24)],'#36b86a',7);g.pop()
            person(g,860,1440,1.05,0,mood='shock',lk=(-.8,-.3),lh=(-60,-40),rh=(60,-40),sweat=t);title(g,'AN TOÀN LÀ TRÊN HẾT!',max(0,t-d*.4),'#ffd83a',310,86,14) if t>d*.4 else None
    elif n=='cta':
        rays(g,t,'#1c1648','#2c2268');title(g,'TRỜI TỐI RỒI',t,'#fff',285,110,14);title(g,'BẬT ĐÈN LÊN!',max(0,t-.6),'#ffd83a',425,128,15)
        fly(g,290,830,.95,dd,'smile' if dd<.1 else 'n',(.2,0),sin(t*4)*.03,bl=bl,t=t,ra=(230,60+sin(t*8)*36));ghost(g,790,950,1.1,0,'smile',(0,0),sin(t*4)*.06,t=t,hat=0,helm=1,ra=(200,-60+sin(t*9)*40))
        if t>2.0:tag(g,'GỬI NGƯỜI HAY QUÊN BẬT ĐÈN',540,560,'#e0522a',t-2.0,50)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    boo=lambda:s.sw(260,520,.5,1)+s.sw(265,300,.5,1)*.6
    A('hook',.02,s.thud(),.45);A('hook',.35,boo(),.25);[A('hook',.6+k*.55,s.sw(90,50,.14),.5) for k in range(5)];A('clinic',.02,s.ding(1318),.28);A('shadow',.1,s.motor(d('shadow')-.2,80,150),.35);A('scare',.05,boo(),.3);A('scare',d('scare')*.52,s.motor(d('scare')*.45,120,200),.4);A('scare',d('scare')*.52,s.thud(),.5)
    A('beam',.45,s.ding(1760),.3);A('beam',.45,s.whoosh(.5,600,3000),.35);A('reveal',.03,s.thud(),.45);A('reveal',d('reveal')*.55,s.buzz(),.18);A('boast',0,s.motor(d('boast'),95,110),.18);A('banana',.05,s.pop(),.3);A('banana',d('banana')*.52,s.boing(),.3);A('silent',.05,s.down(),.22);A('rule',.05,s.ding(880),.22);[A('rule',.3+k*.3,s.beep(1500,.03),.14) for k in range(9)];A('rule',d('rule')*.55,s.pop(),.3)
    [A('rain',d('rain')*k/3,s.whoosh(.6,800,5000),.35) for k in range(3)];A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2','car','acc'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('acc',d('acc')*.62,s.down(),.2);[A('goose',.1+k*.35,s.boing(),.18) for k in range(5)];A('pha',d('pha')*.45,s.up(),.28);A('burn',.02,s.whoosh(.7,2000,7000),.4);A('low',.05,s.buzz(.25),.14);A('low',d('low')*.5,s.ding(1318),.28);A('seen',d('seen')*.5,s.ding(1046),.2);[A('heart',.3+k*.95,s.sw(90,50,.16),.35) for k in range(5)]
    A('lit',.02,s.up(),.25);A('mirror',.03,s.pop(),.25);A('mirror',d('mirror')*.4,boo(),.25);A('behind',.03,s.thud(),.4);A('run',.02,s.motor(d('run'),130,230),.35);A('run',.05,s.horn(.5),.2);A('helmet',.7,s.shutter(),.4);A('helmet',.02,s.boing(),.2);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
