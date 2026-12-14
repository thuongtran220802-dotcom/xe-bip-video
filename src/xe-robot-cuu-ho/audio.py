import json, wave, sys, os
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SCENES
OUT=sys.argv[1]; SR=44100
tm=json.load(open(OUT+'/timing.json')); total=sum(x['D'] for x in tm); N=int(total*SR)+SR*2
voice=np.zeros(N,np.float32); sfx=np.zeros(N,np.float32); mus=np.zeros(N,np.float32)
rng=np.random.default_rng(3)
def put(b,x,t,g=1.0):
    i=max(0,int(t*SR)); j=min(N,i+len(x))
    if j>i: b[i:j]+=x[:j-i]*g
def env(n,a=0.01,r=0.06):
    e=np.ones(n); k=min(n,int(a*SR)); e[:k]=np.linspace(0,1,k); k=min(n,int(r*SR)); e[-k:]=np.minimum(e[-k:],np.linspace(1,0,k)); return e
def tone(f,d,g=0.3):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t))*env(len(t))*g
def pluck(f,d,g):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+0.4*np.sin(4*np.pi*f*t)*np.exp(-t*8)+0.15*np.sin(6*np.pi*f*t)*np.exp(-t*12))*np.exp(-t*4)*env(len(t))*g
def horn():
    a=tone(440,0.16,0.25)+tone(554,0.16,0.2); z=np.zeros(int(0.08*SR)); return np.concatenate([a,z,a])
def ding(f=880): return np.concatenate([tone(f,0.14,0.22),tone(f*1.25,0.14,0.22),tone(f*1.5,0.45,0.22)])
def meow(t):
    n=int(0.55*SR); x=np.arange(n)/SR; f=520+260*np.sin(np.pi*x/0.55); ph=2*np.pi*np.cumsum(f)/SR
    put(sfx,(np.sin(ph)+0.5*np.sin(2*ph)+0.25*np.sin(3*ph))*env(n,0.08,0.2)*0.13,t)
def buzz(): return np.concatenate([tone(220,0.18,0.25),tone(165,0.35,0.25)])
def tick(): return tone(1200,0.05,0.2)
def whoosh(d):
    y=lfilter([0.15],[1,-0.85],rng.standard_normal(int(d*SR))); return y*env(len(y),0.3,0.4)*0.3
def siren(d):
    t=np.arange(int(d*SR))/SR; f=850+250*np.sin(2*np.pi*0.9*t); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*0.09*env(len(t),0.2,0.5)
def kick():
    t=np.arange(int(0.18*SR))/SR; return np.sin(2*np.pi*(50+80*np.exp(-t*30))*t)*np.exp(-t*18)*0.5
def clap():
    y=rng.standard_normal(int(0.1*SR)); y=y-lfilter([0.3],[1,-0.7],y); return y*np.exp(-np.arange(len(y))/SR*40)*0.18
for sc,x in zip(SCENES,tm):
    z=np.load(f"{OUT}/wav/{x['id']}.npz"); s=x['start']; lt=x['lt']; ld=x['ld']; i=x['id']
    for k,t in enumerate(lt): put(voice,z[f"l{k}"],s+t)
    if i!="hook": put(sfx,whoosh(0.7),s-0.25,0.7)
    end=lambda k: s+lt[k]+ld[k]
    if i=="hook": put(sfx,horn(),s,0.8); put(sfx,ding(880),s+lt[2]-0.15); put(sfx,whoosh(0.8),s+lt[2]-0.4,1.2); meow(s+lt[1]+0.2)
    if i=="meet": put(sfx,ding(),s+lt[5]); put(sfx,ding(990),s+lt[6])
    if i=="transform":
        for k in range(1,6): put(sfx,ding(600+k*90),s+lt[k]-0.2,0.8); put(sfx,whoosh(0.6),s+lt[k],0.9)
        put(sfx,siren(2.0),s+lt[5]+ld[5]*0.5,0.8); put(sfx,ding(1180),s+lt[6]-0.25)
    if i=="cat":
        put(sfx,ding(),s,0.6); meow(s+lt[2]); meow(end(2)+0.3)
        for k in (6,7,8): put(sfx,tone(500+(k-6)*140,0.25,0.25),s+lt[k]-0.15)
        put(sfx,ding(),s+lt[11]-0.3); meow(end(11))
    if i=="catq": put(sfx,buzz(),s+lt[1]-0.35,0.7); put(sfx,ding(),s+lt[3]-0.25); put(sfx,ding(990),s+lt[4]-0.2,0.6)
    if i=="tow":
        put(sfx,ding(),s,0.6); put(sfx,tick(),s+lt[3]+ld[3]-0.3,2.0)
        for k in (4,6,8): put(sfx,whoosh(1.0),s+end(k)-s-0.4,1.2)
        put(sfx,horn(),s+lt[9]-0.1,0.6); put(sfx,ding(990),end(9))
    if i=="fall": put(sfx,ding(),s+lt[9]-0.25)
    if i=="call":
        for k,f in ((1,697),(2,697),(3,770)): put(sfx,tone(f,0.18,0.25)+tone(1209,0.18,0.2),s+lt[k]-0.2)
    if i=="amb": put(sfx,siren(4.5),s,0.9)
    if i=="steps":
        for k in (1,3,5): put(sfx,ding(760+k*30),s+lt[k]-0.15,0.7)
    if i=="joke": put(sfx,buzz(),s+lt[1]-0.3,0.7); put(sfx,ding(),end(4))
    if i=="game":
        for k in (1,2,3): put(sfx,tone(620+k*80,0.18,0.25),s+lt[k]-0.1)
        for q in (4,6,8,10):
            a=end(q)
            for j in range(int(s+lt[q+1]-a)): put(sfx,tick(),a+j+0.2)
            put(sfx,ding(),s+lt[q+1]-0.25,0.8)
    if i=="tf":
        for k,ok in [(2,1),(4,0),(6,0),(8,1)]: put(sfx,ding() if ok else buzz(),s+lt[k]-0.4,0.8)
    if i=="parents":
        for k in range(4): put(sfx,tone(660+k*60,0.18,0.2),s+lt[k])
    if i=="quiz":
        for k in (1,3,5): put(sfx,ding(),s+lt[k]-0.3,0.8)
    if i=="bye": put(sfx,whoosh(0.9),s+lt[1]+ld[1]*0.55,1.2); put(sfx,ding(990),s+lt[2],0.8); put(sfx,horn(),end(3)+0.2,0.8)
# music
beat=60/108
F={'C':261.63,'D':293.66,'E':329.63,'F':349.23,'G':392.0,'A':440.0,'B':493.88,'c':523.25,'d':587.33,'e':659.25}
phr=["EGcG AGEG FAdA GFEG","cBcG AcAF GABd cGcc"]
mel="".join(p.replace(" ","") for p in phr)
bass=[130.81,130.81,174.61,196.0,174.61,220.0,196.0,130.81]
t=0.0;k=0
songs=[(x['start']+x['lt'][1],x['start']+x['D']) for x in tm if x['id']=="song"]
while t<total:
    put(mus,pluck(F[mel[k%len(mel)]],beat*0.9,0.2),t)
    if k%2==0: put(mus,pluck(bass[(k//4)%8]*(1 if k%4==0 else 1.5),beat*1.6,0.22),t)
    if any(a<t<b for a,b in songs):
        put(sfx,kick() if k%2==0 else clap(),t,0.8)
    t+=beat*0.5 if False else beat; k+=1
win=int(0.15*SR)
env_v=np.convolve(np.abs(voice),np.ones(win)/win,mode='same') if False else None
from scipy.ndimage import uniform_filter1d
duck=1-0.62*np.clip(uniform_filter1d(np.abs(voice),win)*14,0,1)
mix=voice*1.05+sfx*0.8+mus*0.55*duck
mix=np.tanh(mix*1.1)*0.93
mix=mix[:int(total*SR)]
mix[-SR*2:]*=np.linspace(1,0,SR*2)
w=wave.open(OUT+"/audio.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print(total)
