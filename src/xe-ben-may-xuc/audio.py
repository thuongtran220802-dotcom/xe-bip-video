import numpy as np, json, wave
from scipy.signal import lfilter
SR=44100
tm=json.load(open('timing.json')); total=sum(x['D'] for x in tm)
N=int(total*SR)+SR
voice=np.zeros(N,dtype=np.float32); sfx=np.zeros(N,dtype=np.float32)
rng=np.random.default_rng(1)
def put(buf,x,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*g
def env(n,a=0.01,r=0.05):
    e=np.ones(n); k=int(a*SR); e[:k]=np.linspace(0,1,k); k=int(r*SR); e[-k:]=np.minimum(e[-k:],np.linspace(1,0,k)); return e
def tone(f,d,g=0.3):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t))*env(len(t))*g
def siren(d):
    t=np.arange(int(d*SR))/SR
    f=850+250*np.sign(np.sin(2*np.pi*0.9*t))*0+ 250*np.sin(2*np.pi*0.9*t)
    ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+0.4*np.sin(2*ph))*0.18*env(len(t),0.1,0.2)
def whoosh(d):
    n=rng.standard_normal(int(d*SR)); y=lfilter([0.15],[1,-0.85],n)
    return y*env(len(y),0.3,0.4)*0.35
def ding(f=880):
    return np.concatenate([tone(f,0.25,0.25),tone(f*1.25,0.25,0.25),tone(f*1.5,0.5,0.25)])
def rumble(d):
    n=rng.standard_normal(int(d*SR)); y=lfilter([0.06],[1,-0.94],n)
    t=np.arange(len(y))/SR
    return y*(0.6+0.4*np.sin(2*np.pi*7*t))*env(len(y),0.2,0.3)*0.5
for sc,x in zip(__import__('script').SCENES,tm):
    lines=np.load(f"wav/{x['id']}.npy",allow_pickle=True)
    for ln,t in zip(lines,x['lt']): put(voice,ln.astype(np.float32)*0.9,x['start']+t)
    s=x['start'];lt=x['lt'];D=x['D'];i=x['id']
    if i=="hook": put(sfx,rumble(4.0),s+lt[-1]-1.2,0.8)
    if i=="digger": put(sfx,rumble(D-2),s+1,0.6)
    if i=="dump": put(sfx,rumble(5),s+lt[1]+1,0.6); put(sfx,whoosh(2.0),s+lt[1]+4.0,0.9)
    if i=="cheer": put(sfx,ding(),s+0.2)
    if i=="quiz1": put(sfx,ding(660),s+lt[1]+1.2,0.7); put(sfx,ding(740),s+lt[2]+3.0,0.7)
    if i=="quiz2":
        for k,tt in enumerate([lt[0]+3.4,lt[1]+3.4,lt[2]+4.2]): put(sfx,ding(660+k*80),s+tt,0.7)
    if i=="count":
        for k in range(1,6): put(sfx,tone(500+k*90,0.2,0.3),s+lt[k]+0.05)
    if i=="count2":
        for k in range(5): put(sfx,tone(500+k*90,0.2,0.3),s+lt[1]+1.0+k*1.5)
    if i=="build": put(sfx,rumble(D-3),s+1.5,0.5)
    if i=="bye": put(sfx,ding(990),s+lt[1]+0.1,0.8)
# music
bpm=104; beat=60/bpm
notes=[261.6,293.7,329.6,392.0,440.0,523.3]
mus=np.zeros(N,dtype=np.float32)
pat=[0,2,4,2,3,5,4,2, 1,3,5,3,2,4,3,1]
chords=[130.8,98.0,110.0,87.3]
t=0;k=0
while t<total:
    n=notes[pat[k%len(pat)]]
    put(mus,tone(n,beat*0.9,0.18),t)
    if k%4==0: put(mus,tone(chords[(k//4)%4],beat*3.8,0.25),t)
    t+=beat/1.0*0.5*2;k+=1
# duck music under voice
vm=np.convolve(np.abs(voice),np.ones(2205)/2205,mode='same')
duck=1-0.55*np.clip(vm*12,0,1)
mix=voice*1.0+sfx*0.9+mus*0.5*duck
mix=np.tanh(mix*1.1)*0.92
mix=mix[:int(total*SR)]
w=wave.open("audio.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print(total)
