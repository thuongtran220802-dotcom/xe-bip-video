import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Một con bê rơi xuống hố, và tìm ra cả một hang động!',.12,.92,1,'Một|1 con|1 bê|1 rơi|1 xuống|1 hố,|1.6 và|1 tìm|1 ra|1 cả|1 một|1 hang|1 động!|1',[6,9]),
('h2','Chuyện thật đó! Mới tuần này thôi, ở nước Mỹ!',.2,.92,1,'Chuyện|1 thật|1 đó!|1.7 Mới|1 tuần|1 này|1 thôi,|1.5 ở|1 nước|1 Mỹ!|1',[3,7]),
('h3','Tất cả bắt đầu từ một cái hố sụt, ở bang Ten nét xi!',.26,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 cái|1 hố|1 sụt,|1.6 ở|1 bang|1 Tennessee!|3',[5,9]),
('a1','Con bê lọt tõm xuống, mất hút luôn!',.28,.92,1,'Con|1 bê|1 lọt|1 tõm|1 xuống,|1.6 mất|1 hút|1 luôn!|1',[5]),
('a2','Ông chủ tự tìm cách cứu, mà không được!',.22,.92,1,'Ông|1 chủ|1 tự|1 tìm|1 cách|1 cứu,|1.6 mà|1 không|1 được!|1',[6]),
('a3','Hai giờ chiều, đội cứu hộ kéo tới!',.24,.92,1,'2|1 giờ|1 chiều,|1.6 đội|1 cứu|1 hộ|1 kéo|1 tới!|1',[3]),
('b1','Chưa ai biết, con bê còn sống hay không!',.26,.92,1,'Chưa|1 ai|1 biết,|1.6 con|1 bê|1 còn|1 sống|1 hay|1 không!|1',[3]),
('b2','Hai người leo xuống hố! Khoan, có gì đó nhúc nhích!',.24,.92,1,'Hai|1 người|1 leo|1 xuống|1 hố!|1.8 Khoan,|1.6 có|1 gì|1 đó|1 nhúc|1 nhích!|1',[5]),
('b3','Nó còn sống! Anh trung úy liền chui sâu thêm nữa!',.26,.92,1,'Nó|1 còn|1 sống!|1.8 Anh|1 trung|1 úy|1 liền|1 chui|1 sâu|1 thêm|1 nữa!|1',[3,7]),
('c1','Con bê ở trong một căn phòng đá nhỏ xíu!',.28,.92,1,'Con|1 bê|1 ở|1 trong|1 một|1 căn|1 phòng|1 đá|1 nhỏ|1 xíu!|1',[4]),
('c2','Mà ngay trước mặt nó, là cả một hang động to đùng, tối om!',.2,.92,1,'Mà|1 ngay|1 trước|1 mặt|1 nó,|1.6 là|1 cả|1 một|1 hang|1 động|1 to|1 đùng,|1.5 tối|1 om!|1',[5,10]),
('d1','Anh ẵm nó lên, người kia đỡ lấy, nhấc ra khỏi hố!',.3,.92,1,'Anh|1 ẵm|1 nó|1 lên,|1.6 người|1 kia|1 đỡ|1 lấy,|1.6 nhấc|1 ra|1 khỏi|1 hố!|1',[4,8]),
('d2','Nó khỏe re, và được về với mẹ rồi!',.24,.92,1,'Nó|1 khỏe|1 re,|1.6 và|1 được|1 về|1 với|1 mẹ|1 rồi!|1',[3]),
('e1','Mà sao dưới đất có hang to vậy?',.32,.92,1,'Mà|1 sao|1 dưới|1 đất|1 có|1 hang|1 to|1 vậy?|1',[4]),
('e2','Do nước đó! Nước ngấm xuống, gặm đá vôi từng chút, suốt hàng nghìn năm!',.2,.92,1,'Do|1 nước|1 đó!|1.7 Nước|1 ngấm|1 xuống,|1.6 gặm|1 đá|1 vôi|1 từng|1 chút,|1.6 suốt|1 hàng|1 nghìn|1 năm!|1',[3,6,11]),
('e3','Đá rỗng ruột, đất sụp cái rầm, thành hố!',.22,.92,1,'Đá|1 rỗng|1 ruột,|1.6 đất|1 sụp|1 cái|1 rầm,|1.6 thành|1 hố!|1',[3,7]),
('e4','Riêng bang này có hơn mười nghìn hang động, nhiều nhất nước Mỹ!',.24,.92,1,'Riêng|1 bang|1 này|1 có|1 hơn|1 10.000|2 hang|1 động,|1.6 nhiều|1 nhất|1 nước|1 Mỹ!|1',[4,8]),
('f1','Khoan đã! Con bê chưa phải nhà thám hiểm bốn chân đầu tiên!',.4,.95,1,'Khoan|1 đã!|1.8 Con|1 bê|1 chưa|1 phải|1 nhà|1 thám|1 hiểm|1 bốn|1 chân|1 đầu|1 tiên!|1',[2,6,9]),
('f2','Năm một chín bốn mươi, ở Pháp, chú chó tên Rô bốt tìm ra một cái lỗ!',.26,.92,1,'Năm|1 1940,|4 ở|1 Pháp,|1.6 chú|1 chó|1 tên|1 Robot|2 tìm|1 ra|1 một|1 cái|1 lỗ!|1',[4,8]),
('f3','Bên dưới là sáu trăm bức tranh cổ, khoảng mười bảy nghìn năm tuổi!',.22,.92,1,'Bên|1 dưới|1 là|1 600|2 bức|1 tranh|1 cổ,|1.6 khoảng|1 17.000|3 năm|1 tuổi!|1',[3,7]),
('g1','Còn hang của con bê? Tới giờ vẫn chưa rõ rộng cỡ nào!',.32,.92,1,'Còn|1 hang|1 của|1 con|1 bê?|1.8 Tới|1 giờ|1 vẫn|1 chưa|1 rõ|1 rộng|1 cỡ|1 nào!|1',[5,9]),
('g2','Là bạn, bạn có dám chui xuống xem không? Bình luận ngay nhé!',.3,.95,1,'Là|1 bạn,|1.5 bạn|1 có|1 dám|1 chui|1 xuống|1 xem|1 không?|1.8 Bình|1 luận|1 ngay|1 nhé!|1',[2,5,9]),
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
