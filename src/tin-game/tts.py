# python3 tts.py <ep>  -> w/<ep>.wav + w/<ep>.json. SAY: chữ viết -> cách đọc. SHOW trong sc_/script: chữ đọc -> chữ hiện phụ đề
import sys,json,os,hashlib
from voice_smooth import *
from tts_common import nz
from script import EP,SHOW
SPEED=1.2
INTRO,FAST=4,1.5  # số câu mở đầu đọc nhanh, liền mạch (người dùng yêu cầu 24/12/2026)
V={'teo':(8,1.15,2.5),'nu':(1,1.05,1),'bam':(7,1.08,1)}
SAY=[('Roblox','Rô-blốc'),('Robux','Rô-bấc'),('robot','rô bốt'),('AI','trí tuệ nhân tạo')]
ep=sys.argv[1];L=EP[ep];t=.15;out=[];buf=[]
import re
def lang(x,sr):  # khoảng lặng dài nhất giữa câu (giây)
    h=int(.02*sr);r=np.array([np.sqrt((x[k:k+h]**2).mean()) for k in range(int(.05*sr),len(x)-int(.12*sr),h)])<.01;m=c=0
    for v in r:c=c+1 if v else 0;m=max(m,c)
    return m*.02
def rep(s,m):
    for a,b in m:s=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',b,s)
    return s
def num(s):return nz(rep(s.replace('%',' phần trăm').replace('Roblox','rô blốc').replace('roblox','rô blốc').replace('-',' '),[(a,b.replace('%',' phần trăm')) for a,b in SHOW]))
for i,(who,s,tag,gap) in enumerate(L):
    sid,sp,st=V[who];SP=FAST*(.84 if who=='teo' else .95 if who=='bam' else 1) if i<INTRO else SPEED;best=None;q=rep(s,SAY);assert not re.search('robot|roblox|robux',q,re.I)
    ck=f'w/c_{hashlib.md5(f"{q}{V[who]}{SP}{'c' if i<INTRO else ''}".encode()).hexdigest()}.npz'
    for k in range(0 if os.path.exists(ck) else 3 if i>=INTRO else 8):
        x,sr=raw(q,sid,sp*SP/2**(st/12),20 if i>=INTRO else 32);x=polish(lift(x,sr,st) if st else x,sr)
        h_=hear(np.concatenate([x,np.zeros(sr*2,'f')]),sr);e=wer(num(q),num(h_))
        sc=e+(3*max(0,lang(x,sr)-.1)+.1*len(x)/sr+max(0,len(q.replace('-',' ').split())/(len(x)/sr)-5.9) if i<INTRO else 0)
        if best is None or sc<best[3]:best=(e,x,h_,sc)
        if e<.12 and i>=INTRO:break
    if best is None:z=np.load(ck);x,sr,e,h_=z['x'],int(z['sr']),float(z['e']),str(z['h'])
    else:e,x,h_,_=best;np.savez(ck,x=x,sr=sr,e=e,h=h_)
    if e>.15:print(i,round(e,2),q,'=>',h_,flush=True)
    out.append(dict(who=who,text=rep(s,SHOW),tag=tag,t=round(t,3),d=round(len(x)/sr-.08,3)));buf.append((t,x));t+=len(x)/sr-.06+gap
y=np.zeros(int((t+.3)*sr),'f')
for a,x in buf:p=int(a*sr);y[p:p+len(x)]+=x
sf.write(f'w/{ep}.wav',y,sr);json.dump(dict(dur=t,lines=out),open(f'w/{ep}.json','w'),ensure_ascii=False);print('DUR',round(t,1),'câu',len(L))
