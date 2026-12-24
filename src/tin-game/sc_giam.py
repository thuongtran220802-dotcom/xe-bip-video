from rb16 import *
HEAD='TIN NÓNG ROBLOX'
SG='Roblox, báo cáo quý 3/2026 (GamesBeat)'
SRC={'hook':SG,'para':SG,'bar1':SG,'bar2':SG,'city':'Tạp chí Quản lý nhà nước','clock':'GGRecon 2/11/2026','up':SG,'rocket':SG,'age':'GGRecon 2/11/2026','chat':'Roblox, 16/6/2026','scan':'Roblox, 16/6/2026','gate1':'Wikipedia, Censorship of Roblox','gate2':'Wikipedia, Censorship of Roblox','drip':'Gaming.net 30/10/2026','belt':'Gaming.net 30/10/2026','stack':SG,'loss':SG,'grid':SG,'type':'Roblox, 8/12/2026','flood':'Roblox, 8/12/2026','queue':'Roblox, 8/12/2026','ages1':'Roblox, 16/6/2026','ages2':'Roblox, 16/6/2026','control':'Roblox, 16/6/2026','vn':'Phúc Anh, Hoàng Hà Mobile','line':'Oppenheimer, dẫn lại bởi EBC 22/12/2026'}
SHAKE={'bar2':.9,'gate1':.3,'stop':.1,'boss':.8,'chat':.9}
SOFT=()
COVER=('MẤT 14','TRIỆU!','NGƯỜI CHƠI ĐI ĐÂU?')
R0=random.Random(11);PTS=[(300+R0.random()*1320,640+R0.random()*170) for _ in range(46)]
def num(g,a,b,q,x,y,s,c='#fff'):g.tx(f'{a+(b-a)*q:.0f} TRIỆU',x,y,s,c,F3,12)
def appgame(g,x,y,s,i,rot=0):
    g.push(x,y,rot,s);c=JC[i%6];g.box(-70,-50,140,100,18,c,5);k=i%4
    if k==0:g.poly([(-50,34),(-10,-20),(14,10),(30,-10),(54,34)],li(c,.55),0)
    elif k==1:[g.box(-46+j*34,20-j*22,28,18+j*22,4,li(c,.6),0) for j in range(3)]
    elif k==2:star(g,0,2,32,li(c,.6),0)
    else:g.ell(0,2,28,28,li(c,.6),0)
    g.pop()
def boat(g,x,y,t):
    y+=sin(t*2)*10;g.push(x,y,sin(t*1.6)*.03);g.blob([(-190,-30),(-150,50),(0,72),(150,50),(200,-40),(0,-14)],'#c9733a',7);g.pop();return y
def sea(g,t,y=690,c='#2b8fd8'):
    for j,(dy,a) in enumerate(((0,.95),(70,.9),(150,.95))):
        g.c.new_path();g.c.move_to(0,H)
        for x in range(0,W+41,40):g.c.line_to(x,y+dy+sin(x*.012+t*(1.6+j*.5)+j)*13)
        g.c.line_to(W,H);g.c.close_path();g.col(mix(c,'#0f3f8a',j*.3)[:3],a);g.c.fill()
def draw(g,n,t,d,T,o):
    nu,te,ba=o('nu'),o('teo'),o('bam');bl=1 if T%3.1<.12 else 0
    if n=='hook':
        world(g,t,t*60,1);y=island(g,960,820,1500,t,1);q=clamp((t-.5)/(d*.62))
        for i,(x,yy) in enumerate(PTS):
            z=clamp((t-.5-i*.045)/1.1) if i%3!=1 else 0;jelly(g,x+z*z*(900 if x>960 else -900),yy-30-z*900-abs(sin(t*6+i))*12*(z==0),.62*(1-z*.35),JC[i%6],t,'shock',seed=i,arm=1)
        big(g,'HỤT 14 TRIỆU',960,250,170,t-.15,'#ffd83a',18);big(g,'NGƯỜI CHƠI MỖI NGÀY',960,400,84,t-.5,'#ffffff',12)
    elif n=='nephew':
        room(g,t);g.blob([(1120,860),(1110,560),(1200,470),(1480,470),(1560,560),(1560,860)],'#4a78d8',8);g.box(1090,690,500,150,40,'#5f8cf0',8)
        g.push(1340,700,0,1);head(g,0,-150,1.0,.3*abs(sin(t*3)),lk=(cos(t*9)*.4,.8),mood='shock',helmet=False);g.blob([(-70,-50),(70,-50),(90,60),(-90,60)],'#36b86a',6);limb(g,(-60,-20),(-40,50),10,'#36b86a',26);limb(g,(60,-20),(40,50),-10,'#36b86a',26);g.box(-74,22,148,76,14,'#20243a',6);g.pop()
        g.glow(1340,640,330,['#4fc3ff','#ff7a90','#5fdc8a'][int(t*7)%3],.4);g.tx('Thêm 5 phút nữa thôi!',1340,400,52,'#fff',F1,9)
        teo(g,620,1010,1.55,te,t,mood='shock' if te<.15 else 'n',lk=(.9,-.1),rh=(185,-60+sin(t*8)*10),lh=(-90,40))
    elif n=='para':
        sun(g,t,'#5a35d8','#7450ee');pad(g,960,560+sin(t*5)*12,1.75,ba,'shock' if t<.6 else 'sly',(sin(t*2)*.8,0),t,la=(-250,-90),ra=(250,-90))
        k=back((t-.9)/.3) if t>.9 else 0
        if k:arrow(g,330,430+sin(t*5)*18,1.35*k,False,'#ff4a5a');big(g,'NGƯỜI CHƠI',330,680,74,t-.9,'#fff',11)
        k=back((t-2.1)/.3) if t>2.1 else 0
        if k:arrow(g,1590,430-sin(t*5)*18,1.35*k,True,'#3fd07a');big(g,'DOANH THU',1590,680,74,t-2.1,'#fff',11)
    elif n=='boxes':
        sun(g,t,'#2a2f8a','#3a42ae')
        for i in range(3):
            k=back((t-i*.35)/.35) if t>i*.35 else 0;x=440+i*520;j=sin(t*20+i)*.03*(i==2 and t>2.4)
            if i==2 and t>2.2:g.glow(x,540,420,'#ffe25a',.75)
            g.push(x,570,j,k*(1.12 if i==2 and t>2.4 else 1));c=['#ff5a7a','#4fb0ff','#ffb52e'][i];g.shadow(0,170,230,26);g.box(-160,-90,320,250,24,c,8);g.box(-185,-150,370,72,18,li(c,.25),8);g.box(-28,-150,56,310,4,'#ffffff',0);g.tx('?',0,90,210,'#fff',F3,12);g.pop()
        if t>2.4:big(g,'NHÀ CÓ TRẺ CON',1480,250,74,t-2.4,'#ffd83a',12,rot=.04)
    elif n in('bar1','bar2'):
        def fn():
            g.lin(0,0,0,640,(0,'#fff6df'),(1,'#ffe2b0'));g.c.paint();g.ln([(80,560),(1010,560)],'#5a3a50',9)
            q=ease(t/1.1) if n=='bar1' else 1;h1=400*q;g.box(190,560-h1,240,h1,14,'#4fa8f0',7);g.tx('Quý 3/2025',310,612,42,'#5a3a50')
            for i in range(4):jelly(g,230+i*54,556-h1,.44,JC[i],t,'smile',seed=i,arm=1)
            if q>.15:g.tx(f'{152*q:.0f} triệu',310,440-h1 if h1<330 else 90,66,'#1b5fa8',F1,7,'#fff')
            if n=='bar2':
                z=ease(t/.9);h2=400-(400-363)*clamp((t-.9)/.4) if t>.9 else 400*z;g.box(650,560-h2,240,h2,14,'#ff6a6a',7);g.tx('Quý 3/2026',770,612,42,'#5a3a50')
                for i in range(4):
                    f=clamp((t-1.0-i*.1)/.8) if i>1 else 0;jelly(g,690+i*54+f*160,556-h2+f*f*560-f*180,.44,JC[i+2],t,'shock',seed=i,arm=1)
                g.tx(f'{152-14*clamp((t-.9)/.6):.0f} triệu',770,130,66,'#c8203c',F1,7,'#fff')
                if t>1.9:pill(g,'−9%',930,300,'#e8263c',t-1.9,96,rot=.14)
        studio(g,t,nu,fn,'n' if nu else 'smile' if n=='bar1' else 'shock',(.8,-.1),1)
    elif n=='city':
        world(g,t);r=random.Random(6)
        for i in range(17):
            h=190+r.random()*360;x=i*118-30
            if i==8:h=560
            g.box(x,860-h,104,h+20,8,['#ffb27a','#8ac8ff','#ffd66a','#c0a8ff','#8fe0b0'][i%5],5)
            for a in range(2):
                for b in range(int(h//70)):g.box(x+16+a*42,880-h+b*66,30,38,4,'#fff7d8',2,soft=False)
            jelly(g,x+52,860-h+4,.5,JC[i%6],t,'smile',seed=i,arm=1)
        g.c.rectangle(0,850,W,230);g.col('#6a7088');g.c.fill()
        teo(g,960,1090,1.35,te,t,mood='shock',lk=(sin(t*2),-.6),lh=(-165,-160),rh=(165,-160));big(g,'≈ 14 TRIỆU DÂN',960,185,120,t-.3,'#ffd83a',15)
    elif n=='clock':
        sun(g,t,'#1f7fae','#2b95c8');g.push(470,480,0,back(t/.35));g.ell(0,0,270,270,'#ffffff',14);[g.ln([(cos(i*pi/6)*220,sin(i*pi/6)*220),(cos(i*pi/6)*246,sin(i*pi/6)*246)],'#2a2040',10) for i in range(12)]
        a=-pi/2-ease(t/1.6)*4;g.ln([(0,0),(cos(a)*190,sin(a)*190)],'#2a2040',16);g.ln([(0,0),(cos(a/12-1)*120,sin(a/12-1)*120)],'#e8263c',20);g.ell(0,0,20,20,'#2a2040',0);g.pop()
        pill(g,'GIỜ CHƠI −15%',470,800,'#e8263c',t-.6,70)
        z=ease((t-2.2)/.5)
        if t>2.2:paper(g,1330,480+(1-z)*700,1.15,.05+(1-z)*3,'LẦN ĐẦU TIÊN!','Người chơi giảm so với năm trước')
        if t>2.0:pad(g,1330,820+(1-z)*400,.7,ba,'n',(0,-.8),t,legs=False)
    elif n=='grave':
        world(g,t,0,1);g.box(0,800,W,300,0,'#4a7a50',0);g.shadow(1180,815,250,34);g.blob([(1000,815),(1000,440),(1060,350),(1180,320),(1300,350),(1360,440),(1360,815)],'#b8bccb',8);g.tx('RIP?',1180,500,110,'#5a5e72',F1);g.box(1095,560,170,96,40,'#8a8fa5',5);g.ell(1230,608,14,14,'#5a5e72',0);g.box(1118,600,46,14,3,'#5a5e72',0)
        teo(g,620,1000,1.45,te,t,mood='sad',lk=(.8,.1),rh=(120,-30),lh=(-80,40))
        hx0,hy=620+174,1000-1.45*280
        for i,(dx,dy) in enumerate(((-30,-54),(4,-80),(38,-54))):g.ln([(hx0,hy),(hx0+dx,hy+dy)],'#3a9a4a',8);g.ell(hx0+dx,hy+dy,26,26,['#ff7a90','#ffd83a','#ffffff'][i],4)
        if t>.7:z=back((t-.7)/.3);pad(g,1560,700+(1-z)*300,1.0,0,'angry',(-.9,0),t,la=(-120,120),ra=(120,120))
        for i in range(3):q=(t*.35+i/3)%1;g.blob([(300+i*560-q*80,250+q*400),(320+i*560-q*80,240+q*400),(330+i*560-q*80,262+q*400)],'#ffb24a',2)
    elif n=='up':
        world(g,t);y=island(g,960,840,1300,0);b=abs(sin(t*3.4));g.box(700,770,520,40,20,'#e8263c',7);[g.ln([(720+i*160,800),(720+i*160,846)],'#5a6070',12) for i in range(4)]
        for i in range(4):jelly(g,[420,520,1400,1500][i],y,.8,JC[i],t,'smile',seed=i,arm=1)
        pad(g,960,570-b*230,1.35,ba,'n' if ba else 'smile',(0,.3),t,rot=sin(t*3.4)*.12,la=(-210,-140*b),ra=(210,-140*b))
        if t>2:pill(g,'SO VỚI QUÝ TRƯỚC: +12%',960,190,'#1fae5a',t-2,82)
    elif n in('m1','m2','m3'):
        k=int(n[1]);mystery(g,t,k,['VÌ SAO NGƯỜI CHƠI GIẢM?','ÍT NGƯỜI CHƠI, SAO TIỀN VẪN TĂNG?','DÀNH CHO NHÀ CÓ TRẺ CON'][k-1],[('#d83a5a','#ee5272'),('#2a7ad8','#3f92f0'),('#e08a10','#f5a42a')][k-1]);
        if k==2 and t>1.1:
            for i in range(14):q=(t*.9+i/14)%1;coin(g,960+cos(i*2.4)*q*760,520+sin(i*2.4)*q*340-120*sin(q*pi),34,t+i)
        pad(g,1640,820,.8,0,'shock',(-.8,-.4),t) if k<3 else jelly(g,1640,860,1.3,'#4fc3ff',t,'smile',arm=1)
        jelly(g,290,860,1.3,JC[k],t,'shock',lk=(.8,-.4),arm=1)
    elif n=='rocket':
        bgl(g,(0,'#141a4a'),(1,'#5a4ab8'));r=random.Random(2);[g.ell(r.random()*W,r.random()*800,3,3,'#ffffff',0,soft=False,al=.5+.4*sin(t*3+i)) for i in range(70)]
        g.ln([(140,850),(1780,850)],'#ffffff',8)
        def rk(x,h,s,c,lb,q):
            y=850-h*q;[g.ell(x+sin(i*3+t*20)*14*s,y+70*s+i*26*s,(34-i*3)*s,(30-i*3)*s,['#ffd83a','#ff9a2e','#ff5a3c'][i%3],0,soft=False,al=.9) for i in range(8 if h>300 else 5)]
            g.push(x,y,sin(t*14)*.02,s);g.poly([(-70,60),(-120,120),(-50,90)],dk(c,.2),6);g.poly([(70,60),(120,120),(50,90)],dk(c,.2),6);g.blob([(-70,60),(-74,-60),(0,-190),(74,-60),(70,60),(0,84)],c,7);g.ell(0,-50,38,38,'#a8e4ff',6);g.pop();g.tx(lb,x,902,46,'#fff',F1,7)
        rk(620,560,1.25,'#ff5a6a','NĂM NGOÁI',ease(t/1.2));rk(1330,330,1.0,'#4fb0ff','NĂM NAY',ease((t-1.2)/1.0));z=clamp((t-2.3)/.5)
        if z:g.c.set_dash([24,18]);g.ln([(620,290),(620+900*z,290)],'#ffd83a',8);g.c.set_dash([]);big(g,'HỤT!',1330,360,90,t-2.7,'#ffd83a',11)
    elif n=='pho':
        for j in range(2):
            q=ease((t-j*2.1)/.4) if j else 1
            if q<=0:continue
            g.c.save();g.c.rectangle(j*960,0,960,H);g.c.clip();g.lin(0,0,0,H,(0,['#ffcf6a','#9ad4f0'][j]),(1,['#ff9a5a','#d8ecf5'][j]));g.c.paint();cx=480+j*960
            g.c.rectangle(j*960,820,960,260);g.col('#8a7a80');g.c.fill();g.box(cx-330,300,660,530,14,'#fff1d6',8);g.box(cx-250,520,240,310,8,'#7a4a2a',6);g.box(cx+30,520,240,180,8,'#ffdf8a',6)
            for i in range(9):g.poly([(cx-350+i*78,430),(cx-272+i*78,430),(cx-262+i*78,505),(cx-346+i*78,505)],'#e8453c' if i%2 else '#fff6e6',4)
            g.box(cx-220,250,440,130,20,'#d8263c',8);g.tx('PHỞ BẤM',cx,340,84,'#ffd83a')
            [g.ell(cx-60+i*50,560-((t*60+i*30)%90),18,14,'#ffffff',0,soft=False,al=.4) for i in range(3)]
            m=13 if j==0 else 5
            for i in range(m):jelly(g,cx-400+(i%7)*(130 if j==0 else 190)+(i//7)*60,900+(i//7)*70-abs(sin(t*(7 if j==0 else 3)+i))*18,.95,JC[i%6],t,'smile',seed=i,arm=1 if j==0 else 0)
            pill(g,['KHAI TRƯƠNG','HÔM SAU'][j],cx,165,['#e8263c','#2f6fd0'][j],t-j*2.1-.1,72);g.c.restore()
        g.ln([(960,0),(960,H)],'#ffffff',14)
        if t>4.2:pad(g,960,760,1.0,ba,'sly',(sin(t*3),0),t,la=(-190,-60),ra=(190,-60))
    elif n=='age':
        def fn():
            g.lin(0,0,0,640,(0,'#ffe0f0'),(1,'#ffc2dc'));g.c.paint();jelly(g,540,500,2.6,'#4fc3ff',t,'shock',lk=(sin(t*4),0));mx=540+cos(t*1.6)*170;my=330+sin(t*2.1)*70
            g.ln([(mx+96,my+96),(mx+210,my+210)],'#8a5230',34,6);g.ell(mx,my,136,136,'#ffffff',0,soft=False,al=.35);g.c.new_path();g.c.arc(mx,my,136,0,2*pi);g.col('#5a3a70');g.c.set_line_width(20);g.c.stroke()
            pill(g,'MẤY TUỔI RỒI?',540,110,'#e8263c',t-.9,76)
        studio(g,t,nu,fn,'n' if nu else 'sly',(.8,0),1)
    elif n=='chat':
        sun(g,t,'#2f9a8a','#3fb3a2');jelly(g,430,860,2.3,'#ff7a90',t,'n' if t<1 else 'sad',lk=(.8,-.2),arm=1);jelly(g,1490,860,2.3,'#ffc13a',t,'n' if t<1 else 'sad',lk=(-.8,-.2),arm=1)
        for x,s,tl in((620,'Đi obby không?',(-120,190)),(1300,'Đi luôn!',(120,190))):bubble(g,x,360,500,170,back((t-.1*(x>900))/.3),tl);g.tx(s,0,20,58,'#3a2a5a',F1,maxw=440);g.pop()
        if t>.9:z=1-clamp((t-.9)/.16);lock(g,960,470-z*600,3.6,1);big(g,'CHƯA KIỂM TRA TUỔI = KHÓA CHAT',960,170,76,t-1.1,'#ffd83a',12,1700)
    elif n=='beard':
        room(g,t);teo(g,480,1010,1.5,te,t,mood='sly' if te<.2 else 'n',lk=(.9,.1),rh=(170,-70))
        def dis(g):
            g.ln([(-46,-60),(46,-60)],'#1a1420',7);[g.box(sx*24-20,-74,40,28,9,'#1a1420',0) for sx in(-1,1)];g.blob([(-34,-40),(0,-48),(34,-40),(50,-28),(20,-32),(0,-36),(-20,-32),(-50,-28)],'#3a2418',3);g.blob([(-40,-112),(-30,-160),(30,-160),(40,-112)],'#2a2a3a',4);g.box(-60,-118,120,14,6,'#2a2a3a',4)
        jelly(g,1330,880,2.9,'#5fdc8a',t,'n',hat=dis);bubble(g,1330,310,720,170,back((t-1.2)/.3) if t>1.2 else 0,(0,170));g.tx('Cháu 35 tuổi ạ!',0,24,84,'#2a2040');g.pop()
    elif n=='scan':
        bgl(g,(0,'#0f1f3f'),(1,'#1f4f7f'));f=clamp((t-1.4)/.7)
        def dis(g):
            g.push(0,f*f*170,f*2);g.blob([(-34,-40),(0,-48),(34,-40),(50,-28),(20,-32),(0,-36),(-20,-32),(-50,-28)],'#3a2418',3);g.pop()
            if f<.6:g.push(0,-f*200,-f);g.blob([(-40,-112),(-30,-160),(30,-160),(40,-112)],'#2a2a3a',4);g.box(-60,-118,120,14,6,'#2a2a3a',4);g.pop()
        jelly(g,760,850,3.4,'#5fdc8a',t,'shock',lk=(.3,-.3),hat=dis)
        for sx in(-1,1):
            for sy in(-1,1):g.ln([(760+sx*330,590+sy*300-sy*90),(760+sx*330,590+sy*300),(760+sx*330-sx*90,590+sy*300)],'#3df0c0',14)
        sy=590+sin(t*4)*270;g.glow(760,sy,300,'#3df0c0',.3);g.ln([(440,sy),(1080,sy)],'#3df0c0',9);pad(g,1470,640,1.35,ba,'sly',(-.9,0),t,la=(-260,-20),ra=(190,-60))
        if t>1.6:pill(g,'HẾT ĐƯỜNG CHỐI!',1330,230,'#e8263c',t-1.6,84)
    elif n in('gate0','gate1'):
        world(g,t);g.box(0,820,W,300,0,'#d8b98a',0);N_=['THỔ NHĨ KỲ','QATAR','IRAQ','AI CẬP'];tt=[.0,.9,1.4,2.0]
        for i in range(4):q=0 if n=='gate0' else ease((t-tt[i])/.22);door(g,300+i*440,840,300,400,q,N_[i],['#e8453c','#a03a6a','#3a8a5a','#d88a1e'][i],t+i,['8/2024','8/2025','10/2025','2/2026'][i] if q>.9 else None)
        if n=='gate0':big(g,'ĐÓNG CỬA?',960,170,120,t-.3,'#ff4a5a',15)
    elif n=='gate2':
        world(g,t);g.box(0,820,W,300,0,'#d8b98a',0);q=ease((t-.5)/.25)*(1-ease((t-2.6)/.5));door(g,960,850,460,480,q,'NGA','#3a6ad8',t)
        if t<2.6:pill(g,'CHẶN 12/2025',420,470,'#e8263c',t-.6,70)
        else:pill(g,'MỞ LẠI 6/2026',420,470,'#1fae5a',t-2.7,70);[star(g,960+cos(i+t*2)*(300+i*14),560+sin(i*1.7+t*2)*280,26,rot=t*3) for i in range(9)]
        pad(g,1560,680,1.25,ba,'smile' if t>2.6 else 'n',(-.9,0),t,la=(-230,-40+sin(t*8)*20))
    elif n=='shop':
        bgl(g,(0,'#ffcf8a'),(1,'#ff9f6a'));g.box(0,850,W,240,0,'#8a7a80',0);q=.5+.5*sin(t*5.2);door(g,1230,870,720,500,q*.92,'TẠP HÓA CHÚ TÈO','#1b8fe8',t)
        teo(g,480,1030,1.5,te,t,mood='smile' if te<.1 else 'n',lk=(.8,0),rh=(190,-120+q*150));g.ln([(480+285,1030-1.5*(270-150*q)+0),(870,870-500+q*440)],'#5a4a5a',8)
    elif n=='wallet':
        sun(g,t,'#2f8a5a','#3aa36c');teo(g,960,1080,1.75,te,t,mood='shock',lk=(sin(t*5),.5),lh=(-60,-10),rh=(60,-10),sweat=t);g.box(890,730,140,104,16,'#7a4a2a',7);g.box(985,765,56,34,10,'#ffd83a',5)
        for i in range(8):q=(t*.55+i/8)%1;bill(g,960+(1 if i%2 else -1)*(110+q*760),740-q*560+sin(q*9)*40,q*6+i,1.7)
    elif n=='drip':
        bgl(g,(0,'#fff0c8'),(1,'#ffd890'));z=clamp(t/d)
        for i in range(27):
            x=810+(i%9)*116;y=250+(i//9)*190;f=clamp(z*30-i);g.box(x-48,y-66,96,132,14,'#ffffff' if f<=0 else '#d8f5e2',5);g.tx(f'T{i+1}',x,y-28,34,'#8a7a90')
            if f>0:coin(g,x,y+22,30*back(f))
        lv=1-z*.8;g.box(250,240,330,520,60,'#e6f6ff',9);g.c.save();g.rr(262,252,306,496,50);g.c.clip();g.c.rectangle(262,748-440*lv,306,500);g.col('#ffc62e');g.c.fill();[coin(g,300+(i%5)*58,752-440*lv+(i//5)*56,30) for i in range(45)];g.c.restore();g.box(225,210,380,56,16,'#5a6a9a',7)
        q=(t*2)%1;coin(g,620+q*170,700-sin(q*pi)*160,30,t);pad(g,415,890,.62,ba,'n',(.8,-.6),t,legs=False);pill(g,'KHOẢNG 27 THÁNG',1270,850,'#e08a00',t-1.4,70)
    elif n=='belt':
        world(g,t);g.box(120,700,1680,66,30,'#4a5068',8);[g.ell(170+i*175,733,24,24,'#9aa4b8',5) for i in range(10)]
        for i in range(8):
            q=(t*.13+i/8)%1;x=230+q*1420;c=q<.55;g.push(x,640-abs(sin(t*9+i))*14,sin(t*9+i)*.08);coin(g,0,0,54);g.pop()
            if c:g.tx('2025',x,560,38,'#b07a10',F1,6,'#fff')
        g.box(1480,330,330,390,24,'#3a8ad8',9);g.tx('DOANH THU',1645,430,52,'#fff',F1,5,maxw=300);g.tx('HÔM NAY',1645,500,52,'#ffd83a',F1,5);g.box(120,390,300,330,24,'#c98a4a',9);g.tx('NẠP TỪ',270,500,54,'#fff',F1,5);g.tx('2025',270,590,84,'#ffd83a',F1,6)
        pad(g,960,390,1.0,ba,'n',(.6,.5),t,la=(-180,60),ra=(200,40+sin(t*7)*20))
    elif n=='stack':
        def fn():
            g.lin(0,0,0,640,(0,'#d8f5e2'),(1,'#a8e0bc'));g.c.paint();q=ease((t-1)/.8)
            for j,(x,m,lb) in enumerate(((330,17,'Quý 3/2025'),(750,17-3*q,'Quý 3/2026'))):
                for i in range(int(m)):g.ell(x+sin(i*2.3)*6,540-i*24,110,30,'#ffc62e',6)
                g.tx(lb,x,612,42,'#2a5a40')
            if q>.3:[coin(g,750+cos(i*1.3)*q*260,150+q*q*330+i*14,32,t+i) for i in range(4)]
            if t>1.8:pill(g,'−12%',930,240,'#e8263c',t-1.8,96,rot=.12)
        studio(g,t,nu,fn,'n',(.8,0),1)
    elif n=='loss':
        def fn():
            g.lin(0,0,0,640,(0,'#3a2a5a'),(1,'#6a3a6a'));g.c.paint()
            for i in range(26):q=(t*.8+i*.137)%1;x=540+((i*97)%300-150);coin(g,x*(1) if q<.5 else 540+(x-540)*1.5,60+q*560,26,t+i)
            g.poly([(330,250),(750,250),(690,560),(390,560)],'#8a93a8',9);[g.ell(430+i*110,520-(i%2)*50,30,24,'#2a1c44',5) for i in range(3)];g.ln([(330,250),(540,110),(750,250)],'#5a6070',10)
            big(g,'LỖ 230 TRIỆU ĐÔ',540,395,86,t-.7,'#ff5a6a',12,900)
        studio(g,t,nu,fn,'sad' if nu<.1 else 'n',(.8,0))
    elif n=='teach':
        room(g,t);teo(g,820,1020,1.55,te,t,mood='smile' if te<.1 else 'n',lk=(.9,-.1),rh=(80,10),lh=(-50,20));g.box(860,600,170,120,10,'#ffffff',6);[g.c.rectangle(880,626+i*26,120,8) or g.col('#8a9ab8') or g.c.fill() for i in range(3)];g.ln([(960,650),(1010+sin(t*16)*14,560)],'#ffb52e',13,4)
        pad(g,1400,640,1.35,0,'sly',(-.9,.1),t,rot=sin(t*3)*.05);[g.tx('?',360+i*110,330-18*sin(t*5+i),120,'#fff',F1,12) for i in range(3)]
    elif n=='ai':
        bgl(g,(0,'#0c1240'),(1,'#3a1a7a'));g.glow(960,470,700,'#4fd0ff',.45);r=random.Random(9);P=[(960+cos(i*.785)*(560+40*sin(t+i)),470+sin(i*.785)*300) for i in range(8)]
        for i,p in enumerate(P):g.ln([(960,470),p],'#4fd0ff',5);q=(t*1.4+i*.2)%1;g.glow(960+(p[0]-960)*q,470+(p[1]-470)*q,34,'#ffffff',1);appgame(g,p[0],p[1],back((t-.1*i)/.3) if t>.1*i else 0,i,sin(t*3+i)*.1)
        g.push(960,480,sin(t*2)*.04,back(t/.35)*1.5);g.ln([(0,-140),(0,-190)],'#9ab0d8',10);g.ell(0,-200,18,18,'#ff5a7a',5);g.box(-150,-140,300,240,60,'#e8f0ff',8);g.box(-116,-100,232,140,40,'#1c2a5a',6);[g.ell(sx*52,-40,26,26 if t%2.7>.14 else 3,'#4ff0ff',0) for sx in(-1,1)];g.ln([(-40,64),(0,76),(40,64)],'#1c2a5a',9);g.pop()
        big(g,'TRÍ TUỆ NHÂN TẠO',960,850-40,100,t-.5,'#4ff0ff',14)
    elif n=='grid':
        sun(g,t,'#2a2470','#3a3390');m=int(ease((t-.6)/2.0)*81)
        for i in range(100):a=i<m;x=480+(i%20)*0;x=150+(i%14)*96 if 0 else 110+(i%10)*104;y=130+(i//10)*70;g.box(x,y,92,58,12,JC[i%6] if a else '#4a4580',4);a and g.ell(x+46,y+29,13,13,'#ffffff',0,soft=False,al=.85)
        big(g,'HƠN',1500,220,80,t-.8,'#fff',11);big(g,'80/100',1500,370,190,t-.9,'#4ff0ff',16);pad(g,1500,670,1.2,ba,'n',(-.9,-.1),t,la=(-230,-60))
    elif n in('type','prompt'):
        tx_=('đảo kẹo bay, có cầu vồng' if n=='type' else 'ông chú trốn sếp, đi câu cá');m=int(clamp((t-.2)/(d*.55))*len(tx_));world(g,t)
        if n=='type':
            q=clamp((t-d*.45)/(d*.4));y=island(g,1330,640,760,t)
            for i in range(9):z=back((q*9-i)/1.2) if q*9>i else 0;z and g.box(1030+i*66,y-(60+(i*53)%150)*z,58,(60+(i*53)%150)*z,10,JC[i%6],5)
            for i in range(6):
                if q>.3:g.c.new_path();g.c.arc(1330,y-20,340-i*22,pi,pi+pi*clamp((q-.3)*2));g.col(JC[i],.8);g.c.set_line_width(20);g.c.stroke()
            if q>.8:[jelly(g,1130+i*200,y-160-abs(sin(t*6+i))*60,.7,JC[i+1],t,'smile',arm=1,seed=i) for i in range(3)]
            pad(g,430,640,1.35,ba,'n',(.9,-.1),t,la=(-150,110+sin(t*24)*14),ra=(150,110+cos(t*24)*14))
        else:g.box(0,820,W,300,0,'#c98a5a',0);teo(g,520,1040,1.5,te,t,mood='sly' if te<.2 else 'n',lk=(.8,.3),lh=(20,40+sin(t*22)*10),rh=(140,40+cos(t*22)*10));g.box(470,800,420,40,12,'#3a4060',6);g.shadow(1330,840,330,24);g.box(1000,330,680,440,30,'#20284a',10);g.ell(1340,560,90+10*sin(t*6),90+10*sin(t*6),'#4ff0ff',0,al=.6);star(g,1340,560,60,'#ffd83a',5,t*2);g.box(1290,770,100,70,8,'#3a4060',6)
        g.box(240,130,1440,120,60,'#ffffff',8,soft=False);g.tx(tx_[:m]+('|' if int(t*4)%2 else ''),300,210,66,'#2a2040',F2,al='l')
    elif n=='flood':
        sun(g,t,'#c23a8a','#d8509e');g.box(180,300,430,480,40,'#e8f0ff',10);g.box(240,370,310,170,24,'#1c2a5a',7);[g.ell(320+i*150,450,28,28,'#4ff0ff',0) for i in range(2)];g.box(540,600,130,110,16,'#8a9ab8',7)
        for i in range(34):q=(t*.42+i/34)%1;appgame(g,640+q*1400,650-sin(q*pi*1.0)*(160+(i*71)%330)+q*q*190,.95,i,q*7+i)
        if t>.9:q=ease((t-.9)/1.3);big(g,f'{1.3*q:.1f} TRIỆU NGƯỜI'.replace('.',','),1200,180,110,t-.9,'#fff',14)
        if t>2.6:q=ease((t-2.6)/1.2);big(g,f'{int(300*q)}.000 TRÒ' if q>.01 else '',1200,330,130,t-2.6,'#ffd83a',15)
    elif n=='queue':
        world(g,t);g.box(0,840,W,300,0,'#d8b98a',0);door(g,400,860,340,430,1-ease((t-.4)/.4),'MỸ','#3a6ad8',t,'12/2026');door(g,1000,860,340,430,.97,'NƯỚC KHÁC','#8a7a9a',t,'2027')
        for i in range(4):jelly(g,1270+i*130,890,1.1,JC[i],t,'n',lk=(-.8,0),seed=i)
        teo(g,1800,1030,1.05,0,t,mood='n',lk=(-.8,0))
        for i in range(3):q=(t*.6+i/3)%1;jelly(g,-60+q*420,890-abs(sin(q*14))*50,1.0,JC[i+3],t,'smile',arm=1,seed=i)
    elif n in('boss','fish'):
        bgl(g,(0,'#ffb27a'),(1,'#ffe6b0'));g.glow(1500,330,300,'#fff3a0',.9);g.ell(1500,330,90,90,'#fff0a0',0);[cloud(g,(i*600+t*20)%2200-150,150+i*70,.9) for i in range(3)];bx=560
        if n=='boss':
            z=back((t-.8)/.5) if t>.8 else 0;yb=1200-z*330;g.push(1330,yb,sin(t*3)*.03,2.0);g.blob([(-130,170),(-110,-20),(0,-70),(110,-20),(130,170)],'#ffffff',5);g.poly([(-16,-60),(16,-60),(24,60),(0,90),(-24,60)],'#d8263c',4);head(g,0,-150,1.05,0,lk=(-.8,.1),mood='angry',helmet=False);g.ln([(-60,-160),(76,-160)],'#2a2040',6);g.pop()
            [limb(g,(1330+sx*190,yb-20),(1330+sx*330,yb-300+sin(t*9)*30),sx*20,'#ffffff',60) for sx in(-1,1)]
        yy=690+sin(t*2)*10;teo(g,bx,yy+60,1.15,te,t,mood='shock' if n=='boss' and t>.8 else 'smile' if te<.1 else 'n',lk=(.9,0),rh=(150,-60),lh=(-60,-10));hx0,hy0=bx+172,yy+60-1.15*310
        g.ln([(hx0,hy0),(hx0+250,hy0-190)],'#8a5230',12,3);fx,fy=(hx0+290,760);g.ln([(hx0+250,hy0-190),(hx0+290,hy0+40),(fx,fy)],'#ffffff',4);boat(g,bx,yy+60,0) if 0 else None
        g.push(bx,yy+40,sin(t*1.6)*.02);g.blob([(-260,-50),(-200,60),(0,90),(200,60),(270,-60),(0,-20)],'#c9733a',8);g.pop();sea(g,t,770)
        if n=='boss':
            if t>1.4:pill(g,'TRÙM CUỐI: SẾP',1330,150,'#e8263c',t-1.4,84)
            pad(g,190,560,.7,ba,'shock',(.9,0),t,legs=False)
        else:
            q=(t*.7)%1;g.push(1000+q*420,800-sin(q*pi)*330,q*3-1.2,1.3);g.blob([(-70,0),(-20,-36),(50,-20),(76,0),(50,20),(-20,36)],'#ff8a5a',6);g.poly([(-60,0),(-110,-34),(-110,34)],'#ff8a5a',6);g.ell(44,-6,8,9,'#1a1020',0);g.pop();big(g,'SUỴT!',1330,240,120,t-1.4,'#ffd83a',14)
    elif n in('ages1','ages2'):
        def fn():
            g.lin(0,0,0,640,(0,'#e0f0ff'),(1,'#b8d8ff'));g.c.paint();DD=[('5–8 tuổi','TẮT SẴN','#ff7a90',150,.95),('9–15 tuổi','MỞ DẦN','#ffb52e',240,1.25),('16+ tuổi','THƯỜNG','#3fc07a',330,1.6)]
            for i,(a,b,c,h,s) in enumerate(DD):
                tt=t-.8 if n=='ages1' and i==0 else(t+9 if i==0 else t-.2-(i-1)*2.4)
                if n=='ages1' and i:tt=-1
                k=back(tt/.35) if tt>0 else 0;x=200+i*340
                if k<=0:g.box(x-140,560-60,280,60,14,'#c8d4ea',5);continue
                g.box(x-140,600-h*k,280,h*k,18,c,7);g.tx(a,x,600-h+68,54,'#fff',F1,6);jelly(g,x,600-h*k+2,s*.95,JC[(i*2+2)%6],t,'smile',arm=1,seed=i);pill(g,'CHAT: '+b,x,560,'#2a2f6a',tt-.5,34)
        studio(g,t,nu,fn,'n' if nu else 'smile',(.8,0),1)
    elif n=='control':
        sun(g,t,'#1f9aae','#2bb0c4')
        def fn():
            for i,(s,c) in enumerate((('Hẹn giờ chơi','#4fa8f0'),('Giới hạn nạp','#ffb52e'),('Chặn từng trò','#ff6a7a'))):
                y=-190+i*170;on=t>.9+i*.75;q=ease((t-.9-i*.75)/.25);g.box(-130,y-58,260,130,22,'#ffffff',4);g.tx(s,0,y-8,34,'#2a2040',F1);g.box(-52,y+12,104,44,22,mix('#c8ccd8',c,q)[:3],4);g.ell(-28+56*q,y+34,18,18,'#ffffff',3)
        phone(g,960,520,1.3,sin(t*2)*.02,fn);jelly(g,1500,880,2.0,'#4fc3ff',t,'smile',lk=(-.8,-.2),arm=1);person(g,430,1040,1.45,0,who='nu',helmet=False,mood='smile',lk=(.9,0),bl=bl,rh=(180,-90+sin(t*6)*14))
        pad(g,1500,360,.95,ba,'n',(-.8,.3),t,legs=False)
    elif n=='vn':
        bgl(g,(0,'#d8263c'),(1,'#f0563c'));[star(g,(i*331+t*30)%2000-40,140+(i*173)%640,26,'#ff8a5a',0,t+i) for i in range(12)]
        g.push(620,500,0,back(t/.35));g.ell(0,0,300,300,'#ffffff',14);q=ease((t-2.4)/2.6);g.c.new_path();g.c.move_to(0,0);g.c.arc(0,0,255,-pi/2,-pi/2+2*pi*max(.001,q));g.c.close_path();g.col('#ffc13a');g.c.fill();g.tx('180',0,40,190,'#d8263c',F3,8,'#fff');g.tx('PHÚT / NGÀY',0,120,56,'#5a2030',F1,6,'#fff');g.pop()
        big(g,'BẢN VIỆT NAM',1330,200,100,t-.4,'#ffd83a',14);pill(g,'DƯỚI 18 TUỔI',1330,340,'#2a2f6a',t-2.6,72);pad(g,1330,630,1.5,ba,'n',(-.7,.1),t,la=(-240,-60),ra=(240,-20))
    elif n=='scam':
        room(g,t);teo(g,560,1020,1.5,te,t,mood='smile' if te<.1 else 'n',lk=(.8,.2),rh=(150,-30))
        def fn():
            for i,(s,c) in enumerate((('Chúc mừng bạn!','#ffffff'),('Tặng ROBUX','#ffe48a'),('MIỄN PHÍ!!!','#ffe48a'),('Gửi mật khẩu','#ffb0b0'),('là có liền','#ffb0b0'))):
                if t>.2+i*.4:g.box(-130,-230+i*98,260,80,20,c,4,soft=False);g.tx(s,0,-180+i*98,34,'#2a2040',F1,maxw=240)
        phone(g,1290,510,1.35,sin(t*24)*.03*(t<2),fn);[star(g,1290+cos(i*.8+t)*(330+20*sin(t*3)),500+sin(i*.8+t)*400,28,rot=t*4) for i in range(8)]
    elif n in('stop','phew'):
        bgl(g,(0,'#2aa0e0'),(1,'#0f3f8a'));[g.ell((i*211)%1900,1080-((t*130+i*97)%1150),10+i%4*5,10+i%4*5,'#ffffff',0,soft=False,al=.35) for i in range(26)];[g.blob([(x,1080),(x-26,880),(x+14,760),(x+30,900),(x+40,1080)],'#2fa06a',5) for x in(120,260,1680,1820)]
        hy=430 if n=='stop' else 430-ease(t/.8)*700;g.ln([(1080,-20),(1080,hy)],'#ffffff',6);g.c.new_path();g.c.arc(1040,hy+60,44,0,pi*1.1);g.col('#c9d2de');g.c.set_line_width(16);g.c.stroke();g.ln([(1084,hy),(1084,hy+62)],'#c9d2de',16);g.glow(1040,hy+60,220,'#ffd83a',.6);g.push(1040,hy+110,sin(t*4)*.06);g.box(-190,-46,380,96,20,'#ffe48a',7);g.tx('ROBUX 0 ĐỒNG',0,22,52,'#8a3a10');g.pop()
        fx=560+min(t,1)*60 if n=='stop' else 700;g.push(fx,560+sin(t*3)*14,0,1.5);g.poly([(-120,0),(-220,-70),(-220,70)],'#ff9a4a',7);g.blob([(-150,0),(-60,-116),(70,-116),(130,0),(70,116),(-60,116)],'#ff9a4a',7);head(g,30,6,.86,te,lk=(.9,-.1) if n=='stop' else(0,.1),mood='shock' if n=='stop' else('n' if te else 'smile'),helmet=False,sweat=t if n=='phew' else 0);g.poly([(-50,100),(-10,170),(20,104)],'#ff9a4a',6);g.pop()
        if n=='stop':
            pad(g,1500,560,1.45,ba,'angry',(-.9,0),t,la=(-260,-70),ra=(200,-120));k=back(t/.25);g.push(1130,770,-.06,k);g.poly([(cos(i*pi/4+pi/8)*150,sin(i*pi/4+pi/8)*150) for i in range(8)],'#e8263c',10);g.tx('DỪNG',0,26,84);g.pop()
            if t>2:pill(g,'KHÔNG ĐƯA MẬT KHẨU CHO AI!',960,180,'#e8263c',t-2,70)
        else:pad(g,1400,540,1.3,0,'smile',(-.8,0),t,la=(-220,-100+sin(t*9)*20))
    elif n=='ask':
        def fn():
            sun(g,t,'#7a3ae0','#9a5af0',540,320);g.tx('?',540,480,480,'#ffd83a',F3,20);arrow(g,200,330+sin(t*5)*20,1.0,False,'#ff4a5a');arrow(g,880,330-sin(t*5)*20,1.0,True,'#3fd07a')
        studio(g,t,nu,fn,'n',(0,0) if t>.8 else(.8,0),1)
    elif n=='line':
        world(g,t);g.box(140,150,1640,680,36,'#ffffff',10,soft=False);[g.ln([(200,240+i*130),(1720,240+i*130)],'#e2e6f2',4) for i in range(5)];q=ease((t-.6)/(d*.6));Y=[650,640,655,630,640,560,470,330];X=[240+i*200 for i in range(8)];m=q*7;pts=[(X[i],Y[i]) for i in range(int(m)+1)]
        if m<7:a=int(m);f=m-a;pts.append((X[a]+200*f,Y[a]+(Y[a+1]-Y[a])*f))
        g.ln(pts if len(pts)!=3 else [pts[0],pts[1]]+[pts[2]],'#1fae5a',16);px,py=pts[-1];jelly(g,px,py+4,1.1,'#ff7a90',t,'smile' if q>.6 else 'n',arm=1);g.tx('Trước lễ Tạ ơn',420,770,44,'#7a7a90',F2);g.tx('Giữa tháng 12',1500,770,44,'#7a7a90',F2)
        if q>.92:pill(g,'≈ +24%',1360,250,'#1fae5a',t-(.6+d*.6*.8),110)
        pad(g,1700,840,.75,ba,'n',(-.8,-.4),t,legs=False)
    elif n in('sum1','sum2'):
        sun(g,t,'#e8264f','#f5405f');I=[('GIẢM SO VỚI NĂM NGOÁI','#ff4a5a'),('NHƯNG CHƯA NGUỘI','#1fae5a')] if n=='sum1' else [('KIỂM TRA TUỔI CHẶT HƠN','#2f6fd0'),('LÀM GAME NHANH HƠN','#8a3ae0'),('BỐ MẸ NHIỀU QUYỀN HƠN','#1fae5a')]
        for i,(s,c) in enumerate(I):
            tt=t-.1-i*(d-.6)/len(I)
            if tt>0:z=back(tt/.35);g.push(1240+(1-z)*900,(330 if n=='sum1' else 230)+i*200,0);g.box(-530,-76,1060,150,40,'#ffffff',8,soft=False);g.ell(-440,0,52,52,c,6);g.tx(str(i+1),-440,28,76);g.tx(s,-360,24,66,'#2a2040',F1,al='l',maxw=850);g.pop()
        person(g,400,1100,1.6,nu,who='nu',helmet=False,shirt='#ffb52e',lk=(.6,0),bl=bl,rh=(170,-90+sin(t*6)*14),mood='n' if nu else 'smile')
    elif n=='cta':
        sun(g,t,'#ffb52e','#ffc95a');big(g,'TẬP TỚI: VỤ 75 TRIỆU ĐÔ!',1010,175,104,t-.2,'#e8263c',0);person(g,560,1080,1.5,nu,who='nu',helmet=False,lk=(0,0),bl=bl,mood='n' if nu else 'smile',lh=(-150,-120+sin(t*9)*14));teo(g,1360,1080,1.5,0,t,mood='smile',lk=(0,0),rh=(150,-130-sin(t*9)*14));pad(g,960,640+abs(sin(t*4))*-40,1.15,0,'smile',(0,0),t,la=(-200,-80),ra=(200,-80))
        for i in range(3):
            if t>.5+i*.3:bubble(g,[300,960,1640][i],340+sin(t*3+i)*10,260,120,back((t-.5-i*.3)/.3),(0,110));g.tx(['Texas?','Vì sao?','Trả ai?'][i],0,18,52,'#2a2040');g.pop()
        if t>d*.55:pill(g,'ĐĂNG KÝ KÊNH',960,835,'#e8263c',t-d*.55,70)
def sfx(s):
    A,at=s.A,s.at;D_=lambda k:at[k][1]
    [A('hook',.5+k*.12,s.sw(700+k*40,1300+k*40,.08),.16) for k in range(16)];A('hook',.15,s.thud(),.5);A('nephew',.1,s.pop(),.25)
    A('para',.9,s.down(),.2);A('para',2.1,s.up(),.2);[A('boxes',.05+k*.35,s.pop(),.35) for k in range(3)];A('boxes',2.4,s.ding(1568),.25)
    A('bar1',.1,s.sw(300,900,1.0,1),.14);A('bar2',.95,s.down(),.28);A('bar2',1.9,s.thud(),.5);A('city',.3,s.pop(),.3);A('clock',.2,s.whoosh(1.2,500,2400),.3);A('clock',2.4,s.thud(),.35)
    A('grave',.1,s.down(),.2);A('grave',.7,s.boing(),.3);[A('up',.4+k*.92,s.boing(),.2) for k in range(5)];A('up',2,s.up(),.2)
    for m in('m1','m2','m3'):A(m,.05,s.buzz(.5,60),.2);A(m,.8,s.up(),.25)
    A('rocket',.05,s.whoosh(1.4,100,900),.6);A('rocket',1.25,s.whoosh(1.0,100,900),.4);A('rocket',2.7,s.down(),.2);A('pho',.1,s.ding(),.2);A('pho',2.1,s.pop(),.3)
    A('age',.9,s.pop(),.3);A('chat',.1,s.pop(),.3);A('chat',.2,s.pop(),.3);A('chat',.95,s.thud(),.7);A('beard',1.2,s.boing(),.25);A('scan',.1,s.sw(600,1500,1.2,1),.12);A('scan',1.6,s.buzz(),.25)
    A('gate0',.3,s.thud(),.3);[A('gate1',x+.15,s.thud(),.65) for x in(0,.9,1.4,2.0)];A('gate2',.7,s.thud(),.6);A('gate2',2.7,s.up(),.25);[A('shop',.2+k*.6,s.whoosh(.4,200,900),.3) for k in range(3)]
    [A('m2',1.2+k*.17,s.coin(),.12) for k in range(8)];A('wallet',.1,s.boing(),.25);[A('drip',.2+k*.3,s.coin(),.1) for k in range(int(D_('drip')/.3))];[A('belt',.2+k*.5,s.pop(),.12) for k in range(6)]
    A('stack',1.0,s.down(),.25);A('stack',1.8,s.thud(),.4);[A('loss',.1+k*.2,s.coin(),.1) for k in range(12)];A('loss',.7,s.buzz(.4,100),.2);A('ai',.05,s.sw(200,1400,.8,2),.25);[A('ai',.1*k,s.pop(),.15) for k in range(8)]
    [A('grid',.6+k*.1,s.sw(500+k*30,800+k*30,.05),.14) for k in range(20)];A('grid',2.7,s.ding(1568),.2);[A('type',.2+k*.09,s.beep(2400,.015),.16) for k in range(20)];A('type',D_('type')*.8,s.up(),.2);[A('prompt',.2+k*.09,s.beep(2400,.015),.16) for k in range(20)]
    A('flood',.9,s.pop(),.3);A('flood',2.6,s.up(),.22);A('queue',.4,s.whoosh(.4,200,900),.35);A('boss',.8,s.thud(),.8);A('boss',.85,s.horn(.7),.2);A('boss',.8,s.whoosh(.6,200,1200),.5)
    A('ages1',.8,s.pop(),.3);A('ages2',.2,s.pop(),.3);A('ages2',2.6,s.pop(),.3);[A('control',.9+k*.75,s.ding(1100+k*220,.3),.2) for k in range(3)];[A('vn',2.4+k*.25,s.beep(1000,.05),.12) for k in range(10)]
    [A('scam',.2+k*.4,s.ding(1500,.25),.15) for k in range(5)];A('stop',.05,s.buzz(.5,90),.4);A('stop',.1,s.thud(),.6);A('phew',.1,s.sw(900,300,.6,2),.2);A('ask',.1,s.pop(),.3)
    A('line',.6,s.sw(300,1200,2.2,1),.1);A('line',D_('line')*.6+.6,s.up(),.25);A('sum1',.1,s.pop(),.3);A('sum2',.1,s.pop(),.3);A('fish',.2,s.whoosh(.7,300,1500),.3);A('fish',1.4,s.pop(),.25);A('cta',.1,s.up(),.2);A('cta',D_('cta')*.55,s.ding(1568),.25)
