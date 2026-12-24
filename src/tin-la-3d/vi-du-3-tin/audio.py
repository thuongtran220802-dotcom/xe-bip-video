import numpy as np, wave
from scipy.signal import butter,sosfilt,resample_poly
SR=44100;N=30*SR;rg=np.random.default_rng(5)
T=lambda d:np.arange(int(d*SR))/SR
mid=lambda m:440*2**((m-69)/12)
def bp(x,lo,hi):
    if lo and hi: s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(2,lo,'high',fs=SR,output='sos')
    else: s=butter(2,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
mus=np.zeros((N+SR*3,2));fx=np.zeros((N+SR*3,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def pluck(m,d=.35,w=.3):
    t=T(d);f=mid(m);x=np.sign(np.sin(2*np.pi*f*t)-w)*.35+np.sin(2*np.pi*f*t)*.6+.25*np.sin(4*np.pi*f*t)*np.exp(-t*14);return x*np.exp(-t*9)*np.minimum(1,t*400)
def bell(m,d=1.1):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*9)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4.5)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9))*np.minimum(1,t*900)
def bass(m,d):
    t=T(d);f=mid(m);x=sum(np.sin(2*np.pi*f*k*t)/k for k in(1,2,3,4));return np.tanh(x*1.2)*np.exp(-t*3.5)*np.minimum(1,t*300)*np.minimum(1,(d-t)*80)
kt=T(.28);kick=np.sin(2*np.pi*(48*kt+90/28*(1-np.exp(-28*kt))))*np.exp(-kt*13)
nt=T(.2);clap=bp(rg.standard_normal(len(nt)),900,5200)*(np.exp(-nt*26)+.6*np.exp(-np.abs(nt-.013)*300))
ht=T(.06);hat=bp(rg.standard_normal(len(ht)),7500,None)*np.exp(-ht*75)
jt=T(.16);jing=sum(np.sin(2*np.pi*f*jt+rg.random()*6) for f in(5210,6130,7050,8240,9480))*np.exp(-jt*26)*.2+bp(rg.standard_normal(len(jt)),6000,None)*np.exp(-jt*40)*.35
B=30/64;bar=B*4
ch=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
mel=[[(0,76),(1,79),(1.5,77),(2,76),(3,72)],[(0,74),(.5,74),(1.5,79),(2.5,71),(3,74)],[(0,72),(1,76),(1.5,81),(2,79),(3,76)],[(0,77),(.5,76),(1,72),(2,74),(3,79)]]
for b in range(16):
    t0=b*bar;ro,cd=ch[b%4]
    space=9.8<=t0+.6<18.1;box=22.0<=t0+.2<26.0;last=b==15
    for q in range(4):
        tt=t0+q*B
        if last and q>1: break
        if not box:
            add(mus,kick,tt,.9 if not(space and b%4==0) else .5)
            if q%2: add(mus,clap,tt,.42)
            add(mus,hat,tt+B/2,.32,.3)
            for e in(0,.5): add(mus,bass(ro+(12 if e and q%2 else 0)-12,B*.46),tt+e*B,.3)
        else: add(mus,kick,tt,.35 if q%2==0 else 0)
        if not space:
            for e in(0,.5): add(mus,jing,tt+e*B,.34 if e==0 else .2,-.35)
        else:
            for e in range(4): add(mus,pluck(cd[(q+e)%3]+12+(12 if e==3 else 0),.2,.6),tt+e*B/4,.12,np.sin(q*4+e)*.7)
        if not box:
            for m in cd: add(mus,pluck(m,.22),tt+B/2,.12,(m-64)/20)
    if last:
        for m in(48,60,64,67,72,76,84): add(mus,bell(m,2.2) if m>55 else pluck(m,.8),t0,.22)
        continue
    for (p,m) in mel[b%4]:
        if box: add(mus,bell(m+12,1.0),t0+p*B,.2,.2)
        else: add(mus,bell(m+(12 if b%8>=4 else 0),.8),t0+p*B,.17,.15);add(mus,pluck(m,.3,.1),t0+p*B,.10,-.15)
# --- effects
def whoosh(d=.5,a=400,z=5000,up=.6):
    n=int(d*SR);x=rg.standard_normal(n);o=np.zeros(n);K=12
    for k in range(K):
        c=a*(z/a)**(k/(K-1));w=np.exp(-((np.linspace(0,1,n)-k/(K-1))*K/1.6)**2);o+=bp(x,c*.7,min(c*1.5,20000))*w
    e=np.linspace(0,1,n);return o*np.where(e<up,(e/up)**1.6,((1-e)/(1-up))**1.3)
def pop(f=520):
    t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)*np.minimum(1,t*600)
def ding(m=88,d=1.0): return bell(m,d)
for c in(3.5,9.8,18.1,26.6): add(fx,whoosh(.55),c-.32,.75);add(fx,pop(260),c+.12,.7)
for f in(7.1,15.3,22.3): add(fx,whoosh(.3,900,7000,.3),f-.06,.45)
for i,t in enumerate((0,.18)): add(fx,pop(380+i*160),t,.8)
add(fx,whoosh(1.7,500,2600,.5),1.75,.5,-.1)
for i in range(16): add(fx,jing,1.8+i*.1,.55,-1+i/8)
for t in(3.65,9.95,18.25): add(fx,pop(330),t+.02,.7);add(fx,ding(84,.7),t+.12,.2)
add(fx,pop(500),5.5,.8);add(fx,ding(91,.9),5.55,.18)
n=int(2.6*SR);w=bp(rg.standard_normal(n),500,3200)*np.linspace(.4,1,n)*(1+.25*np.sin(2*np.pi*3*np.arange(n)/SR));w[-3000:]*=np.linspace(1,0,3000);w[:3000]*=np.linspace(0,1,3000);add(fx,w,7.15,.16)
def ticks(a,b,n,f0,f1,pw=1):
    for i in range(n):
        u=i/(n-1);t=T(.035);f=f0*(f1/f0)**u;add(fx,np.sin(2*np.pi*f*t)*np.exp(-t*120),a+(b-a)*u**pw,.3)
ticks(7.35,8.95,26,700,1500,1.3);add(fx,ding(88),9.0,.24)
n=int(2.8*SR);r=bp(rg.standard_normal(n),None,220)*2.2+bp(rg.standard_normal(n),300,1200)*.35;e=np.linspace(0,1,n);r*=np.minimum(1,e*9)*(1-e)**1.4;add(fx,r,10.0,.55)
for t in(10.05,10.43,10.81): add(fx,whoosh(.8,200,2400,.3),t,.4,(t-10.43)*1.5)
ticks(11.3,13.4,44,500,2200,.72);add(fx,ding(84,1.4),13.42,.26);add(fx,ding(91,1.4),13.5,.22);add(fx,pop(420),13.78,.7)
# shock sting
t=T(.7);add(fx,(np.sin(2*np.pi*(180*t+260*t*t)+3*np.sin(2*np.pi*9*t))*np.exp(-t*4)),16.0,.32);add(fx,pop(300),16.18,.9);add(fx,kick,16.18,.9)
for t0 in(19.1,20.05,21.0,21.95):
    t=T(.9);add(fx,np.sin(2*np.pi*1180*t)*np.exp(-t*6)*np.minimum(1,t*300),t0,.2);add(fx,np.sin(2*np.pi*1180*t)*np.exp(-t*7),t0+.28,.06,.6)
for i in range(38): add(fx,jing,18.35+i*.105,.32,np.sin(i*.4)*.6)
add(fx,pop(470),20.2,.8)
add(fx,pop(560),22.52,.8)
for t0 in(22.75,23.45):
    t=T(.55);am=.5+.5*np.sign(np.sin(2*np.pi*22*t));add(fx,(np.sin(2*np.pi*1040*t)+np.sin(2*np.pi*1310*t)+.4*np.sin(2*np.pi*2620*t))*am*np.minimum(1,(.55-t)*30)*np.minimum(1,t*200),t0,.085)
add(fx,pop(200),24.12,.9);add(fx,pop(420),24.27,.9)
add(fx,kick,25.52,1.1);add(fx,ding(79,1.0),25.52,.25)
for i,m in enumerate((72,76,79,84)): add(fx,bell(m,1.2),26.68+i*.09,.26)
add(fx,pop(520),28.12,.9);add(fx,ding(88,1),28.15,.2)
# --- voice + duck
v=np.load('voice.npy').astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)))
v=bp(v,90,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max();v=np.tanh(v*2.4)/np.tanh(2.4)
en=np.abs(v);k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');g=np.clip(en/.08,0,1);a=int(.16*SR);g=np.convolve(g,np.ones(a)/a,'same');g=np.clip(g*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus/=np.abs(mus).max();fx/=np.abs(fx).max()*1.0
mus=np.tanh(mus*1.6)
out=mus*(.60*(1-.55*g))[:,None]+fx*(.66*(1-.35*g))[:,None]+v[:,None]*.80
f=int(.25*SR);out[-f:]*=np.linspace(1,0,f)[:,None]
out=np.tanh(out*1.05);out/=np.abs(out).max()/.92
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
m=g>.9;print('voice',rms(v[m]*.8),'bed under voice',rms((mus*(.5*.38)+fx*(.62*.6))[m]))
