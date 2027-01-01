import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Con chim cánh cụt này, là một thiếu tướng!',.12,.92,'Con chim cánh cụt này, là một thiếu tướng!',[5]),
('h2','Lính xếp hàng, đứng nghiêm, cho nó đi duyệt binh!',.2,.92,'Lính xếp hàng, đứng nghiêm, cho nó đi duyệt binh!',[3,5]),
('h3','Tất cả bắt đầu từ, một chuyến ghé sở thú!',.26,.92,'Tất cả bắt đầu từ… một chuyến ghé sở thú!',[5]),
('a1','Năm một chín sáu mốt, đội cận vệ Na Uy, qua Xcốt len biểu diễn!',.26,.92,'Năm 1961,|3.4 đội cận vệ Na Uy, qua Scotland|1.6 biểu diễn!',[2,7]),
('a2','Có anh sĩ quan, mê mẩn bầy chim cánh cụt!',.22,.92,'Có anh sĩ quan, mê mẩn bầy chim cánh cụt!',[4]),
('a3','Năm bảy hai quay lại, cả đội nhận nuôi luôn một con! Đặt tên, là Nin Ô láp!',.24,.92,'Năm 1972|1.4 quay lại, cả đội nhận nuôi luôn một con! Đặt tên là Nils Olav!|1.6',[4,11]),
('b1','Từ đó, cứ lính quay lại thăm, là nó lên chức!',.26,.92,'Từ đó, cứ lính quay lại thăm, là nó lên chức!',[2,7]),
('b2','Hạ sĩ! Trung sĩ! Rồi nhảy vèo vèo, tới đại tá!',.22,.92,'Hạ sĩ!|1.8 Trung sĩ!|1.8 Rồi nhảy vèo vèo, tới đại tá!',[2,4,8]),
('c1','Năm hai ngàn lẻ tám, vua Na Uy, phong nó làm hiệp sĩ!',.26,.92,'Năm 2008,|3.2 vua Na Uy, phong nó làm hiệp sĩ!',[2,5]),
('c15','Mấy trăm người coi! Một trăm ba mươi lính, dàn hàng!',.22,.92,'Mấy trăm người coi!|1.5 130|3 lính dàn hàng!',[4]),
('c2','Gươm chạm hai bên đầu, trang nghiêm dữ lắm! Ai dè, báo Anh kể, chắc nó run quá, ị luôn một bãi!',.22,.92,'Gươm chạm hai bên đầu, trang nghiêm dữ lắm! Ai dè, báo Anh kể, chắc nó run quá, ị luôn một bãi!',[5,9,14,18]),
('d1','Khoan đã! Chim gì, mà sống từ năm bảy hai, tới giờ?',.3,.95,'Khoan đã!|1.8 Chim gì mà sống từ năm 1972|1.6 tới giờ?',[2,6]),
('d2','Bí mật nè! Đây là con thứ ba rồi! Con sau thay con trước, giữ luôn tên, giữ luôn chức!',.24,.92,'Bí mật nè!|1.8 Đây là con thứ ba rồi! Con sau thay con trước, giữ luôn tên, giữ luôn chức!',[3,9,14]),
('e1','Năm hai ngàn hai mươi ba, nó lên thiếu tướng! Hơn một trăm sáu mươi lính, tới dự lễ!',.26,.92,'Năm 2023,|3.6 nó lên thiếu tướng! Hơn 160|3 lính tới dự lễ!',[2,6]),
('e15','Nó còn có tượng đồng, cao một mét hai, dựng ngay sở thú!',.24,.92,'Nó còn có tượng đồng, cao 1,2 mét,|1.6 dựng ngay sở thú!',[5,8]),
('e2','Tháng tám năm ngoái, vợ nó đẻ trứng! Thiếu tướng, cũng phải thay ca, đứng ấp!',.24,.92,'Tháng 8 năm ngoái, vợ nó đẻ trứng! Thiếu tướng cũng phải thay ca đứng ấp!',[4,8,12]),
('g1','Nếu được phong chức cho thú cưng nhà bạn, bạn phong chức gì? Bình luận ngay nhé!',.3,.95,'Nếu được phong chức cho thú cưng nhà bạn, bạn phong chức gì?|1.8 Bình luận ngay nhé!',[4,9,13]),
('z1','Cảm ơn mọi người đã xem!',.3,.92,'Cảm ơn mọi người đã xem!',[]),
('z2','Cho kênh xin một đăng ký, một lượt thích, và chia sẻ nha!',.16,.92,'Cho kênh xin một đăng ký, một lượt thích, và chia sẻ nha!',[6,9]),
]
sr=v.config.sample_rate;t=0;clips=[];cap=[];S={}
for k,x,gap,ls,c,br in L:
    a=np.concatenate([y.audio_float_array for y in v.synthesize(x,SynthesisConfig(length_scale=ls,noise_scale=.45,noise_w_scale=.5))])
    i=np.where(abs(a)>.006)[0];a=a[max(0,i[0]-900):i[-1]+900]
    a=a/np.sqrt((a**2).mean())*.12;t+=gap;s=t;d=len(a)/sr;t+=d;clips.append((k,s,a));S[k]=[round(s,3),round(s+d,3)]
    w=[]
    for y in c.split():
        if '|' in y:y,b=y.rsplit('|',1);b=float(b)
        else:b=1.5 if y[-1] in ',…' else 1.7 if y[-1] in '!?.' else 1
        w.append((y,b))
    w[-1]=(w[-1][0],min(w[-1][1],1.2));tot=sum(b for _,b in w);q=s;pts=[]
    for y,b in w: pts.append([y,round(q,3)]);q+=b/tot*(d-.05)
    B=[0]+br+[len(w)]
    for z in range(len(B)-1):
        g=pts[B[z]:B[z+1]];e=pts[B[z+1]][1] if B[z+1]<len(w) else s+d+.25
        cap.append({'a':g[0][1],'b':round(e,3),'w':g})
END=np.ceil((t+.7)*2)/2;N=int(END*sr);mix=np.zeros(N+sr);kid=np.zeros(N+sr)
for k,s,a in clips:
    j=int(s*sr);mix[j:j+len(a)]+=a
np.save('voice.npy',mix[:N]);np.save('kid.npy',kid[:N]);F=int(END*30)
env=lambda m:[round(float(x),2) for x in np.clip(np.array([np.sqrt((m[int(i/30*sr):int((i+1.6)/30*sr)]**2).mean()) for i in range(F)])/.16,0,1)]
open('data.js','w').write('export const ENV='+json.dumps(env(mix))+';\nexport const KEN='+json.dumps(env(kid))+';\nexport const CAP='+json.dumps(cap,ensure_ascii=False)+';\nexport const S='+json.dumps(S)+';\nexport const END='+str(END)+';')
json.dump({'S':S,'END':float(END)},open('t.json','w'))
print(END)
for k,(a,b) in S.items():print(k,a,b,round(b-a,2))
