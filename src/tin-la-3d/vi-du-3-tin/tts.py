import sys, json, warnings, numpy as np
warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
v=PiperVoice.load('/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
L=[
('h1','Ba tin hót khắp thế giới đêm nay!',1.0),
('h2','Tin cuối đang bay trên đầu bạn!',1.0),
('n3','Tin số ba!',1.35),
('a1','Trung Quốc vừa mở công viên băng lớn nhất từ trước đến nay!',.9),
('a2','Cầu trượt băng dài hơn năm trăm mét, ai dám trượt?',.92),
('n2','Tin số hai!',1.35),
('b1','Mỹ cho phép xờ pây ích phóng tới một triệu vệ tinh ây ai!',.92),
('b2','Gấp gần sáu mươi lần hiện nay!',.92),
('b3','Các nhà thiên văn lo sau này khó ngắm sao!',.92),
('n1','Tin số một!',1.35),
('c1','Ông già Nô en đang bay, và ra đa quân đội dõi theo từng phút!',.92),
('c2','Tất cả bắt đầu từ một em bé gọi nhầm số, năm một chín năm lăm!',.92),
('d1','Bạn thấy tin nào sốc nhất? Bình luận ngay nhé!',.95),
]
out={}
for k,t,ls in L:
    a=np.concatenate([c.audio_float_array for c in v.synthesize(t,SynthesisConfig(length_scale=ls,noise_scale=0.45,noise_w_scale=0.5))])
    sr=v.config.sample_rate
    i=np.where(abs(a)>0.006)[0]; a=a[max(0,i[0]-900):i[-1]+900]
    np.save(f'v_{k}.npy',a); out[k]=round(len(a)/sr,2)
print(sr,out,round(sum(out.values()),2))
json.dump({'sr':sr,'d':out,'t':{k:t for k,t,_ in L}},open('v.json','w'))
