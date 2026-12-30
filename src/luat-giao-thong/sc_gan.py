from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
from sc_nguoc import bigcar
VOICES={'dai':(3,1.12,0),'hau':(2,1.12,2),'bac':(9,1.05,-1.5)}
HEAD='ĐƯỜNG DÂY NÓNG TÌNH YÊU'
FINE_TAGS=('f1','f2','f3','f4','d1','d2')
SOFT=('truck','save','heart')
DY=Street(False,91)
RD=GY+70
def studio(g,t,y0=0):
    g.lin(0,0,0,H,(0,'#ff9ac0'),(1,'#b04a9a'));g.c.paint()
    for a in range(9):
        for b in range(12):g.box(a*130-20+(b%2)*0,b*130-10,118,118,16,'#ffa8ca' if (a+b)%2 else '#f58ab4',0,soft=False)
    for i in range(7):q=(t*.12+i/7)%1;heart(g,90+i*150,1250-q*1100,.6+.3*sin(i),hx('#ffffff',.5),0)
def onair(g,x,y,s,t):
    on=int(t*2.5)%2;g.push(x,y,0,s);g.box(-190,-60,380,120,24,'#2a1a3a',7);g.box(-172,-44,344,88,16,'#ff3050' if on else '#8a1a30',0);g.tx('ĐANG LÊN SÓNG',0,16,42,'#fff',maxw=310)
    if on:g.glow(0,0,280,'#ff3050',.35)
    g.pop()
def dai(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-300,120),ra=(300,120),bl=0,t=0,phone=0,c='#28b8b0'):
    """chị Đài: máy ra-đi-ô cổ. gốc = giữa mặt"""
    g.shadow(x,y+262*s,280*s,30*s);g.push(x,y,rot,s)
    g.ln([(150,-170),(250,-370)],'#c9d2de',11,3);g.ell(252,-376,17,17,'#ff5a8a',4);g.c.new_path();g.c.arc(0,-150,130,pi,2*pi);g.col(dk(c,.6));g.c.set_line_width(42);g.c.stroke_preserve();g.col('#7a4a2a');g.c.set_line_width(30);g.c.stroke()
    limb(g,(-222,60),la,24,'#ffd8e6',30);[g.box(sx*130-36,176,72,60,14,'#5a3420',5) for sx in(-1,1)]
    g.box(-240,-172,480,364,70,c,9);g.box(-218,-150,436,70,34,'#fff0c8',5);[g.ln([(-190+i*32,-130),(-190+i*32,-104 if i%3 else -94)],'#8a5a3a',5) for i in range(13)];q=-150+150*(1+sin(t*1.7));g.ln([(q,-144),(q,-88)],'#e8263c',9)
    for sx in(-1,1):
        g.ell(sx*172,70,56,56,'#22304a',6);r=36+10*o;g.ell(sx*172,70,r,r,'#3a4e74',4);g.ell(sx*172,70,14,14,'#ff8ab0',0)
        eye(g,sx*52,10,43,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#6a3a9a');[g.ln([(sx*(80+k*8),-10-k*14),(sx*(106+k*6),-24-k*20)],'#22182e',7) for k in(0,1)]
        k={'angry':.4,'sad':-.4}.get(mood,0);g.ln([(sx*52-28,-50+sx*k*20),(sx*52+28,-50-sx*k*20)],'#5a2a3a',9);g.glow(sx*104,64,30,'#ff5a8a',.6)
    mouth(g,0,104,70,o,mood,'#e0244f')
    g.poly([(-190,-176),(-250,-216),(-250,-130)],'#ff5a8a',5);g.poly([(-190,-176),(-130,-216),(-130,-130)],'#ff5a8a',5);g.ell(-190,-174,18,18,'#ffb0cc',4)
    limb(g,(222,60),ra,-24,'#ffd8e6',30)
    if phone:g.push(ra[0],ra[1],-.35);g.blob([(-34,-104),(24,-104),(30,-60),(4,-40),(4,40),(30,60),(24,104),(-34,104),(-50,0)],'#e8263c',6);g.pop()
    for p in(la,ra):g.ell(p[0],p[1],30,30,'#ffffff',5)
    g.pop()
def desk(g,y,t):
    g.box(-60,y,1200,700,0,'#7a3a8a',9);g.box(-60,y-26,1200,54,10,'#a05ab0',7);[g.box(150+i*78,y+70+(0 if i%2 else 14)*sin(t*6+i),46,60,10,['#ffd83a','#ff5a8a','#5ad0ff','#7af08a'][i%4],4) for i in range(10)]
def hau(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,t=0,brake=0,arms=1,la=(-160,110),ra=(160,110),bowc='#ffd83a'):
    """em Đèn Hậu: đèn đỏ sau xe. gốc = giữa mặt"""
    if brake:g.glow(x,y,330*s,'#ff2030',.8)
    g.push(x,y,rot,s)
    if arms:limb(g,(-110,60),la,16,'#c9d2de',22);limb(g,(110,60),ra,-16,'#c9d2de',22);[g.ell(p[0],p[1],24,24,'#ffffff',4) for p in(la,ra)]
    g.box(-150,-126,300,252,90,'#c9d2de',8);c='#ff4a5a' if brake else '#e8344a';g.box(-126,-104,252,208,76,c,6);[g.ln([(-104+i*42,-86),(-104+i*42,86)],hx('#ffffff',.13),7) for i in range(6)];g.ell(-60,-74,40,13,'#ffffff',0,soft=False,al=.6)
    for sx in(-1,1):
        eye(g,sx*46,-14,35,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#5a2a1a');[g.ln([(sx*(68+k*8),-32-k*12),(sx*(92+k*4),-46-k*18)],'#2a1020',7) for k in(0,1)]
        k={'angry':.4,'sad':-.4}.get(mood,0);g.ln([(sx*46-22,-62+sx*k*20),(sx*46+22,-62-sx*k*20)],'#6a0a1a',8);g.glow(sx*88,30,24,'#ffb0b0',.8)
    mouth(g,0,48,52,o,mood,'#ff9ab8');g.poly([(70,-128),(16,-166),(20,-96)],bowc,5);g.poly([(70,-128),(124,-166),(120,-96)],bowc,5);g.ell(70,-128,16,16,li(bowc,.4),4);g.pop()
def van(g,x,y,s,a=0,ho=0,hm='n',hlk=(-.6,0),brake=0,t=0,bl=0,sign='ĐANG GIẬN',sign2='ĐỪNG LẠI GẦN!',hs=.62,hrot=0,c='#3a9ae0'):
    """xe tải nhỏ chạy sang phải; đuôi xe ở x-360s, em Đèn Hậu gắn ở đuôi"""
    g.shadow(x,y+5,400*s,36*s);g.push(x,y,0,s);[wheel(g,q,-64,66,a) for q in(-200,250)]
    g.box(-340,-150,680,60,14,'#4a5060',6);g.box(-350,-520,470,390,20,'#fff3dc',8);[g.ln([(-300+i*64,-506),(-300+i*64,-146)],'#ecd9b0',5) for i in range(7)];g.tx(sign,-40,-380,58,'#e8263c',maxw=280);g.tx(sign2,-40,-300,58,'#3a2a50',maxw=280)
    g.blob([(130,-120),(130,-440),(200,-450),(270,-430),(330,-280),(352,-230),(356,-120)],c,8);g.blob([(196,-400),(256,-396),(306,-272),(196,-272)],'#a8dcf2',5);g.ell(344,-170,15,28,'#fff9d0',4);[wheel(g,q,-64,66,a) for q in(-200,250)];g.pop()
    hau(g,x-352*s,y-250*s,hs*s*1.35,ho,hm,hlk,hrot,bl,t,brake,arms=1)
def road(g,off,t,rain=0):
    DY.draw(g,off,t)
    if rain:
        g.c.rectangle(0,0,W,H);g.col('#1a2a4a',.45);g.c.fill();r=random.Random(4)
        for i in range(70):q=(r.random()+t*1.7*(.8+r.random()*.4))%1;xx=r.random()*1300-60-q*180;g.ln([(xx,q*1500),(xx-14,q*1500+58)],hx('#bfe4ff',.75),5)
        [g.ell(120+i*210,1395+(i%2)*50,90,14,hx('#a8d0f0',.4),0,soft=False) for i in range(5)]
def split(g,top,bot,t):
    k=ease(t/.25)
    g.c.save();g.c.new_path();g.c.move_to(-40,-40);g.c.line_to(1120,-40);g.c.line_to(1120,790);g.c.line_to(-40,870);g.c.close_path();g.c.clip();top();g.c.restore()
    g.c.save();g.c.translate(0,(1-k)*600);g.c.new_path();g.c.move_to(-40,870);g.c.line_to(1120,790);g.c.line_to(1120,H+40);g.c.line_to(-40,H+40);g.c.close_path();g.c.clip();bot();g.c.restore();g.ln([(-40,870+(1-k)*600),(1120,790+(1-k)*600)],'#ffffff',20,4)
def phone_(g,x,y,s,r=0,c='#e8263c'):g.push(x,y,r,s);g.blob([(-34,-104),(24,-104),(30,-60),(4,-40),(4,40),(30,60),(24,104),(-34,104),(-50,0)],c,6);g.pop()
def bacx(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,**k):
    person(g,x,y,s,o,who='teo',shirt='#4a8a5a',helmet=False,mood=mood,lk=lk,bl=bl,**k);g.push(x,y-376*s,0,s);g.blob([(-104,-40),(-96,-112),(0,-140),(96,-112),(104,-40),(0,-62)],'#8a5a30',6);g.blob([(20,-56),(120,-52),(152,-30),(100,-26),(20,-36)],'#6a4220',5)
    g.blob([(-46,44),(-20,28),(6,36),(32,28),(58,44),(30,48),(6,44),(-18,48)],'#4a3a34',3);g.pop();g.box(x-60*s,y-215*s,120*s,10*s,0,'#4a8a5a',0) if 0 else None
def kid(g,x,y,s,o=0,mood='smile',lk=(0,0),bl=0,bag=0,**k):
    if bag:g.box(x-84*s,y-272*s,168*s,150*s,30*s,'#e8453c',6)
    person(g,x,y,s,o,who='teo',shirt='#ffb52e' if not bag else '#ffffff',helmet=False,mood=mood,lk=lk,bl=bl,**k)
def ball(g,x,y,r,a):g.push(x,y,a);g.ell(0,0,r,r,'#ff5a5a',6);[g.poly([(0,0),(cos(k*2.1)*r*.95,sin(k*2.1)*r*.95),(cos(k*2.1+.7)*r*.95,sin(k*2.1+.7)*r*.95)],'#ffffff',0,soft=False) for k in range(3)];g.pop()
def ruler(g,x0,x1,y,s_,k=1,c='#ffd83a',sz=86):
    x1=x0+(x1-x0)*k;g.ln([(x0,y),(x1,y)],c,16,5);[g.ln([(x,y-34),(x,y+34)],c,16,5) for x in(x0,x1)];n=int((x1-x0)/46);[g.ln([(x0+i*46,y),(x0+i*46,y-20)],c,7,2) for i in range(1,n+1)]
    if k>.6:g.tx(s_,(x0+x1)/2,y-58,sz,'#ffffff',F1,12)
def topcar(g,x,y,c,k=1):  # nhìn từ trên, chạy sang phải
    g.push(x,y,0,k);[g.box(a,b,46,20,6,'#22232c',0) for a in(-74,34) for b in(-66,46)];g.box(-110,-56,220,112,34,c,6);g.box(14,-44,44,88,14,'#a8dcf2',4);g.box(-84,-40,30,80,10,'#a8dcf2',4);[g.ell(106,b,9,14,'#fff9d0',3) for b in(-34,34)];g.pop()
def lane(g,y,h=220):g.box(-60,y-h/2,1200,h,0,'#565b6c',7);[g.c.rectangle(a,y+h/2-26,70,9) or (g.col('#fff'),g.c.fill()) for a in range(-20,1100,130)]
def spd(g,x,y,v,k=1,s=1):g.push(x,y,0,k*s);g.ell(0,0,86,86,'#2a6ae8',7);g.tx(v,0,14,74,'#fff',F3);g.tx('KM/GIỜ',0,48,25,'#fff');g.pop()
def draw(g,n,t,d,T,o):
    te,da,ha,ba,nu=(o(k) for k in('teo','dai','hau','bac','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        studio(g,t);j=sin(t*45)*5*(t%1<.4);dai(g,540,950+j,1.35,da,'smile' if da<.1 else 'n',(0,0),sin(t*4)*.03,la=(-300,-20+sin(t*9)*26),ra=(262,-10),bl=bl,t=t,phone=1);desk(g,1290,t);[heart(g,150+i*195,1200-((t*260+i*170)%700),.9,'#ff3b6a') for i in range(5)] if 0 else None
        title(g,'AI ĐANG BỊ',t,'#fff',290,112,16);title(g,'BÁM ĐUÔI?!',max(0,t-.4),'#ffd83a',468,156,18);[heart(g,90+sx*900,700+40*sin(t*5+sx),1.3,'#ff3b6a') for sx in(0,1)]
    elif n=='call':
        def a():studio(g,t);dai(g,540,560,.95,0,'shock',(0,.6),0,la=(-280,60),ra=(262,0),t=t,phone=1);
        def b():road(g,T*500,t);g.push(0,0);van(g,790,1400,.95,T*9,ha,'sad' if ha<.1 else 'n',(-.3,-.4),t=t,bl=bl,hs=.9);g.pop();ride(g,170,0,T*9,'smile',lk=(.8,0),y=1420,s=.78)
        split(g,a,b,t);title(g,'NGÀY NÀO CŨNG BÁM!',t,'#ffd83a',300,96,15)
    elif n=='flower':
        studio(g,t);dai(g,540,960,1.35,da,'sly',(sin(t*3)*.4,0),0,la=(-300,40),ra=(290,-60),bl=bl,t=t);desk(g,1290,t);x,y=540+290*1.35,960-60*1.35
        for i,(dx,dy) in enumerate(((-60,-90),(-20,-130),(30,-100),(-30,-70))):g.ln([(x,y),(x+dx,y+dy)],'#3a9a4a',9,3);g.ell(x+dx,y+dy,34,34,['#ff4a6a','#ffd83a','#ffffff','#ff8ac0'][i],5)
        title(g,'CÓ GỬI HOA KHÔNG?',t,'#fff',330,104,16)
    elif n=='kiss':
        road(g,T*700,t);g.push(540,1000,0,1.5);g.c.translate(-540,-1080);g.push(sin(t*30)*3,0);van(g,900,1340,.95,T*9,ha,'shock' if ha<.1 else 'sad',(-.8,.2),t=t,bl=bl,hs=.8);g.pop();ride(g,250+sin(t*3)*14,0,T*9,'smile',lk=(.8,0),y=1345,s=.92);g.pop()
        for i in range(3):q=(t*.7+i/3)%1;g.tx('CHỤT!',470+i*60,760-q*220,50+i*8,hx('#ff8ac0',1-q*.5),ol=8)
        title(g,'SẮP HÔN VÀO MÁ!',t,'#ffd83a',330,110,16)
    elif n=='dial':
        studio(g,t);dai(g,400,980,1.15,da,'angry',(.6,0),sin(t*12)*.02,la=(-290,60),ra=(270,60),bl=bl,t=t);g.push(850,900,sin(t*30)*.05*(int(t*2)%2));g.box(-150,-130,300,270,40,'#e8263c',8);g.ell(0,10,104,104,'#ffd8e0',6);[g.ell(cos(i*.63+t*6*(t%.8<.4))*72,10+sin(i*.63+t*6*(t%.8<.4))*72,17,17,'#7a1a2a',0) for i in range(9)];g.push(0,-160,pi/2);phone_(g,0,0,1.25);g.pop();g.pop();desk(g,1290,t);title(g,'GỌI ĐỐI CHẤT!',t,'#fff',330,124,17)
    elif n=='teo':
        def a():studio(g,t);dai(g,540,560,.95,0,'angry',(0,.6),0,la=(-280,60),ra=(262,0),t=t,phone=1)
        def b():road(g,T*600,t);van(g,930,1380,.95,T*9,0,'angry',(-.8,-.1),t=t,hs=.8);ride(g,330+sin(t*4)*8,te,T*9,'smile' if te<.1 else 'n',lk=(.6,-.2),y=1400,s=.95,bl=bl);dash(g,t,8)
        split(g,a,b,t);tag(g,'NÚP GIÓ CHO MÁT!',770,905,'#1b8ad0',max(0,t-.5),50) if t>.5 else None
    elif n=='read':
        g.lin(0,0,0,H,(0,'#7ac8f0'),(1,'#5a6072'));g.c.paint();g.c.rectangle(0,1240,W,H);g.col('#5a6072');g.c.fill();g.box(130,330,820,960,30,'#fff3dc',12);g.box(160,1290,760,90,16,'#4a5060',8);[g.box(x,1330,110,130,30,'#22232c',6) for x in(190,780)];g.ln([(540,340),(540,1280)],'#e0c890',8)
        L=['ĐANG GIẬN','ĐỪNG LẠI GẦN!','NHÌN GÌ MÀ NHÌN?','LO NHÌN ĐƯỜNG ĐI!'];q=t/d*4.4
        for i,s_ in enumerate(L):g.tx(s_,540,500+i*120,84,'#e8263c' if int(q)==i else '#3a2a50',maxw=720)
        hau(g,300,1130,.78,ha,'angry' if ha<.1 else 'n',(.3,.5),0,bl,t);g.box(700,1050,170,150,40,'#c9d2de',7);g.box(720,1070,130,110,30,'#e8344a',5);head(g,560+sin(t*2)*30,1330,1.15,0,(sin(t*7)*.7,-.8),'n',bl)
    elif n=='brake':
        def a():studio(g,t);dai(g,540,560,.95,da,'n',(0,.4),sin(t*5)*.03,la=(-290,-10),ra=(290,-10+sin(t*8)*20),bl=bl,t=t)
        def b():
            q=t>d*.5;off=T*500 if not q else 0;road(g,off,t);x=225 if not q else 225+min(1,(t-d*.5)*3)*46;van(g,850,1390,.9,T*9 if not q else 0,0,'n' if not q else 'shock',(-.8,0),brake=q,t=t,hs=.8);ride(g,x,0,T*9 if not q else 0,'smile' if not q else 'shock',lk=(.8,0),y=1410,s=.85,tilt=.07*q)
            if q:title(g,'KÉÉÉT!!!',t-d*.5,'#fff',960,130,16)
        split(g,a,b,t);title(g,'YÊU LÀ PHẢI CÓ KHOẢNG CÁCH',t,'#ffd83a',285,72,13)
    elif n=='fast':
        rays(g,t,'#1b8ad0','#3aa4e8');person(g,540,1590,1.9,te,lh=(-150,-110+sin(t*40)*30),rh=(150,-110-sin(t*40)*30),mood='sly' if te<.1 else 'n',lk=(0,0),bl=bl);[g.ln([(540+sx*(330+k*26),780+sin(t*40+k)*40),(540+sx*(420+k*26),740+sin(t*40+k)*40)],'#fff',12) for sx in(-1,1) for k in range(3)];title(g,'TAY NHANH LẮM!',t,'#ffd83a',330,120,17)
    elif n=='react':
        g.lin(0,0,0,H,(0,'#4a3ab0'),(1,'#8a5ae0'));g.c.paint();title(g,'XE VẪN ĐANG LAO TỚI!',t,'#ffd83a',300,88,15)
        for i,s_ in enumerate(('MẮT THẤY','NÃO NGHĨ','TAY BÓP')):
            x=200+i*340;k=back((t-.15-i*d*.17)/.3) if t>.15+i*d*.17 else 0
            if not k:continue
            g.push(x,630,0,k);g.ell(0,0,140,140,'#ffffff',8,soft=False)
            if i==0:eye(g,0,0,84,(sin(t*4)*.4,0))
            elif i==1:g.blob([(-84,10),(-70,-60),(-10,-84),(60,-66),(88,0),(60,54),(0,64),(-60,56)],'#ff9ab8',7);[g.ln([(-40+q*36,-54),(-24+q*36,-10),(-40+q*36,40)],'#d85a86',8) for q in range(3)]
            else:g.ln([(-90,20),(90,-20)],'#33343f',30,4);g.ln([(-60,64),(94,22)],'#aab4c4',16,4);[g.ell(-30+q*34,26-q*8,23,34,SK,4) for q in range(4)]
            g.tx(s_,0,214,56,'#fff',ol=9);g.pop()
            if i<2:g.tx('➜',x+170,660,70,'#ffd83a','DejaVu Sans',8)
        g.box(-60,1240,1200,240,0,'#4a4e60',7);[g.c.rectangle(a-(t*900)%180,1345,90,12) or (g.col('#fff'),g.c.fill()) for a in range(0,1400,180)];x=-80+t/d*640;van(g,960,1340,.62,0,0,'shock',(-.9,0),brake=1,t=t,hs=1.0);ride(g,x+70,0,T*20,'shock',lk=(.9,0),y=1360,s=.62)
    elif n=='sit':
        road(g,300,t);van(g,560,1400,1.15,0,ha,'sad' if ha<.1 else 'n',(.3,-.8),t=t,bl=bl,hs=.8);person(g,440,830,.95,0,mood='dizzy',lk=(t*.6,0),lh=(-130,-90),rh=(130,-90));[star(g,440+cos(t*4+i*2.1)*150,330+sin(t*4+i*2.1)*36,28) for i in range(3)];g.push(800,800,-.5);bike(g,0,0,.5,t*4);g.pop();title(g,'NGỒI CHUNG XE LUÔN!',t,'#ffd83a',255,88,14)
    elif n=='ask':
        def a():studio(g,t);dai(g,540,560,.95,0,'n',(0,.6),0,t=t,bl=bl)
        def b():rays(g,t,'#1b8ad0','#3aa4e8',540,1300);person(g,540,1690,1.5,te,mood='sad' if te<.1 else 'n',lk=(0,-.6),lh=(-140,-60),rh=(140,-60),bl=bl)
        split(g,a,b,t);title(g,'TỐN BAO NHIÊU?',t,'#ffd83a',300,116,16)
    elif n in('f1','f2','f3','f4'):
        rays(g,t,*{'f1':('#c2387a','#d8528e'),'f2':('#b01a3a','#cc3450'),'f3':('#2a5ab0','#3e70c8'),'f4':('#1b7a6a','#2a9a86')}[n])
        a={'f1':('XE MÁY ÁP SÁT XE TRƯỚC','để xảy ra va chạm với xe chạy liền trước','600–800 NGHÌN','NGHỊ ĐỊNH 168/2024'),'f2':('XE MÁY GÂY TAI NẠN','do không giữ khoảng cách an toàn','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI'),'f3':('Ô TÔ ÁP SÁT XE TRƯỚC','để xảy ra va chạm với xe chạy liền trước','2–3 CỦ','NGHỊ ĐỊNH 168/2024'),'f4':('Ô TÔ TRÊN CAO TỐC','không giữ khoảng cách với xe liền trước','4–6 CỦ','TRỪ 2 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.6,{'f1':'#6a1240','f2':'#5a0a1e','f3':'#142c66','f4':'#0a4a40'}[n],570);dai(g,250,1170,.66,da,'angry' if n in('f2','f4') else 'n',(.6,-.4),sin(t*4)*.03,la=(-270,90),ra=(290,-60+sin(t*9)*26),bl=bl,t=t)
        if n in('f1','f2'):ride(g,790,0,0,'shock' if n=='f1' else 'dizzy',lk=(-.3,-.8),y=1400,s=.72,sweat=t)
        elif n=='f3':bigcar(g,640,1400,.6,'#e8a02e',0,mood='shock');bigcar(g,930,1400,.5,'#8a5ae0',0,mood='angry')
        else:bigcar(g,790,1400,.78,'#5a8ae0',t*20,mood='shock');dash(g,t,3)
    elif n=='far':
        road(g,T*300,t);person(g,400,1580,1.75,te,lh=(-170,-60),rh=(170,-60),mood='n',lk=(.5,-.2),bl=bl);[g.tx('?',760+i*110,760-30*sin(t*5+i),150,'#ffd83a',ol=12) for i in range(3)];title(g,'BAO XA MỚI ĐỦ?',t,'#fff',330,118,17)
    elif n in('d1','d2','rain'):
        g.lin(0,0,0,H,(0,'#8ad0a0'),(1,'#4a9a70')) if n!='rain' else g.lin(0,0,0,H,(0,'#5a7a9a'),(1,'#34506a'));g.c.paint()
        if n!='rain':
            title(g,'ĐƯỜNG KHÔ RÁO',t,'#ffd83a',300,110,16);rows=[('60','35 M',.42,'#e8453c')] if n=='d1' else [('60','35 M',.42,'#e8453c'),('80','55 M',.62,'#2f9be8'),('100','70 M',.76,'#8a5ae0')]
            for i,(v,m,w,c) in enumerate(rows):
                u=t-(d*.35 if n=='d1' else (-1,0.05,d*.5)[i]);y=800 if n=='d1' else 520+i*290;lane(g,y,230);k=ease(u/.7) if u>0 else 0;x0=150;x1=x0+110+w*820 if n=='d2' else 830;topcar(g,x0-20,y+10,c,.9 if n=='d2' else 1.1);topcar(g,(x1+110) if n=='d2' else 930,y+10,'#ffb52e',.9 if n=='d2' else 1.1)
                if k:ruler(g,x0+92 if n=='d2' else 270,x1 if n=='d2' else 805,y+46,m,k,sz=80 if n=='d2' else 120)
                if n=='d1' or u>0:spd(g,(120 if n=='d2' else 540),(y-126 if n=='d2' else 560),v,back(t/.3 if n=='d1' or i==0 else u/.3),.72 if n=='d2' else 1.2)
            if n=='d1':dai(g,300,1190,.62,da,'n',(.4,-.7),0,la=(-280,60),ra=(290,-90),bl=bl,t=t);tag(g,'CÁCH ÍT NHẤT',720,1130,'#e8263c',t-d*.35 if t>d*.35 else 0,62) if t>d*.35 else None
        else:
            title(g,'TRỜI MƯA, ĐƯỜNG TRƠN',t,'#fff',300,88,15);lane(g,760,260);k=ease((t-.5)/1.2);topcar(g,130,770,'#e8453c',1.1);topcar(g,560+k*380,770,'#ffb52e',1.1);ruler(g,270,430+k*380,800,'XA HƠN NỮA!',1,'#7ae0ff',sz=84);dai(g,540,1160,.66,da,'n',(0,-.6),0,la=(-280,60),bl=bl,t=t,ra=(230,-150));r=random.Random(4)
            g.push(540+230*.66,1160-150*.66,0,.8);g.ln([(0,0),(0,-230)],'#7a4a2a',14,4);g.blob([(-230,-210),(-140,-330),(0,-370),(140,-330),(230,-210),(110,-236),(0,-210),(-110,-236)],'#ff5a8a',7);g.pop()
            for i in range(70):q=(r.random()+t*1.7*(.8+r.random()*.4))%1;xx=r.random()*1300-60-q*180;g.ln([(xx,q*1500),(xx-14,q*1500+58)],hx('#cfeaff',.6),5)
    elif n=='truck':
        q=t>d*.52
        if not q:
            g.lin(0,0,0,H,(0,'#4a6a8a'),(1,'#22344a'));g.c.paint();g.glow(540,800,640,'#ffd8a0',.4);bacx(g,540,1620,1.85,ba,'sad' if ba<.1 else 'n',(-.2,-.1),bl,lh=(-50,-20),rh=(110,-150));phone_(g,770,1050,1.1,.15,'#3a4a6a')
        else:
            u=t-d*.52;road(g,900,t);g.c.rectangle(0,0,W,H);g.col('#ffb060',.14);g.c.fill();x=330+u*120;kid(g,min(620,x),1400,1.1,0,'smile',(.7,.6),walk=u*9 if x<620 else None,lh=(-40,-30),rh=(150,-20));ball(g,min(850,560+u*170),1360-abs(sin(u*5))*50*(1 if u<1.5 else .2),50,u*5)
    elif n=='save':
        c=0 if t<d*.28 else(1 if t<d*.68 else 2)
        if c==0:road(g,900,t);van(g,400,1390,1.1,0,0,'shock',(-.8,0),brake=1,t=t,hs=.8);smoke(g,250,1390,t,7);kid(g,960,1410,.8,0,'shock',(-.8,0),lh=(-110,-90),rh=(110,-90))
        elif c==1:
            u=t-d*.28;g.lin(0,0,0,H,(0,'#8ad0a0'),(1,'#4a9a70'));g.c.paint();lane(g,820,270);topcar(g,130,830,'#8a5ae0',1.15);g.push(800,830);g.box(-150,-72,230,144,16,'#fff3dc',7);g.box(84,-64,80,128,24,'#3a9ae0',7);g.pop();ruler(g,275,630,860,'AN TOÀN',ease(u/.5),'#7af0a0',sz=84);g.ell(1010,830,34,34,'#3a2018',5);title(g,'XE SAU GIỮ KHOẢNG CÁCH',u,'#fff',330,84,14);kid(g,540,1430,1.05,0,'smile',(0,0),bl,lh=(-70,0),rh=(70,0));ball(g,540,1210,62,0);heart(g,790,1130,1.3*(1+.1*sin(t*7)),'#ff3b55')
        else:
            u=t-d*.68;road(g,500,t);g.glow(540,900,600,'#fff0a0',.35);kid(g,540,1470,1.45,0,'smile',(0,0),bl,bag=1,lh=(-90,40),rh=(150,-170+sin(t*12)*24));title(g,'EM BÉ VẪN ĐI HỌC',u,'#fff',330,100,15)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*1500,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.lin(0,1240,0,H,(0,'#4a4a78'),(1,'#22204a'));g.c.rectangle(-40,1240,1160,H);g.c.fill();k=ease((t-d*.35)/.8);g.glow(540,900,460,'#ff6a8a',.25+.4*k);heart(g,540,880,4.4*(1+.03*sin(t*6))*max(.01,k),'#ff3b55',1.6) if k else None
        bike(g,40,1400,.72,0);van(g,1150,1400,.72,0,0,'smile',(-.6,-.3),brake=0,t=t,hs=.9)
        kid(g,540,1130,1.0*back((t-d*.5)/.4),0,'smile',(0,0),bl,bag=1,rh=(120,-120+sin(t*9)*20)) if t>d*.5 else None;ruler(g,230,720,1330,'KHOẢNG TRỐNG' if t<d*.5 else 'MỘT MẠNG NGƯỜI',1,'#ffd83a',sz=60);dai(g,200,480,.42,da,'sad' if da<.1 else 'n',(.6,.6),0,bl=bl,t=t)
    elif n=='back':
        road(g,T*300,t);q=ease(t/(d*.6));van(g,1000,1330,.72,T*8,0,'smile' if q>.7 else 'n',(-.8,0),t=t,hs=1);ride(g,420-q*190,te,T*8,'smile' if te<.1 else 'n',lk=(.8,-.1),y=1400,s=.9,bl=bl);[heart(g,330+((t*.5+i/4)%1)*420,1010-120*sin(((t*.5+i/4)%1)*pi),.6,'#ff3b6a') for i in range(4)];title(g,'YÊU TỪ XA!',t,'#ffd83a',330,140,17)
    elif n=='breathe':
        g.lin(0,0,0,H,(0,'#8ad8ff'),(1,'#d8fff0'));g.c.paint();[cloud(g,(i*380+t*40)%1400-150,520+i*170,1.1) for i in range(4)];hau(g,540,950,1.9,ha,'smile' if ha<.1 else 'n',(-.2,0),sin(t*3)*.04,bl,t,la=(-190,-40),ra=(190,-40));[heart(g,130+i*205,1270-((t*200+i*230)%700),.7,'#ff6a9a') for i in range(5)];title(g,'DỄ THỞ QUÁ!',t,'#1b6ab0' if 0 else '#fff',330,130,17)
    elif n=='ring':
        studio(g,t);j=sin(t*50)*8*(int(t*3)%2);dai(g,540,960,1.3,da,'shock',(.6,0),0,la=(-290,40),ra=(262,-10),bl=bl,t=t,phone=1);[g.c.new_path() or g.c.arc(540+262*1.3,950,130+i*46,-1,1) or (g.col('#fff',.9-.25*i),g.c.set_line_width(14),g.c.stroke()) for i in range(3) if int(t*6)%4>i];desk(g,1290,t);title(g,'RENG! RENG!',t,'#ffd83a',330+j,130,17)
    elif n=='nu':
        c=t<d*.3
        if c:
            def a():studio(g,t);dai(g,540,560,.95,0,'n',(0,.5),0,ra=(262,0),t=t,phone=1,bl=bl)
            def b():rays(g,t,'#ff8ac0','#ffa6d0',540,1300);person(g,540,1720,1.55,nu,who='nu',mood='sad' if nu<.1 else 'n',lk=(0,-.1),lh=(-60,20),rh=(110,-150),bl=bl);phone_(g,770,1240,.9,.2)
            split(g,a,b,t)
        else:
            u=t-d*.3;g.lin(0,0,0,1200,(0,'#ffb0a0'),(1,'#fff0c8'));g.c.paint();g.ell(540,760,130,130,'#ffd05a',0);g.c.rectangle(0,1130,W,H);g.lin(0,1130,0,H,(0,'#7ac88a'),(1,'#3a8a5a'));g.c.fill();tree(g,540,1140,.9)
            person(g,130,1420,.92,0,mood='smile',lk=(.8,0),lh=(-60,20),rh=(130,-150+sin(t*12)*24));person(g,950,1420,.88,nu,who='nu',mood='sad' if nu<.1 else 'n',lk=(-.8,0),lh=(-70,20),rh=(60,20),bl=bl);g.box(230,1230,620,34,10,'#c98a4a',7);[g.box(x,1262,28,150,6,'#a86c34',5) for x in(280,770)];ruler(g,150,930,880,'35 MÉT',ease(u/.6),'#e8263c',sz=120);title(g,'HẸN HÒ 3 NĂM…',u,'#fff',330,112,16)
    elif n=='duh':
        def a():studio(g,t);dai(g,540,560+sin(t*40)*4*(t<.5),1.0,da,'angry',(0,.5),0,la=(-280,-50),ra=(280,-50),bl=bl,t=t)
        def b():
            g.lin(0,800,0,H,(0,'#ffd0c0'),(1,'#7ac88a'));g.c.paint();q=ease((t-d*.35)/(d*.45));x=140+q*330;w=0<q<1;person(g,x,1430,1.05,0,walk=t*16 if w else None,mood='smile' if q>.9 else 'shock',lk=(.8,0),lh=(-60,20),rh=(130,-60));px,py=x+136,1430-1.05*310;[g.ln([(px,py),(px+dx,py+dy)],'#3a9a4a',7) or g.ell(px+dx,py+dy,24,24,c,4) for dx,dy,c in((-26,-60,'#ff4a6a'),(8,-84,'#ffd83a'),(38,-54,'#ff8ac0'))]
            person(g,790,1430,1.0,0,who='nu',mood='smile' if q>.5 else 'sad',lk=(-.8,0));[heart(g,640+40*sin(i*2),1040-((t*160+i*90)%240),.7) for i in range(3)] if q>.95 else None
        split(g,a,b,t);title(g,'DÀNH CHO XE THÔI!',t,'#ffd83a',290,104,16)
    elif n=='cta':
        studio(g,t);title(g,'YÊU THÌ GẦN',t,'#fff',290,112,16);title(g,'XE THÌ XA!',max(0,t-.5),'#ffd83a',430,140,17);dai(g,540,900,1.0,da,'smile' if da<.1 else 'n',(0,0),sin(t*4)*.03,la=(-290,-30),ra=(290,-40+sin(t*9)*36),bl=bl,t=t);g.box(-60,1240,1200,700,0,'#5a5e70',8);van(g,900,1400,.55,t*6,0,'smile',(-.4,0),t=t,hs=1);ride(g,190,0,t*6,'smile',lk=(.6,0),y=1410,s=.6)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY BÁM ĐUÔI XE',540,550,'#6a2ab0',t-2.0,52)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def ring(L=.8):t=s.T(L);return (np.sin(2*np.pi*1180*t)+np.sin(2*np.pi*1480*t))*.5*(np.sin(2*np.pi*22*t)>0)*np.minimum(1,np.minimum(t*60,(L-t)*30))
    def screech(L=.7):t=s.T(L);return s.bp(s.R.normal(size=len(t)),1800,3200)*np.exp(-t*3)*np.minimum(1,t*60)
    A('hook',0,ring(.5),.2);A('hook',.4,s.pop(),.35);A('call',.05,s.whoosh(.4),.3);A('call',.1,s.motor(d('call'),80,100),.13);A('flower',.05,s.ding(1568),.22);A('kiss',0,s.motor(d('kiss'),90,130),.16);[A('kiss',.2+k*.5,s.pop(),.25) for k in range(4)];[A('dial',.1+k*.16,s.beep(900+k*70,.07),.16) for k in range(8)]
    A('teo',.05,s.beep(700,.15),.2);A('teo',.1,s.motor(d('teo'),90,130),.14);[A('read',k*d('read')*.23,s.beep(1300,.04),.16) for k in range(4)];A('brake',.05,s.pop(),.25);A('brake',d('brake')*.5,screech(),.55);[A('fast',.05+k*.12,s.whoosh(.14,500,3000),.35) for k in range(12)]
    [A('react',.15+k*d('react')*.17,s.pop(),.32) for k in range(3)];A('react',d('react')*.55,s.motor(d('react')*.45,120,200),.2);A('sit',.02,s.thud(),.6);A('sit',.05,s.boing(),.3);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2','f3','f4'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('d1',.05,s.pop(),.25);A('d1',d('d1')*.35,s.up(),.2);A('d2',.05,s.up(),.2);A('d2',d('d2')*.5,s.up(),.2);t=s.T(d('rain'));A('rain',0,s.bp(s.R.normal(size=len(t)),1200,7000)*np.minimum(1,np.minimum(t*4,(d('rain')-t)*4)),.13);A('rain',.02,s.sw(70,40,.9,3),.6)
    [A('truck',d('truck')*.52+k*.32,s.sw(260,140,.12),.35) for k in range(4)];A('save',.0,screech(.9),.5);A('save',d('save')*.68,s.ding(1318,1),.22);[A('heart',.4+k*.95,s.sw(90,50,.16),.5) for k in range(6)];A('back',0,s.motor(d('back'),100,70),.14);A('back',.1,s.ding(1568),.18);A('breathe',.05,s.whoosh(1.4,200,1200),.35);[A('ring',k*.75,ring(.5),.22) for k in range(3)]
    A('nu',d('nu')*.3,s.ding(1046),.2);A('nu',d('nu')*.75,s.boing(),.22);A('duh',.02,s.thud(),.5);[A('duh',d('duh')*.35+k*.13,s.pop(),.14) for k in range(8)];A('duh',d('duh')*.82,s.up(),.2);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
