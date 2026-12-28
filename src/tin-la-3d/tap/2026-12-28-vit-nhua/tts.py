import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Một bầy vịt nhựa, vượt cả đại dương! Chuyện có thật luôn!',.12,.92,'Một bầy vịt nhựa vượt cả đại dương!|1.8 Chuyện có thật luôn!',[4,8]),
('h2','Không động cơ, không ai lái, mà trôi mấy ngàn cây số!',.2,.92,'Không động cơ, không ai lái, mà trôi mấy ngàn cây số!',[6]),
('h3','Tất cả bắt đầu từ, một cơn bão, năm một chín chín hai!',.26,.92,'Tất cả bắt đầu từ… một cơn bão năm 1992!|4.2',[5]),
('a1','Một con tàu chở hàng, đang đi từ Hồng Kông qua Mỹ!',.26,.92,'Một con tàu chở hàng, đang đi từ Hồng Kông qua Mỹ!',[5]),
('a2','Sóng đánh cái rầm! Mười hai thùng hàng, rớt xuống biển!',.22,.92,'Sóng đánh cái RẦM!|1.8 12|1.8 thùng hàng rớt xuống biển!',[4]),
('a3','Một thùng bung ra! Hai mươi tám ngàn tám trăm món đồ chơi!',.24,.92,'Một thùng bung ra!|1.8 28.800|6 món đồ chơi!',[4]),
('b1','Khoan đã! Đâu phải toàn là vịt! Mỗi hộp, có bốn con khác nhau!',.3,.95,'Khoan đã!|1.8 Đâu phải toàn là vịt!|1.8 Mỗi hộp có 4 con khác nhau!',[2,7]),
('b2','Vịt vàng! Hải ly đỏ! Rùa xanh dương! Ếch xanh lá!',.22,.95,'Vịt vàng!|1.7 Hải ly đỏ!|1.7 Rùa xanh dương!|1.7 Ếch xanh lá!',[2,5,8]),
('b3','Cả bọn không có lỗ! Nước không vô được, nên nổi hoài luôn!',.24,.92,'Cả bọn không có lỗ!|1.8 Nước không vô được, nên nổi hoài luôn!',[5,9]),
('c1','Mấy tháng sau, ở bờ biển A lát xca! Ủa, đồ chơi ở đâu ra vậy?',.28,.92,'Mấy tháng sau, ở bờ biển Alaska!|1.8 Ủa, đồ chơi ở đâu ra vậy?',[3,7]),
('c2','Tụi nó đã trôi, hơn ba ngàn cây số!',.22,.92,'Tụi nó đã trôi hơn 3.000|1.8 cây số!',[]),
('d1','Hai nhà nghiên cứu biển, vừa nghe tin, là mê liền!',.28,.92,'Hai nhà nghiên cứu biển vừa nghe tin là mê liền!',[5]),
('d2','Nhờ bầy đồ chơi, họ dò được, dòng nước chảy giữa đại dương!',.22,.92,'Nhờ bầy đồ chơi, họ dò được dòng nước chảy giữa đại dương!',[4,7]),
('d3','Đoán trước chỗ tụi nó dạt vô, mà trúng thiệt!',.22,.92,'Đoán trước chỗ tụi nó dạt vô, mà trúng thiệt!',[7]),
('e1','Có dòng nước xoay vòng khổng lồ! Đi một vòng, mất chừng ba năm!',.28,.92,'Có dòng nước xoay vòng khổng lồ!|1.8 Đi một vòng mất chừng 3 năm!',[3,7]),
('e2','Có con bị kẹt trong băng Bắc Cực! Lạnh teo luôn!',.24,.92,'Có con bị kẹt trong băng Bắc Cực!|1.8 Lạnh teo luôn!',[4,8]),
('e3','Có một con ếch, được thấy ở tận Scốt len!',.24,.92,'Có một con ếch được thấy ở tận Scotland!',[4]),
('f1','Phơi nắng riết, vịt với hải ly, phai thành trắng bóc!',.28,.92,'Phơi nắng riết, vịt với hải ly phai thành trắng bóc!',[3,7]),
('f2','Còn rùa với ếch, vẫn xanh lè! Lì thiệt chứ!',.22,.92,'Còn rùa với ếch vẫn xanh lè!|1.8 Lì thiệt chứ!',[4]),
('g1','Vịt, hải ly, rùa, hay ếch? Bạn chọn con nào? Bình luận ngay nhé!',.3,.95,'Vịt, hải ly, rùa, hay ếch?|1.8 Bạn chọn con nào?|1.8 Bình luận ngay nhé!',[6,10]),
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
