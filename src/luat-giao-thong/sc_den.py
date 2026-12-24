from lib import *
ST=Street(False)
def ctx(ep):pass
def title(g,s,t,c='#ffd83a',y=300,size=92,ol=12,w=900,f=F1):
    k=back(t/.3);g.push(540,y,sin(t*3)*.012,k);g.tx(s,0,0,size,c,f,ol,maxw=w);g.pop()
def dash(g,t,n=14,seed=1):
    r=random.Random(seed)
    for i in range(n):
        y=300+r.random()*900;v=1800+r.random()*1500;x=1300-((t*v+r.random()*1700)%1700);g.c.rectangle(x,y,170+r.random()*160,5);g.col('#ffffff',.55);g.c.fill()
def stopline(g,x):g.poly([(x,1232),(x+30,1232),(x-10,1360),(x-48,1360)],'#ffffff',0,soft=False)
def cross(g,x,on,t,o=0,num=None,**k):  # Cô Đèn đứng bên phải
    g.shadow(x,1232,120,20);lamp(g,x,560,.72,on,o,num=num,pole=370,t=t,**k)
def ride(g,x,o,a=0,mood='n',lk=(.6,0),who='teo',tilt=0,s=.98,col='#e8453c',y=GY,**k):
    b={q:k.pop(q) for q in('bl',) if q in k};bike(g,x,y,s,a,col,rider=rider(g,o,who,mood=mood,lk=lk,**b,**k),tilt=tilt)
def smoke(g,x,y,t,n=5):
    for i in range(n):
        q=(t*1.6+i/n)%1;g.ell(x-q*190,y-q*46-10,16+q*30,14+q*26,'#ffffff',0,soft=False,al=.6*(1-q))
def tag(g,s,x,y,c,t,size=52,fc='#fff',w=None):
    k=back(t/.28);tw=g.tw(s,size,F1);g.push(x,y,-.03,k);g.box(-tw/2-34,-size*.82,tw+68,size*1.6,24,c,7);g.tx(s,0,size*.36,size,fc);g.pop()
def cup(g,x,y,s,c):
    g.push(x,y,0,s);g.ln([(8,-60),(22,-120)],'#ff5a8a',10,3);g.poly([(-36,-58),(36,-58),(26,46),(-26,46)],c,5);g.box(-42,-70,84,16,8,'#ffffff',4)
    for i in range(6):g.ell(-18+(i%3)*18,20+(i//3)*16,7,7,'#3a1a14',0)
    g.pop()
def licence(g,x,y,k,rot,pts,t,grey=0,pop=()):
    g.push(x,y,rot,k);g.c.push_group();g.shadow(0,300,470,40);g.box(-440,-290,880,580,46,'#ffe08a',9);g.box(-440,-290,880,110,46,'#e8453c',0);g.tx('BẰNG LÁI CỦA TÈO',0,-214,60)
    g.box(-400,-150,250,300,26,'#8fd3f5',6);head(g,-275,34,.92,0,mood='smile' if pts>8 else('n' if pts>4 else 'sad'),lk=(.01,0),bl=0)
    for i in range(12):
        hx_=-70+(i%4)*132;hy=-92+(i//4)*112;a=i<pts;s=1.02+(.08*sin(t*6+i) if a else 0)
        heart(g,hx_,hy,s,'#ff3b55' if a else '#b9ac9a')
        if not a and i in pop:
            q=clamp(t*1.6);[g.ell(hx_+cos(z)*100*q,hy+sin(z)*100*q,11*(1-q)+.1,11*(1-q)+.1,'#ff3b55',0) for z in np.arange(0,6.2,.8)]
    g.tx('ĐIỂM:',-260,240,56,'#5a3a20',F1);g.tx(f'{pts}/12',150,266,76,'#d8263c' if pts<9 else '#1c9a50',F3)
    g.c.pop_group_to_source();g.c.paint_with_alpha(1)
    if grey:g.rr(-440,-290,880,580,46);g.col('#30303c',.62*grey);g.c.fill()
    g.pop()
def draw(g,tag_,t,d,T,o):
    """t: thời gian trong cảnh, d: độ dài cảnh, o(who): độ mở miệng"""
    te,co,nu=o('teo'),o('co'),o('nu');bl=1 if (T%3.1)<.12 else 0;n=tag_
    if n=='hook':
        rays(g,t,'#ff9d2e','#ffc23e');
        x=560+sin(t*2.2)*120;y=600+sin(t*4)*50
        for i in range(9):
            q=(t*.7+i/9)%1;bill(g,x-80-q*600,y+90+q*420+sin(q*9+i)*40,q*5+i,1.25*(1-q*.3))
        fl=sin(t*17)*.6
        for sx in(-1,1):
            g.push(x+sx*150,y-40,sx*fl);g.blob([(0,20),(sx*80,-90),(sx*210,-130),(sx*190,-50),(sx*150,-10),(sx*100,30)],'#ffffff',6);g.pop()
        g.box(x-180,y-110,360,250,40,'#9a5a2e',8);g.box(x-180,y-110,360,96,40,'#b87038',6);g.ell(x,y-14,26,26,'#ffd83a',5)
        for sx in(-1,1):eye(g,x+sx*56,y+22,28,(sin(t*3),.2))
        mouth(g,x,y+88,60,.5,'smile')
        person(g,330+t*46,1420,1.05,.6,lh=(-60,-150+sin(t*20)*20),rh=(160,-170-sin(t*20)*20),walk=t*15,mood='shock',lk=(.5,-.9),lean=.12,sweat=t)
        title(g,'BAY MẤY CỦ?!',t-.5 if t>.5 else 0,'#fff',340,112,14)
    elif n=='ride':
        ST.draw(g,T*1250,t);dash(g,t);smoke(g,150,1230,t)
        ride(g,430+sin(t*3)*40,te,T*22,'shock' if te>.1 else 'n',tilt=-.05+sin(t*9)*.012,y=GY+sin(t*25)*4,sweat=t,bl=0)
        k=back((t-.2)/.3) if t>.2 else 0;bubble(g,760,470,330,210,k,(-140,190));g.ell(-80,0,58,58,'#ffffff',8);a=t*9;g.ln([(-80,0),(-80+cos(a)*40,sin(a)*40)],'#222',8);g.ln([(-80,0),(-80+cos(a/6)*28,sin(a/6)*28)],'#e33',9);g.tx('TRỄ!',68,22,58,'#e8263c');g.pop()
    elif n in('yellow','stop'):
        e=ease(t/1.0) if n=='yellow' else 1;off=700*(e-1)
        ST.draw(g,2000+off,t);lx=850-off
        stopline(g,690-off)
        if n=='yellow':
            cross(g,lx,'v',t,0,mood='shock',lk=(-.9,.6),bl=bl)
            ride(g,240+ease(t/d)*60,te,T*18,'sly' ,tilt=-.04,sweat=0,bl=0)
        else:
            z=ease(t/.25)
            cross(g,lx,'v',t,co,mood='angry',lk=(-.9,.7),rot=-.1*z,la=(-300*z-100,330-60*z),ra=(170,200))
            ride(g,300+back(t/.3)*20,0,0,'shock',tilt=.09*(1-ease(t/.6)),lk=(.7,-.5),sweat=t)
            if t<.8:smoke(g,130,1270,t,7)
            if t>1.5:tag(g,'ĐÈN VÀNG = DỪNG TRƯỚC VẠCH',500,262,'#e08a00',t-1.5,54)
    elif n=='rule':
        g.lin(0,0,0,H,(0,'#7fcf7a'),(1,'#4fa860'));g.c.paint();g.c.rectangle(170,0,740,H);g.col('#565b6c');g.c.fill()
        for y in range(-100,H,150):
            for x in(166,894):g.c.rectangle(x,y+(t*0),20,75);g.col('#fff');g.c.fill()
        for y in list(range(1130,1900,130))+list(range(0,300,130)):g.c.rectangle(532,y,16,70);g.col('#ffd83a');g.c.fill()
        for i in range(7):g.c.rectangle(210+i*98,470,56,170);g.col('#ffffff',.9);g.c.fill()
        g.c.rectangle(186,800,708,34);g.col('#fff');g.c.fill();g.tx('VẠCH DỪNG',345,775,44,'#ffffff')
        def top(x,y,c,k):
            g.push(x,y,0,k*1.25);g.shadow(8,10,50,100,.4);g.box(-15,-100,30,60,14,'#22232c',3);g.box(-15,50,30,56,14,'#22232c',3);g.box(-32,-66,64,140,28,c,5);g.ln([(-56,-58),(56,-58)],'#33343f',13);g.ell(0,-5,52,38,'#2f9be8',4);g.ell(0,-12,33,35,'#ffcf2e',5);g.pop()
        def mark(x,y,ok,s,tt):
            k=back(tt/.25) if tt>0 else 0;g.push(x,y,0,k);c='#1fb457' if ok else '#e8263c';g.ell(0,0,52,52,c,6)
            g.ln([(-22,2),(-6,20),(24,-18)] if 0 else [(-22,0),(-6,18)],'#fff',13) if ok else g.ln([(-20,-20),(20,20)],'#fff',13)
            g.ln([(-6,18),(24,-18)],'#fff',13) if ok else g.ln([(20,-20),(-20,20)],'#fff',13);g.pop()
            if k:tag(g,s,x,y+92,c,tt,38)
        a=1.3;b=2.5
        top(320,1000,'#e8453c',1);top(540,822,'#2fa8e8',back((t-a+.3)/.3) if t>a-.3 else 0);top(760,600,'#36b86a',back((t-b+.3)/.3) if t>b-.3 else 0)
        mark(320,1190,False,'DỪNG LẠI',t-.2);mark(540,1010,True,'ĐƯỢC ĐI',t-a);mark(760,790,True,'ĐƯỢC ĐI',t-b)
        g.box(330,150,420,130,60,'#1c2438',7);[g.ell(420+i*120,215,44,44,['#5a1a1a','#ffc21a','#1a4a2a'][i],5) for i in range(3)];g.glow(540,215,120,'#ffc21a',.6)
    elif n=='sneak':
        ST.draw(g,2000,t);stopline(g,690);lk=(cos(t*3.4),.1)
        cross(g,850,'d',t,0,mood='n',lk=(-1,.8),num=max(1,30-int(t)),la=(-150,420),ra=(150,420),bl=bl)
        x=1150-t*330;g.push(x,1190+abs(sin(t*4))*-60,t*5);g.blob([(-40,-20),(0,-46),(42,-14),(26,36),(-26,34)],'#ffffff',4);g.pop()
        hop=abs(sin(t*7))*14*(t>2.2);ride(g,320+ease((t-2)/3)*46,te,0,'sly',lk,y=GY-hop,tilt=0)
        if t<2.2:
            for i in range(3):g.tx('?',240+i*120,470-20*sin(t*5+i),90,'#fff',F1,9)
    elif n=='camera':
        ST.draw(g,2000,t);stopline(g,690)
        z=back(t/.3);cross(g,850,'d',t,co,mood='sly' if co else 'smile',lk=(-.9,.8),la=(-230,150+sin(t*8)*14),ra=(180,330),num=27)
        ph=t>2.3;ride(g,366,0,0,'shock',lk=(.3,-.9),rh=(150,-280) if ph else None,sweat=t)
        cy=-300+ease((t-1.5)/.35)*690
        if t>1.5:
            g.ln([(330,-20),(330,cy-90)],'#7d8797',26,5);g.push(330,cy,.5+sin(t*2)*.08);g.box(-120,-66,220,130,26,'#e8ecf2',7);g.ell(110,0,54,58,'#2b3040',7);g.ell(116,0,34,36,'#4aa8e0',4);g.ell(-86,-32,12,12,'#ff3030' if int(t*4)%2 else '#601010',3);g.pop()
        if ph:
            f=(t-2.3)%.75
            if f<.22:g.col('#ffffff',.9*(1-f/.22));g.c.paint()
    elif n=='ask':
        ST.draw(g,2000,t);g.push(540,1000,0,1.55);g.c.translate(-430,-930);ride(g,450,te,0,'shock' if te<.1 else 'sad',lk=(.6,-.7),sweat=t);g.pop()
    elif n=='fine':
        rays(g,t,'#d8263c','#ee4a52');r=random.Random(4)
        for i in range(16):
            q=(t*.42+r.random())%1;bill(g,60+r.random()*960,-80+q*1500,q*6+i,1.3)
        k=back(t/.3);g.push(540,600,-.03+sin(t*5)*.01,k);g.box(-470,-190,940,400,60,'#fff7e0',10,soft=False);g.tx('XE MÁY VƯỢT ĐÈN ĐỎ',0,-108,64,'#5a2030');q=ease((t-1.2)/.8)
        g.tx(f'{int(4*q)}–{int(6*q)} CỦ',0,82,150,'#e8263c',F3,maxw=860);g.tx('theo Nghị định 168/2024',0,168,42,'#7a5a50',F2);g.pop()
        g.push(540,1330,0,.95);g.c.translate(0,0);lamp(g,-290,-330,.62,'d',co,mood='angry',lk=(1,.4),ra=(230,160+sin(t*9)*24),pole=300,t=t);person(g,230,60,1.12,0,lh=(-125,-150),rh=(125,-150),mood='shock',lk=(-.5,-1),sweat=t);g.pop()
    elif n=='tea':
        rays(g,t,'#f7a6c4','#ffc4d8');cs=['#c98a5a','#e0a878','#b8789a','#8ac08a'];N=48;m=int(ease(t/2.0)*N)
        for i in range(m):cup(g,130+(i%8)*117,960-(i//8)*118+(-60*(1-clamp((ease(t/2.0)*N-i)/3))),.82,cs[(i*7+i//8)%4])
        g.push(540,1430,0,1.0);person(g,0,40,1.02,te,lh=(-150,-130+sin(t*14)*16),rh=(150,-130-sin(t*14)*16),mood='sad',lk=(0,-.9));g.pop()
        for sx in(-1,1):
            for j in range(3):q=(t*1.7+j/3)%1;g.ell(545+sx*(60+q*90),1098+q*170-70*sin(q*3),11,17,'#6fc8ff',3)
        if t>1.3:tag(g,'6 CỦ ≈ 200 CỐC × 30K',540,205,'#c2185b',t-1.3,56)
    elif n[:3]=='lic':
        rays(g,t,'#3a5ae0','#5272f0') if n!='lic3' else rays(g,t,'#3a3a50','#46465e')
        if n=='lic1':
            m=clamp((t-1.0)/.25)*0+(1 if t>1.3 else 0);p=8 if m else 12
            licence(g,540,640+(1-back(t/.35))*900,1.05,-.04+(sin(t*60)*.02 if 1.3<t<1.7 else 0),p,(t-1.3) if m else t,pop=(8,9,10,11) if m else ())
            if m:title(g,'−4 ĐIỂM!',t-1.3,'#ff4a55',300,120,14)
            lamp(g,300,1130,.5,'d',co,mood='angry',lk=(.6,-.8),ra=(230,60),pole=700,t=t)
            person(g,760,1500,.95,0,lh=(-125,-150),rh=(125,-150),mood='shock',lk=(-.3,-1))
        elif n=='lic2':
            s=[(0,12),(d*.72,8),(d*.80,4),(d*.88,0)];p,t0=[(b,a) for a,b in s if t>=a][-1]
            licence(g,540,640,1.05,-.03+(sin(t*60)*.025 if t0 and t-t0<.25 else 0),p,t-t0 if t0 else t,pop=tuple(range(p,p+4)) if t0 else ())
            if t0:title(g,f'LẦN {(12-p)//4}!',t-t0,'#ffd83a',300,120,14)
            else:tag(g,'12 ĐIỂM = 12 MẠNG',540,262,'#1b9a5a',t-.4 if t>.4 else 0,66)
            lamp(g,300,1130,.5,'d',co,mood='n' if not t0 else 'angry',lk=(.6,-.8),ra=(220,40+sin(t*7)*24),pole=700,t=t)
            person(g,760,1500,.95,0,mood='shock' if t0 else 'n',lk=(-.3,-1),bl=bl)
        else:
            licence(g,540,640,1.05,-.03,0,t,1);title(g,'HẾT ĐIỂM!',t,'#ff4a55',650,170,16)
            lamp(g,300,1130,.5,'d',0,mood='n',lk=(1,.2),pole=700,t=t);person(g,760,1500,.95,te,mood='sad',lk=(-.8,-.3))
    elif n=='exam':
        g.lin(0,0,0,H,(0,'#8a6ae0'),(1,'#c8a0f0'));g.c.paint();g.box(110,240,860,420,30,'#1f6a50',14);g.tx('KIỂM TRA LẠI',540,370,88,'#fff',F1);g.tx('KIẾN THỨC LUẬT GIAO THÔNG',540,460,54,'#ffe48a',F1,maxw=780)
        if t>d*.62:tag(g,'ĐẠT → PHỤC HỒI ĐIỂM',540,576,'#e08a00',t-d*.62,54)
        else:g.tx('Hết điểm = không được lái!',540,570,50,'#ffb0b0',F1)
        person(g,560,1420,1.25,0,lh=(-90,60),rh=(80+sin(t*18)*14,60),mood='n',lk=(sin(t*2)*.3,.9),helmet=False,sweat=t,bl=0)
        g.box(180,1210,780,60,14,'#c98a4a',7);g.box(230,1262,50,330,8,'#a86c34',6);g.box(860,1262,50,330,8,'#a86c34',6);g.box(470,1160,240,54,8,'#ffffff',5);g.ln([(652+sin(t*18)*14,1190),(690+sin(t*18)*14,1110)],'#ffb52e',12,3)
        for i in range(4):g.box(240,1160-i*40,170,42,6,['#e8453c','#2f9be8','#36b86a','#ffb52e'][i],5)
        lamp(g,880,760,.42,'v',co,mood='n',lk=(-.8,.6),pole=520,la=(-210,60+sin(t*8)*20),t=t)
    elif n=='heal':
        rays(g,t,'#1ea860','#35bf76');q=clamp((t-.8)/(d*.6));m=int(q*12);g.push(540,330,0,back(t/.3));g.box(-400,-130,800,290,36,'#ffffff',8,soft=False);g.box(-400,-130,800,76,36,'#e8453c',0);g.tx('12 THÁNG NGOAN',0,-74,54)
        for i in range(12):
            a=-335+(i%6)*134;b=6+(i//6)*88;g.box(a-54,b-38,108,76,14,'#d8f5e2' if i<m else '#eef0f4',4);g.tx(f'T{i+1}',a,b+18,46,'#1c9a50' if i<m else '#9aa0ae',F1)
        g.pop();p=8 if t<d*.72 else 12;licence(g,540,850,.92,.02,p,t)
        if p==12:title(g,'ĐẦY LẠI 12 ĐIỂM!',t-d*.72,'#ffd83a',1220,100,13);[star(g,540+cos(i+t)*(300+i*22),850+sin(i*2.1+t)*330,30,rot=t*3) for i in range(9)]
        lamp(g,150,1270,.34,'x',co,mood='smile',lk=(.6,-.6),pole=700,ra=(230,60+sin(t*8)*20),t=t)
    elif n=='wait':
        ST.draw(g,2000,t);stopline(g,690);v=3-int(clamp((t-(d-3.0))/3)*2.999) if t>d-3 else 5
        cross(g,850,'d',t,0,mood='smile',lk=(-.8,.6),num=v,bl=bl);ride(g,330,te,0,'n' if t<d-1.6 else 'shock',lk=(.4,-.3) if t<d-1.6 else(1,0),bl=bl)
        tt=(t-(d-1.45))/1.0
        if tt>0:
            x=1900-tt*3000;g.shadow(x,1500,760,60,.5);g.push(x,1500,0,1.35)
            wheel(g,-330,-70,78,-t*20);wheel(g,300,-70,78,-t*20);wheel(g,440,-70,78,-t*20)
            g.box(-190,-640,760,540,24,'#2f8a5a',8);g.tx('CHỞ DƯA HẤU',190,-350,92,'#ffe48a',F1);g.box(-450,-470,250,390,44,'#f28a1e',8);g.box(-430,-430,150,150,20,'#a8dcf2',6);g.ell(-446,-150,20,30,'#fff6b0',5);[g.ell(-120+i*110,-660,66,56,'#3f9a48',6) for i in range(6)];g.pop();dash(g,t,20,5)
    elif n=='truck':
        ST.draw(g,2000,t);stopline(g,690);j=(1-clamp(t/.7))*14;cross(g,850+j*sin(t*50),'d',t,0,mood='shock',lk=(-1,.6),num=1)
        smoke(g,700,1330,t+.2,9);smoke(g,1000,1300,t,9)
        g.push(540,980,0,1+ease(t/.5)*.3);g.c.translate(-420-ease(t/.5)*0,-960);ride(g,360+j*sin(t*70)*.5,te,0,'shock',lk=(-.8,.1),sweat=t);g.pop()
        if t<.9:title(g,'VÙÙÙÙ!!!',t,'#fff',330,180,16)
    elif n=='heart':
        g.lin(0,0,0,H,(0,'#141a4a'),(1,'#6a2a6a'));g.c.paint();r=random.Random(8)
        for i in range(50):g.ell(r.random()*W,r.random()*1500,3,3,'#ffffff',0,soft=False,al=.4+.4*sin(t*2+i))
        b=1+.09*max(0,sin(t*6.5))**3+.05*max(0,sin(t*6.5-1))**3;g.glow(540,560,520,'#ff4a6a',.5);heart(g,540,580,5.2*b*back(t/.4),'#ff3b55',1.6)
        if t>d*.5:g.push(540,590,0,back((t-d*.5)/.3));g.tx('CHỈ CÓ 1',0,10,104,'#fff',F1,10);g.pop()
        g.c.new_path()
        for x in range(0,1081,8):
            p=((x+t*420)%420)/420;y=905-(130*math.exp(-((p-.5)/.025)**2)-60*math.exp(-((p-.57)/.03)**2)+24*math.exp(-((p-.3)/.05)**2));(g.c.move_to if x==0 else g.c.line_to)(x,y)
        g.col('#ff8aa0');g.c.set_line_width(9);g.c.stroke()
        lamp(g,300,1090,.56,'d',co,mood='sad',lk=(.7,.3),ra=(260,300),pole=700,t=t);person(g,700,1500,1.0,0,mood='sad',lk=(-.5,-.6),bl=bl,lh=(-60,-20),rh=(60,-20))
    elif n=='green':
        ST.draw(g,2000+ease((t-d*.72)/(d*.28))**2*700,t);go=ease((t-d*.72)/(d*.28))**2*700;stopline(g,690-go);cross(g,850-go,'x',t,co,mood='smile',lk=(-.8,.5),la=(-220,120+sin(t*9)*40),ra=(180,300),num=30-int(t),bl=bl)
        ride(g,330+go*.2,0,go*.05,'smile',lk=(cos(t*3.6)*.95,0),tilt=-.05*(go>0),bl=0)
        if .9<t<d*.72:g.tx('◄',150,520,100,'#ffd83a','DejaVu Sans',8);g.tx('►',570,520,100,'#ffd83a','DejaVu Sans',8)
    elif n in('date','date2'):
        g.lin(0,0,0,1300,(0,'#ffb0a0'),(1,'#fff0c8'));g.c.paint();g.glow(540,760,560,'#fff3a0',.8);g.ell(540,820,150,150,'#ffd05a',0)
        g.blob([(-200,1240),(200,1010),(560,1080),(900,990),(1300,1240),(1300,2100),(-200,2100)],'#6cc070',0);tree(g,130,1130,1.3);tree(g,970,1120,1.2)
        for i in range(7):q=(t*.25+i/7)%1;heart(g,470+sin(i*2+t)*170,960-q*640,.7+.5*sin(i)**2,'#ff6a8a')
        w=ease(t/.8) if n=='date' else 1
        person(g,40+w*270,1440,1.18,te,walk=t*12 if w<1 else None,lh=(-80,40),rh=(130,-40),mood='smile' if te<.1 and n=='date2' else('n' if te else 'smile'),lk=(.8,0),bl=bl,sweat=t if n=='date' else 0)
        hx0=40+w*270+130*1.18;hy=1440-1.18*290
        for i,(dx,dy) in enumerate(((-34,-60),(0,-88),(36,-60),(0,-46))):g.ln([(hx0,hy),(hx0+dx,hy+dy)],'#3a9a4a',7);g.ell(hx0+dx,hy+dy,25,25,['#ff4a6a','#ffd83a','#ff8ac0','#ffffff'][i],4)
        person(g,780,1440,1.1,nu,who='nu',lh=(-110,-20) if n=='date' else(-120,-150+sin(t*10)*14),rh=(70,30),mood='smile',lk=(-.8,0) if nu else(0,0),bl=bl)
        if n=='date2' and t>1.2:
            for i in range(4):
                k=back((t-1.2-i*.18)/.25) if t>1.2+i*.18 else 0;g.push(300+i*160,330,0,k);g.box(-46,-76,92,152,30,'#1c2438',6);g.ell(0,-30,32,32,'#ff3030',5);g.ell(0,40,28,28,'#1a4a2a',5);g.glow(0,-30,80,'#ff3030',.6);g.pop()
    elif n=='cta':
        rays(g,t,'#e8263c','#f5484c');k=back(t/.35)
        title(g,'CHỜ ĐÈN VÀI GIÂY',t,'#fff',300,104,14);title(g,'BÌNH AN CẢ ĐỜI',max(0,t-.7),'#ffd83a',430,118,14)
        lamp(g,300,850,.8,['d','v','x'][int(t*1.6)%3],co,mood='smile' if t<2 else 'n',lk=(.1,.3),la=(-200,160),ra=(210,60+sin(t*7)*40),pole=500,t=t)
        person(g,760,1430,1.28,0,mood='smile',lk=(0,0),lh=(-80,-30),rh=(160,-160+sin(t*10)*20),bl=0)
        if t>2.6:tag(g,'GỬI NGƯỜI HAY VƯỢT ĐÈN ĐỎ',540,560,'#1b6ae0',t-2.6,48)
