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
W_=lambda k,i:wt(k)[i]
def ranat(m,d=.4):
    t=T(d);q=mid(m);return (np.sin(2*np.pi*q*t)*np.exp(-t*12)+.5*np.sin(2*np.pi*q*2.76*t)*np.exp(-t*30)+.3*np.sin(2*np.pi*q*5.4*t)*np.exp(-t*60)+.25*bp(rg.standard_normal(len(t)),1200,5000)*np.exp(-t*160))*np.minimum(1,t*1200)
def khim(m,d=.6):
    k=(m,d,'k')
    if k not in PC:PC[k]=pluck(m,d,.95)+.6*pluck(m+.08,d,.95)
    return PC[k]
def khaen(ms,d):t=T(d);x=sum(np.tanh(1.5*np.sin(2*np.pi*mid(m)*q*t))+.4*np.sin(4*np.pi*mid(m)*q*t) for m in ms for q in(.997,1.003));return bp(x,300,4800)*np.minimum(1,t*35)*np.minimum(1,(d-t)*22)*.3
def ching(op=1):t=T(.5 if op else .12);return sum(np.sin(2*np.pi*q*t)*g for q,g in((3520,1),(5230,.6),(7040,.35)))*np.exp(-t*(7 if op else 34))*np.minimum(1,t*2000)*.5
def gong(d=2.2):t=T(d);return sum(np.sin(2*np.pi*q*t*(1+.004*np.exp(-t*3)))*g*np.exp(-t*r) for q,g,r in((98,1,1.6),(147,.6,2.2),(233,.5,3),(370,.3,5),(520,.2,7)))*np.minimum(1,t*200)
def wahwah(t0,b=mus,g=.36,ms=(62,61,60,58)):
    for i,m in enumerate(ms):add(b,trump(m,.17 if i<len(ms)-1 else .42),t0+i*.18,g);add(b,upbass(m-24,.2),t0+i*.18,.5)
