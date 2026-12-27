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
PR={'C':(36,[60,62,64,67,69,72]),'A':(33,[57,60,62,64,67,69]),'G':(31,[59,62,64,67,69,74]),'F':(41,[60,62,65,67,69,72]),'D':(38,[57,62,64,67,69,74]),'E':(40,[59,62,64,67,71,74])}
RF=[[76,None,79,76,81,None,79,None,76,74,72,None,74,76,None,None],[81,None,84,81,79,None,76,79,81,None,79,76,74,None,72,None],[72,74,76,None,79,None,81,79,84,None,81,None,79,76,74,None],[79,79,None,76,79,81,None,84,81,None,79,76,79,None,None,None]]
def guo(t0,t1,ch,lead='f',g=.2,dr=1,rf=0,up=0,b=None):
    b=b or B;e=b/2;n=int((t1-t0)/e+.01)
    for i in range(n):
        q=t0+i*e;c=ch[(i//8)%len(ch)];r,v=PR[c]
        if i%4==0:add(mus,taiko(66 if i%8==0 else 82),q,.55*dr)
        if i%8==6:add(mus,taiko(96,.3),q,.34*dr)
        if i%4==2:add(mus,sn,q,.26*dr);add(mus,mok(620),q,.26*dr,-.3)
        if i%2:add(mus,mok(880 if i%4==1 else 1040),q,.17*dr,.35)
        add(mus,brush(.06),q,.13*dr,.25)
        if i%4 in(0,3):add(mus,upbass(r+12+up,e*1.7),q,.5)
        add(mus,zh(v[[0,2,4,5,3,4,2,1][i%8]]+up,.7),q,.17,-.35)
        m=RF[rf][i%16]
        if m:
            d=e*(1.9 if RF[rf][(i+1)%16] is None else .95);x=flute(m+up,d) if lead=='f' else erhu(m+up-12,d) if lead=='e' else zh(m+up,.8,.9);add(mus,x,q,g*(1 if lead!='z' else 1.5),.2)
def sneak(t0,t1,root=45,g=.42):
    st=B/2;n=int((t1-t0)/st);P=[0,None,3,None,5,None,7,5,3,None,0,None,-2,None,0,None]
    for i in range(n):
        q=P[i%16];z=t0+i*st
        if q is not None:add(mus,pizz(root+q,.35),z,g);add(mus,zh(root+q+12,.4,.3),z,.2,.3)
        if i%2:add(mus,mok(760),z,.16,-.3)
        if i%4==0:add(mus,taiko(62,.35),z,.34)
def magic(t0,t1,ms,seq,g=.38,st=.15):
    add(mus,pad(ms,t1-t0+.3),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,zh(seq[i%len(seq)],.9,.8),t0+i*st,.2,np.sin(i*1.9)*.7);add(mus,bell(seq[(i*2)%len(seq)]+12,.7),t0+i*st,.05,-np.sin(i*1.9)*.7)
def chase(t0,t1,root=45):
    e=.105;n=int((t1-t0)/e);P=[0,0,3,0,5,0,3,0,7,0,5,0,3,5,3,0]
    for i in range(n):
        q=t0+i*e
        if i%4==0:add(mus,taiko(70),q,.6)
        elif i%2==0:add(mus,taiko(110,.25),q,.34)
        add(mus,mok(900+(i%4)*90),q,.18,.3);add(mus,zh(root+12+P[i%16],.35,.9),q,.3,-.25)
        if i%8==0:add(mus,brass([root,root+7],e*3),q,.16)
        if i%16 in(0,6,12):add(mus,erhu(root+24+P[i%16],e*4),q,.22,.2)
f=lambda i:SH[i]
c_=lambda k,x:kk(k,x)
add(mus,gong(),0,.4);guo(0,c_('h1',.56)-.04,['C','A'],'f',.26,1.1,0);guo(c_('h1',.56),f(1)-.04,['F','G'],'z',.22,1.1,1)
guo(f(1),c_('h2',.44)-.04,['C'],'f',.24,1.1,2);magic(c_('h2',.44),f(2)-.04,[43,50,59,62,67],(74,79,83,86,83,79),.4)
sneak(f(2),c_('h3',.72)-.04,48);add(mus,pad([45,52,57,64],f(3)-c_('h3',.72)),c_('h3',.72),.4);[add(mus,zh(m,.8),c_('h3',.72)+i*.11,.24,np.sin(i)) for i,m in enumerate((69,72,74,76,79,81,84))]
guo(f(3),c_('a1',.52)-.04,['A','F'],'z',.2,1.2,3);guo(c_('a1',.52),f(4)-.04,['F','G'],'e',.2,.9,1)
sneak(f(4),c_('a2',.52)-.02,45);add(mus,brass([57,64,69],.3),c_('a2',.52)+.12,.26);guo(c_('a2',.52)+.2,f(5)-.04,['C'],'f',.22,1,0)
add(mus,pad([41,48,57,60,65],c_('a3',.4)-f(5)),f(5),.4);[add(mus,zh(m,.9),f(5)+.05+i*.13,.28,np.sin(i*2)*.6) for i,m in enumerate((65,69,72,77,81,84,89,93))]
magic(c_('a3',.4),f(6)-.05,[45,52,60,64,69],(81,84,88,91,88,84),.5,.13);add(mus,flute(76,.5),c_('a3',.4)+.4,.24);add(mus,flute(81,.9),c_('a3',.4)+.95,.26)
[add(mus,trump(m,d),f(6)+q,.32) for m,d,q in((60,.22,.1),(59,.22,.38),(58,.22,.66),(57,.6,.94))];[add(mus,upbass(m,.4),f(6)+q,.5) for m,q in((36,.1),(35,.38),(34,.66),(33,.94))]
guo(f(7),c_('b2',.44)-.04,['C'],'f',.26,1.2,2);[add(mus,bell(m+12,.9),c_('b2',.44)+i*.14,.22,np.sin(i)*.4) for i,m in enumerate((72,76,79,76,74,79,83,79,76,72))];add(mus,pad([48,55,64,67],f(8)-c_('b2',.44)),c_('b2',.44),.32)
guo(f(8),c_('b3',.56)-.04,['F','G','A'],'e',.2,1.2,3);magic(c_('b3',.56),f(9)-.05,[48,55,64,67,72],(84,88,91,96,91,88),.42,.12);guo(c_('b3',.56)+.5,f(9)-.05,['C','G'],'f',.18,.8,0)
sneak(f(9),c_('c1',.72)-.02,43);add(mus,brass([39,45,51],.7),c_('c1',.72),.4);add(mus,gong(1.2,120),c_('c1',.72),.3)
chase(f(10),f(11)-.05,45)
[add(mus,bell(m,1.1),f(11)+i*.12,.2,np.sin(i*2)*.6) for i,m in enumerate((84,88,91,88,96,91,88,84,86,91,95))];guo(f(11),c_('c3',.5)-.04,['C'],'f',.22,.7,1);sneak(c_('c3',.5),c_('c3',.74),40,.34);[add(mus,bell(m,1.3),c_('c3',.74)+.1+i*.16,.16) for i,m in enumerate((88,84,79))]
add(mus,brass([37,43,49],.6),f(12),.34);sneak(c_('d1',.26),c_('d1',.68)-.02,43,.44);guo(c_('d1',.68),f(13)-.05,['C'],'f',.24,1,3)
[add(mus,marim(m,.4),f(13)+i*.115,.3,np.sin(i*2)*.5) for i,m in enumerate((72,79,76,79,74,79,76,79,71,79,74,79,72,76))];[add(mus,upbass(m,.3),f(13)+i*.46,.5) for i,m in enumerate((36,33,38,31))]
sneak(c_('d2',.36),c_('d2',.56)-.02,45,.36);guo(c_('d2',.56),f(14)-.05,['D','G'],'e',.22,1,2)
guo(f(14),c_('e1',.58)-.04,['C','F'],'f',.22,1,0);guo(c_('e1',.58),f(15)-.05,['C','G'],'z',.24,1.2,1,5)
[add(mus,brass(ms,d),f(15)+q,.3) for ms,d,q in(([48,55,60,64],.28,.05),([48,55,60,64],.14,.42),([53,60,65,69],.28,.6),([55,62,67,71],.5,.95))];guo(c_('e2',.42),f(16)-.05,['C','G'],'f',.24,1.2,2)
[add(mus,pizz(m,.4),f(16)+i*.175,.3) for i,m in enumerate((60,64,67,69,67,64,62,65,69,72,69,65))];[add(mus,upbass(m,.32),f(16)+i*.35,.5) for i,m in enumerate((36,40,43,38,41,43,36,40))];[add(mus,brush(.1),f(16)+i*.175,.3) for i in range(15)];[add(mus,flute(m,.3),f(16)+q,.2) for m,q in((76,.35),(79,.7),(81,1.05),(79,1.7),(76,2.05),(84,2.4))]
magic(f(17),c_('f1',.42),[45,52,57,60,64],(69,72,76,81,76,72),.42);guo(c_('f1',.52),f(18)-.05,['F','G'],'f',.25,1.2,3)
guo(f(18),f(19)-.05,['C','A','F'],'f',.2,.6,1)
guo(f(19),END-.45,['C','A','F','G'],'f',.24,1.15,0);add(mus,crash,f(20),.4);add(mus,gong(2,110),f(20),.25)
for i,m in enumerate((48,55,60,64,67,72,76,84)):add(mus,zh(m+0,1.4,.8),END-.75+i*.03,.34);add(mus,bell(m+12,1.2),END-.75+i*.03,.08)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,21):add(fx,pop(380+(i%5)*60),SH[i]+.12,.5);add(fx,pop(520+(i%4)*50),SH[i]+.26,.5)
add(fx,bleat(360,.4),.5,.5,.4);add(fx,squeak(2,1500),.25,.24,.2);[add(fx,bell(m,1.2),c_('h1',.56)+.1+i*.09,.16) for i,m in enumerate((84,88,91,96,100))];add(fx,slide(500,1100,.7),c_('h1',.56)+.05,.12)
q=c_('h2',.44);[add(fx,flip(),q+.05+i*.11,1.1,np.sin(i*2)*.7) for i in range(10)]
q=f(2);add(fx,boom(.5,180,55),q+.5,.8);add(fx,charge(.5),q+.7,.4);[add(fx,flip(),c_('h3',.72)+.05+i*.06,.7,-.4) for i in range(5)];add(fx,squeak(2,1700),c_('h3',.72)+.35,.3,-.4)
[add(fx,tick(1500+j*60),f(3)+.05+j*.035,.9,np.sin(j)*.6) for j in range(15)];[add(fx,charge(.25),f(3)+.6+i*.22,.2,np.sin(i*2)) for i in range(3)]
q=c_('a1',.52);D=(f(4)-q)*.72/7;[add(fx,flip(),q+(i+1)*D,1.3,.3) for i in range(6)];[add(fx,tick(2600 if i%2 else 2000),q+i*.12,.7) for i in range(9)]
[add(fx,step(180),f(4)+.08+i*.14,1.,-.5+i*.1) for i in range(7)];q=c_('a2',.52);add(fx,shutter(),q,1.7);add(fx,charge(.6),q+.05,.4);[add(fx,shutter(),q+.18+i*.16,.8,(i-1)*.5) for i in range(3)];add(fx,bleat(300,.35),q+.3,.5)
[add(fx,boom(.35,230+i*20,70),f(5)+.18+i*.08,.7) for i in range(4)];q=c_('a3',.4);[add(fx,bell(84+[0,4,7,12,16,19][i],1.2),q+.25+i*.1,.16,np.sin(i)) for i in range(6)];[add(fx,step(160),q+.1+i*.2,.6) for i in range(5)]
add(fx,wind(1.6),f(6),.8);add(fx,bleat(210,.5),f(6)+.75,.6,.4);add(fx,flip(),f(6)+.3,1.);add(fx,boing(.45,190),f(6)+.32,.4)
q=c_('b2',.44);[add(fx,pop(700+i*90),q+.12+i*.2,.4,np.sin(i*2)*.6) for i in range(6)];add(fx,bell(91,1.2),q+.12,.26);add(fx,bell(96,1.2),c_('b2',.68),.3)
[add(fx,step(150+(i%5)*20),f(8)+.05+i*.09,.7,np.sin(i*1.7)*.8) for i in range(24)];[add(fx,bleat(260+(i%4)*50,.35),f(8)+.3+i*.28,.3,np.sin(i*2.3)*.8) for i in range(7)];q=c_('b3',.56);add(fx,crash,q,.3);add(fx,pop(500),q+.1,.9,-.4);add(fx,pop(800),q+.36,.9,.4)
[add(fx,step(500),f(9)+.2+i*.3,.4) for i in range(4)];q=c_('c1',.72);add(fx,boing(.5,170),q+.02,.7);add(fx,bleat(420,.4),q+.2,.5,.3)
n=int((f(11)-f(10))/.12);[add(fx,step(140+(i%3)*40),f(10)+i*.12,1.1,np.sin(i*1.3)*.7) for i in range(n)];[add(fx,bleat(330+i*30,.3),f(10)+.3+i*.55,.5,np.sin(i*2)*.7) for i in range(5)];add(fx,wind(f(11)-f(10)),f(10),.5)
[add(fx,flip(),f(11)+.1+i*.2,.6,np.sin(i)*.6) for i in range(6)];add(fx,wind(2.7),f(11),.35);q=c_('c3',.5);add(fx,slide(900,300,.3),q+.02,.3);q=c_('c3',.74);add(fx,splat(),q,.8,.3);add(fx,slide(700,200,.25),q,.3,.3)
add(fx,squeak(2,1300),c_('d1',.26)+.2,.3,.3);[add(fx,pop(480+i*80),c_('d1',.26)+.05+i*.07,.6,np.sin(i*2)*.6) for i in range(5)];q=c_('d1',.68);[add(fx,bell(m,1),q+i*.06,.22) for i,m in enumerate((84,88,93))]
[add(fx,tick(1900+(i%3)*300),f(13)+.1+i*.16,.6,np.sin(i)) for i in range(9)];q=c_('d2',.56);add(fx,splat(),q-.02,1.5);add(fx,buzz(f(14)-q,205),q,.28,.3);add(fx,buzz(f(14)-q,260),q,.2,-.4);add(fx,boing(.4,150),q+.12,.5);add(fx,slide(300,520,.4),q+.4,.14);add(fx,squeak(2,1200),q+.85,.3,.4)
D=(c_('e1',.58)-f(14))/4.4;[add(fx,slide(330+i*110,640+i*160,.2),f(14)+i*D,.34) for i in range(4)];[add(fx,pop(420+i*120),f(14)+.18+i*D,.7) for i in range(4)];q=c_('e1',.58);[add(fx,pop(500+i*60),q+.05+i*.05,.5,np.sin(i*2)*.6) for i in range(9)];add(fx,slide(600,1300,.3),q+.5,.2);add(fx,crash,q,.28)
q=c_('e2',.42);add(fx,crash,q,.35);[add(fx,bell(m,1.2),q+i*.06,.2) for i,m in enumerate((84,88,91,96,100))];[add(fx,bp(rg.standard_normal(int(.05*SR)),900,5000)*np.exp(-np.arange(int(.05*SR))/SR*60),q+.15+i*.045,.5,np.sin(i*2.2)*.8) for i in range(24)]
[add(fx,pop(600-i*30),f(16)+.45+i*.13,.4,np.sin(i*2)*.5) for i in range(9)];q=c_('e3',.62);add(fx,boom(.35,210,80),q+.1,.7,.4);add(fx,slurp(.75),q+.25,.7,.3)
[add(fx,boom(.35,230+i*20,70),f(17)+.15+i*.08,.6) for i in range(4)];q=c_('f1',.42);add(fx,shutter(),q,1.8);add(fx,charge(.5),q+.04,.4);q=c_('f1',.52);add(fx,slide(400,1200,.35),q+.12,.3);add(fx,boom(.3,220,80),q+.55,.6);[add(fx,squeak(2,2200+i*200),q+.35+i*.3,.3,.2) for i in range(3)]
[add(fx,step(150),f(18)+.1+i*.24,.9,.3) for i in range(11)];[add(fx,step(420),f(18)+.05+i*.115,.5,-.5) for i in range(24)];add(fx,bleat(520,.25),f(18)+.7,.4,-.5);add(fx,bleat(250,.45),c_('f2',.45)+.15,.5,.4)
[add(fx,pop(460+i*70),f(19)+.25+i*.1,.8,(i-2.5)*.25) for i in range(6)];add(fx,squeak(2,1700),f(19)+1.2,.3,.3);add(fx,bleat(380,.35),f(19)+2.3,.4,.4)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,bleat(400,.35),f(20)+1.35,.35,.4)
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
