from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'tt':(6,1.1,1),'bs':(7,1.1,2)}
HEAD='THÁM TỬ KÍNH LÚP'
FINE_TAGS=('fine','pts','same','car')
SOFT=('nu','covered','guilt','name','heart')
ST=Street(True,29);DY=Street(False,33)
def office(g,t,a='#2a3352',b='#4a5680',blind=True):
    """văn phòng thám tử, nắng qua rèm"""
    g.lin(0,0,0,1300,(0,a),(1,b));g.c.paint()
    if blind:
        for i in range(9):y=250+i*105+sin(t*.6)*6;g.poly([(430,y),(1120,y-90),(1120,y-44),(430,y+46)],hx('#ffe6a0',.16),0,soft=False)
    g.c.rectangle(0,1240,W,H);g.lin(0,1240,0,H,(0,'#6a4632'),(1,'#3a241c'));g.c.fill();g.c.rectangle(0,1226,W,18);g.col('#2a1c1a');g.c.fill()
    for y in(1330,1470,1660):g.ln([(0,y),(W,y)],'#4a3024',4)
def spot(g,x,y,r=430):g.glow(x,y,r*1.5,'#ffe9a8',.5);g.ell(x,y+r*1.18,r*.8,r*.16,'#ffe9a8',0,soft=False,al=.28)
def lup(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-210,250),ra=(210,250),bl=0,big=1,hat=1):
    """thám tử Kính Lúp. gốc = giữa mắt kính"""
    g.push(x,y,rot,s)
    for sx in(-1,1):g.ln([(sx*34,430),(sx*42,500)],'#3a2a22',22,4);g.ell(sx*54,510,42,20,'#241a18',5)
    g.box(-30,140,60,120,14,'#c98a3a',6)
    g.blob([(-72,196),(0,180),(72,196),(112,440),(0,460),(-112,440)],'#c8a06a',7);g.poly([(-60,192),(0,300),(-70,270)],'#e0bc88',4);g.poly([(60,192),(0,300),(70,270)],'#e0bc88',4);g.ln([(-100,372),(100,372)],'#7a5230',18,3);g.box(-20,356,40,34,6,'#ffd83a',4);[g.ell(0,320+i*96,8,8,'#7a5230',2) for i in range(2)]
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*76,230),p,sx*-20,'#c8a06a',36);g.ell(p[0],p[1],28,28,'#ffffff',4)
    g.ell(0,0,162,162,'#c98a3a',8);g.ell(0,0,134,134,'#d4f2ff',6);g.c.save();g.c.arc(0,0,130,0,2*pi);g.c.clip();g.poly([(-150,40),(-20,-150),(30,-150),(-150,110)],hx('#ffffff',.55),0,soft=False);g.c.restore()
    for sx in(-1,1):eye(g,sx*50,-18,44*big,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#2a5a8a')
    k={'angry':.4,'sad':-.4,'sly':.2}.get(mood,0);[g.ln([(sx*50-30,-82+sx*k*30),(sx*50+30,-82-sx*k*30)],'#3a2418',14) for sx in(-1,1)]
    g.blob([(-62,44),(-26,28),(0,40),(26,28),(62,44),(30,58),(0,50),(-30,58)],'#5a3422',4);mouth(g,0,80,58,o,'n' if mood in('smile','sly') else mood)
    if hat:g.blob([(-112,-120),(-96,-216),(-30,-246),(0,-228),(30,-246),(96,-216),(112,-120)],'#8a5a34',7);g.box(-104,-150,208,36,8,'#3a241c',4);g.blob([(-196,-112),(0,-140),(196,-112),(150,-86),(0,-104),(-150,-86)],'#7a4c2a',6)
    g.pop()
def plate(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,la=(-250,60),ra=(250,60),legs=True,arms=True,mask=0,tape=0,bend=0,dirt=0,shine=0,t=0,mk_off=0):
    """anh Biển Số"""
    g.push(x,y,rot,s)
    if legs:
        for sx in(-1,1):g.ln([(sx*70,130),(sx*78,216)],'#33343f',20,4);g.ell(sx*90,222,42,20,'#e8453c',5)
    if arms:
        for p,sx in((la,-1),(ra,1)):limb(g,(sx*170,30),p,sx*-18,'#aab4c4',24);g.ell(p[0],p[1],27,27,'#ffffff',4)
    if bend:
        b=bend*46;g.blob([(-190,-120+b),(-60,-150-b),(70,-120+b),(200,-150-b*.6),(180,0),(196,140-b),(60,120+b),(-70,146-b),(-196,112+b),(-176,0)],'#f6f7fa',8)
    else:g.box(-196,-146,392,290,34,'#f6f7fa',9);g.rr(-180,-130,360,258,24);g.col('#22263a');g.c.set_line_width(6);g.c.stroke()
    g.tx('99-TEO',0,-84,40,'#22263a',F3)
    w=(lambda i:sin(i*1.4)*18*bend)
    for i,c in enumerate('123.49'):g.push(-126+i*50-(6 if i>3 else 0),110+w(i),w(i)*.012);g.tx(c,0,0,84,'#22263a',F3);g.pop()
    for sx in(-1,1):eye(g,sx*62,-28,38,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood);g.glow(sx*118,8,30,'#ff6a6a',.45)
    k={'angry':.4,'sad':-.4}.get(mood,0)
    if mood in('angry','sad'):[g.ln([(sx*62-28,-74+sx*k*24),(sx*62+28,-74-sx*k*24)],'#22263a',11) for sx in(-1,1)]
    mouth(g,0,22,52,o*.8,mood)
    if dirt:
        for i,(a,b,r) in enumerate(((-120,60,56),(40,90,66),(130,-60,50),(-60,-90,44),(150,80,40))):g.c.save();g.ell(a,b,r*dirt,r*.8*dirt,'#7a5434',0,soft=False,al=.9);g.c.restore()
    if tape:
        for i,(a,b,r) in enumerate(((0,-88,.05),(0,76,-.04),(-10,10,.35))):
            if tape>i:q=ease(tape-i);g.push(a,b,r);g.box(-230*q,-46,460*q+1,92,4,'#d8b06a',4);[g.ln([(-200*q+j*80*q,-38),(-190*q+j*80*q,38)],'#c09850',3) for j in range(6)];g.pop()
    if mask:
        g.push(mk_off*420,-mk_off*260+18,mk_off*1.2)
        if mk_off<.05:[g.ln([(sx*190,-20),(sx*236,-60),(sx*236,60),(sx*190,70)],'#e8f4ff',9,3) for sx in(-1,1)]
        g.blob([(-204,-50),(0,-84),(204,-50),(196,116),(0,164),(-196,116)],'#7ac8f0',7);[g.ln([(-186,-10+i*42),(0,8+i*42),(186,-10+i*42)],'#4a9ac8',6) for i in range(3)];g.pop()
    if shine:
        for i in range(5):q=(t*.9+i*.2)%1;star(g,-170+i*85,-120+((i*97)%220),34*sin(q*pi)+.5,'#fff27a',3,t)
    g.pop()
def tailb(g,x,y,s,**k):
    """đuôi xe nhìn sát từ phía sau"""
    g.shadow(x,y+6,330*s,40*s);g.push(x,y,0,s);g.box(-66,-300,132,304,50,'#22232c',6);[g.ln([(-50,-250+i*44),(50,-250+i*44)],'#4a4c5a',8) for i in range(6)]
    g.ln([(150,-90),(230,-60)],'#8d96a5',56,6);g.ell(236,-58,26,30,'#33343f',5)
    g.blob([(-250,-620),(-180,-760),(180,-760),(250,-620),(210,-380),(110,-300),(-110,-300),(-210,-380)],'#e8453c',9);g.blob([(-210,-770),(0,-830),(210,-770),(190,-730),(-190,-730)],'#3a2c38',7);g.box(-130,-690,260,100,40,'#ff5a4a',7);g.ell(-60,-662,40,14,'#fff',0,soft=False,al=.6)
    for sx in(-1,1):g.ell(sx*262,-610,56,44,'#ffb04a',6)
    g.pop();plate(g,x,y-395*s,s*1.02,legs=False,**k)
def board(g,t,items):
    """bảng manh mối với dây đỏ"""
    g.box(70,240,940,700,20,'#b07a48',12);r=random.Random(4);[g.ell(90+r.random()*900,260+r.random()*660,4,4,'#8a5a30',0,soft=False) for _ in range(90)]
def photo(g,x,y,s,rot,fn,lab,k=1):
    if k<=0:return
    g.push(x,y,rot,s*k);g.box(-150,-170,300,350,8,'#ffffff',6,soft=False);g.box(-130,-150,260,240,4,'#bcd4ea',4);g.c.save();g.c.rectangle(-128,-148,256,236);g.c.clip();fn();g.c.restore();g.tx(lab,0,150,44,'#3a2a40',maxw=270);g.ell(0,-168,15,15,'#e8263c',4);g.pop()
def qmark(g,t,x,y):[g.tx('?',x+i*110,y-20*sin(t*5+i),90,'#ffd83a',F1,9) for i in range(3)]
def draw(g,n,t,d,T,o):
    te,tt,bs,nu=(o(k) for k in('teo','tt','bs','nu'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        rays(g,t,'#1b2440','#2a3862');spot(g,540,900,460);title(g,'VỤ MẤT TÍCH',t,'#fff',285,120,16);title(g,'CỦA CÁI BIỂN SỐ!',max(0,t-.4),'#ffd83a',428,108,16)
        lup(g,350,830,1.15,tt,'shock' if t<.8 else 'n',(.7,.2),sin(t*3)*.04,la=(-210,250),ra=(230,120+sin(t*9)*24),bl=bl)
        a=.35+.3*abs(sin(t*3));g.push(800,960,.06);g.c.push_group();g.box(-170,-130,340,260,34,'#f6f7fa',9);g.tx('?',0,80,240,'#e8263c',F3);g.c.pop_group_to_source();g.c.paint_with_alpha(.55+a*.45);g.c.new_path();g.rr(-190,-150,380,300,40);g.c.set_dash([30,22]);g.col('#ffd83a');g.c.set_line_width(9);g.c.stroke();g.c.set_dash([]);g.pop()
    elif n=='intro':
        office(g,t);spot(g,540,820);lup(g,540,800,1.35,tt,'sly',(sin(t*2)*.5,0),sin(t*2.4)*.05,la=(-120,330),ra=(230,60+sin(t*7)*30),bl=bl)
        if t>d*.55:k=back((t-d*.55)/.3);bubble(g,820,420,330,240,k,(-150,190));[(g.push(q,10,r),g.blob([(-20,-80),(22,-80),(22,0),(64,24),(56,56),(-10,50),(-24,10)],c,5),g.ln([(-18,-62),(20,-62)],'#fff',9),g.pop()) for q,r,c in((-66,0,'#e8453c'),)];g.tx('?',70,50,140,'#8a5ae0',F3);g.pop()
        title(g,'PHÁ MỌI VỤ ÁN!',t,'#ffd83a',290,96,14) if t<d*.5 else None
    elif n=='scene':
        ST.draw(g,300,t);spot(g,560,760,520);tailb(g,600,1390,1.05,mask=1,lk=(sin(t*4)*.6,0),mood='sad',arms=False)
        lup(g,190,640,.66,tt,'angry',(.8,.6),.12+sin(t*3)*.04,ra=(230,160),bl=bl);[g.poly([(-60+i*200,1290),(60+i*200,1290),(30+i*200,1336),(-90+i*200,1336)],'#ffd83a' if i%2 else '#22232c',3) for i in range(7)];g.box(-20,1284,1120,66,0,'#ffd83a',5);g.tx('HIỆN TRƯỜNG VỤ ÁN  •  CẤM LẠI GẦN',540,1332,44,'#22232c');title(g,'KHẨU TRANG?!',max(0,t-d*.5),'#ffd83a',330,120,15) if t>d*.5 else None
    elif n=='help':
        g.lin(0,0,0,H,(0,'#2a3352'),(1,'#141a30'));g.c.paint();spot(g,540,840,560);sh=sin(t*40)*8
        plate(g,540+sh,860,2.1,bs,'shock' if int(t*3)%2 else 'sad',(sin(t*9)*.7,0),sin(t*12)*.04,la=(-240,-150+sin(t*16)*40),ra=(240,-150-sin(t*16)*40),mask=1);title(g,'ƯM! ƯM! CỨU!',t,'#ffd83a',340,120,16)
    elif n=='found':
        rays(g,t,'#1b5a8a','#2a74a8');q=ease((t-.4)/.6);lup(g,240,700,.82,tt,'shock' if t<d*.5 else 'smile',(.8,.3),0,ra=(300,150-q*160),bl=bl)
        plate(g,700,1000,1.35,0,'shock' if t<d*.55 else 'smile',(-.4,-.2),0,mask=1 if q<1 else 0,mk_off=q,la=(-240,-60),ra=(240,-100+sin(t*9)*30),shine=t>d*.5,t=t);title(g,'ANH BIỂN SỐ!',max(0,t-d*.5),'#ffd83a',330,126,16) if t>d*.5 else None
    elif n in('tape','bend'):
        office(g,t,'#3a4a7a','#6a7ab0',False)
        def cal(s_):g.push(190,350,-.06,back(t/.3) if n=='bend' or t<d*.5 else back((t-d*.5)/.3));g.box(-130,-110,260,230,22,'#ffffff',8,soft=False);g.box(-130,-110,260,70,22,'#e8263c',0);g.tx('LỊCH',0,-58,46);g.tx(s_,0,70,80,'#2a2040',maxw=230);g.pop()
        if n=='tape':
            a=t>=d*.5;cal('THỨ 3' if a else 'THỨ 2');plate(g,560,760,1.7,bs,'sad',(0,0),sin(t*5)*.03,mask=0 if a else 1,tape=clamp((t-d*.5)/(d*.3))*3 if a else 0,la=(-240,20),ra=(240,20),bl=bl)
            person(g,900,1560,1.0,0,mood='sly',lk=(-.7,-.5),lh=(-140,-140+sin(t*9)*20),bl=bl);title(g,'DÁN BĂNG KEO!' if a else 'ĐEO KHẨU TRANG!',t-d*.5 if a else t,'#ffd83a',330,78,14,w=600)if False else tag(g,'DÁN BĂNG KEO' if a else 'ĐEO KHẨU TRANG',660,360,'#8a3a8a',t-d*.5 if a else t,66)
        else:
            cal('THỨ 4');q=ease((t-.3)/.8);plate(g,540,760,1.7,bs,'dizzy' if q>.8 else 'shock',(t,0),sin(t*16)*.03*(1-q),bend=q+.12*sin(t*9)*q,la=(-250,-60),ra=(250,-60))
            g.push(540,1420);g.box(-250,-60,500,90,20,'#5a5a68',7);[g.ell(-190+i*76,-60,30,14+5*sin(t*12+i),'#ff7a2a',3) for i in range(6)];g.ell(0,-110,190,34,'#f6e8c0',5);[g.ell(-120+i*48,-112+(i%2)*10,12,8,['#e8453c','#4aa84a','#ffb52e'][i%3],2) for i in range(6)];g.pop();tag(g,'BÁNH TRÁNG NƯỚNG?',660,360,'#c8561a',t-d*.5,60) if t>d*.5 else None
    elif n=='sun':
        DY.draw(g,500,t);g.glow(190,350,420,'#fff3a0',.8);person(g,370,1560,1.65,te,mood='smile' if te<.1 else 'n',lk=(.6,-.1),lh=(-100,40),rh=(130,-50+sin(t*8)*20),bl=bl);plate(g,810,1110,.95,0,'angry',(-.7,-.2),0,bl=bl,la=(-240,60))
        g.push(810,900,.05);g.blob([(-250,0),(-150,-110),(0,-150),(150,-110),(250,0),(120,-20),(0,-30),(-120,-20)],'#ff8fc0',7);g.ln([(0,-20),(0,110)],'#7a5a3a',12,3);g.pop();title(g,'CHỐNG NẮNG CHO BIỂN SỐ?!',t,'#ffd83a',310,76,14)
    elif n=='lie':
        g.lin(0,0,0,H,(0,'#141a30'),(1,'#2a2030'));g.c.paint();g.poly([(470,0),(610,0),(960,1500),(120,1500)],hx('#ffe9a8',.3),0,soft=False);g.ln([(540,0),(540,150)],'#4a4e5a',14);g.blob([(450,230),(490,150),(590,150),(630,230)],'#4a8a5a',6)
        person(g,730,1430,1.35,0,mood='shock',lk=(-.8,-.2),lh=(-60,20),rh=(60,20),sweat=t);g.box(420,1240,640,60,14,'#8a5a3a',7);lup(g,270,770,1.1,tt,'angry',(.8,.2),.05+sin(t*8)*.03*(tt>.1),ra=(330,190+sin(t*12)*14),la=(-190,280),bl=bl);title(g,'KHAI THẬT ĐI!',t,'#ff5a60',330,120,16)
    elif n=='ask':
        office(g,t);spot(g,540,900,520);person(g,540,1650,2.0,te,mood='sad' if te<.1 else 'n',lk=(-.4,-.6),lh=(-110,-50),rh=(110,-50),sweat=t,bl=bl);title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',300,104,15)
    elif n in('fine','pts','same','car'):
        rays(g,t,*{'fine':('#1b4a8a','#2a62aa'),'pts':('#a81a3a','#c83450'),'same':('#5a2a8a','#7440aa'),'car':('#c8561a','#e07030')}[n])
        a={'fine':('XE MÁY CHE BIỂN SỐ','che lấp chữ, số của biển số xe','4–6 CỦ','NGHỊ ĐỊNH 168/2024'),'pts':('XE MÁY CHE BIỂN SỐ','ngoài tiền phạt, còn bị','TRỪ 6 ĐIỂM','BẰNG LÁI CÓ 12 ĐIỂM'),'same':('CŨNG BỊ PHẠT NHƯ THẾ','bẻ cong, sơn, dán đè lên chữ, số','4–6 CỦ','TRỪ 6 ĐIỂM (XE MÁY)'),'car':('Ô TÔ CHE BIỂN SỐ','che lấp chữ, số của biển số xe','20–26 CỦ','TRỪ 6 ĐIỂM BẰNG LÁI')}[n]
        panel(g,t,*a,d*.6,{'fine':'#0e2a5a','pts':'#5a0a1e','same':'#32104e','car':'#8a3208'}[n],560);lup(g,260,1080,.66,tt,'angry' if n in('pts','car') else 'n',(.6,-.4),sin(t*4)*.03,ra=(230,60+sin(t*9)*30),bl=bl)
        if n=='car':
            from sc_nguoc import bigcar
            bigcar(g,760,1420,.78,'#5a8ae0',0)
        elif n=='same':plate(g,790,1130,.8,0,'dizzy',(t,0),0,bend=.8,ra=(240,-60))
        elif n=='pts':
            for i in range(12):lost=i>=6 and t>d*.35;x,y=600+(i%4)*110,1040+(i//4)*105;heart(g,x,y+(0 if not lost else ease((t-d*.35)/.5)*40),.95,'#ff3b55' if not lost else '#6a4a5a')
        else:person(g,790,1430,.95,0,mood='shock',lk=(-.3,-.8),lh=(-122,-170),rh=(122,-170),sweat=t)
    elif n in('nu','who','covered','guilt'):
        office(g,t,'#2a3352','#5a6088');k=n
        if n=='nu':q=back(t/.5);g.box(760,420,280,830,10,'#7a4a34',9);g.ell(800,850,16,16,'#ffd83a',4);person(g,1150-q*560,1580,1.75,nu,who='nu',helmet=False,mood='sad',lk=(-.5,0),lh=(-120,-60+sin(t*11)*24),rh=(110,-30),bl=bl,sweat=t);lup(g,190,700,.6,0,'shock',(.8,.2))
        elif n=='who':lup(g,390,760,1.2,tt,'n',(.7,.2),sin(t*3)*.03,ra=(260,200),bl=bl);person(g,860,1500,1.15,0,who='nu',helmet=False,mood='sad',lk=(-.6,-.3),bl=bl);qmark(g,t,640,480)
        elif n=='covered':
            person(g,330,1560,1.45,nu,who='nu',helmet=False,mood='sad',lk=(.5,-.3),bl=bl);kk=back(t/.35);g.push(740,640,0,kk);[cloud(g,0,0,3.1)];g.pop()
            if t>.25:
                if t<d*.42:g.push(740,860,0,.72);from_mum(g,t);g.pop()
                else:plate(g,740,640,.72,0,'n',tape=3,legs=False,arms=False);g.tx('KHÔNG AI THẤY SỐ',740,850,48,'#fff',ol=8)
        else:person(g,360,1640,1.95,te,mood='sad',lk=(.6,.4),lh=(-60,0),rh=(70,10),bl=bl);tailb(g,850,1330,.62,arms=False,tape=3)
    elif n=='name':
        g.lin(0,0,0,H,(0,'#2a2a5a'),(1,'#a0607a'));g.c.paint();spot(g,540,850,560);plate(g,540,860,1.9,bs,'n',(0,.05),sin(t*1.5)*.02,la=(-230,90),ra=(60,60) if False else(230,90),bl=bl);title(g,'TÔI LÀ CÁI TÊN',t,'#fff',330,100,14);tag(g,'CỦA CHIẾC XE',540,480,'#1b6ab0',t-d*.6,64) if t>d*.6 else None
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#8a4a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*800,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(50)]
        g.glow(540,860,560,'#ffc0a0',.5);q=ease(t/(d*.7));plate(g,540,660,.95,0,'smile',(0,.3),legs=False,arms=False);g.ln([(250,1080),(540,840),(830,1080)],hx('#ffd83a',q),9)
        person(g,150+q*150,1400,1.15,0,who='nu',helmet=False,mood='smile' if q>.8 else 'sad',lk=(.6,0),bl=bl);g.push(930-q*150,1400);from_mum(g,t,1.05);g.pop();heart(g,540,1080,1.9*(1+.08*sin(t*6))*q+.01);title(g,'TÌM ĐƯỢC NHAU',max(0,t-d*.45),'#ffd83a',330,108,14) if t>d*.45 else None
    elif n in('wash','tickle'):
        DY.draw(g,700,t);r=random.Random(6)
        if n=='wash':
            q=t/d;plate(g,660,880,1.35,0,'n' if q<.6 else 'smile',(-.5,.2),0,dirt=max(0,1-q*1.5),shine=q>.6,t=t,bl=bl,la=(-210,110));person(g,250,1500,1.3,te,mood='n' if te else 'smile',lk=(.7,-.2),rh=(215+sin(t*9)*36,-170+cos(t*9)*30),lh=(-90,50),bl=bl);g.box(250+1.3*215+sin(t*9)*46-50,1500-1.3*420+cos(t*9)*40-34,110,72,16,'#ffd83a',5);title(g,'TẮM CHO BIỂN SỐ!',t,'#fff',320,94,14)
        else:plate(g,540,860,1.95,bs,'smile' if bs<.1 else 'n',(0,0),sin(t*22)*.05,la=(-230,-60+sin(t*18)*30),ra=(230,-60-sin(t*18)*30),shine=1,t=t);g.box(540+1.95*112+sin(t*20)*20-70,860+150,130,86,18,'#ffd83a',5);title(g,'NHỘT! NHỘT!',t,'#ffd83a',330,136,16)
        for i in range(22):q=(t*.35+r.random())%1;x=r.random()*W;s_=14+r.random()*34;g.ell(x+sin(q*8+i)*24,1450-q*1100,s_,s_,'#d8f3ff',3,soft=False,al=.45);g.ell(x+sin(q*8+i)*24-s_*.3,1450-q*1100-s_*.3,s_*.2,s_*.2,'#fff',0,soft=False)
    elif n=='stolen':
        DY.draw(g,1500,t);g.c.new_path();g.rr(610,880,400,400,40);g.c.set_dash([34,24]);g.col('#ffffff');g.c.set_line_width(10);g.c.stroke();g.c.set_dash([]);g.tx('XE ĐÂU?',810,1100,80,'#fff',ol=10)
        person(g,330+sin(t*9)*16,1540,1.6,te,mood='shock',lk=(.7,-.1),lh=(-122,-170+sin(t*20)*16),rh=(122,-170-sin(t*20)*16),sweat=t);title(g,'MẤT XE RỒI!!!',t,'#ff5a60',320,130,16)
    elif n=='clue':
        office(g,t);board(g,t,0)
        ph=[(250,480,-.06,lambda:(g.push(0,60,0,.42),head(g,0,-120,1.7,0,mood='n'),g.pop()),'ANH TÈO'),(800,470,.05,lambda:plate(g,0,-20,.6,0,'smile',legs=False,arms=False),'99-TEO'),(540,740,.02,lambda:bun(g,0,20,.8,t),'BÚN BÒ')]
        if t>.7:g.ln([(250,330),(800,320)],'#e8263c',7)
        if t>1.3:g.ln([(800,320),(540,580),(250,330)][0:2],'#e8263c',7);g.ln([(540,580),(250,330)],'#e8263c',7)
        for i,p in enumerate(ph):photo(g,p[0],p[1],.86,p[2],p[3],p[4],back((t-i*.45)/.3) if t>i*.45 else 0)
        lup(g,540,1080,.62,tt,'sly' if tt<.1 else 'n',(0,-.7),sin(t*4)*.03,ra=(230,-10+sin(t*9)*40),bl=bl)
    elif n=='culprit':
        if t<d*.36:rays(g,t,'#a81a2a','#c83440');k=1+ease(t/.4)*.12;g.push(540,900,0,k);g.c.translate(-540,-900);person(g,620,1560,1.7,0,mood='shock',lk=(0,-.1),lh=(-122,-170),rh=(122,-170));lup(g,190,760,.72,tt,'angry',(.8,.1),0,ra=(330,90));g.pop();title(g,'THỦ PHẠM: ANH TÈO!',t,'#ffd83a',320,96,15)
        else:
            u=t-d*.36;DY.draw(g,1000,t);g.box(60,700,520,560,10,'#fff0d0',8);g.poly([(20,720),(90,600),(550,600),(620,720)],'#e8453c',8);g.box(110,740,420,110,12,'#8a2a1a',6);g.tx('BÚN BÒ',320,822,84,'#ffd83a');g.box(130,900,380,20,4,'#a8703a',4);[bun(g,200+i*120,890,.42,t+i) for i in range(3)]
            bike(g,760,1370,.95,0,'#e8453c',face=dict(o=0,mood='sad',lk=(-.3,-.3),bl=bl));[g.tx('z',930+i*30,800-((t*40+i*40)%130),54+i*8,'#fff',ol=5) for i in range(3)];tag(g,'ĐỂ QUÊN TỪ TỐI QUA!',560,380,'#c8561a',u,68)
    elif n=='legs':
        DY.draw(g,1500,t);person(g,540,1580,1.75,te,mood='n' if te else 'shock',lk=(.1,.6),lh=(-80,60),rh=(130,-10+sin(t*9)*24),bl=bl);title(g,'HÈN GÌ MỎI CHÂN!',t,'#ffd83a',320,104,15);[g.poly([(540+sx*(120+i*30)+q,1450+i*40) for q in(0,22,8,34)],'#ff5a5a',3) for sx in(-1,1) for i in range(0)]
        for sx in(-1,1):[g.ln([(540+sx*(130+i*34),1400),(540+sx*(118+i*34),1440),(540+sx*(142+i*34),1470)],'#ff5a5a',9,3) for i in range(2)]
    elif n=='lens':
        office(g,t);lup(g,500+sin(t*2.4)*90,800,1.3,tt,'n',(sin(t*5)*.9,.6),sin(t*2.4)*.12,la=(-230,330+sin(t*7)*30),ra=(230,330-sin(t*7)*30),bl=bl);qmark(g,t,430,470);title(g,'KÍNH LÚP ĐÂU RỒI?',t,'#ffd83a',300,96,15)
    elif n=='duh':
        office(g,t);lup(g,270,760,.95,0,'shock',(0,0) if t>d*.6 else(.7,0),0,la=(-150,60),ra=(170,60));plate(g,770,1010,1.15,bs,'angry' if bs>.1 else 'n',(-.6,-.3),0,la=(-280,-40),ra=(110,-130) if False else(240,40),bl=bl);person(g,800,1500,.01,0) if False else None;title(g,'TRỜI ƠI LÀ TRỜI!',t,'#ffd83a',310,108,15)
        if t>d*.55:g.push(470,480,0,back((t-d*.55)/.25));g.tx('!!',0,40,170,'#ff5a60',F3,ol=12);g.pop()
    elif n=='cta':
        rays(g,t,'#1b4a8a','#2a62aa');title(g,'BIỂN SỐ SẠCH, RÕ',t,'#fff',285,100,14);title(g,'ĐI ĐÂU CŨNG AN TÂM!',max(0,t-.6),'#ffd83a',425,86,14)
        lup(g,300,860,.95,tt,'smile' if tt<.1 else 'n',(.2,0),sin(t*4)*.03,ra=(220,80+sin(t*8)*30),bl=bl);plate(g,780,1060,1.1,0,'smile',(0,0),sin(t*6)*.04,la=(-230,40),ra=(230,-80+sin(t*9)*40),shine=1,t=t)
        if t>2.0:tag(g,'GỬI NGƯỜI HAY CHE BIỂN SỐ',540,560,'#e0522a',t-2.0,50)
def bun(g,x,y,s,t):
    g.push(x,y,0,s);[g.ln([(-40+i*40,-60-(t*40+i*20)%50),(-32+i*40,-86-(t*40+i*20)%50)],'#ffffff',8) for i in range(3)];g.blob([(-116,-14),(-80,70),(0,88),(80,70),(116,-14)],'#ffffff',6);g.ell(0,-14,116,32,'#fff',5);g.ell(0,-12,98,23,'#e8602a',4);[g.ln([(-60+i*28,-14),(-40+i*28,-26),(-24+i*28,-12)],'#fff6e0',9,2) for i in range(4)];g.ell(0,-18,26,11,'#8a4a3a',3);g.ell(44,-12,14,7,'#4aa84a',2);g.pop()
def from_mum(g,t,s=1):
    """mẹ Nụ, tay dán băng cá nhân"""
    person(g,0,0,s,0,who='nu',shirt='#8a5ab0',helmet=False,mood='smile' if s>1 else 'sad',lk=(-.4,.1));g.push(0,-376*s,0,s);g.ell(0,-128,44,34,'#2b1a22',5);g.ln([(-60,-84),(-30,-104),(10,-110)],'#c8c0c8',9);g.pop();g.push(95*s,-190*s,.3,s);g.box(-34,-12,68,24,11,'#ffd8b0',4);g.box(-12,-10,24,20,3,'#fff',2);g.pop()
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    sneak=lambda:np.concatenate([np.concatenate([s.ding(f,.16),np.zeros(int(.05*s.sr))]) for f in(330,392,466,440)])
    A('hook',.02,sneak(),.35);A('hook',.4,s.thud(),.35);A('intro',.02,s.pop(),.2);A('intro',d('intro')*.55,s.boing(),.25);A('scene',.05,s.shutter(),.35);A('scene',d('scene')*.5,s.ding(700,.9),.25);[A('help',.1+k*.35,s.boing(),.2) for k in range(4)];A('found',.4,s.whoosh(.5,500,3000),.4);A('found',d('found')*.5,s.up(),.28)
    A('tape',.05,s.pop(),.25);[A('tape',d('tape')*(.5+.1*k),s.whoosh(.25,1500,5000),.4) for k in range(3)];A('bend',.3,s.sw(200,600,.7,1),.25);A('bend',d('bend')*.5,s.pop(),.25);A('sun',.05,s.ding(1568),.2);A('lie',.03,s.thud(),.45);A('ask',.05,s.sw(400,900,.2),.2)
    for n in('fine','pts','same','car'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.6,s.pop(),.25)
    A('pts',d('pts')*.35,s.down(),.2);A('nu',.03,s.thud(),.3);A('covered',.1,s.pop(),.18);[A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)]
    [A('wash',.2+k*.35,s.whoosh(.22,1200,4000),.22) for k in range(8)];[A('tickle',.1+k*.2,s.sw(700+80*(k%3),1100,.07),.16) for k in range(10)];A('stolen',.03,s.down(),.28);[A('clue',k*.45,s.pop(),.28) for k in range(3)];A('culprit',.02,s.thud(),.5);A('culprit',.25,sneak(),.3);A('culprit',d('culprit')*.36,s.boing(),.25);A('legs',.05,s.boing(),.25);A('lens',.02,sneak(),.28);A('duh',.05,s.down(),.25);A('duh',d('duh')*.55,s.ding(1046),.25);A('cta',.02,s.up(),.28);A('cta',2.0,s.pop(),.3)
