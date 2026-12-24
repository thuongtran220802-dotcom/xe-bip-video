# python3 revoice.py <ep>: thu lại giọng khớp đúng thời lượng từng câu trong w/<ep>.json (giữ nguyên hình)
import sys,json
from voice_smooth import *
import tts_common as K
ep=sys.argv[1];J=json.load(open(f'w/{ep}.json'));L=J['lines'];y=None
for i,l in enumerate(L):
    sid,sp,st=K.V[l['who']];tgt=l['d'];end=(L[i+1]['t'] if i+1<len(L) else J['dur']-.3)-l['t'];v=sp*1.2;best=None
    for k in range(4):
        x,sr=raw(l['text'],sid,v/2**(st/12));x=polish(lift(x,sr,st) if st else x,sr);d=len(x)/sr-.08;h=hear(np.concatenate([x,np.zeros(sr*2,'f')]),sr);e=wer(K.nz(l['text']),K.nz(h));r=d/tgt;c=e+abs(r-1)*1.5
        if best is None or c<best[0]:best=(c,x,r,e,h)
        if e<.09 and abs(r-1)<.05:break
        v=min(max(v*min(1.15,max(.87,r)),.9),1.75)
    c,x,r,e,h=best
    if len(x)/sr>end+.05:x=af(x,sr,f'rubberband=tempo={min(len(x)/sr/end,1.1)}:pitchq=quality')
    print(i,l['who'],'sai %.2f'%e,'lệch %.2f'%r,h if e>.1 else '',flush=True)
    if y is None:y=np.zeros(int(J['dur']*sr)+1,'f')
    p=int(l['t']*sr);x=x[:len(y)-p];y[p:p+len(x)]+=x
sf.write(f'w/{ep}.wav',y,sr);print('XONG')
