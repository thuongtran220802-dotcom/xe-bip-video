import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Có con chim, tự đi siêu thị, mà khỏi trả tiền!',.12,.92,'Có con chim, tự đi siêu thị, mà khỏi trả tiền!',[3,7]),
('h2','Nó chui vô tủ kính, chọn tôm, ngậm một con, rồi bay luôn!',.2,.92,'Nó chui vô tủ kính, chọn tôm, ngậm một con, rồi bay luôn!',[5,7,10]),
('h3','Tất cả bắt đầu từ, một chị khách, đi mua tôm về nấu bữa tối!',.26,.92,'Tất cả bắt đầu từ… một chị khách, đi mua tôm về nấu bữa tối!',[5,8]),
('a1','Ở một siêu thị, tại Tếch xát, nước Mỹ!',.26,.92,'Ở một siêu thị, tại Texas,|2 nước Mỹ!',[4]),
('a2','Chị ngó vô tủ hải sản, ủa? Có ai đó, đang lựa trước rồi!',.22,.92,'Chị ngó vô tủ hải sản, ủa?|1.8 Có ai đó đang lựa trước rồi!',[6,7]),
('a3','Nó nhảy lò cò trên đá lạnh! Mổ thử con này, ngó qua con kia!',.24,.92,'Nó nhảy lò cò trên đá lạnh! Mổ thử con này, ngó qua con kia!',[7,11]),
('a4','Rồi, chốt đơn! Ngậm con tôm đó, vỗ cánh bay mất!',.22,.92,'Rồi chốt đơn!|1.8 Ngậm con tôm đó, vỗ cánh bay mất!',[3,7]),
('b1','Còn chị khách? Thôi, khỏi mua tôm nữa!',.26,.92,'Còn chị khách?|1.8 Thôi, khỏi mua tôm nữa!',[3]),
('b2','Siêu thị phải bỏ hết chỗ tôm đó, rồi chùi sạch cả cái tủ!',.24,.92,'Siêu thị phải bỏ hết chỗ tôm đó, rồi chùi sạch cả cái tủ!',[4,8]),
('b3','Đoạn phim đó, hơn một trăm ngàn người thả tim!',.24,.92,'Đoạn phim đó, hơn 100.000|2.6 người thả tim!',[3]),
('b4','Có người còn đùa: nghe nói, nó là khách quen!',.22,.92,'Có người còn đùa: nghe nói, nó là khách quen!',[4]),
('c1','Khoan đã! Chim gì, mà khôn dữ vậy?',.3,.95,'Khoan đã!|1.8 Chim gì mà khôn dữ vậy?',[2]),
('c2','Nhìn hình, người ta đoán, nó là chim Grác cồ! Loài này, nổi tiếng thông minh!',.24,.92,'Nhìn hình, người ta đoán, nó là chim Grackle!|2.4 Loài này nổi tiếng thông minh!',[5,9]),
('d1','Khoa học từng bắt nó đi thi! Đậu phộng nổi trong ống nước, mỏ với không tới!',.26,.92,'Khoa học từng bắt nó đi thi! Đậu phộng nổi trong ống nước, mỏ với không tới!',[7,13]),
('d2','Nó gắp sỏi, bỏ vô ống! Nước dâng lên, đậu phộng lên tới miệng!',.22,.92,'Nó gắp sỏi, bỏ vô ống! Nước dâng lên, đậu phộng lên tới miệng!',[6,9]),
('d3','Giống hệt truyện con quạ, với bình nước!',.22,.92,'Giống hệt truyện con quạ với bình nước!',[3]),
('e1','Hơn năm trăm năm trước, vua Át tếch, cho rước nó về tận kinh đô, cấm ai ném đá!',.26,.92,'Hơn 500|2 năm trước, vua Aztec|2 cho rước nó về tận kinh đô, cấm ai ném đá!',[4,6,13]),
('e2','Hồi đó, vua rước về! Bây giờ, tự đi chợ luôn!',.22,.92,'Hồi đó, vua rước về! Bây giờ, tự đi chợ luôn!',[5]),
('g1','Nếu nó bay vô bếp nhà bạn, nó lấy món gì đầu tiên? Bình luận ngay nhé!',.3,.95,'Nếu nó bay vô bếp nhà bạn, nó lấy món gì đầu tiên?|1.8 Bình luận ngay nhé!',[7,13]),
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
