import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Con này có tới ba trái tim!',.12,.92,1,'Con|1 này|1 có|1 tới|1 3|2 trái|1 tim!|1',[]),
('h2','Bạch tuộc đó! Máu nó còn màu xanh!',.18,.92,1,'Bạch|1 tuộc|1 đó!|1.7 Máu|1 nó|1 còn|1 màu|1 xanh!|1',[3]),
('h3','Lạ nhất nè! Hễ bơi, là một trái tim ngừng đập!',.22,.92,1,'Lạ|1 nhất|1 nè!|1.8 Hễ|1 bơi,|1.5 là|1 một|1 trái|1 tim|1 ngừng|1 đập!|1',[3,5]),
('f2','Nên nó khoái bò hơn bơi! Bạn thì sao? Bình luận nhé!',.22,.92,1,'Nên|1 nó|1 khoái|1 bò|1 hơn|1 bơi!|1.8 Bạn|1 thì|1 sao?|1.7 Bình|1 luận|1 nhé!|1',[6,9]),
('z1','Cảm ơn mọi người đã xem!',.24,.92,1,'Cảm|1 ơn|1 mọi|1 người|1 đã|1 xem!|1',[]),
('z2','Cho kênh xin một đăng ký, một lượt thích, và chia sẻ nha!',.16,.92,1,'Cho|1 kênh|1 xin|1 một|1 đăng|1 ký,|1.6 một|1 lượt|1 thích,|1.6 và|1 chia|1 sẻ|1 nha!|1',[6,9]),
]
sr=v.config.sample_rate;t=0;clips=[];cap=[];S={}
for k,x,gap,ls,p,c,br in L:
    a=np.concatenate([y.audio_float_array for y in v.synthesize(x,SynthesisConfig(length_scale=ls*p,noise_scale=.45,noise_w_scale=.5))])
    i=np.where(abs(a)>.006)[0];a=a[max(0,i[0]-900):i[-1]+900]
    if p!=1:a=resample(a,int(len(a)/p))
    a=a/np.sqrt((a**2).mean())*.12;t+=gap;s=t;d=len(a)/sr;t+=d;clips.append((k,s,a));S[k]=[round(s,3),round(s+d,3)]
    if not c: continue
    w=[y.rsplit('|',1) for y in c.split()];tot=sum(float(b) for _,b in w);q=s;pts=[]
    for y,b in w: pts.append([y,round(q,3)]);q+=float(b)/tot*(d-.05)
    B=[0]+br+[len(w)]
    for z in range(len(B)-1):
        g=pts[B[z]:B[z+1]];e=pts[B[z+1]][1] if B[z+1]<len(w) else s+d+.25
        cap.append({'a':g[0][1],'b':round(e,3),'w':g})
END=np.ceil((t+.7)*2)/2;N=int(END*sr);mix=np.zeros(N+sr);kid=np.zeros(N+sr)
for k,s,a in clips:
    j=int(s*sr);(kid if k=='k1' else mix)[j:j+len(a)]+=a
np.save('voice.npy',mix[:N]);np.save('kid.npy',kid[:N]);F=int(END*30)
env=lambda m:[round(float(x),2) for x in np.clip(np.array([np.sqrt((m[int(i/30*sr):int((i+1.6)/30*sr)]**2).mean()) for i in range(F)])/.16,0,1)]
open('data.js','w').write('export const ENV='+json.dumps(env(mix))+';\nexport const KEN='+json.dumps(env(kid))+';\nexport const CAP='+json.dumps(cap,ensure_ascii=False)+';\nexport const S='+json.dumps(S)+';\nexport const END='+str(END)+';')
json.dump({'S':S,'END':float(END)},open('t.json','w'))
print(END);print(S)
