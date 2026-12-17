import json, wave, sys, os
import numpy as np
from scipy.signal import lfilter
from scipy.ndimage import uniform_filter1d
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SCENES, ROOT, BPM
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
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t)*env(len(t))*g
def pluck(f,d,g,dec=5):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*dec)*env(len(t))*g
def whoosh(d=0.5):
    y=lfilter([0.15],[1,-0.85],rng.standard_normal(int(d*SR))); return y*env(len(y),0.2,0.3)*0.25
def hat(): 
    y=np.diff(rng.standard_normal(int(0.05*SR)),prepend=0); return y*np.exp(-np.arange(len(y))/SR*90)*0.05
def kick():
    t=np.arange(int(0.18*SR))/SR; return np.sin(2*np.pi*(110*t-200*t*t))*np.exp(-t*20)*0.22
def ding(): return np.concatenate([tone(988,0.09,0.16),tone(1319,0.32,0.16)*np.linspace(1,0,int(0.32*SR))])
for sc,x in zip(SCENES,tm):
    z=np.load(f"{OUT}/wav/{x['id']}.npz"); s=x['start']
    if sc["id"]!="hook": put(sfx,whoosh(),s-0.15)
    for k,(t,ln) in enumerate(zip(x['lt'],sc["lines"])):
        put(voice,z[f"l{k}"],s+t)
        if ln["vis"] is not None and k: put(sfx,ding(),s+t-0.05,0.55)
# nhạc nền nhẹ: 4 hợp âm lặp lại
beat=60/BPM
prog=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
t=0.0;k=0
while t<total:
    ch=prog[(k//8)%4]
    f=lambda semi: ROOT*2**(semi/12)
    put(mus,pluck(f(ch[[0,1,2,1,0,2,1,2][k%8]]),beat*1.4,0.12),t)
    if k%4==0: put(mus,pluck(f(ch[0])/2,beat*3.5,0.2,1.6),t)
    if k%2==0: put(mus,kick(),t,0.55)
    put(mus,hat(),t+beat/2)
    t+=beat; k+=1
duck=1-0.6*np.clip(uniform_filter1d(np.abs(voice),int(0.2*SR))*14,0,1)
mix=voice*1.1+sfx*0.7+mus*0.5*duck
mix=np.tanh(mix*1.1)*0.93
mix=mix[:int(total*SR)]; mix[-SR*2:]*=np.linspace(1,0,SR*2)
w=wave.open(OUT+"/audio.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
print(total)
