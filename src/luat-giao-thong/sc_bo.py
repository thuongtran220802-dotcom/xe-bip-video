from lib import *
from sc_den import title,dash,smoke,tag,ride
from sc_dt import panel
VOICES={'nh':(6,1.1,1),'ngua':(9,1.1,0),'bac':(2,1.0,-1)}
HEAD='THẾ GIỚI HOANG DÃ ĐƯỜNG PHỐ'
FINE_TAGS=('fine','pts','car','ped')
SOFT=('thanks','mine','heart','sorry')
ST=Street(False,73)
def leaf(g,x,y,r,s,c='#3a9a4a'):
    g.push(x,y,r,s);g.blob([(0,0),(-46,-90),(-40,-200),(0,-280),(40,-200),(46,-90)],c,6);g.ln([(0,-10),(0,-240)],dk(c,.25),6);[g.ln([(0,-60-i*50),(sx*28,-90-i*50)],dk(c,.25),5) for i in range(4) for sx in(-1,1)];g.pop()
def bush(g,t,y=1420,top=True):
    for i in range(12):leaf(g,-20+i*102,y+40+(i%3)*40,(i%5-2)*.2+sin(t*1.6+i)*.05,1.15+(i%3)*.2,['#2f8a48','#3fa855','#257a42'][i%3])
    g.c.rectangle(0,y+30,W,H);g.col('#1f6a3a');g.c.fill()
    if top:[leaf(g,x,-20,pi+a+sin(t*1.3+x)*.05,1.2,c) for x,a,c in((-10,-.5,'#2f8a48'),(110,-.1,'#3fa855'),(970,.1,'#257a42'),(1090,.5,'#3fa855'))]
def nhom(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,la=(-230,130),ra=(230,130),bl=0,t=0,hat=1):
    """bác Ống Nhòm: hai mắt là hai ống kính, đội nón thám hiểm. gốc = giữa mắt"""
    g.push(x,y,rot,s)
    for sx in(-1,1):g.ln([(sx*44,300),(sx*52,372)],'#8a6a3a',28,4);g.ell(sx*62,382,42,20,'#4a3220',5)
    g.box(-92,120,184,200,40,'#c8a868',7);g.box(-70,196,58,56,8,'#b08f50',4);g.box(12,196,58,56,8,'#b08f50',4);g.box(-94,284,188,28,8,'#5a3a20',4)
    for p,sx in((la,-1),(ra,1)):limb(g,(sx*84,160),p,sx*-18,'#c8a868',28);g.ell(p[0],p[1],27,27,SK,4)
    g.box(-46,-60,92,120,24,'#33424e',7)
    for sx in(-1,1):g.box(sx*104-86,-112,172,234,60,'#3f5260',8);g.ell(sx*104,0,92,92,'#22303a',6);g.ell(sx*104,0,76,76,'#d8f3ff',4);eye(g,sx*104,0,60,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood,'#3a7a3a');g.ell(sx*104-34,-38,15,10,'#ffffff',0,soft=False,al=.8)
    k={'angry':.35,'sad':-.35}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*104-40,-94+sx*k*36),(sx*104+40,-94-sx*k*36)],'#16222a',15)
    mouth(g,0,96,72,o,mood)
    if hat:g.blob([(-140,-104),(-116,-186),(-50,-232),(50,-232),(116,-186),(140,-104)],'#e0c88a',7);g.box(-196,-128,392,38,19,'#d0b470',7);g.box(-132,-154,264,30,6,'#7a4a2a',4)
    g.pop()
def zeb(g,x,y,s,o=0,mood='n',lk=(0,0),rot=0,bl=0,la=None,ra=None,tears=0,t=0,body=True):
    """anh Ngựa Vằn, nửa người trên. gốc = giữa mặt"""
    g.push(x,y,rot,s)
    if body:
        b=[(-86,60),(-150,250),(-160,420),(160,420),(150,250),(86,60)];g.blob(b,'#ffffff',7)
        g.c.save();g.c.new_path();g.c.move_to(-86,60);g.c.curve_to(-140,160,-160,300,-160,420);g.c.line_to(160,420);g.c.curve_to(160,300,140,160,86,60);g.c.close_path();g.c.clip()
        for i in range(5):g.ln([(-170,170+i*62),(0,196+i*62),(170,170+i*62)],'#22222e',24)
        g.c.restore()
        for p,sx in((la or(-220,260),-1),(ra or(220,260),1)):limb(g,(sx*120,210),p,sx*-20,'#ffffff',44);g.ln([(sx*120+(p[0]-sx*120)*.5-14,210+(p[1]-210)*.5-20),(sx*120+(p[0]-sx*120)*.5+14,210+(p[1]-210)*.5+20)],'#22222e',14);g.ell(p[0],p[1],34,30,'#33333f',5)
    for sx in(-1,1):g.blob([(sx*60,-110),(sx*92,-210),(sx*138,-190),(sx*118,-90)],'#ffffff',6);g.blob([(sx*82,-120),(sx*98,-182),(sx*122,-170),(sx*108,-104)],'#f2a7bd',0)
    for i in range(5):g.blob([(-40+i*20-16,-110),(-40+i*20,-216+abs(i-2)*16),(-40+i*20+18,-110)],'#22222e',3)
    g.blob([(-112,-60),(-84,-128),(0,-150),(84,-128),(112,-60),(96,60),(110,130),(60,180),(0,190),(-60,180),(-110,130),(-96,60)],'#ffffff',7)
    for sx in(-1,1):
        for i in range(3):g.poly([(sx*(108-i*3),-72+i*44),(sx*(108-i*3),-50+i*44),(sx*(66-i*4)*1.0,-52+i*46)],'#22222e',0)
    for i in range(3):g.poly([(-30+i*30-9,-142),(-30+i*30+9,-142),(-30+i*30,-92)],'#22222e',0)
    g.blob([(-100,108),(-70,66),(0,56),(70,66),(100,108),(88,160),(0,192),(-88,160)],'#5a5a6a',5)
    for sx in(-1,1):g.ell(sx*36,92,11,8,'#2a2a34',0);eye(g,sx*48,-22,40,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    k={'angry':.4,'sad':-.4}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*48-28,-76+sx*k*30),(sx*48+28,-76-sx*k*30)],'#22222e',13)
    mouth(g,0,136,84,o,mood)
    if tears:
        for sx in(-1,1):
            for j in range(4):q=(tears*1.5+j/4)%1;g.ell(sx*(76+q*110),20+q*230-120*sin(q*3),13,20,'#6fc8ff',3)
    g.pop()
def ba(g,x,y,s,o=0,mood='n',lk=(0,0),bl=0,flip=1,walk=None,cane=1,rh=None,t=0,wal=0):
    """bà cụ lưng còng, khăn rằn, gậy"""
    g.push(x,y,0,s*flip,s);a=sin(walk)*26 if walk is not None else 0
    for sx in(-1,1):limb(g,(sx*22,-120),(sx*26+sx*a,-16),0,'#2a2a3a',36);g.box(sx*26+sx*a-26,-18,62,20,9,'#8a5a3a',4)
    h=rh or(112,-150)
    if cane:g.ln([(118,-6),(114,-190),(92,-214)],'#8a5a2a',14,3)
    g.blob([(-58,-120),(-66,-230),(-20,-292),(56,-280),(70,-200),(56,-110)],'#8a5ab0',6);[g.ell(-20+i*34,-180+(i%2)*40,9,9,'#e8c8f0',0,soft=False) for i in range(3)]
    k=1;g.push(36,-344,.08,.86);lx=lk[0]*flip
    g.ell(0,-104,46,38,'#d8d8e4',5);g.ell(-94,10,18,24,SK,5);g.ell(94,10,18,24,SK,5)
    g.blob([(-92,-20),(-58,-88),(0,-100),(58,-88),(92,-20),(84,46),(46,90),(0,100),(-46,90),(-84,46)],SK,5);g.blob([(-96,-10),(-90,-74),(-40,-112),(40,-112),(90,-74),(96,-10),(66,-54),(0,-74),(-66,-54)],'#e4e4ee',5)
    for sx in(-1,1):eye(g,sx*38,-6,24,(lx,lk[1]),bl,0,'happy' if mood=='smile' and o<.1 else mood);g.c.new_path();g.c.arc(sx*38,-4,34,0,2*pi);g.col('#7a5a9a');g.c.set_line_width(6);g.c.stroke();g.ln([(sx*66,24),(sx*76,34)],dk(SK,.25),4);g.ln([(sx*62,32),(sx*70,42)],dk(SK,.25),4)
    g.glow(-56,40,30,'#ff6a6a',.4);g.glow(56,40,30,'#ff6a6a',.4);mouth(g,2,54,50,o,'smile' if mood=='smile' else mood);g.pop()
    # khăn rằn
    g.blob([(-30,-276),(30,-262),(84,-284),(74,-244),(20,-230),(-34,-246)],'#ffffff',5);[g.box(-20+i*26,-268+(i%2)*10,12,24,2,'#2a2a3a',0) for i in range(4)]
    limb(g,(30,-240),h,-16,'#8a5ab0',30);hand(g,*h)
    if wal:g.push(h[0],h[1]-6,-.1);purse(g,0,-20,.6);g.pop()
    g.pop()
def purse(g,x,y,s,open_=0,t=0):
    g.push(x,y,0,s)
    if open_:g.push(0,-66-open_*30,.06);g.box(-88,-46,176,92,8,'#5a9ae0',5);g.ell(0,0,30,30,'#a8cdf4',4);g.tx('20K',0,14,38,'#1b3a7a');g.pop()
    g.box(-120,-70,240,150,20,'#8a4a2a',7);g.box(-104,-54,208,118,12,'#a05a34',4);g.box(60,-18,76,44,14,'#6a3418',5);g.ell(96,4,10,10,'#ffd83a',3);g.pop()
def zebroad(g,t,off=0,night=0):
    """đường nhìn chéo, vạch ngựa vằn to ở giữa"""
    g.c.set_source_surface(ST.sky,0,0);g.c.paint();[cloud(g,(i*470+t*14)%1500-200,250+i*90,.9) for i in range(3)]
    g.c.save();g.c.translate(0,-240);scroll(g,ST.far,off*.22+60,1440);g.c.rectangle(0,0,W,1232);g.c.clip();scroll(g,ST.near,off*.6+80,2160);g.c.restore()
    g.lin(0,985,0,H,(0,'#6b7080'),(1,'#4a4e5e'));g.c.rectangle(-60,985,W+120,H);g.c.fill()
def stripes(g,y0=1010,y1=1620,cx=540,w0=250,w1=470,n=6):
    for i in range(n):
        a=i/n;b=a+.62/n;f=lambda q:q**1.35;ya,yb=y0+(y1-y0)*f(a),y0+(y1-y0)*f(b);wa,wb=w0+(w1-w0)*f(a),w0+(w1-w0)*f(b);g.poly([(cx-wa,ya),(cx+wa,ya),(cx+wb,yb),(cx-wb,yb)],'#ffffff',0,soft=False)
def side(g,off,t,zx=None):
    """phố nhìn ngang, có vạch người đi bộ tại zx"""
    ST.draw(g,off,t)
    if zx is not None:[g.poly([(zx+i*62,1234),(zx+i*62+36,1234),(zx+i*62-24,1470),(zx+i*62-66,1470)],'#ffffff',0,soft=False) for i in range(5)]
def scope(g,t,rec=True):
    """khung nhìn qua ống nhòm"""
    c=g.c;c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.new_path();c.rectangle(-80,-80,W+160,H+160);x,y=540+sin(t*1.3)*8,900+cos(t*1.7)*8
    c.new_sub_path();c.arc(x,y-170,505,pi,2*pi);c.line_to(x+505,y+250);c.arc(x,y+250,505,0,pi);c.close_path();g.col('#0a1410',.93);c.fill();c.restore()
    if rec:
        g.ln([(x-60,y),(x-20,y)],'#ffffff',4);g.ln([(x+20,y),(x+60,y)],'#ffffff',4)
        if int(t*2)%2==0:g.ell(150,250,16,16,'#ff3030',3)
        g.tx('GHI HÌNH',180,264,40,'#ffffff',al='l')
def sepia(g):g.lin(0,0,0,H,(0,'#f0a040'),(.6,'#ffd880'),(1,'#d89040'));g.c.paint()
def draw(g,n,t,d,T,o):
    te,nh,ng,bc=(o(k) for k in('teo','nh','ngua','bac'));bl=1 if T%3.1<.12 else 0
    if n=='hook':
        sepia(g);g.glow(540,760,520,'#fff3b0',.9);g.ell(540,820,230,230,'#ff8a3a',0);[tree(g,x,1210,s_) for x,s_ in((70,1.2),(1010,1.4))];g.c.rectangle(0,1200,W,H);g.col('#c88a3a');g.c.fill()
        title(g,'LOÀI HIẾM NHẤT',t,'#fff',285,108,15);title(g,'THÀNH PHỐ!',max(0,t-.4),'#ffd83a',425,140,16)
        nhom(g,540,850,1.3,nh,'shock' if t<.9 else 'n',(sin(t*2.4)*.7,0),sin(t*3)*.03,la=(-230,40),ra=(120,40) if t<1.2 else(230,20+sin(t*8)*30),bl=bl,t=t);bush(g,t,1390,False)
    elif n=='bush':
        g.lin(0,0,0,H,(0,'#8ad0a0'),(1,'#2f8a5a'));g.c.paint();[tree(g,x,1200,1.7) for x in(120,560,1000)]
        nhom(g,540,900+abs(sin(t*3))*-14,1.35,nh,'n',(cos(t*2)*.8,0),sin(t*2)*.04,la=(-240,90),ra=(240,90),bl=bl,t=t);bush(g,t,1350)
        for i in range(3):
            if t>.5+i*.4:k=back((t-.5-i*.4)/.25);g.push(330+i*210,460,-.04+i*.04,k);g.box(-86,-86,172,172,20,'#ffffff',6);g.box(-86,-86,172,50,20,'#e8453c',0);g.tx(f'NGÀY {i+1}',0,-48,36);g.tx('0',0,62,96,'#2a2040',F3);g.pop()
    elif n in('granny','herd','wild'):
        side(g,900,t,430)
        if n=='granny':g.push(540,900,0,1.05+.25*ease(t/d));g.c.translate(-540,-1000);ba(g,300,1330,1.3,0,'n',(.8,0),bl,t=t);g.pop();scope(g,t);tag(g,'BÀ CỤ – ĐANG CHỜ',540,1290,'#1b8a5a',t-d*.35 if t>d*.35 else 0,54)
        elif n=='herd':
            ba(g,130,1230,.72,0,'sad',(.8,0),bl)
            for i in range(6):
                x=(i*330+t*1150)%1980-400;ride(g,x,0,T*22,['angry','sly','n'][i%3],lk=(.8,0),s=.74+.07*(i%3),y=1300+(i%3)*66,col=['#e8453c','#36b86a','#8a5ae0','#ffb52e','#5a8ae0','#ff7fae'][i],who='nu' if i%3==1 else 'teo')
                k=.74+.07*(i%3);hx0,hy=x-112*k,1300+(i%3)*66-620*k
                for sx in(-1,1):g.blob([(hx0+sx*62*k,hy),(hx0+sx*130*k,hy-20*k),(hx0+sx*168*k,hy-110*k),(hx0+sx*108*k,hy-56*k),(hx0+sx*50*k,hy-40*k)],'#e8dcc0',5)
                smoke(g,x-190,1300+(i%3)*66,t+i,4)
            dash(g,t,14);scope(g,t);title(g,'ĐÀN TRÂU RỪNG!',t,'#ffd83a',420,96,14)
        else:
            q=ease(t/d);x=60+q*260;ride(g,x,0,t*7*(1-q*.4),'sly',lk=(.8,0),s=.98,y=1330);[leaf(g,x-112+(i-1)*30,1330-622,(i-1)*.55,.42) for i in range(3)];scope(g,t);title(g,'TÈO HOANG DÃ',t,'#ffd83a',420,104,14)
    elif n=='please':
        side(g,900,t,560);g.push(0,0);ba(g,340,1480,1.75,bc,'sad' if bc<.1 else 'n',(.7,-.1),bl,rh=(130,-300+sin(t*9)*30),cane=0);g.pop();k=back(t/.3);bubble(g,760,520,420,190,k,(-200,190));g.tx('CHO BÀ QUA',0,-6,64,'#8a4ab0');g.tx('VỚI!',0,64,70,'#e8263c');g.pop()
    elif n=='rush':
        q=t/d;side(g,900+t*500,t,1500-t*900);dash(g,t,16);ride(g,300+q*520,te,T*22,'sly' if te<.1 else 'n',lk=(-.7,-.2),s=1.12,y=1350+sin(t*26)*4,tilt=-.05);smoke(g,150+q*520,1330,t,7);title(g,'VỘI LẮM!!!',t,'#fff',330,140,16)
    elif n in('zebra','back','cry','proud','nolight'):
        zebroad(g,t);g.push(0,0)
        if n=='zebra':
            q=back((t-.1)/.4) if t>.1 else 0;stripes(g);g.shadow(540,1420,330,50,.5);g.push(0,(1-q)*560);zeb(g,540,900,1.25,ng,'angry',(0,0),sin(t*14)*.02*(ng>.1),la=(-230,200),ra=(240,80+sin(t*12)*40),bl=bl);g.pop();stripes(g,1340,1700,540,360,520,3)
            title(g,'ĐAU LƯNG QUÁ!',max(0,t-.4),'#ffd83a',330,112,15)
        elif n=='back':
            # ngựa nằm sấp làm vạch
            g.push(540,1230);g.blob([(-430,40),(-400,-110),(-200,-170),(180,-170),(330,-110),(360,60),(200,130),(-300,130)],'#ffffff',8);[g.poly([(-360+i*104,-128-(i%5>0)*24),(-314+i*104,-132-(i%5>0)*24),(-330+i*104,116),(-376+i*104,110)],'#22222e',0) for i in range(6)]
            g.ln([(-420,-40),(-500,-90),(-520,10)],'#22222e',20,3);g.pop();zeb(g,860,1010,.85,ng,'n',(-.4,0),sin(t*4)*.03,bl=bl,body=False)
            q=(t/d)*1.0;ba(g,200+q*330,1085,.66,0,'smile',(.6,0),walk=t*8);person(g,60+q*330,1090,.56,0,who='nu',shirt='#4aa89a',helmet=False,walk=t*10,mood='smile')
            title(g,'LƯNG TÔI',t,'#fff',310,120,14);title(g,'ĐỂ ĐI BỘ!',max(0,t-d*.3),'#ffd83a',440,120,14)
        elif n=='nolight':
            stripes(g);zeb(g,840,900,.8,0,'angry',(-.9,.2),bl=bl);person(g,360,1490,1.55,te,mood='n',lk=(sin(t*3)*.8,-.6),lh=(-150,-20),rh=(150,-20),bl=bl);title(g,'ĐÈN ĐỎ ĐÂU?',t,'#fff',320,116,14)
        elif n=='cry':
            stripes(g);zeb(g,540,880,1.45,ng,'sad',(0,-.4),sin(t*10)*.03,la=(-170,180),ra=(170,180),tears=t+.3);title(g,'3 NĂM MỚI CÓ NGƯỜI!',t,'#ffd83a',310,88,14)
        else:
            stripes(g);zeb(g,540,900,1.4,ng,'smile' if ng<.1 else 'n',(0,0),sin(t*6)*.05,la=(-230,40),ra=(230,40),bl=bl);[star(g,540+cos(i*1.05+t)*430,820+sin(i*1.05+t)*360,30,rot=t*2) for i in range(6)];title(g,'LƯNG VÀNG LÀNG ĐI BỘ',t,'#ffd83a',300,84,14)
        g.pop()
    elif n=='rule':
        rays(g,t,'#1b8a5a','#2aa870');title(g,'KHÔNG CÓ ĐÈN ĐỎ',t,'#fff',285,96,14);title(g,'VẪN PHẢI NHƯỜNG!',max(0,t-.4),'#ffd83a',405,100,14)
        for i,(s_,a,c) in enumerate((('Thấy vạch: đi chậm lại',.42,'#e88a0a'),('Có người qua: dừng xe',.72,'#e8263c'))):
            if t>d*a:k=back((t-d*a)/.28);g.push(540,550+i*160,0,k);g.box(-450,-66,900,132,36,'#ffffff',7,soft=False);g.ell(-380,0,44,44,c,5);g.tx('!',-380,28,74,'#fff',F3);g.tx(s_,-310,22,62,'#2a2040',al='l',maxw=730);g.pop()
        zeb(g,290,1050,.92,ng,'n',(.5,-.4),sin(t*5)*.03,ra=(230,90+sin(t*9)*30),bl=bl);person(g,800,1440,1.05,0,mood='n',lk=(-.6,-.5),bl=bl)
    elif n=='ask':
        side(g,1500,t);g.push(540,1000,0,1.4);g.c.translate(-450,-950);ride(g,450,te,0,'sad',lk=(.7,-.5),bl=bl,sweat=t);g.pop();title(g,'PHẠT BAO NHIÊU?',t,'#ffd83a',310,104,14)
    elif n in('fine','pts','car','ped'):
        rays(g,t,*{'fine':('#2a7a4a','#389a60'),'pts':('#a81a3a','#c83450'),'car':('#c8561a','#e07030'),'ped':('#1b5a9a','#2a74ba')}[n])
        a={'fine':('XE MÁY RẼ KHÔNG NHƯỜNG','người đi bộ qua đường ở vạch','1–2 CỦ','NGHỊ ĐỊNH 168/2024'),'pts':('XE MÁY RẼ KHÔNG NHƯỜNG','ngoài tiền phạt, còn bị','TRỪ 2 ĐIỂM','TRÊN BẰNG LÁI'),'car':('Ô TÔ RẼ KHÔNG NHƯỜNG','người đi bộ qua đường ở vạch','4–6 CỦ','NGHỊ ĐỊNH 168/2024'),'ped':('ĐI BỘ QUA ĐƯỜNG SAI CHỖ','không đúng nơi quy định','150–250K','HÃY ĐI ĐÚNG VẠCH')}[n]
        panel(g,t,*a,d*.62,{'fine':'#0e4a28','pts':'#5a0a1e','car':'#8a3208','ped':'#0e3260'}[n],540)
        if n=='ped':zeb(g,280,1050,.85,ng,'n',(.6,-.3),sin(t*5)*.03,ra=(230,100+sin(t*9)*30),bl=bl);person(g,790,1440,1.0,0,who='nu',helmet=False,shirt='#4aa89a',mood='shock',lk=(-.4,-.6),lh=(-122,-170),rh=(122,-170))
        else:
            nhom(g,270,1090,.78,nh,'angry' if n=='pts' else 'n',(.6,-.4),sin(t*4)*.03,ra=(230,20+sin(t*9)*30),bl=bl,t=t)
            if n=='car':
                g.push(760,1430,0,.78);g.blob([(-190,-190),(-130,-330),(110,-330),(190,-190)],'#5a8ae0',7);g.box(-112,-306,106,110,16,'#a8dcf2',5);g.box(14,-306,120,110,16,'#a8dcf2',5);g.c.save();g.c.rectangle(14,-302,120,102);g.c.clip();head(g,70,-236,.5,0,mood='shock',lk=(-.5,-.6),helmet=False);g.c.restore();g.box(-300,-200,600,140,50,'#5a8ae0',7);g.ell(292,-140,16,26,'#fff9d0',4);wheel(g,-180,-56,60,0);wheel(g,180,-56,60,0);g.pop()
            else:person(g,780,1440,1.05,0,mood='shock' if n=='fine' else 'sad',lk=(-.3,-.8),lh=(-122,-170),rh=(122,-170),sweat=t)
    elif n=='stop':
        side(g,900,t,560);q=ease(t/(d*.6));x=150+q*200;lk=(cos(t*4)*.9,0) if d*.25<t<d*.7 else(.8,0);ride(g,x,0,t*6*(1-q),'n' if t<d*.72 else 'smile',lk=lk,s=1.05,y=1340);ba(g,920,1330,1.0,0,'n' if t<d*.72 else 'smile',(-.8,0),bl,flip=-1)
        a,b=int(t/(d/3)),t%(d/3);a=min(a,2);title(g,('ĐI CHẬM LẠI…','NHÌN HAI BÊN…','DỪNG RỒI!!!')[a],b if t<d*.99 else 1,'#ffd83a' if a<2 else '#4af08a',400,110,15);scope(g,t)
    elif n in('thanks','where','wallet','mine'):
        g.lin(0,0,0,H,(0,'#ffd0a8'),(1,'#fff0d0'));g.c.paint();g.glow(540,800,700,'#ffffff',.7);g.c.rectangle(0,1380,W,H);g.col('#b8a898');g.c.fill()
        if n=='thanks':ba(g,520,1560,2.4,bc,'smile' if bc<.1 else 'n',(.2,-.1),bl);tag(g,'40 PHÚT',820,430,'#c8561a',max(0,t-d*.45),84) if t>d*.45 else None
        elif n=='where':person(g,300,1540,1.5,te,mood='shock' if te<.1 else 'n',lk=(.8,.1),bl=bl);ba(g,800,1530,1.3,0,'smile',(-.6,-.3),bl,flip=-1)
        elif n=='wallet':
            ba(g,300,1560,1.75,bc,'n',(.6,-.2),bl,rh=(170,-300),cane=0,wal=1);k=back(t/.3);g.push(745,640,0,k);[cloud(g,0,0,2.9)];g.pop()
            if t>.2:g.c.save();g.c.translate(725,650);x=-150+((t*260)%420);bike(g,x*.5,60,.4,T*20,'#e8453c',rider=rider(g,0,'teo',mood='sly',lk=(.8,0)));q=clamp((t-d*.5)/.6);purse(g,-90,-40+q*110-60*sin(q*pi),.36);g.c.restore()
        else:
            person(g,540,1680,1.9,te,mood='sad',lk=(.2,.7),lh=(-60,0),rh=(60,0),bl=bl);purse(g,560,1240,1.15);g.tx('TÈO',540,1250,60,'#ffe0b0')
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#8a4a6a'));g.c.paint();r=random.Random(8);[g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i)) for i in range(44)]
        g.glow(540,900,600,'#ffc0a0',.4);[g.poly([(40+i*175,1270),(150+i*175,1270),(130+i*175,1400),(0+i*175,1400)],'#e8e4f4',0,soft=False) for i in range(6)]
        q=ease(t/d);ba(g,140+q*600,1340,1.35,0,'smile',(.5,-.1),walk=t*4.5)
        title(g,'ANH: VÀI GIÂY',t,'#fff',330,96,14);title(g,'BÀ: CẢ QUÃNG ĐƯỜNG',max(0,t-d*.4),'#ffd83a',460,88,14) if t>d*.4 else None
    elif n in('sorry','return'):
        zebroad(g,t);stripes(g,1010,1700,540,330,560,7);q=t/d
        dr=1 if n=='sorry' else -1;x=(300+q*220) if dr>0 else(760-q*220);w=t*7
        ba(g,x+dr*190,1500,1.35,bc,'smile' if bc<.1 else 'n',(-.5*dr if n=='sorry' else .7,-.2),bl,flip=dr,walk=w,cane=1);person(g,x-dr*60,1500,1.3,te,mood='n' if te else('smile' if n=='sorry' else 'shock'),lk=(.7*dr,.1),walk=w,lh=(-90,40),rh=(95*dr,40),bl=bl)
        heart(g,540,560-((t*.5)%1)*120,1.8,hx('#ff5a7a',1-((t*.5)%1)*.8),0) if n=='sorry' else title(g,'QUAY LẠI!',t,'#ffd83a',330,140,16)
    elif n=='all':
        zebroad(g,t);stripes(g,1010,1700,540,330,560,7)
        for i,(x,y,s_,c) in enumerate(((160,1230,.52,'#36b86a'),(130,1420,.66,'#8a5ae0'))):ride(g,x,0,0,'smile',s=s_,y=y,col=c,lk=(.5,0),who='nu' if i else 'teo')
        for i,(x,y,s_,c) in enumerate(((930,1230,.52,'#ffb52e'),(960,1430,.66,'#5a8ae0'))):g.push(x,y);g.c.scale(-1,1);bike(g,0,0,s_,0,c,rider=rider(g,0,'nu' if i==0 else 'teo',mood='smile',lk=(.5,0)));g.pop()
        ba(g,600,1500,1.1,0,'smile',(-.2,-.2),bl,walk=t*6);person(g,450,1500,1.05,0,mood='smile',lk=(.5,0),walk=t*6)
        nhom(g,540,590,.62,nh,'smile' if nh<.1 else 'n',(0,.6),sin(t*8)*.05,la=(-230,-20),ra=(230,-20),bl=bl,t=t);r=random.Random(3)
        for i in range(30):q=(t*.4+r.random())%1;g.push(r.random()*W,-40+q*1300,q*9+i);g.box(-12,-7,24,14,2,['#ffd83a','#ff5a8a','#4ad07a','#5ab0ff'][i%4],0);g.pop()
        title(g,'TUYỆT ĐẸP!',t,'#ffd83a',300,130,15)
    elif n=='twenty':
        rays(g,t,'#ff9d2e','#ffc23e');person(g,540,1640,1.7,te,mood='sad' if te<.1 else 'n',lk=(.2,.5),lh=(-90,-20),rh=(90,-20),bl=bl,sweat=t);purse(g,540,1240,1.25,back(t/.4)*1.0+.001,t);title(g,'CÓ 20 NGHÌN?!',t,'#fff',310,124,15)
    elif n=='cta':
        rays(g,t,'#1b7a4a','#2a9860');title(g,'THẤY VẠCH?',t,'#fff',285,124,14);title(g,'NHƯỜNG NHÉ!',max(0,t-.6),'#ffd83a',430,132,15)
        nhom(g,310,880,.95,nh,'smile' if nh<.1 else 'n',(.2,0),sin(t*4)*.03,ra=(230,0+sin(t*8)*30),bl=bl,t=t);zeb(g,790,1000,.85,0,'smile',(0,0),sin(t*6)*.05,ra=(200,20+sin(t*9)*40))
        if t>2.2:tag(g,'GỬI NGƯỜI HAY PHÓNG QUA VẠCH',540,580,'#e0522a',t-2.2,48)
def sfx(s):
    A=s.A;d=lambda k:s.at[k][1];np=s.np
    def drum(v=(150,110,150,190)):return np.concatenate([s.sw(f,f*.6,.16) for f in v])
    A('hook',.02,drum(),.4);A('hook',.4,s.pop(),.3);A('bush',.05,s.whoosh(.6,1500,6000),.2);[A('bush',.5+k*.4,s.pop(),.28) for k in range(3)];A('granny',.03,s.shutter(),.35);A('granny',d('granny')*.35,s.ding(1318),.2);A('herd',0,s.motor(d('herd'),90,130),.32);A('herd',0,s.bp(s.R.normal(size=int(d('herd')*s.sr)),60,260),.5)
    A('please',.03,s.pop(),.25);A('rush',0,s.motor(d('rush'),110,200),.28);A('rush',.2,s.horn(.35),.18);A('zebra',.1,s.boing(),.35);A('back',.05,s.pop(),.2);A('nolight',.05,s.sw(400,900,.2),.2);A('rule',.03,s.thud(),.35);[A('rule',d('rule')*a,s.ding(1046+200*i),.22) for i,a in enumerate((.42,.72))];A('ask',.05,s.sw(400,900,.2),.2)
    for n in('fine','pts','car','ped'):A(n,.05,s.thud(),.5);[A(n,.9+k*.16,s.coin(),.11) for k in range(4)];A(n,d(n)*.62,s.pop(),.25)
    A('wild',.02,drum(),.35);A('stop',0,s.motor(d('stop')*.6,120,50),.2);[A('stop',d('stop')*k/3,s.beep(900+200*k,.1),.15) for k in range(3)];A('stop',d('stop')*.68,s.up(),.25);A('cry',.05,s.down(),.25);A('thanks',d('thanks')*.45,s.ding(1046),.15);A('wallet',.2,s.pop(),.2);A('wallet',d('wallet')*.5+.4,s.thud(),.3);A('mine',.05,s.ding(700,1),.18)
    [A('heart',.3+k*.95,s.sw(90,50,.16),.4) for k in range(5)];A('all',.03,s.up(),.28);A('twenty',.1,s.down(),.25);A('return',.05,s.boing(),.3);A('proud',.03,s.up(),.25);A('cta',.02,drum(),.35);A('cta',2.2,s.pop(),.3)
