exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==42,len(C)
# ---- nhạc riêng của tập: trống gỗ rỗng Thái Bình Dương, ukulele quạt nhanh, ghi ta trượt, hợp xướng ô ô
AC={'C':(36,[60,64,67,72]),'F':(41,[60,65,69,72]),'G':(43,[59,62,67,71]),'Am':(45,[60,64,69,72]),'Dm':(38,[62,65,69,74]),'E':(40,[59,64,68,71]),'Bb':(46,[58,62,65,70]),'D':(38,[62,66,69,74]),'A':(45,[61,64,69,73]),'Fm':(41,[60,65,68,72])}
def pate(f=420,d=.13):t=T(d);return (np.sin(2*np.pi*f*t)+.7*np.sin(2*np.pi*f*1.52*t)*np.exp(-t*25)+.4*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*50))*np.exp(-t*30)*np.minimum(1,t*1500)+.2*bp(rg.standard_normal(len(t)),1200,5000)*np.exp(-t*130)
def slack(m,d):
    t=T(d);f=mid(m)*(1-.075*np.exp(-t*16))*(1+.012*np.sin(2*np.pi*5.8*t)*np.minimum(1,t*5));p=2*np.pi*np.cumsum(f)/SR
    return bp(sum(np.sin(p*k)/k**1.25*np.exp(-t*(1.2+.5*k)) for k in range(1,9)),200,5000)*np.minimum(1,t*120)*np.minimum(1,(d-t)*22)*.6
def choir(ms,d):
    t=T(d);x=np.zeros(len(t))
    for m in ms:
        for r in(.995,1,1.005):p=2*np.pi*np.cumsum(mid(m)*r*(1+.008*np.sin(2*np.pi*5.2*t+m)))/SR;x+=sum(np.sin(p*k)*np.exp(-(((mid(m)*k)-520)/420)**2)+.35*np.sin(p*k)*np.exp(-(((mid(m)*k)-980)/300)**2) for k in range(1,12))
    return x/len(ms)*np.minimum(1,t*9)*np.minimum(1,(d-t)*9)*.22
def fid(m,d):t=T(d);v=mid(m)*(1+.01*np.sin(2*np.pi*6.2*t)*np.minimum(1,t*6));p=2*np.pi*np.cumsum(v)/SR;return bp(sum(np.sin(p*k)/k for k in range(1,16)),260,5500)*np.minimum(1,t*28)*np.minimum(1,(d-t)*20)*.5
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
LD={'s':slack,'m':lambda m,d:marim(m,.45)*1.3,'l':lambda m,d:flute(m+12,d),'t':lambda m,d:trump(m,d),'k':lambda m,d:pluck(m,min(d*1.6,.6),.9),'v':lambda m,d:steel(m,.5),'c':lambda m,d:choir([m-12,m],d)*1.5}
PT=[430,0,350,350,430,0,350,280,0,430,350,0,430,350,280,350]
ML=[[79,None,None,81,None,84,None,None,83,None,81,79,None,None,76,None],[76,None,79,None,81,None,None,79,84,None,None,83,81,None,79,None],[72,74,76,None,79,None,81,None,79,None,76,74,72,None,None,None],[84,None,84,None,86,84,81,None,79,None,81,None,84,None,None,None]]
def pasi(t0,t1,ch=('C','F'),lead='s',g=.36,dr=1,v=0,e=.12,up=0):
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%16;r,c=AC[ch[(i//16)%len(ch)]] if len(ch)<3 else AC[ch[(i//8)%len(ch)]];c=[m+up for m in c]
        if PT[j]:add(mus,pate(PT[j]),q,.5*dr,(-1)**j*.45)
        if j in(0,6,8,14):add(mus,taiko(64,.4),q,.62*dr)
        if j in(4,12):add(mus,clap(),q,.42*dr)
        if j%2==0:add(mus,uke(c[:3],.2,(j//2)%2),q,.5 if j%4==0 else .36,-.3)
        elif j%4==3:add(mus,uke(c[:3],.14,1),q,.26,-.3)
        if j in(0,3,6,8,11,14):add(mus,sub(r+up-(12 if r>43 else 0)+(0 if j in(0,8) else 7 if j in(3,11) else 12),e*2),q,.5)
        add(mus,shaker(),q,.16*dr,.35);m=ML[(v+i//16)%4][j]
        if m:add(mus,LD[lead](m+up,e*2.4),q,g*(1.25 if lead=='s' else 1),.2)
def pdrum(t0,t1,g=1,e=.1,P='x.oxx.ox.xoxx.oo'):
    for i in range(int((t1-t0-.03)/e)):
        k=P[i%len(P)]
        if k=='x':add(mus,taiko(72,.35),t0+i*e,.85*g);add(mus,pate(300),t0+i*e,.5*g,.3)
        elif k=='o':add(mus,pate(470),t0+i*e,.6*g,-.4)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def steps(t0,t1,ms,d=.2,g=.8,off=None):
    for i in range(int((t1-t0-.04)/d)):
        m=ms[i%len(ms)]
        if m:add(mus,tuba(m,d*.85),t0+i*d,g)
        if off:add(mus,off(i),t0+i*d+d/2,.4,.3)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.42);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.4)
def roll(t0,t1,g=.4,f=1):
    n=int((t1-t0-.03)/.05)
    for i in range(n):add(mus,sn,t0+i*.05,g*(.35+.65*i/max(1,n))*f,.1)

add(mus,crash,0,.35);pasi(C[0],C[1],('C','F'),'s',.42,1.2,0)
[add(mus,bell(m+12,1.4),C[1]+i*.2,.28,np.sin(i)*.5) for i,m in enumerate((76,72,67,72,64))];add(mus,pad([48,55,60,64],C[2]-C[1]),C[1],.55);add(mus,crash,C[2],.3);pasi(C[2]+.1,C[3],('F','G'),'t',.36,1.2,1)
seqn(lambda m,d:slack(m,d),C[3],C[4],(60,64,67,72,74,76,79),.16,.45);add(mus,pad([48,55,60,64],C[4]-C[3]),C[3],.45);dream(C[4],C[5]-.12,[45,52,57,60],(69,76,72,81,79,84,76,88),.5,.12);pasi(C[5],C[6],('F','G'),'c',.4,1.2,3)
pasi(C[6],C[7],('C',),'m',.42,1.1,0);w=wt('a1');steps(C[7],w[9]-.05,(33,31),.24,.9,lambda i:pate(300));pasi(w[9]-.05,C[8],('G','C'),'v',.44,1.3,1)
pasi(C[8],C[9],('C','F'),'c',.46,1.2,0);[add(mus,tuba(m,.24),C[9]+.05+i*.28,.9) for i,m in enumerate((36,35,34,33,32,31)) if C[9]+i*.28<C[10]-.15];seqn(clar,C[9],C[10],(67,66,65,64,63,62),.28,.36,.24)
pasi(C[10],C[11],('Am','F'),'k',.42,1,2);w=wt('b1');steps(C[11],C[12],(36,43,38,43),.19,.95,lambda i:marim((72,76,79,76)[i%4],.2));stab(w[7]-.03,(([53,60,65,69],.3,0),))
w=wt('b2');steps(C[12],w[4]-.05,(33,33,36,36),.15,.8,lambda i:tick(1400));pasi(w[4]-.05,C[13],('C','F'),'s',.4,1,1,.13);pasi(C[13],w[12]-.05,('G',),'s',.4,1,2,.13);steps(w[12]-.05,C[14],(33,33,36,38),.14,.85,lambda i:tick(1700))
stab(C[14],(([44,50,56,62],.3,0),));seqn(fid,C[14]+.3,C[15],(72,71,69,68,67,65,64,62,60),.14,.34,.24);wahwah(C[15]-.75,mus,.26,(62,61,60,57))
pasi(C[15],C[16],('F','C'),'c',.42,1.1,3);w=wt('c1');roll(C[16],w[4]-.05,.35);q=w[4]-.02;seqn(lambda m,d:slack(m,d),q,q+.8,(60,67,72,79,84,88),.11,.5,.24);stab(q+.75,(([48,55,60,64,67],.4,0),));pasi(q+1.1,C[17],('C',),'t',.36,1.2,3)
[(add(mus,taiko(52,.7),C[17]+i*.3,.9),add(mus,tick(1500 if i%2 else 1900),C[17]+i*.3,.8)) for i in range(5) if C[17]+i*.3<C[18]-.05];add(mus,pad([45,52,57,60],C[18]-C[17]),C[17],.55);seqn(fid,C[17],C[18],(69,None,71,None,72,None,74,None,76),.15,.3,.3)
pdrum(C[18],C[19],1.,.095);add(mus,choir([60,64,67,72],C[19]-C[18]+.1),C[18],.9);add(mus,crash,C[19],.6);pasi(C[19],C[20],('C','F','G'),'t',.42,1.4,3,.115)
seqn(lambda m,d:slack(m,d),C[20],C[21],(76,None,74,None,72,None,69,None,67),.15,.44,.4);add(mus,pad([41,48,53,57],C[21]-C[20]),C[20],.55);add(mus,bell(96,1.5),wt('c3')[2]+.12,.4)
stab(C[21],(([45,51,57,63],.35,0),));steps(C[22],C[23],(33,36,32,35),.24,.8,lambda i:rim());seqn(pizz,C[22],C[23],(57,None,60,None,63,None,62,None,65),.14,.5,.25)
stab(C[23],(([48,60,64,67],.14,0),([53,60,65,69],.3,.2)));w=wt('d2');pasi(C[24],w[5]-.05,('F',),'s',.44,.8,2,.13);pasi(w[5]-.05,C[25],('C','G'),'v',.46,1.3,3);pasi(C[25],C[26],('F','C','G','C'),'m',.46,1.2,0)
[add(mus,pluck(m,.4,.9),C[26]+i*.19,.5,.1) for i,m in enumerate((67,67,69,67,72,71)) if C[26]+i*.19<C[27]-.1];add(mus,choir([55,60,64],1.1),C[26]+.1,.5);seqn(fid,C[27],C[28],(68,None,67,None,65,None,63),.17,.38,.34);add(mus,pad([41,48,53,56],C[28]-C[27]),C[27],.6)
w=wt('e1');[(add(mus,accor([m-12,m],.2),C[28]+i*.13,.36),add(mus,tuba((36,43)[i//3%2],.2),C[28]+i*.13,.6 if i%3==0 else 0)) for i,m in enumerate((72,76,79,84,79,76,77,79,81)) if C[28]+i*.13<C[29]-.05]
q=w[5]-.02;roll(C[29],q,.3);seqn(lambda m,d:slack(m,d),q,q+.7,(88,84,79,72,67,60),.1,.5,.22);stab(q+.62,(([45,52,57,60],.34,0),));pasi(C[30],C[31],('C','F','G','C'),'t',.4,1.3,3,.118)
pasi(C[31],C[32],('F',),'l',.4,1,0,.125);[add(mus,marim(m,.3),C[32]+.05+i*.075,.5,np.sin(i)*.6) for i,m in enumerate((60,62,64,65,67,69,71,72,74))];pasi(C[32]+.72,C[33],('G',),'k',.4,1,1);[add(mus,tuba(m,.3),C[33]+i*.3,.8) for i,m in enumerate((33,32,31,30,29)) if C[33]+i*.3<C[34]-.1];seqn(clar,C[33],C[34],(64,63,62,60,59),.3,.36,.28)
pasi(C[34],C[35],('C','G'),'s',.42,1.2,1,.115);q=wt('f2')[6];seqn(lambda m,d:steel(m,.4),C[35],C[36],(84,81,79,76,74,72,69,67,64),.11,.4);pasi(C[36],C[37],('F','C'),'c',.46,1.4,3,.115)
pdrum(C[37],C[37]+.55,.8);pasi(C[37]+.5,C[38],('C','F','G'),'t',.42,1.4,3,.115);[add(mus,tick(1500 if i%2 else 1900),C[38]+i*.13,.8) for i in range(9)];seqn(marim,C[38],C[39],(60,64,67,72,76,79,84,79,84,88),.12,.44,.4)
pasi(C[39],C[40],('C','Am','F','G'),'s',.4,1,0);pasi(C[40],END-.6,('C','F','G','C'),'c',.42,1.2,0);add(mus,crash,C[40],.3)
[add(mus,uke([60,64,67,72],.5),END-.72,.8)];add(mus,choir([60,64,67,72],.6),END-.7,.8);add(mus,taiko(56,.6),END-.7,1.);add(mus,crash,END-.7,.25)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
KD={'whip':0,'drop':1,'zoom':2,'spin':3,'shake':4,'blocks':2,'ink':1,'iris':3,'bars':4}
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+KD[q[1]]*60),q[0]+.12,.35)
def thud(f=120):t=T(.2);return np.sin(2*np.pi*(f*t+f*.8*(1-np.exp(-35*t))/35))*np.exp(-t*20)+.5*bp(rg.standard_normal(len(t)),200,1400)*np.exp(-t*50)
def creak(d=.3):t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(60+90*t/d)/SR)),500,2600)*np.minimum(1,t*30)*np.minimum(1,(d-t)*20)*.3
def crowd(d,g=1):
    t=T(d);x=np.zeros(len(t))
    for i in range(16):f=rg.uniform(190,430);v=f*(1+.05*np.sin(2*np.pi*rg.uniform(.6,2.2)*t+rg.uniform(0,6)));p=2*np.pi*np.cumsum(v)/SR;x+=sum(np.sin(p*k)/k**.8 for k in range(1,9))*(.5+.5*np.sin(2*np.pi*rg.uniform(.7,2)*t+rg.uniform(0,6)))
    return (bp(x,500,2600)*.06+bp(rg.standard_normal(len(t)),700,3200)*.3)*np.minimum(1,t*6)*np.minimum(1,(d-t)*6)*g
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);c=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=c[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
def fwk(t,g=1,pan=0):
    add(fx,whistle(700,2600,.28),t-.3,.16*g,pan);add(fx,boom(.7,180,45),t,.8*g,pan)
    for i in range(16):add(fx,tick(rg.uniform(2500,6500)),t+.08+rg.uniform(0,.5),.45*g*rg.uniform(.3,1),pan+rg.uniform(-.3,.3))
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
def coin():t=T(.4);return (np.sin(2*np.pi*1975*t)*(t<.07)+np.sin(2*np.pi*2637*t)*(t>=.07))*np.exp(-t*8)*.6
def snore(d=.7):t=T(d);return bp(rg.standard_normal(len(t)),120,700)*(.5+.5*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/d)**2*1.4
def motor(d,f=70):t=T(d);p=2*np.pi*np.cumsum(f*(1+.25*np.minimum(1,t*2)))/SR;return bp(np.tanh(2*sum(np.sin(p*k)/k**.5 for k in range(1,18)))*(1+.5*np.sin(2*np.pi*31*t)),70,1500)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.4
def cbell(d=1.6,m=60):t=T(d);f=mid(m);return sum(np.sin(2*np.pi*f*r*t)*g*np.exp(-t*q) for r,g,q in((.5,.5,1.4),(1,1,2),(1.19,.6,2.6),(1.5,.4,3.2),(2,.6,4),(2.74,.3,6),(3.76,.2,9)))*np.minimum(1,t*800)*.45
def splashf(t,g=1):add(fx,water(.7),t,1.3*g);add(fx,splat(),t,.7*g);add(fx,boom(.5,110,40),t,.8*g)
for a,b in((0,1),(4,5),(7,11),(16,17),(24,26),(28,30),(31,36),(37,38)):add(fx,ocean(C[b]-C[a]),C[a],.3)
[add(fx,step(420),.1+i*.14,.9,.4) for i in range(13)];add(fx,flip()*1.4,.3,.9,.3);add(fx,boing(.4,300),.95,.4);add(fx,gull(.28,1500),1.35,.3,-.6)
add(fx,snore(.75),C[1]+.15,.9);add(fx,whistle(900,1300,.3),C[1]+.75,.1);[add(fx,buzz(.09,900),C[2]-.12+i*.13,.5) for i in range(3)];w=wt('h2');add(fx,boing(.4,240),C[2]+.1,.5);add(fx,pop(640),w[9]-.05,1.);add(fx,flip()*1.5,w[9]-.08,1.)
add(fx,flip(),C[3]+.2,.9);add(fx,slide(300,1600,.6),C[4]+.2,.22);sparkle(C[4]+.25,12,.16,.05);[add(fx,pop(400+i*45),C[5]+.15+i*.05,.5,np.sin(i)*.5) for i in range(11)]
add(fx,buzz(.5,180),C[6]+.1,.3);sparkle(C[6]+.1,6,.18);w=wt('a1');add(fx,pop(480),C[7]+.08,.9,.5);add(fx,pop(760),w[9],.9,-.5);add(fx,bell(88,1.),w[9]+.05,.4,-.4)
add(fx,crowd(C[9]-C[8]),C[8],.4);add(fx,slide(600,300,.5),C[9]+.35,.2);add(fx,gull(.22,1700),C[9]+.8,.3,.6)
[add(fx,thud(110+i*20),C[10]+.12+i*.2,.8) for i in range(4)];w=wt('b1');[add(fx,boing(.3,210+i*40),C[11]+.1+i*.33,.5,-.3) for i in range(3)];add(fx,squeak(2,1900),w[7]+.05,.5,.4);add(fx,pop(700),w[7]-.03,.9)
w=wt('b2');[add(fx,tick(1900+400*(i%3)),C[12]+.05+i*.055,.8,.5) for i in range(28) if C[12]+.05+i*.055<C[13]-.05];add(fx,whistle(1300,1900,.35),w[4]+.05,.14,-.5);[add(fx,tick(1900+400*(i%3)),C[13]+.05+i*.055,.8,-.5) for i in range(26) if C[13]+.05+i*.055<C[14]-.05];add(fx,snore(.6),C[13]+.15,.35,.5)
[add(fx,flip()*1.3,C[14]+.1+i*.14,.9,(-1)**i*.5) for i in range(9)];[add(fx,coin(),C[14]+.2+i*.27,.35,np.sin(i)*.6) for i in range(4)];add(fx,bleat(260,.4),C[14]+.7,.2)
[add(fx,thud(110+i*15),C[15]+.26+i*.13,1.) for i in range(4)];add(fx,crowd(C[16]-C[15]),C[15],.4);q=wt('c1')[4]-.02;add(fx,rubber(.2,300),q-.2,.6);splashf(q,.7);add(fx,slide(350,1500,.36),q,.3);add(fx,slide(1500,400,.34),q+.38,.25);splashf(q+.74,1.2);add(fx,crowd(.8),q+.85,.45)
[add(fx,tick(2200),C[17]+i*.3,1.) for i in range(5)];add(fx,crowd(C[18]-C[17]),C[17],.3);[add(fx,cbell(1.6,60-(i%2)*3),C[18]+.02+i*.28,1.) for i in range(4)];w=wt('c2');add(fx,boom(1.,160,34),C[19]+.02,1.5);[fwk(C[19]+.15+i*.24,.7,(-1)**i*.5) for i in range(5)];add(fx,crowd(C[20]-C[19]),C[19],.7);add(fx,cbell(1.6,60),C[19],.7)
q=wt('c3')[2]+.12;add(fx,slide(500,2200,.2),q-.2,.3);add(fx,pop(300),q,1.3);add(fx,whoosh(.4,300,5000,.3),q-.05,1.);sparkle(q+.1,8,.16);add(fx,flip(),q+.35,.7)
[add(fx,pop(380+i*60),C[22]+.12+i*.12,.8) for i in range(3)];add(fx,squeak(2,1200),C[22]+.6,.25)
add(fx,bell(91,1.4),C[23]+.05,.5);[add(fx,coin(),C[23]+.08+i*.12,.5,np.sin(i)*.6) for i in range(5)];w=wt('d2');add(fx,whistle(1500,2200,.25),C[24]+.15,.14);add(fx,slide(1400,500,.3),w[5]-.05,.25);[add(fx,coin(),w[5]+.25+i*.1,.45,np.sin(i*2)*.6) for i in range(6)];add(fx,pop(640),w[11]-.03,1.);add(fx,bell(93,1.4),w[11]+.02,.5);add(fx,crowd(1.),w[11]+.1,.4)
sparkle(C[26]+.1,6,.15,.1);add(fx,crowd(C[27]-C[26]),C[26],.3);add(fx,wind(.5),C[27]+.02,1.);add(fx,slide(900,250,.7),C[27]+.2,.25);[add(fx,drop(600),C[27]+.55+i*.38,.5) for i in range(3)]
[add(fx,thud(110+i*15),C[28]+.26+i*.13,1.) for i in range(4)];add(fx,creak(.3),C[28]+.3,.6);q=wt('e1')[5]-.02;splashf(q,.7);add(fx,slide(350,1500,.3),q,.3);add(fx,slide(1500,400,.28),q+.32,.25);splashf(q+.61,1.2);w=wt('e1');add(fx,pop(520),C[30]+.05,.9,-.4);add(fx,pop(760),w[11]-.03,1.,.4);add(fx,crowd(.9),w[11]+.1,.4);sparkle(w[11]+.05,6,.15)
add(fx,boing(.35,260),C[31]+.1,.45);add(fx,pop(600),C[32]+.6,.8);[add(fx,pop(420+i*40),C[32]+.06+i*.055,.5,-.5+i*.12) for i in range(9)];add(fx,snore(.6),C[33]+.45,.5,.2)
add(fx,motor(C[36]-C[34],85),C[34],.8);add(fx,wind(C[35]-C[34]),C[34],.4);add(fx,slide(1500,400,.5),C[35]+.35,.3);[add(fx,tick(2300-i*90),C[35]+.3+i*.06,.8) for i in range(11)];add(fx,pop(560),C[36]+.05,.9,-.5);add(fx,pop(800),wt('f2')[13]-.03,1.,.5);add(fx,crowd(C[37]-C[36]),C[36],.6);sparkle(C[36]+.2,8,.14,.09)
[fwk(C[37]+.12+i*.3,.8,(-1)**i*.5) for i in range(6)];add(fx,crowd(C[38]-C[37]),C[37],.6);[add(fx,tick(2100+300*(i%2)),C[38]+.06+i*.055,.8) for i in range(12)];add(fx,cbell(1.2,67),C[38]+.8,.5)
[add(fx,tick(1500+150*(i%7)),C[39]+.8+i/4.5,.7) for i in range(12)];[add(fx,pop(420+i*50),C[39]+.1+i*.07,.55,-.5+i*.15) for i in range(7)];add(fx,squeak(2,1100),C[39]+2.2,.25)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
sparkle(K['z2'][1]+.05,7,.2)
exec(open('voc.py').read())
