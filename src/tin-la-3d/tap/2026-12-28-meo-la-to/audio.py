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
B=.35
# ---- nhạc riêng của tập: đàn tranh, sáo trúc, mõ gỗ, trống lớn, thang năm nốt
from scipy.signal import lfilter
def zheng(m,d=.9,br=.5):
    f=mid(m);n=int(d*SR);P=int(SR/f);x=np.zeros(n);x[:P]=bp(rg.uniform(-1,1,P+400),None,2500+5000*br)[200:200+P];a=np.zeros(P+2);a[0]=1;a[P]=-.5*.994;a[P+1]=-.5*.994
    y=lfilter([1],a,x);e=np.arange(n)/SR;return y/(np.abs(y).max()+1e-9)*np.exp(-e*2.6)*np.minimum(1,(d-e)*40)*.8
ZC={}
def zh(m,d=.9,br=.5):
    k=(m,d,br)
    if k not in ZC:ZC[k]=zheng(m,d,br)
    return ZC[k]
def flute(m,d,v=.012):
    t=T(d);f=mid(m)*(1+v*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*3))*(1-.04*np.exp(-t*45));p=2*np.pi*np.cumsum(f)/SR
    x=np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p)+.10*bp(rg.standard_normal(len(t)),1500,6000);return x*np.minimum(1,t*30)*np.minimum(1,(d-t)*18)*.55
def erhu(m,d):
    t=T(d);f=mid(m)*(1+.014*np.sin(2*np.pi*6*t)*np.minimum(1,t*4))*(1-.06*np.exp(-t*20));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**.9 for k in range(1,12));return bp(x,400,3600)*np.minimum(1,t*16)*np.minimum(1,(d-t)*14)*.45
def taiko(f=62,d=.6):t=T(d);return np.sin(2*np.pi*(f*t+f*1.3*(1-np.exp(-20*t))/20))*np.exp(-t*7)+.35*bp(rg.standard_normal(len(t)),120,900)*np.exp(-t*30)
def mok(f=700):t=T(.12);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*30))*np.exp(-t*38)
def gong(d=2.4,f=92):t=T(d);return sum(np.sin(2*np.pi*f*r*(1+.01*np.exp(-t*3))*t+i)*np.exp(-t*(1.1+i*.35))/(1+i*.3) for i,r in enumerate((1,1.48,2.09,2.56,3.4,4.2,5.7)))*np.minimum(1,t*40)*.4
def upbass(m,d=.34):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t*300)*np.minimum(1,(d-t)*40)
def trump(m,d):
    t=T(d);f=mid(m)*(1-.03*np.exp(-t*40));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**.7*np.minimum(1,t*(60/k)) for k in range(1,14));return bp(x,300,4200)*np.minimum(1,t*60)*np.minimum(1,(d-t)*22)*np.exp(-t*2)*.5
def brush(d=.1):t=T(d);return bp(rg.standard_normal(len(t)),2500,10000)*np.minimum(1,t*60)*np.exp(-t*30)
def step(f=300):t=T(.07);return bp(rg.standard_normal(len(t)),f,f*7)*np.exp(-t*55)
def wind(d):t=T(d);return bp(rg.standard_normal(len(t)),300,1600)*(.6+.4*np.sin(2*np.pi*.9*t))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def shutter():
    n=int(.22*SR);o=np.zeros(n)
    for q,g,lo,hi in((0,1,1800,9000),(.045,.7,900,5000),(.11,.9,1400,8000)):
        k=int(q*SR);e=np.arange(n-k)/SR;o[k:]+=bp(rg.standard_normal(n-k),lo,hi)*np.exp(-e*95)*g
    return o*1.6
def charge(d=.5):t=T(d);return np.sin(2*np.pi*np.cumsum(1800+5200*(t/d)**1.6)/SR)*np.exp(-t*3)*np.minimum(1,t*40)*.35
def bleat(f=330,d=.45):t=T(d);p=2*np.pi*np.cumsum(f*(1+.14*np.sin(np.pi*t/d))*(1+.05*np.sin(2*np.pi*24*t)))/SR;return bp(sum(np.sin(p*k)/k**.8 for k in range(1,14)),400,2600)*np.minimum(1,t*25)*np.minimum(1,(d-t)*12)*.5
def flip():n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),1500,8000)*np.minimum(1,e*60)*np.exp(-e*30)
def buzz(d,f=210):t=T(d);return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*3.1*t)))/SR)),300,3000)*(.5+.5*np.sin(2*np.pi*2.3*t))*np.minimum(1,t*10)*np.minimum(1,(d-t)*8)
def splat():n=int(.25*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),150,1400)*np.exp(-e*22)+.7*np.sin(2*np.pi*(180*e-260*e*e))*np.exp(-e*14)
def slurp(d=.7):t=T(d);return bp(rg.standard_normal(len(t)),700,3200)*(.5+.5*np.sign(np.sin(2*np.pi*(18+26*t/d)*t)))*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)
def tick(f=2400):t=T(.03);return np.sin(2*np.pi*f*t)*np.exp(-t*160)

def clar(m,d):
    t=T(d);f=mid(m)*(1+.008*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*3))*(1-.03*np.exp(-t*50));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**1.15 for k in(1,3,5,7,9))+.18*np.sin(2*p);return bp(x,200,3600)*np.minimum(1,t*50)*np.minimum(1,(d-t)*25)*.5
def ep(ms,d=.4):t=T(d);return sum((np.sin(2*np.pi*mid(m)*t+.9*np.exp(-t*9)*np.sin(2*np.pi*mid(m)*t))+.2*np.sin(2*np.pi*mid(m)*4*t)*np.exp(-t*20)) for m in ms)/len(ms)*np.exp(-t*5)*np.minimum(1,t*400)*np.minimum(1,(d-t)*40)
def ride(d=.35):t=T(d);return (bp(rg.standard_normal(len(t)),6000,None)*.5+sum(np.sin(2*np.pi*f*t) for f in(3170,4630,5980,7420))*.08)*np.exp(-t*12)
def rim():t=T(.05);return (np.sin(2*np.pi*1700*t)+.6*np.sin(2*np.pi*2600*t))*np.exp(-t*110)
def meow(d=.7,f0=520,rough=0,br=.05):
    t=T(d);u=t/d;I=lambda a:np.interp(u,[0,.12,.42,.78,1],a)
    f=f0*I([.78,1.04,1.24,1.02,.7])*(1+.016*np.sin(2*np.pi*6.3*t)*np.minimum(1,t*4))
    if rough:f=f*(1+.012*rough*bp(rg.standard_normal(len(t)),None,60)*8)
    p=2*np.pi*np.cumsum(f)/SR;F=[(I([280,430,980,720,400]),150,1.),(I([1500,2300,1650,1120,820]),230,.75),(I([2700,3000,2900,2600,2400]),320,.38),(I([4200,4300,4200,4000,3900]),420,.16)]
    x=np.zeros(len(t))
    for k in range(1,int(9000/f0)+1):
        fk=f*k;x+=np.sin(p*k)*sum(g*np.exp(-((fk-c)/w)**2) for c,w,g in F)+np.sin(p*k)*.05/k
    x+=br*bp(rg.standard_normal(len(t)),900,6000)
    if rough:x=np.tanh(x*(1+.45*rough*np.sin(2*np.pi*74*t))*2.2)
    return x/np.abs(x).max()*I([0,.62,1,.72,0])*np.minimum(1,t*70)
def purr(d):t=T(d);return bp(rg.standard_normal(len(t)),60,420)*np.maximum(0,np.sin(2*np.pi*24*t))**2*(.6+.4*np.sin(2*np.pi*.8*t))*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)*3
def vac(d):t=T(d);return (bp(rg.standard_normal(len(t)),500,5200)*.5+bp(saw(118,t,18),100,2400)*.25+np.sin(2*np.pi*np.cumsum(620+90*np.minimum(1,t*3))/SR)*.12)*np.minimum(1,t*6)*np.minimum(1,(d-t)*6)
def cricket(n=3):
    o=np.zeros(int(.09*n*SR)+400)
    for i in range(n):t=T(.045);k=int(i*.075*SR);o[k:k+len(t)]+=np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.045)*(.6+.4*np.sin(2*np.pi*90*t))
    return o
def crowd(d):t=T(d);return sum(bp(rg.standard_normal(len(t)),lo,hi)*(.6+.4*np.sin(2*np.pi*r*t+i)) for i,(lo,hi,r) in enumerate(((220,700,3.1),(500,1300,4.3),(900,2400,5.7))))*np.minimum(1,t*5)*np.minimum(1,(d-t)*5)
def dbell():return np.concatenate([bell(88,.5)[:int(.34*SR)],bell(84,1.2)])
def snap():t=T(.05);return bp(rg.standard_normal(len(t)),1400,5200)*np.exp(-t*90)
def whistle(a,b,d):t=T(d);f=a*(b/a)**(t/d)*(1+.02*np.sin(2*np.pi*7*t));return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*20)*np.minimum(1,(d-t)*20)
# ---- nhạc riêng của tập: swing mèo rón rén, bass đi bộ, chổi, kèn trumpet bịt, clarinet, đàn điện
JZ={'Cm':(36,[60,63,67,70]),'Fm':(41,[60,63,65,68]),'G7':(43,[59,62,65,67]),'Ab':(44,[60,63,66,68]),'Eb':(39,[58,63,67,70]),'Bb':(34,[58,62,65,68]),'C':(36,[60,64,67,69]),'F':(41,[60,65,69,72]),'A7':(33,[61,64,67,69]),'D7':(38,[60,62,66,69])}
WK={0:0,1:4,2:7,3:9}
SW=[[72,None,75,72,None,70,72,None,67,None,70,72,None,None,None,None],[79,None,None,78,None,77,75,None,72,None,75,None,74,72,None,None],[76,79,None,81,None,79,76,None,74,76,None,72,None,None,69,72],[84,None,81,None,79,81,None,76,79,None,76,74,None,72,None,None]]
B=.36
def swing(t0,t1,ch,lead='t',g=.24,dr=1,rf=0,up=0,b=None):
    b=b or B;n=int((t1-t0)/b+.02)
    for i in range(n):
        q=t0+i*b;r,c=JZ[ch[(i//4)%len(ch)]];mn=(c[1]-c[0])==3 or ch[(i//4)%len(ch)] in('Cm','Fm')
        add(mus,upbass(r+up+[0,3 if mn else 4,7,10 if mn else 9][i%4],b*1.0),q,.62)
        if i%2==0:add(mus,kick,q,.38*dr)
        else:add(mus,sn,q,.22*dr);add(mus,snap(),q,.5*dr,-.3)
        add(mus,ride(),q,.2*dr,.35)
        if i%2:add(mus,ride(.2),q+b*.66,.15*dr,.35)
        if i%4 in(1,2) and q+b*.66<t1:add(mus,ep([m+up for m in c],.34),q+b*.66,.3,-.3)
        for j in(0,1):
            m=SW[rf][(i*2+j)%16]
            if m:
                z=q+(b*.66 if j else 0);d=b*(.34 if j else .62);x=trump(m+up,d*1.25) if lead=='t' else clar(m+up,d*1.2) if lead=='c' else bell(m+up,.8) if lead=='v' else pizz(m+up,.35)
                if z<t1:add(mus,x,z,g*(1.4 if lead=='p' else 1),.2)
def tiptoe(t0,t1,root=48,g=.42):
    st=.18;n=int((t1-t0)/st);P=[0,None,3,None,6,None,7,None,6,None,3,None,-1,None,None,None]
    for i in range(n):
        q=P[i%16];z=t0+i*st
        if q is not None:add(mus,pizz(root+q,.32),z,g);add(mus,clar(root+q+12,.1),z,.14,.3)
        if i%4==2:add(mus,snap(),z,.6,-.3)
        if i%2==0:add(mus,brush(.06),z,.12,.3)
def rock(t0,t1,root=40,g=.3):
    e=.17;n=int((t1-t0)/e)
    for i in range(n):
        q=t0+i*e
        if i%4==0:add(mus,kick,q,.85)
        if i%4==2:add(mus,sn,q,.5)
        add(mus,hat,q,.24,.3);p=root+[0,0,3,0,5,0,3,6][i%8];add(mus,np.tanh(saw(mid(p),T(.16),9)*2)*np.exp(-T(.16)*8),q,g*.7);add(mus,np.tanh(saw(mid(p+12),T(.16),7)*2)*np.exp(-T(.16)*10),q,g*.35,.3)
f=lambda i:SH[i]
c_=lambda k,x=0:kk(k,x)
add(mus,brass([48,55,60,63,67],.5),0,.3);swing(.36,c_('h1',.55)-.04,['Cm'],'t',.2,1.1,0);rock(c_('h1',.55),f(1)-.05,40,.34)
[add(mus,brass(ms,d),f(1)+q,.3) for ms,d,q in(([48,55,60,64],.22,.05),([53,60,65,69],.22,.3),([55,62,67,71],.34,.55))];swing(c_('h2',.42),f(2)-.05,['C','F'],'t',.24,1.2,2)
tiptoe(f(2),c_('h3',.42)-.02,48);[add(mus,bell(m,1),c_('h3',.42)+i*.09,.2,np.sin(i)*.5) for i,m in enumerate((79,84,88,91))];add(mus,pad([48,55,64,67],1.2),c_('h3',.42),.3)
[add(mus,trump(m,.12),c_('h3',.66)+i*.175,.5,-.4) for i,m in enumerate((67,67,72,67,72,76,72,76))]
swing(f(3),c_('a1',.64)-.05,['C','F'],'v',.26,1,3);q=c_('a1',.64);[add(mus,brass(ms,d),q+z,.26) for ms,d,z in(([55,59,62],.16,.04),([55,60,64],.16,.24),([57,60,65],.3,.44),([55,60,64,67],.5,.8))];[add(mus,sn,q+i*.1,.2) for i in range(9)]
swing(f(4),c_('a2',.62)-.08,['Fm','Cm'],'c',.24,.7,1);rock(c_('a2',.62),f(5)-.04,41,.34)
tiptoe(f(5),c_('a3',.34)-.02,51,.38);swing(c_('a3',.34),f(6)-.05,['Fm','Ab','G7'],'t',.24,1.2,0)
swing(f(6),f(7)-.05,['Eb','Ab'],'c',.24,1,1)
n1=c_('b2',.64);[add(mus,sn,f(7)+i*.06,.05+.17*i/max(1,(n1-f(7))/.06)) for i in range(int((n1-f(7))/.06))];add(mus,pad([48,54,60,66],n1-f(7)+.3),f(7),.5);[add(mus,upbass(36+i,.3),f(7)+i*.36,.6) for i in range(4)]
for k,fr in((.64,48),(.79,51),(.9,54)):add(mus,brass([fr,fr+7,fr+12],.2),c_('b2',k),.36);add(mus,kick,c_('b2',k),1)
[add(mus,trump(m,d),f(9)+z,.34) for m,d,z in((60,.2,.06),(59,.2,.32),(58,.2,.58),(57,.75,.84))];[add(mus,upbass(m,.35),f(9)+z,.6) for m,z in((36,.06),(35,.32),(34,.58),(33,.84))]
tiptoe(f(10),c_('c1',.62)-.03,48,.4);q=c_('c1',.62);D=f(11)-q;[add(mus,sn,q+i*.055,.03+.28*(i*.055/D)**2) for i in range(int(D/.055)-1)];[add(mus,bell(72+i,.4),q+i*D/13,.07+.012*i) for i in range(13)]
q=K['c2'][0]-.12;[add(mus,brass(ms,d),q+z,.3) for ms,d,z in(([48,55,60,64],.2,.05),([48,55,60,64],.12,.3),([50,57,62,66],.2,.5),([55,62,67,71],.7,.75))];[add(mus,sn,q+i*.1,.16) for i in range(7)];add(mus,crash,q+.75,.4)
swing(f(12),f(13)-.05,['F','C'],'v',.24,1.1,2)
add(mus,brass([42,48,54],.5),f(13),.34);swing(c_('d1',.24),f(14)-.05,['Cm','Ab','G7'],'c',.25,.8,1)
tiptoe(f(14),c_('d2',.56)-.1,45,.34);q=c_('d2',.56);[add(mus,sn,f(14)+.6+i*.06,.04+.02*i) for i in range(int((q-f(14)-.6)/.06))];rock(q,f(15)-.05,43,.36);[add(mus,trump(m,.18),q+.1+i*.17,.3,.2) for i,m in enumerate((79,78,77,76,75,74,73))]
swing(f(15),c_('e1',.52)-.05,['C','A7','D7'],'p',.24,.8,2);q=c_('e1',.52);add(mus,pad([45,52,57,60,64],f(16)-q+.2),q,.55);[add(mus,bell(m,1.6),q+.1+i*.2,.15,np.sin(i*2)*.6) for i,m in enumerate((81,84,88,83,81,76))]
swing(f(16),f(17)-.05,['C','F'],'v',.26,1,3);swing(f(17),f(18)-.05,['C','A7','F','G7'],'c',.24,1,2,2)
swing(f(18),c_('f1',.66)-.05,['F','G7','C'],'t',.22,1.1,3);q=c_('f1',.66);[add(mus,brass(ms,d),q+z,.3) for ms,d,z in(([48,55,60,64],.2,.04),([53,60,65,69],.2,.3),([55,62,67,71],.45,.56))];add(mus,crash,q,.3)
swing(f(19),END-.5,['C','A7','F','G7'],'t',.24,1.15,2);add(mus,crash,f(20),.4)
for i,m in enumerate((48,55,60,64,67,69,72,84)):add(mus,ep([m+0],1.2),END-.75+i*.03,.3);add(mus,bell(m+12,1.2),END-.75+i*.03,.08)
# khoảng lặng trước tiếng la to nhất
def duck(b,a,z,g):b[int(a*SR):int(z*SR)]*=g
duck(mus,f(11)-.1,K['c2'][0]-.14,.0)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.6,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.45)
for i in range(1,21):
    if i not in(8,11):add(fx,pop(380+(i%5)*60),SH[i]+.12,.4);add(fx,pop(520+(i%4)*50),SH[i]+.26,.4)
add(fx,meow(1.05,500,.5),.02,.62,.2);add(fx,boom(.6,140,45),0,.7);add(fx,wind(1.3),.05,.4);q=c_('h1',.55);add(fx,vac(f(1)-q+.05),q,.42,.4);add(fx,meow(.8,520,.5),q+.1,.42,-.4)
add(fx,crash,f(1)+.05,.3);add(fx,meow(.35,720),f(1)+.45,.35,.3);[add(fx,flip(),c_('h2',.42)+.08+i*.12,1,np.sin(i)) for i in range(4)]
[add(fx,boing(.25,150+i*30),f(2)+.12+i*.26,.35,.6-i*.3) for i in range(3)];q=c_('h3',.42);add(fx,pop(400),q,1);add(fx,splat(),q,.3);add(fx,meow(.32,760),q+.25,.4,.3);[add(fx,trump(m,.12),c_('h3',.66)+i*.175,.5,-.5) for i,m in enumerate((67,67,72,67,72))]
q=f(3);add(fx,boom(.4,200,70),q+.2,.7);[add(fx,pop(600+i*70),q+.4+i*.16,.4,np.sin(i*2)*.7) for i in range(6)];q=c_('a1',.64);add(fx,bp(rg.standard_normal(int(1.0*SR)),2500,9000)*.18,q,.6);add(fx,brass([65,69],.16),q+.35,.25,.5);add(fx,brass([65,69],.24),q+.56,.25,.4)
[add(fx,step(200),f(4)+.08+i*.13,.9,.2+i*.08) for i in range(5)];add(fx,boom(.25,260,90),f(4)+.72,.8,.5);add(fx,rim(),f(4)+.72,1.,.5);add(fx,squeak(1,900),f(4)+1.0,.3);q=c_('a2',.62);add(fx,meow(.95,520,.7),q,.75);[add(fx,rim(),q+.1+i*.07,.7,np.sin(i*3)*.8) for i in range(9)]
[add(fx,pop(500+i*60),f(5)+.2+i*.09,.5) for i in range(2)];q=c_('a3',.34);[add(fx,meow(.5,540+i*50,.4),q+.15+i*.58,.38,.1) for i in range(3)]
add(fx,dbell(),f(6)+.0,.5,.3);add(fx,squeak(1,500),f(6)+.12,.3);[add(fx,step(190),f(6)+.5+i*.16,.8,.3-i*.05) for i in range(8)]
add(fx,rim(),f(7)+.12,1.2);add(fx,charge(.4),f(7)+.15,.3);[add(fx,tick(2300),f(7)+.4+i*.12,.6,.5) for i in range(8)]
for k in(.64,.79,.9):add(fx,boom(.35,220,70),c_('b2',k),.8)
q=f(8);add(fx,wind(f(9)-q-.1),q+.1,.5);[add(fx,cricket(3),z,.42,p) for z,p in((q+.1,-.5),(q+.95,.5),(c_('b3',.5)+.25,-.4),(c_('b3',.5)+.85,.5))];[add(fx,step(700),q+.15+i*.2,.35,-.8+i*.3) for i in range(6)];[add(fx,pop(300+i*40),c_('b3',.5)+.14+i*.16,.5) for i in range(3)]
q=c_('b4',.5);add(fx,buzz(.55,150),q,.6);add(fx,boom(.5,170,50),q,.8);[add(fx,slurp(.16),f(9)+.15+i*.35,.25,.3) for i in range(3)]
[add(fx,squeak(1,1300+i*200),f(10)+.35+i*.5,.22,.4) for i in range(3)];q=c_('c1',.62);D=f(11)-q;t=T(D);add(fx,bp(rg.standard_normal(len(t)),700,5000)*(t/D)**1.5*np.minimum(1,(D-t)*40),q,.9);add(fx,slide(180,900,D-.05),q,.22)
q=f(11);BIG=meow(1.42,470,1.,.12);add(fx,BIG,q+.03,1.75);add(fx,meow(1.42,472,.8),q+.045,.5,-.7);add(fx,meow(1.42,468,.8),q+.05,.5,.7);add(fx,boom(1.3,150,32),q+.02,1.2);add(fx,crash,q+.02,.5);[add(fx,rim(),q+.12+i*.06,.6,np.sin(i*3)*.8) for i in range(18)]
for i,g in enumerate((.28,.13)):add(fx,BIG,q+.35+i*.3,g,(-1)**i*.7)
q=K['c2'][0]-.12;add(fx,slide(300,1300,.6),q+.05,.2);[add(fx,tick(1500+i*130),q+.06+i*.05,.7) for i in range(13)];add(fx,bell(96,1.3),q+.75,.3);add(fx,meow(.35,760),q+1.1,.3,.5)
add(fx,crowd(f(13)-f(12)),f(12),.6);[add(fx,bell(96+(i%3)*2,.25),f(12)+.1+i*.24,.12,np.sin(i*2)) for i in range(8)];add(fx,meow(.9,510,.5),c_('c3',.45)+.05,.5)
add(fx,meow(.25,620),c_('d1',.24)+.9,.3,.4);q=c_('d1',.24)+.5;add(fx,slide(400,1100,.7),q,.14)
q=c_('d2',.56);[add(fx,step(120),f(14)+.4+i*.09,.8,np.sin(i)*.5) for i in range(int((q-f(14)-.4)/.09))];add(fx,boom(1.2,170,32),q,1.2);add(fx,meow(1.1,500,.9),q+.02,.75);add(fx,whistle(700,2200,1.0),q+.1,.2);add(fx,crash,q,.4);[add(fx,squeak(2,2600+i*200),q+.15+i*.25,.25,np.sin(i*2)*.8) for i in range(4)]
[add(fx,tick(2000),f(15)+.2+i*.17,.4,.4) for i in range(7)];add(fx,pop(300),f(15)+.55,.7);q=c_('e1',.52);[add(fx,cricket(3),q+.15+i*.5,.3,(-1)**i*.6) for i in range(3)];[add(fx,pop(320+i*50),q+.2+i*.18,.5) for i in range(3)]
q=c_('e2',.6);add(fx,pop(700),q,.9);add(fx,slide(500,1500,.3),q,.2);[add(fx,bell(m,1),q+i*.07,.18,np.sin(i)) for i,m in enumerate((84,88,91,96,100))];add(fx,meow(.6,600),q+.15,.42,.3)
add(fx,meow(.42,660),f(17)+.35,.32,-.3);q=c_('e3',.42);add(fx,meow(.35,760),q+.12,.3,-.7);add(fx,meow(.4,430),q+.45,.32,.7);add(fx,meow(.5,560),q+.8,.32)
[add(fx,pop(500+(i*97)%500),f(18)+.15+i*.12,.35,np.sin(i*2)*.6) for i in range(14)];q=c_('f1',.66);add(fx,meow(.5,620),q+.45,.35)
[add(fx,pop(460+i*110),f(19)+.3+i*.14,.7,(i-1.5)*.4) for i in range(4)];[add(fx,meow(d,p),f(19)+z,.26,x) for d,p,z,x in((.3,760,.9,-.7),(.35,430,1.5,0),(.3,640,2.1,.7),(.6,540,2.6,.3))]
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,meow(.55,600),K['z2'][1]+.12,.5,.4)
# ---- voices
def load(f,hp):
    v=np.load(f).astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=bp(v,hp,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max()+1e-9;return np.tanh(v*2.4)/np.tanh(2.4)
v=load('voice.npy',90);kd=load('kid.npy',220);kd=bp(kd,350,4200)*1.15
en=np.maximum(np.abs(v),np.abs(kd));k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');q=np.clip(en/.08,0,1);a=int(.16*SR);q=np.clip(np.convolve(q,np.ones(a)/a,'same')*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus=np.tanh(mus*1.15);mus/=np.abs(mus).max();fx=np.tanh(fx*.95);fx/=np.abs(fx).max()
out=mus*(.5*(1-.56*q))[:,None]+fx*(.62*(1-.42*q))[:,None]+v[:,None]*.84+kd[:,None]*.80
f=int(.3*SR);out[-f:]*=np.linspace(1,0,f)[:,None];out=np.tanh(out*1.05);out/=np.abs(out).max()/.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);m=q>.9;print('voice',rms((v*.84+kd*.8)[m]),'bed',rms((mus*.229+fx*.36)[m]))
