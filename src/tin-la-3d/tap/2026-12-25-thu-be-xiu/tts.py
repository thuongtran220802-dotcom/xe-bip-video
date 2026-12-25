import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Con thú bé xíu này, trốn loài người tới tận bây giờ!',.12,.92,1,'Con|1 thú|1 bé|1 xíu|1 này,|1.4 trốn|1 loài|1 người|1 tới|1 tận|1 bây|1 giờ!|1',[5,8]),
('h2','Tám mươi tám năm rồi, nước Mỹ mới lại bắt gặp một loài thú trên cạn mới tinh!',.2,.92,1,'88|3 năm|1 rồi,|1.6 nước|1 Mỹ|1 mới|1 lại|1 bắt|1 gặp|1 một|1 loài|1 thú|1 trên|1 cạn|1 mới|1 tinh!|1',[3,7,12]),
('h3','Tất cả bắt đầu từ một cái bẫy côn trùng, năm hai không một hai!',.28,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 cái|1 bẫy|1 côn|1 trùng,|1.6 năm|1 2012!|4',[5,10]),
('a1','Trên núi Cô lô ra đô, nhà khoa học đặt bẫy bắt côn trùng!',.3,.92,1,'Trên|1 núi|1 Colorado,|4.6 nhà|1 khoa|1 học|1 đặt|1 bẫy|1 bắt|1 côn|1 trùng!|1',[3,6]),
('a2','Miệng bẫy chỉ hơn một xăng ti mét! Vậy mà, có con gì đó chui tọt vô!',.2,.92,1,'Miệng|1 bẫy|1 chỉ|1 hơn|1 1|1 cm!|3.6 Vậy|1 mà,|1.4 có|1 con|1 gì|1 đó|1 chui|1 tọt|1 vô!|1',[6,8,12]),
('b1','Soi hộp sọ dưới kính hiển vi, cô sững người! Răng này, lạ quá!',.32,.92,1,'Soi|1 hộp|1 sọ|1 dưới|1 kính|1 hiển|1 vi,|1.5 cô|1 sững|1 người!|1.7 Răng|1 này,|1.4 lạ|1 quá!|1',[3,7,10]),
('b2','Cô chắc chín mươi chín phần trăm, là loài mới!',.22,.92,1,'Cô|1 chắc|1 99%|5 là|1 loài|1 mới!|1',[3]),
('b3','Nhưng còn một phần trăm, nên cô ôm nghi vấn hơn mười năm trời!',.22,.92,1,'Nhưng|1 còn|1 1%|3.4 nên|1 cô|1 ôm|1 nghi|1 vấn|1 hơn|1 mười|1 năm|1 trời!|1',[3,8]),
('b4','Năm hai không hai bốn, cô quay lại núi, bắt được thêm hai con nữa!',.3,.92,1,'Năm|1 2024,|4.6 cô|1 quay|1 lại|1 núi,|1.5 bắt|1 được|1 thêm|1 hai|1 con|1 nữa!|1',[2,6]),
('b5','Giải mã gen… trúng phóc! Loài mới thiệt!',.26,.92,1,'Giải|1 mã|1 gen…|1.7 trúng|1 phóc!|1.6 Loài|1 mới|1 thiệt!|1',[3,5]),
('c1','Nó dài cỡ cái chìa khóa, nặng tối đa có ba gam!',.32,.92,1,'Nó|1 dài|1 cỡ|1 cái|1 chìa|1 khóa,|1.5 nặng|1 tối|1 đa|1 có|1 3|1 gam!|1',[6]),
('c2','Nhẹ hơn cả đồng năm xu của Mỹ!',.18,.92,1,'Nhẹ|1 hơn|1 cả|1 đồng|1 5|1 xu|1 của|1 Mỹ!|1',[3]),
('c3','Nó chỉ sống khoảng một năm, mà ăn thì gần như không nghỉ!',.26,.92,1,'Nó|1 chỉ|1 sống|1 khoảng|1 một|1 năm,|1.5 mà|1 ăn|1 thì|1 gần|1 như|1 không|1 nghỉ!|1',[3,6,9]),
('c4','Mùa đông cũng không ngủ, cứ chạy vù vù dưới lớp tuyết!',.26,.92,1,'Mùa|1 đông|1 cũng|1 không|1 ngủ,|1.5 cứ|1 chạy|1 vù|1 vù|1 dưới|1 lớp|1 tuyết!|1',[5,9]),
('e1','Khoan đã! Nó tên là chuột chù, mà không phải chuột đâu nha!',.4,.95,1,'Khoan|1 đã!|1.8 Nó|1 tên|1 là|1 chuột|1 chù,|1.5 mà|1 không|1 phải|1 chuột|1 đâu|1 nha!|1',[2,7]),
('e2','Nó là họ hàng của chuột chũi, và nhím gai!',.22,.92,1,'Nó|1 là|1 họ|1 hàng|1 của|1 chuột|1 chũi,|1.5 và|1 nhím|1 gai!|1',[4,7]),
('f1','Tên nó, theo tiếng người Út, nghĩa là… bé xíu!',.3,.92,1,'Tên|1 nó,|1.4 theo|1 tiếng|1 người|1 Ute,|1.5 nghĩa|1 là…|1.7 bé|1 xíu!|1',[2,6,8]),
('f2','Tới giờ mới gặp có chín con, và chưa ai chụp được nó lúc còn sống!',.26,.92,1,'Tới|1 giờ|1 mới|1 gặp|1 có|1 9|1 con,|1.5 và|1 chưa|1 ai|1 chụp|1 được|1 nó|1 lúc|1 còn|1 sống!|1',[4,7,13]),
('g1','Nếu là bạn, bạn đặt tên nó là gì? Bình luận ngay nhé!',.34,.95,1,'Nếu|1 là|1 bạn,|1.5 bạn|1 đặt|1 tên|1 nó|1 là|1 gì?|1.8 Bình|1 luận|1 ngay|1 nhé!|1',[3,6,9]),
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
