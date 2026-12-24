import numpy as np, wave
from scipy.signal import butter,sosfilt,resample_poly
SR=44100;N=60*SR;rg=np.random.default_rng(7);B=60/144
T=lambda d:np.arange(int(d*SR))/SR
mid=lambda m:440*2**((m-69)/12)
def bp(x,lo,hi):
    s=butter(2,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(2,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x)
mus=np.zeros((N+SR*4,2));fx=np.zeros((N+SR*4,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N or g==0: return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
# instruments
t=T(.3);kick=np.tanh(1.8*np.sin(2*np.pi*(46*t+110/30*(1-np.exp(-30*t))))*np.exp(-t*11))
t=T(.24);sn=bp(rg.standard_normal(len(t)),700,7000)*np.exp(-t*19)*.8+np.sin(2*np.pi*190*t)*np.exp(-t*26)*.7
t=T(.05);hat=bp(rg.standard_normal(len(t)),8000,None)*np.exp(-t*85)
t=T(1.6);crash=bp(rg.standard_normal(len(t)),3500,None)*np.exp(-t*3.2)
def saw(f,t,n=10): return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,n) if f*k<15000)
def gtr(m,d):
    t=T(d);x=saw(mid(m),t)+saw(mid(m)*1.006,t)+.8*saw(mid(m+7),t,8);x=np.tanh(x*1.6);return bp(x,90,5200)*np.exp(-t*2.2/d*.7)*np.minimum(1,t*500)*np.minimum(1,(d-t)*90)
def bass(m,d): t=T(d);return np.tanh(saw(mid(m),t,7)*1.3)*np.exp(-t*2.5)*np.minimum(1,t*400)*np.minimum(1,(d-t)*90)
def lead(m,d,v=1):
    t=T(d);f=mid(m)*(1+.004*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*5));ph=2*np.pi*np.cumsum(f)/SR;x=np.sign(np.sin(ph)-.25)*.5+.5*np.sin(ph);return bp(x,200,6500)*np.exp(-t*1.6)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)*v
def brass(ms,d):
    t=T(d);x=sum(saw(mid(m)*q,t,12) for m in ms for q in(.997,1.003));return bp(np.tanh(x*.5),120,4200)*np.minimum(1,t*40)*np.minimum(1,(d-t)*20)*np.exp(-t*1.1)
def pad(ms,d):
    t=T(d);x=sum(np.sin(2*np.pi*mid(m)*q*t) for m in ms for q in(.996,1,1.004));return x/len(ms)*np.minimum(1,t*2)*np.minimum(1,(d-t)*2)
def bell(m,d=1.2):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t+1.5*np.exp(-t*9)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4))*np.minimum(1,t*900)
b_=lambda b:b*B
roots=[40,40,43,38]  # E E G D
riff=[0,0,12,0,0,10,0,7]
mel=[[(0,76),(1.5,79),(2,78),(3,74)],[(0,76),(1,71),(2,74),(3,76)],[(0,79),(1.5,83),(2,81),(3,79)],[(0,78),(1,74),(2,76),(3,78)]]
def drums(b0,b1,k=1,fill=True,half=False):
    for b in np.arange(b0,b1,.5):
        q=(b-b0)%4
        if q in((0,2.5) if not half else (0,)): add(mus,kick,b_(b),.95*k)
        if not half and q==1.5 and int((b-b0)//4)%2: add(mus,kick,b_(b),.7*k)
        if q in((1,3) if not half else (2,)): add(mus,sn,b_(b),.62*k)
        add(mus,hat,b_(b),.3*k if q%1==0 else .2*k,.3);add(mus,hat,b_(b+.25),.1*k,-.3)
    if fill:
        for i in range(4): add(mus,sn,b_(b1-1+i*.25),(.25+.12*i)*k,-.3+i*.2)
def chug(b0,b1,k=1,ld=False,up=0):
    for i,b in enumerate(np.arange(b0,b1,.5)):
        r=roots[int((b-b0)//4)%4]+up;o=riff[i%8];x=gtr(r+o,B*.46);add(mus,x,b_(b),.17*k,-.6);add(mus,x,b_(b)+.011,.17*k,.6);add(mus,bass(r-12+(o if o==12 else 0),B*.46),b_(b),.34*k)
    if ld:
        for bar in range(int((b1-b0)//4)):
            for p,m in mel[bar%4]: add(mus,lead(m+up,B*1.2),b_(b0+bar*4+p),.17*k,.15)
# --- arrangement in beats
add(mus,crash,b_(1),.5);add(mus,brass([40,52,59,64],1.0),b_(1),.4);drums(3,10,.8);chug(3,10,.9)
for b in(10,14,18): add(mus,brass([[40,47,52],[43,50,55],[38,45,50]][int((b-10)//4)],B*3.6),b_(b),.32)
for b in range(10,22): add(mus,kick,b_(b),.55 if b%2==0 else .3)
for i in range(16): add(mus,sn,b_(20+i*.125),.08+.03*i)
add(mus,crash,b_(22),.55);add(mus,brass([40,52,59,64,68],1.0),b_(22),.42)
drums(24,37);chug(24,37,1,True);add(mus,crash,b_(24),.5)
for i,b in enumerate((37.5,38.25,39,40,41,42,43,44,45)): add(mus,bass([28,29,28,31,28,29,28,31,35][i],.18),b_(b),.5)  # sneaky comic
for b in(38,40,42,44): add(mus,hat,b_(b+.5),.3)
drums(46,56,.9,False);chug(46,55.7,.95,True)
add(mus,crash,b_(50),.5)
for b in(57.5,59,60.5,62): add(mus,crash,b_(b),.35);add(mus,brass([40,41,52],.4),b_(b),.32)
add(mus,pad([40,52,55,59],B*12),b_(62),.36);add(mus,pad([36,48,55,64],B*8),b_(74),.34)
for i,(p,m) in enumerate([(64,76),(65.5,74),(67,71),(68.5,67),(70,71),(71.5,69),(73,67)]): add(mus,bell(m,1.6),b_(p),.16,.2)
for b in range(62,78,2): add(mus,kick,b_(b),.42);add(mus,kick,b_(b+.35),.26)  # heartbeat
add(mus,crash,b_(80),.55)
t=T(B*5.5);ri=np.linspace(0,1,len(t));add(mus,bp(rg.standard_normal(len(t)),600,None)*ri**2.2,b_(80.5),.35);add(mus,np.sin(2*np.pi*np.cumsum(110*2**(ri*2.4))/SR)*ri**1.6,b_(80.5),.2)
for i in range(22): add(mus,sn,b_(80.5+i*.25),.06+.022*i)
add(mus,crash,b_(86),.7);add(mus,brass([45,57,61,64,69],B*3.8),b_(86),.42);add(mus,brass([43,55,59,62,67],B*3.8),b_(90),.4);drums(86,94,.8,True,True)
for bar in range(2):
    for p,m in((0,81),(1,85),(2,88),(3,93)): add(mus,lead(m,B*1.6),b_(86+bar*4+p)-(0 if bar==0 else 0),.15)
drums(94,110,1.05);chug(94,110,1.05,True,2);add(mus,crash,b_(94),.6);add(mus,crash,b_(106),.6)
for i in range(32):
    m=[78,81,85,90][i%4];add(mus,lead(m,.09),b_(94+i*.5),.07,np.sin(i)*.7)
add(mus,pad([42,54,57,61,66],B*6),b_(110),.42)
for i,m in enumerate((78,81,85,90,93,97,93,90)): add(mus,bell(m,1.2),b_(110+i*.5),.15,np.sin(i*1.7)*.6)
t=T(B*2);ri=np.linspace(0,1,len(t));add(mus,bp(rg.standard_normal(len(t)),900,None)*ri**2,b_(114),.35)
add(mus,crash,b_(116),.7);drums(116,122,1.05,True);chug(116,122,1.05,False,2)
add(mus,crash,b_(124),.6);add(mus,brass([45,57,61,64,69,73],B*3.4),b_(124),.42)
up=[(0,57),(1,57),(2,54),(3,52)]
for b0 in(128,132,136,140):  # happy ending bounce
    q=1 if b0!=132 else .55
    for p in range(4): add(mus,kick,b_(b0+p),.6*q);add(mus,sn,b_(b0+p+.5),.2*q);add(mus,bass([33,33,38,40][(b0//4)%4]+(12 if p%2 else 0),B*.4),b_(b0+p),.36)
    for p,m in((0,69),(.5,73),(1,76),(1.5,81),(2,78),(3,76)): add(mus,bell(m+12,.7),b_(b0+p),.15*q,.2);add(mus,lead(m,B*.45),b_(b0+p),.07*q,-.2)
# --- fx
def boom(d=1.2,f0=130,f1=34,n=.5):
    t=T(d);x=np.sin(2*np.pi*(f1*t+(f0-f1)/9*(1-np.exp(-9*t))))*np.exp(-t*3.6);return np.tanh(2.2*x+n*bp(rg.standard_normal(len(t)),60,900)*np.exp(-t*6)*2)
def punch(h=1):
    t=T(.26);x=np.sin(2*np.pi*(70*t+170*h/32*(1-np.exp(-32*t))))*np.exp(-t*17)*1.3+bp(rg.standard_normal(len(t)),500,4500)*np.exp(-t*48)*.9;return np.tanh(x*1.6)
def rub(d=1.0):
    n=int(d*SR);x=np.zeros(n)
    for _ in range(int(26*d)):
        i=int(rg.random()**1.7*n*.9);m=int((.02+rg.random()*.06)*SR);c=300+rg.random()*1500;e=np.arange(m)/SR;s=bp(rg.standard_normal(m),c*.7,c*1.6)*np.exp(-e*60)*(1-i/n);x[i:i+m]+=s[:n-i]
    return x
def whoosh(d=.4,a=400,z=5000,up=.6):
    n=int(d*SR);x=rg.standard_normal(n);o=np.zeros(n);u=np.linspace(0,1,n)
    for k in range(12):
        c=a*(z/a)**(k/11);o+=bp(x,c*.7,min(c*1.5,20000))*np.exp(-((u-k/11)*7.5)**2)
    return o*np.where(u<up,(u/up)**1.6,((1-u)/(1-up))**1.3)
def clang():
    t=T(1.3);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,r in((523,4),(1247,5),(1893,6),(2710,8),(3620,10)))*.35
def zap(d=.5):
    t=T(d);return bp(np.sign(np.sin(2*np.pi*(90+40*rg.standard_normal(len(t)).cumsum()/80)*t))*rg.standard_normal(len(t)),900,9000)*np.exp(-t*6)
def pop(f=520): t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)*np.minimum(1,t*600)
def crowd(d,ex=1):
    n=int(d*SR);u=np.linspace(0,1,n);x=bp(rg.standard_normal(n),350,1700)*(1+.25*np.sin(2*np.pi*3.1*u*d)+.2*np.sin(2*np.pi*5.3*u*d));return x*np.minimum(1,u*8)*np.minimum(1,(1-u)*4)*ex
add(fx,whoosh(.42,300,6000,.85),0,.8);add(fx,boom(1.1),b_(1),.85);add(fx,punch(),b_(1),.8);add(fx,clang(),b_(1),.35)
add(fx,whoosh(.35),b_(3)-.2,.6);add(fx,punch(.6),b_(4),.5);add(fx,punch(.6),b_(4.5),.5)
add(fx,whoosh(2.2,250,2200,.7),b_(10),.45);add(fx,crowd(5.8,.5),b_(10),.42)
for b in(16,18): add(fx,boom(.5,150,55,.8),b_(b),.6);add(fx,rub(.4),b_(b),.5);
for i,b in enumerate((16,18,20)): add(fx,bell(76,.5),b_(b),.3)
t=T(.9);g=bp(np.tanh(3*saw(62,t,20)*(1+.6*np.sin(2*np.pi*23*t)))+.6*rg.standard_normal(len(t)),70,1500)*np.minimum(1,t*9)*np.minimum(1,(.9-t)*6);add(fx,g,b_(20),.55)
add(fx,bell(88,1.4),b_(22),.45);add(fx,bell(88,1.2),b_(22)+.16,.35);add(fx,crowd(2.4),b_(22),.55)
for i in range(9): add(fx,punch(.35),b_(24+i*.21),.16)
add(fx,whoosh(.4,300,3000,.8),b_(25.1),.6);add(fx,boom(.9),b_(26),.9);add(fx,rub(.9),b_(26),.8);add(fx,whoosh(.35,500,5000,.4),b_(27.2),.6)
for i in range(10): add(fx,whoosh(.12,900,6000,.7),b_(30+i*.5)-.09,.3);add(fx,punch(.8+.05*i),b_(30+i*.5),.75,(-.3 if i%2 else .3));add(fx,rub(.16),b_(30+i*.5),.35)
for i in range(7): n=T(.13);add(fx,bp(rg.standard_normal(len(n)),500+i%2*500,2600)*np.sin(np.pi*n/.13),b_(38.6)+i*.196*.5,.28)
for i in range(6): n=T(.13);add(fx,bp(rg.standard_normal(len(n)),500+i%2*500,2600)*np.sin(np.pi*n/.13),b_(42)+i*.11,.24)
add(fx,bell(93,.8),b_(41.7),.22);add(fx,bell(99,.8),b_(41.95),.2)
t=T(.6);add(fx,np.sin(2*np.pi*(520*t-330*t*t))*np.exp(-t*3)*np.minimum(1,t*60),b_(43),.28)
add(fx,whoosh(1.1,120,900,.9),b_(46.6),.6);add(fx,whoosh(.35,300,3500,.85),b_(49.2),.7)
add(fx,boom(1.7,160,28),b_(50),1.15);add(fx,rub(1.6),b_(50),1.0);add(fx,whoosh(.6,400,5000,.4),b_(50.4),.5);add(fx,crowd(1.3),b_(51.2),.45)
add(fx,whoosh(.4,200,3500,.9),b_(55),.8);add(fx,boom(1,170,36),b_(56),1.1);add(fx,punch(1.5),b_(56),1.1);t=T(.5);add(fx,(1-2*((90*t)%1))*0,0)
add(fx,whoosh(2.6,700,3000,.4),b_(56.5),.55)
for i,b in enumerate((57.5,59,60.5)): add(fx,boom(.6,150,48,.9),b_(b),.9);add(fx,rub(.8),b_(b),1.2,-.3+i*.3)
add(fx,boom(.9),b_(62),.8);add(fx,rub(1.2),b_(62),.9)
for i,b in enumerate((66,68,70,72)): add(fx,boom(.7,95,30,.3),b_(b),.45+.17*i);add(fx,rub(.5),b_(b),.3+.1*i)
for b in(67.3,71.3): add(fx,rub(.8),b_(b),.7);add(fx,punch(.7),b_(b),.5)
add(fx,bell(88,1.2),b_(76),.3);add(fx,bell(95,1.4),b_(76)+.06,.3);add(fx,whoosh(.5,800,7000,.8),b_(75),.35)
add(fx,whoosh(.6,150,3000,.92),b_(78.5),.8);add(fx,boom(1.3,170,34),b_(80),1.0);add(fx,clang(),b_(80),.8)
n=int(b_(12)*SR);u=np.linspace(0,1,n);e=np.arange(n)/SR;hum=np.tanh(1.5*saw(82,e,14)*(1+.4*np.sin(2*np.pi*13*e)));add(fx,bp(hum,80,2600)*np.minimum(1,u*3)*np.minimum(1,(1-u)*6),b_(82),.14)
for b in(83,84.3,85,87,89,90.5): add(fx,zap(.4),b_(b),.5,rg.random()-.5)
add(fx,boom(2,200,28),b_(86),1.15);add(fx,whoosh(.5,300,2400,.4),b_(87),.8);add(fx,whoosh(.4,300,2400,.4),b_(88),.6);add(fx,crowd(3.0),b_(87),.4)
hit=[95,96,97,98,99,99.5,100,100.5]
for i,b in enumerate(hit): add(fx,whoosh(.2,900,8000,.8),b_(b)-.16,.55,(-.5 if i%2 else .5));add(fx,punch(1.1),b_(b),1.0,(-.25 if i%2 else .25));add(fx,rub(.4),b_(b),.6);add(fx,zap(.2),b_(b),.22)
for i,b in enumerate((102,103,103.5,104)): add(fx,punch(1.3),b_(b),1.0);add(fx,clang(),b_(b),.22);add(fx,bell(84+i*4,.9),b_(b),.3);add(fx,rub(.4),b_(b),.6)
add(fx,whoosh(.35,200,4000,.9),b_(105.2),.6);add(fx,boom(1.4,190,32),b_(106),1.1);add(fx,punch(1.6),b_(106),1.0);add(fx,whoosh(1.7,400,6000,.35),b_(106.2),.7)
add(fx,whoosh(.4,600,6000,.5),b_(110.8),.5)
for i in range(4): add(fx,whoosh(.26,700,4200,.5),b_(111.6+i*.55),.4,(-1)**i*.5)
add(fx,whoosh(.65,300,8000,.93),b_(114.5),.9);add(fx,boom(1.4,190,32),b_(116),1.15);add(fx,punch(1.7),b_(116),1.1);add(fx,rub(1.0),b_(116),.7)
n=int(b_(5.6)*SR);u=np.linspace(0,1,n);add(fx,bp(rg.standard_normal(n),200,2600)*(.25+.9*u**2),b_(116.4),.5);e=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(1500*2**(-2.2*u))/SR)*u*.6,b_(116.4),.22)
add(fx,boom(3.2,220,24,.9),b_(122),1.5);add(fx,rub(2.8),b_(122.1),1.7);add(fx,crash,b_(122),.8);add(fx,zap(.6),b_(122),.4)
add(fx,bell(88,1.6),b_(124),.5);add(fx,bell(88,1.4),b_(124.4),.42);add(fx,bell(88,1.4),b_(124.8),.4);add(fx,crowd(7.6,1),b_(124.2),.75)
add(fx,rub(.5),b_(130.5),.6);add(fx,pop(420),b_(130.6),.9);add(fx,pop(640),b_(131.95),.7)
t=T(.5);add(fx,np.sin(2*np.pi*(300*t+500*t*t))*np.exp(-t*5),b_(132.8),.2)
add(fx,pop(380),b_(135.7),.7);add(fx,pop(470),b_(136.45),.8);add(fx,pop(560),b_(138.05),.8)
add(fx,whoosh(.75,300,7000,.95),b_(142.2),.8)
# --- voices
def load(f,hp,d=1.0):
    v=np.load(f).astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=bp(v,hp,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max();return np.tanh(v*2.4)/np.tanh(2.4)
v=load('voice.npy',90);g=load('golem.npy',60);dl=int(.045*SR);g2=g.copy();g2[dl:]+=.22*g[:-dl]
en=np.maximum(np.abs(v),np.abs(g));k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');q=np.clip(en/.08,0,1);a=int(.14*SR);q=np.clip(np.convolve(q,np.ones(a)/a,'same')*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus=np.tanh(mus*1.1)/1.0;mus/=np.abs(mus).max();fx=np.tanh(fx*.85);fx/=np.abs(fx).max()
# drop music right after huge hits
gate=np.ones(N)
for b,d in((56,.35),(80,.45),(122,1.3)):
    i=int(b_(b)*SR);n=int(d*SR);gate[i:i+n]=np.minimum(gate[i:i+n],np.linspace(.15,1,n)**1.5)
out=(mus*gate[:,None])*(.50*(1-.55*q))[:,None]+fx*(.80*(1-.42*q))[:,None]+v[:,None]*.84+g2[:,None]*.80
out=np.tanh(out*1.05);out/=np.abs(out).max()/.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);m=q>.9;print('voice',rms((v*.84+g2*.8)[m]),'bed',rms((mus*.225+fx*.46)[m]))
