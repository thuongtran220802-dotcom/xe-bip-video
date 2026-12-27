import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Trời ơi, cái cây này, mọc ra toàn là mì Ý luôn!',.12,.92,'Trời ơi, cái cây này mọc ra toàn là mì Ý luôn!',[5]),
('h2','Tám triệu người coi cảnh này trên ti vi, và nhiều người tin thật luôn!',.2,.92,'8|1 triệu người coi cảnh này trên ti vi, và nhiều người tin thật luôn!',[5,9]),
('h3','Tất cả bắt đầu từ một câu nói đùa, trong lớp học!',.26,.92,'Tất cả bắt đầu từ một câu nói đùa trong lớp học!',[5]),
('a1','Thầy giáo chê: mấy trò khờ quá, chắc tin là mì mọc trên cây luôn!',.26,.92,'Thầy giáo chê: mấy trò khờ quá, chắc tin là mì mọc trên cây luôn!',[3,7]),
('a2','Cậu học trò đó lớn lên, làm quay phim cho đài bi bi xi nước Anh!',.24,.92,'Cậu học trò đó lớn lên, làm quay phim cho đài BBC|3 nước Anh!',[6]),
('b1','Năm một chín năm bảy, ổng qua Thụy Sĩ, với đúng một trăm bảng Anh!',.28,.92,'Năm 1957,|4.4 ổng qua Thụy Sĩ, với đúng 100|2 bảng Anh!',[2,6]),
('b2','Mua mì sợi, rồi treo từng sợi lên cây!',.22,.92,'Mua mì sợi, rồi treo từng sợi lên cây!',[3]),
('b3','Mà mì khô thì đâu chịu dính! Phải ủ khăn ẩm, cho sợi mì mềm ra!',.22,.92,'Mà mì khô thì đâu chịu dính!|1.8 Phải ủ khăn ẩm cho sợi mì mềm ra!',[7]),
('c1','Rồi mấy cô gái leo lên hái mì, bỏ vô giỏ, đem phơi nắng!',.26,.92,'Rồi mấy cô gái leo lên hái mì, bỏ vô giỏ, đem phơi nắng!',[8]),
('c2','Người dẫn chương trình nói tỉnh bơ: năm nay trúng mùa, vì hết con mọt mì rồi!',.22,.92,'Người dẫn chương trình nói tỉnh bơ: năm nay trúng mùa, vì hết con mọt mì rồi!',[7,11]),
('d1','Khoan đã! Sao mà tin được vậy?',.3,.95,'Khoan đã!|1.8 Sao mà tin được vậy?',[2]),
('d2','Vì hồi đó ở Anh, món mì Ý còn lạ lắm, đa số chỉ thấy mì đóng hộp thôi!',.2,.92,'Vì hồi đó ở Anh, món mì Ý còn lạ lắm, đa số chỉ thấy mì đóng hộp thôi!',[5,11]),
('d3','Vừa chiếu xong, hàng trăm người gọi tới hỏi: trồng cây mì sao vậy?',.24,.92,'Vừa chiếu xong, hàng trăm người gọi tới hỏi: trồng cây mì sao vậy?',[3,9]),
('d4','Nhà đài đáp: cắm một nhánh mì vô hộp sốt cà, rồi cầu may đi!',.22,.92,'Nhà đài đáp: cắm một nhánh mì vô hộp sốt cà, rồi cầu may đi!',[3,11]),
('e1','Tới sếp lớn của đài, còn phải lật sách ra tra!',.24,.92,'Tới sếp lớn của đài còn phải lật sách ra tra!',[5]),
('e2','Rồi người ta nhìn lại tờ lịch. Ngày một, tháng tư! Cá tháng Tư đó trời!',.24,.92,'Rồi người ta nhìn lại tờ lịch…|1.8 Ngày 1 tháng 4!|1.8 Cá tháng Tư đó trời!',[7,11]),
('f1','Báo Mỹ sau này gọi đây là, cú lừa lớn nhất của một đài uy tín!',.24,.92,'Báo Mỹ sau này gọi đây là cú lừa lớn nhất của một đài uy tín!',[7]),
('g1','Nếu cây mọc ra được đồ ăn, bạn trồng cây phở, hay cây trà sữa? Bình luận nhé!',.3,.95,'Nếu cây mọc ra được đồ ăn, bạn trồng cây phở hay cây trà sữa?|1.8 Bình luận nhé!',[7,15]),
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
