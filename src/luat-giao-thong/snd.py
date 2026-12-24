import sys,json,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
ep=sys.argv[1];J=json.load(open(f'w/{ep}.json'));L=J['lines'];y,sr=sf.read(f'w/{ep}.wav',dtype='f');N=len(y);R=np.random.default_rng(2)
st=[max(0,l['t']-.12) if i else 0 for i,l in enumerate(L)]+[J['dur']];at={l['tag']:(st[i],st[i+1]-st[i]) for i,l in enumerate(L)}
fx=np.zeros(N,'f')
def T(d):return np.arange(int(d*sr))/sr
def put(t,x,v=1):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x)]+=(x*v).astype('f')
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def sw(f0,f1,d,k=6):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-k*t/d*.5)*np.minimum(1,t*200)
def pop():return sw(420,1100,.09)
def ding(f=1318,d=.7):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-9*t))*np.exp(-6*t)
def whoosh(d=.35,a=400,b=3000):t=T(d);return bp(R.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2*1.3
def boing():t=T(.5);return np.sin(2*np.pi*(180*t+18*np.sin(2*np.pi*9*t)*np.exp(-4*t)))*np.exp(-6*t)
def shutter():x=R.normal(size=int(.05*sr))*np.exp(-T(.05)*70);return np.concatenate([x,np.zeros(int(.05*sr)),x*.8])
def thud():return sw(160,45,.4,8)*1.3
def buzz(d=.35,f=140):t=T(d);return np.sign(np.sin(2*np.pi*f*t))*.35*np.minimum(1,(d-t)*30)
def beep(f=1900,d=.12):t=T(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t,d-t)*200)
def horn(d=.8):t=T(d);e=np.minimum(1,np.minimum(t*20,(d-t)*8));return sum(np.sign(np.sin(2*np.pi*f*t)) for f in(311,370))*.3*e
def motor(d,f0,f1):t=T(d);f=np.linspace(f0,f1,len(t));p=2*np.pi*np.cumsum(f)/sr;return bp((np.sign(np.sin(p))*.5+R.normal(size=len(t))*.25)*(1+.4*np.sin(p/2)),70,900)*np.minimum(1,np.minimum(t*8,(d-t)*8))
def coin():return np.concatenate([beep(988,.07),beep(1319,.3)*np.exp(-T(.3)*9)])
def up():return np.concatenate([beep(f,.09) for f in(523,659,784,1047)])
def down():return np.concatenate([sw(f,f*.94,.2,3) for f in(392,370,349,294)])
def A(tag,dt,x,v):put(at[tag][0]+dt,x,v)
for i,s in enumerate(st[1:-1]):put(s-.08,whoosh(.3),.16)
if ep=='den':
    for k in range(5):A('hook',.2+k*.45,whoosh(.2,300,1400),.25)
    A('hook',.5,pop(),.3);A('ride',0,motor(at['ride'][1],90,170),.28);A('ride',.25,pop(),.3);A('yellow',0,motor(at['yellow'][1],160,110),.22);A('yellow',.5,ding(880),.22)
    A('stop',0,bp(R.normal(size=int(.5*sr)),1800,3200)*np.exp(-T(.5)*5),.35);A('stop',1.5,pop(),.3)
    A('rule',.25,buzz(),.18);A('rule',1.3,ding(1318),.22);A('rule',2.5,ding(1568),.22)
    for k in range(3):A('sneak',2.3+k*.45,boing(),.18)
    A('camera',1.5,whoosh(.35),.3);[A('camera',2.3+k*.75,shutter(),.4) for k in range(3)]
    A('fine',.05,thud(),.5);[A('fine',1.2+k*.16,coin(),.12) for k in range(6)]
    [A('tea',.1+k*.1,sw(500+k*35,900+k*35,.06),.16) for k in range(19)];A('tea',1.3,pop(),.3)
    A('lic1',1.3,buzz(.4,110),.25);d=at['lic2'][1];[A('lic2',d*q,buzz(.3,130-20*i),.25) for i,q in enumerate((.72,.8,.88))]
    A('lic3',.05,down(),.3);A('exam',at['exam'][1]*.62,ding(),.22);[A('heal',.8+k*at['heal'][1]*.05,sw(600+k*50,800+k*50,.06),.15) for k in range(12)];A('heal',at['heal'][1]*.72,up(),.22)
    d=at['wait'][1];[A('wait',d-3+k,beep(1000,.09),.14) for k in range(2)];A('wait',d-1.7,horn(1.1),.4);A('wait',d-1.55,whoosh(1.3,60,1600),.9);A('truck',0,whoosh(.9,60,700),.5)
    for k in range(5):
        A('heart',.3+k*.967,sw(90,50,.16),.6);A('heart',.5+k*.967,sw(80,45,.16),.45)
    d=at['green'][1];A('green',.05,ding(1568),.25);A('green',d*.7,motor(d*.3,90,180),.28)
    [A('date2',1.2+k*.18,pop(),.25) for k in range(4)];A('cta',.05,up(),.2);A('cta',2.6,pop(),.3)
elif ep=='bia':
    A('hook',.05,boing(),.3);A('hook',.8,pop(),.3);[A('walk',.3+k*.6,boing(),.13) for k in range(5)]
    [A('pole',.2+k*.39,beep(2600,.02),.25) for k in range(10)];[A('sit',1.05+k*.5,motor(.35,60,35),.5) for k in range(3)]
    A('strike',.02,horn(.35),.2);A('strike',.1,thud(),.4);A('tiny',.1,sw(700,1500,.25),.2);A('law',.05,thud(),.4);A('law',2.6,thud(),.5)
    for i,n in enumerate(('lv1','lv2','lv3')):A(n,.03,thud(),.45);[A(n,.3+k*.16,beep(1900,.09),.12) for k in range(3)];A(n,at[n][1]*(.5 if i<2 else .45),buzz(.35,150-30*i),.22)
    A('ask',.05,sw(400,900,.2),.2);A('feet',.03,down(),.28);[A('candy',.2+k*.3,pop(),.18) for k in range(6)]
    A('refuse',.1,boing(),.2);A('refuse2',.05,thud(),.45);A('refuse2',at['refuse2'][1]*.6,buzz(.35,95),.22);[A('sleep',.2+k*.7,sw(300,180,.5,2),.12) for k in range(3)];A('morning',.05,ding(1568),.2);[A('morning',1.7+k*.22,beep(1900,.12),.18) for k in range(4)]
    A('meter',.3,whoosh(1.2,600,2500),.3);[A('meter',1.4+k*.22,beep(1900,.12),.2) for k in range(5)]
    [A('alley',.3+k*.4,pop(),.16) for k in range(5)];A('tree',.05,bp(R.normal(size=int(.5*sr)),1800,3200)*np.exp(-T(.5)*5),.35);A('tree',1.4,thud(),.4)
    [A('heart',.4+k*.95,sw(90,50,.16),.5) for k in range(5)];A('call',1.4,ding(),.2);[A('call',.2+k*.3,beep(1200,.1),.08) for k in range(3)]
    d=at['bye'][1];A('bye',d*.45,motor(d*.55,70,150),.28);[A('options',at['options'][1]*q,pop(),.35) for q in(.2,.36,.56)];A('cta',.05,up(),.2);A('cta',2.6,pop(),.3)
else:
    import importlib,types;Mo=importlib.import_module('sc_'+ep);Mo.sfx(types.SimpleNamespace(**globals()))
# nhạc nền: gảy vui, nhịp 116, tự viết
bpm=116 if ep=='den' else 104;b=60/bpm;m=np.zeros(N+sr*3,'f')
def pl(f,d=.5):t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-6*t)+.25*np.sin(6*np.pi*f*t)*np.exp(-10*t))*np.exp(-7*t)*np.minimum(1,t*400)
f=lambda n:440*2**((n-69)/12)
CH=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)] if ep=='den' else [(57,60,64),(62,65,69),(64,68,71),(57,60,64)]
ME=[[76,79,81,79],[76,72,74,76],[77,81,79,77],[74,79,83,79]] if ep=='den' else [[69,72,76,72],[74,77,76,74],[76,71,74,72],[69,64,69,0]]
soft=[at[q] for q in({'den':('heart',),'bia':('heart','mom')}.get(ep) or getattr(Mo,'SOFT',()))]
i=0;t0=0
def ad(t,x,v):k=int(t*sr);m[k:k+len(x)]+=(x[:max(0,len(m)-k)]*v).astype('f')
while t0<J['dur']:
    bar=i//4;c=CH[bar%4];q=any(a-.1<t0<a+d for a,d in soft)
    if q:
        if i%2==0:ad(t0,pl(f(c[(i//2)%3]),1.4),.5)
    else:
        if i%2==0:ad(t0,pl(f(c[0]-24 if i%4==0 else c[2]-24),.4),1.0);ad(t0,sw(120,50,.13),.6)
        else:ad(t0,bp(R.normal(size=int(.09*sr)),1500,6000)*np.exp(-T(.09)*45),.45)
        for n in c:ad(t0+b/2,pl(f(n),.22),.3)
        n=ME[bar%4][i%4]
        if n and (bar//4)%2==0 or i%2==0 and n:ad(t0,pl(f(n),.45),.42)
        ad(t0+b/2,bp(R.normal(size=int(.03*sr)),6000,12000)*np.exp(-T(.03)*90),.22)
    t0+=b;i+=1
m=m[:N];m/=np.abs(m).max();e=np.convolve(np.abs(y),np.ones(sr//5)/(sr//5),'same');duck=1/(1+e*9)
fade=np.minimum(1,(N-np.arange(N))/sr/1.0)
mix_=y*1.0+fx*.55+m*.2*duck*fade
sf.write(f'w/{ep}_mix.wav',np.clip(mix_,-1,1)*.95,sr)
