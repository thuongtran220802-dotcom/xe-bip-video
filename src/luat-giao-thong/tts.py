# python3 tts.py <ep>  -> w/<ep>.wav + w/<ep>.json (giọng đọc nhanh SPEED lần)
import sys,json,subprocess,os,unicodedata
from voice import *
from script import EP
SPEED=1.2
# giọng: (speaker, tốc độ gốc, nâng cao độ theo nửa cung)
V={'co':(2,1.18,0),'teo':(8,1.15,2.5),'nu':(1,1.05,1),'xe':(7,1.05,-.5)}
N=dict(zip('một hai ba bốn năm sáu bảy tám chín mười'.split(),range(1,11)))
def nz(x):
    x=' '.join(words(x))
    for a,b in (('hai mươi hai','22'),('hai mươi bốn','24'),('mười hai','12'),('hai trăm','200')):x=x.replace(a,b)
    return ' '.join(str(N.get(w,w)) for w in x.split()).replace('tý','tí')
def af(x,sr,f):
    sf.write('w/a.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','w/a.wav','-af',f,'w/b.wav'],check=True);return sf.read('w/b.wav',dtype='f')[0]
os.makedirs('w',exist_ok=True)
import importlib
ep=sys.argv[1];L=EP[ep];t=.15;out=[];buf=[]
try:V.update(getattr(importlib.import_module('sc_'+ep),'VOICES',{}))
except ImportError:pass
for i,(who,s,tag,gap) in enumerate(L):
    sid,sp,st=V[who];best=None
    for k in range(5):
        x,sr=say(s,sid,sp,12);h=hear(np.concatenate([x,np.zeros(sr*2,'f')]),sr);e=wer(nz(s),nz(h))
        if best is None or e<best[0]:best=(e,x,h)
        if e<.09:break
    e,x,h=best
    if e>.1:print(i,round(e,2),s,'=>',h,flush=True)
    k=2**(st/12);x=af(x,sr,f'asetrate={int(sr*k)},aresample={sr},atempo={SPEED/k}');x=x*(.13/np.sqrt((x[abs(x)>.01]**2).mean()))
    out.append(dict(who=who,text=s,tag=tag,t=round(t,3),d=round(len(x)/sr,3)));buf.append((t,x));t+=len(x)/sr+gap*(.75 if gap<1 else 1)
y=np.zeros(int(t*sr)+1,'f')
for a,x in buf:y[int(a*sr):int(a*sr)+len(x)]+=x
sf.write(f'w/{ep}.wav',y,sr);json.dump(dict(dur=t,lines=out),open(f'w/{ep}.json','w'),ensure_ascii=False);print('DUR',round(t,1))
