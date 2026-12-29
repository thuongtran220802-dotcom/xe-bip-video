import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Con thú này đi ị, ra toàn khối vuông!',.12,.92,'Con thú này đi ị, ra toàn khối vuông!',[5]),
('h2','Vuông như cục xúc xắc! Xếp chồng lên được luôn!',.2,.92,'Vuông như cục xúc xắc!|1.8 Xếp chồng lên được luôn!',[5]),
('h3','Tất cả bắt đầu từ, một cục phân, nằm trên hòn đá!',.26,.92,'Tất cả bắt đầu từ… một cục phân nằm trên hòn đá!',[5]),
('a1','Thủ phạm, là con uôm bát! Mập ú, lông xù, sống ở Úc!',.26,.92,'Thủ phạm là con wombat!|2.6 Mập ú, lông xù, sống ở Úc!',[5]),
('a2','Mỗi đêm, nó cho ra lò, tám chục tới một trăm cục!',.24,.92,'Mỗi đêm, nó cho ra lò 80|2 tới 100|2 cục!',[6]),
('a3','Cả thế giới, chỉ có mình nó, làm được vậy thôi!',.24,.92,'Cả thế giới chỉ có mình nó làm được vậy thôi!',[7]),
('b1','Khoan đã! Vậy là chỗ đó của nó, cũng hình vuông hả?',.3,.95,'Khoan đã!|1.8 Vậy là chỗ đó của nó cũng hình vuông hả?',[2,8]),
('b2','Không hề! Chỗ đó, vẫn tròn vo, như ai thôi!',.26,.92,'Không hề!|1.8 Chỗ đó vẫn tròn vo như ai thôi!',[2]),
('c1','Các nhà khoa học, quyết tìm cho ra!',.28,.92,'Các nhà khoa học quyết tìm cho ra!',[4]),
('c2','Bí mật nằm trong ruột! Chỗ thì mềm! Chỗ thì cứng!',.22,.92,'Bí mật nằm trong ruột!|1.8 Chỗ thì mềm!|1.7 Chỗ thì cứng!',[5,8]),
('c3','Bóp, bóp! Nặn, nặn! Y như cái máy đóng gạch!',.22,.92,'Bóp bóp!|1.8 Nặn nặn!|1.8 Y như cái máy đóng gạch!',[4]),
('c4','Lại còn khô queo! Vì nó tiêu hóa, tới chừng hai tuần!',.24,.92,'Lại còn khô queo!|1.8 Vì nó tiêu hóa tới chừng 2 tuần!',[4]),
('d1','Mà vuông để làm gì? Để khỏi lăn đi mất!',.28,.92,'Mà vuông để làm gì?|1.8 Để khỏi lăn đi mất!',[5]),
('d2','Nó chất lên đá, như cắm bảng: Nhà tui nè, đừng có vô!',.24,.92,'Nó chất lên đá, như cắm bảng:|1.6 Nhà tui nè, đừng có vô!',[4,7]),
('e1','Nghiên cứu này, đoạt luôn giải I nô ben, năm hai ngàn mười chín!',.28,.92,'Nghiên cứu này đoạt luôn giải Ig|1 Nobel,|1.8 năm 2019!|3',[3,8]),
('e2','Giải cho nghiên cứu, làm người ta cười, rồi mới suy nghĩ!',.24,.92,'Giải cho nghiên cứu làm người ta cười, rồi mới suy nghĩ!',[4,8]),
('f1','Chưa hết! Mập vậy, mà chạy tới bốn chục cây số giờ!',.28,.92,'Chưa hết!|1.8 Mập vậy mà chạy tới 40|2 km/giờ!|2.4',[2,6]),
('f2','Gặp kẻ thù, nó chui vô hang, lấy mông bít cửa! Cứng ngắc!',.24,.92,'Gặp kẻ thù, nó chui vô hang, lấy mông bít cửa!|1.8 Cứng ngắc!',[3,7,11]),
('f3','Còn cái túi đựng con, quay ngược ra sau! Để đào đất, khỏi văng trúng em bé!',.24,.92,'Còn cái túi đựng con quay ngược ra sau!|1.8 Để đào đất khỏi văng trúng em bé!',[5,9,12]),
('g1','Cho bạn một trăm khối này, bạn xây cái gì? Bình luận ngay nhé!',.3,.95,'Cho bạn 100|2 khối này, bạn xây cái gì?|1.8 Bình luận ngay nhé!',[5,9]),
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
