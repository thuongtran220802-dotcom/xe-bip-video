from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'ga':(6,1.1,3),'be':(1,1.0,3)}
HEAD='HÃNG BAY ANH TÈO'
FINE_TAGS=('fine','fine2','acc')
SOFT=('box','tiny','sorry','heart')
ST=Street(False,91)
RED='#e8453c'
def cap(g,x,y,s,r=0):
    """mũ cơ trưởng"""
    g.push(x,y,r,s);g.blob([(-96,10),(-120,-50),(-60,-92),(0,-104),(60,-92),(120,-50),(96,10)],'#23346a',6);g.box(-98,-10,196,38,12,'#1a2448',5);g.blob([(-92,26),(0,16),(92,26),(60,52),(0,58),(-60,52)],'#11182e',5);star(g,0,-40,24,'#ffd83a',4);g.ln([(-88,8),(88,8)],'#ffd83a',7);g.pop()
def hen(g,x,y,s,o=0,mood='n',lk=(0,0),t=0,rot=0,flap=0,bl=0):
    """con gà trống, gốc = chân"""
    f=sin(t*24)*.5*flap;g.push(x,y,rot,s)
    for sx in(-1,1):g.ln([(sx*24,-30),(sx*26,0)],'#ff9a2a',11,3);g.ln([(sx*26-16,2),(sx*26+18,2)],'#ff9a2a',9,2)
    for i,c in enumerate(('#2a7a5a','#3a5ae0','#c8382a')):g.blob([(-60,-90),(-130-i*8,-190+i*44),(-176+i*6,-150+i*44),(-120,-70+i*8)],c,5)
    g.blob([(-84,-80),(-60,-140),(10,-150),(60,-210),(96,-150),(80,-60),(10,-22),(-60,-34)],'#f0803a',6)
    g.push(-10,-94,f);g.blob([(20,-20),(-40,-34),(-86,-4),(-30,34),(18,22)],'#c8522a',5);g.pop()
    g.ell(62,-214,60,60,'#ffb04a',5);[g.ell(34+i*26,-280-(i==1)*10,19,24,'#e8263c',4) for i in range(3)]
    eye(g,40,-226,22,lk,bl,0,mood);eye(g,88,-226,22,lk,bl,0,mood)
    if mood in('angry','sad'):k=.3 if mood=='angry' else -.3;[g.ln([(64+sx*26-18,-256+sx*k*20),(64+sx*26+18,-256-sx*k*20)],'#7a2a10',8) for sx in(-1,1)]
    h=6+o*30;g.blob([(74,-206),(134,-200-h*.4),(142,-190),(78,-186)],'#ffd83a',4);g.blob([(76,-188),(130,-188+h),(74,-176+h*.4)],'#e8a91e',4);g.ell(78,-150,13,22,'#e8263c',4);g.pop()
def xe(g,x,y,s,o=0,mood='n',lk=(0,0),crew=None,tilt=0,a=0,sq=0,hat=1,bl=0,frot=0,light=0,flat=0):
    """xe máy cơ trưởng. crew = hàm vẽ người trong toạ độ xe"""
    g.push(x,y,tilt,s)
    bike(g,0,0,1,a,RED,face=dict(o=o,mood=mood,lk=lk,bl=bl,rot=frot),rider=crew,squash=sq,light=light)
    if hat:cap(g,178+sin(frot)*90,(-472)*(1-sq),1.0,frot-.06)
    if flat:g.blob([(-286,2),(-280,-24),(-196,-34),(-112,-24),(-106,2)],'#22232c',5)
    g.pop()
def one(g,dx,dy,k,who='nu',col=None,o=0,**kw):
    g.push(dx,dy,0,k);g.c.translate(120-120*0,262-262);rider(g,o,who,col=col,**kw)();g.pop()
def crew(g,t=0,te=0,nu=0,be=0,mood='n',lk=(.4,0),j=0,ck=True,hs=True,gaO=0,gm='shock',tm=None,small=True,tl=None):
    """dì Bảy, Nụ, Tí (bé), Tèo cùng ngồi trên xe"""
    def f():
        w=lambda i:sin(t*9+i*1.3)*7*j
        g.ln([(-300,-250),(-392,-262)],'#7d8797',14,4)
        if ck:hen(g,-352,-262,.62,gaO,gm,(.4,-.2),t,sin(t*10)*.08,1)
        for i,(dx,who,col,k,oo,m) in enumerate(((-246,'nu','#8a5ae0',.98,0,mood),(-142,'nu',None,.98,nu,mood),(48,'teo',None,1.0,te,tm or mood),(-32,'teo','#ffb52e',.56,be,'sad' if mood!='smile' else 'smile'))):
            if i==3 and not small:continue
            g.push(dx,w(i)+(-20 if i==3 else -6*i),w(i)*.004,1);g.c.translate(120*k,0);g.push(0,(k-1)*200,0,k);g.c.translate(0,0)
            rider(g,oo,who,col=col,mood=m,lk=tl if (i==2 and tl) else lk,rh=(150,-120) if i!=2 else (150,-140),bl=0)();g.pop();g.pop()
    return f
def runway(g,off,t):
    ST.draw(g,off,t)
def sky(g,t,a='#3fa9f0',b='#d8f3ff'):
    g.lin(0,0,0,H,(0,a),(1,b));g.c.paint();[cloud(g,(i*330-t*260*(1+i%3*.4))%1500-200,240+(i*271)%1150,1.0+.4*(i%3)) for i in range(7)]
def cabin(g,t):
    g.lin(0,0,0,H,(0,'#e8f0fa'),(1,'#a8bcd8'));g.c.paint()
    for i in range(3):g.box(90+i*330,420,240,320,100,'#ffffff',8);g.box(116+i*330,446,188,268,84,'#7ac8f8',5);cloud(g,210+i*330+sin(t+i)*30,600,.7)
    g.box(-20,190,1120,120,30,'#c8d4e8',7);[g.box(60+i*340,216,280,60,14,'#e0e8f4',4) for i in range(3)]
    g.c.rectangle(0,1300,W,H);g.col('#5a6a9a');g.c.fill();g.ln([(0,1300),(W,1300)],'#3a4670',10)
def seatbelt(g,t):
    pass
def dash_(g,x,y,s,c,flip=1):pass
def black(g,x,y,s,t):
    g.push(x,y,0,s);g.shadow(0,170,280,30);g.box(-240,-140,480,290,34,'#ff7a1a',9);g.box(-200,-104,400,120,16,'#2a2030',6);g.tx('HỘP ĐEN',0,96,72,'#fff',ol=8)
    for i in range(18):h=12+38*abs(sin(t*7+i*.9)*sin(t*3+i*.4));g.box(-182+i*20.6,-44-h,12,2*h,6,'#7dffb0',0)
    g.pop()
def kid(g,x,y,s,o=0,mood='sad',lk=(0,0),bl=0,**k):person(g,x,y,s,o,who='teo',shirt='#ffb52e',mood=mood,lk=lk,bl=bl,**k)
def draw(g,n,t,d,T,o):
    te,xo,nu,co,ga,be=o('teo'),o('xe'),o('nu'),o('co'),o('ga'),o('be');bl=1 if T%3.1<.12 else 0;Y=1330
    if n=='hook':
        sky(g,t,'#2a7ae0','#bfe8ff');title(g,'CHUYẾN BAY',t,'#fff',285,112,14);title(g,'4 NGƯỜI 1 XE MÁY',max(0,t-.45),'#ffd83a',425,106,15)
        for sx in(1,):g.push(500,1180,-.12+sin(t*3)*.03);[g.blob([(-40,-150),(-160,-330-sin(t*9)*40),(-330,-420-sin(t*9)*60),(-300,-240),(-140,-110)],'#ffffff',7)];g.pop()
        xe(g,570,1310+sin(t*3)*16,1.1,xo,'smile' if xo<.1 else 'n',(.1,0),crew(g,t,mood='shock',j=1),tilt=-.12+sin(t*3)*.03,bl=bl)
        cloud(g,200,1370,1.7);cloud(g,820,1400,1.9)
    elif n=='board':
        ST.draw(g,300,t);q=ease(t/(d*.75));xe(g,600,Y,.98,0,'shock',(-.8,-.3),lambda:one2(g,te),sq=.02,bl=bl)
        for i,(who,c,k) in enumerate((('nu',None,.86),('nu','#8a5ae0',.86),('teo','#ffb52e',.6))):
            x=-220-i*170+q*(470);person(g,x+0,Y+40+i*14,k,0,who=who,shirt=c,walk=t*11,mood='smile',lk=(.6,0),lh=(-90,40),rh=(100,10))
        hen(g,-20+q*390-300*(1-q),Y+90,.7,0,'shock',(.6,0),t,sin(t*8)*.1,1) if 0 else None
        title(g,'ĐI ĂN CƯỚI!',t,'#ffd83a',330,130,14)
    elif n=='seats':
        cabin(g,t);xe(g,540,1290,1.12,0,'sly' if xo<.1 else 'n',(-.6,-.2),crew(g,t,mood='n',j=.6),bl=bl)
        for i,(s_,a,x,y,c) in enumerate((('HẠNG NHẤT',.1,770,500,'#c8860a'),('PHỔ THÔNG',.42,400,560,'#1b6ab0'),('HÀNG KÝ GỬI',.8,215,860,'#e8263c'))):
            if t>d*a:tag(g,s_,x,y-(130 if i==1 else 0),c,t-d*a,54)
        title(g,'SƠ ĐỒ CHỖ NGỒI',t,'#fff',285,96,14)
    elif n=='hen':
        rays(g,t,'#ff9d2e','#ffc23e');hen(g,500,1370,3.0,ga,'angry' if ga<.1 else 'n',(0,0),t,sin(t*6)*.03,.6,bl);title(g,'TÔI LÀ GÀ!',t,'#fff',310,130,15)
        if t>d*.45:g.push(860,1230,.12,back((t-d*.45)/.3));g.box(-150,-90,300,180,18,'#ffffff',7);g.box(-150,-90,300,50,18,'#1b6ab0',0);g.tx('VÉ MÁY BAY',0,-54,34);g.tx('GÀ: 0 VÉ',0,40,60,'#e8263c');g.pop()
    elif n in('half','three'):
        ST.draw(g,T*560,t);g.push(540,1000,0,1.35);g.c.translate(-540 if n=='half' else -640,-960);xe(g,640 if n=='half' else 620,1290+sin(t*24)*3,1.05,0,'sad',(-.5,-.3),crew(g,t,te,nu,mood='sad' if n=='half' else 'shock',j=1.2,tm='sly' if n=='three' and te<.1 else 'n',lk=(.3,-.3)),a=T*15,sq=.04);g.pop();dash(g,t,8)
        title(g,'NỬA CÁI GHẾ!' if n=='half' else '“CÓ 3 CÂY SỐ!”',t,'#ffd83a',330,120,14)
    elif n=='tyre':
        ST.draw(g,2000,t);g.push(540,1000,0,1.3);g.c.translate(-480,-1010);xe(g,560,1300,1.05,xo,'sad' if xo<.1 else 'n',(-.9,.4),crew(g,t,mood='n',j=.5),sq=.07+.02*sin(t*6),flat=1,frot=-.05);g.pop()
        smoke(g,170,1330,t,6);tag(g,'LỐP = BÁNH TRÁNG',540,330,'#e8263c',max(0,t-d*.45),70) if t>d*.45 else title(g,'THÔNG BÁO!',t,'#fff',330,120,14)
    elif n=='fly':
        q=ease((t-.15)/.6);ST.draw(g,2000+t*600,t);g.push(300,Y+10,-.52*q+sin(t*8)*.03*q);xe(g,206,0,1.0,xo,'shock',(.4,-.8),crew(g,t,mood='shock',j=1.6,lk=(-.2,-.8)),a=T*18);g.pop();smoke(g,120,1320,t,8);title(g,'CẤT CÁNH!',t,'#ffd83a',300,140,15)
    elif n=='brake':
        g.lin(0,0,0,H,(0,'#8fdcff'),(1,'#e8f8ff'));g.c.paint();title(g,'CÀNG NẶNG, CÀNG LÂU DỪNG',t,'#fff',300,72,13)
        for i,(y,k,lab,c) in enumerate(((760,.42,'CHỞ ĐÚNG','#1b9a5a'),(1290,.86,'CHỞ QUÁ TẢI','#e8263c'))):
            g.c.rectangle(0,y,W,120);g.col('#5a6070');g.c.fill();q=ease((t-.3)/(1.0 if i==0 else 2.0));x=130+q*(k*W-250);g.ln([(130,y+62),(max(131,x),y+62)],c,20)
            if i==0:ride(g,x+10,0,T*9*(q<1),'smile',lk=(.5,0),s=.62,y=y+30)
            else:xe(g,x+20,y+30,.62,0,'shock',(.7,0),crew(g,t,mood='shock',j=1),a=T*9*(q<1),hat=1)
            tag(g,lab,800 if i==0 else 270,y-(120 if i==0 else 420),c,t,46)
    elif n=='tower':
        g.lin(0,0,0,H,(0,'#1b2a6a'),(1,'#e87a5a'));g.c.paint();r=random.Random(5);[g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.7) for i in range(40)]
        g.poly([(210,1920),(290,1130),(590,1130),(670,1920)],'#c8d0dc',9);g.poly([(110,900),(770,900),(680,1150),(200,1150)],'#2a3a6a',9);lamp(g,440,650,.98,'d',co,mood='angry',lk=(.7,.3),la=(-190,250),ra=(236,60+sin(t*9)*24),pole=10,t=t);g.poly([(130,930),(750,930),(672,1130),(210,1130)],hx('#a8e0ff',.35),5,soft=False)
        # tai nghe
        g.c.new_path();g.c.arc(440,630,150,pi*1.05,pi*1.95);g.col('#22232c');g.c.set_line_width(22);g.c.stroke();[g.box(440+sx*146-22,600,44,84,18,'#e8453c',5) for sx in(-1,1)];g.ln([(306,670),(330,740),(392,742)],'#22232c',9)
        tag(g,'ĐÀI KIỂM SOÁT',440,1050,'#1b3a8a',t,54);k=.35+.65*(sin(t*10)>0);g.glow(900,420,200,'#ff3a3a',k);title(g,'HẠ CÁNH NGAY!',max(0,t-d*.5),'#ffd83a',300,124,15) if t>d*.5 else None
        g.push(905,820+sin(t*3)*20);xe(g,0,0,.42,0,'shock',(-.8,0),crew(g,t,mood='shock',j=1),tilt=-.1);g.pop()
    elif n in('ask','when'):
        ST.draw(g,2000,t);lamp(g,880,590,.7,'d',0,mood='angry' if n=='ask' else 'n',lk=(-.9,.6),pole=440,t=t);g.push(540,1000,0,1.12);g.c.translate(-530,-960);xe(g,390,1290,.92,0,'sad',(.6,-.7),crew(g,t,te,mood='sad' if n=='ask' else 'n',j=.4,lk=(.6,-.6),tl=(.7,-.6)),sq=.05);g.pop()
        title(g,'THÊM CÓ MẤY NGƯỜI…' if n=='ask' else 'KHI NÀO ĐƯỢC CHỞ 2?',t,'#fff',310,86,13)
    elif n in('fine','fine2','acc'):
        rays(g,t,*{'fine':('#d8561a','#ee7032'),'fine2':('#c0203a','#dc3a50'),'acc':('#5a1a6a','#7a2a8a')}[n])
        a={'fine':('XE MÁY CHỞ 2 NGƯỜI','ngồi sau (tính cả người lái là 3)','400–600K','NGHỊ ĐỊNH 168/2024'),'fine2':('XE MÁY CHỞ TỪ 3 NGƯỜI','ngồi sau trở lên','600–800K','TRỪ 2 ĐIỂM BẰNG LÁI'),'acc':('CHỞ QUÁ SỐ NGƯỜI','mà gây tai nạn giao thông','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.62,{'fine':'#b8321a','fine2':'#7a0a24','acc':'#3a0a4a'}[n],540)
        lamp(g,190,1080,.5,'d',co,mood='angry',lk=(.8,-.2),ra=(230,120+sin(t*9)*24),pole=600,t=t)
        g.push(690,1390);xe(g,0,0,.74,0,'shock' if n!='acc' else 'sad',(-.6,-.5),crew(g,t,mood='shock' if n!='acc' else 'sad',j=.5,small=n!='fine',lk=(-.3,-.7)) if n!='fine' else crew2(g,t),sq=.04);g.pop()
    elif n=='law':
        rays(g,t,'#1b8a5a','#2aa870');title(g,'ĐƯỢC CHỞ 2 NGƯỜI, NẾU:',t,'#fff',285,76,13)
        for i,(s_,a) in enumerate((('Người bệnh đi cấp cứu',.12),('Trẻ em dưới 12 tuổi',.36),('Người già yếu',.62),('Người khuyết tật',.78),('Áp giải người vi phạm',.9))):
            if t>d*a:
                k=back((t-d*a)/.28);g.push(540,410+i*134,0,k);g.box(-440,-58,880,116,30,'#ffffff',6,soft=False);g.ell(-374,0,38,38,'#1fb457',5);g.ln([(-392,0),(-378,16),(-354,-16)],'#fff',11);g.tx(s_,-310,20,58,'#2a2040',al='l',maxw=720);g.pop()
        lamp(g,180,1170,.42,'x',co,mood='smile' if co<.1 else 'n',lk=(.6,-.6),ra=(230,60+sin(t*7)*20),pole=600,t=t);person(g,820,1440,.66,0,mood='smile',lk=(-.3,-.9),bl=bl)
    elif n=='max':
        rays(g,t,'#1b5a9a','#2a74ba');title(g,'TỐI ĐA 2 NGƯỜI!',t,'#ffd83a',310,120,15);xe(g,620,1330,.98,0,'smile',(-.4,-.2),crew3(g,t),bl=bl);lamp(g,180,820,.6,'x',co,mood='n',lk=(.7,.3),ra=(230,20+sin(t*8)*20),pole=700,t=t)
        for i in range(2):
            if t>d*(.3+i*.2):g.push(520+i*190,540,0,back((t-d*(.3+i*.2))/.3));g.ell(0,0,74,74,'#1fb457',7);g.tx(str(i+1),0,34,96,'#fff',F3);g.pop()
    elif n=='hen2':
        ST.draw(g,900,t);hen(g,500,1370,2.7,ga,'n',(.4,-.3),t,sin(t*4)*.04,.3,bl);[g.tx('?',200+i*330,440-20*sin(t*5+i),130,'#ffd83a',F1,12) for i in range(3)]
    elif n=='scare':
        ST.draw(g,900,t);lamp(g,250,720,.92,'d',co,mood='n' if t<d*.4 else 'sad',lk=(.8,.4),ra=(230,160),pole=500,t=t);j=sin(t*50)*5*(t>d*.35);hen(g,770+j,1390,1.75,0,'shock' if t>d*.35 else 'n',(-.6,-.3),t,j*.01,1 if t>d*.35 else 0)
        [g.ell(690+i*80,900+((t*1.6+i*.3)%1)*160,11,18,'#6fc8ff',3) for i in range(4)] if t>d*.35 else None
        for i in range(5):q=(t*.7+i/5)%1;g.push(760+sin(i*3+t*2)*200,960+q*420,q*7+i);g.blob([(-26,0),(0,-10),(26,0),(0,10)],'#ffb04a',4);g.pop()
        title(g,'GÀ CŨNG BIẾT SỢ',t,'#fff',310,104,14)
    elif n=='box':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#4a3a7a'));g.c.paint();g.glow(540,800,600,'#ffb06a',.35);black(g,540,800,1.5*back(t/.4),t);xe(g,560,1390,.55,xo,'sad' if xo<.1 else 'n',(-.3,-.8),None)
    elif n=='tiny':
        g.lin(0,0,0,H,(0,'#2a2a5a'),(1,'#7a5a8a'));g.c.paint()
        # hai bên là lưng áo người lớn, bé Tí bị kẹp ở giữa
        g.glow(540,860,520,'#ffe0a8',.45);sw_=sin(t*3)*8
        kid(g,540+sw_,1660,1.75,be,'sad',(sin(t*1.3)*.4,-.5),bl,lh=(-46,-40),rh=(46,-40))
        g.blob([(-80,520),(150,560),(270+sw_,760),(280+sw_,1300),(200,1920),(-80,1920)],'#ff7fae',9);[g.ell(60+(i%2)*110,720+i*170,26,26,'#ffffff',0,soft=False) for i in range(6)]
        g.blob([(1160,520),(930,560),(812+sw_,760),(800+sw_,1300),(880,1920),(1160,1920)],'#2f9be8',9)
        if t>d*.28:tag(g,'KHÔNG CÓ CHỖ BÁM',540,360,'#8a3a6a',t-d*.28,56)
    elif n=='sorry':
        g.lin(0,0,0,H,(0,'#ffd0a8'),(1,'#fff0d0'));g.c.paint();g.glow(540,800,700,'#ffffff',.7);g.c.rectangle(0,1350,W,H);g.col('#c8b8a8');g.c.fill()
        person(g,360,1540,1.5,te,mood='sad',lk=(.6,.4),lean=.1,lh=(-60,20),rh=(130,20),bl=bl);kid(g,760,1530,.98,0,'n',(-.6,-.5),bl,rh=(60,20),lh=(-60,20))
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#8a4a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*800,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(44)]
        for sx in(-1,1):wheel(g,540+sx*190,1290,88,t*2)
        g.ln([(350,1290),(730,1290)],'#8d96a5',22,5);g.box(300,1130,480,46,20,'#3a2c38',6);b=1+.07*max(0,sin(t*6.5))**3
        for i,(x,w,k,sh) in enumerate(((350,'nu',.62,None),(480,'nu',.62,'#8a5ae0'),(600,'teo',.46,'#ffb52e'),(725,'teo',.62,None))):
            if t>d*(.05+i*.12):q=back((t-d*(.05+i*.12))/.35);heart(g,x,650-(i%2)*30,1.7*b*q,'#ff3b55',4);g.ln([(x,740-(i%2)*30),(x,1130-k*340)],hx('#ffb0c0',.5),5);person(g,x,1132,k*q+.001,0,who=w,shirt=sh,mood='smile',helmet=True)
        title(g,'4 MẠNG NGƯỜI',max(0,t-.2),'#fff',330,110,14);title(g,'TRÊN 2 BÁNH XE',max(0,t-d*.5),'#ffd83a',455,84,13) if t>d*.5 else None
    elif n=='cancel':
        ST.draw(g,1200,t);title(g,'HỦY CHUYẾN BAY!',t,'#ffd83a',310,112,14);person(g,250,1400,1.05,te,mood='smile' if te<.1 else 'n',lh=(-80,20),rh=(100,-160),lk=(.6,0),bl=bl);g.box(250+105-26,1400-157-168-60,52,96,12,'#22283a',5)
        q=ease((t-d*.35)/(d*.35))
        for i,(c,w,sh) in enumerate((('#36b86a','nu',None),('#ffb52e','nu','#8a5ae0'))):
            x=1500-q*(860-i*0)+i*10;g.push(x+i*60,1240+i*200);g.c.scale(-1,1);bike(g,0,0,.72,T*12*(q<1),c,rider=rider(g,0,'teo',col=dk(c,.25),mood='smile'));g.pop()
        if q>.95:tag(g,'2 XE NỮA TỚI RỒI',620,480,'#1b8a5a',t-d*.68 if t>d*.68 else .01,56)
    elif n=='land':
        ST.draw(g,1200+t*300,t);q=ease(t/.6);sq=.09*(1-back(clamp((t-.7)/.5)));xe(g,560,1330-(1-q)*260,1.15,xo,'smile' if xo<.1 else 'n',(0,0),lambda:rider(g,0,'teo',mood='smile',rh=(222,-150))(),sq=max(-.05,sq),a=T*12,tilt=-.08*(1-q),bl=bl);title(g,'HẠ CÁNH AN TOÀN!',t,'#fff',310,104,14)
        if t>.8:[star(g,250+i*150,560-(i%2)*70,30*back((t-.8-i*.1)/.3)+.1,rot=t) for i in range(5)]
    elif n in('empty','card'):
        g.lin(0,0,0,H,(0,'#8fd3f5'),(1,'#fff0d8'));g.c.paint();g.c.rectangle(0,1240,W,H);g.col('#c8a888');g.c.fill()
        if n=='empty':
            g.poly([(60,560),(540,380),(1020,560),(1020,640),(60,640)],'#ff8fb8',8);[g.ln([(x,630),(x,1260)],'#c8506a',24,5) for x in(100,980)];g.box(270,520,540,110,20,'#ffffff',7);g.tx('NHÀ TRAI NHÀ GÁI',540,592,50,'#e8263c',maxw=500)
            q=(t*.4)%1;g.push(1100-q*1300,1210,t*5);[g.ln([(cos(a)*54,sin(a)*54),(-cos(a)*54,-sin(a)*54)],'#a8804a',7) for a in np.arange(0,3.1,.45)];g.pop()
            person(g,290,1460,.95,nu,who='nu',mood='n' if nu else 'shock',lk=(sin(t*2.5)*.8,-.2),bl=bl);person(g,560,1470,.95,0,who='nu',shirt='#8a5ae0',mood='shock',lk=(-sin(t*2)*.8,-.2));kid(g,790,1470,.68,0,'n',(sin(t*3)*.8,0));title(g,'VẮNG TANH?!',t,'#fff',310,124,15)
        else:
            person(g,540,1800,1.9,te,mood='shock',lk=(.3,.2),lh=(-110,10),rh=(128,-70),sweat=t,helmet=True);k=back(t/.3);g.push(800,860,.1+sin(t*4)*.02,k*1.0);g.box(-210,-190,420,380,24,'#fff0f4',9);g.tx('THIỆP CƯỚI',0,-110,54,'#e8263c');heart(g,0,-30,1.0);g.tx('CHỦ NHẬT',0,70,62,'#5a2030');g.tx('TUẦN SAU!',0,146,66,'#e8263c');g.pop();title(g,'CHẾT RỒI!',t,'#ffd83a',310,140,15)
    elif n=='alive':
        rays(g,t,'#ff9d2e','#ffc23e');j=abs(sin(t*8))*90;hen(g,500,1370-j,2.7,ga,'smile' if ga<.1 else 'n',(0,0),t,sin(t*8)*.08,1);title(g,'SỐNG RỒI!!!',t,'#fff',310,140,15);r=random.Random(3)
        for i in range(40):q=(t*.5+r.random())%1;g.push(r.random()*W,-40+q*1400,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
    elif n=='cta':
        rays(g,t,'#1b5ad0','#3a7ae8');title(g,'ĐÔNG NGƯỜI?',t,'#fff',285,118,14);title(g,'GỌI THÊM XE!',max(0,t-.6),'#ffd83a',430,132,15);xe(g,400,1330,1.05,xo,'smile' if xo<.1 else 'n',(0,0),lambda:rider(g,0,'teo',mood='smile',rh=(222,-150))(),bl=bl);hen(g,880,1340,1.1,0,'smile',(0,0),t,sin(t*6)*.05,.5)
        if t>2.2:tag(g,'GỬI NGƯỜI HAY CHỞ CẢ HỌ',540,570,'#e0522a',t-2.2,52)
def one2(g,te):rider(g,te,'teo',mood='smile' if te<.1 else 'n',lk=(-.7,0),rh=(222,-150))()
def _p(g,dx,dy,k,**kw):g.push(dx+120*k,dy+(k-1)*200,0,k);rider(g,0,kw.pop('who','nu'),**kw)();g.pop()
def crew2(g,t):
    def f():_p(g,-206,0,.98,col='#8a5ae0',mood='shock',lk=(-.3,-.7),rh=(150,-120));_p(g,-86,-8,.98,mood='shock',lk=(-.3,-.7),rh=(150,-120));_p(g,40,-10,1,who='teo',mood='shock',lk=(-.3,-.7),rh=(150,-140))
    return f
def crew3(g,t):
    def f():_p(g,-190,0,.98,mood='smile',rh=(150,-120));_p(g,46,-10,1,who='teo',mood='smile',rh=(150,-140));_p(g,-46,-20,.56,who='teo',col='#ffb52e',mood='smile',rh=(150,-120))
    return f
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    chime=lambda:np.concatenate([s.ding(1046,.45),s.ding(784,.7)])
    A('hook',.02,chime(),.25);A('hook',.4,s.whoosh(1.4,150,1000),.3);A('board',0,s.motor(d('board'),60,70),.2);[A('board',.3+k*.35,s.boing(),.13) for k in range(4)];[A('seats',d('seats')*a,s.pop(),.3) for a in(.1,.42,.8)];A('hen',.05,s.boing(),.25);A('hen',d('hen')*.45,s.pop(),.3)
    for n in('half','three'):A(n,0,s.motor(d(n),70,85),.22)
    A('tyre',.05,chime(),.2);A('tyre',d('tyre')*.45,s.bp(s.R.normal(size=int(1.2*s.sr)),2500,6000)*np.exp(-s.T(1.2)*2),.3);A('fly',0,s.motor(d('fly'),90,220),.28);A('fly',.15,s.sw(300,1200,.6,2),.2);A('brake',.3,s.bp(s.R.normal(size=int(.7*s.sr)),1800,3200)*np.exp(-s.T(.7)*3),.2);A('brake',2.0,s.thud(),.35)
    [A('tower',.05+k*.25,s.beep(1000,.1),.16) for k in range(3)];A('tower',d('tower')*.5,s.buzz(.35,130),.2);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('fine','fine2','acc'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.12) for k in range(5)];A(n,d(n)*.62,s.buzz(.35,115) if n!='fine' else s.pop(),.2)
    A('when',.05,s.sw(400,900,.2),.2);[A('law',d('law')*a,s.ding(1046+130*i),.2) for i,a in enumerate((.12,.36,.62,.78,.9))];[A('max',d('max')*(.3+.2*i),s.pop(),.3) for i in range(2)];A('hen2',.05,s.pop(),.25);A('scare',d('scare')*.35,s.boing(),.3);A('box',.05,s.beep(700,.12),.2);A('box',.3,s.beep(700,.12),.2)
    [A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)];A('cancel',.05,s.up(),.2);A('cancel',d('cancel')*.4,s.motor(d('cancel')*.35,120,80),.2);A('land',.5,s.thud(),.35);A('land',.75,s.boing(),.3);A('land',1.0,s.up(),.2);A('empty',.1,s.whoosh(1.8,200,900),.35);A('card',.03,s.down(),.3);A('alive',.03,s.up(),.3);[A('alive',.3+k*.39,s.boing(),.12) for k in range(4)];A('cta',.02,chime(),.2);A('cta',2.2,s.pop(),.3)
