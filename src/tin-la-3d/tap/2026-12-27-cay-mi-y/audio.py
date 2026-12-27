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
B=.375
# ---- nhạc riêng của tập: tarantella nước Ý (măng-đô-lin, phong cầm, trống lục lạc) và nhạc truyền hình thập niên 50
from scipy.signal import lfilter
def ks(m,d,lp,seed=0):
    f=mid(m);n=int(d*SR);P=int(SR/f);x=np.zeros(n);x[:P]=bp(rg.uniform(-1,1,P+400),None,lp)[200:200+P];a=np.zeros(P+2);a[0]=1;a[P]=-.498;a[P+1]=-.498
    y=lfilter([1],a,x);e=np.arange(n)/SR;return y/(np.abs(y).max()+1e-9)*np.minimum(1,(d-e)*50)
KC={}
def mando(m,d=.3):
    k=(m,round(d,3))
    if k not in KC:
        a=ks(m,d,8000);b=ks(m+.07,d,8000);e=np.arange(len(a))/SR;KC[k]=(a+b)*.5*np.exp(-e*7)
    return KC[k]
def trem(m,d,r=.075):
    n=int(d*SR);o=np.zeros(n+SR);x=mando(m,.16)
    for i in range(max(1,int(d/r))):k=int(i*r*SR);o[k:k+len(x)]+=x*(1 if i%2==0 else .75)
    return o[:n]
def accord(ms,d,v=.45):
    t=T(d);x=np.zeros(len(t))
    for m in ms:
        for q in(.994,1,1.006):
            p=2*np.pi*mid(m)*q*t;x+=sum(np.sin(p*k)/k**.85 for k in(1,2,3,4,5,7))
    return bp(np.tanh(x/len(ms)*.5),200,4200)*np.minimum(1,t*40)*np.minimum(1,(d-t)*30)*v
def tamb(d=.12):t=T(d);return bp(rg.standard_normal(len(t)),5500,None)*np.exp(-t*32)+.4*sum(np.sin(2*np.pi*f*t) for f in(6200,7400,8900))*np.exp(-t*40)*.3
def upbass(m,d=.34):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*6)*np.minimum(1,t*300)*np.minimum(1,(d-t)*40)
def trump(m,d,mute=0):
    t=T(d);f=mid(m)*(1-.03*np.exp(-t*40));p=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k**.7*np.minimum(1,t*(60/k)) for k in range(1,14));return bp(x,700 if mute else 300,2600 if mute else 4800)*np.minimum(1,t*60)*np.minimum(1,(d-t)*22)*np.exp(-t*2)*.5
def brush(d=.1):t=T(d);return bp(rg.standard_normal(len(t)),2500,10000)*np.minimum(1,t*60)*np.exp(-t*30)
def step(f=300):t=T(.07);return bp(rg.standard_normal(len(t)),f,f*7)*np.exp(-t*55)
def flip():n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),1500,8000)*np.minimum(1,e*60)*np.exp(-e*30)
def ring(d=.55):
    t=T(d);return (np.sin(2*np.pi*1180*t)+np.sin(2*np.pi*1490*t)+.5*np.sin(2*np.pi*2960*t))*(.55+.45*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1,t*200)*np.minimum(1,(d-t)*30)*.33
def splat():n=int(.25*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),150,1400)*np.exp(-e*22)+.7*np.sin(2*np.pi*(180*e-260*e*e))*np.exp(-e*14)
def projector(d):
    n=int(d*SR);o=np.zeros(n);x=step(1800)
    for i in range(int(d*18)):k=int(i/18*SR);o[k:k+len(x)]+=x[:n-k]*(.8+.4*(i%2))
    return o
def crick():n=int(.05*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),2200,9000)*np.exp(-e*110)*1.4
def bug(d):t=T(d);return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(170*(1+.1*np.sin(2*np.pi*5*t)))/SR)),250,2400)*(.5+.5*np.sign(np.sin(2*np.pi*9*t)))*np.minimum(1,t*10)*np.minimum(1,(d-t)*8)
def wind(d):t=T(d);return bp(rg.standard_normal(len(t)),300,1600)*(.6+.4*np.sin(2*np.pi*.9*t))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def hum(d,f=165):t=T(d);p=2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*3*t)))/SR;return bp(sum(np.sin(p*k)/k for k in range(1,12)),200,1500)*np.minimum(1,t*20)*np.minimum(1,(d-t)*12)
def gibber(d=.7,f=150):
    n=int(d*SR);o=np.zeros(n)
    for i in range(int(d/.13)):
        k=int(i*.13*SR);x=hum(.11,f*(1+.25*np.sin(i*2.7)));o[k:k+len(x)]+=x[:n-k]
    return o
CT={'Am':(45,[57,60,64]),'E':(40,[56,59,64]),'Dm':(38,[57,62,65]),'C':(48,[55,60,64]),'G':(43,[55,59,62]),'F':(41,[57,60,65])}
TA=[[76,75,76,81,79,77,76,75,76,72,None,None],[77,76,77,81,80,81,84,None,83,81,None,None],[72,74,76,77,76,74,76,74,72,71,72,74],[79,77,76,77,76,74,76,72,69,72,None,None]]
def taran(t0,t1,ch,g=.24,dr=1,rf=0,lead='m',up=0):
    e=B/3;n=int((t1-t0)/e+.01)
    for i in range(n):
        q=t0+i*e;c=ch[(i//12)%len(ch)];r,v=CT[c];k=i%6
        if k==0:add(mus,kick,q,.6*dr);add(mus,upbass(r+up,e*2.4),q,.55)
        if k==3:add(mus,upbass(r+7+up,e*2.4),q,.5);add(mus,sn,q,.26*dr)
        if k in(2,5) or k in(1,4):add(mus,accord([m+up for m in v],e*.8,.3),q,.30 if k in(2,5) else .2,-.3)
        add(mus,tamb(),q,(.34 if k%3==0 else .18)*dr,.35)
        m=TA[(rf+(i//12))%4][i%12]
        if m:
            if lead=='m':add(mus,mando(m+up,.34),q,g*1.5,.2);add(mus,mando(m+up+12,.2),q,g*.35,.3)
            elif lead=='t':add(mus,trem(m+up,e*1.05),q,g*1.4,.2)
            else:add(mus,accord([m+up,m+up+12],e*.95,.4),q,g*1.1,.2)
SW={'F':(41,[57,60,65,67]),'Dm':(38,[57,60,65,69]),'Gm':(43,[58,62,65,70]),'C7':(36,[58,60,64,70]),'Bb':(46,[58,62,65,67])}
def tvswing(t0,t1,ch,g=.2):
    b=.33;n=int((t1-t0)/b);L=[72,None,69,72,None,74,72,69]
    for i in range(n):
        q=t0+i*b;r,v=SW[ch[(i//4)%len(ch)]];k=i%4
        add(mus,upbass([r,r+4,r+7,r+9][k],b*.95),q,.5);add(mus,brush(),q,.22,.3)
        if k%2:add(mus,sn,q,.2);add(mus,brush(.08),q+b*.66,.2,.35)
        for h in(0,1):
            m=L[k*2+h]
            if m:add(mus,trump(m,b*(.62 if h==0 else .36),1),q+(b*.66 if h else 0),g*1.4,.25)
        if k in(1,3):add(mus,accord(v,.1,.4),q,.22,-.3)
def sneak(t0,t1,root=45,g=.42):
    st=B/2;n=int((t1-t0)/st);P=[0,None,3,None,6,None,7,6,3,None,0,None,-1,None,0,None]
    for i in range(n):
        q=P[i%16];z=t0+i*st
        if q is not None:add(mus,pizz(root+q,.35),z,g);add(mus,mando(root+q+12,.25),z,.16,.3)
        if i%2:add(mus,tamb(.06),z,.14,-.3)
        if i%4==0:add(mus,kick,z,.3)
def dream(t0,t1,ms,seq,g=.36,st=.125):
    add(mus,pad(ms,t1-t0+.3),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,mando(seq[i%len(seq)],.5),t0+i*st,.26,np.sin(i*1.9)*.7);add(mus,bell(seq[(i*2)%len(seq)],.7),t0+i*st,.06,-np.sin(i*1.9)*.7)
f=lambda i:SH[i]
c_=lambda k,x:kk(k,x)
add(mus,crash,0,.3);taran(0,c_('h1',.56)-.04,['Am'],.28,1.1,0);taran(c_('h1',.56),f(1)-.04,['Am','E'],.3,1.2,1,'t')
tvswing(f(1),c_('h2',.6)-.04,['F','Gm'],.22);taran(c_('h2',.6),f(2)-.04,['C','G'],.28,1.1,3)
[add(mus,accord(ms,.28,.45),f(2)+.04+i*.3,.3) for i,ms in enumerate(([57,60,64],[55,59,62],[53,57,60],[52,56,59]))];sneak(f(2)+1.2,f(3)-.05,45)
sneak(f(3),c_('a1',.5)-.04,40,.46);dream(c_('a1',.5),f(4)-.05,[45,52,57,60,64],(76,81,84,88,84,81),.4)
taran(f(4),c_('a2',.42)-.04,['C','F'],.24,.9,2,'a');tvswing(c_('a2',.42),f(5)-.05,['F','Dm','C7'],.22)
taran(f(5),c_('b1',.62)-.04,['Am','G'],.28,1.1,1);add(mus,brass([57,60,64],.3),c_('b1',.62)+.02,.26);sneak(c_('b1',.62)+.3,f(6)-.05,45,.36)
taran(f(6),f(7)-.05,['C','G'],.28,1.1,2,'t')
[add(mus,trump(m,d,1),f(7)+q,.34) for m,d,q in((65,.26,.08),(64,.26,.42),(63,.26,.76),(62,.6,1.1))];[add(mus,upbass(m,.35),f(7)+q,.5) for m,q in((41,.08),(40,.42),(39,.76),(38,1.1))]
dream(c_('b3',.5),f(8)-.05,[48,55,60,64,67],(79,84,88,91,88,84),.42,.16)
taran(f(8),c_('c1',.66)-.04,['Am','Dm','E','Am'],.28,1.1,0);taran(c_('c1',.66),f(9)-.05,['C','G'],.28,1.1,3,'a')
tvswing(f(9),c_('c2',.44)-.04,['Bb','F'],.16);taran(c_('c2',.44),c_('c2',.7)-.03,['C'],.3,1.2,3);sneak(c_('c2',.7),f(10)-.05,38,.46)
add(mus,brass([37,43,49],.6),f(10),.34);sneak(f(10)+.45,f(11)-.05,43,.4)
sneak(f(11),c_('d2',.6)-.04,41,.36);[add(mus,accord([57+(i%2)*2,60,64],.12,.4),f(11)+.3+i*.5,.2,-.3) for i in range(5)];tvswing(c_('d2',.6),f(12)-.05,['F','C7'],.22)
taran(f(12),c_('d3',.62)-.04,['E','Am'],.24,1.3,1,'t');sneak(c_('d3',.62),f(13)-.05,45,.4)
add(mus,pad([45,52,57,60],c_('d4',.24)-f(13)),f(13),.36);taran(c_('d4',.24),c_('d4',.74)-.03,['Am','Dm'],.28,1.1,2);dream(c_('d4',.74),f(14)-.05,[48,55,60,64,67],(84,88,91,96,91,88),.42,.1)
sneak(f(14),f(15)-.05,38,.44);[add(mus,trump(m,.3,1),f(14)+.1+i*.55,.2,.3) for i,m in enumerate((62,65,61,64))]
add(mus,pad([45,51,57,60],c_('e2',.42)-f(15)),f(15),.36);[add(mus,pizz(45+i,.3),f(15)+i*.17,.3+i*.02) for i in range(int((c_('e2',.42)-f(15))/.17))];add(mus,brass([57,64,69],.4),c_('e2',.42),.32);add(mus,crash,c_('e2',.42),.25);sneak(c_('e2',.42)+.35,c_('e2',.68)-.03,45,.3)
taran(c_('e2',.68),f(16)-.05,['C','G','C'],.32,1.3,3)
tvswing(f(16),c_('f1',.44)-.04,['Gm','C7'],.18);[add(mus,brass(ms,d),c_('f1',.44)+q,.28) for ms,d,q in(([48,55,60,64],.2,.02),([53,60,65,69],.2,.26),([55,62,67,71],.4,.5))];taran(c_('f1',.44)+.75,f(17)-.05,['C','F','G'],.28,1.2,2)
taran(f(17),c_('g1',.34)-.04,['Am'],.2,.6,0);taran(c_('g1',.34),f(18)-.05,['C','G','Am','E'],.28,1.1,2)
taran(f(18),END-.45,['Am','Dm','E','Am'],.3,1.15,0);add(mus,crash,f(18),.35)
for i,m in enumerate((45,52,57,60,64,69,72,76)):add(mus,mando(m+12,.9),END-.75+i*.025,.4);add(mus,accord([57,60,64,69],.5,.4),END-.72,.2)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,19):add(fx,pop(380+(i%5)*60),SH[i]+.12,.5);add(fx,pop(520+(i%4)*50),SH[i]+.26,.5)
add(fx,wind(1.5),0,.3);[add(fx,boing(.3,260+i*60),.25+i*.22,.3,.3) for i in range(4)];add(fx,slide(420,900,.5),c_('h1',.56)+.1,.16);[add(fx,flip(),c_('h1',.56)+.1+i*.12,.5,np.sin(i*2)*.6) for i in range(7)]
add(fx,projector(c_('h2',.6)-f(1)),f(1),.35);add(fx,hum(1.5,62),f(1),.1);q=c_('h2',.6);[add(fx,pop(500+i*130),q+.12+i*.09,.8,(i-1)*.5) for i in range(3)];[add(fx,hum(.3,330+i*60),q+.2+i*.1,.3,(i-1)*.5) for i in range(3)]
[add(fx,hum(.13,300+(i%3)*70),f(2)+.3+i*.17,.3,np.sin(i*2)*.6) for i in range(8)];add(fx,boom(.35,210,80),f(2)+.55,.7)
add(fx,gibber(c_('a1',.5)-f(3)-.1,135),f(3)+.05,.24);[add(fx,block(700),f(3)+.2+i*.45,.7,.3) for i in range(3)];q=c_('a1',.5);[add(fx,bell(84+[0,4,7,12,16,19][i],1.1),q+.1+i*.1,.15,np.sin(i)) for i in range(6)];add(fx,slide(260,760,.5),q+.05,.25);[add(fx,flip(),q+.5+i*.09,.4,np.sin(i*2)*.6) for i in range(7)]
add(fx,slide(700,240,.3),f(4)+.55,.24);add(fx,crash,f(4)+.55,.25);add(fx,pop(300),f(4)+.55,.9);q=c_('a2',.42);add(fx,projector(f(5)-q),q,.55);[add(fx,block(620),q+t_,1.1,-.3) for t_ in(.3,.9)]
[add(fx,boom(.35,230+i*20,70),f(5)+.18+i*.08,.65) for i in range(4)];[add(fx,step(260),f(5)+.1+i*.3,.6,.4) for i in range(5)];q=c_('b1',.62);[add(fx,bell(91+(i%4)*3,.5),q+.1+i*.07,.2,np.sin(i*2)*.7) for i in range(14)]
[add(fx,pop(480+(i%5)*70),f(6)+.12+i*.14,.6,np.sin(i*1.7)*.6) for i in range(14)];[add(fx,step(500),f(6)+.1+i*.45,.5,.5) for i in range(4)]
[add(fx,crick(),f(7)+.12+i*.06,.9,np.sin(i*2.1)*.7) for i in range(24)];add(fx,slide(800,220,.6),f(7)+.2,.16);q=c_('b3',.5);[add(fx,bp(rg.standard_normal(int(.3*SR)),400,5000)*np.exp(-np.arange(int(.3*SR))/SR*12),q+.1+i*.4,.4,np.sin(i)) for i in range(3)];[add(fx,pop(900+i*110),q+.2+i*.17,.35,np.sin(i*2)*.5) for i in range(7)];add(fx,squeak(2,1500),q+.4,.3,.3)
[add(fx,step(420),f(8)+.1+i*.22,.5,.4) for i in range(8)];[add(fx,flip(),f(8)+.3+i*.24,.7,np.sin(i*2)*.5) for i in range(7)];q=c_('c1',.66);[add(fx,bell(m,1.2),q+.1+i*.07,.16) for i,m in enumerate((84,88,91,96))];add(fx,wind(1.1),q,.3)
add(fx,gibber(c_('c2',.42)-f(9),118),f(9)+.05,.22,.1);q=c_('c2',.44);add(fx,crash,q,.3);[add(fx,pop(560+i*70),q+.08+i*.07,.5,np.sin(i*2)*.6) for i in range(8)];q=c_('c2',.7);add(fx,bug(f(10)-q),q,.34,.2);[add(fx,step(700),q+i*.09,.6,.2) for i in range(12)];add(fx,trump(58,.3,1),q+.5,.4);add(fx,trump(54,.45,1),q+.78,.4)
[add(fx,pop(520+i*90),f(11)+.12+i*.12,.6,(i-1)*.5) for i in range(3)];add(fx,hum(.4,220),f(11)+.7,.3,-.4);add(fx,hum(.4,340),f(11)+1.3,.3,.4);q=c_('d2',.6);[add(fx,bell(70+(i%3)*5,.6),q+.08+i*.12,.3,np.sin(i*2)*.6) for i in range(9)];add(fx,boom(.35,220,70),q+.18,.8)
q=f(12);[add(fx,ring(.5),q+.05+i*.42,.55,np.sin(i*2)*.6) for i in range(5)];[add(fx,ring(.3),q+.22+i*.3,.3,-np.sin(i*2.6)*.7) for i in range(6)];q=c_('d3',.62);add(fx,gibber(.9,210),q+.1,.3,.4);[add(fx,pop(1000+i*80),q+.15+i*.1,.3,-.4) for i in range(8)]
q=c_('d4',.24);add(fx,slide(1500,300,.28),q,.3);add(fx,splat(),q+.28,1.4);add(fx,boom(.3,200,70),q+.28,.7);q=c_('d4',.74);[add(fx,bell(m,1.2),q+i*.06,.2) for i,m in enumerate((84,88,91,96,100))]
[add(fx,flip(),f(14)+.05+i*.2,1.2,np.sin(i*2)*.4) for i in range(12)];add(fx,boom(.5,130,45),f(14)+.12,.7);add(fx,hum(.5,140),f(14)+1.2,.35)
[add(fx,flip(),f(15)+.15+i*.18,1.2,.2) for i in range(5)];q=c_('e2',.42);add(fx,boom(.7,170,44),q,1.1);q=c_('e2',.68);add(fx,bp(rg.standard_normal(int(.5*SR)),500,7000)*np.exp(-np.arange(int(.5*SR))/SR*8),q+.05,.9);[add(fx,boing(.35,200+i*50),q+.15+i*.22,.45,np.sin(i*2)*.6) for i in range(4)];[add(fx,hum(.12,320+(i%3)*80),q+.2+i*.13,.3,np.sin(i*2)*.6) for i in range(7)]
add(fx,slide(300,1100,.4),f(16),.2);add(fx,flip(),f(16)+.4,1.4);add(fx,projector(1.2),f(16)+.3,.25);q=c_('f1',.44);add(fx,crash,q,.35);[add(fx,bp(rg.standard_normal(int(.05*SR)),900,5000)*np.exp(-np.arange(int(.05*SR))/SR*60),q+.15+i*.05,.5,np.sin(i*2.2)*.8) for i in range(30)]
[add(fx,pop(460+i*70),f(17)+.15+i*.13,.7,(i-2)*.3) for i in range(5)];q=c_('g1',.34);add(fx,slide(280,820,.3),q-.05,.3,-.4);add(fx,boom(.3,230,80),q+.15,.6,-.4);q=c_('g1',.56);add(fx,slide(320,920,.3),q-.05,.3,.4);add(fx,boom(.3,250,80),q+.17,.6,.4);[add(fx,bell(88+(i%3)*4,.6),q+.3+i*.1,.12,np.sin(i*2)*.7) for i in range(6)]
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,squeak(2,1500),f(18)+1.35,.3,.4)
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
