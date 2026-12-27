import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Gấu trúc gì mà, trắng tinh từ đầu tới chân vậy trời!',.12,.92,'Gấu trúc gì mà trắng tinh từ đầu tới chân vậy trời!',[4,8]),
('h2','Chuyện thật ở Trung Quốc, báo khắp thế giới đang đưa tin!',.2,.92,'Chuyện thật ở Trung Quốc, báo khắp thế giới đang đưa tin!',[5]),
('h3','Tất cả bắt đầu từ mấy cái máy ảnh, giấu trong rừng!',.26,.92,'Tất cả bắt đầu từ mấy cái máy ảnh, giấu trong rừng!',[5,9]),
('a1','Một trăm ba mươi lăm máy, rình suốt bảy năm trời!',.26,.92,'135|5 máy, rình suốt 7 năm trời!',[2]),
('a2','Có con nào đi ngang, là máy tự chụp liền!',.22,.92,'Có con nào đi ngang là máy tự chụp liền!',[5]),
('a3','Năm hai không mười chín, bỗng hiện ra một con, trắng tinh!',.24,.92,'Năm 2019,|4.4 bỗng hiện ra một con trắng tinh!',[2]),
('b1','Ủa? Gấu Bắc Cực đi lạc hả?',.28,.92,'Ủa?|1.8 Gấu Bắc Cực đi lạc hả?',[]),
('b2','Không! Gấu trúc thật đó! Mũi hồng, mắt cũng hồng luôn!',.22,.92,'Không!|1.8 Gấu trúc thật đó!|1.8 Mũi hồng, mắt cũng hồng luôn!',[5]),
('b3','Gấu trúc hoang dã, còn chừng một ngàn tám trăm con. Mà mới biết có hai con trắng thôi!',.24,.92,'Gấu trúc hoang dã, còn chừng 1.800|4 con. Mà mới biết có 2 con trắng thôi!',[4,8]),
('c1','Mà trắng quá cũng khổ! Đứng giữa rừng xanh, là lộ liền!',.28,.92,'Mà trắng quá cũng khổ!|1.8 Đứng giữa rừng xanh là lộ liền!',[5]),
('c2','Nó còn bị mấy con gấu trúc khác, rượt chạy té khói!',.22,.92,'Nó còn bị mấy con gấu trúc khác rượt chạy té khói!',[4,8]),
('c3','Chỉ có mùa tuyết là sướng! Trốn một phát, hết thấy luôn!',.24,.92,'Chỉ có mùa tuyết là sướng!|1.8 Trốn một phát, hết thấy luôn!',[6]),
('d1','Khoan đã! Vậy là nó bị bạch tạng sao? Chưa chắc đâu nha!',.3,.95,'Khoan đã!|1.8 Vậy là nó bị bạch tạng sao?|1.8 Chưa chắc đâu nha!',[2,9]),
('d2','Các nhà khoa học mới nghi thôi! Muốn biết chắc, họ tính, nhặt phân gấu trúc về xét nghiệm!',.24,.92,'Các nhà khoa học mới nghi thôi!|1.8 Muốn biết chắc, họ tính… nhặt phân gấu trúc về xét nghiệm!',[7,12]),
('e1','Vậy mà cục bông này, vẫn sống tới lớn! Giờ chừng chín tuổi rồi!',.28,.92,'Vậy mà cục bông này vẫn sống tới lớn!|1.8 Giờ chừng 9 tuổi rồi!',[5,9]),
('e2','Con gấu trúc trắng đầu tiên, được ghi nhận sống tới trưởng thành!',.22,.92,'Con gấu trúc trắng đầu tiên được ghi nhận sống tới trưởng thành!',[6]),
('e3','Càng lớn, tai với tay chân, càng ngả màu trà sữa!',.24,.92,'Càng lớn, tai với tay chân càng ngả màu trà sữa!',[6]),
('f1','Rồi năm hai không hai mươi bốn, tách! Một bé trắng thứ hai!',.28,.92,'Rồi năm 2024…|4.6 TÁCH!|1.8 Một bé trắng thứ hai!',[4]),
('f2','Bé lẽo đẽo đi theo mẹ. Mà mẹ thì, đen trắng bình thường!',.22,.92,'Bé lẽo đẽo đi theo mẹ.|1.8 Mà mẹ thì đen trắng bình thường!',[6]),
('g1','Nếu được đặt tên cho nó, bạn đặt là gì? Bình luận ngay nhé!',.3,.95,'Nếu được đặt tên cho nó, bạn đặt là gì?|1.8 Bình luận ngay nhé!',[6,10]),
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
