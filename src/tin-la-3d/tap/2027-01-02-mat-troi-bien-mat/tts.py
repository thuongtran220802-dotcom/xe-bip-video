import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Năm nay, ngay giữa trưa, mặt trời biến mất, hơn sáu phút!',.12,.92,'Năm nay, ngay giữa trưa, mặt trời biến mất hơn 6|1.8 phút!',[5]),
('h2','Ban ngày, mà tối thui! Sao hiện ra, đầy trời!',.2,.92,'Ban ngày mà tối thui! Sao hiện ra đầy trời!',[5]),
('h3','Tất cả bắt đầu từ, một sự trùng hợp, kỳ lạ!',.26,.92,'Tất cả bắt đầu từ… một sự trùng hợp kỳ lạ!',[5]),
('a1','Mặt trời, to gấp bốn trăm lần mặt trăng!',.26,.92,'Mặt Trời to gấp 400|2 lần Mặt Trăng!',[2]),
('a2','Nhưng nó ở xa, cũng gấp bốn trăm lần! Nên nhìn lên, hai đứa bằng nhau!',.2,.92,'Nhưng nó ở xa, cũng gấp 400|2 lần! Nên nhìn lên, hai đứa bằng nhau!',[4,8]),
('a3','Mặt trăng chạy ngang, che kín mít! Đó là, nhật thực toàn phần!',.24,.92,'Mặt Trăng chạy ngang, che kín mít! Đó là nhật thực toàn phần!',[4,7]),
('b1','Mùng hai tháng tám này, mặt trăng tới gần, nhìn bự hơn, nên che lâu hơn!',.26,.92,'Mùng 2 tháng 8 này, Mặt Trăng tới gần, nhìn bự hơn, nên che lâu hơn!',[5,9]),
('b2','Chỗ lâu nhất, tới sáu phút hai mươi ba giây! Dài nhất thế kỷ, tính trên đất liền!',.22,.92,'Chỗ lâu nhất, tới 6 phút 23|2.4 giây! Dài nhất thế kỷ, tính trên đất liền!',[3,8]),
('b3','Muốn coi lần lâu hơn, phải đợi tới năm, hai ngàn một trăm mười bốn!',.22,.92,'Muốn coi lần lâu hơn, phải đợi tới năm 2114!|5',[5]),
('c1','Động vật thì, hết hồn! Năm hai ngàn mười bảy, trời vừa tối hẳn, bầy ong im re luôn!',.26,.92,'Động vật thì hết hồn! Năm 2017,|3.4 trời vừa tối hẳn, bầy ong im re luôn!',[5,11]),
('c2','Mấy con hươu cao cổ, thì chạy vòng vòng!',.18,.92,'Mấy con hươu cao cổ thì chạy vòng vòng!',[5]),
('d1','Khoan đã! Tin đồn, cả thế giới tối thui, là sai bét nha!',.3,.95,'Khoan đã!|1.8 Tin đồn cả thế giới tối thui là sai bét nha!',[2,8]),
('d2','Chỉ một dải, rộng chừng hai trăm sáu chục cây số, mới tối hẳn! Từ Tây Ban Nha, tới Trung Đông!',.22,.92,'Chỉ một dải, rộng chừng 260|3 cây số, mới tối hẳn! Từ Tây Ban Nha tới Trung Đông!',[3,11]),
('f1','Bảy nhà khoa học, còn lì hơn! Năm bảy ba, họ lên máy bay, nhanh gấp đôi tiếng động, rượt theo bóng mặt trăng!',.26,.92,'7 nhà khoa học còn lì hơn! Năm 1973,|1.6 họ lên máy bay nhanh gấp đôi tiếng động, rượt theo bóng Mặt Trăng!',[6,8,12,17]),
('f2','Coi một lèo, bảy mươi bốn phút!',.16,.92,'Coi một lèo 74|2.6 phút!',[]),
('e1','Còn Sài Gòn? Sát lúc mặt trời lặn, nó chỉ bị cắn, một miếng nhỏ xíu!',.26,.92,'Còn Sài Gòn? Sát lúc Mặt Trời lặn, nó chỉ bị cắn một miếng nhỏ xíu!',[3,8]),
('e2','Muốn coi, nhớ đeo kính nhật thực nha!',.18,.92,'Muốn coi, nhớ đeo kính nhật thực nha!',[2]),
('g1','Nếu trời tối sáu phút giữa trưa, bạn làm gì? Bình luận ngay nhé!',.28,.95,'Nếu trời tối 6 phút giữa trưa, bạn làm gì?|1.8 Bình luận ngay nhé!',[7,10]),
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
    w[-1]=(w[-1][0],w[-1][1] if '|' in c.split()[-1] else min(w[-1][1],1.2));tot=sum(b for _,b in w);q=s;pts=[]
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
