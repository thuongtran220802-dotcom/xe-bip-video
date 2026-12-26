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

def marim(m,d=.5):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.45*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*60))*np.minimum(1,t*900)
def block(f=900):t=T(.08);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.4*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*80)
def squeak(n=2,f=2600):
    out=np.zeros(int(.12*n*SR))
    for i in range(n):
        t=T(.09);x=np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/.09)))/SR)*np.sin(np.pi*t/.09);k=int(i*.11*SR);out[k:k+len(x)]+=x[:len(out)-k]
    return out
def boing(d=.5,f=190):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*7)*np.sin(2*np.pi*13*t)))/SR)*np.exp(-t*7)
def chomp():
    n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),300,2600)*np.exp(-e*38)
def slide(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def ding(m=88):return bell(m,1.4)
B=.4
# ---- nhạc riêng của tập: banjo đồng quê, hang động ngân vang, van-xơ Pháp, trống hang cổ
def banjo(m,d=.42):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.7*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.55*np.sin(6*np.pi*f*t)*np.exp(-t*14)+.4*np.sin(10*np.pi*f*t)*np.exp(-t*26))*np.exp(-t*10)*np.minimum(1,t*1500)+.1*bp(rg.standard_normal(len(t)),2500,7000)*np.exp(-t*160)
def fiddle(m,d):
    t=T(d);f=mid(m)*(1+.006*np.sin(2*np.pi*5.8*t)*np.minimum(1,t*4));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k for k in range(1,11));return bp(x,500,5200)*np.minimum(1,t*18)*np.minimum(1,(d-t)*16)
def accord(m,d):
    t=T(d);x=sum(np.sign(np.sin(2*np.pi*mid(m)*q*t))*.5+np.sin(2*np.pi*mid(m)*q*t) for q in(.994,1.006));return bp(x,350,4200)*np.minimum(1,t*30)*np.minimum(1,(d-t)*18)
def drip(m=88):
    t=T(1.1);f=mid(m);x=np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*60)))/SR)*np.exp(-t*16);o=x.copy()
    for k,g in((.16,.45),(.33,.24),(.5,.12)):n=int(k*SR);o[n:]+=x[:-n]*g
    return o
def tom(f=95):t=T(.4);return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-16*t))/16*2))*np.exp(-t*9)+.2*bp(rg.standard_normal(len(t)),200,1800)*np.exp(-t*50)
def moo(d=.9,f=175,n=.25):
    t=T(d);u=t/d;p=2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*np.minimum(1,u*1.15))-.18*u)*(1+.012*np.sin(2*np.pi*6*t)))/SR;x=sum(np.sin(p*k)/k**.8 for k in range(1,22));return (bp(x,260,620)*1.2+bp(x,800,1500)*(.25+.75*np.sin(np.pi*u))*.8)*np.minimum(1,t*16)*np.minimum(1,(d-t)*9)*.55
def bark():
    t=T(.16);p=2*np.pi*np.cumsum(430*np.exp(-t*5)+90)/SR;return bp(np.tanh(3*np.sin(p)+.8*rg.standard_normal(len(t))),350,2600)*np.exp(-t*17)*np.minimum(1,t*300)
def siren(d):
    t=T(d);f=np.where((t*3.2)%1<.5,660,880);return bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),500,2800)*np.minimum(1,t*8)*np.minimum(1,(d-t)*5)
def horn(d=.45):t=T(d);return bp(np.tanh(saw(233,t,12)+saw(294,t,12)),200,3200)*np.minimum(1,t*50)*np.minimum(1,(d-t)*20)
def rumble(d=1.2):t=T(d);return (bp(rg.standard_normal(len(t)),30,260)*3+np.sin(2*np.pi*42*t+3*np.sin(2*np.pi*7*t)))*np.minimum(1,t*10)*np.exp(-t*2.2)
def step(f=300):t=T(.07);return bp(rg.standard_normal(len(t)),f,f*7)*np.exp(-t*55)
ROLL={'C':[60,64,67,72,64,67,76,67],'F':[60,65,69,72,65,69,77,69],'G':[59,62,67,71,62,67,74,67],'Am':[57,64,69,72,64,69,76,69],'Dm':[62,65,69,74,65,69,77,69],'Em':[59,64,67,71,64,67,76,67]}
def hoedown(t0,t1,ch,g=.3,dr=1,up=0,fd=None):
    e=B/2;n=int((t1-t0)/e)
    for i in range(n):
        q=t0+i*e;c=ch[(i//8)%len(ch)];add(mus,banjo(ROLL[c][i%8]+up),q,g,np.sin(i*1.9)*.45)
        if i%2==0:add(mus,bass(CH[c][0]-12+(7 if i%4==2 else 0)+up),q,.34);add(mus,kick if i%4==0 else sn,q,(.75 if i%4==0 else .34)*dr)
        add(mus,hat,q,(.12 if i%2==0 else .26)*dr,.35)
        if i%4==3:add(mus,block(1500),q,.1*dr,-.5)
        if fd and i%4==0:add(mus,fiddle(fd[(i//4)%len(fd)]+up,B*1.9),q,.075,-.35)
def cave(t0,t1,ms,g=.36,seq=(84,79,76,72,76,79),st=.32):
    add(mus,pad(ms,t1-t0+.35),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,bell(seq[i%len(seq)],1.0),t0+i*st,.1,np.sin(i*2.3)*.7)
    for i in range(int((t1-t0)/.7)):add(mus,drip([88,91,83,95][i%4]),t0+.2+i*.7,.16,np.sin(i*1.3)*.8)
def tension(t0,t1,root=40,g=.42):
    st=B/2;n=int((t1-t0)/st)
    for i in range(n):
        q=t0+i*st;add(mus,pizz(root+[0,0,12,0,1,1,13,1,0,0,12,0,-1,-1,11,-1][i%16],.3),q,g);add(mus,hat,q,.18,.3)
        if i%4==0:add(mus,tom(72),q,.5)
        if i%8==6:add(mus,tom(110),q,.4,.4)
def waltz(t0,t1,g=.2):
    b=.3;n=int((t1-t0)/b);C=[('Am',[76,72,69]),('Dm',[77,74,69]),('Em',[76,71,68]),('Am',[72,76,81])]
    for i in range(n):
        q=t0+i*b;c,ml=C[(i//3)%4]
        if i%3==0:add(mus,bass(CH[c][0]-12),q,.36)
        else:
            for m in CH[c][1]:add(mus,accord(m,.16),q,.045,-.3)
        add(mus,accord(ml[i%3],b*.95),q,g*.55,.2)
def ancient(t0,t1):
    st=.2;n=int((t1-t0)/st);P=[95,0,140,95,0,95,140,0];Q=[57,None,60,62,None,64,62,60,57,None,55,57,None,60,57,None]
    add(mus,pad([45,52,57],t1-t0+.2),t0,.3)
    for i in range(n):
        q=t0+i*st
        if P[i%8]:add(mus,tom(P[i%8]),q,.55,.3 if P[i%8]>100 else -.2)
        if Q[i%16]:add(mus,marim(Q[i%16]+12,.5),q,.28,np.sin(i)*.4)
        if i%2:add(mus,step(2500),q,.2,.5)
f=lambda i:SH[i]
c_=lambda k,x:kk(k,x)
add(mus,crash,0,.35);hoedown(0,c_('h1',.47)-.05,['C','G'],.34);cave(c_('h1',.47),f(1)-.05,[48,55,60,64,71],.42,(88,83,79,76),.14)
hoedown(f(1),f(2)-.05,['C','F','G','C'],.32,1,0,[72,76,77,74]);hoedown(f(2),c_('h3',.3)-.05,['Am'],.26,.6);add(mus,pad([44,50,56],1.4),c_('h3',.3),.3);hoedown(c_('h3',.66),f(3)-.05,['F','G'],.3,1)
hoedown(f(3),c_('a1',.3),['G'],.3,.9);tension(c_('a1',.6),f(4)-.05,43);tension(f(4),f(5)-.05,45)
hoedown(f(5),f(6)-.05,['Am','F','G'],.3,1.15,0,[69,72,74,76]);add(mus,pad([41,48,53,56],f(7)-f(6)+.2),f(6),.4)
for i in range(int((f(7)-f(6))/.4)):add(mus,tom(64),f(6)+i*.4,.42);add(mus,pizz([53,56,60,56][i%4],.5),f(6)+i*.4+.2,.24)
tension(f(7),c_('b2',.46)-.05,43);add(mus,pad([39,45,51],f(8)-c_('b2',.46)),c_('b2',.46),.34)
hoedown(f(8),c_('b3',.36)-.05,['C','G'],.36,1.2,0,[76,79]);tension(c_('b3',.36),f(9)-.05,45)
add(mus,pad([53,57,60,64],f(10)-f(9)+.2),f(9),.3)
for i in range(int((f(10)-f(9))/.2)):add(mus,marim([65,69,72,76,77,76,72,69][i%8]+12,.4),f(9)+i*.2,.2,np.sin(i)*.5)
add(mus,pad([45,52,56],c_('c2',.36)-f(10)+.1),f(10),.34);cave(c_('c2',.36),f(11)-.05,[41,48,55,60,64,67],.5,(91,88,84,79,76,79,84,88),.19)
tension(f(11),c_('d1',.68)-.05,45,.44);hoedown(c_('d1',.68),f(13)-.05,['F','G','C','C','Am','F','C','G'],.32,1.1,0,[72,74,76,79,76,77,76,74])
for i,m in enumerate((65,68,71,74,77)):add(mus,pizz(m,.5),f(13)+.1+i*.24,.34)
add(mus,pad([50,56,59],f(14)-f(13)),f(13),.28)
cave(f(14),f(15)-.05,[50,57,62,65,69],.36,(86,81,77,74,77,81,84,81),.2)
for i in range(int((f(15)-f(14))/B)):add(mus,kick,f(14)+i*B,.42);add(mus,pizz([50,57,53,57][i%4],.4),f(14)+i*B,.3)
add(mus,pad([39,45,51,54],c_('e3',.5)-f(15)),f(15),.4);tension(f(15),c_('e3',.5)-.1,39,.4)
hoedown(f(16),f(17)-.05,['F','C','G','C'],.32,1.1,0,[77,76,74,79])
add(mus,brass([38,44,50],.7),f(17),.3);hoedown(c_('f1',.33),f(18)-.05,['Am','Dm','G','C'],.28,.8)
waltz(f(18),f(19)-.05,.24);ancient(f(19),f(20)-.05);cave(f(20),f(21)-.05,[45,52,57,60,67],.4,(88,84,81,76,72,76,81,84),.22)
for i in range(int((f(21)-f(20))/B)):add(mus,kick if i%2==0 else hat,f(20)+i*B,.4)
hoedown(f(21),END-.45,['C','F','G','C','Am','F','G','C'],.32,1.1,0,[76,77,79,76,72,77,74,79]);add(mus,crash,f(22),.4)
for m in(48,60,64,67,72,76):add(mus,banjo(m+12,1.4),END-.75,.16)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,23):add(fx,pop(380+(i%5)*60),SH[i]+.12,.55);add(fx,pop(520+(i%4)*50),SH[i]+.26,.55)
def fall(t,d=.8,g=.3):add(fx,slide(1500,260,d),t,g)
add(fx,moo(.7,250),.05,.8,.2);add(fx,boom(.35,220,70),.42,.7);fall(.55,.75,.2);add(fx,boom(.5),c_('h1',.47)+.05,.8);[add(fx,bell(m,1.4),c_('h1',.5)+i*.06,.2) for i,m in enumerate((79,83,86,91,95))]
add(fx,moo(.8,150),f(1)+.35,.5,.5);add(fx,boom(.4,200,60),c_('h2',.4)+.3,.7);add(fx,ding(88),c_('h2',.4)+.36,.24)
t0=c_('h3',.3);add(fx,rumble(1.5),t0-.3,1.2);add(fx,boom(1.,140,34),t0+.1,1.1);[add(fx,step(220),t0+i*.07,.8,np.sin(i)*.6) for i in range(12)];add(fx,moo(.5,165),t0+.5,.5,.5);add(fx,boom(.35,240,80),c_('h3',.66)+.28,.6);add(fx,moo(.5,260),c_('h3',.66)+.6,.4,.3)
[add(fx,step(500),f(3)+.05+i*.09,.5) for i in range(6)];t1=c_('a1',.3);add(fx,moo(.8,280),t1,.9);fall(t1+.05,.85,.36);add(fx,rumble(.8),c_('a1',.6)+.05,.6);[add(fx,pop(700+i*150),c_('a1',.6)+.15+i*.1,.5,(i-1)*.5) for i in range(3)]
[add(fx,slide(260,420,.22),f(4)+.2+i*.45,.16) for i in range(3)];q=c_('a2',.62);add(fx,brass([50,53,57],.25),q,.28);add(fx,brass([48,51,54],.5),q+.27,.3);add(fx,moo(.7,150),q+.35,.4,.5)
add(fx,siren(1.25),f(5)+.05,.28,-.3);add(fx,horn(.4),f(5)+.95,.4,.3);[add(fx,step(260),c_('a3',.45)+.3+i*.1,.8) for i in range(2)]
add(fx,rumble(1.2),f(6),.4);[add(fx,drip(80+i*3),f(6)+.3+i*.55,.4,np.sin(i*2)*.7) for i in range(3)];[add(fx,pop(330+i*50),f(6)+.12+i*.09,.6,(i-1.5)*.4) for i in range(4)]
[add(fx,block(620+i%2*80),f(7)+.08+i*.17,.32,(i%2-.5)*.4) for i in range(7)];q=c_('b2',.46);[add(fx,step(900),q+.35+i*.11,.55,.4) for i in range(5)];add(fx,drip(76),q+.2,.5);add(fx,pop(900),q+.62,.4);add(fx,pop(900),q+1.1,.4)
add(fx,moo(.75,260),f(8)+.1,.8);[add(fx,bell(m,1.2),f(8)+.05+i*.05,.24) for i,m in enumerate((76,79,84,88))];[add(fx,step(420),c_('b3',.36)+.1+i*.16,.5,-.3+i*.07) for i in range(8)]
add(fx,moo(.5,270),f(9)+.5,.6,-.4);[add(fx,step(300),f(9)+.15+i*.13,.6,.4) for i in range(4)];add(fx,ding(91),f(9)+.75,.22)
add(fx,slide(300,520,.6),f(10)+.15,.14);q=c_('c2',.36);add(fx,boom(1.2,120,34),q,1.1);add(fx,crash,q,.3);[add(fx,bell(m,1.8),q+.05+i*.09,.2,np.sin(i*2)*.7) for i,m in enumerate((72,79,84,88,91,96))]
add(fx,slide(280,480,.35),f(11)+.15,.22);q=c_('d1',.35);add(fx,boing(.4,230),q-.05,.5);add(fx,slide(420,760,.3),q,.22);q=c_('d1',.68);add(fx,slide(400,1500,.4),q,.3);add(fx,boom(.5,220,60),q+.42,.8);add(fx,crash,q+.42,.26);add(fx,moo(.6,270),q+.5,.7)
[add(fx,step(520),f(12)+.06+i*.09,.5,-.6+i*.08) for i in range(8)];q=c_('d2',.5);add(fx,moo(.9,145),q,.7,.4);add(fx,moo(.55,270),q+.55,.55,-.4);[add(fx,bell(84+[0,4,7,12,16][i],1.),q+.1+i*.09,.18) for i in range(5)]
add(fx,boing(.5,180),f(13)+.35,.5);[add(fx,drip(84+(i*5)%14),f(14)+.1+i*.2,.42,np.sin(i*2.1)*.8) for i in range(17)]
for i in range(int((f(15)-c_('e2',.45))/.13)):add(fx,step(700),c_('e2',.45)+i*.13,.3,np.sin(i)*.5)
q=c_('e3',.5);add(fx,rumble(.7),q-.45,.7);add(fx,boom(1.3,150,32),q+.02,1.3);add(fx,rumble(1.4),q,1.2);add(fx,boom(.7,120,40),q+.62,1.);[add(fx,step(260),q+.1+i*.06,.9,np.sin(i)*.7) for i in range(14)]
[add(fx,pop(420+i*45),f(16)+.12+i*.075,.6,np.sin(i*1.7)*.6) for i in range(15)];add(fx,ding(91),c_('e4',.66),.26)
add(fx,moo(.45,270),c_('f1',.33)+.4,.5,.3);add(fx,pop(760),c_('f1',.33)+.6,.6)
[add(fx,step(600),f(18)+.05+i*.075,.45,-.7+i*.05) for i in range(16)];[add(fx,step(1800),c_('f2',.45)+i*.12,.5,.3) for i in range(6)];q=c_('f2',.72);[add(fx,bark(),q+i*.2,1.1,.2) for i in range(3)];[add(fx,bell(m,1.2),q+.05+i*.06,.18) for i,m in enumerate((84,88,91,96))]
[add(fx,tom(120),f(19)+.05+i*.14,.7,np.sin(i*2)*.6) for i in range(6)];add(fx,bark(),c_('f3',.56)+.15,.7,.5);add(fx,bark(),c_('f3',.56)+.38,.7,.5)
add(fx,pop(500),f(20)+.2,.5);add(fx,slide(300,900,.35),c_('g1',.42)+.02,.24);add(fx,boing(.5,170),c_('g1',.42)+.2,.5)
add(fx,moo(.6,265),c_('g2',.68),.55,.5);add(fx,moo(.8,148),f(21)+.7,.3,.1);add(fx,ding(88),c_('g2',.2),.2)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,moo(.55,265),f(22)+1.3,.45,.4)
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
