import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Đêm giao thừa, cả biển người đứng chờ, một quả cầu rơi!',.12,.92,'Đêm giao thừa, cả biển người đứng chờ một quả cầu rơi!',[3,8]),
('h2','Nặng hơn năm tấn rưỡi! Cỡ một con voi bự!',.2,.92,'Nặng hơn 5|1.4 tấn rưỡi!|1.8 Cỡ một con voi bự!',[5]),
('h3','Tất cả bắt đầu từ, một cái lệnh, cấm bắn pháo hoa!',.26,.92,'Tất cả bắt đầu từ… một cái lệnh, cấm bắn pháo hoa!',[5,8]),
('a1','Niu Oóc, năm một chín lẻ bốn, giao thừa bắn pháo hoa tưng bừng!',.26,.92,'New York, năm 1904,|3.4 giao thừa bắn pháo hoa tưng bừng!',[4]),
('a2','Vui được mấy năm, thì bùm! Thành phố cấm luôn!',.22,.92,'Vui được mấy năm, thì bùm!|1.8 Thành phố cấm luôn!',[6]),
('a3','Trời ơi! Không pháo hoa, thì đón năm mới bằng gì?',.24,.92,'Trời ơi!|1.8 Không pháo hoa, thì đón năm mới bằng gì?',[2,5]),
('b1','Một tờ báo lớn ở đó, nghĩ ra cách siêu lạ!',.26,.92,'Một tờ báo lớn ở đó, nghĩ ra cách siêu lạ!',[6]),
('b2','Không cho bắn lên? Vậy thì, thả xuống!',.22,.95,'Không cho bắn lên?|1.8 Vậy thì… thả xuống!',[4]),
('b3','Quả cầu đầu tiên, làm bằng sắt với gỗ, gắn một trăm bóng đèn!',.26,.92,'Quả cầu đầu tiên làm bằng sắt với gỗ, gắn 100|2 bóng đèn!',[4,9]),
('b4','Nặng hơn ba trăm ký! Cả đám xúm nhau, kéo bằng dây!',.22,.92,'Nặng hơn 300|2 ký!|1.8 Cả đám xúm nhau kéo bằng dây!',[4]),
('c1','Khoan đã! Rơi cái rầm, thì bể nát sao?',.3,.95,'Khoan đã!|1.8 Rơi cái rầm, thì bể nát sao?',[2]),
('c2','Đâu có! Nó tuột từ từ, đúng một phút, chạm không giờ, là qua năm mới!',.24,.92,'Đâu có!|1.8 Nó tuột từ từ, đúng 1|1.2 phút, chạm 0|1.4 giờ là qua năm mới!',[2,6,9]),
('d1','Ý này học từ nước Anh! Từ năm một tám ba ba, cứ một giờ trưa, là có quả cầu rơi!',.28,.92,'Ý này học từ nước Anh!|1.8 Từ năm 1833,|3.4 cứ 1|1.2 giờ trưa là có quả cầu rơi!',[6,9]),
('d2','Tàu thuyền nhìn vô đó, chỉnh đồng hồ!',.22,.92,'Tàu thuyền nhìn vô đó, chỉnh đồng hồ!',[5]),
('e1','Có mấy năm, nó còn hóa thành, trái táo đỏ, có cuống xanh!',.26,.92,'Có mấy năm, nó còn hóa thành trái táo đỏ, có cuống xanh!',[3,7]),
('e2','Còn năm nay? Hơn năm ngàn viên pha lê, lấp la lấp lánh!',.24,.92,'Còn năm nay?|1.8 Hơn 5.000|2.2 viên pha lê, lấp la lấp lánh!',[3,8]),
('f1','Mấy nơi khác thấy vui, cũng bắt chước, thả đủ thứ!',.26,.92,'Mấy nơi khác thấy vui, cũng bắt chước, thả đủ thứ!',[5]),
('f2','Khoai tây phát sáng! Dưa leo muối! Con cá giả khổng lồ!',.22,.92,'Khoai tây phát sáng!|1.8 Dưa leo muối!|1.8 Con cá giả khổng lồ!',[4,7]),
('f3','Mười hai giờ trưa mùng một, giờ Việt Nam, quả cầu lại rơi!',.26,.92,'12|1.8 giờ trưa mùng 1,|2 giờ Việt Nam, quả cầu lại rơi!',[5,8]),
('g1','Nếu quê bạn thả một món, bạn thả món gì? Bình luận ngay nhé!',.3,.95,'Nếu quê bạn thả một món, bạn thả món gì?|1.8 Bình luận ngay nhé!',[6,10]),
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
