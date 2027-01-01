from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'nt':(6,1.12,2),'cg':(9,1.1,-1),'ba':(1,1.05,-1),'tr':(6,1.03,0),'bx':(2,1.15,0)}
HEAD='XE MẬP ĐI TÌM GIƯỜNG'
FINE_TAGS=('f1','f2','f3','f4')
SOFT=('fire','saved','heart','sleep')
NS=Street(True,77);DS=Street(False,77)
MC='#3fc7b0'
def arm(g,a,p,b,c,w=34):limb(g,a,p,b,c,w);g.ell(p[0],p[1],w*.8,w*.8,'#ffffff',5)
def mp(g,x,y,s,o=0,mood='n',lk=(0,0),lid=0,bl=0,rot=0,cap=1,t=0,la=None,ra=None,blank=0,c=MC,lash=0,sh=1):
    """xe Mập nhìn từ trước, đội mũ ngủ. gốc = mặt đất giữa xe, rộng khoảng 520, cao khoảng 470"""
    if sh:g.shadow(x,y+6,300*s,34*s)
    g.push(x,y,rot,s)
    for sx in(-1,1):g.box(sx*190-46,-96,92,104,26,'#22232c',6)
    if la:arm(g,(-225,-190),la,24,dk(c,.12))
    if ra:arm(g,(225,-190),ra,-24,dk(c,.12))
    g.blob([(-262,-170),(-236,-270),(-190,-300),(-150,-420),(-60,-462),(60,-462),(150,-420),(190,-300),(236,-270),(262,-170),(240,-50),(0,-30),(-240,-50)],c,9)
    g.blob([(-158,-292),(-122,-400),(-50,-430),(50,-430),(122,-400),(158,-292),(0,-278)],'#e6fbff',6)
    for sx in(-1,1):
        g.blob([(sx*200,-330),(sx*262,-352),(sx*284,-316),(sx*250,-288),(sx*206,-300)],dk(c,.1),5)
        b=1 if bl or lid>.95 else 0
        eye(g,sx*62,-346,46,lk,b,0,'happy' if mood=='smile' and o<.1 and not lid else mood)
        if 0<lid<=.95:
            g.c.save();g.c.translate(sx*62,-346);g.c.scale(48,54);g.c.new_path();g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip();g.c.rectangle(sx*62-60,-406,120,118*lid);g.col(li(c,.15));g.c.fill();g.c.restore();yy=-406+118*lid;g.ln([(sx*62-42,yy),(sx*62+42,yy)],dk(c,.6),7)
        if lash:[g.ln([(sx*(100+k*8),-372-k*12),(sx*(126+k*8),-392-k*18)],'#2a1530',8) for k in(0,1)]
        g.ell(sx*186,-196,42,42,'#fff6c8',6);g.glow(sx*128,-226,36,'#ff6a8a',.55)
    mouth(g,0,-176,120,o,mood)
    g.box(-90,-96,180,46,10,'#ffffff',5);g.tx('MẬP 5P' if not lash else 'NỤ 5P',0,-60,34,'#22304a')
    if cap:
        q=sin(t*3)*12;g.blob([(-130,-440),(-90,-540),(10,-612),(130,-600),(210,-520+q),(170,-520+q),(110,-520),(128,-440),(0,-466)],'#6a5ae0',7);g.ln([(-60,-530),(70,-470)],'#ffd83a',20);g.ln([(20,-596),(112,-500)],'#ffd83a',18)
        g.ell(204,-496+q,34,34,'#ffffff',5);g.blob([(-146,-440),(-130,-474),(0,-494),(130,-474),(146,-440),(0,-456)],'#ffffff',6)
    if blank:
        g.blob([(-290,-150),(-180,-176),(0,-160),(180,-176),(290,-150),(310,10),(0,24),(-310,10)],'#ff8fb8',8);[g.ell(-220+i*88,-90+(i%2)*50,17,17,'#ffffff',0,soft=False) for i in range(6)];g.blob([(-290,-150),(-180,-176),(0,-160),(180,-176),(290,-150),(280,-116),(0,-126),(-280,-116)],'#ffe0ec',5)
    g.pop()
def zz(g,x,y,t,n=3):
    for i in range(n):q=(t*.45+i/n)%1;g.push(x+q*130+sin(q*7)*18,y-q*240,.15,.5+q*.7);g.tx('Z',0,0,110,hx('#ffffff',1-q*.8),F1,8 if q<.8 else 0);g.pop()
def cone(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,la=(-120,-60),ra=(120,-60),t=0):
    """anh Cọc Tiêu canh ngã tư"""
    g.shadow(x,y+4,130*s,20*s);g.push(x,y,sin(t*3)*.03,s);arm(g,(-66,-150),la,16,'#e8622a',22);arm(g,(66,-150),ra,-16,'#e8622a',22)
    g.poly([(-50,-380),(50,-380),(112,-20),(-112,-20)],'#ff7a2e',8);g.poly([(-74,-236),(74,-236),(86,-166),(-86,-166)],'#ffffff',0);g.poly([(-94,-116),(94,-116),(103,-66),(-103,-66)],'#ffffff',0);g.box(-140,-30,280,36,12,'#e8622a',6);g.ell(0,-380,50,14,'#ffb080',5)
    for sx in(-1,1):eye(g,sx*32,-290,29,lk,bl,0,mood)
    for sx in(-1,1):g.ln([(sx*32-22,-336+(8*sx if mood=='angry' else 0)*-1),(sx*32+22,-336+(8*sx if mood=='angry' else 0))],'#7a2a10',9)
    mouth(g,0,-204,60,o,mood);g.pop()
def cong(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,t=0):
    """bác Cổng cơ quan. gốc mặt đất, rộng ~760"""
    g.push(x,y,0,s)
    for a in range(-500,520,1000):g.box(a-180,-330,360,330,6,'#e8d8b8',7);[g.ln([(a-150+i*60,-320),(a-150+i*60,-10)],'#cdb890',5) for i in range(6)]
    for sx in(-1,1):g.box(sx*330-56,-560,112,560,10,'#e8b45a',8);g.box(sx*330-72,-600,144,48,10,'#c98a3a',7);g.ell(sx*330,-636,36,36,'#fff3b0',6)
    for i in range(9):g.ln([(-256+i*64,-400),(-256+i*64,-8)],'#3a5a8a',16,3)
    for yy in(-390,-40):g.ln([(-272,yy),(272,yy)],'#3a5a8a',20,3)
    g.blob([(-380,-640),(-200,-800),(0,-850),(200,-800),(380,-640),(200,-620),(0,-610),(-200,-620)],'#d8503a',9)
    for sx in(-1,1):eye(g,sx*90,-722,48,lk,bl,0,mood);g.blob([(sx*40,-790),(sx*100,-812),(sx*150,-776),(sx*96,-786)],'#ffffff',4)
    g.blob([(-80,-662),(-40,-684),(0,-672),(40,-684),(80,-662),(0,-648)],'#ffffff',4)
    g.box(-150,-570,300,110 if o<.1 else 110+o*50,40,'#5a1020',7);g.ell(0,-490+o*30,80,26+o*14,'#f0627a',0,soft=False);[g.box(-130+i*54,-568,44,26,6,'#fff',3) for i in range(5)]
    g.pop()
def bab(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,la=(-170,80),ra=(170,80),t=0,pole=520):
    """bà Biển Báo: biển tam giác, búi tóc, kính lão. gốc = giữa mặt"""
    g.push(x,y,0,s);g.box(-17,150,34,pole,8,'#9aa4b4',6);g.push(0,0,sin(t*2)*.03);g.ell(0,-236,58,50,'#e8e4ee',6);g.ln([(-84,-256),(84,-216)],'#c8508a',13,4)
    arm(g,(-120,90),la,18,'#8a5ab0',26);arm(g,(120,90),ra,-18,'#8a5ab0',26)
    g.blob([(0,-216),(36,-196),(222,124),(206,160),(0,166),(-206,160),(-222,124),(-36,-196)],'#e8362e',9);g.blob([(0,-148),(20,-136),(158,104),(146,122),(0,126),(-146,122),(-158,104),(-20,-136)],'#ffd83a',5)
    g.blob([(-70,-150),(-36,-200),(0,-214),(36,-200),(70,-150),(0,-176)],'#e8e4ee',5)
    for sx in(-1,1):
        eye(g,sx*46,-10,32,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.c.new_path();g.c.arc(sx*46,-10,43,0,2*pi);g.col('#4a3a8a');g.c.set_line_width(8);g.c.stroke()
    g.ln([(-4,-10),(4,-10)],'#4a3a8a',8);mouth(g,0,74,70,o,mood,'#d8447a');g.pop();g.pop()
def tru(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,la=(-190,-100),ra=(190,-100),t=0):
    """bác Trụ Nước chữa cháy"""
    g.shadow(x,y+4,150*s,22*s);g.push(x,y,0,s);arm(g,(-100,-190),la,18,'#b8242a',30);arm(g,(100,-190),ra,-18,'#b8242a',30)
    g.box(-130,-46,260,50,14,'#a81e26',7);g.box(-96,-400,192,366,40,'#e8362e',9);[g.box(sx*112-30,-236,60,80,14,'#ffd83a',6) for sx in(-1,1)];g.box(-112,-310,224,26,10,'#b8242a',5)
    g.blob([(-130,-396),(-100,-470),(0,-520),(100,-470),(130,-396),(0,-380)],'#ffd83a',8);g.box(-150,-408,300,30,14,'#e8a82e',6);star(g,0,-446,28,'#e8362e',4);g.ell(0,-528,22,20,'#b8242a',5)
    for sx in(-1,1):eye(g,sx*42,-346+10,34,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    g.blob([(-70,-262),(-30,-290),(0,-276),(30,-290),(70,-262),(0,-250)],'#ffffff',4);mouth(g,0,-226,60,o,mood)
    g.ell(0,-118,50,50,'#ffd83a',6);g.ell(0,-118,24,24,'#e8a82e',4);g.pop()
def fcar(g,x,y,s,c,mood='sad',lk=(0,0),t=0):
    g.push(x,y,0,s);g.shadow(0,5,200,24);[g.box(sx*130-30,-60,60,66,14,'#22232c',5) for sx in(-1,1)];g.blob([(-170,-120),(-130,-180),(-96,-270),(96,-270),(130,-180),(170,-120),(150,-34),(-150,-34)],c,7);g.blob([(-96,-182),(-76,-250),(76,-250),(96,-182)],'#dff6ff',5)
    for sx in(-1,1):eye(g,sx*36,-214,25,lk,0,0,mood);g.ell(sx*126,-122,20,20,'#fff6c8',4)
    mouth(g,0,-104,56,0,mood);g.pop()
def truck(g,x,y,s,t,hose=None):
    g.shadow(x,y+4,360*s,30*s);g.push(x,y,0,s);g.box(-360,-330,500,270,18,'#e8362e',9);g.box(-340,-180,470,26,4,'#ffffff',0);g.tx('CHỮA CHÁY',-88,-222,70,'#ffffff',maxw=290)
    g.blob([(130,-60),(130,-370),(280,-370),(350,-220),(360,-60)],'#e8362e',9);g.blob([(160,-226),(160,-336),(262,-336),(312,-226)],'#cfeefa',6);eye(g,222,-280,32,(.5,-.2))
    g.ln([(-350,-360),(100,-392)],'#c9d2de',16,4);g.ln([(-350,-396),(100,-430)],'#c9d2de',16,4);[g.ln([(-330+i*70,-362-i*5),(-330+i*70,-398-i*5)],'#c9d2de',11,3) for i in range(7)]
    b=int(t*6)%2;g.box(190,-414,90,44,14,'#4a8aff' if b else '#ff4a4a',5);g.glow(235,-392,200,'#4a8aff' if b else '#ff4a4a',.7);[wheel(g,a,-62,66,0) for a in(-240,-60,250)];g.pop()
def lot(g,t,x0=0):
    g.lin(0,0,0,H,(0,'#1a2456'),(.5,'#3a4a8a'),(1,'#5a5a80'));g.c.paint();r=random.Random(5);[g.ell(r.random()*W,r.random()*600,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(40)]
    g.glow(190,330,200,'#fff0b0',.6);g.ell(190,330,66,66,'#fff3c4',0);g.box(-40,760,1160,330,0,'#4a5a98',7);[g.box(30+i*180,800,120,90,10,'#ffdf8a',5) for i in range(6)]
    g.c.rectangle(0,1080,W,H);g.col('#565b78');g.c.fill()
    for a in(-420,-140,140,420):g.poly([(540+a*.8-8,1090),(540+a*.8+8,1090),(540+a*1.45+14,1480),(540+a*1.45-14,1480)],'#ffffff',0,soft=False)
def pboy(g,x,y,s,o=0,mood='smile',lk=(0,0),bl=0,la=(-190,110),ra=(190,110),t=0,pole=480):
    """tiếp tân Bãi Xe: biển P đeo nơ"""
    g.push(x,y,0,s);g.box(-18,150,36,pole,8,'#9aa4b4',6);arm(g,(-130,90),la,18,'#1a4ab0',28);arm(g,(130,90),ra,-18,'#1a4ab0',28);g.box(-160,-190,320,350,40,'#1b6ae8',9);g.box(-142,-172,284,314,30,'#2f86ff',0);g.tx('P',0,-52,150,'#ffffff')
    for sx in(-1,1):eye(g,sx*56,-6,32,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    mouth(g,0,64,70,o,mood);g.blob([(-70,130),(-60,190),(0,166),(60,190),(70,130),(0,150)],'#e8267a',6);g.ell(0,158,16,16,'#ffd83a',4)
    g.blob([(-90,-186),(-80,-256),(80,-256),(90,-186)],'#b8242a',7);g.box(-98,-206,196,24,8,'#ffd83a',5);g.pop()
def bed(g,t,x,y,s):pass
def clock5(g,x,y,r,t,v=1):
    g.ell(x,y,r,r,'#ffffff',10);[g.ln([(x+cos(i*pi/6)*r*.8,y+sin(i*pi/6)*r*.8),(x+cos(i*pi/6)*r*.9,y+sin(i*pi/6)*r*.9)],'#3a2a50',8) for i in range(12)];g.c.new_path();g.c.move_to(x,y);g.c.arc(x,y,r*.74,-pi/2,-pi/2+pi/6);g.c.close_path();g.col('#ff5a5a',.75);g.c.fill()
    a=-pi/2+t*v;g.ln([(x,y),(x+cos(a)*r*.72,y+sin(a)*r*.72)],'#e8263c',11);g.ln([(x,y),(x,y-r*.5)],'#3a2a50',15);g.ell(x,y,13,13,'#3a2a50',0)
def house2(g,x,y,s,t,f=1):
    g.push(x,y,0,s);g.box(-230,-420,460,420,8,'#f2d8a8',8);g.poly([(-280,-410),(0,-620),(280,-410)],'#b85a3a',9)
    for a in(-150,40):g.box(a,-330,110,120,8,'#ffb040' if f else '#ffe8a8',6)
    g.box(-50,-160,110,160,8,'#7a4a2a',6)
    if f:
        for i,(a,b) in enumerate(((-95,-330),(95,-330),(-20,-560),(60,-540))):
            h=90+30*sin(t*11+i*2);g.blob([(a-46,b),(a-34,b-h*.6),(a-8,b-h*.5),(a+4,b-h*1.3),(a+24,b-h*.6),(a+44,b-h*.7),(a+46,b)],'#ff7a2a',4);g.blob([(a-24,b),(a-14,b-h*.4),(a+4,b-h*.75),(a+22,b-h*.35),(a+26,b)],'#ffe04a',0)
    g.pop()
def draw(g,n,t,d,T,o):
    xe,te,nt,cg,ba,tr,bx,nu=(o(k) for k in('xe','teo','nt','cg','ba','tr','bx','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#4a2ab0','#6a44d8');r=random.Random(3)
        for i in range(10):q=(t*.45+r.random())%1;bill(g,120+r.random()*840,1400-q*1100,sin(q*9+i),1.25)
        mp(g,540,1370,1.35,xe,'n',(0,0),.38,bl,sin(t*5)*.03,t=t,la=(-330,-330+sin(t*9)*20),ra=(340,-400-sin(t*9)*20));g.tx('5',540+340*1.35,1370-430*1.35-60,150,'#ffd83a',ol=14)
        title(g,'CÓ 5 PHÚT THÔI MÀ!',t,'#fff',285,110,16);title(g,'BAY MẤY CỦ!!!',max(0,t-.5),'#ffd83a',430,140,18)
    elif n=='intro':
        NS.draw(g,0,t);mp(g,420,1400,1.15,xe,'sad' if xe<.1 else 'n',(.6,-.1),.3,bl,t=t,cap=0,la=(-310,-120),ra=(300,-330+sin(t*7)*18));q=ease(t/d);person(g,830+q*130,1400,1.05,0,mood='smile',lk=(.9,0),helmet=False,walk=t*11,lh=(-90,20),rh=(100,-120))
        title(g,'XE MẬP',t,'#ffd83a',310,150,18);g.tx('bị bỏ lại khắp nơi',540,400,58,'#fff',ol=9)
    elif n=='yawn':
        NS.draw(g,T*260,t);mp(g,540,1400+abs(sin(t*5))*-14,1.3,.9 if t<.7 else xe,'n',(0,-.2),.6,bl,sin(t*2)*.05,t=t,la=(-350,-360),ra=(350,-360));zz(g,800,640,t);title(g,'BUỒN NGỦ QUÁ!',t,'#fff',310,118,16)
    elif n=='corner':
        xmap(g,t);mpt(g,395,640+(1-ease(t/.6))*-300,1.5,t);zz(g,420,520,t,2);title(g,'NGỦ Ở NGÃ TƯ!',t,'#ffd83a',300,116,16)
    elif n=='five':
        xmap(g,t);mpt(g,395,640,1.5,t);q=min(1,t/(d*.55));q2=(t/(d*.55))%1
        import sc_cua as U
        g.c.save();U.tbike(g,640,1330-q*190,1.35,'#e8453c');g.push(1010-q*130,850,-pi/2);U.tbike(g,0,0,1.4,'#8a5ae0',sh='#ff7fae',hc='#ff8fc0');g.pop();g.c.restore()
        if q>=1:tag(g,'KÉÉÉT!',850,1120,'#e8263c',t-d*.55,92)
        k=ease((t-.2)/.4);g.ln([(290,790),(290,790-230*k)],'#ffd83a',16,5);tag(g,'5 MÉT',180,690,'#1b7ad0',t-.4,58) if t>.4 else None
        cone(g,190,1400,1.1,nt,'angry',(.7,-.4),bl,ra=(170,-230+sin(t*14)*20),t=t);title(g,'KHÔNG AI THẤY AI!',t,'#fff',300,100,15)
    elif n=='gate':
        NS.draw(g,0,t);cong(g,540,1240,.98,0,'n',(0,.9),1,t);mp(g,540+(1-ease(t/.7))*600,1405,.95,xe,'smile',(0,-.4),.45,bl,t=t,la=(-320,-90),ra=(320,-90));zz(g,180,780,t,2);title(g,'GIƯỜNG RỘNG QUÁ!',t,'#ffd83a',285,104,15)
    elif n=='climb':
        NS.draw(g,0,t);cong(g,540,1240,1.0,cg,'angry',(0,.8),0,t)
        for i,(x,c,w) in enumerate(((80,'#ffb52e','teo'),(1000,'#8a5ae0','nu'))):
            q=(t*.5+i*.45)%1;y=1240-sin(q*pi)*380;person(g,x+(q-.5)*60*(1 if i else -1),y+150,.72,0,mood='shock',who=w,shirt=c,helmet=False,lh=(-90,-150),rh=(90,-150),lk=(0,-.6))
        mp(g,540,1410,.95,0,'smile',(0,0),0,1,sin(t*2)*.01,t=t,blank=1);zz(g,800,1000,t);title(g,'TRÈO TƯỜNG VỀ!',t,'#fff',285,112,16)
    elif n=='hide':
        NS.draw(g,0,t);bab(g,610,740,1.05,0,'n',(-.6,.4),bl,t=t,pole=480);mp(g,1500-ease(t/(d*.8))*1060,1410,1.2,xe,'sly',(.4,-.4),.4,bl,t=t,la=(-320,-90));title(g,'NÉP VÀO ĐÂY!',t,'#ffd83a',300,120,16)
    elif n=='cover':
        NS.draw(g,0,t);bab(g,540,800-abs(sin(t*6))*50*(t<d*.9),.95,ba,'angry',(0,0),0,la=(-270,-40+sin(t*12)*30),ra=(270,-40-sin(t*12)*30),t=t,pole=560);mp(g,540,1410,1.3,0,'n',(0,0),0,1,sin(t*2)*.01,t=t,blank=1,cap=1);zz(g,830,820,t);title(g,'CHE MẶT BÀ RỒI!',t,'#fff',285,112,16)
    elif n=='ask':
        NS.draw(g,0,t);person(g,310,1430,1.55,te,mood='shock' if te<.1 else 'n',lk=(.8,-.4),helmet=False,lh=(-90,-60),rh=(150,-40),sweat=t,bl=bl);bab(g,800,830,1.0,0,'sly',(-.8,.2),bl,la=(-200,130),t=t,pole=400);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',300,112,16)
    elif n in('f1','f2','f3','f4'):
        rays(g,t,*{'f1':('#c2387a','#d8528e'),'f2':('#b8581a','#d8742e'),'f3':('#a81e3a','#c8384e'),'f4':('#2a5ab0','#3e70c8')}[n])
        h,s_,b,sm,hc={'f1':('Ô TÔ ĐỖ SAI CHỖ','ngã tư, cổng cơ quan, che biển báo','800 NGHÌN – 1 CỦ','NGÃ TƯ, CỔNG: TÍNH CẢ 5 MÉT','#6a1240'),'f2':('Ô TÔ ĐỖ HÀNG ĐÔI','song song với xe đang đỗ','2 – 3 CỦ','TRỪ 2 ĐIỂM BẰNG LÁI','#6a3008'),'f3':('Ô TÔ ĐỖ GÂY ÙN TẮC','dừng, đỗ trái quy định','4 – 6 CỦ','TRỪ 2 ĐIỂM BẰNG LÁI','#5a0a1a'),'f4':('XE MÁY ĐỂ BẬY','lòng đường, vỉa hè trái quy định','400–600 NGHÌN','NGHỊ ĐỊNH 168/2024','#142c66')}[n]
        panel(g,t,h,s_,b,sm,d*.6,hc,570)
        if n=='f4':ride(g,720,0,0,'shock',lk=(-.3,-.8),y=1400,s=.74,sweat=t);cone(g,210,1400,1.0,nt,'n',(.6,-.3),bl,ra=(160,-250+sin(t*9)*20),t=t)
        else:
            bab(g,230,1150,.72,ba,'n',(.6,-.3),bl,ra=(240,-60+sin(t*9)*26),t=t,pole=240)
            if n=='f1':mp(g,730,1410,.84,0,'shock',(-.3,-.6),0,0,t=t,la=(-300,-330),ra=(300,-330))
            elif n=='f2':fcar(g,890,1400,1.1,'#ffb52e','sad',(-.7,0));mp(g,600,1412,.78,0,'shock',(-.3,-.6),0,0,t=t)
            else:mp(g,850,1410,.78,0,'shock',(-.3,-.6),0,0,t=t);[fcar(g,520+i*-10+(i%2)*80,1100+i*100+sin(t*30+i)*3,.62+i*.1,['#8a5ae0','#ffb52e','#5ab8e8'][i],'angry',(.4,0)) for i in range(3)]
    elif n=='double':
        NS.draw(g,0,t);fcar(g,790,1290,1.55,'#ffb52e','shock' if t>d*.4 else 'n',(-.8,.2));mp(g,-300+ease(t/(d*.45))*630,1410,1.05,xe,'smile',(.6,0),.4,bl,t=t,la=(-310,-120),ra=(310,-140));heart(g,590,800-abs(sin(t*4))*30,1.1,'#ff5a8a') if t>d*.45 else None;title(g,'GIƯỜNG ĐÔI!',t,'#ffd83a',300,140,17)
    elif n in('red','stop'):
        NS.draw(g,0,t);g.poly([(130,1262),(950,1262),(1030,1420),(50,1420)],hx('#e8263c',.85),6,soft=False);[g.ln([(190+i*130,1270),(130+i*150,1412)],'#ffffff',9) for i in range(7)]
        if n=='red':tru(g,880,1262,1.0,0,'shock',(-.8,0),0,t=t);mp(g,-300+ease(t/(d*.6))*660,1405,1.1,xe,'smile',(.5,0),.5,bl,t=t,la=(-320,-120),ra=(310,-200));title(g,'TRỐNG TRƠN!',t,'#ffd83a',300,140,17)
        else:tru(g,720,1290,1.32,tr,'n' if tr>.1 else 'sad',(-.6,.1),bl,la=(-230,-330),ra=(210,-340),t=t);mp(g,190,1420,.85,0,'shock',(.8,-.4),0,0,-.04,t=t,ra=(270,-300));title(g,'ĐỪNG CON ƠI!',t,'#fff',300,136,17);tag(g,'CHỖ LẤY NƯỚC CHỮA CHÁY',540,440,'#e8263c',t-.5,56) if t>.5 else None
    elif n=='fire':
        NS.draw(g,0,t);g.glow(820,760,560,'#ff8a2a',.5+.1*sin(t*9));house2(g,800,1230,.95,t);truck(g,370,1400,.95,t);tru(g,70,1380,.5,tr,'n',(.6,-.3),bl,t=t)
        p=[(560,1010),(700,620),(760,800)];[g.ell(560+q*230,1000-sin(q*pi*.72)*330,12+q*18,12+q*16,'#9adcff',0,soft=False,al=.85) for q in [((t*1.3+i/16)%1) for i in range(16)]];smoke_(g,830,520,t);title(g,'LẤY NƯỚC KỊP!',max(0,t-d*.55),'#ffd83a',300,124,16) if t>d*.55 else None
    elif n=='saved':
        NS.draw(g,0,t);g.c.rectangle(0,0,W,H);g.col('#ffa060',.16);g.c.fill();house2(g,860,1210,.62,t,0);truck(g,210,1230,.55,t)
        g.glow(540,1060,420,'#ffe0a0',.55);bag_(g,400,1410,1.25,t,bl);person(g,690,1410,.92,0,mood='smile',shirt='#ffb52e',helmet=False,lk=(-.5,-.3),lh=(-120,-60),rh=(90,40),bl=bl);heart(g,560,800-abs(sin(t*3))*24,1.3);title(g,'AN TOÀN RỒI!',t,'#fff',310,124,16)
        if t>d*.6:clock5(g,880,640,110,t-d*.6,.8)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a2a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*1500,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.glow(540,760,540,'#ffc88a',.5);clock5(g,540,720,250,t,.45);heart(g,540,735,2.1+.1*sin(t*5)) if t>d*.45 else None;mp(g,540,1420,.72,xe,'sad' if xe<.1 else 'n',(0,-.7),.15,bl,t=t,la=(-250,-330),ra=(250,-330));title(g,'5 PHÚT = 1 CUỘC ĐỜI',t,'#ffd83a',330,90,14)
    elif n=='go':
        NS.draw(g,T*700,t);dash(g,t,7);mp(g,470,1400-abs(sin(t*9))*16,1.2,xe,'smile' if xe<.1 else 'n',(.5,0),0,bl,sin(t*6)*.03,t=t,la=(-310,-160),ra=(340,-330+sin(t*9)*20));g.push(900,640,-.04,back(t/.3));g.box(-130,-130,260,260,34,'#1b6ae8',9);g.tx('P',0,76,220);g.pop();title(g,'VÀO BÃI XE!',t,'#ffd83a',310,140,17)
    elif n=='hotel':
        lot(g,t);pboy(g,330,760,1.2,bx,'smile' if bx<.1 else 'n',(.3,.1),bl,la=(-210,-20+sin(t*8)*22),ra=(260,90),t=t,pole=350);mp(g,790,1420,.85,0,'smile',(-.01,0),0,bl,t=t);title(g,'KHÁCH SẠN BÃI XE',t,'#ffd83a',290,106,15)
        for i in range(5):star(g,300+i*120,400,30*back((t-.3-i*.1)/.25) if t>.3+i*.1 else .1,'#ffd83a',5)
    elif n=='sleep':
        lot(g,t);mp(g,540,1420,1.2,xe,'smile' if xe<.1 else 'n',(0,0),.55 if t<d*.45 else 1,0,sin(t*2)*.012,t=t,blank=1);fcar(g,40,1400,1.1,'#ffb52e','smile',(0,0));fcar(g,1040,1400,1.1,'#8a5ae0','smile',(0,0));zz(g,760,760,t);title(g,'CHÚC NGỦ NGON!',t,'#fff',310,116,16)
    elif n=='morning':
        DS.draw(g,0,t);mp(g,640,1400,1.15,0,'n' if t<d*.5 else 'shock',(-.3,.2),.3 if t<d*.5 else 0,bl,t=t,la=(-300,-130));person(g,190,1430,1.3,te,mood='smile' if t<d*.5 and te<.1 else('n' if te>.1 else 'shock'),lk=(.7,0),helmet=False,rh=(130,-170+sin(t*9)*20),lh=(-90,20),bl=bl);title(g,'SÁNG RỒI!' if t<d*.55 else 'ỦA???',t if t<d*.55 else t-d*.55,'#ffd83a',310,150,18)
    elif n=='blocked':
        DS.draw(g,0,t);mp(g,540,1260,1.15,xe,'shock' if xe<.1 else 'sad',(0,.9),0,0,t=t,la=(-320,-420+sin(t*12)*20),ra=(320,-420-sin(t*12)*20),cap=1);sidec(g,540,1420,1.15,t);title(g,'BỊ CHẶN ĐẦU!',t,'#fff',300,136,17)
    elif n=='who':
        rays(g,t,'#d8362e','#ee5548');person(g,540,1640,2.0,te,mood='angry',lk=(sin(t*4)*.8,0),helmet=False,lh=(-150,-60+sin(t*16)*16),rh=(150,-120+sin(t*16)*16),bl=bl);title(g,'AI KỲ CỤC VẬY?',t,'#fff',310,120,16)
    elif n=='nu':
        DS.draw(g,0,t);sidec(g,760,1400,1.0,t);person(g,350,1440,1.6,nu,who='nu',mood='smile' if nu<.1 else 'n',lk=(.01 if nu<.1 else .3,0),helmet=False,lh=(-120,-120),rh=(130,-60),bl=bl);tea(g,350-120*1.6,1440-1.6*(150+220)+10,1.3);title(g,'CÓ 5 PHÚT THÔI MÀ!',t,'#ffd83a',310,106,16)
    elif n=='duh':
        DS.draw(g,0,t);mp(g,620,1400,1.25,xe,'sly' if xe<.1 else 'n',(-.9,.1),.35,bl,t=t,la=(-320,-250),ra=(310,-130));person(g,170,1440,1.15,0,mood='shock',lk=(.3,-.2),helmet=False,lh=(-100,-50),rh=(100,-50),sweat=t);title(g,'NGHE QUEN KHÔNG?',t,'#ffd83a',310,110,16)
    elif n=='cta':
        rays(g,t,'#1b8a8a','#2aa8a0');title(g,'ĐỖ 5 PHÚT THÔI MÀ',t,'#fff',285,96,15);title(g,'CŨNG PHẢI ĐÚNG CHỖ!',max(0,t-.5),'#ffd83a',415,94,15);mp(g,480,1400,1.25,xe,'smile' if xe<.1 else 'n',(0,0),0,bl,sin(t*4)*.02,t=t,la=(-320,-160),ra=(340,-380+sin(t*9)*24));pboy(g,930,1000,.55,0,'smile',t=t,pole=560)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY ĐỖ XE BẬY',540,560,'#e8267a',t-2.0,54)
def smoke_(g,x,y,t):
    for i in range(6):q=(t*.35+i/6)%1;g.ell(x+q*130+sin(q*6+i)*20,y-q*330,40+q*60,36+q*50,'#5a5068',0,soft=False,al=.55*(1-q))
def bag_(g,x,y,s,t,bl):
    person(g,x,y,s,0,who='nu',shirt='#8a5ab0',helmet=False,mood='smile',lk=(.5,.3),lh=(-80,30),rh=(140,-20),bl=bl);hy=y-s*376
    g.ell(x,hy-s*128,s*46,s*36,'#e8e4ee',5);g.blob([(x-s*104,hy-s*10),(x-s*94,hy-s*84),(x-s*40,hy-s*126),(x+s*30,hy-s*128),(x+s*90,hy-s*88),(x+s*104,hy-s*10),(x+s*76,hy-s*56),(x+s*10,hy-s*74),(x-s*76,hy-s*50)],'#e8e4ee',5)
def tea(g,x,y,s):
    g.push(x,y,.08,s);g.ln([(6,-60),(20,-130)],'#ff5a8a',13,3);g.poly([(-42,-60),(42,-60),(30,56),(-30,56)],'#d8a070',6);g.box(-48,-74,96,18,8,'#ffffff',4);[g.ell(-20+(i%3)*19,26+(i//3)*17,8,8,'#3a1a14',0) for i in range(6)];g.pop()
def sidec(g,x,y,s,t):
    """xe hồng của Nụ nhìn ngang"""
    g.shadow(x,y+5,360*s,30*s);g.push(x,y,0,s);g.blob([(-330,-70),(-330,-160),(-220,-190),(-130,-300),(110,-300),(210,-190),(320,-160),(336,-70)],'#ff7ab0',9);g.blob([(-180,-190),(-110,-276),(-10,-276),(-10,-190)],'#d8f4ff',6);g.blob([(16,-190),(16,-276),(96,-276),(166,-190)],'#d8f4ff',6)
    eye(g,262,-136,24,(0,-.4));mouth(g,300,-96,36,0,'smile');heart(g,-20,-120,1.0,'#ffffff',4);[wheel(g,a,-56,58,0) for a in(-200,200)];g.pop()
def xmap(g,t):
    """ngã tư nhìn từ trên"""
    g.col('#3a6a58');g.c.paint();g.box(-20,-20,330,760,10,'#8a84a8',6);g.box(-20,1000,330,1000,10,'#8a84a8',6);g.box(790,-20,330,760,10,'#8a84a8',6);g.box(790,1000,330,1000,10,'#8a84a8',6)
    [g.box(a,b,230,220,12,c,7) for a,b,c in((20,420,'#7a5a9a'),(840,420,'#8a4a78'),(20,1060,'#4a7a98'),(840,1060,'#6a5a88'))]
    g.c.rectangle(310,0,480,H);g.col('#4a4a6c');g.c.fill();g.c.rectangle(0,740,W,260);g.c.fill()
    [(g.c.rectangle(542,y,14,70),g.col('#c8c0e8'),g.c.fill()) for y in range(0,700,130)];[(g.c.rectangle(542,y,14,70),g.col('#c8c0e8'),g.c.fill()) for y in range(1090,1900,130)];[(g.c.rectangle(x,863,70,14),g.col('#c8c0e8'),g.c.fill()) for x in(20,160,860,1000)]
    [(g.c.rectangle(326+i*58,1012,32,60),g.col('#ffffff',.85),g.c.fill()) for i in range(8)]
def mpt(g,x,y,s,t):
    """xe Mập nhìn từ trên, đang ngủ"""
    g.push(x,y+sin(t*3)*3,0,s);[g.box(sx*64-11,b,22,44,8,'#22232c',3) for sx in(-1,1) for b in(-86,46)];g.box(-66,-124,132,240,46,MC,7);g.box(-50,-66,100,40,14,'#d8f4ff',4);g.box(-46,-16,92,76,12,li(MC,.3),4);g.box(-48,70,96,28,10,'#d8f4ff',4)
    [g.ln([(sx*24-14,-44),(sx*24,-36),(sx*24+14,-44)],'#2a1530',6) for sx in(-1,1)];g.box(-76,-8,152,130,26,'#ff8fb8',6);[g.ell(-44+(i%3)*44,28+(i//3)*50,10,10,'#fff',0,soft=False) for i in range(6)];g.pop()
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];mag=lambda:s.np.concatenate([s.ding(1046*2**(k/12),.12) for k in(0,4,7,12)])
    A('hook',.03,mag(),.2);A('hook',.5,s.coin(),.25);A('intro',.05,s.pop(),.3);A('yawn',.1,s.sw(500,230,.8,2),.2);A('corner',.1,s.whoosh(.5,300,1500),.3);A('five',.1,s.beep(1500,.1),.2);A('five',.25,s.beep(1500,.1),.2);A('five',d('five')*.53,s.sw(1900,1500,.5,2),.16)
    A('gate',0,s.motor(.7,90,60),.25);A('climb',.05,s.boing(),.25);A('climb',d('climb')*.6,s.boing(),.2);A('hide',0,s.motor(d('hide')*.7,100,60),.2);[A('cover',.1+k*.52,s.boing(),.18) for k in range(4)];A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2','f3','f4'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('f3',.5,s.horn(.35),.12);A('double',d('double')*.45,s.ding(1568),.25);A('red',0,s.motor(d('red')*.6,90,60),.2);A('stop',.02,s.buzz(.3),.3);[A('fire',k*.9,s.sw(700,1100,.42,1),.07) for k in range(6)];A('fire',0,s.whoosh(d('fire')*.95,300,1600),.14);A('saved',.1,s.ding(1318,1),.2);A('heart',d('heart')*.45,s.ding(1046,1.2),.28);[A('heart',.3+k*.5,s.beep(1300,.03),.1) for k in range(8)]
    A('go',0,s.motor(d('go'),80,130),.18);A('hotel',.03,s.ding(1568),.35);A('hotel',.3,s.ding(1975),.3);A('sleep',.05,mag(),.12);[A('sleep',d('sleep')*.6+k*.7,s.sw(90,130,.5,2),.2) for k in range(2)];A('morning',.05,s.up(),.25);A('morning',d('morning')*.55,s.boing(),.3);A('blocked',.03,s.horn(.4),.25);A('who',.03,s.thud(),.5);A('nu',.05,mag(),.25);A('duh',.05,s.down(),.25);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
