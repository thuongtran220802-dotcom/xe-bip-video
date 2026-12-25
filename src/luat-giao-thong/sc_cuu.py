from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'ga':(6,1.12,1),'cu':(7,1.05,0),'ba':(9,1.05,-1.5)}
HEAD='TRÒ CHƠI MỞ ĐƯỜNG'
FINE_TAGS=('fine','pts','acc','car')
SOFT=('call','wait','heart')
ST=Street(False,41)
def beacon(g,x,y,s,t):
    for sx,c,p in((-1,'#ff2a3a',0),(1,'#2a7aff',pi)):
        a=.5+.5*sin(t*12+p);g.box(x+sx*44*s-40*s,y-26*s,80*s,52*s,16*s,mix(dk(c,.5),c,a),5);g.glow(x+sx*44*s,y,190*s,c,.7*a)
def ambf(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,t=0,la=None,ra=None,bl=0):
    """xe cứu thương nhìn thẳng, biết nói. gốc giữa mặt, rộng ~460 cao ~560"""
    g.push(x,y,rot,s);g.shadow(0,290,280,34)
    for sx in(-1,1):g.box(sx*160-46,200,92,92,18,'#22232c',5)
    if la:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*210,60),p,sx*-20,'#c8d0dc',24);g.ell(p[0],p[1],32,32,'#ffffff',5)
    beacon(g,0,-292,1,t);g.box(-216,-270,432,510,64,'#ffffff',8);g.box(-212,96,424,46,0,'#e8263c',0);g.box(-176,-226,352,176,34,'#bfe8fa',6)
    for sx in(-1,1):eye(g,sx*76,-136,56,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#1b4a8a');g.ell(sx*160,40,36,36,'#fff3b0',5);g.box(sx*250-22,-150,44,84,12,'#33343f',4)
    k={'angry':.34,'sad':-.36}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*76-38,-214+sx*k*36),(sx*76+38,-214-sx*k*36)],'#8a1a2a',15)
    g.box(-104,-262,208,40,10,'#e8263c',3);g.tx('CẤP CỨU',0,-231,30);mouth(g,0,36,96,o,mood);g.box(-196,176,392,44,18,'#aab4c4',5);g.pop()
def ambs(g,x,y,s,a=0,t=0,mood='n',lk=(.5,0),o=0):
    """xe cứu thương nhìn ngang, chạy sang phải. gốc mặt đất"""
    g.shadow(x,y+4,380*s,36*s);g.push(x,y+sin(t*28)*2*(a!=0),0,s);beacon(g,60,-452,.8,t);g.blob([(-350,-60),(-352,-410),(-320,-430),(150,-430),(210,-400),(290,-260),(352,-220),(362,-60)],'#ffffff',8) if 0 else g.poly([(-350,-60),(-350,-430),(160,-430),(280,-262),(362,-226),(366,-60)],'#ffffff',8)
    g.c.rectangle(-346,-190,708,34);g.col('#e8263c');g.c.fill();g.poly([(120,-394),(152,-394),(246,-262),(120,-262)],'#bfe8fa',6);eye(g,168,-306,34,lk,0,0,mood,'#1b4a8a');g.box(-310,-390,250,150,14,'#bfe8fa',5)
    heart(g,30,-306,1.0);g.ln([(-10,-306),(12,-306),(24,-330),(38,-280),(50,-306),(72,-306)],'#fff',6);g.tx('CẤP CỨU',5,-92,50,'#e8263c');mouth(g,310,-120,44,o,mood);g.ell(352,-180,14,22,'#fff3b0',4)
    for q in(-210,220):wheel(g,q,-54,62,a)
    g.pop()
def hud(g,t,lives,lv,hit=0):
    g.box(620,96,420,62,31,'#140a28',4,soft=False)
    for i in range(3):heart(g,668+i*62,132,.62 if i<lives else .5,'#ff3b55' if i<lives else '#5a5068',3)
    g.tx(lv,1015,140,34,'#7dffb0',al='r')
def grid(g,t,a='#1a0a4a',b='#c0308a',c='#5af0ff'):
    g.lin(0,0,0,1100,(0,a),(1,b));g.c.paint();r=random.Random(6);[g.ell(r.random()*W,r.random()*900,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*3+i)) for i in range(50)]
    g.lin(0,1100,0,H,(0,'#2a0a5a'),(1,'#0a0428'));g.c.rectangle(0,1100,W,H);g.c.fill()
    for i in range(-8,9):g.ln([(540+i*60,1100),(540+i*330,1920)],c,3)
    for i in range(9):q=((i+t*1.2)%9)/9;y=1100+820*q*q;g.ln([(0,y),(W,y)],c,3)
def pix(g,x,y,w,h,c,bc='#ffffff'):
    g.c.rectangle(x-w/2-12,y-h/2,w+24,h);g.c.rectangle(x-w/2,y-h/2-12,w,h+24);g.col(bc);g.c.fill();g.c.rectangle(x-w/2,y-h/2,w,h);g.col(c);g.c.fill()
def top(g,x,y,kind,c,s=1,rot=0,t=0):
    """xe nhìn từ trên, đầu hướng lên"""
    g.push(x,y,rot,s);g.shadow(8,12,70,120,.35)
    if kind=='moto':g.box(-12,-90,24,50,12,'#22232c',3);g.box(-12,44,24,50,12,'#22232c',3);g.box(-26,-58,52,122,24,c,5);g.ln([(-46,-50),(46,-50)],'#33343f',11);g.ell(0,-2,42,32,'#2f9be8',4);g.ell(0,-8,28,29,'#ffcf2e',5)
    elif kind=='car':g.box(-62,-120,124,240,34,c,6);g.box(-46,-70,92,50,14,'#bfe8fa',4);g.box(-46,62,92,32,12,'#bfe8fa',4)
    else:
        g.box(-72,-160,144,320,24,'#ffffff',7);g.box(-56,-128,112,54,12,'#bfe8fa',4);g.box(-72,30,144,28,0,'#e8263c',0);heart(g,0,110,.9);a=.5+.5*sin(t*12);g.box(-50,-52,46,32,8,mix('#501020','#ff2a3a',a),3);g.box(4,-52,46,32,8,mix('#2a7aff','#102050',a),3);g.glow(-28,-36,150,'#ff2a3a',.7*a);g.glow(28,-36,150,'#2a7aff',.7*(1-a))
    g.pop()
def roadtop(g,off):
    g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#3f9850'));g.c.paint();g.c.rectangle(130,0,820,H);g.col('#565b6c');g.c.fill()
    for x in(146,922):g.c.rectangle(x,0,12,H);g.col('#fff');g.c.fill()
    for y in range(-200,H+200,220):
        for x in(400,670):g.c.rectangle(x,y+off%220,12,110);g.col('#ffe9a0',.8);g.c.fill()
    for i in range(6):
        for x in(60,1020):y=(i*380+off)%2280-180;g.ell(x,y,66,62,'#3a9a4a',5);g.ell(x-14,y-14,36,32,'#5abc62',0)
def pho(g,x,y,s,t):
    g.push(x,y,0,s);g.blob([(-150,0),(150,0),(110,90),(50,120),(-50,120),(-110,90)],'#ffffff',7);g.ell(0,0,150,40,'#ffffff',6);g.ell(0,2,128,30,'#d89a4a',3);[g.ln([(-90+i*36,0),(-76+i*36,14),(-60+i*36,0)],'#fff4d8',9) for i in range(5)];[g.ell(-50+i*50,-6,24,9,'#a8483a',3) for i in range(3)];[g.ell(-70+i*28,8-(i%2)*14,7,5,'#3aa84a',0) for i in range(6)]
    for i in range(3):
        q=(t*.5+i/3)%1;g.ln([(-50+i*50,-40-q*90),(-34+i*50,-66-q*90),(-50+i*50,-96-q*90)],hx('#ffffff',.7*(1-q)),12)
    g.pop()
def dad(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,rot=0):
    g.push(x,y,rot,s);head(g,0,0,1,o,mood=mood,lk=lk,bl=bl,helmet=False,blush=.1);g.blob([(-102,-10),(-96,-80),(-40,-124),(34,-126),(92,-84),(104,-10),(80,-54),(30,-70),(-10,-58),(-50,-70),(-82,-46)],'#e8e8f0',5);g.blob([(-44,34),(6,24),(56,34),(38,50),(6,42),(-26,50)],'#e8e8f0',4);g.pop()
def draw(g,n,t,d,T,o):
    te,ga,cu,nu,ba=o('teo'),o('ga'),o('cu'),o('nu'),o('ba');bl=1 if T%3.1<.12 else 0
    if n=='hook':
        grid(g,t);title(g,'TRÒ CHƠI KHÓ NHẤT',t,'#fff',275,96,14);title(g,'THẾ GIỚI!',max(0,t-.45),'#ffd83a',420,140,15);ambf(g,560,900,1.2,0,'n',(sin(t*3)*.5,0),sin(t*6)*.03,t,la=(-300,-40+sin(t*9)*40),ra=(300,-40-sin(t*9)*40),bl=bl)
        if int(t*3)%2==0:pix(g,540,1330,560,90,'#e8263c');g.tx('BẤM ĐỂ CHƠI',540,1356,68)
    elif n=='select':
        grid(g,t,'#0a2a5a','#2a8ab0');title(g,'CHỌN NHÂN VẬT',t,'#7dffb0',290,92,13);pix(g,290,800,420,760,'#2a5ab0','#ffd83a');g.c.save();g.c.rectangle(80,420,420,760);g.c.clip();person(g,290,1170,1.5,0,mood='sly',lk=(sin(t*2)*.5,0),lh=(-90,50),rh=(100,-70+sin(t*8)*10),bl=bl);g.c.restore();g.tx('TÈO',290,1262,78,'#ffd83a',ol=9)
        for i,(a,b,q,c) in enumerate((('KỸ NĂNG','Bấm còi',.42,'#ffd83a'),('ĐIỂM YẾU','Không nghe ai',.66,'#ff7a8a'))):
            if t>d*q:g.push(790,600+i*290,0,back((t-d*q)/.3));pix(g,0,0,460,200,'#140a3a');g.tx(a,0,-30,46,c);g.tx(b,0,50,64,'#fff',maxw=440);g.pop()
    elif n=='easy':
        grid(g,t,'#5a1a8a','#ff7a5a');person(g,540,1680,2.1,te,mood='sly' if te<.1 else 'n',lk=(sin(t*2)*.4,0),lh=(-120,-60),rh=(130,-150+sin(t*12)*14),rot=sin(t*4)*.05,bl=bl);title(g,'DỄ ỢT!',t,'#fff',330,150,15)
    elif n=='amb':
        rays(g,t,'#1b4a9a','#2a62ba');ambf(g,540,850,1.55,cu,'n' if t<d*.6 else 'sad',(0,0),sin(t*9)*.025,t,la=(-300,40),ra=(300,40));title(g,'Ò Í E! Ò Í E!' if t<d*.35 else 'XIN NHƯỜNG ĐƯỜNG!',t if t<d*.35 else t-d*.35,'#ffd83a',310,110 if t<d*.35 else 92,14)
        for sx in(-1,1):
            for i in range(3):q=(t*1.5+i/3)%1;g.c.new_path();g.c.arc(540,400,130+q*300,(0 if sx>0 else pi)-.4,(0 if sx>0 else pi)+.4);g.col('#ffffff',.8*(1-q));g.c.set_line_width(14);g.c.stroke()
    elif n in('lv1','pho','cold'):
        if n=='lv1':
            ST.draw(g,T*650,t);hud(g,t,3,'MÀN 1');ambs(g,250+ease(t/d)*40,GY,.86,T*18,t,'n',(.8,0));ride(g,860,0,T*18,'smile',lk=(0,0),s=.82,y=GY+sin(t*25)*3);dash(g,t,8);title(g,'MÀN 1',t,'#fff',330,150,15);tag(g,'CÓ XE CỨU THƯƠNG PHÍA SAU',540,460,'#e8263c',max(0,t-.5),52)
        elif n=='pho':
            ST.draw(g,T*650,t);hud(g,t,3,'MÀN 1');ride(g,460,te,T*18,'angry' if te>.1 else 'n',lk=(.4,-.4),s=1.2,y=GY+sin(t*25)*3,bl=bl);k=back((t-.5)/.35) if t>.5 else 0;bubble(g,790,500,440,320,max(k,.001),(-130,250));pho(g,0,10,.95,t);g.pop();[g.glow(-20,900,260,c,.5+.5*sin(t*12+p)) for c,p in(('#ff2a3a',0),('#2a7aff',pi))]
        else:
            rays(g,t,'#1b4a9a','#2a62ba');hud(g,t,3,'MÀN 1');ambf(g,540,920,1.35,cu,'sad',(0,.1),0,t,la=(-280,-60),ra=(280,-60));pho(g,190,560,.8,t);tag(g,'HÂM LẠI ĐƯỢC',250,330,'#1b9a5a',t,48)
            if t>d*.5:heart(g,860,560,2.0+.2*sin(t*9));g.ln([(760,560),(820,560),(846,490),(880,630),(904,560),(965,560)],'#fff',13);tag(g,'KHÔNG CHỜ ĐƯỢC',800,330,'#e8263c',t-d*.5,48)
    elif n=='lose':
        g.col('#3a0a1a' if int(t*8)%2 else '#5a1028');g.c.paint();g.glow(540,860,700,'#ff2a4a',.6);title(g,'SAI RỒI!',t,'#ffd83a',340,160,16);q=clamp((t-.7)/.4)
        for i in range(3):
            x=240+i*300
            if i==2 and q>0:
                for sx in(-1,1):g.push(x+sx*q*70,820+q*q*70,sx*q*.35);g.c.rectangle(-300 if sx<0 else 0,-300,300,600);g.c.clip();heart(g,0,0,2.7,'#8a7a8a');g.pop()
            else:heart(g,x,820,2.7+.12*sin(t*8+i))
        g.tx('−1 MẠNG',540,1085,120,'#ff5a6a',F1,12);person(g,540,1500,.72,0,mood='shock',lk=(.4,-1),lh=(-125,-150),rh=(125,-150),sweat=t)
    elif n in('lv2','follow','notyou'):
        off=T*700;roadtop(g,off);sp=ease(t/(d*.7)) if n=='lv2' else 1
        for i,(x0,x1,y,c,k) in enumerate(((290,215,330,'#5a8ae0','car'),(800,868,470,'#ffb52e','car'),(500,235,680,'#4ad07a','moto'),(600,850,800,'#c07aff','moto'),(330,212,1010,'#ef8a6a','car'),(780,872,1140,'#4ac0c8','car'))):top(g,x0+(x1-x0)*sp,y+((off*.0) if n=='lv2' else (t*260)%1),k,c,.98 if k=='car' else 1.1,(x1-x0)/abs(x1-x0)*.25*sin(sp*pi))
        if n=='lv2':
            top(g,540,1290-t/d*160,'amb','#fff',1.15,0,t);title(g,'MÀN 2',t,'#fff',300,150,15);hud(g,t,2,'MÀN 2')
            for sx in(-1,1):b=20*sin(t*8);g.push(540+sx*(120+b),620,0 if sx>0 else pi,1);g.poly([(0,-20),(60,-20),(60,-52),(120,0),(60,52),(60,20),(0,20)],'#7dffb0',6);g.pop()
        else:
            ay=560 if n=='follow' else 640;top(g,540,ay,'amb','#fff',1.25,0,t)
            q=ease(t/(d*.6)) if n=='follow' else 1;top(g,540+(1-q)*320,ay+330+(1-q)*160+sin(t*7)*8,'moto','#e8453c',1.35,-(1-q)*.5);hud(g,t,2,'MÀN 2')
            if n=='follow':person(g,540,1660,1.1,te,mood='sly',lk=(0,-.7),lh=(-120,-40),rh=(120,-40),bl=bl);title(g,'BÁM ĐUÔI!',max(0,t-d*.5),'#ffd83a',330,130,15) if t>d*.5 else None
            else:
                ambf(g,540,1130,.95,cu,'angry',(0,-.2),sin(t*8)*.03,t,la=(-300,-60+sin(t*12)*20),ra=(300,-60-sin(t*12)*20));title(g,'KHÔNG PHẢI ĐƯỜNG CỦA ANH!',t,'#ffd83a',330,72,13)
    elif n=='kiss':
        st=d*.5;hit=t>st;u=max(0,t-st);ST.draw(g,3000+min(t,st)*700,t);hud(g,t,2 if not hit else 1,'MÀN 2');j=sin(t*60)*10*(hit and u<.35);ambs(g,800+j,GY,.95,T*18 if not hit else 0,t,'shock' if hit else 'n',(-.8,.2));x=140+ease(t/st)*84;g.push(j,0);ride(g,x,0,T*18 if not hit else 0,'n' if not hit else 'dizzy',lk=(.8,0),s=.84,tilt=.0 if not hit else .1*math.exp(-2*u));g.pop()
        if hit:
            title(g,'CHỤT!',u,'#ffd83a',340,170,16);[star(g,440+cos(t*5+i*1.57)*130,700+sin(t*5+i*1.57)*46,28) for i in range(4)];heart(g,470,560-u*60,1.4)
        else:tag(g,'PHANH GẤP!',800,560,'#e8263c',max(0,t-st*.55),60) if t>st*.55 else None
    elif n=='over':
        g.col('#0a0418');g.c.paint();r=random.Random(int(t*14));[(g.c.rectangle(0,r.random()*H,W,4),g.col('#ff3b55',.25),g.c.fill()) for _ in range(12)];k=back(t/.35);g.push(540,560,sin(t*30)*.01*(t<.6),k);g.tx('HẾT MẠNG!',0,0,170,'#ff3b55',F1,14,maxw=960);g.pop();g.tx('TRÒ CHƠI KẾT THÚC',540,730,84,'#fff',F1,9,maxw=940)
        hud(g,t,0,'0 ĐIỂM');q=ease((t-d*.55)/.6);h=60+q*330;g.box(300,860,480,60,16,'#8a94a8',7);g.c.save();g.c.rectangle(300,892,480,600);g.c.clip();g.box(340,892-400+q*400,400,370,4,'#ffffff',5,soft=False);[g.box(370,930-400+q*400+i*48,340-(i%3)*70,14,4,'#b0b8c8',0) for i in range(4)];g.tx('HÓA ĐƠN',540,1190-400+q*400,70,'#e8263c');g.c.restore();person(g,150,1500,.75,0,mood='sad',lk=(.8,-.5));person(g,930,1500,.75,0,mood='sad',lk=(-.8,-.5),who='teo') if 0 else None
    elif n=='pts':
        grid(g,t,'#3a0a3a','#e83a5a','#ffb0c0');title(g,'BẰNG LÁI CỦA TÈO',t,'#fff',300,92,13);pix(g,540,770,860,540,'#fff3d0','#e8453c');m=t>d*.4
        for i in range(12):
            a=i<8 or not m;x=225+(i%6)*126;y=640+(i//6)*140;fy=0
            if i>=8 and m:u=t-d*.4;fy=u*u*900;heart(g,x+(i-9.5)*u*60,y+fy,1.25,'#ff3b55');heart(g,x,y,1.0,'#c8b8a8')
            else:heart(g,x,y,1.25+.06*sin(t*6+i))
        g.tx('12 ĐIỂM' if not m else 'CÒN 8 ĐIỂM',540,1000,84,'#c8263c')
        if m:title(g,'−4 ĐIỂM!',t-d*.4,'#ffd83a',1230,150,16)
    elif n in('fine','acc','car'):
        rays(g,t,*{'fine':('#d8561a','#ee7032'),'acc':('#a81230','#cc1f40'),'car':('#1b5a9a','#2a74ba')}[n]);a={'fine':('XE MÁY','không nhường đường xe ưu tiên','4–6 CỦ','NGHỊ ĐỊNH 168/2024'),'acc':('XE MÁY GÂY TAI NẠN','vì không nhường đường xe ưu tiên','10–14 CỦ','TRỪ 10 ĐIỂM BẰNG LÁI'),'car':('Ô TÔ','không nhường đường xe ưu tiên','6–8 CỦ','TRỪ 4 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.65,{'fine':'#b8321a','acc':'#6a0a1e','car':'#143a6a'}[n],540)
        if n=='car':
            g.shadow(330,1390,300,34);g.push(330+sin(t*30)*2,1386,0,.95);g.blob([(-190,-190),(-130,-330),(110,-330),(190,-190)],'#ffb52e',7);g.box(-112,-306,106,110,16,'#2a2a5a',5);g.box(14,-306,120,110,16,'#a8dcf2',5);g.c.save();g.c.rectangle(16,-304,116,104);g.c.clip();head(g,66,-226,.5,0,mood='shock',lk=(-.6,.2),helmet=False);g.c.restore();g.box(-300,-200,600,140,50,'#ffb52e',7);wheel(g,-180,-56,60,t*8);wheel(g,180,-56,60,t*8);g.pop();ambf(g,850,1190,.62,0,'angry',(-.7,0),0,t)
        else:ambf(g,270,1160,.68,0,'angry' if n=='fine' else 'sad',(.7,-.3),0,t);person(g,800,1480,.95,0,mood='shock' if n=='fine' else 'sad',lk=(-.3,-1),lh=(-125,-150),rh=(125,-150),sweat=t)
    elif n=='help':
        grid(g,t,'#0a3a4a','#2ab08a','#b0ffe0');person(g,540,1640,2.0,te,mood='sad',lk=(0,-.5),lh=(-46,-40),rh=(46,-40),bl=bl,sweat=t);[g.tx('?',200+i*340,470-22*sin(t*5+i),160,'#ffd83a',F1,12) for i in range(3)]
    elif n=='how':
        roadtop(g,T*420);q=ease((t-d*.38)/(d*.25));top(g,540,1230-ease(t/d)*300,'amb','#fff',1.1,0,t);top(g,540+q*320,560,'moto','#e8453c',1.45,.3*sin(q*pi));hud(g,t,3,'HƯỚNG DẪN')
        for i,(s,a,c) in enumerate((('GIẢM TỐC ĐỘ',.18,'#e08a00'),('ĐI SÁT LỀ PHẢI',.42,'#1b8a5a'),('HOẶC DỪNG LẠI',.74,'#e8263c'))):
            if t>d*a:tag(g,s,400,300+i*128,c,t-d*a,66)
        if t>d*.42:g.poly([(660,700),(760,700),(760,664),(830,724),(760,784),(760,748),(660,748)],'#7dffb0',6)
    elif n=='red':
        ST.draw(g,2000,t);hud(g,t,3,'CÂU HỎI');lamp(g,900,560,.68,'d',0,mood='n',lk=(-.8,.3),pole=440,t=t);g.poly([(700,1232),(730,1232),(690,1360),(652,1360)],'#ffffff',0,soft=False);ride(g,350,te,0,'sad' if te<.1 else 'n',lk=(-.8,-.1),s=1.05,bl=bl,sweat=t);[g.glow(-30,900,330,c,.5+.5*sin(t*12+p)) for c,p in(('#ff2a3a',0),('#2a7aff',pi))];title(g,'ĐANG ĐÈN ĐỎ?!',t,'#ffd83a',330,110,14)
    elif n=='inch':
        g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#3f9850'));g.c.paint();g.col('#565b6c');g.c.rectangle(230,0,620,H);g.c.rectangle(0,360,W,330);g.c.fill()
        for i in range(8):g.c.rectangle(252+i*74,708,44,70);g.col('#fff');g.c.fill()
        g.c.rectangle(236,800,608,18);g.col('#fff');g.c.fill();q=ease((t-d*.3)/(d*.25));top(g,690+q*70,930-q*300,'moto','#e8453c',1.3,q*.25);top(g,420,960,'car','#5a8ae0',1.0);top(g,540+0,1330-ease((t-d*.5)/(d*.4))*420+(0),'amb','#fff',.92,0,t) if 0 else top(g,690,1290-ease((t-d*.55)/(d*.35))*190,'amb','#fff',.95,0,t)
        g.box(870,730,90,230,20,'#22283a',6);[g.ell(915,770+i*74,30,30,['#ff3030','#4a3a10','#0f4020'][i],4) for i in range(3)];g.glow(915,770,120,'#ff3030',.7)
        if t<d*.3:[eye(g,470+i*140,520,52,(sin(t*5)*.9,0)) for i in range(2)]
        tag(g,'1. NHÌN KỸ',300,300,'#e08a00',t,56)
        if t>d*.28:tag(g,'2. NHÍCH TỪ TỪ',760,300,'#1b8a5a',t-d*.28,56)
        if t>d*.72:g.push(540,470,-.03,back((t-d*.72)/.3));g.box(-440,-100,880,200,34,'#fff7e6',9,soft=False);g.tx('KHÔNG BỊ PHẠT',0,10,104,'#1b8a5a',maxw=820);g.tx('khi buộc phải nhường xe cứu thương',0,70,44,'#5a3a50',F2,maxw=820);g.pop()
    elif n in('retry','thanks'):
        ST.draw(g,3000,t);hud(g,t,3,'CHƠI LẠI')
        if n=='retry':q=ease(t/(d*.7));g.push(300+q*520,GY+q*70);ride(g,0,0,(1-q)*9*t,'smile',lk=(.5,0),s=.95,y=0);g.pop();title(g,'LẦN NÀY KHÁC!',t,'#ffd83a',330,116,14);tag(g,'TẤP VÀO LỀ PHẢI',540,470,'#1b8a5a',max(0,t-d*.55),62) if t>d*.55 else None;[g.glow(-30,900,330,c,.5+.5*sin(t*12+p)) for c,p in(('#ff2a3a',0),('#2a7aff',pi))]
        else:
            x=-300+t/d*1500;ambs(g,x,1250,.95,T*20,t,'smile',(.4,0),cu);dash(g,t,10);ride(g,840,0,0,'smile',lk=(0,0),s=.8,y=1430);person(g,200,1480,.8,0,mood='smile',who='nu',rh=(130,-160+sin(t*12)*14)) if 0 else None
            person(g,250,1470,.8,0,mood='smile',shirt='#ffb52e',rh=(130,-160+sin(t*12)*14),bl=bl);title(g,'CẢM ƠN CẢ NHÀ!',t,'#fff',330,108,14);[heart(g,x-200-i*110,720-30*sin(t*5+i),.9-.12*i) for i in range(4)]
    elif n=='win':
        g.lin(0,0,0,1250,(0,'#3fa9f0'),(1,'#d8f3ff'));g.c.paint();g.c.rectangle(0,1230,W,H);g.col('#6b7080');g.c.fill();g.box(120,560,840,690,16,'#ffffff',9);[g.box(180+i*200,650+j*160,120,100,8,'#a8dcf2',5) for i in range(4) for j in range(2)];g.box(420,1000,240,250,8,'#7ac0e8',7);g.box(300,480,480,120,18,'#e8263c',7);g.tx('BỆNH VIỆN',540,564,78);ambs(g,-200+ease(t/(d*.45))*560,1390,.72,8*ease(t/(d*.45)),t,'smile',(.4,0));title(g,'HOÀN THÀNH!',t,'#ffd83a',320,130,15)
        r=random.Random(3)
        for i in range(46):q=(t*.5+r.random())%1;g.push(r.random()*W,-40+q*1450,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
        for i in range(3):
            if t>d*(.4+i*.13):star(g,760+i*110,980-(i==1)*30,54*back((t-d*(.4+i*.13))/.3)+.1)
    elif n=='call':
        g.lin(0,0,0,H,(0,'#4a5a9a'),(1,'#a87a9a'));g.c.paint();g.c.rectangle(533,0,14,H);g.col('#fff');g.c.fill();g.glow(800,800,420,'#ffd8c0',.6);person(g,800,1500,1.45,nu,who='nu',mood='sad' if nu<.1 else 'n',lk=(-.5,.1),helmet=False,rh=(100,-170),lh=(-60,20),bl=bl);g.box(800+1.45*100-30,1500-1.45*420-50,58,110,14,'#22283a',5)
        person(g,270,1500,1.45,0,mood='shock',lk=(.7,-.1),lh=(-100,-170),rh=(70,30),shirt=None);g.box(270-1.45*100-30,1500-1.45*420-50,58,110,14,'#22283a',5);title(g,'BỐ ĐI CẤP CỨU!',max(0,t-d*.25),'#fff',340,112,14) if t>d*.25 else None
    elif n=='wait':
        g.lin(0,0,0,H,(0,'#1a2050'),(1,'#5a3a7a'));g.c.paint();q=ease(t/d);bubble(g,660,560,660,440,1,(-190,360),'#dfeaff');ambs(g,-5,150,.8,t*10,t,'n',(.5,0));dad(g,-5-.8*185,150-.8*312,.5,0,'sad',(.2,.4));g.pop();person(g,400,1780,1.75,te,mood='sad' if te>.1 else 'shock',lk=(.6,-.7),lh=(-70,-10),rh=(70,-10),bl=bl)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#7a3a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*600,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(40)];g.c.rectangle(0,1060,W,H);g.col('#2a2a4a');g.c.fill()
        for i,(sd,y) in enumerate(((-1,1130),(1,1130),(-1,1280),(1,1280))):person(g,540+sd*(400-(i//2)*20),y+160,.62,0,mood='smile',who='nu' if i in(1,2) else 'teo',lk=(-sd*.6,0),shirt=['#ffb52e','#ff7fae','#8a7aff','#4ad07a'][i],helmet=True)
        ambf(g,540,1090,.86,cu,'smile' if cu<.1 else 'n',(0,0),0,t)
        for i,(x,s,w) in enumerate(((220,'BỐ','teo'),(540,'MẸ','nu'),(860,'CON','teo'))):
            if t>d*(.3+i*.17):
                k=back((t-d*(.3+i*.17))/.4);g.glow(x,600,190,'#ffd88a',.7);g.push(x,600,0,k);(dad(g,0,0,1.0,0,'smile') if i==0 else head(g,0,0,1.0 if i<2 else .8,0,mood='smile',who=w,helmet=False));g.tx(s,0,190,72,'#ffe48a',ol=8);g.pop()
        title(g,'AI CŨNG CÓ NGƯỜI CHỜ',max(0,t-.3),'#fff',340,84,13);[g.glow(540,1260,20,'#fff',.01) for _ in(0,)]
    elif n in('dad','deny'):
        g.lin(0,0,0,H,(0,'#c8f0e8'),(1,'#8ad0c8'));g.c.paint();g.c.rectangle(0,1220,W,H);g.col('#d8e4ea');g.c.fill()
        if n=='dad':
            g.box(90,230+80,360,300,16,'#bfe8fa',9);g.ln([(270,310),(270,610)],'#fff',10);g.box(120,820,840,480,60,'#ffffff',9);g.box(240,850,600,240,60,'#eef4ff',6);dad(g,540,870,2.0,ba,'angry' if t>d*.35 else 'smile',(.1 if t<d*.35 else sin(t*2)*.5,0),bl);g.box(330,752-90,420,56,20,'#ffffff',5);g.blob([(60,1160),(300,1090),(780,1090),(1020,1160),(1060,1900),(20,1900)],'#5ab0e0',8);a=ba*20;limb(g,(840,1180),(930,860-a),-20,'#d8ecff',56);hand(g,930,850-a,46);g.ln([(930,830-a),(930,750-a)],SK,26,5);title(g,'BỐ NGHE HẾT!',max(0,t-d*.5),'#e8263c',330,120,14) if t>d*.5 else None
        else:person(g,540,1720,2.1,te,mood='sly' if te<.1 else 'n',lk=(sin(t*3)*.9,-.2),lh=(-60,-60),rh=(110+sin(t*14)*8,-190),helmet=False,sweat=t,bl=bl);pho(g,200,560,.7,t);g.ln([(80,440),(320,680)],'#e8263c',22,5)
    elif n=='cta':
        rays(g,t,'#1b4a9a','#2a62ba');title(g,'NGHE CÒI HÚ',t,'#fff',265,110,14);title(g,'LÀ TRÁNH SANG PHẢI!',max(0,t-.6),'#ffd83a',428,90,14);ambf(g,540,980,1.25,0,'smile',(0,0),sin(t*4)*.03,t,la=(-310,-90+sin(t*8)*40),ra=(310,-90-sin(t*8)*40),bl=bl)
        if t>2.4:tag(g,'GỬI NGƯỜI HAY CHẮN ĐƯỜNG',540,560,'#e0522a',t-2.4,50)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def siren(L):t=s.T(L);f=np.where((t%.9)<.45,760,960);return np.sin(2*np.pi*np.cumsum(f)/s.sr)*np.minimum(1,np.minimum(t*8,(L-t)*8))
    A('hook',.05,s.up(),.25);[A('hook',.6+k*.3,s.beep(660+k*110,.08),.12) for k in range(6)];A('select',.05,s.pop(),.3);[A('select',d('select')*a,s.coin(),.2) for a in(.42,.66)];None
    A('amb',0,siren(min(2.6,d('amb'))),.16);A('lv1',0,siren(d('lv1')),.07);A('lv1',.05,s.up(),.18);A('pho',0,s.motor(d('pho'),100,150),.2);A('pho',.5,s.pop(),.3);A('cold',d('cold')*.5,s.thud(),.4);A('lose',.05,s.buzz(.5,100),.3);A('lose',.7,s.down(),.25)
    A('lv2',0,siren(d('lv2')),.07);A('lv2',.05,s.up(),.18);A('follow',0,s.motor(d('follow'),110,190),.22);A('notyou',.05,s.horn(.4),.2);q=d('kiss')*.5;A('kiss',q-.25,s.bp(s.R.normal(size=int(.4*s.sr)),1800,3200)*np.exp(-s.T(.4)*5),.35);A('kiss',q,s.thud(),.7);A('kiss',q+.15,s.sw(1400,500,.2),.25)
    A('over',.05,s.down(),.35);[A('over',d('over')*.55+k*.09,s.beep(1500,.03),.15) for k in range(7)]
    for n in('fine','acc','car'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.12) for k in range(5)];A(n,d(n)*.65,s.buzz(.35,110),.2)
    A('pts',d('pts')*.4,s.buzz(.4,110),.25);A('help',.05,s.sw(400,900,.2),.2);[A('how',d('how')*a,s.ding(1100+300*i),.2) for i,a in enumerate((.18,.42,.74))];A('red',0,siren(min(1.8,d('red'))),.06);A('inch',.05,s.pop(),.3);A('inch',d('inch')*.28,s.pop(),.3);A('inch',d('inch')*.72,s.up(),.2)
    A('retry',.05,s.up(),.2);A('thanks',0,siren(d('thanks')),.06);A('win',.05,s.up(),.25);[A('win',d('win')*(.4+i*.13),s.ding(1318+260*i),.22) for i in range(3)];[A('call',.05+k*.12,s.beep(1400,.08),.12) for k in range(4)];[A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)];[A('wait',.3+k*.95,s.sw(90,50,.16),.35) for k in range(2)]
    A('dad',.05,s.ding(),.2);A('dad',d('dad')*.5,s.boing(),.3);A('deny',.1,s.boing(),.2);A('cta',.05,s.up(),.2);A('cta',2.4,s.pop(),.3)
