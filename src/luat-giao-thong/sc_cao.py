from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel,phone
from sc_nguoc import bigcar
VOICES={'ve':(1,1.12,1),'me':(9,1.05,1)}
HEAD='TÀU VŨ TRỤ TÈO'
FINE_TAGS=('f1','pts','acc','car1','car2')
SOFT=('small','heart','sorry')
DY=Street(False,61)
WS='#eef3fa'
def _sp(g):
    g.lin(0,0,0,H,(0,'#0b0a35'),(.5,'#2a1660'),(1,'#5a2478'));g.c.paint();r=random.Random(12)
    for x,y,q,c in((200,500,420,'#ff5aa0'),(900,900,480,'#3a8aff'),(300,1400,460,'#8a4aff')):g.glow(x,y,q,c,.35)
    for i in range(170):a=1.5+r.random()*3.2;g.ell(r.random()*W,r.random()*H,a,a,r.choice(['#ffffff','#ffe9a8','#a8d8ff']),0,soft=False,al=.4+.6*r.random())
SP=tile(W,_sp)
def space(g,t,v=0):
    g.c.set_source_surface(SP,0,0);g.c.paint()
    for i in range(9):star(g,(i*137+60-t*v*(1+i%3))%1160-40,(i*331)%1300+120,10+7*sin(t*4+i),'#fff6c0',0,t*.5+i)
def planet(g,x,y,r,c='#ff9a4a',ring=True):
    if ring:g.push(x,y,-.3);g.ell(0,0,r*1.7,r*.42,'#ffe0a0',6,soft=False,al=.8);g.pop()
    g.ell(x,y,r,r,c,6);g.ell(x-r*.3,y-r*.1,r*.2,r*.14,dk(c,.15),0,soft=False);g.ell(x+r*.25,y+r*.35,r*.26,r*.16,dk(c,.15),0,soft=False)
    if ring:g.push(x,y,-.3);g.c.new_path();g.c.save();g.c.scale(r*1.7,r*.42);g.c.arc(0,0,1,.12,pi-.12);g.c.restore();g.col('#ffe0a0');g.c.set_line_width(r*.2);g.c.stroke();g.pop()
def earth(g,x,y,r):
    g.glow(x,y,r*1.5,'#5ac0ff',.6);g.ell(x,y,r,r,'#3a8ae8',7)
    for a,b,c,d in((-.4,-.35,.34,.24),(.32,-.1,.26,.34),(-.2,.42,.36,.2)):g.blob([(x+r*(a-c),y+r*b),(x+r*a,y+r*(b-d)),(x+r*(a+c),y+r*b),(x+r*(a+.1),y+r*(b+d))],'#4ab85a',4)
def sat(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,t=0,la=(-170,200),ra=(170,200)):
    """bé Vệ Tinh, trung tâm điều khiển. gốc = giữa mặt"""
    g.push(x,y+sin(t*2.5)*9,rot,s)
    for sx in(-1,1):
        g.ln([(sx*120,10),(sx*200,10)],'#aab4c4',18,4);g.push(sx*290,10,sx*.05*sin(t*2));g.box(-94,-84,188,168,12,'#2a5ad0',7);[g.ln([(-94+i*63,-80),(-94+i*63,80)],'#8ab8ff',4) for i in(1,2)];g.ln([(-90,0),(90,0)],'#8ab8ff',4);g.pop()
    g.ln([(0,-130),(0,-190)],'#aab4c4',12,3);g.push(0,-214,.35+.1*sin(t*3));g.blob([(-66,-20),(0,26),(66,-20),(34,14),(0,30),(-34,14)],'#e8eef6',5);g.ln([(0,16),(0,-34)],'#aab4c4',7);g.ell(0,-40,13,13,'#ff5a5a' if int(t*4)%2 else '#ffb0b0',4);g.pop()
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*84,110),p,sx*-18,'#aab4c4',22);g.ell(p[0],p[1],26,26,'#ffffff',4)
    g.blob([(-134,-30),(-96,-118),(0,-140),(96,-118),(134,-30),(120,90),(60,142),(-60,142),(-120,90)],'#ffc93a',8);g.box(-104,-88,208,170,60,'#fff3d8',5)
    for sx in(-1,1):eye(g,sx*46,-18,37,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#2a5aa8');g.glow(sx*84,34,26,'#ff6a8a',.6)
    k={'angry':.4,'sad':-.4}.get(mood,0)
    if k:[g.ln([(sx*46-24,-70+sx*k*22),(sx*46+24,-70-sx*k*22)],'#8a5a1a',11) for sx in(-1,1)]
    mouth(g,0,46,54,o,mood,'#e8476a')
    g.c.new_path();g.c.arc(0,-10,142,pi*1.12,pi*1.88);g.col('#33343f');g.c.set_line_width(15);g.c.stroke();g.ell(-136,-8,24,36,'#33343f',4);g.ell(136,-8,24,36,'#33343f',4);g.ln([(-130,24),(-90,96),(-40,88)],'#33343f',8);g.ell(-36,88,13,10,'#e8453c',3)
    g.pop()
def dome(g,x,y,s):
    g.ell(x,y,176*s,182*s,'#bfe8ff',0,soft=False,al=.2);g.c.new_path();g.c.save();g.c.translate(x,y);g.c.scale(176*s,182*s);g.c.arc(0,0,1,0,2*pi);g.c.restore();g.col('#ffffff',.85);g.c.set_line_width(7*s+1);g.c.stroke();g.ln([(x-128*s,y-76*s),(x-108*s,y-112*s),(x-70*s,y-140*s)],'#ffffff',13*s)
def astro(g,x,y,s,o=0,**k):
    g.push(x,y,0,s);g.box(-96,-300,192,170,30,'#aab4c4',6);g.pop();person(g,x,y,s,o,shirt=WS,**k);dome(g,x,y-386*s,s)
def ship(g,x,y,s,te=0,xe=0,t=0,mood='n',lk=(.5,0),fm='n',flk=(0,0),tilt=0,fire=1,bl=0,a=0,rh=None):
    """xe máy gắn tên lửa, Tèo mặc đồ phi hành gia"""
    c,s1=cos(tilt),sin(tilt)
    g.push(x,y,tilt,s);
    if fire:
        for k_,(w,cc) in enumerate(((52,'#ff5a2a'),(34,'#ffb02e'),(18,'#fff6b0'))):L=(230-k_*60)*fire*(1+.18*sin(t*40+k_));g.poly([(-330,-150-w),(-330-L,-150),(-330,-150+w)],cc,0,soft=False)
    g.box(-340,-206,170,112,40,'#dfe6f0',7);g.poly([(-300,-206),(-250,-290),(-210,-206)],'#e8453c',5);g.box(-352,-196,26,92,8,'#5a6070',5);g.pop()
    bike(g,x,y,s,a,'#e8453c',face=dict(o=xe,mood=fm,lk=flk,bl=bl),rider=lambda:(rider(g,te,mood=mood,lk=lk,bl=bl,col=WS,rh=rh or (214,-96))(),dome(g,-112,-508,1)),tilt=tilt)
def hway(g,t,v=1,y=1000):
    """cao tốc giữa vũ trụ"""
    space(g,t,60*v);g.lin(0,y,0,H,(0,'#4a4a86'),(1,'#23224e'));g.c.rectangle(-40,y,W+80,H);g.c.fill()
    g.box(-60,y-46,1200,26,8,'#c9d2de',5);[g.box((i*200-t*900*v)%1200-60,y-50,22,70,4,'#aab4c4',4) for i in range(6)]
    for yy,w in((y+130,12),(y+330,18)):[g.poly([(a,yy),(a+170,yy),(a+160,yy+w),(a-14,yy+w)],'#fff',0,soft=False) for a in [((i*330-t*1300*v)%1320)-200 for i in range(4)]]
    g.ln([(-40,y+26),(1120,y+26)],'#ffd83a',9)
def comet(g,x,y,s,c,t,truck=False,mood='smile'):
    """ô tô bay vèo như sao băng, chạy về bên phải"""
    for k_,(w,cc,a) in enumerate(((130,'#ff7ad0',.45),(86,'#ffb02e',.55),(44,'#fff6c0',.8))):g.poly([(x-60*s,y-150*s-w*s),(x-(1150-k_*200)*s,y-150*s),(x-60*s,y-150*s+w*s)],hx(cc,a),0,soft=False)
    if truck:
        g.push(x,y,0,s);[wheel(g,q,-60,64,t*20) for q in(-300,-170,210)];g.box(-400,-520,480,440,20,'#3a9a6a',8);g.tx('XE TẢI',-160,-270,96,'#fff');g.box(90,-410,240,330,40,'#ff9a2a',8);g.box(180,-370,130,120,16,'#a8dcf2',5);g.ell(326,-130,16,28,'#fff9d0',4);g.pop()
    else:bigcar(g,x,y,s,c,t*20,mood=mood)
def hsign(g,x,y,s,sub='CẤM XE MÁY'):
    g.push(x,y,0,s);g.ln([(-150,130),(-150,620)],'#8d96a5',24,5);g.ln([(150,130),(150,620)],'#8d96a5',24,5);g.box(-300,-140,600,280,26,'#1b8a4a',9);g.rr(-280,-120,560,240,18);g.col('#fff');g.c.set_line_width(7);g.c.stroke();g.tx('ĐƯỜNG CAO TỐC',0,-24,70,maxw=520);g.box(-230,16,460,86,16,'#e8263c',5);g.tx(sub,0,80,58,maxw=420);g.pop()
def nobike(g,x,y,s,t=0):
    g.push(x,y,0,s);g.ell(0,0,200,200,'#e8263c',9);g.ell(0,0,156,156,'#ffffff',5,soft=False);bike(g,0,86,.42,0,'#3a3a4a');g.ln([(-116,-116),(116,116)],'#e8263c',34);g.pop()
def rib(g,x,y,r,s):
    g.push(x,y,r,s);g.blob([(-80,-30),(0,-60),(70,-36),(84,20),(10,56),(-70,34)],'#b85a2a',6);[g.ln([(-46+i*36,-34),(-54+i*36,26)],'#7a3414',8) for i in range(4)];g.ln([(70,-6),(140,-20)],'#fff3e0',22,4);g.ell(146,-32,14,14,'#fff3e0',3);g.ell(146,-10,14,14,'#fff3e0',3);g.pop()
def box_(g,x,y,r,s):
    g.push(x,y,r,s);g.box(-100,-50,200,104,16,'#ffffff',6);g.ell(-34,-50,56,24,'#fffdf4',4);g.ell(50,-50,38,18,'#4aa84a',4);g.tx('CƠM',0,30,52,'#e8453c');g.pop()
def draw(g,n,t,d,T,o):
    te,ve,xe,me=(o(k) for k in('teo','ve','xe','me'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        space(g,t,30);planet(g,900,560,90);c=int(t/.42)
        if t<1.15:
            ship(g,600,1360,1.15,0,0,t,'n',(.5,-.3),'shock',(.2,-.2),tilt=-.05+sin(t*50)*.008,fire=.3+t*.4);k=t%.42;g.tx(str(3-min(2,c)),540,560,330*(1.25-ease(k/.2)*.25),'#ffd83a',F3,ol=20);[smoke(g,300,1360,t+i*.3,6) for i in range(3)]
        else:
            u=t-1.15;ship(g,580+sin(t*3)*30,1400-ease(u/.7)*50,1.08,0,0,t,'smile',(.5,-.3),'shock',(.3,-.3),tilt=-.32+sin(t*20)*.012,fire=1.4);title(g,'XE MÁY',u,'#fff',310,140,17);title(g,'VÀO CAO TỐC?!',max(0,u-.25),'#ffd83a',460,124,17)
    elif n=='ready':
        space(g,t);planet(g,190,470,80,'#7ad0c8');astro(g,540,1620,1.85,te,mood='smile' if te<.1 else 'n',lk=(.2,-.1),lh=(-100,40),rh=(178,-150) if t<d*.5 else(130,-40),bl=bl);title(g,'TÈO SẴN SÀNG!',t,'#ffd83a',300,112,15)
    elif n=='stop':
        space(g,t);sat(g,540,680,1.25,ve,'shock' if t<d*.3 else 'angry',(0,.1),sin(t*8)*.03,bl=bl,t=t,la=(-200,110+sin(t*12)*30),ra=(200,110-sin(t*12)*30));nobike(g,540,1170,.95*back((t-d*.4)/.3)) if t>d*.4 else None;title(g,'DỪNG LẠI!',t,'#ff6a60',310,140,16)
    elif n in('map','mode'):
        space(g,t);g.push(540,830,-.03,back(t/.3));g.box(-330,-430,660,900,70,'#22243a',10);g.box(-296,-380,592,800,36,'#cfeec8',5)
        g.poly([(-296,60),(296,-120),(296,-40),(-296,140)],'#fff',3);g.poly([(-120,420),(-40,420),(60,-380),(-20,-380)],'#ffd05a',3);g.ln([(-76,360),(-20,20),(180,-60)],'#2a6ae8',22,4);g.ell(-76,360,26,26,'#2a6ae8',6);g.push(200,-90);g.blob([(-34,-60),(34,-60),(0,10)],'#e8263c',5);g.ell(0,-66,38,38,'#e8263c',5);g.ell(0,-66,14,14,'#fff',0);g.pop()
        a=n=='mode' and t>d*.62
        for i,(s_,c) in enumerate((('Ô TÔ',not a),('XE MÁY',a))):g.box(-280+i*285,-370,272,104,30,'#1fa050' if c else '#8a90a0',6);g.tx(s_,-144+i*285,-298,58)
        g.pop()
        if n=='map':person(g,880,1560,1.15,te,mood='smile' if te<.1 else 'n',lk=(-.6,-.5),shirt=WS,lh=(-140,-90),bl=bl);title(g,'SỚM NỬA TIẾNG!',t,'#ffd83a',300,104,15)
        else:
            sat(g,820,1190,.62,ve,'angry' if not a else 'smile',(-.7,-.5),0,bl=bl,t=t,la=(-230,-40));title(g,'SAI CHẾ ĐỘ RỒI!' if not a else 'CHỌN XE MÁY!',t-d*.62 if a else t,'#ff8a80' if not a else '#5af08a',300,104,15)
            if t>d*.35:q=ease((t-d*.35)/(d*.25));hand(g,420+q*290,575-q*8,38)
    elif n in('galaxy','comet','speed'):
        hway(g,t,.5 if n!='comet' else .35)
        if n=='galaxy':hsign(g,820-t*60,560,.8);ship(g,480+sin(t*4)*20,1390,1.15,te,0,t,'shock' if te>.1 else 'smile',(.6,0),'shock',(.2,-.2),fire=1,a=t*20)
        elif n=='comet':
            for i,(c,y) in enumerate((('#5a8ae0',1030),('#e85aa0',1090),('#4ac0a0',1050))):x=-500+((t+.2-i*d*.3)/.75)*2100;comet(g,x,y,.75,c,t) if -500<x<2600 else None
            ship(g,540+sin(t*40)*4,1410,1.2,0,xe,t,'shock',(sin(t*6)*.7,-.2),'shock' if xe<.1 else 'sad',(sin(t*6)*.6,-.3),fire=.3,a=t*8);title(g,'VÈO! VÈO! VÈO!',t,'#ffd83a',310,120,16)
        else:
            x=-300+t/d*1500;comet(g,x,1090,.95,'#5a8ae0',t);g.push(760,640,0,back(t/.3));g.ell(0,0,215,215,'#e8263c',9);g.ell(0,0,164,164,'#ffffff',5,soft=False);g.tx('120',0,56,160,'#22243a',F3);g.pop();sat(g,270,700,.72,ve,'n',(.6,0),0,bl=bl,t=t,ra=(210,40));ship(g,430,1400,.8,0,0,t,'shock',(.4,-.5),'shock',(.2,-.4),fire=.4,a=t*14);title(g,'120 KM/GIỜ!',t,'#fff',300,120,16)
    elif n=='wind':
        hway(g,t,.4);x=-700+ease(t/(d*.45))*2600;comet(g,x,1090,.95,'',t,True) if x<1850 else None;q=clamp((t-d*.3)/(d*.55));w=1 if .15<q<.9 else 0;ship(g,430,1410,1.15,te,0,t,'shock',(.5,-.6),'shock',(.2,-.3),tilt=.05*w*sin(t*30),fire=.3,a=t*8,rh=(170,-250) if q>.1 else None);box_(g,560+q*420,930-q*430,q*9,1.1);[g.ln([(i*150-200+t*1500*(1+i%2)*.4%600,620+i*90),(i*150+t*1500*(1+i%2)*.4%600,600+i*90)],hx('#ffffff',.6),8) for i in range(6)];title(g,'BAY HỘP CƠM!',max(0,t-d*.35),'#ffd83a',310,128,16) if t>d*.35 else None
    elif n=='orbit':
        space(g,t);earth(g,540,790,240)
        its=[(rib,1.5),(box_,.9)]
        for back_ in(1,0):
            if not back_:g.push(540,790);g.c.rectangle(-700,-700,1400,1400);g.pop();g.c.new_path()
            for i,(f,s_) in enumerate(its):
                a=.35+t/d*2.9+i*3
                if (sin(a)<0)==bool(back_):f(g,540+cos(a)*390,790+sin(a)*130,t*2+i,s_*(1+.2*sin(a)))
            if back_:earth(g,540,790,240)
        ship(g,300,1440,.62,0,xe,t,'sad',(.6,-.8),'n',(.5,-.6),fire=.5);title(g,'SƯỜN BAY QUANH QUỸ ĐẠO!',t,'#ffd83a',310,80,14)
    elif n=='ask':
        space(g,t);planet(g,900,560,80,'#ff8ab0');astro(g,540,1640,1.85,te,mood='sad' if te<.1 else 'n',lk=(-.4,-.6),lh=(-150,-70),rh=(150,-70),bl=bl);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',300,104,15)
    elif n in('f1','pts','acc','car1','car2'):
        rays(g,t,*{'f1':('#1b4a8a','#2a62aa'),'pts':('#a81a3a','#c83450'),'acc':('#c8561a','#e07030'),'car1':('#5a2a8a','#7440aa'),'car2':('#1b7a6a','#2a9a86')}[n])
        a={'f1':('XE MÁY ĐI VÀO CAO TỐC','áp dụng cho xe mô tô, xe gắn máy','4–6 CỦ','NGHỊ ĐỊNH 168/2024'),'pts':('XE MÁY ĐI VÀO CAO TỐC','ngoài tiền phạt, còn bị','TRỪ 6 ĐIỂM','BẰNG LÁI CÓ 12 ĐIỂM'),'acc':('XE MÁY GÂY TAI NẠN','do đi vào đường cao tốc','10–14 CỦ','ĐỪNG THỬ NHÉ!'),'car1':('Ô TÔ TRÊN CAO TỐC','lùi, quay đầu, đi ngược chiều','30–40 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI'),'car2':('Ô TÔ TRÊN CAO TỐC','dừng, đỗ không đúng nơi quy định','12–14 CỦ','TRỪ 6 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.6,{'f1':'#0e2a5a','pts':'#5a0a1e','acc':'#8a3208','car1':'#32104e','car2':'#0a4a40'}[n],560);sat(g,260,1150,.62,ve,'angry' if n in('pts','car1') else 'n',(.6,-.4),sin(t*4)*.03,bl=bl,t=t,ra=(200,-40+sin(t*9)*26))
        if n=='pts':
            for i in range(12):lost=i>=6 and t>d*.45;heart(g,610+(i%4)*108,1040+(i//4)*105+(ease((t-d*.45)/.5)*30 if lost else 0),.95,'#ff3b55' if not lost else '#6a4a5a')
        elif n=='car1':g.push(780,1400);g.c.scale(-1,1);bigcar(g,0,0,.72,'#e8a02e',0);g.pop();g.push(830,1050,0,.8);g.blob([(110,-60),(20,-90),(-60,-40),(-60,20),(-110,20),(-30,90),(40,20),(-6,20),(0,-20),(50,-30),(110,-10)],'#ffd83a',7);g.pop()
        elif n=='car2':bigcar(g,780,1400,.72,'#5a8ae0',0,mood='sleepy' if 0 else 'smile');[g.tx('z',830+i*46,1130-((t*50+i*46)%130),64+i*10,'#fff',ol=6) for i in range(3)]
        else:ship(g,800,1390,.66,0,0,t,'shock',(-.3,-.8),'sad' if n=='f1' else 'dizzy',(-.4,-.4),fire=0)
    elif n in('back','no'):
        hway(g,t,0 if n=='back' else -.0)
        if n=='back':
            q=ease((t-d*.3)/.4);g.push(540,0);g.c.scale(1-2*q if abs(1-2*q)>.08 else .08,1);ship(g,0,1390,1.2,te,0,t,'sly',(.6,0),'shock',(0,0),fire=.6);g.pop();title(g,'QUAY ĐẦU NHÉ?',t,'#ffd83a',310,118,16)
        else:
            sat(g,540,720,1.35,ve,'angry',(0,.1),sin(t*14)*.04,bl=0,t=t,la=(-190,-40),ra=(190,-40));g.push(540,1210,sin(t*20)*.03,back((t-.3)/.3) if t>.3 else 0);g.ell(0,0,175,175,'#e8263c',9);g.box(-120,-30,240,60,8,'#ffffff',0,soft=False);g.pop();title(g,'TUYỆT ĐỐI KHÔNG!',t,'#ff6a60',310,110,16)
    elif n in('broke','sos','rail'):
        hway(g,0 if n!='broke' else t,0);g.c.rectangle(-40,1330,W+80,40);g.col('#ffd83a',.0);g.c.fill()
        if n=='broke':bigcar(g,640,1330,1.15,'#5a8ae0',0,mood='shock');[smoke(g,930,1010,t+i*.2,6) for i in range(2)];sat(g,230,560,.5,0,'n',(.6,.5),0,t=t);astro(g,230,1500,1.0,te,mood='n' if te else 'shock',lk=(.7,0),rh=(140,-40),bl=bl);title(g,'Ô TÔ HỎNG THÌ SAO?',t,'#fff',310,96,15)
        elif n=='sos':
            k=0 if t<d*.27 else(1 if t<d*.48 else 2);bigcar(g,770,1300,.9,'#5a8ae0',0,mood='n')
            if k>=1 and int(t*5)%2:[g.glow(x,1160,120,'#ffb02e',.95) for x in(500,1035)]
            if k==2:
                g.push(170,1290,0,back((t-d*.48)/.3));g.poly([(0,-190),(110,0),(-110,0)],'#e8263c',9);g.poly([(0,-120),(56,-32),(-56,-32)],'#fff6e0',5,soft=False);g.tx('!',0,-38,76,'#22243a');g.pop();q=ease((t-d*.6)/.5);g.ln([(200,1350),(200+300*q,1350)],'#ffd83a',12,3);g.tx('ÍT NHẤT 150 M',350,1420,62,'#ffd83a',ol=9) if q>.5 else None
            for i,(s_,c) in enumerate((('1. VÀO LÀN KHẨN CẤP','#1b6ab0'),('2. BẬT ĐÈN CẢNH BÁO','#c8761a'),('3. ĐẶT BIỂN BÁO','#c8263c'))):
                if k>=i:tag(g,s_,620,320+i*125,c,t-(0,d*.27,d*.48)[i],62)
            sat(g,170,800,.42,ve,'n',(.5,.3),0,bl=bl,t=t)
        else:
            bigcar(g,760,1330,.85,'#5a8ae0',0)if False else None;g.c.rectangle(0,1000,W,H);g.col('#1e2a4a',.0);g.c.fill()
            for i,(w,c,s_) in enumerate((('nu','#ff7fae',1.1),('teo','#36a06a',1.2),('nu','#ffb52e',.75))):person(g,220+i*230,1000 if i<9 else 0,s_*.95,0,who=w,shirt=c,helmet=False,mood='smile',lk=(.3,0),bl=bl)
            g.box(-60,900,1200,60,12,'#c9d2de',7);[g.box(60+i*240,900,34,150,6,'#aab4c4',5) for i in range(5)];bigcar(g,560,1400,.9,'#5a8ae0',0,dr=False);sat(g,935,690,.4,ve,'smile' if ve<.1 else 'n',(-.6,.3),0,bl=bl,t=t);title(g,'RA NGOÀI RÀO CHẮN!',t,'#5af08a',310,92,15);bubble(g,680,440,330,120,back((t-d*.6)/.3),(-150,110),'#ffd83a') if t>d*.6 else None
            if t>d*.6:g.tx('A LÔ, CỨU HỘ!',0,16,40,'#22243a',maxw=290);g.pop()
    elif n=='small':
        hway(g,t*.15,.3);g.c.rectangle(0,0,W,H);g.col('#0a0828',.35);g.c.fill();g.glow(540,1000,560,'#ffe9a8',.4);bike(g,440,1390,1.35,0,'#e8453c',face=dict(o=xe,mood='sad',lk=(-.3,-.3),bl=bl));q=(t*1.4)%1;g.ell(612,925+q*130,13,20,'#6fc8ff',4)
    elif n=='heart':
        space(g,t,8);a=t>d*.48
        if not a:sat(g,540,700,1.0,ve,'n',(0,.3),0,bl=bl,t=t);[g.tx(str(3-i),290+i*250,1230,190,'#ffd83a' if t>.5+i*.5 else hx('#ffffff',.25),F3,ol=12 if t>.5+i*.5 else 0) for i in range(3)]
        else:
            u=t-d*.48;g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a4a6a'));g.c.paint();g.glow(540,900,620,'#ffc890',.5);g.push(790,620,0,back(u/.3));g.ell(0,0,190,190,'#fff7e6',12,soft=False);[g.ln([(sin(i*pi/6)*150,-cos(i*pi/6)*150),(sin(i*pi/6)*168,-cos(i*pi/6)*168)],'#3a2a50',9) for i in range(12)];g.ln([(0,0),(sin(2.4)*90,-cos(2.4)*90)],'#3a2a50',15);b=u*1.2;g.ln([(0,0),(sin(b)*140,-cos(b)*140)],'#e8263c',9);g.pop()
            mom(g,400,1500,1.6,0,'sad',(.6,-.4),bl=bl,lh=(-50,10),rh=(50,10));title(g,'MẸ ĐANG CHỜ CON',u,'#ffd83a',330,100,14)
    elif n=='sorry':
        space(g,t);earth(g,830,620,130);astro(g,470,1590,1.75,te,mood='sad' if t<d*.4 else 'n',lk=(.6,-.4),lh=(-60,0),rh=(60,0),bl=bl);heart(g,830,620,1.4*(1+.1*sin(t*6))*back((t-.4)/.4)) if t>.4 else None
    elif n=='land':
        DY.draw(g,300,t);y=700+ease(t/(d*.6))*690;q=t>d*.6
        if not q:g.blob([(230,y-760),(330,y-900),(540,y-960),(750,y-900),(850,y-760),(540,y-800)],'#ff8a3a',8);[g.ln([(260+i*140,y-780),(500+i*20,y-430)],'#fff',5) for i in range(5)]
        ship(g,540,min(y,1390),1.0,0,0,t,'smile' if q else 'n',(.3,0),'smile' if q else 'shock',(0,0),fire=0,tilt=0 if q else sin(t*4)*.06,bl=bl)
        title(g,'HẠ CÁNH AN TOÀN!' if q else 'CỨU HỘ ĐẾN RỒI!',t-d*.6 if q else t,'#5af08a' if q else '#fff',310,100,15);sat(g,890,620,.42,ve,'smile' if ve<.1 else 'n',(-.6,.5),0,bl=bl,t=t)
        if q:[star(g,540+cos(i+t*2)*(320+i*10),900+sin(i*2.1+t)*280,22,rot=t*3) for i in range(8)]
    elif n in('home','dish','again'):
        g.lin(0,0,0,1240,(0,'#ffe0b0'),(1,'#ffc890'));g.c.paint();g.c.rectangle(0,1240,W,H);g.lin(0,1240,0,H,(0,'#c98a5a'),(1,'#7a4a30'));g.c.fill();g.c.rectangle(0,1226,W,18);g.col('#fff3dc');g.c.fill()
        if n=='home':g.box(90,480,420,770,12,'#8a5a3a',9);g.box(120,510,360,740,8,'#8fd3f5',5);astro(g,330,1480,1.4,te,mood='smile' if te<.1 else 'n',lk=(.6,0),rh=(140,-150+sin(t*14)*24),lh=(-90,30),bl=bl);mom(g,840,1480,1.3,0,'n',(-.6,0),bl=bl);title(g,'PHI HÀNH GIA TÈO!',t,'#1b4a8a',310,100,14)if False else title(g,'PHI HÀNH GIA TÈO!',t,'#fff',310,100,14)
        else:
            g.box(560,1180,560,300,14,'#8fb8c8',8);[plate_(g,810+sin(i*1.9+t*2)*(4+i*1.3),1170-i*38,i) for i in range(int(min(22,4+t*14)) if n=='dish' else 22)]
            if n=='dish':mom(g,300,1520,1.5,me,'angry' if me<.1 else 'n',(.5,-.1),bl=bl,lh=(-90,30),rh=(150,-120+sin(t*12)*20));title(g,'RỬA CHÉN ĐI CON!',t,'#fff',290,104,15)
            else:astro(g,310,1560,1.6,te,mood='sad' if te<.1 else 'n',lk=(.5,-.7),lh=(-80,20),rh=(110,-60),bl=bl,sweat=t);title(g,'XIN BAY LẠI…',t,'#ffd83a',290,120,15)
    elif n=='cta':
        space(g,t,20);title(g,'XE MÁY',t,'#fff',285,120,15);title(g,'KHÔNG VÀO CAO TỐC!',max(0,t-.5),'#ffd83a',430,92,15);sat(g,540,860,1.05,ve,'smile' if ve<.1 else 'n',(0,0),sin(t*4)*.04,bl=bl,t=t,la=(-200,70),ra=(210,20+sin(t*9)*40));ship(g,330,1430,.7,0,0,t,'smile',(.3,0),'smile',(0,0),fire=.6);nobike(g,850,1260,.62)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY ĐI NHẦM',540,560,'#e0522a',t-2.0,54)
def plate_(g,x,y,i):g.ell(x,y,150-(i%3)*12,30,['#ffffff','#d8ecff','#ffe6ee'][i%3],5);g.ell(x,y-5,92,15,'#e8eef6',3)
def mom(g,x,y,s,o=0,mood='smile',lk=(0,0),bl=0,**k):
    person(g,x,y,s,o,who='nu',shirt='#8a5ab0',helmet=False,mood=mood,lk=lk,bl=bl,**k);g.push(x,y-376*s,0,s);g.ell(0,-128,46,36,'#2b1a22',5);g.ln([(-64,-82),(-30,-104),(14,-112)],'#d0c8d0',9);g.pop()
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    rad=lambda:np.concatenate([s.beep(1200,.06),np.zeros(int(.04*s.sr)),s.beep(1500,.06)])
    [A('hook',.05+k*.42,s.beep(880,.14),.3) for k in range(3)];A('hook',1.2,s.whoosh(.8,80,900),.35);A('hook',1.2,s.thud(),.5)
    for n in('ready','stop','mode','sos','land'):A(n,.0,rad(),.2)
    A('stop',.05,s.buzz(),.2);A('stop',d('stop')*.4,s.pop(),.3);A('map',.05,s.pop(),.25);A('mode',d('mode')*.62,s.ding(1568),.3);A('galaxy',0,s.motor(d('galaxy'),100,180),.25);A('galaxy',.1,s.up(),.2);[A('comet',.05+k*d('comet')*.3,s.whoosh(.7,300,3500),.5) for k in range(3)];A('speed',.1,s.whoosh(1,200,2500),.45);A('wind',.05,s.whoosh(1.1,60,1200),.85);A('wind',d('wind')*.35,s.boing(),.25);[A('orbit',.1+k*.4,s.ding(700+k*120,.3),.13) for k in range(5)];A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','pts','acc','car1','car2'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('pts',d('pts')*.45,s.down(),.2);A('back',d('back')*.3,s.whoosh(.4),.4);A('no',.03,s.buzz(.5,110),.28);A('no',.3,s.thud(),.45);A('broke',.05,s.down(),.25);[A('sos',d('sos')*q,s.pop(),.32) for q in(0.02,.27,.48)];[A('sos',d('sos')*.27+k*.4,s.beep(900,.05),.1) for k in range(6)];A('rail',.05,s.ding(1318),.25);[A('heart',.5+k*.5,s.beep(660,.1),.12) for k in range(3)];[A('heart',d('heart')*.5+k*.6,s.beep(1500,.02),.2) for k in range(6)]
    A('land',.1,s.sw(900,300,1.4,1),.12);A('land',d('land')*.6,s.up(),.28);A('home',.03,s.ding(1568),.25);[A('dish',.05+k*.11,s.beep(1800+k*60,.03),.13) for k in range(16)];A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
