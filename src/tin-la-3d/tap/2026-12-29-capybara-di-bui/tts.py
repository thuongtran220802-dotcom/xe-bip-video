import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Con ca pi ba ra này, trốn nhà đi bụi, gần bốn ngày!',.12,.92,'Con capybara|2.4 này trốn nhà đi bụi gần 4 ngày!',[3,7]),
('h2','Cả đội cứu hộ, tìm đỏ con mắt, mà không ra!',.2,.92,'Cả đội cứu hộ tìm đỏ con mắt mà không ra!',[4,8]),
('h3','Tất cả bắt đầu từ, một đêm khuya, ở Thái Lan!',.26,.92,'Tất cả bắt đầu từ… một đêm khuya, ở Thái Lan!',[5]),
('a1','Một giờ rưỡi sáng! Đội cứu hộ ở Pai, nhận tin báo!',.26,.92,'1|1 giờ rưỡi sáng!|1.8 Đội cứu hộ ở Pai nhận tin báo!',[4]),
('a2','Hai con ca pi ba ra, vừa xổng khỏi nhà!',.22,.92,'2|1 con capybara|2.6 vừa xổng khỏi nhà!',[3]),
('a3','Một con, được ôm về liền! Bự chảng luôn!',.24,.92,'Một con được ôm về liền!|1.8 Bự chảng luôn!',[6]),
('b1','Con còn lại, tên là Ca pi! Tiếng Thái, nghĩa là mắm tôm!',.28,.92,'Con còn lại tên là Kapi!|2.4 Tiếng Thái nghĩa là mắm tôm!',[6]),
('b2','Vậy mà con mắm tôm này, trốn không ai ngửi ra!',.24,.92,'Vậy mà con mắm tôm này trốn không ai ngửi ra!',[6]),
('c1','Tìm trên bờ! Tìm dưới nước! Hai chiếc phờ lai cam, bay hoài không thấy!',.26,.92,'Tìm trên bờ!|1.7 Tìm dưới nước!|1.7 2 chiếc flycam|2.4 bay hoài không thấy!',[3,6,9]),
('c2','Bên bờ sông, chỉ thấy dấu chân, với một mớ phân!',.24,.92,'Bên bờ sông chỉ thấy dấu chân, với một mớ phân!',[3,7]),
('d1','Khoan đã! Nhìn nó lù đù vậy thôi, chứ bơi siêu lắm!',.3,.95,'Khoan đã!|1.8 Nhìn nó lù đù vậy thôi, chứ bơi siêu lắm!',[2,8]),
('d2','Chân có màng! Nín thở dưới nước, tới năm phút lận!',.22,.92,'Chân có màng!|1.8 Nín thở dưới nước tới 5 phút lận!',[3,7]),
('d3','Loài gặm nhấm to nhất thế giới! Bà con, với chuột lang!',.24,.92,'Loài gặm nhấm to nhất thế giới!|1.8 Bà con với chuột lang!',[3,7]),
('e1','Một ngày! Hai ngày! Ba ngày! Dân mạng hóng muốn xỉu!',.28,.92,'1 ngày!|1.7 2 ngày!|1.7 3 ngày!|1.7 Dân mạng hóng muốn xỉu!',[2,4,6]),
('e2','Rồi gần nửa đêm, ngày mười chín tháng mười hai…',.26,.92,'Rồi gần nửa đêm, ngày 19|2 tháng 12…|2',[4]),
('e3','Cộp! Cộp! Cộp! Nó tự đi bộ về nhà!',.3,.95,'Cộp!|1.7 Cộp!|1.7 Cộp!|1.7 Nó tự đi bộ về nhà!',[3]),
('f1','Đứng chình ình trước cửa, chờ chủ ra mở!',.26,.92,'Đứng chình ình trước cửa, chờ chủ ra mở!',[5]),
('f2','Mặt tỉnh bơ, như mới đi chợ về!',.22,.92,'Mặt tỉnh bơ, như mới đi chợ về!',[3]),
('f3','Đội cứu hộ trêu: Đi một mình, về một mình, đúng là dân chơi!',.28,.92,'Đội cứu hộ trêu:|1.6 Đi một mình, về một mình, đúng là dân chơi!',[4,10]),
('f4','Dân mạng thì đoán: Đi bụi cực quá, về nhà sướng hơn!',.24,.92,'Dân mạng thì đoán:|1.6 Đi bụi cực quá, về nhà sướng hơn!',[4,8]),
('g1','Theo bạn, bốn ngày đó, nó đi đâu chơi? Bình luận ngay nhé!',.3,.95,'Theo bạn, 4 ngày đó nó đi đâu chơi?|1.8 Bình luận ngay nhé!',[5,9]),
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
