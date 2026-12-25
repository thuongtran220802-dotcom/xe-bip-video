import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Cả một đất nước cấm máy bay, chỉ vì học sinh đang thi!',.12,.92,1,'Cả|1 một|1 đất|1 nước|1 cấm|1 máy|1 bay,|1.5 chỉ|1 vì|1 học|1 sinh|1 đang|1 thi!|1',[4,7]),
('h2','Chuyện thiệt trăm phần trăm! Mới tháng mười một vừa rồi, ở Hàn Quốc!',.2,.92,1,'Chuyện|1 thiệt|1 100%!|4 Mới|1 tháng|1 11|2 vừa|1 rồi,|1.5 ở|1 Hàn|1 Quốc!|1',[3,8]),
('h3','Tất cả bắt đầu từ một bài nghe tiếng Anh!',.28,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 bài|1 nghe|1 tiếng|1 Anh!|1',[5]),
('a0','Hơn nửa triệu sĩ tử đăng ký thi trong một ngày! Cả nước phải nín thở!',.26,.92,1,'Hơn|1 nửa|1 triệu|1 sĩ|1 tử|1 đăng|1 ký|1 thi|1 trong|1 một|1 ngày!|1.7 Cả|1 nước|1 phải|1 nín|1 thở!|1',[5,11]),
('a1','Suốt ba mươi lăm phút, máy bay cả nước không được cất cánh, hạ cánh, trừ khi khẩn cấp!',.26,.92,1,'Suốt|1 35|3 phút,|1.5 máy|1 bay|1 cả|1 nước|1 không|1 được|1 cất|1 cánh,|1.4 hạ|1 cánh,|1.5 trừ|1 khi|1 khẩn|1 cấp!|1',[3,7,13]),
('a2','Máy bay đang trên trời thì sao? Lượn vòng vòng, chờ thi xong!',.2,.92,1,'Máy|1 bay|1 đang|1 trên|1 trời|1 thì|1 sao?|1.7 Lượn|1 vòng|1 vòng,|1.5 chờ|1 thi|1 xong!|1',[4,7,10]),
('b1','Sàn chứng khoán mở trễ một tiếng, nhường đường cho học sinh!',.26,.92,1,'Sàn|1 chứng|1 khoán|1 mở|1 trễ|1 1|1 tiếng,|1.5 nhường|1 đường|1 cho|1 học|1 sinh!|1',[3,7]),
('b2','Ai lỡ đi trễ, cảnh sát hú còi chở thẳng tới trường thi!',.22,.92,1,'Ai|1 lỡ|1 đi|1 trễ,|1.5 cảnh|1 sát|1 hú|1 còi|1 chở|1 thẳng|1 tới|1 trường|1 thi!|1',[4,8]),
('c1','Mẹ Trung Quốc thì mặc sườn xám, vì tên áo nghe giống câu: ra quân là thắng!',.3,.92,1,'Mẹ|1 Trung|1 Quốc|1 thì|1 mặc|1 sườn|1 xám,|1.5 vì|1 tên|1 áo|1 nghe|1 giống|1 câu:|1.5 ra|1 quân|1 là|1 thắng!|1',[4,7,13]),
('c2','Người Hàn tặng kẹo dẻo, cho đậu dính luôn! Còn canh rong biển thì né, sợ trượt!',.22,.92,1,'Người|1 Hàn|1 tặng|1 kẹo|1 dẻo,|1.4 cho|1 đậu|1 dính|1 luôn!|1.7 Còn|1 canh|1 rong|1 biển|1 thì|1 né,|1.4 sợ|1 trượt!|1',[5,9,13]),
('d1','Việt Nam mình thì ăn xôi đậu, né chuối, né luôn cả trứng!',.28,.92,1,'Việt|1 Nam|1 mình|1 thì|1 ăn|1 xôi|1 đậu,|1.5 né|1 chuối,|1.5 né|1 luôn|1 cả|1 trứng!|1',[4,7,9]),
('e1','Khoan đã! Chuối với trứng bổ lắm nha, đâu có làm ai rớt!',.4,.95,1,'Khoan|1 đã!|1.8 Chuối|1 với|1 trứng|1 bổ|1 lắm|1 nha,|1.5 đâu|1 có|1 làm|1 ai|1 rớt!|1',[2,8]),
('e2','Bí kíp thiệt nè: mỗi tối ngủ đủ giấc, ăn no bụng, soạn đồ sẵn, và đọc kỹ đề!',.24,.92,1,'Bí|1 kíp|1 thiệt|1 nè:|1.6 mỗi|1 tối|1 ngủ|1 đủ|1 giấc,|1.5 ăn|1 no|1 bụng,|1.5 soạn|1 đồ|1 sẵn,|1.5 và|1 đọc|1 kỹ|1 đề!|1',[4,9,12,15]),
('f1','Gặp câu khó? Hít sâu một cái, làm câu dễ trước!',.26,.92,1,'Gặp|1 câu|1 khó?|1.7 Hít|1 sâu|1 một|1 cái,|1.5 làm|1 câu|1 dễ|1 trước!|1',[3,7]),
('f0','Và nhớ nha: bạn cố gắng hết mình, là đã giỏi lắm rồi!',.28,.95,1,'Và|1 nhớ|1 nha:|1.6 bạn|1 cố|1 gắng|1 hết|1 mình,|1.5 là|1 đã|1 giỏi|1 lắm|1 rồi!|1',[3,8]),
('f2','Rồng Nhí chúc bạn: bút viết vèo vèo, điểm cao chót vót, thi đâu đậu đó!',.3,.95,1,'Rồng|1 Nhí|1 chúc|1 bạn:|1.6 bút|1 viết|1 vèo|1 vèo,|1.5 điểm|1 cao|1 chót|1 vót,|1.5 thi|1 đâu|1 đậu|1 đó!|1',[4,8,12]),
('g1','Bạn sắp thi môn gì? Bình luận liền, và gửi cho đứa bạn thân nha!',.3,.95,1,'Bạn|1 sắp|1 thi|1 môn|1 gì?|1.8 Bình|1 luận|1 liền,|1.5 và|1 gửi|1 cho|1 đứa|1 bạn|1 thân|1 nha!|1',[5,8]),
('z1','Cảm ơn mọi người đã xem!',.3,.92,1,'Cảm|1 ơn|1 mọi|1 người|1 đã|1 xem!|1',[]),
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
