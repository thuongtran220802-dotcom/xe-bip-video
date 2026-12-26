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
B=.36
# ---- nhạc riêng của tập: ban nhạc swing thập niên 40, kèn cla-ri-nét, trống hành khúc
def drip(m=88):
    t=T(1.1);f=mid(m);x=np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*60)))/SR)*np.exp(-t*16);o=x.copy()
    for k,g in((.16,.45),(.33,.24),(.5,.12)):n=int(k*SR);o[n:]+=x[:-n]*g
    return o
def tom(f=95):t=T(.4);return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-16*t))/16*2))*np.exp(-t*9)+.2*bp(rg.standard_normal(len(t)),200,1800)*np.exp(-t*50)
def moo(d=.9,f=175,n=.25):
    t=T(d);u=t/d;p=2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*np.minimum(1,u*1.15))-.18*u)*(1+.012*np.sin(2*np.pi*6*t)))/SR;x=sum(np.sin(p*k)/k**.8 for k in range(1,22));return (bp(x,260,620)*1.2+bp(x,800,1500)*(.25+.75*np.sin(np.pi*u))*.8)*np.minimum(1,t*16)*np.minimum(1,(d-t)*9)*.55
def bark():
    t=T(.16);p=2*np.pi*np.cumsum(430*np.exp(-t*5)+90)/SR;return bp(np.tanh(3*np.sin(p)+.8*rg.standard_normal(len(t))),350,2600)*np.exp(-t*17)*np.minimum(1,t*300)
def rumble(d=1.2):t=T(d);return (bp(rg.standard_normal(len(t)),30,260)*3+np.sin(2*np.pi*42*t+3*np.sin(2*np.pi*7*t)))*np.minimum(1,t*10)*np.exp(-t*2.2)
def step(f=300):t=T(.07);return bp(rg.standard_normal(len(t)),f,f*7)*np.exp(-t*55)
ROLL={'C':[60,64,67,72,64,67,76,67],'F':[60,65,69,72,65,69,77,69],'G':[59,62,67,71,62,67,74,67],'Am':[57,64,69,72,64,69,76,69],'Dm':[62,65,69,74,65,69,77,69],'Em':[59,64,67,71,64,67,76,67]}
def clar(m,d):
    t=T(d);f=mid(m)*(1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*3));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)*a for k,a in((1,1),(3,.5),(5,.28),(7,.14),(2,.08)));return x*np.minimum(1,t*35)*np.minimum(1,(d-t)*25)*np.exp(-t*.5)*.6
def trump(m,d,mute=0):
    t=T(d);f=mid(m)*(1-.03*np.exp(-t*40));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**.7*np.minimum(1,t*(60/k)) for k in range(1,14));return bp(x,700 if mute else 300,2600 if mute else 5200)*np.minimum(1,t*60)*np.minimum(1,(d-t)*22)*np.exp(-t*2)*.5
def brush(d=.16):t=T(d);return bp(rg.standard_normal(len(t)),1800,9000)*np.minimum(1,t*60)*np.exp(-t*20)
def snr(k=1):t=T(.11);return (bp(rg.standard_normal(len(t)),1200,8000)*np.exp(-t*34)+.5*np.sin(2*np.pi*210*t)*np.exp(-t*40))*k
def upbass(m,d=.34):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t*300)*np.minimum(1,(d-t)*40)
def piano(ms,d=.22):
    t=T(d);return sum((np.sin(2*np.pi*mid(m)*t)+.5*np.sin(4*np.pi*mid(m)*t)+.25*np.sin(6*np.pi*mid(m)*t)) for m in ms)*np.exp(-t*9)*np.minimum(1,t*600)*np.minimum(1,(d-t)*40)/len(ms)
SW={'F':(41,[57,60,65,67]),'Dm':(38,[57,60,65,69]),'Gm':(43,[58,62,65,70]),'C7':(36,[58,60,64,70]),'Bb':(46,[58,62,65,67]),'A7':(45,[55,61,64,67]),'Fm':(41,[56,60,65,68]),'Db':(37,[56,61,65,68])}
LK={'F':[72,None,69,72,None,74,72,69],'Dm':[74,72,69,None,65,None,69,72],'Gm':[70,None,74,77,None,74,70,None],'C7':[76,None,72,70,None,67,70,72],'Bb':[74,None,70,74,77,None,74,70],'A7':[73,None,76,79,None,76,73,69],'Fm':[72,None,68,72,None,75,72,68],'Db':[73,None,68,73,None,77,73,68]}
def swing(t0,t1,ch,g=.2,dr=1,lead='c',up=0):
    n=int((t1-t0)/B)
    for i in range(n):
        q=t0+i*B;c=ch[(i//4)%len(ch)];r,v=SW[c];k=i%4
        add(mus,upbass([r,r+4 if c not in('Dm','Gm','Fm') else r+3,r+7,r+(9 if k==3 else 10)][k]+up,B*.95),q,.5)
        add(mus,kick,q,.36*dr);add(mus,brush(),q,.16*dr,.3)
        if k%2:add(mus,snr(),q,.34*dr);add(mus,brush(.1),q+B*.66,.2*dr,.35)
        if k in(1,3):add(mus,piano([m+up for m in v]),q+(B*.66 if k==1 else 0),.24,-.35)
        l=LK[c]
        for h in(0,1):
            m=l[k*2+h]
            if m:add(mus,(clar if lead=='c' else trump)(m+up,B*(.62 if h==0 else .36)),q+(B*.66 if h else 0),g,.25)
def march(t0,t1,g=.22,up=0):
    e=B/2;n=int((t1-t0)/e);M=[65,None,69,72,77,None,72,None,74,None,72,69,65,None,67,None]
    for i in range(n):
        q=t0+i*e
        if i%4==0:add(mus,tom(62),q,.6);add(mus,upbass(41 if i%8==0 else 36,.3),q,.5)
        add(mus,snr(.9 if i%4==2 else .4),q,.42)
        if i%8 in(5,7):add(mus,snr(.4),q+e/2,.34)
        if M[i%16]:add(mus,trump(M[i%16]+up,e*1.5),q,g,.2);add(mus,trump(M[i%16]+up-5,e*1.4),q,g*.5,-.3)
def sky_(t0,t1,ms,seq,g=.4,st=.18):
    add(mus,pad(ms,t1-t0+.3),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,bell(seq[i%len(seq)],.8),t0+i*st,.12,np.sin(i*1.9)*.7)
    for i in range(int((t1-t0)/B)):add(mus,kick,t0+i*B,.45);add(mus,brush(.08),t0+i*B+B/2,.24,.3);add(mus,upbass(ms[0]-12 if ms[0]>47 else ms[0],.3),t0+i*B,.36)
def sneak(t0,t1,root=41,g=.42):
    st=B/2;n=int((t1-t0)/st);P=[0,None,3,None,6,None,7,6,3,None,0,None,-1,None,0,None]
    for i in range(n):
        q=P[i%16];z=t0+i*st
        if q is not None:add(mus,pizz(root+q,.4),z,g);add(mus,clar(root+q+24,.1),z,.1,.3)
        if i%2:add(mus,brush(.07),z,.2,-.3)
        if i%4==0:add(mus,kick,z,.34)
def chomp2():n=int(.055*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),700,4200)*np.exp(-e*70)+.5*np.sin(2*np.pi*480*e)*np.exp(-e*90)
def gnaw(t,d,g=.7,pan=0):[add(fx,chomp2(),t+i*.075,g*(1 if i%2 else .7),pan) for i in range(int(d/.075))]
def drone(d,f=96):t=T(d);x=np.tanh(2*saw(f,t,14)*(.6+.4*np.sin(2*np.pi*27*t)));return bp(x,80,1400)*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)
def neigh(d=.8):
    t=T(d);u=t/d;f=(900-430*u)*(1+.10*np.sin(2*np.pi*15*t));p=2*np.pi*np.cumsum(f)/SR;return bp(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p)+.25*rg.standard_normal(len(t)),500,5000)*np.minimum(1,t*20)*np.minimum(1,(d-t)*8)*.7
def flap():n=int(.3*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),160,2400)*np.exp(-e*13)*(1+.6*np.sin(2*np.pi*24*e))+.8*np.sin(2*np.pi*(120*e+60*(1-np.exp(-e*20))/20))*np.exp(-e*16)
def wind(d):t=T(d);return bp(rg.standard_normal(len(t)),300,1600)*(.6+.4*np.sin(2*np.pi*.9*t))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def splash():n=int(.6*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),500,7000)*np.exp(-e*7)*np.minimum(1,e*80)
def wood(f=420):t=T(.12);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.4*t))*np.exp(-t*42)+.3*bp(rg.standard_normal(len(t)),900,5000)*np.exp(-t*70)
f=lambda i:SH[i]
c_=lambda k,x:kk(k,x)
add(mus,crash,0,.35);swing(0,c_('h1',.62)-.04,['F','C7'],.24,1.1,'t');sky_(c_('h1',.62),f(1)-.04,[41,48,57,60,65],(89,84,81,77,81,84),.42,.12)
swing(f(1),f(3)-.05,['F','Dm','Gm','C7'],.2,1.1,'c');swing(f(3),f(4)-.05,['Bb','F'],.18,.9,'c');swing(f(4),f(5)-.05,['Dm','A7'],.2,1.1,'t')
add(mus,pad([38,45,53,57],c_('a3',.52)-f(5)),f(5),.36);[add(mus,clar(m,.3),f(5)+.1+i*.28,.16) for i,m in enumerate((69,65,62,65))];sneak(c_('a3',.52),f(6)-.05,38)
swing(f(6),c_('b1',.36),['F'],.16,.7,'c');swing(c_('b1',.36),c_('b1',.58)-.04,['Dm'],.24,1.2,'t');[add(mus,trump(m,.42,1),c_('b1',.58)+i*.3,.3) for i,m in enumerate((65,64,63,62,58))];sneak(c_('b1',.58),f(7)-.05,36,.3)
sneak(f(7),f(7)+.4,41);swing(f(7)+.42,c_('b2',.6)-.04,['Gm','C7'],.22,.9,'c');sky_(c_('b2',.6),f(8)-.04,[41,48,57,60,65],(89,84,81,77,81,84),.42,.12)
march(f(8),f(9)-.05,.24);swing(f(9),f(10)-.05,['Bb','C7'],.18,.8,'c')
add(mus,brass([37,43,49],.6),f(10),.32);swing(c_('c2',.18),c_('c2',.5)-.04,['Dm'],.22,1.1,'t');sneak(c_('c2',.5),f(11)-.05,37,.46);add(mus,pad([37,44,50],f(11)-c_('c2',.5)),c_('c2',.5),.28)
swing(f(11),f(12)-.05,['F','C7'],.22,1.1,'t');march(f(12),f(13)-.05,.26,3)
swing(f(13),f(14)-.05,['Gm','C7','F'],.2,1.1,'c');[add(mus,trump(m,.32,1),f(14)+.05+i*.36,.3) for i,m in enumerate((65,61,60,56,53))];[add(mus,upbass(m,.3),f(14)+.05+i*.36,.5) for i,m in enumerate((41,37,36,32,29))]
sky_(f(15),c_('d4',.58)-.04,[46,53,58,62,65],(86,82,77,74,77,82),.4,.2);swing(c_('d4',.58),f(16)-.05,['Bb','F'],.22,.9,'c')
march(f(16),c_('e1',.3),.26);sky_(c_('e1',.3),c_('e1',.55)-.04,[41,48,57,60,65,69],(93,89,84,81,84,89),.44,.12);swing(c_('e1',.55),f(17)-.05,['F','Bb','C7'],.24,1.2,'t')
swing(f(17),f(18)-.05,['Bb','F','Gm','C7'],.2,1,'c')
add(mus,pad([41,48,56,60],c_('f1',.36)-f(18)),f(18),.3);[add(mus,bell(m,1),f(18)+.1+i*.22,.12) for i,m in enumerate((84,80,77,72))];swing(c_('f1',.36),f(19)-.05,['Fm','Db','C7'],.17,.6,'c')
swing(f(19),END-.45,['F','Dm','Gm','C7'],.23,1.1,'t');add(mus,crash,f(20),.4)
for i,m in enumerate((53,57,60,65,69,72,77)):add(mus,bell(m+12,1.5),END-.75+i*.02,.12)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,21):add(fx,pop(380+(i%5)*60),SH[i]+.12,.55);add(fx,pop(520+(i%4)*50),SH[i]+.26,.55)
add(fx,wind(1.9),0,.5);add(fx,flap(),.05,1.,-.4);add(fx,flap(),.25,1.,.4);add(fx,squeak(3,1900),.4,.3,.4);add(fx,drone(1.9),0,.18)
q=c_('h1',.62);add(fx,drone(1.2,110),q,.3);[add(fx,flap(),q+.1+i*.13,.8,np.sin(i*2)*.7) for i in range(7)]
q=c_('h2',.5);[add(fx,boom(.35,230+i*20,70),q+.18+i*.09,.7) for i in range(4)];[add(fx,ding(84+i*3),q+.3+i*.09,.14) for i in range(4)]
q=c_('h3',.42);gnaw(f(2)+.1,q-f(2),.8,-.2);add(fx,slide(520,170,.5),q+.05,.24);add(fx,rumble(.6),q+.1,.5);add(fx,boom(.8,150,38),q+.55,1.1);add(fx,wood(200),q+.56,.9);[add(fx,squeak(2,1800+i*300),c_('h3',.66)+.2+i*.3,.28,(i-.5)) for i in range(2)]
[add(fx,boom(.35,240-i*15,80),f(3)+.32+i*.13,.65,np.sin(i*2)*.6) for i in range(5)];q=c_('a1',.42);[add(fx,splash(),q+.12+i*.12,.7,(i-1)*.6) for i in range(3)];add(fx,boing(.5,160),q+.45,.5)
gnaw(f(4)+.05,c_('a2',.32)-f(4),.7);[add(fx,wood(300+(i%4)*60),f(4)+.35+i*.12,.6,np.sin(i*1.7)*.6) for i in range(11)];q=c_('a2',.58);add(fx,splash(),q,1.);add(fx,wind(.9),q,.4);add(fx,slide(400,220,.4),q+.2,.2)
add(fx,wind(1.6),f(5),.55);q=c_('a3',.52);add(fx,boom(.4,200,60),q+.2,.8);add(fx,brass([48,51,54],.5),q+.3,.26)
[add(fx,step(260),f(6)+.1+i*.2,.6,np.sin(i)*.3) for i in range(4)];q=c_('b1',.36);add(fx,neigh(.8),q-.05,.9,.2);[add(fx,step(200),q+.1+i*.12,1.,(i%2-.5)) for i in range(5)];q=c_('b1',.58);add(fx,slide(700,240,.9),q+.1,.2);[add(fx,drip(70+i*4),q+.2+i*.3,.35,np.sin(i*2)*.6) for i in range(4)];add(fx,squeak(2,1300),q+.5,.24,.2)
q=f(7)+.42;[add(fx,bell(m,1.2),q+i*.05,.26) for i,m in enumerate((84,88,91,96))];add(fx,pop(900),q,.8);q=c_('b2',.6);add(fx,flap(),q+.1,1.3);add(fx,wind(1.),q,.5);add(fx,squeak(3,1900),q+.35,.3)
[add(fx,flap(),f(8)+.12+i*.16,1.,np.sin(i*2.1)*.7) for i in range(5)];add(fx,ding(88),c_('b3',.42),.24)
[add(fx,wood(520+i*40),f(9)+.1+i*.08,.45,np.sin(i)*.5) for i in range(6)];add(fx,ding(91),f(9)+.45,.22)
gnaw(c_('c2',.2),c_('c2',.48)-c_('c2',.2),1.,.1);q=c_('c2',.5);gnaw(q+.05,.35,.8);add(fx,pop(300),q+.45,.9);add(fx,squeak(3,2100),q+.55,.4);add(fx,wind(1.6),q,.55)
q=c_('c3',.22);[add(fx,wood(360 if i%2 else 480),q+i*.36,.9) for i in range(3)];q=c_('c3',.62);add(fx,slide(1600,300,.3),q,.3);add(fx,boom(.7,170,44),q+.3,1.1);add(fx,wood(260),q+.32,1.);add(fx,boing(.55,220),q+.36,.7);[add(fx,bell(m,1.2),q+.36+i*.05,.2) for i,m in enumerate((77,81,84,89))]
q=c_('d1',.64);add(fx,crash,q,.3);[add(fx,bell(m,1.2),q+i*.06,.2) for i,m in enumerate((84,88,91,96,100))];add(fx,squeak(2,1500),q+.35,.34)
for t_ in(f(13),c_('d2',.68),c_('d2',.68)+.5,c_('d2',.68)+1.0):
    if t_<f(14)-.3:add(fx,slide(1500,320,.28),t_,.24);add(fx,boom(.35,190,60),t_+.28,.8);add(fx,wood(300),t_+.29,.8);add(fx,boing(.3,240),t_+.32,.4)
q=c_('d2',.2);[add(fx,step(420),q+i*.1,.5) for i in range(4)];q=c_('d2',.4);add(fx,squeak(4,2000),q+.05,.4);add(fx,slide(300,620,.3),q,.22);add(fx,wood(240),c_('d2',.68)-.1,.9)
[add(fx,step(330),f(14)+.05+i*.18,.7,-.4+i*.1) for i in range(5)];add(fx,wood(300),f(14)+1.0,.7);add(fx,wood(220),f(14)+1.22,1.1);add(fx,boom(.25,220,90),f(14)+1.23,.6);add(fx,slide(420,210,.35),f(14)+.4,.12)
add(fx,drone(1.8,104),f(15),.32);add(fx,wind(1.8),f(15),.4);q=c_('d4',.58);[add(fx,squeak(2,2300+i*250),q+.15+i*.18,.3,(i-1)*.6) for i in range(3)];[add(fx,bell(84+[0,4,7,12,16][i],1.),q+.2+i*.08,.18) for i in range(5)]
add(fx,wind(1.9),f(16),.55);[add(fx,flap(),f(16)+.1+i*.14,.8,np.sin(i*2.3)*.8) for i in range(12)];add(fx,drone(1.,110),f(16),.24);q=c_('e1',.55);[add(fx,boom(.25,260,90),q+.24+i*.05,.4,np.sin(i*1.9)*.7) for i in range(9)];add(fx,crash,q+.3,.3);[add(fx,squeak(2,1700+i*160),q+.4+i*.13,.22,np.sin(i*2)*.7) for i in range(6)]
[add(fx,splash(),f(17)+.15+i*.3,.35,(i-.5)) for i in range(2)];q=c_('e2',.34);[add(fx,wood(300+(i%4)*60),q+i*.055,.55,np.sin(i*1.7)*.6) for i in range(10)];q=c_('e2',.56);[add(fx,boom(.3,230,80),q+.05+i*.12,.6,i-.5) for i in range(2)];q=c_('e2',.72);[add(fx,pop(520+i*70),q+i*.08,.8,(i-2)*.3) for i in range(5)];[add(fx,squeak(2,2700+i*150),q+.12+i*.1,.24,(i-2)*.3) for i in range(5)]
[add(fx,step(1500),f(18)+.1+i*.05,.35) for i in range(16)];add(fx,slide(300,460,.6),f(18)+.2,.12);q=c_('f1',.36);[add(fx,step(2600),q+i*.0833,.45,.5) for i in range(int((f(19)-q)/.0833))];q=c_('f1',.72);[add(fx,bell(m,1.2),q+i*.06,.2) for i,m in enumerate((81,84,88,93))];add(fx,squeak(3,1900),q+.25,.28,.3)
add(fx,wind(2.9),f(19),.45);[add(fx,flap(),f(19)+.12+i*.1,.8,np.sin(i*2.1)*.7) for i in range(5)];add(fx,bark(),f(19)+.75,.8,-.6);add(fx,moo(.6,260),f(19)+1.1,.6,.6);add(fx,neigh(.6),f(19)+1.6,.5,.6);add(fx,squeak(2,1600),f(19)+2.1,.3)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,squeak(3,1700),f(20)+1.35,.3,.4)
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
