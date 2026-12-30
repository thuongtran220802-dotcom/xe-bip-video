exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==45,len(C)
# ---- nhạc riêng của tập: dương cầm kiểu phim câm (ragtime), kèn tuba, hộp nhạc, vĩ cầm
AC={'C':(36,[60,64,67]),'G':(43,[59,62,67]),'F':(41,[60,65,69]),'Am':(45,[60,64,69]),'D':(38,[62,66,69]),'E':(40,[59,64,68]),'Dm':(38,[62,65,69]),'A':(45,[61,64,69]),'Bb':(46,[58,62,65])}
def pno(m,d=.4):
    k=(m,round(d,3),'p')
    if k not in PC:
        t=T(d);f=mid(m);x=sum(sum(np.sin(2*np.pi*f*q*h*(1+.0004*h*h)*t+h)/h**1.15*np.exp(-t*(3.2+h*1.1)) for h in range(1,9) if f*h<9000) for q in(.9985,1.0025));n=int(.012*SR);x[:n]+=bp(rg.standard_normal(n+200),900,6000)[200:200+n]*.5*np.linspace(1,0,n);PC[k]=x*np.minimum(1,t*700)*np.minimum(1,(d-t)*30)*.42
    return PC[k]
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
def fid(m,d):t=T(d);v=mid(m)*(1+.01*np.sin(2*np.pi*6.2*t)*np.minimum(1,t*6));p=2*np.pi*np.cumsum(v)/SR;return bp(sum(np.sin(p*k)/k for k in range(1,16)),260,5500)*np.minimum(1,t*28)*np.minimum(1,(d-t)*20)*.5
def cel(m,d=.7):t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*4.02*t)*np.exp(-t*12)+.2*np.sin(2*np.pi*f*8.1*t)*np.exp(-t*24))*np.exp(-t*5)*np.minimum(1,t*1200)*.5
RG=[[76,None,79,84,None,79,81,None,83,84,None,81,79,None,76,None],[72,74,76,None,79,None,81,79,None,76,74,None,72,None,69,None],[84,83,81,None,79,None,76,79,None,81,79,76,74,None,None,None],[67,None,72,76,None,74,72,None,69,None,72,77,None,76,72,None]]
def rag(t0,t1,ch=('C','G'),v=0,g=.36,dr=1,lead='p',up=0,b=.29):
    e=b/2;t1-=.04
    for i in range(int((t1-t0)/e+.01)):
        q=t0+i*e;j=i%4;r,c=AC[ch[(i//8)%len(ch)]]
        if j==0:lo=r+up-(0 if (i//4)%2==0 else 5);add(mus,pno(lo+12,.3),q,.6,-.3);add(mus,tuba(lo,e*1.8),q,.5);add(mus,kick,q,.42*dr)
        if j==2:
            for m in c:add(mus,pno(m+up,.2),q,.26,-.25)
            add(mus,brush(.09),q,.5*dr,.2);add(mus,sn,q,.18*dr)
        if j%2:add(mus,hat,q,.16*dr,.3);add(mus,block(1500),q,.12*dr,-.4)
        m=RG[v][i%16]
        if m:
            m+=up
            if lead=='p':add(mus,pno(m,.42),q,g*1.5,.25);add(mus,pno(m+12,.34),q,g*.8,.25)
            else:add(mus,{'f':lambda:fid(m,e*1.8),'c':lambda:clar(m,e*1.7),'t':lambda:trump(m,e*1.6),'l':lambda:flute(m+12,e*1.8),'w':lambda:whistle(mid(m+12),mid(m+12)*1.01,e*1.7)*.5}[lead](),q,g*1.05,.25)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def steps(t0,t1,ms,d=.2,g=.8,off=None):
    for i in range(int((t1-t0-.04)/d)):
        m=ms[i%len(ms)]
        if m:add(mus,tuba(m,d*.85),t0+i*d,g)
        if off:add(mus,off(i),t0+i*d+d/2,.4,.3)
def stab(t0,L):
    for ms,d,z in L:
        for m in ms:add(mus,pno(m,d+.25),t0+z,.5)
        add(mus,brass(ms,d),t0+z,.26);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.35)
rag(C[0],C[1],('C',),0,.4,1.1);steps(C[1],C[2],(36,31,33,35),.22,.8,lambda i:pno((60,64,67,71)[i%4],.2))
rag(C[2],C[3],('F',),2,.36,1.2,'l');stab(C[3],(([48,60,64,67],.14,0),([53,60,65,69],.2,.36)));rag(C[3]+.36,C[4],('F',),0,.3,.8)
seqn(cel,C[4],C[5],(72,76,79,84,83,79,76,72,79),.155,.5);add(mus,pad([48,55,60,64],C[5]-C[4]),C[4],.5)
add(mus,pad([45,51,57,60],C[6]-C[5]),C[5],.5);seqn(clar,C[5],C[6],(69,None,68,None,67,66,None,63),.16,.36,.26)
rag(C[6],C[7],('C','F'),3,.36,1.1,'f');rag(C[7],C[8],('G',),1,.36,1);rag(C[8],C[9],('C',),2,.38,1.2,'l',0,.25)
seqn(pno,C[9],C[10],(84,81,77,76,74,72,71,69,67),.12,.55,.4);seqn(fid,C[9],C[10],(72,None,None,77,None,76),.17,.26,.4)
[add(mus,trump(m,.2 if i<3 else .5),C[10]+i*.2,.3) for i,m in enumerate((62,61,60,57)) if C[10]+i*.2<C[11]-.1];[add(mus,tuba(m,.2),C[10]+i*.2,.6) for i,m in enumerate((38,37,36,33)) if C[10]+i*.2<C[11]-.1]
rag(C[11],C[12],('G','C'),1,.38,1,'c');steps(C[12],C[13],(24,31,24,31),.2,1.1,lambda i:clar((60,64,67,64)[i%4],.13))
stab(C[13],(([46,52,58,64],.4,0),));steps(C[14],C[15],(33,32,36,35),.26,.75,lambda i:pno((57,60,63,56)[i%4],.2))
rag(C[15],C[16],('F','C'),0,.36,1,'f');steps(C[16],C[17],(29,24),.2,1.1);[add(mus,trump(m,.16),C[16]+i*.13,.36) for i,m in enumerate((65,69,72)) if C[16]+i*.13<C[17]-.1]
seqn(pizz,C[17],C[18],(60,62,64,65,67,69,71,72,74,76,77,79),.1,.45,.25);add(mus,bell(91,1.4),C[17]+.4,.35);rag(C[18],C[19],('G','C'),1,.38,1.1)
seqn(cel,C[19],C[20],(84,88,91,88,86,89,93,89),.14,.5);add(mus,pad([53,57,60,64],C[20]-C[19]),C[19],.45);[add(mus,upbass(m,.3),C[19]+i*.28,.6) for i,m in enumerate((41,36,43)) if C[19]+i*.28<C[20]-.1];rag(C[20],C[21],('C',),0,.38,1.1)
[add(mus,pizz(m,.2),C[21]+i*.12,.5,(-1)**i*.4) for i,m in enumerate((72,71,72,71,73,72,74)) if C[21]+i*.12<C[22]-.05];rag(C[22],C[23],('F',),2,.36,1.2,'l')
rag(C[23],C[24],('Dm','G'),3,.34,.9,'c');stab(C[24]+.16,(([42,48,54,57],.5,0),));[add(mus,trump(m,.22),C[24]+.42+i*.2,.3) for i,m in enumerate((61,60)) if C[24]+.42+i*.2<C[25]-.1]
for i in range(int((C[26]-C[25]-.03)/.19)):add(mus,tuba((31,34,33)[i%3],.15),C[25]+i*.19,.85);add(mus,clar((67,66,67,63)[i%4],.13),C[25]+i*.19,.34)
[add(mus,tuba(m,.24),C[26]+.2+i*.22,.8) for i,m in enumerate((36,35,34,33,32,31)) if C[26]+.2+i*.22<C[27]-.1];[add(mus,fid(m,.2),C[26]+.2+i*.22,.26) for i,m in enumerate((72,71,70,69,68,67)) if C[26]+.2+i*.22<C[27]-.1]
rag(C[27],C[28],('Am','D'),1,.36,1.1);add(mus,pad([48,55,60,64,67],C[29]-C[28]),C[28],.45);seqn(cel,C[28],C[29],(76,79,84,88,91,88),.14,.45)
[add(mus,sn,C[29]-.28+i*.045,.12+.03*i) for i in range(6)];rag(C[29],C[30],('C','F','G','C'),0,.42,1.4,'t');add(mus,crash,C[29]+.02,.3)
seqn(pizz,C[30],C[31],(57,None,60,None,64,63,None,60,57),.14,.5,.3);[add(mus,upbass(m,.35),C[30]+i*.36,.55) for i,m in enumerate((33,28,33)) if C[30]+i*.36<C[31]-.1];steps(C[31],C[32],(33,32,31,30),.25,.75,lambda i:clar((60,63,59,62)[i%4],.14))
add(mus,pad([53,57,60,64,69,72],C[33]-C[32]+.1),C[32],.6);seqn(flute,C[32],C[33],(81,None,84,88,86,None,84),.15,.38,.3);rag(C[33],C[34],('C',),2,.38,1.2)
rag(C[34],C[35],('G','C'),0,.4,1.4,'t');[(add(mus,pno(m,.3),C[35]+i*.13,.5,np.sin(i)*.5)) for i,m in enumerate((57,64,69,72,69,64,57,64,69,72)) if C[35]+i*.13<C[36]-.05];[add(mus,upbass(m,.3),C[35]+i*.39,.55) for i,m in enumerate((33,29,31,33)) if C[35]+i*.39<C[36]-.1];rag(C[36],C[37],('F','C'),2,.38,1.2)
for i in range(int((C[38]-C[37]-.05)/.14)):add(mus,block(900 if i%2==0 else 700),C[37]+i*.14,.8,.2)
rag(C[37],C[38],('C','G','F','C'),3,.38,1.1,'f',0,.28);rag(C[38],C[39],('Am',),1,.36,1)
steps(C[39],C[40],(36,43),.18,.6);seqn(ep_:=(lambda m,d:ep([m,m+4,m+7],d)),C[39],C[40],(60,65,67,60,69,67,65,72),.18,.45,.3);rag(C[40],C[41],('F',),0,.4,1.3)
rag(C[41],C[42],('C','Am'),1,.36,1,'w');rag(C[42],C[43],('F','G'),0,.38,1.1);rag(C[43],END-.55,('C','F','G','C'),2,.38,1.2);add(mus,crash,C[43],.3)
[add(mus,pno(m,.6),END-.72+i*.03,.5) for i,m in enumerate((48,60,64,67,72,84))];add(mus,tuba(36,.4),END-.7,.9);add(mus,crash,END-.7,.22)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
KD={'whip':0,'drop':1,'zoom':2,'spin':3,'shake':4,'blocks':2,'ink':1,'iris':3,'bars':4}
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+KD[q[1]]*60),q[0]+.12,.4)
def thud(f=120):t=T(.2);return np.sin(2*np.pi*(f*t+f*.8*(1-np.exp(-35*t))/35))*np.exp(-t*20)+.5*bp(rg.standard_normal(len(t)),200,1400)*np.exp(-t*50)
def shut():return np.concatenate([bp(rg.standard_normal(900),2000,9000)*np.exp(-np.arange(900)/120),np.zeros(1500),bp(rg.standard_normal(1200),1500,7000)*np.exp(-np.arange(1200)/180)])
def coo(f=420,d=.42):t=T(d);u=t/d;q=f*(1+.18*np.sin(np.pi*u))*(1+.035*np.sin(2*np.pi*24*t));p=2*np.pi*np.cumsum(q)/SR;return (np.sin(p)+.25*np.sin(2*p))*np.sin(np.pi*np.minimum(1,u*1.02))**.7*(.75+.25*np.sin(2*np.pi*24*t))*.55
def flap(d=.12):n=int(d*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),180,2600)*np.sin(np.pi*e/d)**2
def flaps(t0,t1,g=.7,st=.19,p=0):
    for i in range(int((t1-t0-.05)/st)):add(fx,flap(),t0+i*st,g,p)
def haha(n=5,f0=230):
    o=np.zeros(int(.13*n*SR)+6000)
    for i in range(n):
        t=T(.1);u=t/.1;p=2*np.pi*np.cumsum(f0*(1.1-.04*i)*(1+.3*np.sin(np.pi*u)))/SR;x=bp(np.tanh(1.5*sum(np.sin(p*k)/k**.7 for k in range(1,12))),200,1800)*np.sin(np.pi*u)**.6*.5;k=int(i*.13*SR);o[k:k+len(x)]+=x
    return o
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);c=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=c[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
w=lambda k,i:wt(k)[i]
add(fx,coo(),.15,.9,.3);add(fx,coo(380,.5),.62,.8,.3);add(fx,shut(),1.35,1.3,.3);add(fx,thud(150),C[1]+.12,.9);flaps(C[2],C[3],.8);add(fx,wind(C[3]-C[2]),C[2],.6)
[(add(fx,shut(),z,1.6),add(fx,bell(98,.5),z,.12)) for z in(w('h2',8)-.02,w('h2',9)-.02)]
add(fx,wind(C[6]-C[5]),C[5],.8);add(fx,coo(330,.5),C[5]+.45,.7,-.3);[add(fx,pop(500+i*120),C[5]+.1+i*.12,.6) for i in range(2)]
[add(fx,step(300),C[6]+i*.18,.7,(-1)**i*.3) for i in range(int((C[7]-C[6])/.18))];[add(fx,bell(67,1.4),C[6]+.25+i*.6,.22,-.4) for i in range(3)];[add(fx,ching(0),C[7]+.1+i*.22,.35,.4) for i in range(4)];add(fx,coo(460,.3),C[7]+.5,.5,-.5);flaps(C[8],C[9],.8);add(fx,wind(C[9]-C[8]),C[8],.6)
flaps(C[9],C[9]+.8,.7);add(fx,wind(C[10]-C[9]),C[9],.5);add(fx,slide(900,250,.5),C[10]+.05,.22);add(fx,wind(C[11]-C[10]),C[10],.4)
[add(fx,flip()*1.3,C[11]+.02+i*.13,1.) for i in range(4)];[add(fx,step(260),C[11]+.6+i*.12,.8,.3) for i in range(4)];add(fx,coo(300,.4),C[11]+.75,.8,.3);[add(fx,boing(.3,150+i*30),C[12]+.05+i*.22,.7) for i in range(2)]
add(fx,tick(1500),C[14]+.1,.8);add(fx,buzz(C[15]-C[14],120),C[14],.12);add(fx,coo(360,.35),C[14]+.6,.6,.4)
[add(fx,chomp()*1.5,C[15]+.15+i*.13,.9,-.4) for i in range(int((C[16]-C[15]-.2)/.13))];[add(fx,clang_,C[15]+.4+i*.7,.3,.5) for i,clang_ in enumerate((ching(1),ching(1)))];add(fx,coo(280,.35),C[16]+.12,.9,.2)
add(fx,bell(96,1.6),C[17]+.32,.5);add(fx,pop(900),C[17]+.3,.9);add(fx,rim(),C[18]+.38,1.2);add(fx,rim(),C[18]+.46,1.);add(fx,coo(480,.3),C[18]+.6,.6,.3)
[add(fx,bell(98+i*2,.5),C[19]+.1+i*.16,.14,np.sin(i*2)*.6) for i in range(6)];add(fx,thud(150),C[20]+.22,1.2);[add(fx,tick(2000),C[20]+.26+i*.05,.7) for i in range(6)];add(fx,bell(91,1.),C[20]+.6,.4)
[add(fx,tick(1700+300*(i%2)),C[21]+.03+i*.09,1.) for i in range(9) if C[21]+.03+i*.09<C[22]-.1];add(fx,bp(rg.standard_normal(int(.7*SR)),1500,7000)*np.linspace(.5,1,int(.7*SR)),C[21]+.05,.2);flaps(C[22],C[23],.7);add(fx,shut(),w('c2',7)-.03,1.7)
[add(fx,step(240),C[23]+i*.18,.8) for i in range(6)];add(fx,flip(),C[23]+.9,1.);add(fx,boom(.6,160,45),C[24]+.18,1.3);add(fx,thud(90),C[24]+.18,1.4);add(fx,buzz(.35,110),C[24]+.32,.9)
[add(fx,haha(6,f_),C[25]+.05+i*.1,.42,p_) for i,(f_,p_) in enumerate(((250,-.6),(200,0),(310,.6)))];add(fx,slide(1300,300,.2),C[26]+.0,.25);add(fx,boom(.7,120,36),C[26]+.2,1.2);add(fx,squeak(2,1100),C[26]+.32,.5,.2)
[add(fx,flip()*1.5,C[27]+.08+i*.2,1.2,(-1)**i*.3) for i in range(4)];[add(fx,thud(170),C[27]+.24+i*.2,.6) for i in range(4)];flaps(C[28],C[29],.6);[add(fx,shut(),C[28]+z,1.2) for z in(.02,.2,.36)]
add(fx,thud(80),C[29]+.42,1.4);add(fx,boom(.5,170,50),C[29]+.42,.9);add(fx,applause(C[30]-C[29]),C[29]+.4,.6);[add(fx,pop(500+i*100),w('d3',13)-.05+i*.12,.8,-.4+i*.27) for i in range(4)]
[add(fx,squeak(1,1700+i*150),C[30]+.2+i*.35,.25,-.4+i*.25) for i in range(3)];[add(fx,pop(520+i*200),C[31]+.06+i*.15,.9,-.6+i*1.2) for i in range(2)]
flaps(C[32],C[33],.9);add(fx,wind(C[33]-C[32]),C[32],.8);add(fx,shut(),C[32]+.6,1.3);add(fx,coo(470,.3),C[33]+.15,.8,.3);add(fx,haha(4,330),C[33]+.45,.3,-.4)
add(fx,applause(C[35]-C[34]),C[34],.7);flaps(C[34],C[34]+.7,.7,.17,.3);add(fx,coo(),C[34]+.85,.6);add(fx,water(.6),C[35]+.25,.7);add(fx,water(.4),C[35]+.7,.5,.4);[add(fx,pop(460+i*70),C[36]+.05+i*.08,.6,-.4+(i%2)*.8) for i in range(6)];add(fx,ching(1),C[36]+.6,.5);add(fx,ching(1),C[36]+.7,.5)
add(fx,bp(rg.standard_normal(int((C[38]-C[37])*SR)),100,500)*.6,C[37],.5);add(fx,coo(440,.3),C[37]+.9,.5,-.4);add(fx,water(.4),C[38]+.2,.6);[add(fx,flip(),C[38]+.15+i*.2,.9) for i in range(3)]
add(fx,buzz(C[40]-C[39],260),C[39],.35,.5);flaps(C[39],C[40],.6,.19,-.4);[add(fx,chomp()*1.5,C[40]+.05+i*.14,1.) for i in range(int((C[41]-C[40]-.1)/.14))];add(fx,shaker(),C[40]+.1,.8)
flaps(C[41],C[42],.7);add(fx,shut(),C[41]+.55,1.3,.3);[(add(fx,shut(),C[42]+.03+i*.28,1.4,-.5+i*.5),add(fx,pop(560+i*110),C[42]+.1+i*.28,.7,-.5+i*.5)) for i in range(3)];add(fx,coo(420,.35),K['g1'][1]-.2,.6,.4)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,coo(430,.4),K['z2'][1]+.08,.9,.3);add(fx,shut(),K['z2'][1]+.42,1.4,.3)
exec(open('voc.py').read())
