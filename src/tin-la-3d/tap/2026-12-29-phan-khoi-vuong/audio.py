exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==43,len(C)
CC2={'C':(36,[60,64,67]),'G':(43,[59,62,67]),'F':(41,[60,65,69]),'Am':(45,[60,64,69]),'D':(38,[62,66,69]),'E':(40,[59,64,68])}
def didge(d,m=33,f=3.4,g=1):
    t=T(d);p=2*np.pi*mid(m)*t;x=sum(np.sin(p*k)/k**.6 for k in range(1,18));wah=.5+.5*np.sin(2*np.pi*f*t);y=bp(x,60,420)*.7+bp(x,500,1100)*wah*.8+bp(x,1300,2100)*(1-wah)*.4
    return y*np.minimum(1,t*14)*np.minimum(1,(d-t)*14)*.22*g
def banjo(m,d=.32):
    k=(m,d,'b')
    if k not in PC:PC[k]=pluck(m,d,1.4)*np.exp(-np.arange(int(d*SR))/SR*5)+.25*np.concatenate([bp(rg.standard_normal(400),1500,8000)*np.exp(-np.arange(400)/60),np.zeros(int(d*SR)-400)])
    return PC[k]
def harm(ms,d):t=T(d);v=1+.012*np.sin(2*np.pi*5.8*t);x=sum(np.sin(2*np.pi*np.cumsum(mid(m)*v)/SR*k+k)/k**.9 for m in ms for k in range(1,9));return bp(np.tanh(x*.5),350,4200)*np.minimum(1,t*22)*np.minimum(1,(d-t)*16)*.42
def kazoo(m,d):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1+.015*np.sin(2*np.pi*6*t))*(1-.06*np.exp(-t*30)))/SR;return bp(np.tanh(3*np.sin(p)+1.2*np.sin(2*p)),350,3600)*np.minimum(1,t*50)*np.minimum(1,(d-t)*24)*.4
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
ROLL=[0,1,2,3,1,2,3,1]
TUN=[[67,None,72,None,74,76,74,72,76,None,79,None,76,74,72,None],[79,79,76,None,79,None,81,79,76,74,72,74,76,None,None,None],[84,None,83,81,79,None,76,79,81,None,79,76,74,None,None,None],[72,74,76,72,79,None,76,None,74,72,69,72,67,None,None,None]]
def bush(t0,t1,ch=('C','F'),lead='b',g=.34,dr=1,v=0,up=0,b=.3):
    e=b/2;t1-=.05
    for i in range(int((t1-t0)/e+.01)):
        q=t0+i*e;j=i%8;r,c=CC2[ch[(i//8)%len(ch)]];c4=c+[c[0]+12]
        if j in(0,4):add(mus,kick,q,.6*dr);add(mus,tuba(r+up-(0 if j==0 else 5),e*1.8),q,.62)
        if j in(2,6):add(mus,sn,q,.34*dr);add(mus,harm([m+up for m in c],e*.9),q,.26,-.35)
        if j%2==1:add(mus,block(1500),q,.3*dr,.45)
        add(mus,brush(.05),q,.24*dr,.2);add(mus,banjo(c4[ROLL[j]]+up+12,.26),q,.36,-.25)
        m=TUN[v][i%16]
        if m:x=banjo(m+up+12,.4) if lead=='b' else harm([m+up],e*1.7) if lead=='h' else kazoo(m+up,e*1.6) if lead=='k' else flute(m+up+12,e*1.8) if lead=='f' else trump(m+up,e*1.5);add(mus,x,q,g*(1.6 if lead=='b' else 1.1),.25)
def out(t0,t1,m=33,mel=None,st=.17,dr=1):
    add(mus,didge(t1-t0-.03,m),t0,.9)
    for i in range(int((t1-t0-.05)/st)):
        if i%4==0:add(mus,taiko(66,.4),t0+i*st,.55*dr)
        if i%4 in(1,3):add(mus,block(1250 if i%4==1 else 1650),t0+i*st,.7*dr,.4)
        if mel:
            k=mel[i%len(mel)]
            if k is not None:add(mus,flute(m+36+k,st*1.7),t0+i*st,.4,.2)
def oom(t0,t1,ms=(36,31),c=([60,64,67],[59,62,67]),b=.3,g=1):
    for i in range(int((t1-t0-.05)/(b/2)+.01)):
        q=t0+i*b/2
        if i%2==0 and i%4==0:add(mus,tuba(ms[(i//4)%len(ms)],.2),q,.8*g);add(mus,kick,q,.5)
        if i%4==2:add(mus,uke(c[(i//4)%len(c)],.15),q,.55*g,-.2);add(mus,rim(),q,.7,.3)
def wah(t0,ms=(62,61,60,58),g=.36):wahwah(t0,mus,g,ms)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.4);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.4)
bush(C[0],C[1],('C',),'b',.36,1.1,0);[add(mus,kazoo(m,.1),C[1]+.04+i*.15,.45) for i,m in enumerate((60,64,67,72,76)) if C[1]+.04+i*.15<C[2]-.06];[add(mus,tuba(36+(i%2)*7,.12),C[1]+.04+i*.15,.7) for i in range(5)]
bush(C[2],C[3],('F',),'k',.32,1,1);[add(mus,marim(m,.4),C[3]+i*.12,.55) for i,m in enumerate((60,62,64,65,67,69,71,72)) if C[3]+i*.12<C[4]-.06];[add(mus,kick,C[3]+i*.12,.5) for i in range(7)]
out(C[4],C[5],33,[None,12,None,10,7,None,5,7]);add(mus,pad([48,55,60,64,67,72],C[6]-C[5]),C[5],.55);[add(mus,bell(m,1.1),C[5]+.1+i*.16,.26,np.sin(i)) for i,m in enumerate((72,76,79,84,88,91,96,91,88,84)) if C[5]+.1+i*.16<C[6]-.15]
for i in range(int((C[7]-C[6]-.05)/.28)):add(mus,tuba((33,33,36,32,33)[i%5],.2),C[6]+i*.28,.8);add(mus,rim(),C[6]+.14+i*.28,.8);add(mus,clar((57,60,63,56,57)[i%5],.14),C[6]+.14+i*.28,.3,.3)
oom(C[7],C[8],(31,36),b=.32);add(mus,crash,C[8],.25);bush(C[8],C[9],('C','G'),'h',.36,1.2,0)
out(C[9],C[10],36,[0,None,3,None,7,None,3,None],.16);bush(C[10],C[11],('C','G'),'t',.3,1.2,1,0,.26)
[add(mus,pad([48,52,55,59,64],C[12]-C[11]),C[11],.4)];[add(mus,trump(m,d),C[11]+z,.42) for m,d,z in((67,.2,.05),(72,.2,.3),(76,.2,.55),(79,.55,.8))];[add(mus,taiko(70,.3),C[11]+.05+i*.25,.6) for i in range(5)];bush(C[12],C[13],('F',),'h',.34,1.2,2)
add(mus,brass([42,48,54],.5),C[13],.4);[add(mus,pizz(m,.25),C[14]+i*.17,.5,(-1)**i*.4) for i,m in enumerate((55,None,57,None,58,60,61,62,63,64,65,66)) if m and C[14]+i*.17<C[15]-.08];[add(mus,tuba(m,.16),C[14]+i*.34,.6) for i,m in enumerate((31,30,29,28,27,26)) if C[14]+i*.34<C[15]-.1]
stab(C[15],(([46,52,58],.24,0),([45,51,57],.3,.28)));bush(C[16],C[17],('C','G'),'f',.36,1.1,1)
t=W_('c1',4);[add(mus,marim(m,.4),C[17]+i*.12,.42,np.sin(i*2)*.5) for i,m in enumerate((72,79,76,79,74,79,76,79,71,79)) if C[17]+i*.12<t-.05];[add(mus,upbass(m,.3),C[17]+i*.48,.6) for i,m in enumerate((36,33,38)) if C[17]+i*.48<t-.1];stab(t,(([48,55,60,64],.16,0),([48,55,60,64],.12,.18),([53,60,65,69],.3,.34)))
dream(C[18],C[19]-.05,[45,52,57,60],(69,76,72,81,79,76,84,81),.5,.14);[add(mus,taiko(52,.3),C[18]+i*.36,.8) for i in range(3)]
[add(mus,kazoo(m,.13),C[19]+i*.15,.4) for i,m in enumerate((67,64,67,64)) if C[19]+i*.15<C[20]-.05];add(mus,tuba(36,.3),C[19],.7);[(add(mus,brass([33,39,45],.1),C[20]+i*.2,.4),add(mus,sn,C[20]+i*.2,.6)) for i in range(3)]
for i in range(int((C[22]-C[21]-.03)/.18)):add(mus,tuba((29,36)[i%2],.14),C[21]+i*.18,.85);add(mus,kick,C[21]+i*.18,.6);add(mus,clar((60,61,63,61,64)[i%5],.12),C[21]+i*.18,.35)
for i in range(int((C[23]-C[22]-.03)/.105)):
    q=C[22]+i*.105
    if i%4==0:add(mus,boom(.2,220,80),q,.6);add(mus,tuba(36 if i%8==0 else 31,.18),q,.8)
    if i%4==2:add(mus,clap(),q,.5);add(mus,hat,q,.5)
    add(mus,block(900+300*(i%3)),q,.45,(-1)**i*.4);add(mus,banjo((72,76,79,84)[i%4],.2),q,.4)
add(mus,didge(C[24]-C[23]-.03,31,5),C[23],.6);[add(mus,harm([m],.24),C[23]+i*.25,.42) for i,m in enumerate((67,65,63,60)) if C[23]+i*.25<C[24]-.1]
[add(mus,bell(m,1.),C[24]+i*.25,.3) for i,m in enumerate((76,72,79,76,72,69,72)) if C[24]+i*.25<C[25]-.1];add(mus,pad([53,57,60,64],C[25]-C[24]),C[24],.5);[add(mus,upbass(m,.4),C[24]+i*.5,.5) for i,m in enumerate((29,36,29)) if C[24]+i*.5<C[25]-.1]
[add(mus,pizz(m,.3),C[25]+i*.15,.5) for i,m in enumerate((60,64,67,64,60,None,66)) if m and C[25]+i*.15<C[26]-.05];add(mus,slide(1200,300,.7),C[26]+.05,.2);[add(mus,xx,C[26]+z,.8) for xx,z in((kick,.0),(kick,.3),(kick,.6))];[add(mus,banjo(m,.3),C[26]+i*.09,.5) for i,m in enumerate((84,81,79,76,74,72,69,67,64,62)) if C[26]+i*.09<C[27]-.08]
bush(C[27],C[28],('Am','G'),'b',.36,1,3);oom(C[28],C[29],(33,40),([57,60,64],[56,59,64]),.32);[add(mus,harm([m],d),C[28]+z,.4) for m,d,z in((76,.2,.1),(75,.2,.42),(76,.4,.74))]
stab(C[29],(([48,60,64,67],.24,.0),([48,60,64,67],.12,.3),([48,60,64,67],.12,.45),([53,60,65,69],.3,.6)));t=W_('e1',3);[add(mus,sn,C[29]+.9+i*.05,.08+.02*i) for i in range(int(max(0,(t-C[29]-.95)/.05)))] if t>C[29]+1 else None;bush(max(t,C[29]+.95),C[30],('C','F','G'),'t',.36,1.2,2);bush(C[30],C[31],('C',),'h',.36,1.2,0)
t=W_('e2',4)-.05;[add(mus,upbass(m,.2),C[31]+i*.2,.6) for i,m in enumerate((36,38,40,41,43)) if C[31]+i*.2<t-.05];[add(mus,uke([60,64,67],.12),C[31]+.1+i*.2,.45) for i in range(4) if C[31]+.1+i*.2<t-.05];oom(t,C[32],(36,31),b=.24,g=1.1)
add(mus,pad([50,57,61,64,69],C[33]-C[32]),C[32],.5);[add(mus,marim(m,.6),C[32]+.05+i*.2,.45,np.sin(i)*.5) for i,m in enumerate((69,73,76,81,76,73)) if C[32]+.05+i*.2<C[33]-.1]
stab(C[33],(([43,55,59,62],.2,0),([43,55,59,65],.35,.3)));bush(C[34],C[35],('C','G','F'),'b',.4,1.4,2,2,.21)
bush(C[35],C[36],('Am',),'k',.36,1.3,3,0,.22);bush(C[36],C[37],('E',),'b',.36,1.3,3,0,.22);[(add(mus,tuba(m,.24),C[37]+i*.26,.9),add(mus,taiko(60,.3),C[37]+i*.26,.7)) for i,m in enumerate((36,31,36,31,36)) if C[37]+i*.26<C[38]-.1];[add(mus,kazoo(m,.11),C[37]+.13+i*.26,.35) for i,m in enumerate((72,71,72,71)) if C[37]+.13+i*.26<C[38]-.1]
[add(mus,uke(c,.3),C[38]+i*.24,.5,-.2) for i,c in enumerate(([60,64,67],[65,69,72],[67,71,74],[60,64,67],[65,69,72],[67,71,74],[72,76,79],[67,71,74])) if C[38]+i*.24<C[39]-.05];[add(mus,flute(m,.3),C[38]+i*.24,.34,.2) for i,m in enumerate((84,None,88,86,84,None,81,83)) if m and C[38]+i*.24<C[39]-.1];[add(mus,upbass(m,.35),C[38]+i*.48,.6) for i,m in enumerate((36,41,43,36)) if C[38]+i*.48<C[39]-.1]
bush(C[39],C[40],('G','C'),'b',.36,1.2,3,0,.26);bush(C[40],C[41],('C','Am','F','G'),'h',.38,1.1,1);bush(C[41],END-.55,('C','F','G','C'),'b',.36,1.1,0);add(mus,crash,C[41],.3)
[add(mus,banjo(m,.32),END-.72+i*.03,.5) for i,m in enumerate((60,64,67,72,76,79,84))];add(mus,tuba(36,.4),END-.7,.9);add(mus,harm([60,64,67],.5),END-.7,.4)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
KD={'whip':0,'drop':1,'zoom':2,'spin':3,'shake':4,'blocks':2,'ink':1,'iris':3,'bars':4}
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+KD[q[1]]*60),q[0]+.12,.4)
def grunt(f0=130,d=.18):t=T(d);u=t/d;p=2*np.pi*np.cumsum(f0*(1+.4*np.sin(np.pi*u)))/SR;return bp(np.tanh(1.5*sum(np.sin(p*k)/k**.7 for k in range(1,12)))*(1+.4*np.sin(2*np.pi*38*t)),150,1500)*np.sin(np.pi*u)**.6*.5
def plop(f=300):t=T(.16);return np.sin(2*np.pi*np.cumsum(f*(1+2.2*(t/.16)**2))/SR)*np.exp(-t*18)+.6*np.sin(2*np.pi*90*t)*np.exp(-t*30)
def thud(f=120):t=T(.2);return np.sin(2*np.pi*(f*t+f*.8*(1-np.exp(-35*t))/35))*np.exp(-t*20)+.5*bp(rg.standard_normal(len(t)),200,1400)*np.exp(-t*50)
def cric(d):t=T(d);return np.sin(2*np.pi*4000*t)*(np.sin(2*np.pi*27*t)>0)*(np.sin(2*np.pi*1.7*t)>.1)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.22
def haha(n=5,f0=300):
    o=np.zeros(int(.12*n*SR)+5000)
    for i in range(n):x=grunt(f0*(1.1-.04*i),.09);k=int(i*.12*SR);o[k:k+len(x)]+=x
    return o
def growl(d=.5,f0=80):t=T(d);p=2*np.pi*np.cumsum(f0*(1+.2*np.sin(2*np.pi*2*t)))/SR;return bp(np.tanh(2*sum(np.sin(p*k)/k**.6 for k in range(1,14)))*(1+.7*np.sin(2*np.pi*27*t)),100,1300)*np.minimum(1,t*15)*np.minimum(1,(d-t)*12)*.45
def clang(f=700):t=T(.4);return sum(np.sin(2*np.pi*f*q*t)*np.exp(-t*r_)*g for q,r_,g in((1,9,1),(2.32,13,.7),(3.9,20,.5),(5.7,30,.3)))*.5+bp(rg.standard_normal(len(t)),2000,9000)*np.exp(-t*80)*.6
add(fx,grunt(140,.3),.25,.8);add(fx,grunt(160,.3),.75,.7);[(add(fx,plop(280+i*40),C[1]+.06+i*.15,1.3,-.2+i*.1),add(fx,thud(130),C[1]+.27+i*.15,.7,.4)) for i in range(5)]
add(fx,thud(150),C[2]+.2,1.,-.5);add(fx,thud(110),C[2]+.3,1.,.5);[add(fx,rim(),C[2]+.45+i*.07,.7,-.5) for i in range(4)];[add(fx,thud(100+i*18),C[3]+.14+i*.12,1.) for i in range(7)]
add(fx,cric(C[5]-C[4]),C[4],.6,.5);add(fx,thud(90),C[5]+.22,1.2);add(fx,bell(96,1.4),C[5]+.4,.3)
def shut():return np.concatenate([bp(rg.standard_normal(900),2000,9000)*np.exp(-np.arange(900)/120),np.zeros(1500),bp(rg.standard_normal(1200),1500,7000)*np.exp(-np.arange(1200)/180)])
[add(fx,shut(),C[6]+z,1.2) for z in(.02,.64,1.26) if C[6]+z<C[7]];add(fx,boing(.4,200),C[7]+.08,.7);add(fx,boing(.4,260),C[7]+.5,.6);add(fx,pop(500),C[8]+.1,.8);add(fx,squeak(2,1500),C[8]+.45,.3)
add(fx,cric(C[10]-C[9]),C[9],.4,-.5);add(fx,slide(200,420,.4),C[9]+.25,.25);add(fx,bell(91,1.),C[9]+.62,.45);[add(fx,pop(420+i*50),C[9]+.7+i*.1,.5) for i in range(4)];[add(fx,thud(110+(i*37)%90),C[10]+.45+i*.055,.7,np.sin(i*2.1)*.8) for i in range(16)]
[add(fx,step(200),C[11]+.1+i*.2,.8,(-1)**i*.3) for i in range(6)];add(fx,bell(88,1.2),C[11]+.6,.4);add(fx,crash,C[12],.35);[add(fx,pop(500+i*90),C[12]+.1+i*.1,.6) for i in range(5)]
add(fx,crash,C[13],.25);[add(fx,rubber(.13,500+i*60),C[14]+.2+i*.3,.35) for i in range(5)];t=W_('b1',8);add(fx,pop(760),t,1.);add(fx,buzz(.25,120),C[15]+.08,1.1);add(fx,boom(.4,220,60),C[15]+.1,.9);t=W_('b2',5);add(fx,bell(96,1.2),t,.35);add(fx,slide(500,1500,.4),t-.1,.15);add(fx,boing(.35,300),C[16]+.2,.5)
[add(fx,squeak(1,1900+i*200),C[17]+.2+i*.35,.25,-.4+i*.25) for i in range(4)];add(fx,pop(650),W_('c1',4),.8)
add(fx,ocean(C[21]-C[18]),C[18],.2);[add(fx,rubber(.2,240+i*50),C[18]+.1+i*.22,.5,np.sin(i*2)*.6) for i in range(4)];[add(fx,rubber(.25,320),C[19]+.12+i*.285,.9) for i in range(2)];[add(fx,clang(620),C[20]+.1+i*.24,.9) for i in range(3)]
[add(fx,rubber(.2,200+40*(i%2)),C[21]+.1+i*.37,.9,(-1)**i*.4) for i in range(int((C[22]-C[21])/.37))];[(add(fx,clang(380),C[22]+.09+i*.42,.6),add(fx,boom(.25,200,70),C[22]+.09+i*.42,.9),add(fx,wind(.2),C[22]+.2+i*.42,.5)) for i in range(int((C[23]-C[22])/.42)+1) if C[22]+.09+i*.42<C[23]-.05]
[add(fx,chomp(),C[23]+.2+i*.1,.6) for i in range(5)];[add(fx,tick(1900),C[24]+.05+i*.1,.8,-.6+i*.09) for i in range(14)];add(fx,growl(.6,60),C[24]+.3,.4);add(fx,growl(.6,60),C[24]+1.15,.4)
[add(fx,pop(480+i*140),C[25]+.06+i*.1,.8,-.5+i*.5) for i in range(3)];[(add(fx,bp(rg.standard_normal(int(.6*SR)),80,500)*np.linspace(1,0,int(.6*SR)),C[26]+.05+i*.22,1.,-.6+i*.4),add(fx,thud(140+i*20),C[26]+.25+i*.22,.7)) for i in range(3)]
[add(fx,thud(120+i*15),C[27]+.2+i*.14,1.,.3) for i in range(6)];add(fx,thud(80),C[28]+.12,1.2);add(fx,boing(.3,240),C[28]+.2,.5);add(fx,squeak(2,1300),C[28]+.4,.5,-.5);add(fx,grunt(120,.3),C[28]+.75,.7,.3)
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);c=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=c[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
add(fx,applause(C[31]-C[29]),C[29],.6);t=W_('e1',3);add(fx,boom(.5,180,50),t+.05,.9);add(fx,bell(91,1.2),t+.1,.4);[add(fx,pop(520+i*100),C[30]+.04+i*.05,.7) for i in range(4)]
t=W_('e2',4)-.05;[add(fx,haha(6,f_),t+i*.09,.42,p_) for i,(f_,p_) in enumerate(((310,-.7),(240,.7),(380,-.2),(200,.3)))];[add(fx,haha(5,f_),t+.62,.35,p_) for f_,p_ in((330,.5),(260,-.5))];[add(fx,tick(1300),C[32]+.1+i*.17,.9) for i in range(6)];add(fx,bell(93,1.4),C[32]+.7,.3)
add(fx,pop(700),C[33]+.05,.8);[add(fx,step(260),C[34]+.03+i*.065,1.1,(-1)**i*.4) for i in range(int((C[35]-C[34])/.065))];add(fx,wind(C[35]-C[34]),C[34],.9);t=W_('f1',7);add(fx,whoosh(.5,300,5000,.5),t-.1,.9,.5);add(fx,bell(96,.8),t,.3)
[add(fx,step(260),C[35]+.03+i*.065,1.,(-1)**i*.4) for i in range(int((C[36]-C[35])/.065))];add(fx,growl(.55,85),C[35]+.08,.9,-.4);add(fx,whoosh(.5,300,2500,.5),C[36]+.1,.8);add(fx,thud(80),C[36]+.55,1.1);[(add(fx,clang(520),C[37]+.166+i*.52,.7),add(fx,boom(.25,190,60),C[37]+.166+i*.52,.9),add(fx,squeak(1,1000),C[37]+.26+i*.52,.6,-.5)) for i in range(3) if C[37]+.166+i*.52<C[38]-.05]
[add(fx,squeak(2,1900),C[38]+z,.35,.3) for z in(.4,1.3)];t=W_('f3',5);add(fx,slide(500,1200,.35),t-.05,.2);[add(fx,chomp()*1.5,C[39]+.05+i*.12,1.,-.5) for i in range(15) if C[39]+.05+i*.12<C[40]-.1];add(fx,squeak(2,2000),C[39]+1.1,.35,.5)
[add(fx,pop(500+i*130),K['g1'][0]+.12+i*.22,.9,-.5+i*.5) for i in range(3)];[add(fx,thud(130+i*12),K['g1'][0]+.2+i*.08,.6,np.sin(i*2)*.6) for i in range(10)];add(fx,grunt(150,.25),K['g1'][1]-.3,.6,.3)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,grunt(140,.2),K['z2'][1]+.12,.6,.4);add(fx,plop(320),K['z2'][1]+.36,.8,.4)
exec(open('voc.py').read())
