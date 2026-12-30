from lib import *
from sc_den import title,dash,smoke,tag,ride,stopline
from sc_dt import panel
from sc_nguoc import bigcar
VOICES={'cg':(6,1.1,2),'tr':(9,1.12,-1),'meo':(3,1.12,2),'me':(1,1.0,-1)}
HEAD='GIỌNG HÁT CÒI VÀNG'
FINE_TAGS=('f1','f2','f3','f4')
SOFT=('mom','shame','heart','sorry')
NS=Street(True,77)
GD='#ffc62e'
# ---- khu phố đêm: 5 nhà ống, cửa sổ tắt/bật
HS=[(-20,210,760,'#6a5a9a'),(196,220,900,'#4a6a9a'),(422,236,700,'#8a5a86'),(664,206,860,'#4a7a8a'),(876,230,740,'#7a5a7a')]
def wins():return [(x+w*(.3+.42*j),1180-h+130+i*178) for x,w,h,c in HS for i in range(int((h-200)//178)+1) for j in(0,1)]
WN=wins()
def _hood(g):
    g.lin(0,0,0,1250,(0,'#0d1040'),(.55,'#2a2a78'),(1,'#5a3a86'));g.c.paint();r=random.Random(5)
    for i in range(90):a=1.5+r.random()*3;g.ell(r.random()*W,r.random()*700,a,a,'#ffffff',0,soft=False,al=.3+.6*r.random())
    for x,w,h,c in HS:
        g.box(x,1180-h,w,h+10,6,c,5);g.box(x-8,1180-h-20,w+16,30,6,li(c,.25),5)
        g.box(x+w*.2,1040,w*.6,140,6,'#2a2348',5);[g.ln([(x+w*.2,1060+k*24),(x+w*.8,1060+k*24)],'#463c70',4) for k in range(5)]
    for x,y in WN:g.box(x-40,y-52,80,100,8,'#171638',5);g.ln([(x,y-52),(x,y+48)],'#34326a',4)
    g.ln([(0,360),(540,430),(1080,350)],'#1a1838',5);g.ln([(0,384),(540,462),(1080,380)],'#1a1838',5)
    g.c.rectangle(0,1180,W,50);g.col('#4c4878');g.c.fill();g.lin(0,1226,0,H,(0,'#34345a'),(1,'#1a1a36'));g.c.rectangle(0,1226,W,H);g.c.fill()
HT=tile(W,_hood)
def hood(g,t,lit=0,heads=0):
    """lit 0..1 tỉ lệ cửa sổ sáng; heads = số người thò đầu ra"""
    g.c.set_source_surface(HT,0,0);g.c.paint()
    for i,(x,y) in enumerate(WN):
        if (i*7)%len(WN)<lit*len(WN):
            g.glow(x,y,110,'#ffd86a',.45);g.box(x-40,y-52,80,100,8,'#ffe08a',5)
            if (i*7)%len(WN)<heads:
                g.c.save();g.c.rectangle(x-60,y-90,120,138);g.c.clip();j=abs(sin(t*9+i))*16;head(g,x,y+16-j,.42,0,mood='shock',lk=(sin(t*4+i)*.7,.4),who='nu' if i%3==0 else 'teo',helmet=False);g.c.restore();g.box(x-46,y+44,92,14,4,'#c9b8e0',4)
def zz(g,x,y,t,n=3,c='#cfe0ff'):
    for i in range(n):q=(t*.45+i/n)%1;g.tx('z',x+q*70+10*sin(q*9),y-q*190,38+q*46,hx(c,1-q*.7),ol=5)
def notes(g,x,y,t,n=7,sp=620,c=('#ffd83a','#ff7ad0','#7ae0ff')):
    for i in range(n):
        q=(t*.8+i/n)%1;a=-.2-i*.42;px,py=x+cos(a)*q*sp,y+sin(a)*q*sp*.8;k=.8+q*.9;g.push(px,py,sin(t*6+i)*.3,k);g.ln([(14,0),(14,-62),(44,-48)],c[i%3],11,5);g.ell(0,2,19,15,c[i%3],5);g.pop()
def horn_(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-190,60),ra=(190,60),bl=0,t=0,tie=1,mic=0,sick=0,tears=0,legs=1):
    """anh Còi: loa còi vàng, tóc bóp cao su, nơ đỏ. gốc = giữa mặt"""
    c=GD if not sick else '#c8b88a';g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):limb(g,(sx*46,190),(sx*54,318),0,'#2a2440',28);g.blob([(sx*54-34,340),(sx*54-26,308),(sx*54+20,306),(sx*54+50,340)],'#e8453c',5)
    limb(g,(-96,140),la,18,'#2a2440',28)
    g.blob([(-84,100),(84,100),(104,206),(0,232),(-104,206)],'#2a2440',6);g.poly([(0,120),(26,150),(0,226),(-26,150)],'#ffffff',4,soft=False)
    # tóc: quả bóp cao su kiểu còi xưa
    g.ln([(60,-60),(170,-250),(20,-262)],dk(c,.1),46,6);g.c.new_path();g.c.arc(-8,-206,54,0,2*pi);g.col(dk(c,.62));g.c.set_line_width(44);g.c.stroke_preserve();g.col(dk(c,.1));g.c.set_line_width(32);g.c.stroke()
    q=1-.18*o;g.push(-56,-262,-.5);g.blob([(20,-30*q),(-40,-62*q),(-130,-58*q),(-170,0),(-130,58*q),(-40,62*q),(20,30*q)],'#2a2648',6);g.ell(-86,-30*q,40,12,'#7a76b0',0,soft=False,al=.8);g.box(4,-32,30,64,8,'#c9d2de',5);g.pop()
    r=1+.05*o;g.ell(0,0,168*r,150*r,c,8);g.ell(0,0,140*r,124*r,li(c,.25),5)
    for k in range(12):a=k*pi/6+.26;g.ln([(cos(a)*146*r,sin(a)*130*r),(cos(a)*160*r,sin(a)*142*r)],dk(c,.3),7)
    for sx in(-1,1):eye(g,sx*50,-30,38,lk,bl,.35 if sick else 0,'happy' if mood=='smile' and o<.1 else mood);g.glow(sx*92,26,30,'#ff5a4a',.55)
    k={'angry':.4,'sad':-.4}.get(mood,0);[g.ln([(sx*50-28,-84+sx*k*24),(sx*50+28,-84-sx*k*24)],'#6a4210',12) for sx in(-1,1)]
    mouth(g,0,52,80,o,mood)
    if tears:[g.ell(sx*62,10+((t*1.2+sx*.25)%1)*80,10,16,'#7ad0ff',3) for sx in(-1,1)]
    if tie:g.poly([(0,150),(-58,118),(-58,184)],'#e8263c',5);g.poly([(0,150),(58,118),(58,184)],'#e8263c',5);g.ell(0,150,17,17,'#ff5a6a',4)
    if sick:g.blob([(-130,96),(0,138),(130,96),(124,148),(0,186),(-124,148)],'#7ab0e8',6);g.box(56,140,52,110,10,'#7ab0e8',5)
    limb(g,(96,140),ra,-18,'#2a2440',28)
    if mic:g.push(ra[0],ra[1],-.5);g.ln([(0,10),(0,70)],'#4a4a60',22,4);g.ell(0,-14,34,38,'#c9d2de',5);[g.ln([(-26,-26+q*14),(26,-26+q*14)],'#7d8797',4) for q in range(3)];g.pop()
    for p in(la,ra):g.ell(p[0],p[1],27,27,'#ffffff',4)
    g.pop()
def moon(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-250,120),ra=(250,120),bl=0,t=0,hat=1,arms=1):
    """ông Trăng giám khảo"""
    g.glow(x,y,330*s,'#fff0a0',.55);g.push(x,y+sin(t*2)*7,rot,s)
    if arms:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*150,70),p,sx*-26,'#ffe9a0',30);g.ell(p[0],p[1],32,32,'#ffffff',5)
    g.ell(0,0,190,186,'#ffe68a',8)
    for a,b,q in((-120,70,24),(126,-40,20),(104,96,15),(-60,142,14)):g.ell(a,b,q,q*.85,'#f2cc62',0,soft=False)
    for sx in(-1,1):eye(g,sx*62,-26,42,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.c.new_path();g.c.arc(sx*62,-24,58,0,2*pi);g.col('#8a5a2a');g.c.set_line_width(9);g.c.stroke();g.glow(sx*116,42,34,'#ff8a5a',.6)
    g.ln([(-6,-26),(6,-26)],'#8a5a2a',9);k={'angry':.4,'sad':-.4}.get(mood,0);[g.ln([(sx*62-34,-98+sx*k*26),(sx*62+34,-98-sx*k*26)],'#ffffff',17,4) for sx in(-1,1)]
    g.blob([(-84,66),(-30,42),(0,52),(30,42),(84,66),(40,78),(0,66),(-40,78)],'#ffffff',4);mouth(g,0,100,74,o,mood)
    if hat:
        sw=sin(t*2)*14;g.blob([(-150,-120),(-90,-210),(20,-260),(150,-230),(230+sw,-130),(196+sw,-110),(130,-170),(156,-112),(0,-156)],'#5a6ae8',7);[star(g,a,b,18,'#ffe68a',0) for a,b in((-50,-190),(40,-218),(120,-198))];g.ell(216+sw,-108,30,30,'#ffffff',5);g.ln([(-154,-114),(0,-150),(156,-108)],'#ffffff',34,5)
    g.pop()
def cat(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,t=0,pot=0,rot=0):
    g.push(x,y,rot,s);c='#f29a3a';a=sin(t*4)*.3
    g.ln([(80,150),(190,120),(190+a*70,10)],c,34,5);g.blob([(-90,60),(0,30),(90,60),(110,190),(0,214),(-110,190)],c,6);g.ell(0,140,54,60,'#fff0d8',0,soft=False);[g.ell(sx*52,204,36,22,'#fff0d8',5) for sx in(-1,1)]
    for sx in(-1,1):g.poly([(sx*110,-50),(sx*96,-158),(sx*24,-104)],c,6);g.poly([(sx*92,-76),(sx*86,-126),(sx*50,-98)],'#ff9ab0',0)
    g.blob([(-122,-10),(-90,-92),(0,-112),(90,-92),(122,-10),(84,70),(0,92),(-84,70)],c,6);[g.ln([(k*30,-104),(k*24,-66)],'#b8651a',12) for k in(-1,0,1)]
    for sx in(-1,1):eye(g,sx*48,-16,36,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#3a8a4a');[g.ln([(sx*70,34+k*14),(sx*150,22+k*26)],'#ffffff',5) for k in(0,1)]
    g.ell(0,24,14,10,'#ff7a90',3);mouth(g,0,50,50,o,mood)
    if pot:
        g.push(0,-104,-.1);g.poly([(-110,-10),(-96,-120),(96,-120),(110,-10)],'#aab4c4',7);g.box(-122,-26,244,28,12,'#c9d2de',6);[g.ell(sx*114,-76,20,28,'#8d96a5',5) for sx in(-1,1)];g.pop()
        g.blob([(-116,-112),(0,-96),(116,-112),(110,-40),(84,-70),(60,-4),(30,-66),(-10,-30),(-40,-72),(-70,10),(-96,-60)],'#fff6e0',5);[g.ell(-80+i*44,-92+(i%2)*14,8,6,'#4aa84a',0) for i in range(5)]
    g.pop()
def shades(g,x,y,s,rot=0):  # kính đen ông bầu, toạ độ giữa đầu
    g.push(x,y,rot,s);g.box(-80,-40,86,56,20,'#1a1626',5);g.box(6+8,-40,86,56,20,'#1a1626',5);g.ln([(0,-28),(20,-28)],'#1a1626',12);[g.ln([(a,-30),(a+22,-4)],'#6a66a0',8) for a in(-58,34)];g.pop()
def boss(g,x,y,s,o=0,sh=1,**k):
    person(g,x,y,s,o,**k)
    if sh:shades(g,x,y-376*s,s)
    g.c.new_path();g.c.save();g.c.translate(x,y-262*s);g.c.scale(s,s);g.c.arc(0,-8,44,.25,pi-.25);g.c.restore();g.col('#ffc62e');g.c.set_line_width(11*s);g.c.stroke()
def beam(g,x0,y0,x1,w,y1=1420,a=.3,c='#fff3b0'):
    g.c.new_path();g.c.move_to(x0-20,y0);g.c.line_to(x0+20,y0);g.c.line_to(x1+w,y1);g.c.line_to(x1-w,y1);g.c.close_path();g.lin(x0,y0,x1,y1,(0,hx(c,a*1.6)),(1,hx(c,a*.5)));g.c.fill()
def stage(g,t,floor=1290):
    g.lin(0,0,0,1300,(0,'#1a1050'),(1,'#5a2a90'));g.c.paint()
    for i in range(16):
        g.ell(40+i*67,232+30*sin(i/15*pi),17,17,['#ffd83a','#ff7ad0','#7ae0ff'][(i+int(t*5))%3],3);
    for sx in(-1,1):
        for k in range(3):q=540+sx*(560-k*62);g.blob([(q-60,-20),(q+60,-20),(q+50+10*sin(t+k),700),(q+36,floor),(q-36,floor),(q-50,700)],dk('#d8264c',.12*k),6)
    g.box(-60,floor,1200,600,0,'#a8622e',8);[g.ln([(540+(i-4)*150,floor),(540+(i-4)*260,H)],'#7a4218',6) for i in range(9)]
def jdesk(g,y,s_=None):
    g.box(120,y,840,300,30,'#7a3ab8',9);g.box(90,y-34,900,60,20,'#a85ae0',8);[star(g,230+i*155,y+110,34) for i in range(5)] if not s_ else g.tx(s_,540,y+130,84,'#ffd83a',ol=9,maxw=760)
def clock_(g,x,y,r,h,m,t=0,c='#fff7e0',ring=0):
    g.push(x,y,sin(t*40)*.05*ring);[g.ell(sx*r*.62,-r*.92,r*.34,r*.3,'#e8453c',7) for sx in(-1,1)] if ring else None;g.ell(0,0,r,r,'#e8453c',9);g.ell(0,0,r*.84,r*.84,c,5,soft=False)
    for i in range(12):a=i*pi/6;g.ln([(sin(a)*r*.68,-cos(a)*r*.68),(sin(a)*r*.77,-cos(a)*r*.77)],'#3a2a50',9)
    a=(h%12+m/60)*pi/6;b=m*pi/30;g.ln([(0,0),(sin(a)*r*.42,-cos(a)*r*.42)],'#3a2a50',20);g.ln([(0,0),(sin(b)*r*.64,-cos(b)*r*.64)],'#e8263c',12);g.ell(0,0,16,16,'#3a2a50',0);g.pop()
def nohorn(g,x,y,s,k=1):
    g.push(x,y,0,s*k);g.ell(0,0,200,200,'#e8263c',9);g.ell(0,0,156,156,'#ffffff',5,soft=False);g.poly([(-90,-26),(-36,-26),(56,-86),(56,86),(-36,26),(-90,26)],'#22243a',4,soft=False);[(g.c.new_path(),g.c.arc(56,0,38+i*26,-.7,.7),g.col('#22243a'),g.c.set_line_width(13),g.c.stroke()) for i in range(2)];g.ln([(-112,-112),(112,112)],'#e8263c',34);g.pop()
def baby(g,x,y,s,t,wake=0,o=0):
    """em bé ngủ trong chăn"""
    g.push(x,y,0,s);g.blob([(-150,-20),(-60,-70),(90,-60),(240,-20),(270,60),(200,110),(-90,110),(-160,60)],'#ffb0c8',6);[g.ell(20+i*70,20+(i%2)*40,14,14,'#ffffff',0,soft=False) for i in range(3)]
    g.ell(-110,-14,84,78,SK,5);g.ln([(-120,-90),(-104,-118),(-84,-104)],'#2b1a22',9);g.box(-172,-62,120,34,12,'#ffffff',4);g.glow(-150,22,26,'#ff4a4a',.9);g.glow(-72,22,26,'#ff4a4a',.9)
    if wake:[eye(g,-110+sx*30,-4,20,(0,0),0,0,'shock') for sx in(-1,1)];mouth(g,-110,38,36,.9,'sad')
    else:[g.ln([(-110+sx*32-14,0),(-110+sx*32,9),(-110+sx*32+14,0)],'#2a1530',6) for sx in(-1,1)];g.ell(-110,36,9,7+3*sin(t*2.4),'#8a2a3a',0)
    g.pop()
def mum(g,x,y,s,o=0,mood='sad',lk=(0,0),bl=0,**k):
    person(g,x,y,s,o,who='nu',shirt='#6ab0a0',helmet=False,mood=mood,lk=lk,bl=bl,**k);g.push(x,y-376*s,0,s);g.ell(0,-128,44,34,'#2b1a22',5);g.pop()
def cup_(g,x,y,s,t=0):
    g.glow(x,y-80*s,240*s,'#fff0a0',.6);g.push(x,y,0,s);[g.ln([(sx*70,-150),(sx*150,-120),(sx*56,-50)],GD,20,5) for sx in(-1,1)];g.blob([(-88,-180),(88,-180),(66,-50),(0,-8),(-66,-50)],GD,7);g.box(-16,-12,32,44,4,'#e8a91e',4);g.box(-74,28,148,46,10,'#a86a3a',6);g.tx('IM LẶNG',0,62,30,'#ffe68a',maxw=130);star(g,0,-112,38,'#ffffff',4);g.pop()
def waves(g,x,y,t,n=4,c='#ffffff',a0=-.6,a1=.6,r0=190,dr=95,flip=1):
    for i in range(n):q=((t*2.2+i/n)%1);g.c.new_path();g.c.save();g.c.translate(x,y);g.c.scale(flip,1);g.c.arc(0,0,r0+q*dr*n,a0,a1);g.c.restore();g.col(c,.9*(1-q));g.c.set_line_width(20*(1-q*.5));g.c.stroke()
def road(g,off,t):NS.draw(g,off,t)
def draw(g,n,t,d,T,o):
    te,cg,tr,me,meo=(o(k) for k in('teo','cg','tr','me','meo'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        hood(g,t,0);beam(g,-60,300,540,330,1440,.35);beam(g,1140,300,540,330,1440,.35);g.ell(540,1420,330,56,'#fff3b0',0,soft=False,al=.5)
        zz(g,250,560,t);zz(g,820,520,t+.4);horn_(g,540,1010+abs(sin(t*6))*-22,1.12,cg,'smile' if t<d*.5 else 'sly',(0,-.1),sin(t*5)*.05,la=(-230,-60+sin(t*9)*24),ra=(150,64),t=t,mic=1)
        title(g,'CÒI XE ĐI THI HÁT',t,'#fff',310,104,16);title(g,'LÚC NỬA ĐÊM?!',max(0,t-.5),'#ffd83a',445,124,17)
    elif n=='stage':
        stage(g,t);beam(g,540,200,540,400,1300,.25);moon(g,540,720,1.35,tr,'smile' if tr<.1 else 'n',(0,.1),sin(t*2)*.03,la=(-270,-40+sin(t*8)*30),ra=(270,-40-sin(t*8)*30),bl=bl,t=t);jdesk(g,1160,'GIÁM KHẢO TRĂNG');title(g,'GIỌNG HÁT CÒI VÀNG',t,'#ffd83a',330,98,16)
    elif n=='coach':
        stage(g,t);boss(g,340,1500,1.55,te,lh=(-130,10),rh=(140,-160+sin(t*12)*16),mood='smile' if te<.1 else 'n',bl=bl);horn_(g,810,1060,.88,0,'smile',(-.5,0),sin(t*6)*.06,la=(-180,-10),ra=(150,64),t=t,mic=1);title(g,'TO NHẤT XÓM!',t,'#ffd83a',345,120,16)
    elif n=='sing':
        hood(g,t,0);go=t>d*.5;j=sin(t*70)*7*go;g.push(j,0)
        if not go:
            k=min(2,int(t/(d*.5)*3));g.tx(str(k+1),540,560,300,'#ffd83a',F3,ol=20);horn_(g,540,1050,1.12,cg,'n',(0,-.2),0,la=(-120,150),ra=(150,64),t=t,mic=1)
        else:
            u=t-d*.5;[waves(g,540,1000,u,4,c,a0,a0+1.0,210,120) for a0,c in((-1.1,'#ffd83a'),(-3.05,'#ff7ad0'),(.4,'#7ae0ff'),(2.2,'#ffffff'))];notes(g,540,900,u,9,760);horn_(g,540,1000,1.25+.05*sin(t*30),.95,'n',(0,-.6),sin(t*16)*.1,la=(-250,-120),ra=(250,-120),t=t);title(g,'BÍP BÍP BÍÍÍÍP!!!',u,'#fff',330,130,18)
        g.pop()
    elif n=='wake':
        q=clamp(t/(d*.35));g.push(sin(t*60)*6*(1-q),0);hood(g,t,q,int(q*len(WN)));g.pop();k=ease(t/.3);bikeboss(g,t,.8);title(g,'CẢ XÓM BẬT DẬY!',t,'#ffd83a',300,110,16);moon(g,880,1080,.0001) if 0 else None
    elif n=='cat':
        g.lin(0,0,0,H,(0,'#c86a3a'),(1,'#7a3020'));g.c.paint();[g.box((i%7)*170-60+(i//7%2)*80,300+(i//7)*150,160,140,8,'#d8814a',4,soft=False) for i in range(49)];g.box(-40,1240,1160,700,0,'#6a4630',8);g.box(-40,1210,1160,56,8,'#9a6a44',7)
        q=ease(t/.45);g.glow(540,1050,420,'#ffd08a',.5);cat(g,540,-200+q*1190,1.55,meo,'angry' if t>.6 else 'shock',(0,.1),bl,t,1 if t>.45 else 0,(1-q)*2)
        if t>.45:[g.ell(540+cos(i)*(180+(t-.45)*620),1000-sin(i*1.7)*200+(t-.45)**2*900,20,16,'#fff6e0',4) for i in range(10) if t<1.5];title(g,'RỚT VÔ NỒI CHÁO!',t-.45,'#fff',320,104,16)
    elif n=='clock':
        hood(g,t,.5);moon(g,310,800,.95,tr,'angry',(.6,0),sin(t*7)*.03,la=(-210,130),ra=(250,-30),bl=bl,t=t);clock_(g,760,800,230,11,0,t,ring=1 if t>d*.5 else 0);title(g,'MẤY GIỜ RỒI?' if t<d*.55 else '11 GIỜ ĐÊM!',t if t<d*.55 else t-d*.55,'#ffd83a',340,130,17);horn_(g,540,1240,.5,0,'shock',(.3,-.8),0,t=t)
    elif n=='fun':
        road(g,T*300,t);ride(g,500,te,T*7,'smile' if te<.1 else 'n',lk=(.5,-.2),s=1.12,bl=bl);horn_(g,880,900,.5,.8 if int(t*5)%2 else 0,'smile',(-.4,0),sin(t*10)*.1,t=t,ra=(170,-40),legs=1);notes(g,880,860,t,5,300);title(g,'BẤM CHO VUI?',t,'#fff',310,120,16)
    elif n=='rule':
        g.lin(0,0,0,H,(0,'#141650'),(1,'#4a3088'));g.c.paint();[star(g,(i*173)%1080,(i*97)%420+200,9+4*sin(t*4+i),'#fff6c0',0) for i in range(12)]
        k=back(t/.3);g.push(540,700,0,k);g.box(-450,-300,900,560,56,'#fff7e6',10,soft=False);g.box(-450,-300,900,120,56,'#e8263c',0);g.tx('KHU ĐÔNG DÂN CƯ',0,-216,72,'#fff',maxw=800);g.tx('22H → 5H',0,20,190,'#3a2a88',F3,maxw=780);g.tx('KHÔNG BẤM CÒI!',0,170,92,'#e8263c',maxw=780);g.pop()
        moon(g,240,1200,.62,tr,'n',(.6,-.4),0,ra=(230,-60+sin(t*8)*20),bl=bl,t=t);nohorn(g,760,1190,.95,back((t-.6)/.3) if t>.6 else 0)
    elif n=='hosp':
        hood(g,t,.15);g.box(170,470,740,760,16,'#eef6fa',9);g.box(170,440,740,60,10,'#5ac0c8',7);[g.box(230+a*170,700+b*170,110,110,8,'#8ad0e8' if (a+b)%2 else '#ffe08a',5) for a in range(4) for b in range(2)];g.box(450,1050,180,180,8,'#5a90b0',6);g.ell(540,585,76,76,'#ffffff',6);g.box(520,535,40,100,4,'#e8263c',0,soft=False);g.box(490,565,100,40,4,'#e8263c',0,soft=False)
        x=1300-ease(t/(d*.6))*520;amb(g,x,1400,.95,t);moon(g,190,1120,.55,tr,'n',(.7,0),0,bl=bl,t=t);nohorn(g,800,640,.55,back((t-.3)/.3) if t>.3 else 0);title(g,'BỆNH VIỆN CŨNG VẬY!',t,'#ffd83a',330,92,15)
    elif n=='ask':
        stage(g,t);boss(g,390,1560,1.75,te,lh=(-140,-90),rh=(140,-90),mood='n',bl=bl);horn_(g,850,1130,.72,0,'smile',(-.5,-.3),sin(t*5)*.06,t=t);title(g,'GIẢI BAO NHIÊU ẠH?'.replace('ẠH','Ạ'),t,'#ffd83a',345,98,16)
    elif n in('f1','f2','f3','f4'):
        rays(g,t,*{'f1':('#2a3a9a','#3c50b8'),'f2':('#1b7a7a','#2a9696'),'f3':('#b01a3a','#cc3450'),'f4':('#8a4a12','#aa6424')}[n])
        a={'f1':('XE MÁY BẤM CÒI 22H – 5H','trong khu đông dân cư, gần bệnh viện','200–400 NGHÌN','NGHỊ ĐỊNH 168/2024'),'f2':('Ô TÔ BẤM CÒI 22H – 5H','trong khu đông dân cư, gần bệnh viện','400–600 NGHÌN','NGHỊ ĐỊNH 168/2024'),'f3':('XE MÁY BẤM CÒI LIÊN TỤC','trong khu đông dân cư, gần bệnh viện','8–10 CỦ','RÚ GA LIÊN TỤC CŨNG VẬY!'),'f4':('Ô TÔ BẤM CÒI LIÊN TỤC','trừ xe ưu tiên đang làm nhiệm vụ','800 NGHÌN – 1 CỦ','ĐỪNG THỬ NHÉ!')}[n]
        panel(g,t,*a,d*.6,{'f1':'#141c5a','f2':'#0a4040','f3':'#5a0a1e','f4':'#4a2406'}[n],570);moon(g,250,1180,.68,tr,'angry' if n=='f3' else 'n',(.6,-.4),sin(t*4)*.03,ra=(230,-60+sin(t*9)*26),bl=bl,t=t)
        if n in('f1','f3'):bike(g,790,1400,.72,0,face=dict(o=0,mood='sad' if n=='f1' else 'dizzy',lk=(-.4,-.5),bl=bl))
        else:bigcar(g,770,1390,.8,'#5a8ae0' if n=='f2' else '#e8a02e',0,mood='shock')
        if n in('f3','f4'):waves(g,900 if n=='f3' else 1000,1130 if n=='f3' else 1270,t,3,'#ffd83a',-.7,.5,50,60)
    elif n=='medley':
        stage(g,t);c=int(t*3)%2;beam(g,120,200,300+200*sin(t*3),240,1400,.3,'#ff7ad0');beam(g,960,200,780-200*sin(t*3),240,1400,.3,'#7ae0ff');notes(g,540,860,t,9,640);horn_(g,540,980+abs(sin(t*9))*-30,1.2,cg,'sly',(sin(t*5)*.5,0),sin(t*9)*.09,la=(-240,-110 if c else 20),ra=(190,-20),t=t,mic=1);title(g,'LIÊN KHÚC BÍP BÍP!',t,'#ffd83a',340,104,16)
    elif n=='faint':
        stage(g,t);q=back((t-.5)/.4) if t>.5 else 0;horn_(g,540,1000+q*60,1.25,cg,'dizzy' if q else 'shock',(t*.5,0),.22*q+sin(t*30)*.02,la=(-150,170),ra=(130,150),t=t,sick=1);title(g,'10 CỦ?!',t,'#ff6a60',350,160,18)
        if t>.6:tag(g,'KHẢN CỔ LUÔN!',540,1390,'#3a6ab8',t-.6,56)
    elif n=='why':
        hood(g,t,.3);boss(g,360,1570,1.6,te,0,lh=(-130,-60),rh=(130,-120),mood='n',lk=(.6,-.6),bl=bl);moon(g,800,650,.8,0,'n',(-.5,.4),0,bl=bl,t=t);horn_(g,830,1200,.62,0,'sad',(-.5,-.6),0,t=t);title(g,'CÒI ĐỂ LÀM GÌ?',t,'#fff',330,112,16)
    elif n=='use':
        b=t>d*.55;u=t-d*.55 if b else t;road(g,T*600 if b else 600*ease(t/(d*.25)),t)
        if not b:
            title(g,'1. SẮP CÓ NGUY HIỂM',t,'#ff8a70',330,92,16);g.push(840-0*t,1300,t*4*0);ball(g,max(730,930-t*190),1250-abs(sin(t*5))*110,58,t*6);g.pop();ride(g,300,0,0,'shock',lk=(.8,.2),sweat=t,tilt=.05*(t<.5));waves(g,520,1000,t,3,'#ffd83a',-.5,.5,60,70)
        else:
            title(g,'2. BÁO HIỆU SẮP VƯỢT',u,'#7af0a0',330,92,16);bigcar(g,820-u*90,1260,.8,'#8a9ab8',T*8,mood='smile');ride(g,240+u*110,0,T*20,'smile',lk=(.8,0),y=GY+90,s=1.0);waves(g,470+u*110,1090,u,3,'#ffd83a',-.5,.5,60,70)
        moon(g,890,610,.42,tr,'n',(-.6,.4),0,arms=0,bl=bl,t=t)
    elif n=='light':
        road(g,900,t);g.ln([(900,1230),(900,520)],'#5a6070',26,5);g.box(830,420,140,380,34,'#22283a',8);[g.ell(900,490+i*118,48,48,c,5) for i,c in enumerate(('#5a1a1a','#5a4a1a','#3df07a'))];g.glow(900,726,170,'#3df07a',.7);stopline(g,800)
        bigcar(g,560,1290,.78,'#e85a5a',0,mood='shock');bigcar(g,90,1330,.86,'#5a8ae0',0,mood='angry');[bubble(g,330+i*60,900-i*150,240,120,back((t-.2-i*.35)/.25) if t>.2+i*.35 else 0,(-70,100),['#ffd83a','#ffffff','#ff9ab0'][i]) or (g.tx('BÍP!',0,24,68,'#e8263c'),g.pop()) for i in range(3)]
        moon(g,190,600,.5,tr,'angry',(.5,.5),0,arms=0,bl=bl,t=t);title(g,'ĐỪNG GIỤC NHAU!',t,'#ffd83a',330,108,16)
    elif n in('mom','shame'):
        room(g,t)
        if n=='mom':mum(g,360,1560,1.7,me,'sad' if me<.1 else 'n',(.35,.3),bl,lh=(-60,40),rh=(150,30));baby(g,770,1240,1.05,t)
        else:
            baby(g,660,1230,1.05,t);horn_(g,270,1130,.82,cg,'sad',(.5,.3),.05,la=(-90,170),ra=(90,170),bl=bl,t=t,tears=1);
    elif n=='heart':
        g.push(540,900,0,1+.12*ease(t/d));g.c.translate(-540,-900);hood(g,t,0);k=int(t/d*2.99)
        for i,(x,y,s_) in enumerate(((150,620,'AI ĐÓ VỪA TAN CA'),(560,800,'AI ĐÓ ĐANG ỐM'),(300,1010,'MỘT EM BÉ'))):
            if t>.5+i*d*.24:q=clamp((t-.5-i*d*.24)/.5);g.glow(x+190,y,230,'#ffd8a0',.35*q);bubble(g,x+230,y,470,110,back(q),(0,0),'#fff3dc');g.tx(s_,0,18,46,'#4a3a70',maxw=420);g.pop()
        g.pop();moon(g,820,480,.72,tr,'sad' if tr<.1 else 'n',(-.6,.6),0,arms=0,bl=bl,t=t);[zz(g,x,y,t*.7+x) for x,y in((90,560),(985,1120))]
    elif n=='sorry':
        hood(g,t,0);x=250+t*60;bike(g,x+290,1430,1.0,t*2,face=None);person(g,x-10,1480,1.18,te,walk=t*7,lh=(60,-10),rh=(150,-20),mood='sad' if te<.1 else 'n',lk=(.4,-.4),bl=bl);horn_(g,x+440,1000,.42,0,'sad',(-.4,.2),0,t=t,legs=0,la=(-90,170),ra=(90,170));tag(g,'NHÈ NHẸ…',540,330,'#4a5ac8',t,60)
    elif n=='quiet':
        hood(g,t,0);moon(g,540,700,1.25,tr,'smile' if tr<.1 else 'n',(0,.2),sin(t*2)*.03,la=(-240,90),ra=(150,150),bl=bl,t=t);[zz(g,x,y,t+i*.3) for i,(x,y) in enumerate(((110,900),(100,1180),(950,1180),(960,880)))];cup_(g,540,1330,1.1*back((t-d*.45)/.35),t) if t>d*.45 else None;title(g,'CẢ XÓM NGỦ NGON',t,'#cfe0ff',340,100,15)
    elif n=='cup':
        stage(g,t);r=random.Random(3);[g.push(r.random()*1080,(r.random()*1500+t*420)%1500,t*5+i) or (g.box(-14,-8,28,16,2,['#ffd83a','#ff7ad0','#7ae0ff','#7af08a'][i%4],0,soft=False),g.pop()) for i in range(36)]
        horn_(g,540,1050+abs(sin(t*8))*-34,1.2,cg,'smile' if cg<.1 else 'n',(0,-.4),sin(t*8)*.06,la=(-220,-90),ra=(200,-150),t=t);cup_(g,540+200*1.2,1050-150*1.2-30,.9,t);title(g,'QUÁN QUÂN!',t,'#ffd83a',345,130,17)
    elif n=='shh':
        stage(g,t);horn_(g,650,1040,1.2,0,'shock',(-.6,0),0,la=(-120,170),ra=(120,170),t=t);person(g,270,1560,1.6,te,lh=(-110,30),rh=(280,-250),mood='shock',lk=(.7,-.1));title(g,'SUỴT!!!',t,'#ff6a60',345,170,18)
    elif n=='noise':
        hood(g,t,clamp((t-1)/1.2)*.8);j=8*sin(t*60)*(sin(t*3)>0);cat(g,540+j,1130,1.45,meo,'shock' if meo<.1 else 'n',(sin(t*3)*.8,-.2),bl,t);title(g,'KHÒÒÒ… KHÒÒÒ…',.4+.0*t,'#ffd83a',330+j,120,17);[g.tx('KHÒ',200+i*300,560+50*sin(t*3+i),80+30*sin(t*4+i),hx('#ffffff',.8),ol=9) for i in range(3)]
    elif n=='snore':
        hood(g,t,.8,8);sn=.5+.5*sin(t*4.2);g.shadow(420,1440,430,40);g.box(60,1290,700,50,14,'#a8622e',7);[g.box(x,1330,34,120,6,'#7a4218',5) for x in(110,680)]
        g.push(420,1220,-pi/2*.96);person(g,-60,300,1.12,0,mood='n',bl=1,lh=(-40,20),rh=(60,30+sn*10));g.pop()
        if sn>.2:g.ell(300,1080-sn*30,46+sn*46,46+sn*46,'#bfe8ff',5,soft=False,al=.75)
        [waves(g,240,1130,t,3,'#ffffff',-2.6,-1.2,90,80)];horn_(g,850,1050,.82,cg,'shock' if cg<.1 else 'n',(-.6,.2),sin(t*20)*.02,la=(-150,-20),ra=(150,-20),bl=bl,t=t);title(g,'ÔNG BẦU NGÁY!',t,'#ffd83a',330,120,17)
    elif n=='cta':
        hood(g,t,0);title(g,'NỬA ĐÊM RỒI',t,'#fff',290,110,15);title(g,'ĐỪNG BẤM CÒI!',max(0,t-.5),'#ffd83a',430,126,16);moon(g,330,860,.95,tr,'smile' if tr<.1 else 'n',(.2,.1),sin(t*3)*.04,la=(-210,60),ra=(230,-20+sin(t*9)*36),bl=bl,t=t);horn_(g,790,1080,.85,0,'smile',(0,0),sin(t*4)*.05,la=(-120,60),ra=(150,-80),t=t);nohorn(g,300,1250,.6)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY BẤM CÒI ĐÊM',540,560,'#5a3ac8',t-2.0,52)
def bikeboss(g,t,s):ride(g,430,0,0,'shock',lk=(0,-.9),s=s*1.1,y=1440,sweat=t);horn_(g,850,1270,.45,0,'shock',(-.2,-.9),0,t=t)
def ball(g,x,y,r,a):g.shadow(x,1330,r,12);g.push(x,y,a);g.ell(0,0,r,r,'#ff5a5a',6);[g.poly([(0,0),(cos(k*2.1)*r*.95,sin(k*2.1)*r*.95),(cos(k*2.1+.7)*r*.95,sin(k*2.1+.7)*r*.95)],'#ffffff',0,soft=False) for k in range(3)];g.pop()
def amb(g,x,y,s,t):
    g.shadow(x,y+5,300*s,30*s);g.push(x,y,0,s);[g.glow(-60+k*0,-390,150,c,.8) for k,c in(((0,'#ff3030'),) if int(t*6)%2 else ((0,'#3a7aff'),))];g.box(-100,-384,80,44,12,'#ff3030' if int(t*6)%2 else '#3a7aff',5);g.box(-290,-340,470,290,30,'#ffffff',8);g.blob([(-280,-150),(-250,-300),(-150,-310),(-150,-150)],'#8ad0f0',5);g.c.rectangle(-286,-130,462,34);g.col('#e8263c');g.c.fill();g.box(20,-290,36,110,4,'#e8263c',0,soft=False);g.box(-17,-253,110,36,4,'#e8263c',0,soft=False);[wheel(g,q,-50,58,-t*9) for q in(-180,100)];g.pop()
def room(g,t):
    g.lin(0,0,0,1240,(0,'#2a2a5a'),(1,'#4a3a6a'));g.c.paint();g.box(620,330,340,430,16,'#8a6a9a',9);g.box(644,354,292,382,8,'#171a50',5);g.glow(790,500,150,'#fff0a0',.7);g.ell(790,500,52,52,'#ffe68a',0);g.ln([(790,354),(790,736)],'#8a6a9a',10);g.c.rectangle(0,1260,W,H);g.lin(0,1260,0,H,(0,'#5a3a5a'),(1,'#2a1a3a'));g.c.fill()
    g.glow(150,760,420,'#ffc88a',.45);g.ln([(130,1260),(130,830)],'#7a5a6a',18,4);g.poly([(50,830),(90,700),(170,700),(210,830)],'#ffd8a0',6);g.box(460,1290,640,180,24,'#9a6a4a',8);g.box(480,1240,620,90,30,'#ffffff',6)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def snore(L=1.2):t=s.T(L);return s.bp(s.R.normal(size=len(t)),90,420)*np.abs(np.sin(2*np.pi*23*t))*np.sin(np.pi*t/L)**.7*3
    def clap(L):
        x=np.zeros(int(L*s.sr));
        for i in range(int(L*70)):k=int(s.R.random()*(len(x)-900));x[k:k+800]+=s.bp(s.R.normal(size=800),900,4000)*np.exp(-np.arange(800)/120)*.5
        return x
    A('hook',.05,s.boing(),.25);A('hook',.5,s.pop(),.3);A('stage',.0,s.up(),.28);A('stage',.2,clap(1.6),.35);A('coach',.05,s.ding(1318),.2)
    b=d('sing')*.5;[A('sing',b+a,s.horn(L),.6) for a,L in((.0,.22),(.28,.22),(.56,.22),(.84,1.0))]
    A('wake',.0,s.thud(),.5);[A('wake',.1+k*.13,s.pop(),.2) for k in range(8)];A('cat',.02,s.sw(1200,300,.45,2),.18);A('cat',.45,s.thud(),.6);A('cat',.47,s.whoosh(.4,300,1800),.5)
    [A('clock',.1+k*.5,s.beep(1500,.02),.2) for k in range(4)];[A('clock',d('clock')*.5+k*.12,s.beep(1900,.07),.12) for k in range(8)]
    A('fun',0,s.motor(d('fun'),90,120),.2);[A('fun',.3+k*.8,s.horn(.14),.2) for k in range(3)];A('rule',.05,s.thud(),.45);A('rule',.6,s.buzz(),.2);A('hosp',.3,s.buzz(),.14);[A('hosp',.4+k*.45,s.sw(760 if k%2 else 960,760 if k%2 else 960,.42,.5),.06) for k in range(6)];A('ask',.05,s.sw(400,900,.2),.2)
    for n in('f1','f2','f3','f4'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('medley',.02,s.up(),.25);[A('medley',.2+k*.28,s.horn(.12),.13) for k in range(6)];A('faint',.03,s.down(),.3);A('faint',.6,s.boing(),.2);A('why',.05,s.pop(),.25);A('use',.15,s.horn(.3),.25);A('use',d('use')*.55,s.horn(.2),.22);A('use',0,s.pop(),.25);[A('light',.2+k*.35,s.horn(.18),.25) for k in range(3)]
    [A('heart',.5+k*d('heart')*.24,s.ding(880+k*110,.9),.12) for k in range(3)];A('quiet',.05,s.ding(1046,1),.15);A('quiet',d('quiet')*.45,s.up(),.2);A('cup',0,s.up(),.28);A('cup',.2,clap(2.6),.35);A('shh',.02,s.whoosh(.6,3000,9000),.5)
    A('noise',d('noise')-1.25,snore(1.2),.6);[A('snore',.1+k*1.5,snore(1.2),.38) for k in range(3)];A('snore',d('snore')-1.0,s.sw(400,900,.6,1),.08);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
