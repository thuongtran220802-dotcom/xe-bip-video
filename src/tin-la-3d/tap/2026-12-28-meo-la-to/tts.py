import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Con mèo này, meo một phát, to ngang cái máy hút bụi!',.12,.92,'Con mèo này meo một phát, to ngang cái máy hút bụi!',[3,6]),
('h2','Kỷ lục thế giới! Mới công bố tháng này luôn đó!',.2,.92,'Kỷ lục thế giới!|1.8 Mới công bố tháng này luôn đó!',[4]),
('h3','Tất cả bắt đầu từ, một cục bông trắng, bị điếc!',.26,.92,'Tất cả bắt đầu từ… một cục bông trắng bị điếc!',[5]),
('a1','Nó tên Đô nớt, tức là bánh vòng! Sống ở nước Anh!',.26,.92,'Nó tên Donut,|1.8 tức là bánh vòng!|1.8 Sống ở nước Anh!',[3,7]),
('a2','Mỗi lần không thấy chủ đâu, là nó la làng liền!',.24,.92,'Mỗi lần không thấy chủ đâu, là nó la làng liền!',[6]),
('a3','Mà nó bị điếc! Nên chắc nó đâu biết, mình ồn tới cỡ nào!',.24,.92,'Mà nó bị điếc!|1.8 Nên chắc nó đâu biết mình ồn tới cỡ nào!',[4,9]),
('b1','Thế là giám khảo Ghi nét, tới tận nhà nghe thử!',.28,.92,'Thế là giám khảo Guinness tới tận nhà nghe thử!',[5]),
('b2','Bật máy quay lên! Cả phòng nín thở! Ba! Hai! Một!',.22,.92,'Bật máy quay lên!|1.8 Cả phòng nín thở!|1.8 3!|1.7 2!|1.7 1!',[4,8]),
('b3','Ủa? Nó im re! Nhìn chằm chằm, không thèm kêu!',.42,.95,'Ủa?|1.8 Nó im re!|1.8 Nhìn chằm chằm, không thèm kêu!',[4]),
('b4','Thế là lần đầu, trượt kỷ lục!',.24,.92,'Thế là lần đầu… trượt kỷ lục!',[]),
('c1','Chờ lúc ở nhà, không ai quay phim, nó mới trổ tài!',.3,.92,'Chờ lúc ở nhà, không ai quay phim, nó mới trổ tài!',[4,8]),
('c2','Tám mươi hai phẩy bảy, đề xi ben!',1.6,.92,'82,7|5 đề-xi-ben!',[]),
('c3','Tức là ồn y như, một quán ăn đông nghẹt khách!',.24,.92,'Tức là ồn y như một quán ăn đông nghẹt khách!',[5]),
('d1','Khoan đã! Chủ nó nói, đó chưa phải tiếng to nhất đâu!',.3,.95,'Khoan đã!|1.8 Chủ nó nói, đó chưa phải tiếng to nhất đâu!',[2,5]),
('d2','Trời ơi! Vậy to nhất, chắc bay nóc nhà luôn quá!',.24,.92,'Trời ơi!|1.8 Vậy to nhất chắc bay nóc nhà luôn quá!',[2,5]),
('e1','Mà nè, nhiều chuyên gia nói, mèo lớn ít khi meo với nhau!',.28,.92,'Mà nè, nhiều chuyên gia nói, mèo lớn ít khi meo với nhau!',[6]),
('e2','Tiếng meo đó, chủ yếu, là để dành cho con người!',.22,.92,'Tiếng meo đó chủ yếu là để dành cho con người!',[5]),
('e3','Nên nó meo với bạn, là đang nói chuyện với bạn á!',.24,.92,'Nên nó meo với bạn, là đang nói chuyện với bạn á!',[5]),
('f1','Còn Đô nớt, giờ có hơn một triệu người theo dõi! Ôm luôn hai kỷ lục!',.28,.92,'Còn Donut, giờ có hơn 1 triệu người theo dõi!|1.8 Ôm luôn 2 kỷ lục!',[2,6,10]),
('g1','Mèo nhà bạn, la to cỡ nào? Một tới mười, chấm điểm ngay nhé!',.3,.95,'Mèo nhà bạn la to cỡ nào?|1.8 1 tới 10, chấm điểm ngay nhé!',[3,7]),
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
