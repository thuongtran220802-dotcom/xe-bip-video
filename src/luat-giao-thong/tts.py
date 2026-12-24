# python3 tts.py <ep>  -> w/<ep>.wav + w/<ep>.json (giọng nhanh SPEED lần, tạo nhanh ngay từ đầu nên mượt, không tua)
import sys,json,importlib
from voice_smooth import *
from tts_common import V,nz
from script import EP
SPEED=1.2
ep=sys.argv[1];L=EP[ep];t=.15;out=[];buf=[]
try:V.update(getattr(importlib.import_module('sc_'+ep),'VOICES',{}))
except ImportError:pass
for i,(who,s,tag,gap) in enumerate(L):
    sid,sp,st=V[who];best=None
    for k in range(4):
        x,sr=raw(s,sid,sp*SPEED/2**(st/12));x=polish(lift(x,sr,st) if st else x,sr)
        h=hear(np.concatenate([x,np.zeros(sr*2,'f')]),sr);e=wer(nz(s),nz(h))
        if best is None or e<best[0]:best=(e,x,h)
        if e<.05:break
    e,x,h=best
    if e>.1:print(i,round(e,2),s,'=>',h,flush=True)
    out.append(dict(who=who,text=s,tag=tag,t=round(t,3),d=round(len(x)/sr-.08,3)));buf.append((t,x));t+=len(x)/sr-.06+gap*(.75 if gap<1 else 1)
y=np.zeros(int((t+.3)*sr),'f')
for a,x in buf:p=int(a*sr);y[p:p+len(x)]+=x
sf.write(f'w/{ep}.wav',y,sr);json.dump(dict(dur=t,lines=out),open(f'w/{ep}.json','w'),ensure_ascii=False);print('DUR',round(t,1))
