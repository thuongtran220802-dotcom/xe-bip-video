import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Hòn đá, hơn ba trăm ký, tự đi, giữa sa mạc!',.12,.92,'Hòn đá hơn 300|2 ký, tự đi giữa sa mạc!',[5]),
('h2','Không ai đẩy! Mà để lại một vệt dài, hàng trăm mét!',.2,.92,'Không ai đẩy! Mà để lại một vệt dài, hàng trăm mét!',[3,9]),
('h3','Tất cả bắt đầu từ, một cái hồ cạn, ở thung lũng chết, nước Mỹ!',.26,.92,'Tất cả bắt đầu từ… một cái hồ cạn, ở Thung lũng Chết, nước Mỹ!',[5,9]),
('a1','Từ năm một chín bốn tám, các nhà khoa học, đã vò đầu bứt tai!',.26,.92,'Từ năm 1948,|3.4 các nhà khoa học đã vò đầu bứt tai!',[3,7]),
('a2','Người đổ cho nam châm! Người đổ cho, người ngoài hành tinh! Có người còn nghi, sinh viên phá!',.2,.92,'Người đổ cho nam châm! Người đổ cho người ngoài hành tinh! Có người còn nghi sinh viên phá!',[5,12,16]),
('a25','Có ông lái hẳn máy bay tới, lấy cánh quạt thổi thử! Vẫn không ra!',.2,.92,'Có ông lái hẳn máy bay tới, lấy cánh quạt thổi thử! Vẫn không ra!',[7,12]),
('a3','Mà lạ cái là, chưa ai thấy tận mắt, hòn đá nhúc nhích!',.24,.92,'Mà lạ cái là, chưa ai thấy tận mắt hòn đá nhúc nhích!',[4,9]),
('b1','Năm hai ngàn mười một, có nhóm đem mười lăm hòn đá, gắn định vị, rồi ngồi chờ!',.26,.92,'Năm 2011,|3.2 có nhóm đem 15|1.8 hòn đá, gắn định vị, rồi ngồi chờ!',[2,8,11]),
('b2','Một ông còn nói, chắc đây là thí nghiệm, chán nhất lịch sử!',.22,.92,'Một ông còn nói, chắc đây là thí nghiệm chán nhất lịch sử!',[4,9]),
('c1','Hai năm sau, họ quay lại! Trời ơi! Nước đóng băng, mỏng như kính cửa sổ!',.26,.92,'Hai năm sau, họ quay lại! Trời ơi! Nước đóng băng, mỏng như kính cửa sổ!',[6,8,11]),
('c2','Nắng lên, băng nứt lốp bốp! Rồi hơn sáu chục hòn đá, rủ nhau đi!',.22,.92,'Nắng lên, băng nứt lốp bốp! Rồi hơn 60|2 hòn đá, rủ nhau đi!',[2,6,11]),
('d1','Khoan đã! Chắc gió phải mạnh như bão? Không hề! Gió nhè nhẹ thôi!',.3,.95,'Khoan đã!|1.8 Chắc gió phải mạnh như bão?|1.8 Không hề! Gió nhè nhẹ thôi!',[2,8,10]),
('d2','Gió, đẩy băng! Băng, đẩy đá! Đá trượt trên bùn! Chậm, như em bé bò!',.22,.92,'Gió đẩy băng! Băng đẩy đá! Đá trượt trên bùn! Chậm như em bé bò!',[3,6,10]),
('e1','Băng tan, nước cạn, chỉ còn vệt đường! Nhìn vô, cứ như đá có phép!',.26,.92,'Băng tan, nước cạn, chỉ còn vệt đường! Nhìn vô, cứ như đá có phép!',[4,8]),
('e2','Có hòn nằm im, cả chục năm, mới chịu đi một lần!',.22,.92,'Có hòn nằm im cả chục năm, mới chịu đi một lần!',[7]),
('e3','Còn mấy hòn bự nhất, bữa đó, vẫn chưa bắt được quả tang!',.2,.92,'Còn mấy hòn bự nhất, bữa đó vẫn chưa bắt được quả tang!',[5]),
('g1','Theo bạn, hòn đá này, đang đi đâu vậy? Bình luận ngay nhé!',.3,.95,'Theo bạn, hòn đá này đang đi đâu vậy?|1.8 Bình luận ngay nhé!',[5,9]),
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
