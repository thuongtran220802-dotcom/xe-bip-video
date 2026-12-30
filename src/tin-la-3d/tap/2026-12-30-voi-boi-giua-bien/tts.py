import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Giữa biển khơi, có một con voi đang bơi!',.12,.92,'Giữa biển khơi, có một con voi đang bơi!',[3]),
('h2','Voi thiệt! Bự chà bá! Không phao! Không áo phao!',.2,.92,'Voi thiệt!|1.8 Bự chà bá!|1.8 Không phao!|1.7 Không áo phao!',[5,7]),
('h3','Tất cả bắt đầu từ, một buổi sáng sớm, ở đảo quốc, Xơ ri Lan ca!',.26,.92,'Tất cả bắt đầu từ… một buổi sáng sớm, ở đảo quốc Sri|1.6 Lanka!|2',[5,9]),
('a1','Ngày hai mươi sáu tháng mười hai, lính hải quân đi tuần dọc bờ biển.',.26,.92,'Ngày 26|2.4 tháng 12,|2.6 lính hải quân đi tuần dọc bờ biển.',[4,7]),
('a2','Nhìn ra khơi, ủa! Con voi nào, đang ráng ngoi đầu lên kìa!',.24,.92,'Nhìn ra khơi, ủa!|1.8 Con voi nào đang ráng ngoi đầu lên kìa!',[4,7]),
('a3','Nó mệt lả! Đuối lắm rồi!',.22,.92,'Nó mệt lả!|1.8 Đuối lắm rồi!',[3]),
('b1','Khoan đã! Voi mà cũng biết bơi hả?',.3,.95,'Khoan đã!|1.8 Voi mà cũng biết bơi hả?',[2]),
('b2','Biết chứ! Chuyên gia nói, trong đám thú trên cạn, voi bơi thuộc hàng giỏi nhất!',.26,.92,'Biết chứ!|1.8 Chuyên gia nói, trong đám thú trên cạn, voi bơi thuộc hàng giỏi nhất!',[2,5,10]),
('b3','Cái vòi giơ lên, thành ống thở, y như thợ lặn!',.24,.92,'Cái vòi giơ lên, thành ống thở, y như thợ lặn!',[4,7]),
('b4','Nặng mấy tấn, mà vẫn nổi phình phình!',.22,.92,'Nặng mấy tấn, mà vẫn nổi phình phình!',[3]),
('c1','Nhưng bơi hoài, không có chỗ nghỉ, thì voi cũng đuối!',.26,.92,'Nhưng bơi hoài không có chỗ nghỉ, thì voi cũng đuối!',[3,7]),
('c2','Hải quân, phóng xuồng ra liền!',.24,.92,'Hải quân phóng xuồng ra liền!',[]),
('c3','Kéo! Kéo! Kéo! Ròng rã, gần một tiếng đồng hồ!',.22,.92,'Kéo!|1.7 Kéo!|1.7 Kéo!|1.7 Ròng rã gần 1|1.4 tiếng đồng hồ!',[3,6]),
('c4','Vô tới bờ, đội bảo vệ thú hoang, đã có mặt lo cho nó!',.24,.92,'Vô tới bờ, đội bảo vệ thú hoang đã có mặt lo cho nó!',[3,8]),
('d1','Mà sao nó ra tới đó? Hải quân, cũng không nói rõ!',.28,.92,'Mà sao nó ra tới đó?|1.8 Hải quân cũng không nói rõ!',[6]),
('e1','Chưa hết! Đây đâu phải lần đầu!',.28,.92,'Chưa hết!|1.8 Đây đâu phải lần đầu!',[2]),
('e2','Năm hai ngàn mười bảy, có con voi trôi ra xa, tới mười lăm cây số!',.24,.92,'Năm 2017,|3.6 có con voi trôi ra xa tới 15|2 cây số!',[2,5,8]),
('e3','Thợ lặn cột dây, kéo suốt, mười hai tiếng!',.24,.92,'Thợ lặn cột dây, kéo suốt 12|2 tiếng!',[4]),
('e4','Chưa đầy hai tuần sau, lại thêm hai con nữa!',.22,.92,'Chưa đầy 2 tuần sau, lại thêm 2 con nữa!',[5]),
('f1','Voi ơi là voi! Đi tắm biển, thì bơi gần bờ thôi nha!',.26,.92,'Voi ơi là voi!|1.8 Đi tắm biển thì bơi gần bờ thôi nha!',[4,8]),
('g1','Theo bạn, con voi này, định bơi đi đâu? Bình luận ngay nhé!',.3,.95,'Theo bạn, con voi này định bơi đi đâu?|1.8 Bình luận ngay nhé!',[5,9]),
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
