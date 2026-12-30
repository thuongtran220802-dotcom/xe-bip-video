import json,warnings,numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
# mã, lời đọc, khoảng nghỉ trước, tốc độ, phụ đề (từ hoặc từ|trọng số; mặc định theo dấu câu), chỗ ngắt dòng
L=[
('h1','Con bồ câu này, là thợ chụp hình!',.12,.92,'Con bồ câu này là thợ chụp hình!',[4]),
('h2','Đeo máy ảnh trước ngực! Bay lên trời! Tách! Tách!',.2,.92,'Đeo máy ảnh trước ngực!|1.8 Bay lên trời!|1.8 Tách!|1.7 Tách!',[5,8]),
('h3','Tất cả bắt đầu từ, một con bồ câu, đi lạc!',.26,.92,'Tất cả bắt đầu từ… một con bồ câu đi lạc!',[5]),
('a1','Hơn một trăm năm trước, ở nước Đức, có ông dược sĩ, nuôi bồ câu để chở thuốc!',.26,.92,'Hơn 100|2.4 năm trước, ở nước Đức, có ông dược sĩ nuôi bồ câu để chở thuốc!',[4,7,11]),
('a2','Bữa nọ, một con bay đi, rồi mất tiêu!',.24,.92,'Bữa nọ, một con bay đi, rồi mất tiêu!',[6]),
('a3','Bốn tuần sau, nó mò về! Mập ú!',.24,.92,'4 tuần sau, nó mò về!|1.8 Mập ú!',[3,6]),
('b1','Khoan đã! Bốn tuần nay, mày ở đâu?',.3,.95,'Khoan đã!|1.8 4 tuần nay, mày ở đâu?',[2]),
('b2','Nghe kể, nó ở ké nhà, một ông đầu bếp! Hèn chi!',.26,.92,'Nghe kể, nó ở ké nhà một ông đầu bếp!|1.8 Hèn chi!',[2,10]),
('b3','Ông dược sĩ nghĩ ra: gắn máy ảnh, coi nó đi đâu!',.24,.92,'Ông dược sĩ nghĩ ra:|1.6 gắn máy ảnh, coi nó đi đâu!',[5,8]),
('c1','Máy ảnh tí hon, nhẹ chừng bốn chục gam!',.26,.92,'Máy ảnh tí hon, nhẹ chừng 40|1.8 gam!',[4]),
('c2','Có hẹn giờ! Đang bay, tự bấm: tách!',.22,.92,'Có hẹn giờ!|1.8 Đang bay, tự bấm: tách!',[3]),
('d1','Ông đem đi xin bằng sáng chế. Bị từ chối!',.28,.92,'Ông đem đi xin bằng sáng chế. Bị từ chối!',[7]),
('d2','Họ không tin, chim mà chở nổi máy ảnh!',.22,.92,'Họ không tin chim mà chở nổi máy ảnh!',[3]),
('d3','Ông đưa ra, mấy tấm hình, chim chụp thiệt! Vậy là được duyệt, năm một ngàn chín trăm lẻ tám!',.24,.92,'Ông đưa ra mấy tấm hình, chim chụp thiệt!|1.8 Vậy là được duyệt, năm 1908!|4',[6,9,13]),
('e1','Coi kỹ tấm này nè! Hai bên, là cái gì vậy?',.28,.92,'Coi kỹ tấm này nè!|1.8 Hai bên là cái gì vậy?',[5]),
('e2','Là hai cái cánh của nó! Tự chụp dính luôn!',.24,.92,'Là hai cái cánh của nó!|1.8 Tự chụp dính luôn!',[6]),
('f1','Rồi bồ câu đi triển lãm! Đáp xuống, là rửa hình liền, bán thành bưu thiếp!',.28,.92,'Rồi bồ câu đi triển lãm!|1.8 Đáp xuống là rửa hình liền, bán thành bưu thiếp!',[6,12]),
('f2','Ông còn chế ra, chiếc xe ngựa chở chuồng chim, kèm luôn phòng rửa hình!',.24,.92,'Ông còn chế ra chiếc xe ngựa chở chuồng chim, kèm luôn phòng rửa hình!',[4,10]),
('f3','Đúng là, flai cam đời đầu, chạy bằng hạt bắp!',.24,.92,'Đúng là flycam|2 đời đầu, chạy bằng hạt bắp!',[5]),
('g1','Nếu nó bay ngang nhà bạn, nó chụp được cái gì? Bình luận ngay nhé!',.3,.95,'Nếu nó bay ngang nhà bạn, nó chụp được cái gì?|1.8 Bình luận ngay nhé!',[6,11]),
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
