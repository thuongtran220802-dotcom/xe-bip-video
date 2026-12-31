import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Có một đất nước, làm mất nguyên một ngày!',.12,.92,'Có một đất nước, làm mất nguyên một ngày!',[4]),
('h2','Tối thứ năm đi ngủ, mở mắt ra, là thứ bảy!',.2,.92,'Tối thứ Năm đi ngủ, mở mắt ra là thứ Bảy!',[5]),
('h3','Tất cả bắt đầu từ, một đường kẻ vô hình, giữa Thái Bình Dương!',.26,.92,'Tất cả bắt đầu từ… một đường kẻ vô hình, giữa Thái Bình Dương!',[5,10]),
('a1','Đó là đường đổi ngày! Bên này thứ sáu, bên kia đã thứ bảy!',.26,.92,'Đó là đường đổi ngày!|1.8 Bên này thứ Sáu, bên kia đã thứ Bảy!',[5]),
('a2','Đảo quốc Xa mô a, hồi đó, nằm ngay bên trễ!',.22,.92,'Đảo quốc Samoa,|2.4 hồi đó nằm ngay bên trễ!',[3]),
('b1','Mà bạn hàng lớn, lại là Úc, với Niu Di Lân!',.24,.92,'Mà bạn hàng lớn lại là Úc, với New Zealand!|2',[4]),
('b2','Bên này đi làm, bên kia nghỉ cuối tuần! Bên này nghỉ, bên kia đi làm!',.22,.92,'Bên này đi làm, bên kia nghỉ cuối tuần!|1.8 Bên này nghỉ, bên kia đi làm!',[4,9]),
('b3','Mỗi tuần, mất toi hai ngày làm ăn!',.22,.92,'Mỗi tuần mất toi 2 ngày làm ăn!',[]),
('c1','Cuối năm hai ngàn mười một, cả nước, nhảy qua bên kia luôn!',.26,.92,'Cuối năm 2011,|3.4 cả nước nhảy qua bên kia luôn!',[3]),
('c2','Đúng nửa đêm hai mươi chín, chuông reo vang, bùm! Qua thẳng ba mươi mốt!',.24,.92,'Đúng nửa đêm 29,|2.6 chuông reo vang, bùm!|1.8 Qua thẳng 31!|2.4',[4,8]),
('c3','Ngày ba mươi, biến mất khỏi lịch!',.22,.92,'Ngày 30,|2 biến mất khỏi lịch!',[]),
('d1','Khoan đã! Vậy ngày đó, có được trả lương không?',.3,.95,'Khoan đã!|1.8 Vậy ngày đó có được trả lương không?',[2]),
('d2','Có luôn! Không đi làm, vẫn có lương! Khách sạn, cũng khỏi tính tiền đêm đó!',.24,.92,'Có luôn!|1.8 Không đi làm, vẫn có lương!|1.8 Khách sạn cũng khỏi tính tiền đêm đó!',[2,8]),
('d3','Chỉ tội ai sinh ngày ba mươi, năm đó khỏi thổi nến!',.22,.92,'Chỉ tội ai sinh ngày 30,|2 năm đó khỏi thổi nến!',[6]),
('e1','Mà năm một tám chín hai, họ từng nhảy ngược lại, nên ngày bốn tháng bảy, xài tới hai lần!',.28,.92,'Mà năm 1892,|3.4 họ từng nhảy ngược lại, nên ngày 4/7,|2.4 xài tới 2 lần!',[3,8]),
('f1','Còn đảo hàng xóm, cách có hơn trăm cây số, vẫn ở lại ngày hôm qua!',.26,.92,'Còn đảo hàng xóm, cách có hơn 100|1.2 cây số, vẫn ở lại ngày hôm qua!',[4,10]),
('f2','Bay chưa tới một tiếng, là quay về hôm trước! Ăn sinh nhật, được hai lần!',.22,.92,'Bay chưa tới 1 tiếng, là quay về hôm trước!|1.8 Ăn sinh nhật được 2 lần!',[5,10]),
('f3','Giao thừa này, Xa mô a đón năm mới, trước Việt Nam sáu tiếng!',.26,.92,'Giao thừa này, Samoa|2.4 đón năm mới trước Việt Nam 6 tiếng!',[3,7]),
('g1','Nếu được xóa một ngày trong tuần, bạn xóa ngày nào? Bình luận ngay nhé!',.3,.95,'Nếu được xóa một ngày trong tuần, bạn xóa ngày nào?|1.8 Bình luận ngay nhé!',[4,7,11]),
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
