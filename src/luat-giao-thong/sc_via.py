from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'may':(3,1.12,0),'via':(6,1.1,0),'be':(1,1.0,3)}
HEAD='DỰ BÁO THỜI TIẾT VỈA HÈ'
FINE_TAGS=('fine','pts')
SOFT=('girl','sorry','heart')
ST=Street(False,57)
def cl(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-250,60),ra=(250,60),bl=0,c='#ffffff',t=0):
    """cô Mây dẫn chương trình, gốc giữa mặt, rộng ~430"""
    g.push(x,y+sin(t*2.4)*8,rot,s)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*170,40),p,sx*-22,'#8fb8e8',22);g.ell(p[0],p[1],28,28,'#ffffff',5)
    g.blob([(-215,50),(-225,-30),(-160,-90),(-110,-150),(-20,-185),(80,-165),(140,-110),(215,-50),(225,40),(170,105),(70,120),(-40,125),(-150,112)],c,8)
    g.ell(-90,-110,40,20,'#ffffff',0,soft=False,al=.8)
    # nơ và khuyên tai
    g.push(110,-150,.35);g.blob([(0,0),(-60,-36),(-64,30)],'#ff5a8a',5);g.blob([(0,0),(60,-36),(64,30)],'#ff5a8a',5);g.ell(0,0,16,16,'#ffd83a',4);g.pop()
    for sx in(-1,1):
        eye(g,sx*62,-22,44,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#2a5aa8');k={'angry':.34,'sad':-.36}.get(mood,0)
        g.ln([(sx*62-30,-84+sx*k*30),(sx*62+30,-84-sx*k*30)],'#5a78a8',11);g.ln([(sx*98,-46),(sx*118,-64)],'#2a1530',8);g.glow(sx*110,34,34,'#ff5a7a',.6)
    mouth(g,0,56,86,o,mood,'#e8476a');g.pop()
def vi(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,sweat=0,mess=0,t=0,arms=None):
    """bác Vỉa Hè: tấm gạch lát có mặt, gốc giữa mặt, rộng ~560 cao ~400"""
    g.push(x,y,rot,s);g.shadow(0,215,300,30)
    if arms:
        for p,sx in((arms[0],-1),(arms[1],1)):limb(g,(sx*250,30),p,sx*-24,'#a8877a',28);g.ell(p[0],p[1],34,34,'#f0d8c0',5)
    g.box(-290,-200,580,400,40,'#d8a888',9);c=g.c;c.save();g.rr(-286,-196,572,392,38);c.clip()
    for i in range(4):
        for j in range(3):
            if (i+j)%2:c.rectangle(-290+i*145,-200+j*134,145,134);g.col('#c8937a',.6);c.fill()
    for i in range(1,4):g.ln([(-290+i*145,-200),(-290+i*145,200)],'#a87860',4)
    for j in range(1,3):g.ln([(-290,-200+j*134),(290,-200+j*134)],'#a87860',4)
    c.restore()
    for i in range(6):g.box(-290+i*97,176,97,44,4,'#e8453c' if i%2 else '#ffffff',4)
    for sx in(-1,1):
        eye(g,sx*92,-56,56,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#5a3a1a');k={'angry':.36,'sad':-.36}.get(mood,0)
        g.ln([(sx*92-44,-134+sx*k*40),(sx*92+44,-134-sx*k*40)],'#f4f0ea',22,4)
    mouth(g,0,96,110,o,mood);g.ell(0,8,30,22,'#c07a60',5)
    for sx in(-1,1):g.blob([(0,34),(sx*50,26),(sx*110,46),(sx*138,30),(sx*112,72),(sx*50,66)],'#f4f0ea',4)
    if mess:
        g.blob([(-250,-196),(-120,-210),(-60,-190),(-70,-120),(-100,-150),(-140,-90),(-170,-150),(-210,-60),(-236,-150)],'#e8652a',5)
        for i in range(4):g.ln([(-230+i*40,-180),(-214+i*40,-130),(-236+i*40,-80+i*9)],'#fff6e0',9,2)
        g.ell(-120,-172,24,18,'#e83a2a',4)
    if sweat:
        for i in range(4):q=(sweat*1.2+i*.25)%1;g.ell((-250,260,-210,225)[i],-150+q*240,11,17,'#6fc8ff',3)
    g.pop()
def walk(g,off,t,foot=True):
    """phố với vỉa hè rộng: đứng ở y~1340; lòng đường từ 1440"""
    c=g.c;c.set_source_surface(ST.sky,0,0);c.paint()
    for i,(y,k) in enumerate(((270,1.1),(430,.8),(190,.7))):cloud(g,(i*470+t*14-off*.06)%1500-200,y,k)
    scroll(g,ST.far,off*.22,1440);c.save();c.translate(0,-70);c.rectangle(-60,0,W+120,1230);c.clip();scroll(g,ST.near,off,2160);c.restore()
    g.lin(0,1086,0,1400,(0,'#e8c0a0'),(1,'#d09a7c'));c.rectangle(-60,1086,W+120,320);c.fill()
    for y0,y1 in((1086,1160),(1160,1260),(1260,1400)):g.ln([(-60,y1),(W+60,y1)],'#a87860',4)
    for i in range(-3,14):
        x=(i*170-off)%(170*14)-340;k=lambda y:(y-1086)*-.35
        c.new_path();c.move_to(x,1086);c.line_to(x-110,1400);g.col('#a87860');c.set_line_width(4);c.stroke()
    for i in range(12):x=(i*120-off)%1440-180;c.rectangle(x,1400,120,38);g.col('#e8453c' if i%2 else '#ffffff');c.fill()
    g.ln([(-60,1400),(W+60,1400)],'#7a5a50',5);g.lin(0,1438,0,H,(0,'#6b7080'),(1,'#474b5a'));c.rectangle(-60,1438,W+120,500);c.fill()
def car(g,x,y,s,c,flip=1,t=0,mood=None):
    g.shadow(x,y+4,250*s,28*s);g.push(x,y);g.c.scale(s*flip,s);g.blob([(-170,-150),(-110,-262),(90,-262),(170,-150)],c,6);g.box(-96,-242,92,86,12,'#a8dcf2',4);g.box(12,-242,100,86,12,'#a8dcf2',4);g.box(-240,-160,480,116,44,c,6);g.ell(228,-108,12,18,'#fff3b0',4);g.ell(-230,-108,10,16,'#ff5a3c',4)
    for q in(-140,140):wheel(g,q,-46,48,t*8)
    g.pop()
def tornado(g,x,y,s,t,o=0,mood='sly',c='#8fa8c8'):
    g.push(x,y,0,s)
    for i in range(9):
        w=60+i*34;yy=230-i*56;dx=sin(t*6+i*.7)*22;g.ell(dx,yy,w,40,mix(c,'#ffffff',(i%2)*.3),5)
        a=t*9+i;g.ln([(dx+cos(a)*w*.8,yy+sin(a)*22),(dx+cos(a+.5)*w*.9,yy+sin(a+.5)*26)],'#ffffff',8)
    head(g,sin(t*6+6)*18,-330,1.35,o,mood=mood,lk=(sin(t*3)*.6,.2),rot=sin(t*5)*.12)
    for i in range(6):
        a=t*4+i*1.05;px,py=cos(a)*330,-40+sin(a)*90+i*22;g.push(px,py,a*2);[lambda:g.box(-26,-16,52,32,5,'#fff7e0',4),lambda:g.ell(0,0,20,20,'#e8453c',4),lambda:g.box(-20,-20,40,40,4,'#d8a888',4)][i%3]();g.pop()
    g.pop()
def studio(g,t,a='#1b5ad0',b='#6ac0ff'):
    g.lin(0,0,0,H,(0,a),(1,b));g.c.paint();r=random.Random(5)
    for i in range(9):y=(i*230+t*30)%2000-60;g.ln([(0,y),(540,y-60),(W,y+10)],hx('#ffffff',.13),10)
def bun(g,x,y,s,t,o=0,mood='smile',wind=0):
    """hàng bún riêu của cô Ba"""
    g.push(x,y,0,s);g.shadow(0,8,260,30);person(g,10,-20,.95,o,who='nu',shirt='#8a5ae0',mood=mood,helmet=False,lh=(-110,-60 if wind else 30),rh=(110,-60 if wind else 30),sweat=wind)
    g.box(-220,-190,440,190,14,'#36a88a',7);g.tx('BÚN RIÊU',0,-76,72,'#ffe48a');g.box(-90,-260,170,80,20,'#c8d0dc',6);g.ell(-5,-262,84,20,'#e8652a',5)
    for i in range(3):q=(t*.6+i/3)%1;g.ln([(-50+i*45,-290-q*80),(-36+i*45,-316-q*80),(-50+i*45,-342-q*80)],hx('#ffffff',.7*(1-q)),10)
    for i in range(3):g.ell(130+i*2,-200-i*16,46,14,'#ffffff',4)
    g.pop()
def girl(g,x,y,s,o=0,mood='n',lk=(0,0),walk=None,bl=0,flip=-1,**k):
    g.push(x,y);g.c.scale(flip,1);g.box(-104*s,-262*s,64*s,130*s,20*s,'#ff9a2e',5);person(g,0,0,s,o,who='nu',mood=mood,lk=(lk[0]*flip,lk[1]),walk=walk,helmet=False,shirt='#ffffff',bl=bl,**k);g.pop()
def rain(g,t,n=18):
    r=random.Random(9)
    for i in range(n):
        q=(t*.55+r.random())%1;x=40+r.random()*1000;g.push(x,-80+q*1500,sin(q*9+i)*.5,1);g.box(-52,-70,104,140,6,'#fff7e0',5,soft=False);g.tx('BIÊN LAI',0,-34,20,'#e8263c');[g.box(-38,-14+j*22,76-(j%2)*24,8,2,'#b0a890',0) for j in range(3)];g.pop()
def draw(g,n,t,d,T,o):
    te,ma,vo,nu,be=o('teo'),o('may'),o('via'),o('nu'),o('be');bl=1 if T%3.1<.12 else 0;GW=1350
    if n=='hook':
        rays(g,t,'#c81e3a','#e83a50',540,900);title(g,'TIN BÃO KHẨN CẤP',t,'#fff',285,100,14);title(g,'BÃO SỐ… TÈO!',max(0,t-.5),'#ffd83a',430,128,15)
        tornado(g,760,1010,.95,t);cl(g,290,960,.95,ma,'shock' if ma<.1 else 'n',(.7,0),sin(t*7)*.04,la=(-220,120),ra=(270,-70+sin(t*10)*30),bl=bl,t=t)
    elif n=='map':
        studio(g,t);g.push(560,800,0,back(t/.3));g.box(-430,-400,860,800,40,'#bfe8b0',9,soft=False);c=g.c;c.save();g.rr(-426,-396,852,792,38);c.clip()
        g.col('#8a90a0');c.rectangle(-60,-400,120,800);c.rectangle(-430,-60,860,120);c.fill();[g.box(a,b,250,220,18,q,5) for a,b,q in((-370,-350,'#f6c95a'),(110,-350,'#ef8a6a'),(-370,120,'#9ab4ee'),(110,120,'#f2a7bd'))]
        r=random.Random(3);[g.box(-400+i*70,(-46 if i%2 else 8),58,34,9,['#e8453c','#2f9be8','#ffb52e','#36b86a'][i%4],3) for i in range(12)];[g.box((-46 if i%2 else 8),-380+i*66,34,56,9,['#c07aff','#2f9be8','#e8453c'][i%3],3) for i in range(12)]
        c.restore()
        for i in range(3):
            a=t*5+i*2.09;c.new_path()
            for k in range(26):q=k/25;rr_=30+q*150;(c.move_to if k==0 else c.line_to)(cos(a+q*3.4)*rr_,sin(a+q*3.4)*rr_)
            g.col('#d8263c',.9);c.set_line_width(26);c.stroke()
        g.ell(0,0,58,58,'#ffffff',6);head(g,0,6,.46,0,mood='sly')
        if t>d*.5:
            q=ease((t-d*.5)/.5);g.poly([(80,-84),(80+q*180,-84),(80+q*180,-116),(80+q*250,-66),(80+q*180,-16),(80+q*180,-48),(80,-48)],'#ffd83a',7);tag(g,'HỄ KẸT LÀ LEO LỀ',0,-250,'#e8263c',t-d*.5,66)
        g.pop();cl(g,220,1290,.6,ma,'n',(.6,-.5),0,la=(-210,110),ra=(260,-130+sin(t*7)*20),bl=bl,t=t);tag(g,'BẢN ĐỒ BÃO',560,330,'#1b3a8a',t,68)
    elif n=='jam':
        walk(g,300,t);[car(g,x,1590 if i%2 else 1560,.8,c,1,0) for i,(x,c) in enumerate(())];car(g,960,1440,.95,'#5a8ae0');car(g,-10,1440,.95,'#ffb52e');bike(g,470,1452,1.05,0,'#e8453c',rider=rider(g,te,mood='angry' if te>.1 else 'sly',lk=(cos(t*3)*.8,-.4),bl=bl,sweat=t))
        k=back((t-.2)/.3) if t>.2 else 0;bubble(g,770,480,420,230,max(k,.001),(-190,230));g.tx('PÍP! PÍP!',0,-14,70,'#e8263c');g.tx('kẹt 10 phút rồi',0,62,44,'#5a3a50',F2);g.pop()
    elif n=='climb':
        q=ease((t-.2)/.7);off=max(0,t-.8)*520;walk(g,300+off,t);j=sin(q*pi);g.push(400+q*40,1470-q*120-j*70,-.3*j);ride(g,0,0,T*18,'sly',lk=(.8,0),s=1.05,y=0);g.pop();smoke(g,120,1430-q*90,t);title(g,'LEO LỀ RỒI!',t,'#ffd83a',330,140,15)
        if t>.9:dash(g,t,9)
        cl(g,880,560,.62,ma,'shock' if ma<.1 else 'n',(-.6,.7),0,la=(-230,130),ra=(220,-60),bl=bl,t=t)
    elif n=='ouch':
        g.lin(0,0,0,H,(0,'#ffd8a0'),(1,'#e8a070'));g.c.paint();j=sin(t*40)*8*(t<1.2);vi(g,540+j,1110,1.4,vo,'shock' if vo<.1 else 'angry',(sin(t*3)*.5,-.7),sin(t*18)*.015,sweat=t,t=t)
        x=140+(t/d)*820;ride(g,x,0,T*20,'sly',lk=(.8,0),s=.58,y=834+abs(sin(t*14))*-12);title(g,'ỐI GIỜI ƠI!',t,'#e8263c',310,120,14)
    elif n=='bun':
        walk(g,T*430,t);q=clamp((t-.7)/1.6);bun(g,780-q*200,GW-q*q*560,1.05*(1-.25*q),t,0,'shock',1) if 1 else None;ride(g,300,0,T*18,'n',lk=(.8,-.3),s=1.0,y=GW+20);dash(g,t,14)
        for i in range(9):
            p=(t*1.1+i/9)%1;g.push(640-p*760,1000-sin(p*pi)*520+i*20,p*9+i);[lambda:g.ell(0,0,46,18,'#ffffff',5),lambda:g.ell(0,0,26,22,'#e83a2a',4),lambda:g.blob([(-40,0),(0,-20),(40,0),(0,16)],'#4ab85a',4)][i%3]();g.pop()
        title(g,'GIÓ GIẬT CẤP 10!',t,'#fff',320,112,14)
    elif n=='jump':
        walk(g,900,t);q=clamp((t-d*.32)/(d*.42));ride(g,150+ease(t/d)*120,0,T*18,'n',lk=(.9,-.6),s=.86,y=GW+20,tilt=0);x=430+q*430;y=GW-sin(q*pi)*620
        g.push(x,y,sin(q*pi)*.35);person(g,0,0,1.15,0,lh=(-150,-110),rh=(150,-110),mood='shock' if t>d*.3 else 'smile',shirt='#f4f0f8',helmet=False,walk=t*14 if 0<q<1 else None,lk=(-.6,.4));g.blob([(-118,-420),(-60,-496),(30,-500),(110,-440),(60,-470),(-40,-462)],'#e8e8f0',5);g.pop()
        if q>=1:title(g,'8 MÉT! KỶ LỤC!',t-d*.74,'#ffd83a',330,120,14);tag(g,'ĐIỂM: 10 – 10 – 10',540,470,'#1b8a5a',t-d*.74,60)
        else:tag(g,'ĐANG TẬP DƯỠNG SINH…',540,330,'#1b6ab0',t,56)
    elif n in('horn','fish'):
        walk(g,1500,t);girlx=0
        if n=='horn':
            for i,(x,c) in enumerate(((860,'#ffb52e'),(1000,'#4ad07a'))):person(g,x,GW-60+i*50,.82,0,shirt=c,helmet=False,mood='shock',lk=(-.9,0),lh=(-120,-110),rh=(120,-110),who='nu' if i else 'teo')
            ride(g,370,te,0,'angry',lk=(.8,0),s=1.12,y=GW+30,bl=bl,sweat=t);[g.tx('BÍP!',650+((t*2+i/3)%1)*160,660-i*110,90-i*8,'#ffd83a',F1,12) for i in range(3)]
        else:
            vi(g,540,1130,1.25,vo,'angry' if t<d*.6 else 'sly',(0,0),sin(t*4)*.02,bl,t=t);k=back((t-d*.55)/.35) if t>d*.55 else 0;title(g,'VỈA HÈ = ĐI BỘ',t,'#fff',320,108,14)
            for i in range(3):
                g.push(240+i*300,640-abs(sin(t*7+i))*50,sin(t*9+i)*.15,max(k,.001));g.blob([(-90,0),(-30,-44),(50,-36),(80,0),(50,36),(-30,44)],['#ff8a3a','#4ab8ff','#ffd83a'][i],6);g.poly([(-80,0),(-130,-40),(-130,40)],['#ff8a3a','#4ab8ff','#ffd83a'][i],6);eye(g,40,-8,16,(.4,0));[g.ln([(sx*22,40),(sx*24,84)],'#33343f',9) or shoe(g,sx*24-6,92) for sx in(-1,1)];g.pop()
    elif n=='rain':
        studio(g,t,'#2a3a6a','#6a80b0');rain(g,t);cl(g,540,800,1.35,ma,'smile' if ma<.1 else 'n',(0,0),sin(t*3)*.03,la=(-290,-60+sin(t*8)*30),ra=(290,-60-sin(t*8)*30),bl=bl,t=t,c='#c8d4ea');title(g,'MƯA BIÊN LAI!',t,'#ffd83a',330,128,15);person(g,540,1500,.95,0,mood='sad',lk=(0,-.9),sweat=t,lh=(-110,-150),rh=(110,-150))
    elif n in('fine','pts'):
        rays(g,t,*(('#d8561a','#ee7032') if n=='fine' else ('#1b4a9a','#2a62ba')))
        if n=='fine':panel(g,t,'XE MÁY','chạy trên vỉa hè','4–6 CỦ','NGHỊ ĐỊNH 168/2024',d*.6,'#b8321a',540)
        else:
            q=t>d*.55;title(g,'−2 ĐIỂM!' if q else 'GIÓ LẠNH TRÀN VỀ',t-d*.55 if q else t,'#ffd83a' if q else '#fff',310,140 if q else 96,15);g.push(540,650,-.02,back(t/.3));g.box(-440,-220,880,440,40,'#fff3d0',9,soft=False);g.tx('BẰNG LÁI CỦA TÈO',0,-140,60,'#c8263c')
            for i in range(12):
                x=-340+(i%6)*136;y=-50+(i//6)*130
                if i>=10 and q:u=t-d*.55;heart(g,x,y,1.0,'#b8d8f0');heart(g,x+u*90,y+u*u*700,1.1,'#7ac0ff')
                else:heart(g,x,y,1.15+.05*sin(t*6+i))
            g.tx('CÒN 10 ĐIỂM' if q else '12 ĐIỂM',0,192,60,'#5a2030');g.pop()
            r=random.Random(2);[g.tx('❄',(r.random()*1080+t*160)%1080,(r.random()*1500+t*230)%1500,56,'#ffffff','DejaVu Sans') for i in range(16)]
        vi(g,330,1190,.72,vo,'angry',(.5,-.2),0,bl,t=t);person(g,830,1490,.95,0,mood='shock' if n=='fine' else 'sad',lk=(-.4,-.8),lh=(-125,-150) if n=='fine' else(-40,-30),rh=(125,-150) if n=='fine' else(40,-30),sweat=t)
        if n=='pts':g.ln([(790,1300),(870,1300)],'#fff',.1)
    elif n=='house':
        walk(g,700,t);g.box(620,700,360,390,10,'#ffe0a0',8);g.poly([(580,710),(800,540),(1020,710)],'#e8453c',8);g.box(720,860,160,230,8,'#8a5a3a',6);tag(g,'NHÀ TÈO',800,790,'#1b6ab0',t,44)
        q=ease((t-d*.5)/(d*.35));x=330+q*160;y=1460-q*330
        if q>0:
            for sx in(-1,1):g.push(x-120,y-240,sx*sin(t*22)*.4-.3);g.blob([(0,0),(-60,-130),(-190,-170),(-170,-70),(-110,0)],'#ffffff',6);g.pop()
        ride(g,x,te,0,'n' if te else 'sad',lk=(.7,-.5),s=1.0,y=y,bl=bl,tilt=-.12*q)
        if t<d*.5:[g.tx('?',180+i*130,520-20*sin(t*5+i),110,'#ffd83a',F1,11) for i in range(3)]
        else:title(g,'BAY VÀO?',t-d*.5,'#fff',340,130,14)
    elif n=='rule':
        g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#5fb868'));g.c.paint();c=g.c;g.col('#565b6c');c.rectangle(0,1130,W,H);c.fill();g.lin(0,860,0,1100,(0,'#e8c0a0'),(1,'#d8a888'));c.rectangle(0,860,W,240);c.fill();[g.ln([(i*120,860),(i*120,1100)],'#a87860',4) for i in range(10)];g.ln([(0,980),(W,980)],'#a87860',4);[(c.rectangle(i*90,1100,90,32),g.col('#e8453c' if i%2 else '#fff'),c.fill()) for i in range(12)];[(c.rectangle(i*220+40,1380,120,14),g.col('#ffe9a0'),c.fill()) for i in range(5)]
        g.box(90,470,360,330,16,'#ffe0a0',8);g.poly([(60,480),(270,350),(480,480)],'#e8453c',8);g.box(200,640,140,160,6,'#8a5a3a',6);g.tx('NHÀ',270,600,58,'#5a3020');b=d*.5
        from sc_cuu import top
        q=ease(t/(b*.8));top(g,270,1290-q*430,'moto','#e8453c',1.35);g.poly([(400,1070),(400,900),(368,900),(420,830),(472,900),(440,900),(440,1070)],'#1fb457',6);tag(g,'ĐI NGANG VÀO NHÀ: ĐƯỢC',400,300,'#1b8a5a',max(0,t-.3),46) if t>.3 else None
        if t>b:
            u=t-b;top(g,560+u*170,970,'moto','#5a8ae0',1.35,pi/2);g.push(820,700,0,back(u/.3));g.ell(0,0,96,96,'#e8263c',7);[g.ln([(-44*sx,-44),(44*sx,44)],'#fff',26) for sx in(-1,1)];g.pop();tag(g,'CHẠY DỌC: BỊ PHẠT!',700,520,'#e8263c',u,52)
        vi(g,300 if t<b else 220,1290,.5,vo,'smile' if t<b and vo<.1 else('n' if t<b else 'angry'),(.4,-.6),0,bl,t=t) if 0 else None
    elif n=='all':
        walk(g,2100,t);[ride(g,x,0,0,'n',lk=(.6,0),s=.72,y=y,col=c) for x,y,c in((900,1240,'#5a8ae0'),(640,1230,'#4ac07a'))];ride(g,380,te,0,'sad' if te<.1 else 'n',lk=(-.3,-.6),s=1.12,y=GW+40,bl=bl);title(g,'“AI CŨNG LEO MÀ!”',t,'#fff',330,104,14)
    elif n=='stat':
        studio(g,t,'#0a2a6a','#3a80d0');q=ease((t-d*.12)/(d*.62));g.push(540,600,-.02,back(t/.3));g.box(-450,-300,900,600,50,'#ffffff',9,soft=False);g.box(-450,-300,900,120,50,'#1b3a8a',0);g.tx('SỐ LIỆU NĂM 2026',0,-216,66,'#ffd83a');g.tx('chỉ 1 đội CSGT ở Sài Gòn đã xử lý',0,-116,48,'#3a3050',F2,maxw=820);g.tx(f'HƠN {int(2500*q):,}'.replace(',','.'),0,70,170,'#e8263c',F3,maxw=820);g.tx('xe máy chạy trên vỉa hè',0,170,56,'#3a3050',F2);g.tx('Nguồn: báo Tiền Phong, 16/12/2026',0,250,36,'#8a8098',F2);g.pop()
        cl(g,300,1150,.78,ma,'n',(.5,-.5),0,la=(-230,110),ra=(260,-130+sin(t*7)*20),bl=bl,t=t);person(g,820,1490,.95,0,mood='shock',lk=(-.3,-1),sweat=t)
    elif n=='alert':
        rays(g,t,'#8a1230','#b01e40');k=.5+.5*sin(t*12);g.glow(540,300,500,'#ff3a4a',.5*k);title(g,'TIN MỚI NHẬN!',t,'#ffd83a',300,124,15)
        cl(g,540,640,.95,ma,'shock',(0,.6),0,la=(-260,-60),ra=(260,-60),bl=0,t=t);g.box(120,900,840,480,30,'#ffffff',9);c=g.c;c.save();g.rr(130,910,820,460,24);c.clip();g.col('#a8dcf8');c.paint();g.col('#e0b090');c.rectangle(100,1230,900,200);c.fill();[g.ln([(i*130-40,1230),(i*130-90,1400)],'#a87860',4) for i in range(10)];girl(g,760-t*40,1340,.92,0,'smile',(-.5,0),walk=t*8);ride(g,60+t*50,0,T*16,'sly',s=.8,y=1350);c.restore();tag(g,'TRỰC TIẾP',250,960,'#e8263c',t,40)
    elif n=='brake':
        sp=max(0,1-t/.7);off=2600-250*sp*sp;walk(g,off,t);girl(g,850,GW,.95,0,'shock',(-.7,-.2),lh=(-60,-20),rh=(60,-20));ride(g,360-sp*60,te,sp*8,'shock',lk=(.9,.1),s=1.08,y=GW+20,tilt=.13*(1-ease(t/.9)),sweat=t);smoke(g,150,1340,t,9) if t<1.2 else None;title(g,'KÉTTTT!',t,'#fff',340,170,16)
    elif n in('girl','sorry'):
        g.lin(0,0,0,H,(0,'#ffd0a8'),(1,'#fff0d0'));g.c.paint();g.glow(540,700,700,'#ffffff',.7);g.c.rectangle(0,1330,W,H);g.col('#e0b090');g.c.fill();[g.ln([(i*150,1330),(i*150-160,1920)],'#b88a70',4) for i in range(10)]
        if n=='girl':girl(g,540,1620,1.95,be,'n' if be else 'sad',(0,-.2),lh=(-50,-10),rh=(50,-10),bl=bl)
        else:
            girl(g,810,1500,1.15,0,'n',(-.6,-.2),bl=bl);person(g,330,1560,1.45,te,mood='sad',lk=(.7,.3),lean=.08,lh=(-50,0),rh=(70,-10),bl=bl)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#8a4a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(44)]
        vi(g,540,1190,1.1,vo,'sad' if vo<.1 else 'n',(0,-.3),0,bl,t=t);title(g,'DẢI ĐẤT NHỎ CỦA NGƯỜI ĐI BỘ',max(0,t-.3),'#ffd83a',330,66,12);q=t*3
        x=(t/d)*260
        g.glow(540,800,420,'#ffd88a',.5);person(g,250+x,972,.68,0,mood='smile',shirt='#c8a8e8',helmet=False,walk=q*2);girl(g,430+x,972,.52,0,'smile',walk=q*2.4,flip=1);person(g,610+x*.9,972,.66,0,mood='smile',who='nu',helmet=False,walk=q*2);g.blob([(250+x-70,972-290),(250+x-40,972-338),(250+x+22,972-340),(250+x+72,972-294),(250+x+40,972-316),(250+x-30,972-314)],'#e8e8f0',3)
        g.ln([(250+x+68,972-120),(250+x+74,972)],'#8a5a3a',10,2)
    elif n=='down':
        q=ease((t-.2)/.9);walk(g,2600,t);person(g,250+q*30,GW+q*110,1.0,te,mood='smile' if te<.1 else 'n',walk=t*9 if q<1 else None,rh=(150,-20),lk=(.7,0),bl=bl);bike(g,620+q*30,GW+20+q*120,1.0,q*5,'#e8453c');girl(g,930,GW-60,.72,0,'smile',(-.4,0),rh=(110,-150+sin(t*12)*14),bl=bl);title(g,'XUỐNG LÒNG ĐƯỜNG',t,'#ffd83a',330,100,14)
    elif n=='sun':
        walk(g,900,t);bun(g,700,GW,1.1,t,0,'smile');person(g,260,GW+10,1.0,0,mood='smile',shirt='#f4f0f8',helmet=False,lh=(-150,-100+sin(t*3)*20),rh=(150,-100-sin(t*3)*20));cl(g,690,560,.72,ma,'smile' if ma<.1 else 'n',(.3,.3),0,la=(-240,-40),ra=(250,-60+sin(t*8)*30),bl=bl,t=t);[g.poly([(190+cos(a)*130,385+sin(a)*130),(190+cos(a+.16)*180,385+sin(a+.16)*180),(190+cos(a+.32)*130,385+sin(a+.32)*130)],'#ffd83a',4) for a in np.arange(t*.6,t*.6+6.2,.785)];g.ell(190,385,116,116,'#ffd83a',7);[eye(g,190+sx*38,375,20,(0,0),0,0,'happy') for sx in(-1,1)];mouth(g,190,421,50,0,'smile')
    elif n=='clear':
        ST.draw(g,T*620,t);ride(g,430,te,T*18,'smile' if te<.1 else 'n',lk=(.6,-.2),s=1.15,y=GY+20+sin(t*25)*3,bl=bl);dash(g,t,8);title(g,'CHỜ CÓ 5 PHÚT!',t,'#ffd83a',330,120,14)
    elif n=='storm':
        studio(g,t,'#3a0a4a','#c03a6a');tornado(g,700,960,1.05,t,0,'sly','#d87aa8') if 0 else None
        for i in range(9):w=80+i*44;yy=1330-i*62;dx=sin(t*7+i*.7)*26;g.ell(620+dx,yy,w,44,mix('#e87ab0','#ffffff',(i%2)*.35),5)
        head(g,620+sin(t*7+6)*20,700,1.7,0,mood='angry',who='nu',lk=(0,.2),rot=sin(t*8)*.06,helmet=False)
        if int(t*5)%4==0:g.poly([(930,380),(850,600),(910,600),(850,800),(1010,540),(940,540),(990,380)],'#ffe84a',6)
        cl(g,230,1130,.68,ma,'shock' if ma<.1 else 'n',(.7,-.5),sin(t*20)*.03,la=(-190,120),ra=(230,-100),t=t);title(g,'SIÊU BÃO ×10!',t if t<d*.55 else t-d*.55,'#ffd83a',330,136,15)
    elif n in('nu','ok'):
        g.lin(0,0,0,H,(0,'#ffb0c8'),(1,'#ffe8d0'));g.c.paint();[heart(g,120+i*170,(1500-t*120-i*210)%1500,.7,'#ff8ab0') for i in range(6)] if n=='ok' else None
        if n=='nu':person(g,640,1640,1.85,nu,who='nu',mood='angry',lk=(-.7,.1),helmet=False,lh=(-110,20),rh=(60,-60+sin(t*14)*8),bl=0);person(g,190,1560,.95,0,mood='sad',lk=(.7,-.6),sweat=t,lh=(-40,-30),rh=(40,-30));title(g,'MẤY GIỜ RỒI?!',t,'#e8263c',330,130,15)
        else:person(g,740,1540,1.4,nu,who='nu',mood='smile' if nu<.1 else 'n',lk=(-.6,0),helmet=False,lh=(-120,-40),bl=bl);person(g,330,1540,1.4,0,mood='smile',lk=(0,0),rh=(120,-40),bl=bl);title(g,'EM THA!',t,'#e8476a',330,150,15)
    elif n=='wipe':
        g.lin(0,0,0,H,(0,'#a8e0f8'),(1,'#e8c0a0'));g.c.paint();vi(g,540,850,1.6,vo,'sad' if vo<.1 else 'angry',(-.5,-.6),sin(t*3)*.015,bl,mess=1,t=t);title(g,'AI LAU ĐÂY?',t,'#fff',330,136,15);x=790+sin(t*9)*40;person(g,870,1600,1.0,0,mood='sad',lk=(-.6,-.7),lh=(-150+sin(t*12)*30,-90),rh=(60,30),sweat=t);g.box(870-150+sin(t*12)*30-50,1600-150-190-40,96,60,14,'#7ad0ff',5)
    elif n=='cta':
        rays(g,t,'#1b5ad0','#3a7ae8');title(g,'KẸT THÌ CHỜ',t,'#fff',285,120,14);title(g,'ĐỪNG LEO LỀ!',max(0,t-.6),'#ffd83a',430,128,15);cl(g,340,830,.95,ma,'smile' if ma<.1 else 'n',(.2,.2),sin(t*4)*.03,la=(-240,-60+sin(t*8)*40),ra=(240,60),bl=bl,t=t);vi(g,610,1210,.85,0,'smile',(0,0),sin(t*3)*.02,t=t);person(g,890,1080,.0001) if 0 else None
        if t>2.2:tag(g,'GỬI NGƯỜI HAY LEO LỀ',540,560,'#e0522a',t-2.2,56)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    A('hook',.05,s.beep(880,.12),.2);A('hook',.25,s.beep(880,.12),.2);A('hook',.5,s.whoosh(1.4,200,1200),.35);A('map',d('map')*.5,s.pop(),.3);A('jam',.1,s.horn(.3),.2);A('jam',.6,s.horn(.5),.18);A('climb',0,s.motor(d('climb'),90,180),.28);A('climb',.55,s.thud(),.5)
    A('ouch',.05,s.boing(),.3);A('ouch',0,s.motor(d('ouch'),120,170),.16);A('bun',.2,s.whoosh(2.0,200,1500),.5);A('bun',.7,s.up(),.12);A('jump',d('jump')*.32,s.boing(),.35);A('jump',d('jump')*.74,s.up(),.25);[A('horn',.05+k*.5,s.horn(.3),.2) for k in range(3)];A('fish',d('fish')*.55,s.pop(),.35)
    [A('rain',.1+k*.2,s.sw(900,500,.08),.12) for k in range(10)];A('fine',.05,s.thud(),.5);[A('fine',.9+k*.16,s.coin(),.12) for k in range(5)];A('fine',d('fine')*.6,s.pop(),.2);A('pts',.05,s.whoosh(1.0,500,2500),.3);A('pts',d('pts')*.55,s.buzz(.4,110),.25)
    A('house',d('house')*.5,s.whoosh(.6,300,1500),.3);A('rule',.3,s.ding(),.22);A('rule',d('rule')*.5,s.buzz(.4,120),.22);[A('stat',d('stat')*.12+k*.16,s.beep(1300,.03),.12) for k in range(int(d('stat')*.62/.16))];A('stat',d('stat')*.76,s.ding(1568),.2);[A('alert',.05+k*.2,s.beep(1000,.1),.18) for k in range(4)]
    A('brake',0,s.bp(s.R.normal(size=int(.8*s.sr)),1800,3200)*np.exp(-s.T(.8)*3),.45);[A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)];A('down',.6,s.thud(),.25);A('sun',.05,s.up(),.2);A('clear',0,s.motor(d('clear'),100,170),.2);A('storm',.05,s.whoosh(2.4,80,900),.6);A('storm',d('storm')*.55,s.thud(),.6);A('nu',.03,s.thud(),.4);A('ok',.1,s.ding(),.2);A('wipe',.1,s.boing(),.22);A('cta',.05,s.up(),.2);A('cta',2.2,s.pop(),.3)
