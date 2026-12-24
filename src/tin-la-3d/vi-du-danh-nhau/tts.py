import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key, text, start, length_scale, pitch, caption
L=[
('h1','Nhỏ xíu đấu khổng lồ, ai thắng?',.12,.92,1,'Nhỏ|1 xíu|1 đấu|1 khổng|1 lồ,|1.5 ai|1 thắng?|1',[5]),
('h2','Rồng Nhí, gặp Trùm Đá!',2.35,.95,1,'Rồng|1 Nhí|1.5 gặp|1 Trùm|1 Đá!|1',[]),
('a1','Hắn cao gấp ba, nhưng có một điểm yếu!',4.35,.95,1,'Hắn|1 cao|1 gấp|1 3,|1.6 nhưng|1 có|1 một|1 điểm|1 yếu!|1',[4]),
('a2','Đấu!',9.17,1.25,1,'',[]),
('b1','Mười cú đấm liên hoàn!',12.5,1.08,1,'10|1 cú|1 đấm|1 liên|1 hoàn!|1',[]),
('g1','Ngứa quá đi!',16.0,1.15,.66,'',[]),
('b2','Hắn chỉ thấy ngứa thôi sao?',17.75,.95,1,'Hắn|1 chỉ|1 thấy|1 ngứa|1 thôi|1 sao?|1',[]),
('c1','Né đẹp quá!',21.5,1.2,1,'Né|1 đẹp|1 quá!|1',[]),
('c2','Bay xuyên ba bức tường luôn!',24.2,.95,1,'Bay|1 xuyên|1 3|1 bức|1 tường|1 luôn!|1',[]),
('d1','Chỉ còn một phần trăm máu.',26.7,1.0,1,'Chỉ|1 còn|1 1%|3 máu…|1',[]),
('d2','Hết rồi sao?',29.1,1.05,1,'Hết|1 rồi|1 sao?|1',[]),
('e1','Chưa đâu!',33.8,1.15,1,'Chưa|1 đâu!|1',[]),
('e2','Rồng Nhí, hóa siêu rồng!',35.9,1.18,1,'Rồng|1 Nhí|1.4 hóa|1 siêu|1 rồng!|1',[]),
('f1','Điểm yếu ở sau lưng!',41.4,1.08,1,'Điểm|1 yếu|1 ở|1 sau|1 lưng!|1',[]),
('f2','Móc hàm!',44.25,1.4,1,'Móc|1 hàm!|1',[]),
('f3','Cú đá sao băng!',46.5,1.22,1,'Cú|1 đá|1 sao|1 băng!|1',[]),
('k1','Hạ gục!',51.85,1.4,1,'Hạ|1 gục!|1',[]),
('g2','Đấu lại đi!',55.05,.95,1.42,'',[]),
('z1','Bạn theo phe Rồng, hay phe Đá?',56.6,1.08,1,'Bạn|1 theo|1 phe|1 Rồng,|1.5 hay|1 phe|1 Đá?|1',[4]),
]
sr=v.config.sample_rate;N=60*sr;mix=np.zeros(N+sr*3);gol=np.zeros(N+sr*3);cap=[];out={}
for k,t,s,ls,p,c,br in L:
    a=np.concatenate([x.audio_float_array for x in v.synthesize(t,SynthesisConfig(length_scale=ls*p,noise_scale=.45,noise_w_scale=.5))])
    i=np.where(abs(a)>.006)[0];a=a[max(0,i[0]-700):i[-1]+900]
    if p!=1: a=resample(a,int(len(a)/p))
    np.save(f'v_{k}.npy',a.astype(np.float32));a=a/np.sqrt((a**2).mean())*.12;j=int(s*sr);d=len(a)/sr;out[k]=(s,round(s+d,2))
    (gol if k[0]=='g' else mix)[j:j+len(a)]+=a
    if not c: continue
    w=[x.rsplit('|',1) for x in c.split()];tot=sum(float(b) for _,b in w);q=s;pts=[]
    for x,b in w: pts.append([x,round(q,3)]);q+=float(b)/tot*(d-.05)
    B=[0]+br+[len(w)]
    for z in range(len(B)-1):
        g=pts[B[z]:B[z+1]];e=pts[B[z+1]][1] if B[z+1]<len(w) else s+d+.3
        cap.append({'a':g[0][1],'b':round(e,3),'w':g})
print(out);ks=list(out)
for a,b in zip(ks,ks[1:]):
    if out[a][1]>out[b][0]: print('OVERLAP',a,b)
np.save('voice.npy',mix[:N]);np.save('golem.npy',gol[:N])
env=lambda m:[round(float(x),2) for x in np.clip(np.array([np.sqrt((m[int(i/30*sr):int((i+1.6)/30*sr)]**2).mean()) for i in range(1800)])/.16,0,1)]
open('data.js','w').write('export const ENV='+json.dumps(env(mix))+';\nexport const GEN='+json.dumps(env(gol))+';\nexport const CAP='+json.dumps(cap,ensure_ascii=False)+';')
