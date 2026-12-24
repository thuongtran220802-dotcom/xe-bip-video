from lib import *
from sc_den import title
from sc_den import dash,smoke,tag
N=Street(True,5);DR=dict(blush=.55,mood='dizzy')
def sign(g,x,y,t):
    g.box(x-210,y-80,420,160,24,'#2a1640',8);on=(int(t*9)%13)!=0;c='#ff4fa0' if on else '#7a3a60'
    if on:g.glow(x,y,330,'#ff4fa0',.4)
    g.tx('QUÁN HAI LON',x,y+4,54,c,F1);g.tx('mồi ngon · bia lạnh',x,y+52,32,'#7ff0ff' if on else '#3a6a7a',F2)
def bg(g,t,off=0,sg=None):
    N.draw(g,off,t)
    if sg:sign(g,sg-off,420,t)
def can(g,x,y,r,s=1,c='#e0a82e'):
    g.push(x,y,r,s);g.box(-34,-58,68,116,14,c,5);g.box(-34,-22,68,44,2,'#fff6e0',3);g.tx('BIA',0,13,34,'#a8322a');g.box(-26,-64,52,12,5,'#d5dbe4',3);g.pop()
def xe(g,x,y,s,o,t,mood='n',lk=(0,0),lid=0,rd=None,tilt=0,light=0,rot=0,bl=None,a=0,squash=0):
    bike(g,x,y,s,a,'#2fa8a0',dict(o=o,mood=mood,lk=lk,lid=lid,rot=rot,bl=(1 if t%2.7<.12 else 0) if bl is None else bl),rider=rd,tilt=tilt,light=light,squash=squash)
def drunk(g,x,y,s,o,t,**k):
    kw=dict(DR);kw.update(k);person(g,x,y,s,o,lk=(t,0),lean=kw.pop('lean',sin(t*2.6)*.13),rot=sin(t*2.6+1)*.16,**kw)
def meter(g,x,y,s,val,t,beep=False):
    g.push(x,y,0,s);g.box(-28,-290,56,90,12,'#dfe5ee',6);g.box(-130,-210,260,430,46,'#ffb52e',8);g.box(-98,-170,196,130,18,'#d8f5c8' if not beep else('#ff6a5a' if int(t*8)%2 else '#ffb0a0'),6)
    g.tx(val,0,-78,88,'#1c2a20',F3);g.tx('mg/lít khí thở',0,-2,30,'#5a3a10',F2);g.ell(0,96,58,58,'#e8263c',7);g.pop()
def draw(g,n,t,d,T,o):
    te,xo=o('teo'),o('xe')
    if n=='hook':
        rays(g,t,'#3a1a78','#5a2aa0');g.push(400,1290,0,1);xe(g,40,0,1.22,xo,t,'angry',(sin(t*2)*.6,.1),rot=sin(t*5)*.05);g.pop()
        if t>1:drunk(g,890+sin(t*2)*30,1000,.72,0,t,walk=t*5,rh=(120,-130),lh=(-120,-60))
        title(g,'CHỦ TÔI NHẬU XONG',t,'#fff',275,92,13);title(g,'ĐÒI LÁI TÔI VỀ!',max(0,t-.8),'#ffd83a',408,104,13)
    elif n=='walk':
        bg(g,t,0,300);xe(g,770,GY,.8,0,t,'n',(-.9,-.2),lid=.35)
        x=200+t*70;drunk(g,x,1330+sin(t*1.6)*20,1.05,te,t,walk=t*5.5,rh=(130,-110+sin(t*5)*30),lh=(-110,-40))
        for i in range(2):can(g,110+i*120+t*30,1400+i*26,1.57+t*1.5*(i+1),.8)
        for i in range(3):q=(t*.6+i/3)%1;g.ell(x+60+q*70,840-q*160,8+14*q,8+14*q,'#bff0ff',3,soft=False,al=.5)
    elif n=='pole':
        bg(g,t);g.shadow(330,1300,90,18);g.ln([(330,1296),(330,250)],'#b4aca4',62,6);g.box(262,560,136,90,10,'#ffe48a',6);g.tx('CỘT ĐIỆN',330,618,28,'#7a2a20')
        for j in range(5):g.ln([(-20,330+j*20),(330,380+j*16),(700,310+j*22),(1100,390+j*9)],'#181528',5)
        drunk(g,160,1340,1.05,0,t,rh=(118+sin(t*16)*12,-20),lh=(-70,30),lean=.1)
        kx=160+1.05*(118+sin(t*16)*12)+46;g.push(kx,1340-1.05*265,sin(t*16)*.2);g.ln([(-14,0),(26,0)],'#ffd83a',11,3);g.ell(-26,0,18,18,'#ffd83a',4);g.pop()
        xe(g,760,GY,.86,xo,t,'angry' if xo else 'n',(-1,-.1),lid=.25,rot=-.08+sin(t*3)*.03)
        if t>1.2:g.tx('CẠCH! CẠCH!',560,480,64,'#ffd83a',F1,10)
    elif n=='sit':
        bg(g,t);s=sin(t*40)*4*(t>1.0)
        xe(g,460+s,GY,1.05,0,t,'n',(-.8,-.8),lid=.45,rd=rider(g,te,mood='dizzy',lk=(t,0),blush=.55,rot=sin(t*2.4)*.13,helmet=True,rh=(222,-150)),bl=0)
        if t>1.1:g.tx('XÌ... XÌ... XÌ...',600,470,72,'#cfe8ff',F1,10);smoke(g,120,1230,t,4)
    elif n=='strike':
        bg(g,t);k=back(t/.35);xe(g,430,GY,1.05,xo,t,'angry',(.1,0),squash=.03*abs(sin(t*9)),rot=sin(t*12)*.05 if xo else 0)
        g.push(620,1010,.05*sin(t*3),k);g.ln([(210,250),(210,-220)],'#c98a4a',22,4);g.box(-20,-440,440,230,18,'#fff6e0',9,soft=False);g.tx('ĐÌNH CÔNG!',200,-325,64,'#e8263c');g.tx('không chở người say',200,-262,38,'#3a2a50',F2);g.pop()
        q=ease(t/.5);person(g,170-q*30,1370,.9,0,mood='shock',lk=(.8,-.2),blush=.5,lh=(-130,-110),rh=(130,-110),lean=-.2*q)
    elif n=='tiny':
        bg(g,t);person(g,500,1900,2.0,te,mood='sly',lk=(.7,-.1),blush=.55,rh=(150,-120),lh=(-90,40),rot=sin(t*2.4)*.08);hx_,hy=500+300,1900-2*370
        g.ln([(hx_-20,hy-20),(hx_-34,hy-100),(hx_+16,hy-124)],SK,34,5);g.ln([(hx_+20,hy-10),(hx_+60,hy-50),(hx_+44,hy-92)],SK,30,5);can(g,hx_+26,hy-150,.1,.42)
        g.tx('"một tí"',800,740,72,'#ffd83a',F1,10)
    elif n=='law':
        rays(g,t,'#1b5a9a','#2a74ba');k=back(t/.35);g.push(540,640,-.02,k);g.box(-430,-370,860,760,34,'#b8322e',10);g.box(-390,-340,790,700,14,'#fff9ea',6,soft=False)
        g.tx('LUẬT TRẬT TỰ, AN TOÀN',0,-262,52,'#8a1a1a');g.tx('GIAO THÔNG ĐƯỜNG BỘ 2024',0,-196,48,'#8a1a1a',maxw=720);g.ln([(-330,-160),(330,-160)],'#d8b06a',6)
        g.tx('CẤM LÁI XE',0,-50,118,'#e8263c');g.tx('khi có nồng độ cồn',0,30,64,'#2a2040')
        if t>2.6:
            g.push(0,190,-.05,back((t-2.6)/.3));g.box(-330,-74,660,140,26,'#ffd83a',8);g.tx('MỘT TÍ CŨNG KHÔNG!',0,22,60,'#a81a2a');g.pop()
        g.pop();xe(g,560,1450,.72,xo,t,'angry',(0,-.3))
    elif n in('lv1','lv2','lv3'):
        i=int(n[2])-1;A,B=[('#d88a10','#eda52a'),('#d8561a','#ee7032'),('#a81230','#cc1f40')][i];rays(g,t,A,B)
        V=[('MỨC 1','đến 0,25 mg/lít khí thở','2–3 CỦ','TRỪ 4 ĐIỂM','0,15'),('MỨC 2','trên 0,25 đến 0,4 mg/lít','6–8 CỦ','TRỪ 10 ĐIỂM','0,34'),('MỨC 3','trên 0,4 mg/lít khí thở','8–10 CỦ','TƯỚC BẰNG 22–24 THÁNG','0,58')][i]
        sh=sin(t*50)*5*(t<.35)*(i+1);g.push(560+sh,560,-.02,back(t/.3));g.box(-440,-330,880,640,56,'#fff7e6',10,soft=False);g.box(-440,-330,880,120,56,'#3a1a4a',0);g.tx(V[0]+' · XE MÁY',0,-246,70,'#ffd83a')
        g.tx(V[1],0,-136,50,'#5a3a50',F2);g.tx(V[2],0,60,160,'#e8263c',F3)
        if t>d*(.5 if i<2 else .45):
            g.push(0,190,.02,back((t-d*(.5 if i<2 else .45))/.25));w=g.tw(V[3],62)+80;g.box(-w/2,-64,w,124,26,'#3a1a4a',7);g.tx(V[3],0,20,62,'#fff');g.pop()
        g.pop();meter(g,215,1190,.74,V[4],t,True);xe(g,660,1450,.72,xo,t,['n','angry','shock'][i],(-.6,-.5))
        for j in range(i+1):can(g,350+j*70,1330,.12*j,.75)
    elif n=='ask':
        bg(g,t);g.push(540,960,0,1.4);g.c.translate(-470,-900);xe(g,450,GY,1.0,0,t,'sly' if 0 else 'n',(-.9,-.6),lid=.35,rd=rider(g,te,mood='sad' if te>.1 else 'shock',lk=(.7,-.2),blush=.4,sweat=t,rh=(222,-150)));g.pop()
    elif n=='feet':
        DAY.draw(g,T*170,t);g.box(700,560,300,170,20,'#1b6ae0',9);g.ln([(850,735),(850,1210)],'#9aa4b4',26,4);g.tx('CHỖ LÀM',850,628,52);g.tx('còn 12 km',850,694,50,'#ffe48a')
        person(g,380,1400,1.2,0,walk=T*9,mood='sad',lk=(.8,.2),sweat=t,lh=(-90+sin(T*9)*30,20),rh=(80-sin(T*9)*30,20),helmet=False,lean=.12)
        if t<1.2:title(g,'BẰNG CHÂN!',t,'#ffd83a',330,140,14)
    elif n=='refuse':
        bg(g,t);person(g,330,1430,1.35,te,mood='angry' if te<.1 else 'sly',lk=(.8,.1),blush=.5,lh=(70,-10),rh=(-60,-20),rot=-.12+sin(t*3)*.05)
        x=790+sin(t*5)*16;meter(g,x,900,.95,'THỔI!',t);xe(g,860,1460,.42,0,t,'n',(-.9,-.5),lid=.4)
    elif n=='refuse2':
        rays(g,t,'#7a1a8a','#9a30aa');g.push(540+sin(t*50)*5*(t<.35),580,-.02,back(t/.3));g.box(-440,-340,880,640,56,'#fff7e6',10,soft=False);g.box(-440,-340,880,120,56,'#3a1a4a',0);g.tx('KHÔNG CHỊU THỔI MÁY?',0,-258,62,'#ffd83a')
        g.tx('phạt như mức cao nhất (xe máy)',0,-140,48,'#5a3a50',F2);g.tx('8–10 CỦ',0,56,160,'#e8263c',F3)
        if t>d*.6:g.push(0,190,.02,back((t-d*.6)/.25));w=g.tw('TƯỚC BẰNG 22–24 THÁNG',58)+80;g.box(-w/2,-64,w,124,26,'#3a1a4a',7);g.tx('TƯỚC BẰNG 22–24 THÁNG',0,20,58);g.pop()
        g.pop();xe(g,330,1450,.74,xo,t,'angry',(.6,-.3));person(g,850,1450,.86,0,mood='shock',lk=(-.6,-.8),blush=.4,sweat=t,lh=(-125,-150),rh=(125,-150))
    elif n in('sleep','morning'):
        am=n=='morning';g.lin(0,0,0,H,(0,'#ffe0a8' if am else '#2a2a6a'),(1,'#f0b080' if am else '#4a3a80'));g.c.paint()
        g.box(120,270,380,400,20,'#8fd3ff' if am else '#14143a',14);(g.glow(310,470,200,'#fff0a0',.9),g.ell(310,480,76,76,'#ffd83a',0)) if am else (g.ell(330,430,52,52,'#fff3c4',0),[star(g,170+i*90,350+(i%2)*200,12,'#fff',0) for i in range(4)]);g.ln([(310,270),(310,670)],'#fff',12)
        g.box(70,860,60,560,20,'#8a5428',7);g.box(960,1060,60,360,20,'#8a5428',7);g.box(90,1180,910,150,30,'#b8743a',7);g.box(120,1050,330,150,60,'#ffffff',6)
        head(g,300,1010+sin(t*2)*4,1.15,te,mood='smile' if not am else ('shock' if t>2.2 else 'n'),lk=(0,0) if not am else(.9,-.3),blush=.5,helmet=False,rot=-.25)
        g.blob([(390,1080),(560,1010+sin(t*2)*8),(800,1050),(985,1080),(1000,1240),(700,1270),(400,1250)],'#5a8ae0',7)
        if not am:
            for i in range(3):q=(t*.4+i/3)%1;g.tx('Z',470+q*200,880-q*330,50+q*70,'#cfd8ff',F1,6)
        else:
            g.tx('SÁNG HÔM SAU',760,330,52,'#a8522a',F1,maxw=480);meter(g,790,700,.92,'0,12' if t>1.6 else '...',t,t>1.6);xe(g,560,1480,.36,xo,t,'n',(0,-.4))
            if t>2.6:tag(g,'VẪN CÓ THỂ CÒN CỒN!',540,215,'#c2261a',t-2.6,54)
    elif n=='candy':
        rays(g,t,'#1ea890','#3cc4aa');person(g,500,1900,2.0,te,mood='sly',lk=(.5,.4),cheek=1.1*ease((t-.8)/.5),blush=.55,rh=(155,-120+sin(t*9)*10),lh=(-90,30))
        r=random.Random(3)
        for i in range(12):
            a=r.random()*1080;q=(t*.5+r.random())%1;g.push(a,-60+q*1350,q*7+i);g.poly([(-60,-24),(-26,0),(-60,24)],'#b8f5e0',4);g.poly([(60,-24),(26,0),(60,24)],'#b8f5e0',4);g.ell(0,0,32,26,'#3ad09a',4);g.ln([(-14,-16),(8,18)],'#ffffff',7);g.pop()
        tag(g,'KẸO BẠC HÀ??',540,300,'#0a7a60',t,80)
    elif n=='meter':
        bg(g,t);person(g,250,1420,1.15,0,mood='n' if t<1.2 else 'shock',lk=(.9,.1),cheek=.8*(1-ease((t-.4)/.8)),blush=.55,rh=(110,30),lh=(-80,40))
        if .3<t<1.6:
            for i in range(6):q=((t-.3)*1.3+i/6)%1;g.ell(400+q*190,1010-q*60,10+q*14,10+q*14,'#c8f8e0',2,soft=False,al=.8*(1-q))
        meter(g,690,840,1.05,'0,35' if t>1.3 else '...',t,t>1.3);xe(g,800,1440,.5,xo,t,'angry',(-.8,-.8))
        if t>1.4:title(g,'BÍP! BÍP! BÍP!',t-1.4,'#ff5a55',330,110,13)
        if t>2.6:tag(g,'KẸO KHÔNG LÀM MẤT CỒN',540,440,'#0a7a60',t-2.6,52)
    elif n=='alley':
        g.lin(0,0,0,H,(0,'#f5e3b8'),(1,'#e0c080'));g.c.paint()
        for a,b in((0,0),(560,0),(0,560),(560,560),(0,1120),(560,1120)):
            g.box(a+30,b+190,460,440,30,'#cfe3a8',5);[g.box(a+70+(i%2)*200,b+240+(i//2)*190,150,130,10,['#ef8a6a','#7ec8b8','#9ab4ee','#f6c95a'][(i+a//560)%4],5) for i in range(4)]
        p=[(525,1500),(525,1090),(1045,1090),(1045,650)] if 0 else [(525,1420),(525,1095),(60,1095),(60,660),(525,660),(525,250)];q=clamp(t/d*1.1)*5
        for i in range(5):
            k=clamp(q-i)
            if k>0:a,b=p[i],p[i+1];g.ln([a,(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)],'#e8263c',22,4)
        i=min(4,int(q));k=clamp(q-i);hx_=p[i][0]+(p[i+1][0]-p[i][0])*k;hy=p[i][1]+(p[i+1][1]-p[i][1])*k;g.ell(525,880,74,74,'#1b6ae0',7);g.tx('CHỐT',525,898,50);head(g,hx_,hy-60,.72,te,mood='sly',lk=(.6,0),blush=.55)
        tag(g,'ĐI ĐƯỜNG VÒNG?!',560,250,'#7a4a1a',t,68)
    elif n=='tree':
        bg(g,t);b=1+.02*sin(t*3);g.push(830,1300,sin(t*2)*.02,b);g.ln([(0,0),(0,-560)],'#8a5a3a',190,7)
        for dx,dy,r in((-190,-640,140),(170,-650,150),(0,-790,190),(-10,-600,150)):g.ell(dx,dy,r,r*.9,'#2f9a5a',6)
        eye(g,-42,-360,34,(-.9,.3));eye(g,42,-360,34,(-.9,.3));g.ln([(-80,-420),(-14,-396)],'#4a2a18',15);g.ln([(80,-420),(14,-396)],'#4a2a18',15);mouth(g,0,-262,80,0,'sad');limb(g,(-90,-280),(-190,-330+sin(t*5)*20),20,'#8a5a3a',30);g.pop()
        xe(g,330,GY,.86,xo,t,'angry' if xo else 'shock',(.8,-.2),rd=rider(g,0,mood='shock',lk=(1,-.3),blush=.4,sweat=t,rh=(222,-150)),tilt=.04)
        if t>1.4:title(g,'CÂY KHÔNG BIẾT TRÁNH!',t-1.4,'#fff',300,76,12)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#5a2a6a'));g.c.paint();g.glow(300,560,330,'#4ad0ff',.35);g.glow(800,560,330,'#ff6a8a',.35)
        wheel(g,250,480,84,t);g.push(400,560,t*.5);[g.box(-14,-74,28,30,5,'#aab4c4',4,) or g.c.rotate(pi/4) for _ in range(8)];g.ell(0,0,54,54,'#aab4c4',5);g.ell(0,0,20,20,'#2a3050',4);g.pop();g.ln([(190,640),(330,720)],'#ffb52e',26,5);g.ell(186,636,26,26,'#ffb52e',5)
        g.tx('XE HỎNG',300,850,56,'#8fe0ff');g.tx('→ thay được',300,912,46,'#fff',F2)
        if t>d*.5:
            k=back((t-d*.5)/.35);heart(g,800,560,2.9*k*(1+.05*sin(t*7)),'#ff3b55',2.4);g.tx('?',800,600,150,'#fff',F1,8);g.tx('NGƯỜI HỎNG',800,850,56,'#ffa0b0');g.tx('→ không gì thay',800,912,46,'#fff',F2)
        g.ln([(550,380),(550,920)],'#ffffff',4);xe(g,330,1450,.78,xo,t,'sad',(.8,-.3));person(g,850,1450,.86,0,mood='sad',lk=(-.7,.3),blush=.4)
    elif n=='mom':
        g.lin(0,0,0,H,(0,'#5a3a2a'),(1,'#8a5a3a'));g.c.paint();g.glow(540,520,900,'#ffd88a',.75);g.ln([(540,-10),(540,250)],'#3a2418',8);g.poly([(440,330),(640,330),(590,240),(490,240)],'#e8453c',6);g.glow(540,360,200,'#fff6c0',.9)
        g.box(110,330,250,300,16,'#1a1a48',12);g.ell(270,430,34,34,'#fff3c4',0);g.ln([(235,330),(235,630)],'#7a4a2a',10);g.ell(850,460,92,92,'#fff6e0',9);g.ln([(850,460),(815,412)],'#222',11);g.ln([(850,460),(850,392)],'#222',8);g.tx('22:00',850,612,46,'#ffe48a')
        g.push(540,1095,sin(t*1.4)*.02,1.3);g.blob([(-90,-40),(0,-70),(90,-40),(120,140),(-120,140)],'#9a5aa8',5);g.blob([(-98,-190),(-60,-292),(0,-312),(60,-292),(98,-190),(104,-90),(70,-60),(-70,-60),(-104,-90)],'#8a8490',5);g.ell(0,-322,44,36,'#8a8490',5);g.blob([(-78,-190),(-40,-250),(0,-226),(40,-250),(78,-190),(66,-104),(0,-74),(-66,-104)],SK,5)
        bl=1 if t%2.3<.14 else 0
        for sx in(-1,1):eye(g,sx*30,-172,21,(-.7,-.1),bl);g.ln([(sx*30-18,-206-sx*4),(sx*30+18,-206+sx*4)],'#6a6470',7)
        mouth(g,0,-118,40,0,'sad' if t<1.6 else 'smile');g.pop()
        g.box(120,1240,840,60,20,'#b8743a',8);g.box(190,1300,46,300,8,'#8a5428',6);g.box(844,1300,46,300,8,'#8a5428',6)
        g.c.new_path();g.c.arc(540,1240,165,pi,2*pi);g.c.close_path();g.fin('#ff9ab8',7);[g.ln([(540,1077),(540+i*48,1130),(540+i*53,1238)],'#ffd0de',5) for i in range(-3,4)];g.ell(540,1072,18,18,'#ff5a8a',4);g.box(800,1170,90,72,16,'#ffffff',6);g.box(826,1130,8,46,2,'#c98a4a',2)
        for i in range(3):q=(t*.5+i/3)%1;g.ln([(845+sin(q*6+i)*14,1160-q*120),(845+sin(q*6+i+1)*14,1130-q*120)],mix('#ffffff','#8a5a3a',q),7)
    elif n=='call':
        bg(g,t);xe(g,760,GY,.86,0,t,'smile',(0,0));person(g,300,1390,1.2,te,mood='n' if te>.05 else 'smile',lk=(.8,.1),blush=.45,rh=(120,-60),lh=(-80,30),rot=sin(t*2)*.05)
        px,py=300+1.2*120,1390-1.2*310;g.push(px+20,py-30,.12);g.box(-46,-86,92,172,16,'#1c2030',5);g.box(-38,-72,76,140,8,'#5ae08a',0,soft=False);g.tx('GỌI',0,-16,30,'#0a4a2a');g.tx('XE',0,18,30,'#0a4a2a');g.pop()
        if t>1.4:
            for i in range(3):heart(g,760+i*70-60,700-((t*160+i*60)%260),.7,'#ff6a8a')
    elif n=='bye':
        bg(g,t);v=ease((t-d*.45)/(d*.55))**2*900;xe(g,250,GY,.78,xo,t,'smile' if xo<.1 else 'n',(.8,0),rot=sin(t*4)*.05)
        x=770+v;g.shadow(x,1394,360,40,.45);g.push(x,1390,0,1.12);g.blob([(-190,-190),(-130,-330),(110,-330),(190,-190)],'#ffd83a',7);g.box(-112,-306,106,110,16,'#2a2a5a',5);g.box(14,-306,120,110,16,'#a8dcf2',5);g.c.save();g.c.rectangle(-108,-302,98,102);g.c.clip();head(g,-60,-222,.58,0,mood='smile',lk=(0,0),helmet=False,blush=.5);g.c.restore()
        g.box(-300,-200,600,140,50,'#ffd83a',7);g.box(-60,-376,130,46,12,'#ffffff',5);g.tx('TAXI',4,-341,36,'#222');g.ell(292,-140,16,26,'#fff9d0',4);wheel(g,-180,-56,60,v*.02);wheel(g,180,-56,60,v*.02);g.pop();limb(g,(x-70,1160),(x-150,1080+sin(t*12)*26),12,'#2f9be8',26);hand(g,x-150,1080+sin(t*12)*26)
        if v>60:smoke(g,x-340,1380,t)
    elif n=='options':
        rays(g,t,'#1b8a5a','#2aa870');title(g,'ĐÃ UỐNG RƯỢU BIA?',t,'#fff',270,92,13)
        for i,(a,s,tt) in enumerate((('#2f9be8','GỌI XE',.2),('#ff8a3a','NGƯỜI NHÀ ĐÓN',.36),('#9a5ae0','NGỦ LẠI',.56))):
            if t<d*tt:continue
            k=back((t-d*tt)/.3);g.push(540,440+i*232,0,k);g.box(-430,-100,860,200,46,a,9);g.ell(-310,0,76,76,'#ffffff',6,soft=False)
            if i==0:g.push(-310,28,0,.26);g.blob([(-130,-90),(-90,-190),(80,-190),(130,-90)],'#ffd83a',14);g.box(-210,-100,420,90,34,'#ffd83a',14);wheel(g,-120,-6,46,t*6);wheel(g,120,-6,46,t*6);g.pop()
            elif i==1:head(g,-340,4,.32,0,mood='smile');head(g,-282,8,.32,0,mood='smile',who='nu')
            else:g.ell(-306,-4,40,40,'#ffd83a',5);g.ell(-288,-14,34,34,'#ffffff',0,soft=False);g.tx('z',-280,-6,40,'#5a3aa0');g.tx('Z',-258,-26,48,'#5a3aa0')
            g.tx(s,-200,26,74,al='l',maxw=590);g.pop()
        xe(g,500,1450,.62,xo,t,'smile' if t<d*.8 else 'angry',(0,-.4))
    elif n=='cta':
        rays(g,t,'#3a1a78','#5a2aa0');title(g,'ĐÃ UỐNG RƯỢU BIA',t,'#fff',280,96,14);title(g,'KHÔNG LÁI XE!',max(0,t-.7),'#ffd83a',440,132,14);xe(g,480,1300,1.12,xo,t,'smile' if t<1 else 'n',(sin(t*1.6)*.4,0),rot=sin(t*4)*.05)
        if t>2.6:tag(g,'GỬI ÔNG BẠN "CÓ HAI LON THÔI"',540,560,'#e0522a',t-2.6,44)
DAY=Street(False)
