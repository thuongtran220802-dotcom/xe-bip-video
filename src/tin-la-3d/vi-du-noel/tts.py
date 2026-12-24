import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Ông già Nô en đang bay, và ra đa quân đội dõi theo từng phút!',.15,.92,1,'Ông|1 già|1 Noel|2 đang|1 bay,|1.8 và|1 radar|2 quân|1 đội|1 dõi|1 theo|1 từng|1 phút!|1',[5,9]),
('h2','Chuyện thật đó! Họ làm suốt bảy mươi mốt năm rồi!',.24,.92,1,'Chuyện|1 thật|1 đó!|1.8 Họ|1 làm|1 suốt|1 71|3 năm|1 rồi!|1',[3]),
('h3','Tất cả bắt đầu từ một em bé gọi nhầm số, năm một chín năm lăm!',.3,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 em|1 bé|1 gọi|1 nhầm|1 số,|2 năm|1 1955!|4',[5,8,11]),
('a2','Em bé muốn gọi ông già Nô en, mà đảo nhầm hai con số!',.42,.92,1,'Em|1 bé|1 muốn|1 gọi|1 ông|1 già|1 Noel,|2.6 mà|1 đảo|1 nhầm|1 hai|1 con|1 số!|1',[4,7]),
('a3','Chuông reo ngay trên bàn một đại tá không quân!',.42,.92,1,'Chuông|1 reo|1 ngay|1 trên|1 bàn|1 một|1 đại|1 tá|1 không|1 quân!|1',[5]),
('a4','Chỗ này chuyên canh máy bay địch, thời chiến tranh lạnh!',.2,.92,1,'Chỗ|1 này|1 chuyên|1 canh|1 máy|1 bay|1 địch,|1.7 thời|1 Chiến|1 tranh|1 Lạnh!|1',[4,7]),
('k1','Có phải ông già Nô en không ạ?',.55,.95,1.36,'',[]),
('a5','Đại tá tưởng ai chọc mình!',.45,.92,1,'Đại|1 tá|1 tưởng|1 ai|1 chọc|1 mình!|1',[]),
('b1','Rồi lính của ông vẽ đùa cỗ xe tuần lộc, lên bản đồ theo dõi máy bay!',.42,.92,1,'Rồi|1 lính|1 của|1 ông|1 vẽ|1 đùa|1 cỗ|1 xe|1 tuần|1 lộc|1.6 lên|1 bản|1 đồ|1 theo|1 dõi|1 máy|1 bay!|1',[4,10,13]),
('b2','Thay vì xóa đi, họ báo luôn cho báo chí!',.28,.92,1,'Thay|1 vì|1 xóa|1 đi,|1.7 họ|1 báo|1 luôn|1 cho|1 báo|1 chí!|1',[4]),
('b3','Quân đội sẽ bảo vệ ông già Nô en!',.28,.95,1,'Quân|1 đội|1 sẽ|1 bảo|1 vệ|1 ông|1 già|1 Noel!|2',[5]),
('b4','Thế là thành truyền thống, tới tận đêm nay!',.34,.92,1,'Thế|1 là|1 thành|1 truyền|1 thống,|1.6 tới|1 tận|1 đêm|1 nay!|1',[5]),
('c1','Giờ họ theo dõi bằng gì?',.42,.92,1,'Giờ|1 họ|1 theo|1 dõi|1 bằng|1 gì?|1',[]),
('c2','Bốn mươi chín trạm ra đa, canh lúc xe rời Bắc Cực!',.24,.92,1,'49|3 trạm|1 radar|2.6 canh|1 lúc|1 xe|1 rời|1 Bắc|1 Cực!|1',[3]),
('c3','Vệ tinh ngoài vũ trụ! Họ bảo dò được cả hơi nóng từ mũi tuần lộc!',.3,.92,1,'Vệ|1 tinh|1 ngoài|1 vũ|1 trụ!|1.8 Họ|1 bảo|1 dò|1 được|1 cả|1 hơi|1 nóng|1 từ|1 mũi|1 tuần|1 lộc!|1',[5,9,12]),
('c4','Máy bay chiến đấu cũng bay lên chào ông!',.32,.92,1,'Máy|1 bay|1 chiến|1 đấu|1 cũng|1 bay|1 lên|1 chào|1 ông!|1',[4]),
('d1','Tổng đài thì reo cháy máy!',.42,.92,1,'Tổng|1 đài|1 thì|1 reo|1 cháy|1 máy!|1',[]),
('d2','Năm ngoái, gần bốn trăm bốn mươi nghìn cuộc gọi!',.22,.92,1,'Năm|1 ngoái,|1.6 gần|1 440.000|5 cuộc|1 gọi!|1',[2]),
('d3','Khoảng một nghìn người thay nhau trả lời!',.24,.92,1,'Khoảng|1 1.000|2 người|1 thay|1 nhau|1 trả|1 lời!|1',[3]),
('e1','Khoan đã! Có một chi tiết bị thêu dệt!',.48,.95,1,'Khoan|1 đã!|1.8 Có|1 một|1 chi|1 tiết|1 bị|1 thêu|1 dệt!|1',[2,6]),
('e2','Nhiều nơi kể, em bé gọi trúng điện thoại đỏ tuyệt mật, đúng đêm Nô en!',.26,.92,1,'Nhiều|1 nơi|1 kể|1.5 em|1 bé|1 gọi|1 trúng|1 điện|1 thoại|1 đỏ|1 tuyệt|1 mật,|1.6 đúng|1 đêm|1 Noel!|2',[3,7,12]),
('e3','Sai rồi! Không có điện thoại đỏ nào cả, và cuộc gọi tới trước Nô en gần một tháng!',.3,.92,1,'Sai|1 rồi!|1.8 Không|1 có|1 điện|1 thoại|1 đỏ|1 nào|1 cả,|1.6 và|1 cuộc|1 gọi|1 tới|1 trước|1 Noel|2 gần|1 một|1 tháng!|1',[2,6,9,13]),
('f1','Tất cả bắt đầu từ một cú gọi nhầm, mà cả thế giới vui suốt bảy mươi mốt năm!',.45,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 cú|1 gọi|1 nhầm,|1.6 mà|1 cả|1 thế|1 giới|1 vui|1 suốt|1 71|3 năm!|1',[5,9,13]),
('f2','Bạn muốn ông già Nô en tặng gì? Bình luận ngay nhé!',.36,.95,1,'Bạn|1 muốn|1 ông|1 già|1 Noel|2 tặng|1 gì?|1.8 Bình|1 luận|1 ngay|1 nhé!|1',[2,7]),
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
END=np.ceil((t+1.0)*2)/2;N=int(END*sr);mix=np.zeros(N+sr);kid=np.zeros(N+sr)
for k,s,a in clips:
    j=int(s*sr);(kid if k=='k1' else mix)[j:j+len(a)]+=a
np.save('voice.npy',mix[:N]);np.save('kid.npy',kid[:N]);F=int(END*30)
env=lambda m:[round(float(x),2) for x in np.clip(np.array([np.sqrt((m[int(i/30*sr):int((i+1.6)/30*sr)]**2).mean()) for i in range(F)])/.16,0,1)]
open('data.js','w').write('export const ENV='+json.dumps(env(mix))+';\nexport const KEN='+json.dumps(env(kid))+';\nexport const CAP='+json.dumps(cap,ensure_ascii=False)+';\nexport const S='+json.dumps(S)+';\nexport const END='+str(END)+';')
json.dump({'S':S,'END':float(END)},open('t.json','w'))
print(END);print(S)
