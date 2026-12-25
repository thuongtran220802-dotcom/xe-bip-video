import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# key,text,gap_before,length_scale,pitch,caption tokens (word|weight), line breaks
L=[
('h1','Thi chạy Ô lim píc, mà có anh đi xe hơi về đích trước!',.12,.92,1,'Thi|1 chạy|1 Olympic,|3.4 mà|1 có|1 anh|1 đi|1 xe|1 hơi|1 về|1 đích|1 trước!|1',[3,6]),
('h2','Chuyện thiệt đó! Cuộc ma ra tông này, được gọi là kỳ quặc nhất lịch sử Ô lim píc!',.2,.92,1,'Chuyện|1 thiệt|1 đó!|1.7 Cuộc|1 marathon|3 này,|1.5 được|1 gọi|1 là|1 kỳ|1 quặc|1 nhất|1 lịch|1 sử|1 Olympic!|3',[3,6,12]),
('h3','Tất cả bắt đầu từ một buổi chiều nóng hơn ba mươi độ, ở Mỹ, năm một chín không bốn!',.28,.92,1,'Tất|1 cả|1 bắt|1 đầu|1 từ|1 một|1 buổi|1 chiều|1 nóng|1 hơn|1 30|2 độ,|1.6 ở|1 Mỹ,|1.6 năm|1 1904!|4',[5,8,12]),
('a1','Ba mươi hai người xuất phát, trên con đường đất mù mịt bụi!',.3,.92,1,'32|3 người|1 xuất|1 phát,|1.6 trên|1 con|1 đường|1 đất|1 mù|1 mịt|1 bụi!|1',[4,8]),
('a2','Bốn mươi cây số, mà chỉ có đúng một trạm uống nước!',.22,.92,1,'40|2 cây|1 số,|1.6 mà|1 chỉ|1 có|1 đúng|1 1|1 trạm|1 uống|1 nước!|1',[3,7]),
('b1','Chạy hơn mười bốn cây, một anh bị chuột rút!',.3,.92,1,'Chạy|1 hơn|1 14|2 cây,|1.6 một|1 anh|1 bị|1 chuột|1 rút!|1',[4]),
('b2','Thế là, anh leo lên xe hơi, vừa đi vừa vẫy tay chào khán giả!',.22,.92,1,'Thế|1 là,|1.5 anh|1 leo|1 lên|1 xe|1 hơi,|1.5 vừa|1 đi|1 vừa|1 vẫy|1 tay|1 chào|1 khán|1 giả!|1',[2,7,12]),
('c1','Anh đưa thư người Cu Ba, thì chạy bằng quần tây cắt ngắn!',.3,.92,1,'Anh|1 đưa|1 thư|1 người|1 Cuba,|2.5 thì|1 chạy|1 bằng|1 quần|1 tây|1 cắt|1 ngắn!|1',[5,8]),
('c2','Đói quá, anh ghé vườn ăn táo, trúng táo hư, đau bụng, rồi nằm ngủ luôn!',.22,.92,1,'Đói|1 quá,|1.5 anh|1 ghé|1 vườn|1 ăn|1 táo,|1.5 trúng|1 táo|1 hư,|1.5 đau|1 bụng,|1.5 rồi|1 nằm|1 ngủ|1 luôn!|1',[2,7,12]),
('c3','Vậy mà tỉnh dậy, vẫn về thứ tư!',.24,.92,1,'Vậy|1 mà|1 tỉnh|1 dậy,|1.6 vẫn|1 về|1 thứ|1 tư!|1',[4]),
('d1','Một anh Nam Phi bị chó rượt, chạy lạc hơn cây số rưỡi! Vẫn về thứ chín!',.3,.92,1,'Một|1 anh|1 Nam|1 Phi|1 bị|1 chó|1 rượt,|1.6 chạy|1 lạc|1 hơn|1 cây|1 số|1 rưỡi!|1.7 Vẫn|1 về|1 thứ|1 9!|1',[4,7,13]),
('e1','Còn anh đi xe hơi? Xe chết máy, anh nhảy xuống chạy, và về đích đầu tiên!',.32,.92,1,'Còn|1 anh|1 đi|1 xe|1 hơi?|1.7 Xe|1 chết|1 máy,|1.5 anh|1 nhảy|1 xuống|1 chạy,|1.5 và|1 về|1 đích|1 đầu|1 tiên!|1',[5,8,12]),
('e2','Sắp nhận giải, thì bị lộ!',.24,.92,1,'Sắp|1 nhận|1 giải,|1.6 thì|1 bị|1 lộ!|1',[]),
('e3','Anh chống chế: tui giỡn thôi mà!',.2,.92,1,'Anh|1 chống|1 chế:|1.6 tui|1 giỡn|1 thôi|1 mà!|1',[3]),
('f1','Khoan đã! Vậy là anh bị cấm thi suốt đời hả?',.42,.95,1,'Khoan|1 đã!|1.8 Vậy|1 là|1 anh|1 bị|1 cấm|1 thi|1 suốt|1 đời|1 hả?|1',[2,5]),
('f2','Lúc đầu thì đúng! Nhưng lệnh cấm được gỡ, và năm sau, anh vô địch Bót tơn, chạy thiệt trăm phần trăm!',.24,.92,1,'Lúc|1 đầu|1 thì|1 đúng!|1.8 Nhưng|1 lệnh|1 cấm|1 được|1 gỡ,|1.6 và|1 năm|1 sau,|1.5 anh|1 vô|1 địch|1 Boston,|2.5 chạy|1 thiệt|1 100%!|4',[4,9,12,16]),
('g1','Ba mươi hai người chạy, chỉ có mười bốn người về đích!',.3,.92,1,'32|3 người|1 chạy,|1.6 chỉ|1 có|1 14|2 người|1 về|1 đích!|1',[3]),
('g2','Là bạn, bạn chạy tiếp, hay leo lên xe? Bình luận ngay nhé!',.32,.95,1,'Là|1 bạn,|1.5 bạn|1 chạy|1 tiếp,|1.5 hay|1 leo|1 lên|1 xe?|1.8 Bình|1 luận|1 ngay|1 nhé!|1',[2,5,9]),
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
