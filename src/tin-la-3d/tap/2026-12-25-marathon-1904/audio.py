import numpy as np, wave, json
from scipy.signal import butter,sosfilt,resample_poly
J=json.load(open('t.json'));K=J['S'];END=J['END'];SR=44100;N=int(END*SR);rg=np.random.default_rng(11);B=.5
kk=lambda k,f=0:K[k][0]+(K[k][1]-K[k][0])*f
M=json.load(open('sh.json'));SH=M['SH'];TR=M['TR']
kk=lambda k,f=0:K[k][0]+(K[k][1]-K[k][0])*f
T=lambda d:np.arange(int(d*SR))/SR
mid=lambda m:440*2**((m-69)/12)
def bp(x,lo,hi):
    s=butter(2,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(2,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x)
mus=np.zeros((N+SR*5,2));fx=np.zeros((N+SR*5,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N or g==0:return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
t=T(.28);kick=np.sin(2*np.pi*(46*t+90/28*(1-np.exp(-28*t))))*np.exp(-t*12)
t=T(.2);sn=bp(rg.standard_normal(len(t)),900,7000)*np.exp(-t*24)*.7+np.sin(2*np.pi*195*t)*np.exp(-t*30)*.5
t=T(.06);hat=bp(rg.standard_normal(len(t)),7500,None)*np.exp(-t*70)
t=T(.18);jing=sum(np.sin(2*np.pi*f*t+rg.random()*6) for f in(5210,6130,7050,8240,9480))*np.exp(-t*24)*.2+bp(rg.standard_normal(len(t)),6000,None)*np.exp(-t*36)*.35
t=T(1.8);crash=bp(rg.standard_normal(len(t)),3500,None)*np.exp(-t*2.8)
def saw(f,t,n=10):return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,n) if f*k<15000)
def bell(m,d=1.2):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t+1.5*np.exp(-t*9)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4)+.25*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9))*np.minimum(1,t*900)
def pizz(m,d=.35):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*18)+.3*np.sin(6*np.pi*f*t)*np.exp(-t*30))*np.exp(-t*11)*np.minimum(1,t*500)
def bass(m,d=.42):
    t=T(d);return np.tanh(saw(mid(m),t,5)*1.1)*np.exp(-t*4)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)
def brass(ms,d):
    t=T(d);x=sum(saw(mid(m)*q,t,12) for m in ms for q in(.997,1.003));return bp(np.tanh(x*.45),120,3800)*np.minimum(1,t*30)*np.minimum(1,(d-t)*14)*np.exp(-t*.9)
def pad(ms,d):
    t=T(d);x=sum(np.sin(2*np.pi*mid(m)*q*t)+.3*np.sin(4*np.pi*mid(m)*q*t) for m in ms for q in(.996,1,1.004));return x/len(ms)*np.minimum(1,t*1.6)*np.minimum(1,(d-t)*1.6)
CH={'C':(48,[60,64,67]),'Am':(45,[60,64,69]),'F':(41,[60,65,69]),'G':(43,[59,62,67]),'Dm':(50,[62,65,69]),'Em':(52,[59,64,67])}
JB=[(0,76,1),(1,76,1),(2,76,2),(4,76,1),(5,76,1),(6,76,2),(8,76,1),(9,79,1),(10,72,1.5),(11.5,74,.5),(12,76,4),(16,77,1),(17,77,1),(18,77,1.5),(19.5,77,.5),(20,77,1),(21,76,1),(22,76,1),(23,76,.5),(23.5,76,.5),(24,79,1),(25,79,1),(26,77,1),(27,74,1),(28,72,4)]
JC=['C','C','C','C','F','C','G','C']
def groove(t0,t1,ch,kk_=1,h=1,s=1,j=1,b_=B,sw=0):
    n=int(round((t1-t0)/b_))
    for i in range(n):
        tt=t0+i*b_;r,c=CH[ch[(i//4)%len(ch)]]
        add(mus,kick,tt,(.85 if i%2==0 else .5)*kk_);
        if i%2:add(mus,sn,tt,.36*s)
        add(mus,hat,tt+b_*(.5+sw),.24*h,.3);add(mus,jing,tt,.3*j,-.35);add(mus,jing,tt+b_*(.5+sw),.2*j,-.35)
        add(mus,bass(r-12+(7 if i%4==2 else 12 if i%4==3 else 0)),tt,.34)
        for m in c:add(mus,pizz(m,.25),tt+b_*(.5+sw),.13,(m-64)/14)
def tune(t0,notes,g=.2,up=12,b_=B,tmax=99,lead=0):
    for p,m,d in notes:
        if t0+p*b_>=tmax:break
        add(mus,bell(m+up,max(.5,d*b_*1.4)),t0+p*b_,g,.15)
        if lead:add(mus,brass([m-12],d*b_*.95),t0+p*b_,lead,-.2)
def whoosh(d=.5,a=400,z=5000,up=.6):
    n=int(d*SR);x=rg.standard_normal(n);o=np.zeros(n);u=np.linspace(0,1,n)
    for k in range(12):
        c=a*(z/a)**(k/11);o+=bp(x,c*.7,min(c*1.5,20000))*np.exp(-((u-k/11)*7.5)**2)
    return o*np.where(u<up,(u/up)**1.6,((1-u)/(1-up))**1.3)
def pop(f=520):t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)*np.minimum(1,t*600)
def boom(d=1.0,f0=150,f1=36):t=T(d);return np.tanh(2*np.sin(2*np.pi*(f1*t+(f0-f1)/9*(1-np.exp(-9*t))))*np.exp(-t*4)+.6*bp(rg.standard_normal(len(t)),60,900)*np.exp(-t*7))

# nhạc: ragtime tự sáng tác (hợp không khí năm 1904)
def piano(m,d=.45):
    t=T(d+.15);f=mid(m);x=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*a_*np.exp(-t*(3.2+k*1.5)) for k,a_ in((1,1),(2,.55),(3,.32),(4,.2),(5,.12),(6,.07)))+sum(np.sin(2*np.pi*f*1.004*k*t)*a_*np.exp(-t*(3.4+k*1.5)) for k,a_ in((1,.5),(2,.3)))
    return x*np.minimum(1,t*700)*np.minimum(1,(d+.15-t)*18)
def tuba(m,d=.3):t=T(d);return np.tanh(saw(mid(m),t,6)*1.2)*np.exp(-t*3.5)*np.minimum(1,t*120)*np.minimum(1,(d-t)*40)
def wood(f=900):t=T(.08);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.4*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*80)
def step():n=int(.05*SR);return bp(rg.standard_normal(n),200,1400)*np.exp(-np.arange(n)/SR*75)
def boing(d=.5,f=190):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*7)*np.sin(2*np.pi*13*t)))/SR)*np.exp(-t*7)
def slide(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def horn(d=.22,f=310):t=T(d);return bp(np.tanh(2.2*(saw(f,t,12)+.8*saw(f*1.26,t,12)))*np.minimum(1,t*60)*np.minimum(1,(d-t)*40),250,3200)
def bark(f=520):t=T(.13);return np.tanh(3*saw(f*1.0,t,8)*np.exp(-t*9))*np.sin(np.pi*t/.13)*.5+bp(rg.standard_normal(len(t)),500,2600)*np.sin(np.pi*t/.13)*.6
def chomp():n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),300,2600)*np.exp(-e*38)
def engine(d,f=46):
    n=int(d*SR);e=np.arange(n)/SR;return (np.tanh(2.4*saw(f,e,9))*(.55+.45*np.sin(2*np.pi*11*e))+.35*bp(rg.standard_normal(n),200,1400)*(np.sin(2*np.pi*11*e)>0))*np.minimum(1,e*6)*np.minimum(1,(d-e)*6)
def crowdn(d):n=int(d*SR);e=np.arange(n)/SR;return (bp(rg.standard_normal(n),450,1500)+.6*bp(rg.standard_normal(n),1500,3800))*(1+.25*np.sin(2*np.pi*5*e)+.2*np.sin(2*np.pi*7.3*e))*np.minimum(1,e*5)*np.minimum(1,(d-e)*4)
C2={'C':(36,[60,64,67]),'G7':(31,[59,62,65]),'F':(41,[60,65,69]),'A7':(33,[61,64,67]),'D7':(38,[60,62,66]),'Am':(33,[60,64,69]),'E7':(40,[59,62,68]),'Dm':(38,[62,65,69]),'Fm':(41,[60,65,68])}
MEL=[[(0,76),(.5,79),(1.5,76),(2,81),(2.5,79),(3.5,76)],[(0,74),(.5,77),(1.5,74),(2,79),(2.5,77),(3.5,71)],[(0,72),(.5,76),(1,79),(1.5,84),(2.5,83),(3,81),(3.5,79)],[(0,78),(.5,81),(1.5,78),(2,74),(3,76),(3.5,77)],[(0,79),(.5,76),(1.5,79),(2,84),(2.5,81),(3.5,79)],[(0,77),(.5,81),(1,84),(1.5,81),(2.5,77),(3,76),(3.5,74)],[(0,76),(.5,72),(1.5,76),(2,79),(2.5,76),(3.5,74)],[(0,71),(.5,74),(1,77),(1.5,79),(2.5,72)]]
def rag(t0,t1,ch,b=.21,g=.24,up=0,dr=1,off=0):
    n=int(round((t1-t0)/b))
    for i in range(n):
        tt=t0+i*b;r,c=C2[ch[(i//8)%len(ch)]];q=i%8
        if q%2==0:
            if q%4==0:add(mus,tuba(r+(7 if q==4 else 0),b*1.7),tt,.42);add(mus,kick,tt,.55*dr)
            else:
                for m in c:add(mus,piano(m,.16),tt,.16,(m-64)/12)
                add(mus,sn,tt,.24*dr)
        add(mus,hat,tt,(.2 if q%2 else .12)*dr,.35)
        for p,m in MEL[((i//8)+off)%8]:
            if abs(p*2-q)<.01 and tt<t1-.05:add(mus,piano(m+up,.34),tt,g,.12);add(mus,piano(m+up+12,.22),tt,g*.3,.3)
RC=['C','G7','Am','D7','C','F','C','G7']
def tip(t0,t1,root=48,st=.21,g=.36):
    P=[0,None,7,None,6,None,3,None,5,None,4,None,3,2,1,None];n=int((t1-t0)/st)
    for i in range(n):
        q=P[i%16]
        if q is not None:add(mus,pizz(root+q,.4),t0+i*st,g);add(mus,piano(root+q+24,.14),t0+i*st,.11,.3)
        if i%2:add(mus,hat,t0+i*st,.18,-.3)
        if i%8==6:add(mus,wood(760),t0+i*st,.22,.5)
add(mus,crash,0,.35);rag(0,SH[1],['C','G7'],.19,.26)
for i,m in enumerate((72,74,75,76,79,84)):add(mus,piano(m,.3),SH[1]+i*.07,.2)
rag(SH[1]+.42,SH[2]-.05,RC,.21,.24)
add(mus,pad([45,52,57,60],SH[3]-SH[2]),SH[2],.26);tip(SH[2],SH[3]-.2,45,.24)
for i in range(16):add(mus,sn,SH[3]-.75+i*.045,.04+.016*i)
rag(SH[3]+.45,SH[4]-.05,['C','F'],.18,.22);rag(SH[4],SH[5]-.05,['Am','D7','G7'],.21,.2,0,.8,2)
rag(SH[5],kk('b1',.6),['C','C'],.19,.22,0,1,4)
t=kk('b1',.62);add(mus,brass([44,50,53,56],.7),t,.3)
rag(SH[6],SH[7]-.05,['F','C','G7','C'],.19,.25,0,1,4)
rag(SH[7],SH[8]-.05,['Am','E7','Am','E7'],.21,.2,-12,.8,2);tip(SH[8],kk('c2',.42),48,.2);tip(kk('c2',.42),kk('c2',.72),44,.18,.4)
t=kk('c2',.72);[add(mus,bell(m,1.6),t+.05+i*.24,.16,.2) for i,m in enumerate((88,84,79,76,72))];add(mus,pad([48,55,60,64],SH[9]-t+.2),t,.28)
rag(SH[9],SH[10]-.05,['F','G7','C'],.19,.24,0,1,5)
rag(SH[10],kk('d1',.72),['Dm','A7','Dm','A7'],.15,.2,0,1.2,3);rag(kk('d1',.72),SH[11]-.05,['C','G7'],.19,.24)
rag(SH[11],kk('e1',.25),['C','C'],.2,.22,0,.8);t=kk('e1',.27);[add(mus,tuba(m,.4),t+i*.19,.4) for i,m in enumerate((48,46,43,38))]
rag(kk('e1',.5),kk('e1',.86),['F','G7','F','G7'],.16,.22,0,1.1,5)
t=kk('e1',.86)
for p,ms in((0,[48,60,64,67,72]),(.3,[53,60,65,69,77])):add(mus,brass(ms,.5),t+p,.3)
add(mus,crash,t,.45);add(mus,pad([48,55,64,67],1.2),SH[12],.3)
for i in range(14):add(mus,sn,SH[12]+.05+i*.055,.05+.012*i)
t=kk('e2',.62);add(mus,brass([42,48,51,54],.6),t,.36);tip(K['e3'][0],SH[13]-.15,47,.18,.36)
add(mus,brass([38,44,50],.7),SH[13],.32);tip(SH[13]+.6,SH[14]-.1,46,.2,.42)
tip(SH[14],kk('f2',.28),48,.2,.3);t=kk('f2',.3);add(mus,crash,t,.45);rag(t+.05,SH[15]-.05,['C','F','C','G7','C','G7'],.19,.26)
rag(SH[15],SH[16]-.05,['Am','D7','G7','C'],.2,.2,0,1,2);rag(SH[16],SH[17]-.05,['F','C','D7','G7'],.21,.22,0,.9,4)
add(mus,crash,SH[17],.4);rag(SH[17],END-.75,RC,.2,.25)
for p,ms in((0,[36,60,64,67,72,76]),(.0,[84])):[add(mus,piano(m,1.0),END-.62+p,.22) for m in ms]
# tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,18):add(fx,pop(380+(i%5)*60),SH[i]+.1,.6);add(fx,pop(520+(i%4)*50),SH[i]+.24,.6)
def steps(t0,t1,st=.1,g=.5):
    for i in range(int((t1-t0)/st)):add(fx,step(),t0+i*st,g,(-1)**i*.35)
add(fx,engine(SH[1]),0,.17);add(fx,horn(.16),.1,.3);add(fx,horn(.24),.3,.3);c0=kk('h1',.55);add(fx,crowdn(SH[1]-c0+.1),c0,.3);t=kk('h1',.74);add(fx,bell(88,1.2),t,.28);add(fx,bell(95,1.2),t+.07,.22)
for i in range(5):add(fx,pop(400+i*90),SH[1]+.1+i*.1,.6)
t0=kk('h3',.42)
for i in range(30):t=T(.035);add(fx,np.sin(2*np.pi*(400*3**(i/29))*t)*np.exp(-t*110),t0+.8*(i/29)**.8,.24)
add(fx,bell(91,1.2),t0+.85,.24);n=int((SH[3]-SH[2])*SR);e=np.arange(n)/SR;add(fx,bp(rg.standard_normal(n),3800,5200)*(.5+.5*np.sin(2*np.pi*19*e))*np.minimum(1,e*3),SH[2],.08)
t=SH[3]+.42;n=int(.3*SR);add(fx,bp(rg.standard_normal(n),200,5000)*np.exp(-np.arange(n)/SR*22),t,1.);steps(t+.05,SH[4]-.05,.055,.5);add(fx,crowdn(1.3),t+.05,.2);add(fx,whoosh(1.4,200,1400,.4),kk('a1',.45),.6)
for i in range(9):add(fx,wood(500+i*60),SH[4]+.08+i*.08,.35)
add(fx,bell(84,1),SH[4]+.85,.22);t=kk('a2',.62)
for i in range(16):add(fx,slide(500+rg.random()*600,900+rg.random()*900,.07),t+i*.085,.16,rg.random()*1.2-.6)
for q in(0,.5,1):add(fx,bp(rg.standard_normal(int(.3*SR)),700,5000)*np.exp(-np.arange(int(.3*SR))/SR*12),t+q,.4)
tc=kk('b1',.62);steps(SH[5],tc,.1,.6);add(fx,boing(.6,240),tc,.8);add(fx,slide(1500,500,.3),tc+.05,.2)
for i in range(5):add(fx,wood(1300-i*90),tc+.1+i*.09,.35)
t=SH[6];add(fx,engine(.6),t,.2);n=int(.4*SR);e=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(1500-900*e/.4)/SR)*np.sin(np.pi*e/.4)*.4+bp(rg.standard_normal(n),1500,4200)*np.sin(np.pi*e/.4)*.4,t+.2,.4)
cu=kk('b2',.42);add(fx,slide(350,1200,.35),t+.62,.26);add(fx,boom(.35,200,70),cu-.12,.6);add(fx,engine(SH[7]-cu,50),cu,.2);[add(fx,horn(.14 if i%2==0 else .22),cu+.12+q,.32) for i,q in enumerate((0,.2,.95,1.15))];add(fx,crowdn(SH[7]-cu),cu,.24)
for i in range(6):add(fx,whoosh(.3,1500,5000,.5),SH[7]+.1+i*.2,.16,np.sin(i*2))
ts=kk('c1',.8);[add(fx,bp(rg.standard_normal(int(.06*SR)),3000,9000)*np.exp(-np.arange(int(.06*SR))/SR*50),q,.6) for q in(ts-.36,ts-.18)];add(fx,bp(rg.standard_normal(int(.14*SR)),2500,10000)*np.exp(-np.arange(int(.14*SR))/SR*26),ts,1.1);add(fx,bell(100,.7),ts,.2);add(fx,pop(300),ts+.05,.8)
cb=kk('c2',.42);cz=kk('c2',.72)
for i in range(int((cb-SH[8]-.3)/.35)):add(fx,chomp(),SH[8]+.3+i*.35,1.3)
for i in range(3):t=T(.34);add(fx,np.tanh(2*saw(62+i*7,t,8))*(.5+.5*np.sin(2*np.pi*(19+i*3)*t))*np.sin(np.pi*t/.34),cb+.1+i*.36,.3)
add(fx,boom(.4,160,60),cz+.02,.8)
for i in range(2):t=T(.55);add(fx,bp(rg.standard_normal(len(t)),180,900)*(.5+.5*np.sin(2*np.pi*26*t))*np.sin(np.pi*t/.55),cz+.2+i*.62,.55)
steps(SH[9],SH[9]+1.1,.09,.5);add(fx,crowdn(SH[10]-SH[9]),SH[9],.3);t=kk('c3',.56);[add(fx,bell(m,1.2),t+i*.06,.24) for i,m in enumerate((79,84,88))]
c9=kk('d1',.72);steps(SH[10],c9,.068,.6)
for i in range(9):
    q=SH[10]+.15+i*.29
    if q<c9-.1:add(fx,bark(480+(i%3)*110),q,.5,[-.5,.5,0][i%3]);add(fx,bark(520+(i%3)*110),q+.12,.34,[-.5,.5,0][i%3])
add(fx,crowdn(SH[11]-c9),c9,.32);[add(fx,bell(m,1.2),kk('d1',.79)+i*.06,.24) for i,m in enumerate((81,86,90))]
t=SH[11];cbk=kk('e1',.27);add(fx,engine(cbk-t),t,.2)
for i,q in enumerate((0,.16,.34,.56)):add(fx,boom(.25,260-i*20,90),cbk+q,.8-.12*i);n=int(.12*SR);add(fx,bp(rg.standard_normal(n),300,3000)*np.exp(-np.arange(n)/SR*30),cbk+q,.7-.1*i)
add(fx,bp(rg.standard_normal(int(.9*SR)),2500,8000)*np.linspace(1,0,int(.9*SR))**1.5,cbk+.3,.22)
t=kk('e1',.5);add(fx,slide(400,1100,.25),t-.1,.22);add(fx,boom(.25,200,80),t+.33,.6);steps(t+.35,kk('e1',.9),.085,.55);add(fx,crowdn(SH[12]-kk('e1',.68)),kk('e1',.68),.38)
tl=kk('e2',.62);n=int(.42*SR);e=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(1400*np.exp(-e*5)+160*np.sin(2*np.pi*22*e))/SR)*np.minimum(1,(.42-e)*8)*.6+bp(rg.standard_normal(n),900,4500)*np.exp(-e*9)*.6,tl-.02,.6);add(fx,crowdn(.75),tl+.1,.2)
t=kk('e3',.42);add(fx,boing(.4,260),t,.5);add(fx,pop(620),t,.8);[add(fx,wood(900+q*150),t+.35+q*.1,.35) for q in range(3)]
cu=kk('f1',.33)
for q in(0,.07,.15):add(fx,boom(.6,240,70),cu+.2+q,.6);add(fx,bell(62,1.),cu+.2+q,.24)
t=kk('f1',.6);add(fx,boom(.5),t+.1,.9);t=T(.45);add(fx,np.tanh(3*saw(104,t,12))*np.minimum(1,(.45-t)*20)*np.minimum(1,t*200),kk('f1',.6)+.1,.2)
t=kk('f2',.3);add(fx,boom(1.),t,1.1);n=int(.8*SR);x=np.zeros(n)
for _ in range(26):
    i=int(rg.random()**1.6*n*.8);m=int((.02+rg.random()*.06)*SR);c=700+rg.random()*3000;e=np.arange(m)/SR;q=(np.sin(2*np.pi*c*e)*.5+bp(rg.standard_normal(m),c*.7,min(18000,c*1.6)))*np.exp(-e*55);x[i:i+m]+=q[:n-i]
add(fx,x,t+.02,.7);[add(fx,bell(m,1.4),t+.1+i*.06,.24) for i,m in enumerate((76,80,83,88))]
cu=kk('f2',.45);steps(cu,SH[15],.092,.5);add(fx,crowdn(SH[15]-cu),cu,.32);[add(fx,bell(m,1.4),kk('f2',.6)+i*.07,.2) for i,m in enumerate((84,88,91,96))]
t0,t1=kk('g1',.4),kk('g1',.72)
for i in range(18):add(fx,pop(900-i*32),t0+i*(t1-t0)/18,.7,np.sin(i*2.1)*.7);add(fx,slide(500,1200,.1),t0+i*(t1-t0)/18,.08,np.sin(i*2.1)*.7)
add(fx,bell(88,1.6),t1+.05,.3);add(fx,bell(95,1.6),t1+.12,.22);add(fx,crowdn(.9),t1,.26)
for f,m in((.18,84),(.42,79)):add(fx,pop(560),kk('g2',f),.9);add(fx,bell(m,1),kk('g2',f)+.03,.24)
add(fx,horn(.14),kk('g2',.5),.26);add(fx,horn(.2),kk('g2',.5)+.18,.26)
for f,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',f),1.);add(fx,bell(m,1.2),kk('z2',f)+.03,.32)
# ---- voices
def load(f,hp):
    v=np.load(f).astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=bp(v,hp,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max()+1e-9;return np.tanh(v*2.4)/np.tanh(2.4)
v=load('voice.npy',90);kd=load('kid.npy',220);kd=bp(kd,350,4200)*1.15
en=np.maximum(np.abs(v),np.abs(kd));k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');q=np.clip(en/.08,0,1);a=int(.16*SR);q=np.clip(np.convolve(q,np.ones(a)/a,'same')*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus=np.tanh(mus*1.15);mus/=np.abs(mus).max();fx=np.tanh(fx*.95);fx/=np.abs(fx).max()
out=mus*(.52*(1-.56*q))[:,None]+fx*(.62*(1-.42*q))[:,None]+v[:,None]*.84+kd[:,None]*.80
f=int(.3*SR);out[-f:]*=np.linspace(1,0,f)[:,None];out=np.tanh(out*1.05);out/=np.abs(out).max()/.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);m=q>.9;print('voice',rms((v*.84+kd*.8)[m]),'bed',rms((mus*.229+fx*.36)[m]))
