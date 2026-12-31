from lib import *
from sc_den import title,dash,smoke,tag,ride,stopline
from sc_dt import panel
from sc_nguoc import bigcar
VOICES={'gt':(6,1.12,1),'ti':(2,1.15,3)}
HEAD='GƯƠNG THẦN KỂ LUẬT'
FINE_TAGS=('f1','f3','std')
SOFT=('mom','wave','heart')
ST=Street(False,55)
GD='#f2b52e'
def gt(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-250,150),ra=(250,150),bl=0,t=0,crown=1,arms=1,bag=0,legs=0):
    """Gương Thần: gương bầu dục khung vàng, đội vương miện. gốc = giữa mặt"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):limb(g,(sx*60,210),(sx*66,330+(sin(t*12)*sx*20 if legs>1 else 0)),0,dk(GD,.2),26);g.blob([(sx*66-34,356),(sx*66-26,322),(sx*66+22,320),(sx*66+54,356)],'#7a3ab8',5)
    if arms:limb(g,(-170,90),la,22,dk(GD,.1),28);limb(g,(170,90),ra,-22,dk(GD,.1),28)
    for i in range(16):a=i*pi/8;g.ell(cos(a)*196,sin(a)*222,30,30,GD,5)
    g.ell(0,0,196,222,GD,8);g.ell(0,0,164,190,'#cfeefa',6)
    g.c.save();g.c.translate(0,0);g.c.scale(160,186);g.c.new_path();g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip()
    q=(t*.35%1.6)*500-300;g.poly([(q-60,-200),(q,-200),(q-130,200),(q-190,200)],hx('#ffffff',.55),0,soft=False);g.poly([(q+20,-200),(q+44,-200),(q-86,200),(q-110,200)],hx('#ffffff',.55),0,soft=False);g.c.restore()
    for sx in(-1,1):eye(g,sx*58,-30,42,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#5a3ab0');g.glow(sx*108,30,34,'#ff6a8a',.6)
    k={'angry':.4,'sad':-.4}.get(mood,0);[g.ln([(sx*58-30,-96+sx*k*26),(sx*58+30,-96-sx*k*26)],'#5a3a8a',12) for sx in(-1,1)]
    mouth(g,0,64,78,o,mood)
    g.blob([(-70,28),(-34,14),(0,26),(34,14),(70,28),(92,12),(40,42),(0,36),(-40,42),(-92,12)],'#8a5ab0',4)
    if crown:g.poly([(-96,-196),(-112,-296),(-54,-246),(0,-326),(54,-246),(112,-296),(96,-196)],'#ffd83a',7);[g.ell(a,b,15,15,c,4) for a,b,c in((-112,-298,'#ff5a8a'),(0,-328,'#5ad0ff'),(112,-298,'#ff5a8a'),(0,-228,'#e8263c'))]
    if arms:[g.ell(p[0],p[1],30,30,'#ffffff',5) for p in(la,ra)]
    if bag:suit(g,ra[0]+6,ra[1]+16,.9)
    g.pop()
def suit(g,x,y,s):
    g.push(x,y,0,s);g.c.new_path();g.c.arc(0,20,34,pi,2*pi);g.col('#5a3420');g.c.set_line_width(14);g.c.stroke();g.box(-100,20,200,140,20,'#b8683a',7);[g.box(q,20,22,140,4,'#8a4a24',4) for q in(-66,44)];g.pop()
def ti(g,x,y,s,o=0,mood='smile',lk=(0,0),rot=0,bl=0,t=0,sh=1):
    """gương tí hon, kính đen"""
    g.push(x,y,rot,s);g.ln([(0,90),(0,190)],'#4a4a5a',14,4);[limb(g,(sx*84,40),(sx*140,-20+sin(t*9+sx)*18),sx*-10,'#ff7ad0',18) for sx in(-1,1)]
    g.ell(0,0,104,104,'#ff5ab8',7);g.ell(0,0,80,80,'#d8f4ff',4);g.poly([(-50,-50),(-24,-66),(-60,20),(-72,0)],hx('#ffffff',.7),0,soft=False)
    if sh:[g.box(q,-34,54,36,14,'#1a1626',4) for q in(-60,6)];g.ln([(-10,-24),(10,-24)],'#1a1626',9);[g.ln([(a,-28),(a+14,-10)],'#7a76b0',5) for a in(-46,20)]
    else:[eye(g,sx*32,-16,26,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood) for sx in(-1,1)]
    mouth(g,0,38,42,o,mood);g.pop()
def rear(g,t,v=1.):
    """đường phía sau nhìn trong gương, tâm (0,0), rộng ±520"""
    g.lin(0,-420,0,0,(0,'#4ab0f0'),(1,'#d8f4ff'));g.c.rectangle(-560,-460,1120,460);g.c.fill();g.c.rectangle(-560,-20,1120,520);g.col('#7ac070');g.c.fill()
    for i,(a,w,h,c) in enumerate(((-540,170,260,'#f6c95a'),(-370,130,180,'#ef8a6a'),(-240,90,110,'#7ec8b8'),(150,90,120,'#f2a7bd'),(240,130,190,'#9ab4ee'),(370,190,270,'#e8b98a'))):g.box(a,-h,w,h,6,c,5);[g.box(a+w*.15+(j%2)*w*.4,-h+24+(j//2)*62,w*.28,36,4,'#fff3c8',3) for j in range(4 if h>170 else 2)]
    g.poly([(-60,-20),(60,-20),(520,480),(-520,480)],'#5c6172',0,soft=False)
    for i in range(6):q=((i/6-t*.6*v)%1)**2;y=-20+q*470;w=4+q*22;g.poly([(-w/2,y),(w/2,y),(w*.7,y+14+q*70),(-w*.7,y+14+q*70)],'#fff',0,soft=False)
def mirror(g,x,y,s,fn,rot=0,c='#2a2c3a',a=470,b=350,stem=1):
    g.push(x,y,rot,s)
    if stem:g.ln([(0,b-20),(-60,b+380)],'#5a6070',40,6)
    g.ell(0,0,a,b,c,10);g.c.save();g.c.scale(a-36,b-36);g.c.new_path();g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip();g.push();fn();g.pop()
    g.poly([(-a*.62,-b*.8),(-a*.45,-b*.9),(-a*.9,b*.1),(-a*.94,-b*.12)],hx('#ffffff',.28),0,soft=False);g.c.restore();g.pop()
def truckf(g,x,y,s,o=0,mood='smile',lk=(0,0),bl=0,t=0):
    g.push(x,y+sin(t*30)*2,0,s);[g.box(sx*150-44,-60,88,90,16,'#22232c',6) for sx in(-1,1)];g.box(-230,-560,460,300,24,'#fff3dc',8);g.box(-210,-440,420,410,50,'#e8453c',9);g.box(-176,-400,352,170,30,'#bfeaff',7)
    for sx in(-1,1):eye(g,sx*76,-316,52,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.ell(sx*160,-130,36,36,'#fff6c8',6);g.ln([(sx*214,-400),(sx*280,-400)],'#33343f',14,3);g.box(sx*286-24,-440,48,110,14,'#c9d2de',5)
    mouth(g,0,-150,120,o,mood);g.box(-190,-66,380,44,14,'#c9d2de',6);g.pop()
def fmom(g,x,y,s,t,wv=0,bl=0):
    """mẹ chở con, nhìn từ phía trước"""
    g.push(x,y+sin(t*22)*2,0,s);g.shadow(0,6,190,28);g.blob([(-80,-540),(0,-570),(80,-540),(92,-300),(-92,-300)],'#8a5ab0',6);head(g,0,-650,1.0,0,who='nu',mood='smile',lk=(0,.2),bl=bl);g.box(-38,-180,76,186,36,'#22232c',6);g.ln([(-180,-410),(180,-410)],'#33343f',22,4);[limb(g,(sx*70,-510),(sx*172,-412),sx*-24,'#a070c8',30) for sx in(-1,1)];[g.ell(sx*176,-410,24,24,SK,4) for sx in(-1,1)]
    head(g,0,-450,.62,0,mood='smile',lk=(.01,.01),bl=0);g.blob([(-122,-400),(0,-430),(122,-400),(112,-230),(56,-124),(-56,-124),(-112,-230)],'#36a0a0',8);g.ell(0,-320,56,48,'#fff6c8',6)
    if wv:limb(g,(50,-400),(130,-520+sin(t*13)*22),-10,'#ffd83a',22);hand(g,130,-526+sin(t*13)*22,20)
    g.pop()
def cape(g,t):
    g.lin(0,0,0,H,(0,'#4a1a8a'),(1,'#c0509a'));g.c.paint();r=random.Random(7);[star(g,r.random()*W,r.random()*1200,10+8*abs(sin(t*3+i)),'#ffe68a',0,t) for i in range(26)]
def close(g,x,T,t,te,mood,lk,s=1.3,mir=1,**k):
    """Tèo chạy xe, cận cảnh"""
    ST.draw(g,T*500,t);ride(g,x,te,T*16,mood,lk=lk,s=s,y=1390+sin(t*25)*3,**k)
def draw(g,n,t,d,T,o):
    te,ga,tt,nu=(o(k) for k in('teo','gt','ti','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        cape(g,t);g.glow(700,900,520,'#ffe68a',.5);title(g,'GƯƠNG KIA NGỰ',t,'#fff',285,112,16);title(g,'Ở TRÊN XE!',max(0,t-.35),'#ffd83a',430,146,18)
        gt(g,730,930,1.15,0,'sly',(-.7,.1),sin(t*3)*.04,la=(-240,60),ra=(240,120),t=t,bl=bl);person(g,270,1500,1.5,te,mood='smile' if te<.1 else 'n',lk=(.7,-.2),helmet=False,lh=(-90,0),rh=(110,-130+sin(t*6)*14),bl=bl);[star(g,200+i*80,560+30*sin(t*4+i),20,'#fff27a',3,t) for i in range(3)]
    elif n=='truck':
        ST.draw(g,T*300,t);q=back(t/.35)
        mirror(g,560,790,1.0*q+.01,lambda:(rear(g,t),truckf(g,0,330+ease(t/d)*60,.72+ease(t/d)*.5,0,'smile',(sin(t*3)*.3,0),t=t)));title(g,'ANH XE TẢI!',max(0,t-d*.3),'#ffd83a',330,140,17) if t>d*.3 else None;gt(g,160,1250,.5,ga,'n',(.6,-.5),0,t=t,bl=bl,arms=1,la=(-200,60),ra=(230,-60))
    elif n=='swerve':
        ST.draw(g,T*1100,t);dash(g,t,10);x=300-ease(t/.5)*60;ride(g,x+70,te,T*24,'shock',lk=(-.8,-.3),s=1.0,y=1400,tilt=-.1+sin(t*18)*.03,sweat=t);q=ease(t/.8);g.push(0,0);bigtruck(g,1010+t*230,1330,.95,T*20,t);g.pop();title(g,'BÍÍÍP!!!',t,'#fff',330,180,18)
    elif n=='who':
        cape(g,t);g.glow(540,860,640,'#ffe68a',.6);gt(g,540,900,1.7,ga,'angry' if ga>.1 else 'n',(0,0),sin(t*4)*.04,la=(-240,-60+sin(t*9)*30),ra=(240,-60-sin(t*9)*30),t=t,bl=bl);title(g,'GƯƠNG THẦN',t,'#ffd83a',300,130,17)
    elif n=='comb':
        g.lin(0,0,0,H,(0,'#8ad8f0'),(1,'#4a9ac0'));g.c.paint();[g.ln([(a,0),(a,H)],'#a8e4f6',5) for a in range(0,1100,135)];[g.ln([(0,b),(W,b)],'#a8e4f6',5) for b in range(0,1920,135)]
        b=t>d*.55
        def f():
            g.col('#ffe8b0');g.c.paint();head(g,0,70,2.0,te,(.3,-.6) if not b else(0,.3),'n' if te>.1 else('smile' if not b else 'shock'),helmet=False)
            if not b:q=sin(t*7)*110;g.push(q,-200,.2);g.box(-90,-20,180,40,8,'#e8263c',5);[g.box(-82+i*22,16,10,46,3,'#e8263c',3) for i in range(8)];g.pop();hand(g,q+90,-190,40)
            else:g.ell(-88,150,16,16,'#e8263c',3);g.ln([(-300,330),(-150,190),(-108,162)],SK,46,5);g.ln([(-20,360),(-60,200),(-72,164)],SK,46,5);star(g,-88,150,26+20*abs(sin(t*9)),hx('#ffffff',.6),0,t)
        mirror(g,540,820,1.05,f,c=GD);title(g,'CHẢI TÓC' if not b else 'NẶN MỤN',t if not b else t-d*.55,'#ffd83a',330,140,17)
    elif n=='sky':
        g.lin(0,0,0,H,(0,'#3fa9f0'),(1,'#d8f4ff'));g.c.paint();[cloud(g,(i*420+t*60)%1500-200,420+i*190,1.4) for i in range(5)]
        for i in range(4):
            bx=(i*340+t*190)%1400-150;by=470+i*120+sin(t*3+i)*30;w=sin(t*14+i)*34;g.blob([(bx-80,by-w),(bx-30,by-14),(bx,by),(bx+30,by-14),(bx+80,by-w),(bx+26,by+8),(bx,by+18),(bx-26,by+8)],'#3a4a6a',4)
        gt(g,540,1050,1.45,ga,'sad' if ga<.1 else 'n',(sin(t*2)*.6,-.9),-.12+sin(t*2)*.03,la=(-230,110),ra=(230,110),t=t,bl=bl);title(g,'VẶN LÊN TRỜI!',t,'#ffd83a',330,120,16)
    elif n=='swap':
        cape(g,t);person(g,400,1580,1.8,te,mood='sly' if te<.1 else 'n',lk=(.8,-.4),helmet=False,lh=(-110,-20),rh=(150,-150),bl=bl);hx0,hy=400+150*1.8,1580-1.8*(150+250);g.glow(hx0+30,hy-90,230,'#ff9ad8',.8);ti(g,hx0+10,hy-120,.8,0,'smile',t=t,rot=sin(t*5)*.1);gt(g,130,720,.55,0,'sad',(.8,.3),0,arms=0,t=t);title(g,'THAY CHO NGẦU!',t,'#fff',330,116,16)
    elif n=='tiny':
        rays(g,t,'#ff7ad0','#ff9ade');ti(g,560,830,2.1,tt,'smile' if tt<.1 else 'n',rot=sin(t*8)*.07,t=t);title(g,'EM TÍ HON ĐÂY!',t,'#fff',300,120,16)
        if t>d*.4:g.ell(250,1290,96,92,'#e8b060',7);[g.ell(250+cos(i*1.3)*54,1290+sin(i*1.3)*50,9,9,'#a87030',0) for i in range(5)];g.tx('=',440,1330,140,'#fff',ol=10);ti(g,590,1270,.85,0,t=t)
        if t>d*.6:nose(g,850,1290,1.0*back((t-d*.6)/.3))
    elif n=='pack':
        ST.draw(g,600,t);x=520+t/d*330;gt(g,x,980-abs(sin(t*9))*20,1.05,ga,'angry' if ga<.1 else 'n',(-.5,0),.05,la=(-210,80),ra=(230,120),t=t,legs=2,bag=1,bl=bl);person(g,170,1440,1.05,0,mood='sly',lk=(.6,-.2),rh=(130,-150+sin(t*12)*22));title(g,'ĐI BỤI ĐÂY!',t,'#ffd83a',330,140,17)
    elif n=='look':
        ST.draw(g,T*900,t);dash(g,t,8);x=430;ride(g,x,te,T*22,'smile' if te<.1 else 'n',lk=(-1,0),s=1.15,y=1390,rot=-.1+sin(t*3)*.08);ti(g,x+165,790,.3,0,t=t);title(g,'NGOÁI ĐẦU LÀ XONG!',t,'#ffd83a',330,100,15)
    elif n=='front':
        ST.draw(g,T*700*(t<d*.6)+0,t);x=min(1,t/(d*.6));ride(g,300+x*60,0,T*22,'smile' if t<d*.6 else 'shock',lk=(-1,0) if t<d*.6 else(1,-.2),s=1.0,y=1390,sweat=t if t>d*.6 else 0)
        cx=1250-x*380;g.shadow(cx,1392,150,20);cow(g,cx,1390,1.1,t);title(g,'ĐẰNG TRƯỚC AI NHÌN?',t,'#fff',310,94,15);gt(g,900,620,.55,ga,'angry',(-.6,.6),0,t=t,bl=bl)
        if t>d*.6:title(g,'KÉÉT!',t-d*.6,'#ff6a50',760,130,16) if 0 else None
    elif n=='ask':
        cape(g,t);person(g,540,1640,2.0,te,mood='sad' if te<.1 else 'n',lk=(0,-.5),lh=(-130,-70),rh=(130,-70),bl=bl,sweat=t,helmet=False);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',330,110,16)
    elif n in('f1','f3'):
        rays(g,t,*(('#c2387a','#d8528e') if n=='f1' else('#2a5ab0','#3e70c8')))
        panel(g,t,*(('XE MÁY KHÔNG GƯƠNG TRÁI','hoặc có gương mà không có tác dụng','400–600 NGHÌN','NGHỊ ĐỊNH 168/2024') if n=='f1' else('Ô TÔ THIẾU GƯƠNG CHIẾU HẬU','hoặc gương không có tác dụng','400–600 NGHÌN','NGHỊ ĐỊNH 168/2024')),d*.6,'#6a1240' if n=='f1' else '#142c66',570)
        gt(g,250,1170,.72,ga,'n',(.6,-.4),sin(t*4)*.03,la=(-230,90),ra=(250,-60+sin(t*9)*26),bl=bl,t=t)
        if n=='f1':ride(g,790,0,0,'shock',lk=(-.3,-.8),y=1400,s=.72,sweat=t)
        else:bigcar(g,760,1400,.85,'#ffb52e',0,mood='shock')
    elif n=='std':
        ST.draw(g,T*200,t)
        def f():
            rear(g,t,.4);k=ease((t-d*.35)/.6);bikef(g,0,40,.16,t)
            if k:g.ln([(250,320),(250-190*k,320-300*k)],'#ffd83a',14,5);g.tx('50 M',245,130,96,'#ffd83a',ol=12)
        mirror(g,580,790,1.02,f);title(g,'NHÌN RÕ TỪ 50 MÉT',t,'#fff',310,104,16);gt(g,170,1230,.55,ga,'smile' if ga<.1 else 'n',(.6,-.5),0,t=t,bl=bl,ra=(230,-80))
    elif n=='cm':
        rays(g,t,'#ff7ad0','#ff9ade');ti(g,400,800,1.5,tt,'sad' if tt<.1 else 'n',lk=(.6,.5),t=t,sh=0,bl=bl);q=ease(t/.6);g.box(180,1180,720*q+1,110,10,'#ffd83a',7);[g.ln([(200+i*34,1180),(200+i*34,1180+(56 if i%5==0 else 32))],'#5a3a10',6) for i in range(int(20*q)+1)];g.tx('50 XĂNG-TI-MÉT',540,1368,70,'#fff',ol=10);title(g,'ĐÚNG 50… CM!',t,'#ffd83a',310,130,17);fly_(g,860,1080+sin(t*9)*24,1.4,t)
    elif n=='how':
        ST.draw(g,T*200,t);k=ease((t-.3)/(d*.35))
        def f():g.c.translate(0,(1-k)*420);g.c.rotate((1-k)*.25);rear(g,t,.6);g.lin(0,-900,0,-440,(0,'#3fa9f0'),(1,'#4ab0f0'));g.c.rectangle(-700,-1100,1400,660);g.c.fill();bikef(g,60,130,.3,t);g.blob([(-480,460),(-440,170),(-330,60),(-190,130),(-130,460)],'#2f9be8',8)
        mirror(g,560,790,1.05,f);g.push(970,1000,-.5+sin(t*8)*.05*(k<1));g.ln([(0,0),(130,170)],'#2f9be8',60,5);g.ell(0,0,46,42,SK,5);g.pop();title(g,'CHỈNH GƯƠNG CHUẨN',t,'#fff',310,102,15)
        if k>.9:tag(g,'VAI MÌNH',300,1220,'#1b7ad0',t-(.3+d*.33),50);tag(g,'ĐƯỜNG PHÍA SAU',745,1220,'#1fa050',t-d*.6,50) if t>d*.6 else None
    elif n=='blind':
        g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#4fa860'));g.c.paint();g.c.rectangle(90,520,900,H);g.col('#565b6c');g.c.fill();[g.c.rectangle(532,y+(t*260)%150-150,16,80) or (g.col('#fff'),g.c.fill()) for y in range(520,2000,150)]
        k=min(2,int(t/d*3.2));L=(('1. LIẾC GƯƠNG','#1b7ad0'),('2. BẬT XI NHAN','#e08a00'),('3. QUAY ĐẦU NHÌN','#1fa050'))
        for i in range(k+1):tag(g,L[i][0],540,235+i*112,L[i][1],t-i*d/3.2 if i else t,64)
        topb(g,640,850,1.5,'#e8453c',t,sig=k>=1)
        g.c.new_path();g.c.move_to(600,850);g.c.line_to(330,1420);g.c.line_to(560,1420);g.c.close_path();g.col('#7ae0ff',.35);g.c.fill()
        g.c.new_path();g.c.move_to(590,850);g.c.line_to(110,930);g.c.line_to(110,1300);g.c.line_to(330,1420);g.c.close_path();g.col('#ff4a4a',.42+.15*sin(t*8));g.c.fill();topb(g,245,1080,1.3,'#8a5ae0',t);g.tx('ĐIỂM MÙ',250,1290,66,'#fff',ol=10);g.tx('GƯƠNG THẤY',540,1395,40,'#fff',ol=7)
        gt(g,900,1130,.42,ga,'n',(-.6,-.2),0,t=t,bl=bl)
    elif n in('mom','wave'):
        ST.draw(g,400,t);g.c.rectangle(0,0,W,H);g.col('#ffb060',.18);g.c.fill()
        if n=='mom':
            mirror(g,560,820,1.1+.08*ease(t/d),lambda:(rear(g,t,.5),g.c.rectangle(-600,-500,1200,1000),g.col('#ffb060',.2),g.c.fill(),fmom(g,-20,60+ease(t/d)*260,.3+ease(t/d)*.45,t)));tag(g,'XI NHAN: SẮP RẼ',560,360,'#e08a00',t,56) if int(t*2.5)%2 or t<.4 else None;gt(g,150,1290,.42,ga,'sad' if ga<.1 else 'n',(.6,-.5),0,t=t,bl=bl)
        else:
            person(g,250,1430,1.25,te,mood='smile' if te<.1 else 'n',lk=(.7,0),rh=(120,-140+sin(t*10)*20),bl=bl);fmom(g,730,1400,1.0,t,wv=1,bl=bl);[heart(g,560+i*70,620-((t*90+i*70)%180),.7,'#ff6a8a') for i in range(3)]
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*1500,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        q=ease((t-d*.4)/.8);g.glow(540,860,600,'#ffc88a',.5)
        def f():g.lin(0,-400,0,400,(0,'#ffe0a0'),(1,'#ff9a7a'));g.c.paint();person(g,-190,330,1.05,0,mood='smile',helmet=False,shirt='#4a8a5a',lk=(.01,0),lh=(-60,20),rh=(110,20),bl=bl);person(g,190,330,1.0,0,who='nu',helmet=False,mood='smile',shirt='#8a5ab0',lk=(.01,0),lh=(-110,20),rh=(60,20),bl=bl);person(g,0,340,.72,0,mood='smile',helmet=False,shirt='#ffb52e',lh=(-130,-40),rh=(130,-40))
        mirror(g,540,840,1.05,f if q>0 else (lambda:(rear(g,t,0),)),c=GD);g.col('#fff',.8*max(0,1-abs(t-d*.42)/.35));g.c.paint()
        title(g,'CHƯA TỚI 1 GIÂY' if q<=0 else 'CẢ MỘT GIA ĐÌNH',t if q<=0 else t-d*.4,'#ffd83a',340,100,15)
    elif n=='sorry':
        ST.draw(g,600,t);gt(g,760,960,1.05,0,'sad' if t<d*.6 else 'n',(-.7 if t>d*.5 else .8,.2),0,la=(-190,130),ra=(230,120),t=t,legs=1,bag=1,bl=bl);person(g,290,1440,1.25,te,mood='sad' if te<.1 else 'n',lk=(.8,-.3),lh=(100,-90),rh=(140,-110),helmet=False,sweat=t,lean=.12,bl=bl);title(g,'VỀ VỚI TÔI ĐI!',t,'#fff',330,118,16)
    elif n=='pair':
        cape(g,t);gt(g,290,880,1.0,ga,'smile' if ga<.1 else 'n',(.5,0),sin(t*4)*.04,la=(-200,140),ra=(170,150),t=t,bl=bl);g.push(790,880,0,1);gt(g,0,0,1.0,0,'smile',(-.01,0),-sin(t*4)*.04,la=(-170,150),ra=(200,140),t=t+1);g.poly([(0,-150),(-70,-196),(-70,-104)],'#ff5a9a',5) if 0 else None;[eyelash(g,sx) for sx in(-1,1)];g.pop();heart(g,540,700-abs(sin(t*4))*30,1.7*back(t/.4),'#ff3b6a');title(g,'CÓ ĐÔI CÓ CẶP!',t,'#ffd83a',300,120,16);tag(g,'TRÁI',270,1310,'#1b7ad0',t,56);tag(g,'PHẢI',800,1310,'#1b7ad0',t,56)
    elif n=='see':
        close(g,470,T,t,te,'smile' if t<d*.4 else 'shock',(.6,-.2),s=1.2);k=back((t-d*.35)/.35) if t>d*.35 else 0
        if k:mirror(g,760,560,.62*k,lambda:(rear(g,t),person(g,0,230,.75,0,who='nu',walk=t*16,mood='shock',lh=(-120,-110),rh=(120,-110))),stem=0);title(g,'AI KÌA???',t-d*.35,'#ffd83a',290,120,16)
    elif n=='nu':
        ST.draw(g,-T*0+T*420,t);person(g,450,1440,1.4,nu,who='nu',walk=t*15,mood='angry' if nu<.1 else 'n',lk=(.6,0),lh=(-110,-60+sin(t*15)*30),rh=(140,-110+sin(t*9)*24),sweat=t,lean=.1,bl=bl);smoke(g,280,1420,t,5);g.push(170,1330,.2);g.poly([(-70,-150),(70,-150),(54,0),(-54,0)],'#36b86a',6) if 0 else None;g.pop()
        bubble(g,800,530,440,220,back((t-d*.45)/.3) if t>d*.45 else 0,(-120,190));g.tx('BỎ QUÊN EM',0,-14,58,'#e8263c',maxw=380);g.tx('3 CÂY SỐ!!!',0,62,62,'#3a2a50',maxw=380);g.pop();title(g,'ANH TÈO!!!',t,'#fff',310,140,17)
    elif n=='duh':
        ST.draw(g,700,t);gt(g,560,740,1.05,ga,'sly' if ga<.1 else 'n',(0,.5),sin(t*4)*.04,la=(-240,-20),ra=(240,-40+sin(t*8)*30),t=t,bl=bl);person(g,220,1450,1.1,0,mood='sad',lk=(.8,0),lh=(60,-20),rh=(90,-20),sweat=t);person(g,870,1450,1.1,0,who='nu',mood='angry',lk=(-.8,0),lh=(-70,-20),rh=(70,-20));title(g,'CÒN NGƯỜI YÊU!',t,'#ffd83a',300,116,16)
    elif n=='cta':
        cape(g,t);title(g,'GƯƠNG ĐỂ NHÌN SAU',t,'#fff',285,96,15);title(g,'ĐỪNG CHỈ SOI MẶT!',max(0,t-.5),'#ffd83a',415,102,16);gt(g,360,1000,1.1,ga,'smile' if ga<.1 else 'n',(.1,0),sin(t*4)*.04,la=(-210,40),ra=(240,-30+sin(t*9)*36),t=t,bl=bl);ti(g,830,1050,1.1,0,'smile',t=t,rot=sin(t*6)*.1)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY SOI GƯƠNG XE',540,560,'#e8267a',t-2.0,50)
def eyelash(g,sx):[g.ln([(sx*(92+k*4),-46-k*14),(sx*(122+k*4),-62-k*22)],'#2a1530',8) for k in(0,1)]
def bigtruck(g,x,y,s,a,t):
    g.shadow(x,y+4,420*s,36*s);g.push(x,y,0,s);[wheel(g,q,-66,70,a) for q in(-260,-80,280)];g.box(-400,-520,560,420,20,'#fff3dc',8);g.tx('XE TẢI ĐẸP TRAI',-120,-290,64,'#e8453c',maxw=490);g.blob([(180,-110),(180,-430),(260,-440),(340,-410),(390,-270),(410,-210),(410,-110)],'#e8453c',8);g.blob([(250,-390),(320,-380),(360,-270),(250,-270)],'#bfeaff',5);eye(g,300,-326,34,(-.4,.4));[wheel(g,q,-66,70,a) for q in(-260,-80,280)];g.pop()
def bikef(g,x,y,s,t):
    g.push(x,y+sin(t*20)*1.5,0,s);g.blob([(-84,-560),(0,-590),(84,-560),(96,-300),(-96,-300)],'#36b86a',6);head(g,0,-670,1.05,0,lk=(.01,0));g.box(-44,-190,88,196,40,'#22232c',6);g.ln([(-190,-420),(190,-420)],'#33343f',24,4);g.blob([(-130,-440),(0,-480),(130,-440),(120,-240),(60,-130),(-60,-130),(-120,-240)],'#ff9a3a',8);g.ell(0,-360,60,52,'#fff6c8',6);g.pop()
def topb(g,x,y,k,c,t,sig=0):
    g.push(x,y,0,k);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,c,5);g.ln([(-56,-58),(56,-58)],'#33343f',13);[g.ell(sx*62,-74,17,12,'#cfeefa',4) for sx in(-1,1)];g.ell(0,-5,52,38,'#2f9be8',4);g.ell(0,-12,33,35,'#ffcf2e',5)
    if sig and int(t*5)%2:g.glow(-40,-52,60,'#ffa000',.95);g.glow(-40,66,60,'#ffa000',.95);g.ell(-40,-52,12,12,'#ffb52e',3)
    g.pop()
def nose(g,x,y,s):g.push(x,y,0,s);g.blob([(-30,-100),(30,-100),(50,0),(90,50),(50,90),(0,80),(-50,90),(-90,50),(-50,0)],SK,7);[g.ell(sx*36,58,17,14,'#7a3a2a',0) for sx in(-1,1)];g.pop()
def fly_(g,x,y,s,t):g.push(x,y,0,s);f=sin(t*50)*.3;[g.ell(sx*18,-20-f*20,20,30,'#e8f8ff',3,soft=False,al=.8) for sx in(-1,1)];g.ell(0,0,24,17,'#3a3a4a',4);[g.ell(sx*9-10,-6,8,8,'#fff',2) for sx in(0,1)];g.pop()
def cow(g,x,y,s,t):
    g.push(x,y,0,s);[g.box(a,-90,34,92,10,'#f4e4d0',5) for a in(-110,-60,50,96)];g.blob([(-150,-210),(0,-236),(140,-216),(160,-120),(120,-70),(-120,-70),(-160,-130)],'#ffffff',7);[g.ell(a,b,q,q*.7,'#4a3a3a',0) for a,b,q in((-40,-170,44),(90,-140,36),(30,-100,24))]
    g.push(-170,-240,.04*sin(t*5));[g.ln([(sx*34,-60),(sx*62,-104)],'#e8d8a0',14,3) for sx in(-1,1)];[g.ell(sx*78,-30,30,17,'#ffffff',5) for sx in(-1,1)];g.blob([(-62,-60),(0,-76),(62,-60),(58,30),(40,64),(-40,64),(-58,30)],'#ffffff',6);g.ell(0,44,48,32,'#ffb0b8',5);[g.ell(sx*16,42,6,9,'#a05060',0) for sx in(-1,1)];[eye(g,sx*28,-18,23,(.5,0)) for sx in(-1,1)];g.pop();g.pop()
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];mag=lambda:s.np.concatenate([s.ding(1046*2**(k/12),.12) for k in(0,4,7,12)])
    A('hook',.05,mag(),.2);A('hook',.4,s.pop(),.3);A('truck',.05,s.pop(),.3);A('truck',d('truck')*.55,s.motor(d('truck')*.4,60,80),.25);A('swerve',.0,s.horn(.7),.35);A('swerve',.1,s.motor(d('swerve')-.2,60,110),.3);A('who',.03,mag(),.22);[A('comb',.2+k*.3,s.whoosh(.16,1500,5000),.3) for k in range(5)];A('comb',d('comb')*.8,s.pop(),.45)
    [A('sky',.2+k*.35,s.sw(1800,2600,.09),.12) for k in range(8)];A('swap',.1,s.ding(1568),.25);A('tiny',.03,s.boing(),.28);A('tiny',d('tiny')*.4,s.pop(),.3);A('tiny',d('tiny')*.6,s.pop(),.3);[A('pack',.1+k*.26,s.thud(),.22) for k in range(8)];A('look',0,s.motor(d('look'),90,150),.2);A('front',0,s.motor(d('front')*.55,120,150),.18);A('front',d('front')*.6,s.sw(190,140,.8,2),.3);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f3'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('std',.05,s.pop(),.25);A('std',d('std')*.5,s.up(),.2);A('cm',.1,s.down(),.22);A('how',.3,s.whoosh(.8,300,1800),.3);A('how',d('how')*.45,s.ding(1318),.22);[A('blind',d('blind')*k/3.2+.03,s.pop(),.32) for k in range(3)];[A('blind',d('blind')*.33+k*.4,s.beep(1300,.04),.14) for k in range(9)];[A('mom',.3+k*.5,s.beep(1300,.04),.1) for k in range(6)];A('wave',.1,s.ding(1318,1),.2);A('heart',d('heart')*.4,s.ding(1046,1.2),.28)
    [A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)];A('sorry',.05,s.boing(),.18);A('pair',.05,mag(),.22);A('see',0,s.motor(d('see'),100,90),.15);A('see',d('see')*.35,s.pop(),.35);[A('nu',.1+k*.21,s.sw(200,110,.08),.25) for k in range(16)];A('nu',.02,s.thud(),.45);A('duh',.05,mag(),.2);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
