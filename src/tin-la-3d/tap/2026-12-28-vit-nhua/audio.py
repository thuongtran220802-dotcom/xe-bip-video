import numpy as np, wave, json
from scipy.signal import butter,sosfilt,resample_poly,lfilter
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
B=.35
# ---- nhạc riêng của tập: trống thép, ukulele, phong cầm, marimba kiểu đi biển
J2=json.load(open('t.json'));import re
CP=json.loads(re.search(r'export const CAP=(\[.*?\]);\n',open('data.js').read(),re.S).group(1))
wt=lambda k:[w[1] for c in CP if K[k][0]-.01<=c['a']<K[k][1] for w in c['w']]
def flute(m,d,v=.012):
    t=T(d);f=mid(m)*(1+v*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*3))*(1-.04*np.exp(-t*45));p=2*np.pi*np.cumsum(f)/SR
    x=np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p)+.10*bp(rg.standard_normal(len(t)),1500,6000);return x*np.minimum(1,t*30)*np.minimum(1,(d-t)*18)*.55
def trump(m,d):
    t=T(d);f=mid(m)*(1-.03*np.exp(-t*40));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**.7*np.minimum(1,t*(60/k)) for k in range(1,14));return bp(x,300,4200)*np.minimum(1,t*60)*np.minimum(1,(d-t)*22)*np.exp(-t*2)*.5
def upbass(m,d=.34):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t*300)*np.minimum(1,(d-t)*40)
def brush(d=.1):t=T(d);return bp(rg.standard_normal(len(t)),2500,10000)*np.minimum(1,t*60)*np.exp(-t*30)
def step(f=300):t=T(.07);return bp(rg.standard_normal(len(t)),f,f*7)*np.exp(-t*55)
def wind(d):t=T(d);return bp(rg.standard_normal(len(t)),300,1600)*(.6+.4*np.sin(2*np.pi*.9*t))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def buzz(d,f=210):t=T(d);return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*3.1*t)))/SR)),300,3000)*(.5+.5*np.sin(2*np.pi*2.3*t))*np.minimum(1,t*10)*np.minimum(1,(d-t)*8)
def splat():n=int(.25*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),150,1400)*np.exp(-e*22)+.7*np.sin(2*np.pi*(180*e-260*e*e))*np.exp(-e*14)
def bleat(f=330,d=.45):t=T(d);p=2*np.pi*np.cumsum(f*(1+.14*np.sin(np.pi*t/d))*(1+.05*np.sin(2*np.pi*24*t)))/SR;return bp(sum(np.sin(p*k)/k**.8 for k in range(1,14)),400,2600)*np.minimum(1,t*25)*np.minimum(1,(d-t)*12)*.5
def flip():n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),1500,8000)*np.minimum(1,e*60)*np.exp(-e*30)
def tick(f=2400):t=T(.03);return np.sin(2*np.pi*f*t)*np.exp(-t*160)
def clar(m,d):
    t=T(d);f=mid(m)*(1+.008*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*3))*(1-.03*np.exp(-t*50));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**1.15 for k in(1,3,5,7,9))+.18*np.sin(2*p);return bp(x,200,3600)*np.minimum(1,t*50)*np.minimum(1,(d-t)*25)*.5
def ep(ms,d=.4):t=T(d);return sum((np.sin(2*np.pi*mid(m)*t+.9*np.exp(-t*9)*np.sin(2*np.pi*mid(m)*t))+.2*np.sin(2*np.pi*mid(m)*4*t)*np.exp(-t*20)) for m in ms)/len(ms)*np.exp(-t*5)*np.minimum(1,t*400)*np.minimum(1,(d-t)*40)
def rim():t=T(.05);return (np.sin(2*np.pi*1700*t)+.6*np.sin(2*np.pi*2600*t))*np.exp(-t*110)
def whistle(a,b,d):t=T(d);f=a*(b/a)**(t/d)*(1+.02*np.sin(2*np.pi*7*t));return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*20)*np.minimum(1,(d-t)*20)
def taiko(f=62,d=.6):t=T(d);return np.sin(2*np.pi*(f*t+f*1.3*(1-np.exp(-20*t))/20))*np.exp(-t*7)+.35*bp(rg.standard_normal(len(t)),120,900)*np.exp(-t*30)
def steel(m,d=.6):t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*5*t)*.02)+.55*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*4)+.28*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*8)+.14*np.sin(2*np.pi*f*4.1*t)*np.exp(-t*14))*np.exp(-t*4.2)*np.minimum(1,t*300)*np.minimum(1,(d-t)*40)
def pluck(m,d=.5,br=.7):
    f=mid(m);n=int(d*SR);P=int(SR/f);x=np.zeros(n);x[:P]=bp(rg.uniform(-1,1,P+400),None,2000+4500*br)[200:200+P];a=np.zeros(P+2);a[0]=1;a[P]=-.5*.992;a[P+1]=-.5*.992
    y=lfilter([1],a,x);e=np.arange(n)/SR;return y/(np.abs(y).max()+1e-9)*np.exp(-e*4.5)*np.minimum(1,(d-e)*40)
PC={}
def uke(ms,d=.3,up=0):
    o=np.zeros(int((d+.06)*SR))
    for i,m in enumerate(ms if not up else ms[::-1]):
        k=(m,d)
        if k not in PC:PC[k]=pluck(m+12,d)
        j=int(i*.009*SR);x=PC[k];o[j:j+len(x)]+=x[:len(o)-j]
    return o/len(ms)*1.5
def accor(ms,d):t=T(d);x=sum(saw(mid(m)*q,t,14)*(1+.12*np.sin(2*np.pi*6*t)) for m in ms for q in(.995,1.005));return bp(np.tanh(x*.3),260,4200)*np.minimum(1,t*18)*np.minimum(1,(d-t)*14)*.55
def pipe(m,d):t=T(d);f=mid(m)*(1+.006*np.sin(2*np.pi*5.5*t));p=2*np.pi*np.cumsum(f)/SR;return bp(sum(np.sin(p*k)/k**.55 for k in range(1,16)),500,5200)*np.minimum(1,t*60)*np.minimum(1,(d-t)*50)*.4
def drone(d,m=45):t=T(d);return bp(sum(saw(mid(q)*r,t,12) for q in(m,m+12,m+7) for r in(.998,1.002)),150,2400)*np.minimum(1,t*12)*np.minimum(1,(d-t)*12)*.16
def shaker():t=T(.07);return bp(rg.standard_normal(len(t)),5000,None)*np.exp(-((t-.02)/.018)**2)
def conga(f=210,d=.22):t=T(d);return np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-40*t))/40))*np.exp(-t*17)+.15*bp(rg.standard_normal(len(t)),800,3500)*np.exp(-t*80)
def sub(m,d=.5):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(mid(m)*(1+.6*np.exp(-t*30)))/SR))*np.exp(-t*3.4)*np.minimum(1,(d-t)*25)
def clap():t=T(.12);e=sum(np.exp(-np.maximum(0,t-o)*70)*(t>=o) for o in(0,.012,.026));return bp(rg.standard_normal(len(t)),900,5000)*e*.5
def quack(f=430,d=.2):
    t=T(d);u=t/d;p=2*np.pi*np.cumsum(f*(1.25-.45*u))/SR;x=np.zeros(len(t))
    for k in range(1,16):fk=f*k;x+=np.sin(p*k)*sum(g*np.exp(-((fk-c)/w)**2) for c,w,g in((1050,260,1),(1800,300,.7),(2900,380,.4)))
    x=np.tanh(x*2.4*(1+.5*np.sin(2*np.pi*62*t)));return x*np.minimum(1,t*120)*np.minimum(1,(d-t)*30)*.6
def rubber(d=.22,f=900):t=T(d);u=t/d;q=f*(1+1.1*np.sin(np.pi*u)**.7);return (np.sin(2*np.pi*np.cumsum(q)/SR)+.4*np.sin(4*np.pi*np.cumsum(q)/SR))*np.sin(np.pi*u)**.5*.5
def water(d=.6):t=T(d);x=bp(rg.standard_normal(len(t)),500,6000)*np.exp(-t*7)*np.minimum(1,t*50);return x+.5*sum(np.sin(2*np.pi*(f*t+f*2.4*t*t))*np.exp(-np.maximum(0,t-o)*26)*(t>=o) for f,o in((420,.05),(560,.13),(700,.2),(500,.28)))*.6
def drop(f=700):t=T(.1);return np.sin(2*np.pi*(f*t+f*5*t*t))*np.exp(-t*36)
def ocean(d):t=T(d);return bp(rg.standard_normal(len(t)),180,2600)*(.45+.55*np.sin(2*np.pi*.42*t-1)**2)*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def thunder(d=1.8):t=T(d);return np.tanh(3*bp(rg.standard_normal(len(t)),30,260)*np.exp(-t*2.2)*(1+.6*np.sin(2*np.pi*7*t)))+.5*bp(rg.standard_normal(len(t)),1500,9000)*np.exp(-t*30)
def horn(d=.9):t=T(d);return bp(saw(98,t,18)+saw(147,t,14)*.8,70,1100)*np.minimum(1,t*12)*np.minimum(1,(d-t)*9)*.45
def gull(d=.28,f=1500):t=T(d);u=t/d;q=f*(1+.5*np.sin(np.pi*u));return bp(np.tanh(2*np.sin(2*np.pi*np.cumsum(q)/SR)),900,5000)*np.sin(np.pi*u)*.35
def ice():t=T(.35);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,r in((3100,30),(4350,38),(5800,46)))*.4+bp(rg.standard_normal(len(t)),2500,9000)*np.exp(-t*60)*.7
CC={'C':(36,[60,64,67]),'F':(41,[60,65,69]),'G':(43,[59,62,67]),'Am':(45,[60,64,69]),'Dm':(38,[62,65,69]),'Em':(40,[59,64,67]),'Bb':(34,[58,62,65]),'D':(38,[62,66,69]),'A':(33,[61,64,69]),'E7':(40,[59,62,68])}
MR=[[79,None,None,79,None,76,79,None,84,None,83,81,79,None,76,None],[81,None,81,79,None,77,76,None,74,None,76,77,79,None,None,None],[72,76,None,79,None,81,79,None,76,None,74,None,72,74,76,None],[84,None,79,None,81,79,None,76,None,77,76,74,72,None,None,None]]
B=.34
def calyp(t0,t1,ch,lead='s',g=.3,dr=1,rf=0,up=0,b=None):
    b=b or B;e=b/2;n=int((t1-t0)/e+.01)
    for i in range(n):
        q=t0+i*e;r,c=CC[ch[(i//8)%len(ch)]];j=i%8
        if j in(0,3,6):add(mus,sub(r+up+(0 if j==0 else 7 if j==3 else 12),e*2.2),q,.5)
        if j in(0,4):add(mus,kick,q,.5*dr)
        if j in(2,6):add(mus,clap(),q,.4*dr)
        add(mus,shaker(),q,(.34 if i%2==0 else .2)*dr,.4)
        if j in(1,3,6,7):add(mus,conga(190 if j!=7 else 260),q,.3*dr,-.4)
        if j in(2,3,5,6):add(mus,uke([m+up for m in c],.26,j in(3,6)),q,.34,-.3)
        m=MR[rf][i%16]
        if m:
            x=steel(m+up,.55) if lead=='s' else accor([m+up-12,m+up],e*1.7) if lead=='a' else marim(m+up,.5) if lead=='m' else flute(m+up,e*1.8)
            add(mus,x,q,g*(.7 if lead=='a' else 1),.2)
def storm(t0,t1,root=38,g=.4):
    e=.15;n=int((t1-t0)/e);P=[0,0,1,0,0,3,1,0,0,0,6,0,5,3,1,0]
    for i in range(n):
        q=t0+i*e
        if i%4==0:add(mus,taiko(56),q,.75)
        if i%8==6:add(mus,taiko(84,.3),q,.5)
        x=np.tanh(saw(mid(root+12+P[i%16]),T(.15),9)*1.4)*np.exp(-T(.15)*9);add(mus,x,q,g*.8,.15*(-1)**i)
        if i%16==0:add(mus,brass([root,root+6,root+12],e*7),q,.24)
def dream(t0,t1,ms,seq,g=.4,st=.17):
    add(mus,pad(ms,t1-t0+.3),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,steel(seq[i%len(seq)],.8),t0+i*st,.16,np.sin(i*1.9)*.7);add(mus,bell(seq[(i*2)%len(seq)]+12,.7),t0+i*st,.06,-np.sin(i*1.9)*.7)
f=lambda i:SH[i]
c_=lambda k,x=0:kk(k,x)
W_=lambda k,i:wt(k)[i]
cut=c_('h1',.6);calyp(0,cut-.03,['C','F'],'s',.32,1.15,0);[add(mus,accor(ms,d),cut+z,.42) for ms,d,z in(([60,64,67],.2,.02),([60,65,69],.2,.28),([62,67,71],.42,.52))];[add(mus,kick,cut+z,.8) for z in(.02,.28,.52)]
cut=W_('h2',6);calyp(f(1),cut-.04,['F','G'],'m',.3,1,1);calyp(cut,f(2)-.05,['C','G'],'s',.32,1.15,2)
cut=W_('h3',8)-.03;add(mus,pad([38,44,50,56],cut-f(2)),f(2),.5);storm(W_('h3',5),cut-.04,38,.4);[add(mus,brass(ms,.24),cut+z,.32) for ms,z in(([50,57,62],.04),([53,60,65],.3))]
cut=W_('a1',7)-.03;calyp(f(3),cut-.04,['C','F'],'a',.34,1,3);calyp(cut,f(4)-.05,['G','C'],'a',.34,1.1,1)
storm(f(4),f(5)-.05,40,.5)
t=W_('a3',2);[add(mus,sn,f(5)+i*.05,.06+.02*i) for i in range(int((t-f(5))/.05))];cut=W_('a3',4)-.04;[add(mus,steel(m,.7),t+i*.045,.24,np.sin(i)) for i,m in enumerate((60,64,67,72,76,79,84,88,91))];calyp(cut,f(6)-.05,['C','F','G'],'s',.36,1.25,0)
add(mus,brass([42,48,54],.5),f(6),.34);cut=W_('b1',2)-.04;t=W_('b1',7);[add(mus,pizz(m,.35),cut+i*.2,.4) for i,m in enumerate((60,59,58,57,56,55))if cut+i*.2<t-.05];calyp(t,f(7)-.05,['F','G'],'m',.32,1.1,2)
for i,(q,ms) in enumerate(zip([K['b2'][0],W_('b2',2),W_('b2',5),W_('b2',8)],([60,64,67],[62,65,69],[64,67,71],[65,69,72]))):add(mus,accor(ms,.28),q,.5);add(mus,sub(ms[0]-24,.4),q,.6);add(mus,kick,q,.8);[add(mus,steel(m+12+12*(j>2),.5),q+.06+j*.07,.24,np.sin(j)) for j,m in enumerate(ms+[ms[0]+12])];add(mus,clap(),q+.28,.4)
cut=W_('b3',5)-.04;[add(mus,pizz(m,.3),f(8)+i*.17,.4) for i,m in enumerate((55,None,58,None,61,None,62)) if m];add(mus,pad([43,50,55,61],cut-f(8)),f(8),.35);calyp(cut,f(9)-.05,['C','F'],'s',.32,1.15,3)
cut=W_('c1',7)-.04;dream(f(9),cut,[48,55,62,67],(84,79,86,91,88,83),.5);[add(mus,pizz(m,.35),cut+z,.42) for m,z in((60,.05),(63,.25),(66,.45),(69,.65),(72,.85),(69,1.05),(66,1.25))];[add(mus,clar(m-12,.14),cut+z,.2,.3) for m,z in((72,.05),(75,.25),(78,.45),(81,.65))]
calyp(f(10),f(11)-.05,['F','G'],'a',.34,1.1,0)
t=W_('d1',9) if len(wt('d1'))>9 else c_('d1',.72);[add(mus,marim(m,.4),f(11)+i*.115,.32,np.sin(i*2)*.5) for i,m in enumerate((72,79,76,79,74,79,76,79,71,79,74,79,72,76,74,77,76)) if f(11)+i*.115<t-.05];[add(mus,upbass(m,.3),f(11)+i*.46,.5) for i,m in enumerate((36,33,38,31)) if f(11)+i*.46<t-.1];calyp(t,f(12)-.05,['C'],'s',.32,1.2,2)
cut=W_('d2',7)-.04;[add(mus,marim(m,.4),f(12)+i*.13,.3,np.sin(i*2)*.5) for i,m in enumerate((67,72,76,72,69,74,77,74,71,76,79,76,72,79)) if f(12)+i*.13<cut-.05];[add(mus,upbass(m,.3),f(12)+i*.26,.5) for i,m in enumerate((36,43,38,45,40,47,36)) if f(12)+i*.26<cut-.1];[add(mus,brush(.06),f(12)+i*.13,.2) for i in range(12)];dream(cut,f(13)-.05,[45,52,60,64,71],(81,84,88,91,88,84,79,84),.55,.14)
t=W_('d3',7)-.02;[add(mus,sn,f(13)+i*.06,.04+.012*i) for i in range(int((t-f(13))/.06))];add(mus,slide(300,900,t-f(13)-.05),f(13)+.05,.1);[add(mus,accor(ms,d),t+z,.46) for ms,d,z in(([60,64,67],.14,.03),([60,64,67],.12,.2),([65,69,72],.18,.35),([67,71,74],.45,.55))];[add(mus,kick,t+z,.9) for z in(.03,.35,.55)]
cut=W_('e1',7)-.04;e=.17
for t0,t1,sq in((f(14),cut-.04,((57,64,69),(53,60,69),(55,62,71),(52,59,68))),(cut,f(15)-.05,((60,64,67),(65,69,72),(67,71,74)))):
    for i in range(int((t1-t0)/e)):
        c=sq[(i//3)%len(sq)];q=t0+i*e
        if i%3==0:add(mus,sub(c[0]-24,.4),q,.6);add(mus,kick,q,.6)
        else:add(mus,accor(c,.13),q,.3)
        add(mus,steel(c[i%3]+12+(12 if (i//3)%2 else 0),.5),q,.24,np.sin(i))
cut=W_('e2',8)-.04;dream(f(15),cut,[50,57,62,69],(86,93,89,98,93,89),.5,.15);[add(mus,trump(m,.16),cut+i*.14,.3) for i,m in enumerate((67,66,65,64,63))]
add(mus,drone(f(17)-f(16)-.02,45),f(16),.8);[add(mus,pipe(m,d),f(16)+z,.4) for m,d,z in((69,.2,.08),(73,.14,.3),(76,.3,.46),(73,.14,.78),(76,.14,.94),(78,.3,1.1),(76,.2,1.42),(73,.14,1.64),(71,.14,1.8),(69,.36,1.96))];[add(mus,sn,f(16)+.08+i*.16,.3 if i%4==0 else .13) for i in range(13)];[add(mus,taiko(60),f(16)+.08+i*.64,.6) for i in range(4)]
t=W_('f1',7)-.1
for i in range(int((f(18)-f(17)-.05)/.21)):
    q=f(17)+i*.21;c=CC['Am' if (i//4)%2==0 else 'Dm']
    if i%2:add(mus,uke(c[1],.16),q,.5,-.2);add(mus,ep(c[1],.16),q,.2,.3)
    if i%4==2:add(mus,rim(),q,1.);add(mus,kick,q,.6)
    if i%4 in(0,3):add(mus,sub(c[0],.36),q,.6)
    add(mus,shaker(),q,.25)
[add(mus,steel(m,.7),f(17)+z,.28) for m,z in((81,.1),(79,.5),(76,.9),(74,1.35))]
cut=W_('f2',7)-.04;calyp(f(18),cut-.04,['C','G'],'s',.34,1.25,2);[add(mus,sub(m,.5),cut+z,.95) for m,z in((33,.02),(33,.3),(36,.45))];[add(mus,clap(),cut+z,.8) for z in(.22,.62)];[add(mus,hat,cut+i*.08,.4) for i in range(10)]
calyp(f(19),END-.5,['C','Am','F','G'],'s',.32,1.15,0);add(mus,crash,f(20),.35)
for i,m in enumerate((60,64,67,72,76,79,84,88)):add(mus,steel(m,1.2),END-.75+i*.03,.3);add(mus,accor([48,55,60,64],.6),END-.75,.12) if i==0 else None
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.55,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
for i in range(1,21):add(fx,drop(420+(i%5)*70),SH[i]+.12,.45);add(fx,drop(560+(i%4)*60),SH[i]+.25,.4)
for a_,b_,g in((0,f(1),.32),(f(2),W_('h3',8),.55),(f(3),W_('a1',7),.3),(f(4),f(6),.55),(W_('b3',5),f(11),.3),(W_('d2',7),f(15),.26),(f(15),f(17),.24),(f(19),f(20),.24)):add(fx,ocean(b_-a_),a_,g)
add(fx,water(.7),0,.7);[add(fx,quack(430+i*40,.18),z,.42,p) for i,(z,p) in enumerate(((.25,.3),(.5,-.4),(.85,.5),(1.2,-.2)))];[add(fx,gull(),z,.4,p) for z,p in((.4,-.7),(.62,-.6))];cut=c_('h1',.6);[add(fx,quack(380+(i*53)%170,.14),cut+.1+i*.1,.24,np.sin(i*2)*.8) for i in range(9)]
q=f(1);add(fx,buzz(.35,120),q+.12,.3,-.4);add(fx,boom(.25,240,90),q+.42,.8,-.4);t=W_('h2',3);[add(fx,rim(),t-.05+i*.06,.8,.4) for i in range(5)];add(fx,boom(.25,240,90),t+.3,.8,.4);cut=W_('h2',6);[add(fx,drop(500+i*60),cut+.1+i*.1,.45,-.6+i*.11) for i in range(11)]
t=W_('h3',5);add(fx,wind(W_('h3',8)-f(2)),f(2),.8);add(fx,thunder(1.6),t,1.2);cut=W_('h3',8);[add(fx,boom(.35,230+i*20,70),cut+.12+i*.07,.7) for i in range(4)]
add(fx,horn(1.0),f(3)+.1,.75);[add(fx,gull(.24,1400+i*150),f(3)+.5+i*.22,.35,.6) for i in range(2)];cut=W_('a1',7);[add(fx,tick(1800),cut+.15+i*.11,.6,-.5+i*.1) for i in range(9)];add(fx,horn(.35),cut+.55,.35)
t=W_('a2',3);add(fx,wind(f(5)-f(4)),f(4),.9);add(fx,slide(160,520,t-f(4)),f(4),.2);add(fx,boom(1.2,170,32),t,1.3);add(fx,water(1.1),t+.02,1.5);cut=W_('a2',4)-.04;[add(fx,water(.4),cut+.5+i*.05,.55,np.sin(i*2)*.8) for i in range(12)];[add(fx,boom(.3,190+i*8,60),cut+.5+i*.05,.35,np.sin(i*2)*.8) for i in range(12)]
t=W_('a3',2);[add(fx,step(140),f(5)+.12+i*.07,.8) for i in range(int((t-f(5)-.15)/.07))];add(fx,boom(.6,220,50),t,1.1);add(fx,water(.8),t+.05,.9);[add(fx,rubber(.16,700+(i*137)%700),t+.08+i*.055,.3,np.sin(i*2.3)*.8) for i in range(10)];cut=W_('a3',4);[add(fx,quack(360+(i*71)%240,.12),cut+.1+i*.09,.22,np.sin(i*2.1)*.9) for i in range(15)]
t=W_('b1',7);add(fx,flip(),t-.1,1.2);add(fx,flip(),t,1.);[add(fx,rubber(.2,760+i*160),t+.06+i*.09,.5,-.6+i*.4) for i in range(4)];[add(fx,squeak(1,700),W_('b1',2)+.15+i*.22,.25) for i in range(2)]
b2=[K['b2'][0],W_('b2',2),W_('b2',5),W_('b2',8)];add(fx,quack(420,.24),b2[0]+.12,.7);[add(fx,rim(),b2[1]+.1+i*.07,1.) for i in range(4)];add(fx,rubber(.3,480),b2[2]+.12,.6);[add(fx,bleat(150,.13),b2[3]+.12+i*.18,.7) for i in range(2)]
cut=W_('b3',5)-.04;add(fx,slide(700,1500,.5),f(8)+.3,.14);add(fx,rubber(.2,900),f(8)+.75,.45);[(add(fx,water(.5),cut+i*.62+.02,.8,.2),add(fx,drop(300),cut+i*.62+.12,.8),add(fx,rubber(.24,820),cut+i*.62+.24,.55,.2)) for i in range(3)]
[add(fx,gull(.3,1300+i*120),f(9)+.3+i*.5,.35,(-1)**i*.7) for i in range(3)];[add(fx,rubber(.14,600+(i*170)%600),f(9)+.35+i*.14,.3,np.sin(i*2)*.8) for i in range(9)];cut=W_('c1',7);[add(fx,pop(460+i*90),cut+.1+i*.12,.6) for i in range(3)];add(fx,quack(430,.2),cut+.75,.5,-.3);add(fx,bleat(150,.13),cut+1.1,.5,.4)
[add(fx,tick(1500+i*300),f(10)+.25+i*.42,1.,.6-i*.3) for i in range(3)];add(fx,bell(91,1.2),c_('c2',.42)+.1,.3);add(fx,quack(440,.2),c_('c2',.8),.45,.3)
t=W_('d1',9) if len(wt('d1'))>9 else c_('d1',.72);add(fx,rubber(.2,800),f(11)+.4,.4,-.2);add(fx,rubber(.2,600),f(11)+.7,.4,.2);[add(fx,bell(m,1),t+i*.07,.2,np.sin(i)) for i,m in enumerate((84,88,91,96))];[add(fx,quack(420+i*60,.16),t+.15+i*.2,.35,(-1)**i*.4) for i in range(3)]
[add(fx,tick(2200+(i%3)*350),f(12)+.15+i*.13,.6,np.sin(i)) for i in range(11)];cut=W_('d2',7);[add(fx,drop(400+(i*83)%400),cut+.1+i*.11,.4,np.sin(i*2)*.8) for i in range(11)]
t=W_('d3',7)-.02;add(fx,whistle(1500,480,t-f(13)-.1),f(13)+.1,.16);add(fx,splat(),t,1.2);add(fx,rubber(.28,900),t+.04,.8);add(fx,rubber(.2,1000),t+.38,.5);add(fx,crash,t,.35);[add(fx,bell(m,1.2),t+.05+i*.06,.2) for i,m in enumerate((84,88,91,96))]
add(fx,whoosh(1.3,200,2400,.5),f(14)+.1,.7,-.5);add(fx,whoosh(1.2,200,2400,.5),f(14)+.8,.7,.5);cut=W_('e1',7);add(fx,boom(.4,220,60),cut+.12,.7);add(fx,whoosh(.9,300,3500,.5),cut+.2,.6);[add(fx,quack(400+i*50,.14),cut+.3+i*.24,.3,np.sin(i*2)*.7) for i in range(4)]
add(fx,wind(f(16)-f(15)),f(15),.7);[add(fx,ice(),f(15)+z,.6,p) for z,p in((.15,.4),(.6,-.3),(1.0,.5))];cut=W_('e2',8)-.04;[add(fx,rim(),cut+.04+i*.045,.8,(-1)**i*.5) for i in range(14)];add(fx,ice(),cut+.3,.6)
[add(fx,bleat(150+i*8,.13),f(16)+.5+i*.2,.5,.3) for i in range(6)]
t=W_('f1',7)-.1;add(fx,buzz(.0001,200),f(17),0) if 0 else None;add(fx,slide(900,1700,.5),t-.35,.14);[add(fx,drop(900-i*70),f(17)+.6+i*.2,.35) for i in range(4)];add(fx,pop(700),t+.05,.8);[add(fx,bell(m,1),t+i*.08,.18) for i,m in enumerate((91,88,84))]
[add(fx,rubber(.18,620+i*90),f(18)+.2+i*.23,.45,(-1)**i*.5) for i in range(5)];cut=W_('f2',7);add(fx,crash,cut,.35);add(fx,boom(.6,200,45),cut,.9)
g1=wt('g1');[add(fx,x,g1[i]+.03,.6,p) for i,x,p in((0,quack(430,.18),-.1),(1,squeak(2,900),.6),(3,rubber(.24,560),-.6),(5,bleat(150,.15),.3))];[add(fx,pop(480+i*90),g1[i_]+.02,.7) for i,i_ in enumerate((0,1,3,5))];add(fx,quack(430,.2),K['g1'][1]-.2,.4)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,quack(430,.2),K['z2'][1]+.12,.5,.4);add(fx,rubber(.24,900),K['z2'][1]+.36,.5,.4)
# ---- voices
def load(f,hp):
    v=np.load(f).astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=bp(v,hp,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max()+1e-9;return np.tanh(v*2.4)/np.tanh(2.4)
v=load('voice.npy',90);kd=load('kid.npy',220);kd=bp(kd,350,4200)*1.15
en=np.maximum(np.abs(v),np.abs(kd));k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');q=np.clip(en/.08,0,1);a=int(.16*SR);q=np.clip(np.convolve(q,np.ones(a)/a,'same')*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus=np.tanh(mus*1.15);mus/=np.abs(mus).max();fx=np.tanh(fx*.95);fx/=np.abs(fx).max()
out=mus*(.47*(1-.58*q))[:,None]+fx*(.54*(1-.46*q))[:,None]+v[:,None]*.84+kd[:,None]*.80
f=int(.3*SR);out[-f:]*=np.linspace(1,0,f)[:,None];out=np.tanh(out*1.05);out/=np.abs(out).max()/.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);m=q>.9;print('voice',rms((v*.84+kd*.8)[m]),'bed',rms((mus*.229+fx*.36)[m]))
