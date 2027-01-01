exec(open('snd.py').read())
KEY=['h1','h2','h3','a1','a2','a3','b1','b2','c1','c15','c2','d1','d2','e1','e15','e2','g1','z1']
A=sorted(set([0]+[q[0] for q in TR]+[END]));E_=[[a for a in A if SH[i]-1e-6<=a<SH[i+1]-1e-6] for i in range(len(KEY))]
def c(k,i=0):
    g=E_[KEY.index(k)];return g[i] if i<len(g) else SH[KEY.index(k)+1]
# ---- nhạc riêng của tập: kèn đồng diễu hành, trống con, tuba, sáo nhỏ, kèn túi
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
def pic(m,d):return flute(m+12,d,.016)*.9
def glk(m,d=.8):return bell(m+12,d)*.7
def hornf(ms,d):t=T(d);x=sum(saw(mid(m)*q,t,9) for m in ms for q in(.998,1.002));return bp(np.tanh(x*.35),110,1900)*np.minimum(1,t*18)*np.minimum(1,(d-t)*10)*.8
def snr(g=1,f=1):return sn*g
def flam(t,g=.4):add(mus,sn,t-.018,g*.5,.1);add(mus,sn,t,g,.1)
def bdr():t=T(.34);return np.sin(2*np.pi*(52*t+70/24*(1-np.exp(-24*t))))*np.exp(-t*9)+.2*bp(rg.standard_normal(len(t)),60,700)*np.exp(-t*40)
def cym():t=T(.5);return bp(rg.standard_normal(len(t)),4200,None)*np.exp(-t*9)
def orgn(ms,d):t=T(d);return sum(np.sin(2*np.pi*mid(m)*t)+.5*np.sin(4*np.pi*mid(m)*t)+.3*np.sin(8*np.pi*mid(m)*t) for m in ms)/len(ms)*np.minimum(1,t*12)*np.minimum(1,(d-t)*8)*.6
LD={'t':lambda m,d:trump(m,d)*1.15,'p':pic,'g':lambda m,d:glk(m),'c':lambda m,d:clar(m,d)*1.1,'b':lambda m,d:pipe(m,d)*1.0,'m':lambda m,d:marim(m+12,.4)*1.2,'f':lambda m,d:hornf([m-12,m],d),'s':lambda m,d:steel(m+12,.5)}
SP='x..xx.x.x.xxx.x.'
ML=[[79,None,79,79,84,None,79,None,76,None,79,None,72,None,None,None],[84,None,86,88,None,86,84,None,81,None,84,None,79,None,None,None],[76,77,79,None,76,None,72,None,74,76,77,None,74,None,71,None],[88,None,86,84,86,None,84,81,79,None,81,83,84,None,None,None],[72,None,76,79,None,76,72,None,77,None,81,84,None,81,77,None]]
CQ={'C':(36,[60,64,67]),'F':(41,[60,65,69]),'G':(43,[59,62,67]),'Am':(33,[60,64,69]),'D':(38,[62,66,69]),'Bb':(34,[58,62,65]),'Dm':(38,[62,65,69]),'E':(40,[59,64,68])}
def march(t0,t1,lead='t',v=0,e=.13,up=0,g=.4,dr=1,ch=('C','C','F','G')):
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%16;r,cc=CQ[ch[(i//4)%len(ch)]]
        if j%4==0:add(mus,tuba(r+up+(0 if j%8==0 else 7)-(12 if r+up>45 else 0),e*2.1),q,.95);add(mus,bdr(),q,.8*dr)
        if j%4==2:add(mus,brass([m+up for m in cc],e*.9),q,.17,-.3);add(mus,cym(),q,.13*dr,.35)
        if SP[j]=='x':add(mus,sn,q,(.34 if j%4==0 else .2)*dr,.12)
        if j in(7,15):add(mus,sn,q+e/2,.14*dr,.12)
        m=ML[v%5][j]
        if m:add(mus,LD[lead](m+up,e*(2.1 if i+1<1e9 else 1)),q,g,.15)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.44);add(mus,bdr(),t0+z,.9);add(mus,sn,t0+z,.35);add(mus,cym(),t0+z,.25)
def roll(t0,t1,g=.35):
    n=int((t1-t0-.03)/.045)
    for i in range(n):add(mus,sn,t0+i*.045,g*(.3+.7*i/max(1,n)),.1)
def fanf(t0,t1,ms,st,g=.42):seqn(lambda m,d:trump(m,d)+.6*trump(m-5,d),t0,t1,ms,st,g,None,.2)
def bagp(t0,t1,ms,st=.13,g=.36):
    add(mus,drone(t1-t0+.05,45),t0,1.5)
    for i in range(int((t1-t0-.03)/st)):
        m=ms[i%len(ms)]
        if m:add(mus,pipe(m,st*1.9),t0+i*st,g,.15);add(mus,pipe(m+2,.03),t0+i*st,g*.6,.15)
        if i%4==0:add(mus,bdr(),t0+i*st,.7)
        if SP[i%16]=='x':add(mus,sn,t0+i*st,.24,.1)
def waltz(t0,t1,ms,e=.17,g=.38,ld=lambda m,d:glk(m)):
    for i in range(int((t1-t0-.03)/e)):
        r=(36,43,41,36)[(i//6)%4];cc={36:[60,64,67],43:[59,62,67],41:[60,65,69]}[r]
        if i%6==0:add(mus,tuba(r,e*2),t0+i*e,.8)
        elif i%2==0:add(mus,uke(cc,.24,1),t0+i*e,.5,-.3)
        m=ms[i%len(ms)]
        if m:add(mus,ld(m,e*2),t0+i*e,g,.15)
add(mus,crash,0,.35);march(0,c('h1',1),'t',0,.125,0,.44,1.2);stab(c('h1',1),(([48,55,60,64],.14,0),([50,55,59,67],.14,.17),([52,60,64,72],.45,.34)));roll(c('h1',1)+.6,c('h2'))
march(c('h2'),c('h2',1),'p',0,.115,0,.36,1.3);flam(c('h2',1),.8);stab(c('h2',1)+.03,(([43,50,55,59],.2,0),));roll(c('h2',1)+.25,c('h2',2),.25);march(c('h2',2),c('h3'),'t',1,.12,0,.42,1.1)
[add(mus,glk(m,1.2),c('h3')+.05+i*.14,.42,np.sin(i)*.5) for i,m in enumerate((72,76,79,84,88,84,79,76))];add(mus,pad([48,55,60,64],c('h3',1)-c('h3')),c('h3'),.55);march(c('h3',1),c('a1'),'s',4,.13,5,.42,.7,('C','F'))
fanf(c('a1'),c('a1',1),(67,None,67,67,72,None,76,None),.12);roll(c('a1')+.55,c('a1',1),.3);march(c('a1',1),c('a1',2),'f',0,.125,-2,.6,1.2,('C','F'));bagp(c('a1',2),c('a2'),(69,71,73,None,76,73,71,69,73,76,78,76,73,71,69,None))
waltz(c('a2'),c('a2',1),(76,None,79,None,84,None,83,None,81,None,79,None),.15,.44);march(c('a2',1),c('a3'),'m',2,.125,0,.5,.7)
fanf(c('a3'),c('a3',1),(72,None,72,72,76,None,79,None,84,None),.12);roll(c('a3')+.6,c('a3',1),.28);march(c('a3',1),c('a3',2),'s',4,.12,5,.44,1,('C','F','G','C'));seqn(lambda m,d:glk(m,1.),c('a3',2),c('b1'),(79,84,88,91,88,91,96,91),.14,.42);add(mus,hornf([48,55,60,64],c('b1')-c('a3',2)),c('a3',2),.5)
march(c('b1'),c('b1',1),'c',2,.13,0,.42,.6);march(c('b1',1),c('b1',2),'p',0,.12,2,.38,1.1);seqn(lambda m,d:trump(m,d),c('b1',2),c('b2'),(60,None,64,None,67,None,72,76,79),.1,.42);[add(mus,tuba(36+i*2,.2),c('b1',2)+i*.2,.9) for i in range(5)]
stab(c('b2'),(([48,55,60,64],.3,0),));stab(c('b2',1),(([50,57,62,66],.3,0),));n=int((c('b2',3)-c('b2',2))/.085);[add(mus,marim(62+i*2,.3),c('b2',2)+i*.085,.55,np.sin(i)*.5) for i in range(n)];roll(c('b2',2),c('b2',3),.3);stab(c('b2',3),(([48,55,60,64,67],.14,0),([53,60,65,69,72],.5,.17)))
fanf(c('c1'),c('c1',1),(67,None,72,None,76,None,79,None),.12);add(mus,taiko(48,.8),c('c1'),1.);add(mus,hornf([48,55,60,64],.45),c('c1',1),.8);add(mus,hornf([53,60,65,69],c('c1',2)-c('c1',1)-.4),c('c1',1)+.42,.8);roll(c('c1',1)+.4,c('c1',2),.25);march(c('c1',2),c('c15'),'t',3,.12,0,.46,1.4)
march(c('c15'),c('c15',1),'s',1,.12,0,.42,1.1);roll(c('c15',1),c('c15',1)+.5,.3);march(c('c15',1)+.02,c('c2'),'f',0,.12,3,.6,1.4)
t0,t1=c('c2'),c('c2',2);add(mus,orgn([48,55,60,64,67],c('c2',1)-t0+.1),t0,.85);add(mus,orgn([41,53,60,65,69],t1-c('c2',1)),c('c2',1),.95);[add(mus,glk(m,1.4),t0+.1+i*.3,.2) for i,m in enumerate((84,79,76,79,84,88,84))];[add(mus,taiko(50,.7),c('c2',1)+i*.42,.6) for i in range(3)]
wahwah(c('c2',2)+.03,mus,.34,(67,66,65,64));add(mus,pad([41,47,50,56],c('c2',3)-c('c2',2)-.6),c('c2',2)+.7,.5);[add(mus,rim(),c('c2',3)+i*.06,.5,np.sin(i)*.6) for i in range(int((c('c2',4)-c('c2',3))/.06))];seqn(pizz,c('c2',3),c('c2',4),(60,61,62,63,64,65,66,67,68,69),.08,.55);add(mus,tuba(29,.5),c('c2',4)+.16,1.2);stab(c('c2',4)+.5,(([45,51,57,63],.3,0),))
stab(c('d1'),(([45,51,57,63],.36,0),));seqn(lambda m,d:clar(m,d),c('d1',1),c('d2'),(64,None,62,None,60,None,59,None,57,None,56),.16,.42);[add(mus,tuba(m,.3),c('d1',1)+i*.32,.8) for i,m in enumerate((33,28,33,28,33))];[add(mus,tick(1500 if i%2 else 1100),c('d1',1)+i*.16,.6) for i in range(11)]
seqn(pizz,c('d2'),c('d2',1),(60,63,66,None,72,None),.13,.6);march(c('d2',1),c('d2',2),'m',4,.125,5,.5,1);waltz(c('d2',2),c('d2',3),(79,None,84,None,83,79,81,None,86,None,84,81),.13,.44,lambda m,d:clar(m,d));march(c('d2',3),c('e1'),'t',1,.12,0,.42,1.2)
fanf(c('e1'),c('e1',1),(67,67,72,None,72,76,79,None,84),.105);roll(c('e1')+.4,c('e1',1),.3);march(c('e1',1),c('e1',2),'t',3,.115,2,.46,1.4);march(c('e1',2),c('e15'),'f',1,.12,0,.6,1.5,('C','F','G','C'));seqn(pic,c('e1',2),c('e15'),(91,None,88,None,91,93,91,None,88,None,86,None,84),.12,.2)
add(mus,gong(1.6),c('e15'),.45);[add(mus,glk(m,1.),c('e15')+.3+i*.1,.36,np.sin(i)*.6) for i,m in enumerate((72,76,79,84,88,91,96))];add(mus,hornf([48,55,60,64],c('e15',1)-c('e15')-.2),c('e15')+.2,.6);seqn(marim,c('e15',1),c('e15',2),(60,62,64,65,67,69,71,72,74,76),.085,.5);march(c('e15',2),c('e2'),'s',4,.125,0,.44,.8,('C','F'))
waltz(c('e2'),c('e2',1),(72,None,76,None,79,None,84,None,81,None,79,None),.14,.44);add(mus,pad([53,60,65,69],c('e2',2)-c('e2',1)),c('e2',1),.5);seqn(lambda m,d:glk(m),c('e2',1),c('e2',2),(84,88,91,96,91,88),.14,.4);waltz(c('e2',2),c('g1'),(79,None,76,None,72,None,77,None,74,None,71,None),.155,.46,lambda m,d:clar(m-12,d)*1.2)
march(c('g1'),c('g1',1),'p',2,.13,0,.36,.8);march(c('g1',1),c('g1',2),'m',0,.125,5,.5,1);march(c('g1',2),c('z1'),'t',4,.125,0,.38,1,('C','F','G','C'))
add(mus,crash,c('z1'),.3);march(c('z1'),END-.7,'t',3,.12,0,.34,1.2);stab(END-.72,(([48,55,60,64,67,72],.5,0),));add(mus,cym(),END-.72,.4)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.52,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.7)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.35)
def honk(f=300,d=.34):t=T(d);u=t/d;p=2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*u)))/SR;x=np.zeros(len(t))
def honk(f=310,d=.32):
    t=T(d);u=t/d;p=2*np.pi*np.cumsum(f*(1+.3*np.sin(np.pi*u)))/SR;x=sum(np.sin(p*k)*(np.exp(-((f*k-900)/380)**2)+.5*np.exp(-((f*k-2200)/500)**2)) for k in range(1,14));return np.tanh(x*2)*(.65+.35*np.sin(2*np.pi*34*t))*np.minimum(1,t*50)*np.minimum(1,(d-t)*20)*.42
def waddle(t0,t1,st=.2,g=.9):[(add(fx,squeak(1,900+120*(i%2)),t0+i*st,.12,(-1)**i*.3),add(fx,step(260+60*(i%2)),t0+i*st,g,(-1)**i*.3)) for i in range(int((t1-t0)/st))]
def boots(t0,t1,st=.24,g=1.):
    for i in range(int((t1-t0)/st)):
        for k in range(3):add(fx,step(200+40*k),t0+i*st+k*.008,g*.55,(k-1)*.4)
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
def crowd(d,g=1):
    t=T(d);x=np.zeros(len(t))
    for i in range(16):f=rg.uniform(190,430);v=f*(1+.05*np.sin(2*np.pi*rg.uniform(.6,2.2)*t+rg.uniform(0,6)));p=2*np.pi*np.cumsum(v)/SR;x+=sum(np.sin(p*k)/k**.8 for k in range(1,9))*(.5+.5*np.sin(2*np.pi*rg.uniform(.7,2)*t+rg.uniform(0,6)))
    return (bp(x,500,2600)*.06+bp(rg.standard_normal(len(t)),700,3200)*.25)*np.minimum(1,t*6)*np.minimum(1,(d-t)*6)*g
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);cc=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=cc[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
def sword(d=.9):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*r)*g for f,r,g in((2650,4,1),(3970,5,.7),(5300,7,.5),(6900,9,.3)))*np.minimum(1,t*300)*.28+bp(rg.standard_normal(len(t)),3000,9000)*np.exp(-t*18)*.25
def heel():return step(900)*1.2
def camera():return np.concatenate([tick(3000)*1.2,np.zeros(1200),tick(2200)*1.2])
def coin():t=T(.4);return (np.sin(2*np.pi*1975*t)*(t<.07)+np.sin(2*np.pi*2637*t)*(t>=.07))*np.exp(-t*8)*.6
add(fx,honk(),.1,.7,.3);add(fx,heel(),.55,.9);add(fx,coin(),c('h1',1)+.05,.5);sparkle(c('h1',1)+.1,6,.16)
boots(c('h2'),c('h2',1),.2,1.1);add(fx,heel(),c('h2',1)+.02,1.6);add(fx,heel(),c('h2',1)+.05,1.3,.4);add(fx,drop(900),c('h2',1)+.3,.7,.4);waddle(c('h2',2),c('h3'),.18);add(fx,honk(340,.2),c('h2',2)+.3,.5)
[add(fx,step(300),c('h3',1)+.1+i*.19,.7,(-1)**i*.4) for i in range(5)];add(fx,honk(290),c('h3',1)+.35,.55);add(fx,gull(.24,1700),c('h3',1)+.8,.25,.5)
[add(fx,pop(360+i*60),c('a1')+.14+i*.07,.8,-.5+i*.33) for i in range(4)];boots(c('a1')+.3,c('a1',1),.24,.8);add(fx,wind(1.2),c('a1',1),.5);[add(fx,flip(),c('a1',1)+.15+i*.3,.6) for i in range(4)]
for i in range(5):add(fx,whistle(700,2600,.24),c('a1',2)+i*.26,.1,(-1)**i*.5);add(fx,boom(.6,170,45),c('a1',2)+.24+i*.26,.6,(-1)**i*.5)
add(fx,crowd(1.2),c('a1',2),.5);[add(fx,pop(520+i*50),c('a2')+.1+i*.16,.6,np.sin(i)*.5) for i in range(5)];[add(fx,honk(270+40*(i%3),.22),c('a2',1)+.08+i*.2,.45,np.sin(i*2)*.7) for i in range(6)]
[add(fx,pop(360+i*60),c('a3')+.14+i*.07,.8,-.5+i*.33) for i in range(4)];add(fx,crowd(c('a3',2)-c('a3',1)),c('a3',1),.7);[add(fx,boing(.3,230+20*i),c('a3',1)+.05+i*.5,.5) for i in range(4)];add(fx,honk(330),c('a3',1)+.4,.6);add(fx,boom(.4,160,60),c('a3',2)+.12,.8);sparkle(c('a3',2)+.2,8,.17);add(fx,camera(),c('a3',2)+.6,1.1)
boots(c('b1',1),c('b1',2),.24,1.);add(fx,honk(320),c('b1',1)+.5,.55,.5);[(add(fx,boing(.22,260+50*i),c('b1',2)+.02+i*.3,.6),add(fx,pop(420+90*i),c('b1',2)+.28+i*.3,.8)) for i in range(3)]
for k in(0,1):add(fx,slide(500+200*k,1300+300*k,.22),c('b2',k)+.02,.2);add(fx,bell(88+4*k,1.),c('b2',k)+.2,.4);add(fx,heel(),c('b2',k)+.1,1.)
[add(fx,pop(420+70*i),c('b2',2)+.15+i*.17,.9) for i in range(5)];add(fx,slide(400,1900,.8),c('b2',2)+.02,.2);sparkle(c('b2',3)+.1,9,.18);add(fx,applause(.8),c('b2',3)+.1,.8)
[add(fx,pop(360+i*60),c('c1')+.1+i*.07,.8,-.5+i*.33) for i in range(4)];add(fx,sword(),c('c1')+.35,.6,.5);add(fx,flip()*1.5,c('c1',1)+.02,1.3);sparkle(c('c1',1)+.15,7,.16);add(fx,sword(),c('c1',2)+.06,1.,.4);add(fx,crowd(c('c15')-c('c1',2)),c('c1',2),.6)
add(fx,crowd(c('c15',1)-c('c15')+.1),c('c15'),1.);add(fx,applause(c('c15',1)-c('c15')),c('c15'),.9);boots(c('c15',1),c('c2')-.05,.24,1.3);waddle(c('c15',1)+.1,c('c2'),.18,.6)
add(fx,sword(),c('c2')+.08,1.,-.3);add(fx,tick(3200),c('c2')+.42,1.2,-.4);add(fx,tick(3200),c('c2')+.88,1.2,.5);add(fx,drop(700),c('c2',1)+.75,.6,-.5);add(fx,flip()*1.4,c('c2',2)+.05,1.1);add(fx,slide(500,900,.3),c('c2',2)+.1,.16)
[add(fx,tick(1700+300*(i%2)),c('c2',3)+i*.035,.55,(-1)**i*.4) for i in range(int((c('c2',4)-c('c2',3))/.035))];add(fx,squeak(3,1700),c('c2',3)+.2,.2);add(fx,slide(900,160,.18),c('c2',4)-.02,.3);add(fx,splat()*1.6,c('c2',4)+.16,1.7);add(fx,bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(95*(1+.3*np.sin(2*np.pi*23*T(.3))))/SR)),80,900)*np.exp(-T(.3)*6),c('c2',4)+.02,.9);add(fx,crowd(.7),c('c2',4)+.3,.8)
add(fx,squeak(1,700),c('d1')+.02,.4);[add(fx,pop(420+i*90),c('d1',1)+.02+i*.1,.8,(-1)**i*.5) for i in range(2)];add(fx,honk(190,.5),c('d1',1)+.35,.6);[add(fx,block(500),c('d1',1)+.3+i*.5,.9,.5) for i in range(3)]
add(fx,wind(.6),c('d2')+.1,.5);[(add(fx,pop(420+110*i),c('d2',1)+.06+i*.2,1.,(i-1)*.5),add(fx,honk(280+50*i,.2),c('d2',1)+.16+i*.2,.5,(i-1)*.5)) for i in range(3)];add(fx,slide(500,1400,.2),c('d2',2)+.14,.25);add(fx,slide(1400,600,.2),c('d2',2)+.34,.25);add(fx,pop(330),c('d2',2)+.55,1.2,.5);add(fx,boom(.4,160,60),c('d2',3)+.12,.8);sparkle(c('d2',3)+.2,7,.17)
[add(fx,pop(360+i*60),c('e1')+.1+i*.07,.8,-.5+i*.33) for i in range(4)];add(fx,coin(),c('e1',1)+.15,.6);sparkle(c('e1',1)+.2,8,.18);add(fx,applause(c('e1',2)-c('e1',1)),c('e1',1),.9);boots(c('e1',2),c('e15')-.05,.24,1.1);add(fx,crowd(c('e15')-c('e1',2)),c('e1',2),.9);waddle(c('e1',2),c('e15')-.1,.18,.5)
add(fx,flip()*1.6,c('e15')+.16,1.4);add(fx,slide(400,1500,.45),c('e15')+.16,.2);add(fx,cbell_(1.) if 'cbell_' in globals() else bell(76,1.5),c('e15')+.6,.45);add(fx,slide(300,1500,.28),c('e15',1)+.02,.25);add(fx,pop(700),c('e15',1)+.28,1.);add(fx,camera(),c('e15',2)+.5,1.1);waddle(c('e15',2)+.1,c('e2')-.1,.2,.4)
[add(fx,pop(520+i*60),c('e2')+.1+i*.25,.5,np.sin(i)*.5) for i in range(4)];add(fx,honk(360,.24),c('e2')+.3,.4,.4);add(fx,rubber(.24,350),c('e2',1)+.02,.7);add(fx,pop(260),c('e2',1)+.24,1.6);add(fx,boing(.3,240),c('e2',1)+.28,.6);add(fx,pop(380),c('e2',1)+.52,1.);add(fx,honk(330,.26),c('e2',1)+.6,.6,.5);[add(fx,tick(1900 if i%2 else 1400),c('e2',2)+.05+i*.2,1.1,.5) for i in range(8)];waddle(c('e2',2),c('e2',2)+1.,.18,.35)
add(fx,coin(),c('g1')+.2,.5);[add(fx,pop(420+i*80),c('g1',1)+.2+i*.09,.9,-.6+i*.4) for i in range(4)];add(fx,bleat(620,.3),c('g1',1)+.55,.35,-.6);add(fx,bleat(300,.16),c('g1',1)+.8,.4,-.2);add(fx,quack(520,.16),c('g1',1)+.95,.35,.6)
[add(fx,tick(1500+250*(i%3)),c('g1',2)+.45+i/3.2,.9) for i in range(6) if c('g1',2)+.45+i/3.2<c('z1')-.1];add(fx,bleat(600,.35),c('g1',2)+1.,.3)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,honk(330),K['z2'][1]+.1,.5,.4);sparkle(K['z2'][1]+.05,7,.18)
exec(open('voc.py').read())
