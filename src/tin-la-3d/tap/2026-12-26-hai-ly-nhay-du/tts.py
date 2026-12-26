import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Bảy mươi sáu con hải ly, nhảy dù từ máy bay xuống rừng!',.12,.92,1,'76|4 con|1 hải|1 ly,|1.6 nhảy|1 dù|1 từ|1 máy|1 bay|1 xuống|1 rừng!|1',[4]),
('h2','Chuyện thật trăm phần trăm, ở Mỹ, năm một chín bốn tám!',.2,.92,1,'Chuyện|1 thật|1 100%,|2.6 ở|1 Mỹ,|1.6 năm|1 1948!|4',[3]),
('h3','Tất cả bắt đầu từ mấy cái cây, bị gặm trụi lủi!',.26,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 mấy|1 cái|1 cây,|1.6 bị|1 gặm|1 trụi|1 lủi!|1',[5,8]),
('a1','Người ta dọn tới ven hồ, mà hải ly ở đó từ trước rồi!',.28,.92,1,'Người|1 ta|1 dọn|1 tới|1 ven|1 hồ,|1.6 mà|1 hải|1 ly|1 ở|1 đó|1 từ|1 trước|1 rồi!|1',[6,9]),
('a2','Tụi nó gặm cây, đắp đập, nghẹt luôn mương nước!',.22,.92,1,'Tụi|1 nó|1 gặm|1 cây,|1.5 đắp|1 đập,|1.5 nghẹt|1 luôn|1 mương|1 nước!|1',[4,6]),
('a3','Phải dời vô rừng sâu thôi! Mà trong đó, làm gì có đường!',.24,.92,1,'Phải|1 dời|1 vô|1 rừng|1 sâu|1 thôi!|1.8 Mà|1 trong|1 đó,|1.4 làm|1 gì|1 có|1 đường!|1',[6]),
('b1','Chở bằng ngựa hả? Ngựa thì hoảng, hải ly thì nóng muốn xỉu!',.28,.92,1,'Chở|1 bằng|1 ngựa|1 hả?|1.8 Ngựa|1 thì|1 hoảng,|1.6 hải|1 ly|1 thì|1 nóng|1 muốn|1 xỉu!|1',[4,7]),
('b2','Thế là một nhân viên nghĩ ra: cho tụi nó nhảy dù!',.26,.92,1,'Thế|1 là|1 một|1 nhân|1 viên|1 nghĩ|1 ra:|1.6 cho|1 tụi|1 nó|1 nhảy|1 dù!|1',[7]),
('b3','Dù thì có sẵn, đồ dư sau thế chiến thứ hai!',.2,.92,1,'Dù|1 thì|1 có|1 sẵn,|1.6 đồ|1 dư|1 sau|1 Thế|1 chiến|1 thứ|1 hai!|1',[4]),
('c1','Lúc đầu, ông tính làm hộp bằng cành liễu.',.28,.92,1,'Lúc|1 đầu,|1.4 ông|1 tính|1 làm|1 hộp|1 bằng|1 cành|1 liễu.|1',[5]),
('c2','Khoan đã! Hải ly chuyên gặm gỗ mà! Lỡ nó gặm thủng giữa đường thì sao?',.3,.95,1,'Khoan|1 đã!|1.8 Hải|1 ly|1 chuyên|1 gặm|1 gỗ|1 mà!|1.8 Lỡ|1 nó|1 gặm|1 thủng|1 giữa|1 đường|1 thì|1 sao?|1',[2,8,12]),
('c3','Đổi liền! Hộp gỗ gập như va li, chạm đất là bung ra!',.24,.92,1,'Đổi|1 liền!|1.8 Hộp|1 gỗ|1 gập|1 như|1 va|1 li,|1.6 chạm|1 đất|1 là|1 bung|1 ra!|1',[2,8]),
('d1','Phi công thử nghiệm là một ông hải ly già, tên Giê rô ni mô!',.28,.92,1,'Phi|1 công|1 thử|1 nghiệm|1 là|1 một|1 ông|1 hải|1 ly|1 già,|1.6 tên|1 Geronimo!|4',[5,10]),
('d2','Thả xuống, bò ra, lại bị bỏ vô hộp! Cứ thả hoài luôn!',.24,.92,1,'Thả|1 xuống,|1.5 bò|1 ra,|1.5 lại|1 bị|1 bỏ|1 vô|1 hộp!|1.8 Cứ|1 thả|1 hoài|1 luôn!|1',[4,9]),
('d3','Riết rồi, nó tự bò vô hộp luôn!',.22,.92,1,'Riết|1 rồi,|1.5 nó|1 tự|1 bò|1 vô|1 hộp|1 luôn!|1',[]),
('d4','Bù lại, nó được bay chuyến đầu tiên, cùng ba cô hải ly trẻ!',.24,.92,1,'Bù|1 lại,|1.5 nó|1 được|1 bay|1 chuyến|1 đầu|1 tiên,|1.6 cùng|1 ba|1 cô|1 hải|1 ly|1 trẻ!|1',[5,8]),
('e1','Rồi cả đàn nhảy! Bảy mươi sáu con, bảy mươi lăm con đáp đất an toàn!',.28,.92,1,'Rồi|1 cả|1 đàn|1 nhảy!|1.8 76|3.6 con,|1.5 75|3.6 con|1 đáp|1 đất|1 an|1 toàn!|1',[4,6]),
('e2','Năm sau, tụi nó đã đắp đập, xây nhà, đẻ con luôn rồi!',.24,.92,1,'Năm|1 sau,|1.6 tụi|1 nó|1 đã|1 đắp|1 đập,|1.6 xây|1 nhà,|1.6 đẻ|1 con|1 luôn|1 rồi!|1',[4,9]),
('f1','Cuốn phim quay cảnh đó, thất lạc hơn năm mươi năm mới tìm ra!',.26,.92,1,'Cuốn|1 phim|1 quay|1 cảnh|1 đó,|1.6 thất|1 lạc|1 hơn|1 50|2 năm|1 mới|1 tìm|1 ra!|1',[5,10]),
('g1','Theo bạn, con gì mà nhảy dù là hài nhất? Bình luận ngay nhé!',.3,.95,1,'Theo|1 bạn,|1.5 con|1 gì|1 mà|1 nhảy|1 dù|1 là|1 hài|1 nhất?|1.8 Bình|1 luận|1 ngay|1 nhé!|1',[2,7,10]),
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
