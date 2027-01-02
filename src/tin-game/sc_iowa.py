import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
S1='KMAland 31/12/2026, Yahoo (KCAU) 31/12, Bloomberg Law 31/12'
S2='Văn phòng Tổng chưởng lý Iowa, 14/5/2026 (chính thức)'
SRC={'src':S1,'hook':S1,'who':S1,'sue':'KMAland; Western Iowa Today 16/12/2025','claim':'Western Iowa Today 16/12/2025 (cáo buộc)','polk':S2,'money':S1,'three':S1,'split':'KMAland, Yahoo (KCAU) 31/12/2026','rest':'KMAland, Yahoo (KCAU)','texas':'Tập trước: Texas 23/12/2026','age':'KMAland (chỉ một bài tóm tắt)','contact':'KMAland (chỉ một bài tóm tắt)','alert':'KMAland (chỉ một bài tóm tắt)','caveat1':'KMAland (chỉ một bài tóm tắt)','term':'KMAland','blame':'Các bài đã đọc không nêu','tip2':'Roblox, trang Parental Controls (chính thức)','tip3':'Nghị định 147/2024/NĐ-CP, Điều 39','src2':S1+'; '+S2}
SHAKE={'hook':.1,'debt':.2}
SOFT=()
COVER=('20 TRIỆU','ĐÔ!','IOWA DÀN XẾP VỚI ROBLOX')
WHO={tag:who for who,_,tag,_ in script.EP['iowa']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
def bg(t,c=Y,s=130,x=1350,y=300,w=900,dl=0):return ('big',x,y,1,{'txt':t,'size':s,'w':w,'c':c,'dl':dl})
def doc(h,sub,st,sc,sd=1.0):return ('doc',1300,500,1.0,{'h':h,'sub':sub,'stamp':st,'sc':sc,'sd':sd})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('coinrain',1250,450,1.1),bg('20 TRIỆU ĐÔ',s=120,x=1400,y=780,w=900),pl('IOWA VS ROBLOX',B_,s=46,x=1500,y=250,dl=.5)],mood='shock'),
'boss':dict(bg='room',props=[('bag',1250,560,1.4),pl('CÀ PHÊ CẢ NĂM CỦA SẾP',R,s=46,x=1300,y=830)],mood='shock'),
'src':dict(bg='grad:#2f8a5a:#3aa36c',props=[doc('BÁO MỸ, 30-31/12','dàn xếp 20 triệu đô','3 TRANG TIN',G_)],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'VÌ SAO IOWA KIỆN ROBLOX?',('#d83a5a','#ee5272')),mood='n'),
'who':dict(bg='world',props=[('flags',1250,330,.9,{'f':[('IOWA','#3a6ad8')]}),('court',1350,620,.9),pl('TỔNG CHƯỞNG LÝ BANG',B_,s=44,x=1400,y=860)],mood='n'),
'sue':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('cal',1150,480,1.2,{'m':'THÁNG 12','dd':'2025'}),('gavel',1650,700,.7),pl('LUẬT CHỐNG GIAN LẬN',B_,s=40,x=1450,y=260,dl=.6)],mood='n'),
'claim':dict(bg='night',props=[('warn',1250,450,1.1),pl('ĐÂY LÀ CÁO BUỘC',R,s=54,x=1300,y=800)],mood='n'),
'debt':dict(bg='room',props=[('bubbles',0,0,1,{'b':[('Nợ tiền điện!',1300,320,600)]}),('bag',1650,700,1.0)],mood='sly'),
'polk':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('court',1250,540,1.1),('cal',1700,430,.8,{'m':'THÁNG 5','dd':'13'}),pl('TÒA QUẬN POLK',B_,s=44,x=1250,y=250)],mood='n'),
'sleep':dict(bg='night',props=[('zzz',1300,430,1.3),('moon',1650,260,.8),pl('KHÓ NGỦ',R,s=56,x=1300,y=800)],mood='sly'),
'turn':dict(bg='dusk',props=[('arrow',1250,480,1.4,{'up':True,'c':'#ff9a2e'}),pl('CUỐI NĂM: RẼ HƯỚNG',R,s=50,x=1400,y=860)],mood='shock'),
'm2':dict(myst=(2,'20 TRIỆU ĐÔ ĐI ĐÂU?',('#2a7ad8','#3f92f0')),mood='n'),
'money':dict(bg='sun:#2a2f8a:#3a42ae',props=[('coinrain',1300,500,1.2),('cal',1700,430,.85,{'m':'THÁNG 12','dd':'30'}),bg('20 TRIỆU',s=120,x=1150,y=300,w=700)],mood='n'),
'three':dict(bg='grad:#2f8a5a:#3aa36c',props=[('check',1200,470,1.0),('check',1500,470,1.0),('check',1800,470,1.0),pl('3 TRANG CÙNG NÊU',G_,s=46,x=1500,y=820)],mood='n'),
'split':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bars',1000,820,1.0,{'v':[(100,'#3a6ad8','10 TRIỆU'),(50,'#ff9a2e','5 TRIỆU')]})],mood='n'),
'math':dict(bg='ground:#ffd9a0:#ffb877',props=[bg('10 + 5 = 15',c=B_,s=110,x=1350,y=420,w=900),('stars',1400,700,.9,{'n':7})],mood='smile'),
'rest':dict(bg='dusk',props=[('mag',1250,500,1.1),pl('5 TRIỆU CÒN LẠI: CHƯA RÕ',R,s=44,x=1350,y=820)],mood='n'),
'texas':dict(bg='world',props=[('flags',1100,330,.8,{'f':[('TEXAS','#d8263c')]}),('coinrain',1500,520,.9),pl('75 TRIỆU ĐÔ, 23/12',B_,s=46,x=1400,y=860)],mood='n'),
'busy':dict(bg='room',props=[('clock',1300,470,1.2,{'sp':3}),pl('HAI BANG MỘT TUẦN',R,s=48,x=1300,y=800)],mood='shock'),
'must':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('steps',1000,780,.9,{'n':4,'du':2.4}),pl('NGOÀI TRẢ TIỀN?',R,s=56,x=1500,y=260,dl=.5)],mood='n'),
'age':dict(bg='sun:#7a3ae0:#9a5af0',props=[('cal',1250,470,1.3,{'m':'TUỔI','dd':'?'}),('check',1700,450,.9),pl('KIỂM TRA TUỔI CHẶT HƠN',G_,s=40,x=1400,y=850)],mood='n'),
'contact':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1100,520,.8,{'msgs':[('Người lạ nhắn',R),('Bị chặn',G_)]}),('lock',1650,500,1.1,{'closed':1})],mood='n'),
'alert':dict(bg='night',props=[('bell',1300,380,1.4),pl('BÁO CHO PHỤ HUYNH',G_,s=46,x=1300,y=800)],mood='n'),
'caveat1':dict(bg='grad:#2a3a5a:#3a5a8a',props=[doc('BẢN TÓM TẮT','chỉ một bài nêu','CHƯA NGUYÊN VĂN','#e08a10',1.2)],mood='n'),
'term':dict(bg='dusk',props=[('mag',1250,500,1.1),pl('TỆP TOÀN VĂN: CHƯA ĐỌC',R,s=44,x=1350,y=830)],mood='n'),
'boss2':dict(bg='room',props=[('bubbles',0,0,1,{'b':[('Họp xong, chưa biết làm gì!',1350,320,780)]}),('zzz',1700,650,.9)],mood='sly'),
'blame':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('scale',1300,520,.85,{'lt':'NHẬN LỖI?','rt':'CHƯA NÓI','tilt':.0})],mood='n'),
'settle':dict(bg='world',props=[('court',1250,540,1.1),('gavel',1700,720,.7),pl('DÀN XẾP, KHÔNG PHẢI PHÁN QUYẾT',B_,s=36,x=1300,y=860)],mood='n'),
'm3':dict(myst=(3,'LIÊN QUAN GÌ NHÀ MÌNH?',('#e08a10','#f5a42a')),mood='n'),
'vn':dict(bg='ground:#ffd9a0:#ffb877',props=[('flags',1150,330,.8,{'f':[('IOWA','#3a6ad8')]}),('cross',1650,500,1.1),pl('KHÔNG TỰ ĐỔI LUẬT VIỆT NAM',R,s=40,x=1400,y=850)],mood='n'),
'trend':dict(bg='grad:#2f8a5a:#3aa36c',props=[('cal',1050,470,1.0,{'m':'23/12','dd':'TX'}),('cal',1500,470,1.0,{'m':'30/12','dd':'IA','dl':.6}),pl('HAI BANG, MỘT TUẦN',B_,s=46,x=1300,y=850,dl=1)],mood='n'),
'tip1':dict(bg='world',props=[('phone',1150,520,.8,{'msgs':[('Người lạ nhắn',R),('Kể bố mẹ!',G_)]})],head=('MỘT',Y,50,1350,150),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('lock',1100,520,1.0,{'closed':1}),('list',1520,300,.8,{'items':[('Mã PIN phụ huynh',G_),('Hẹn giờ chơi',G_),('Hạn mức chi tiêu',G_)],'gap':.7})],head=('HAI',Y,50,1350,150),mood='n'),
'tip3':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('clock',1150,520,1.1,{'sp':2}),('num',1560,460,1,{'a':0,'b':180,'u':' PHÚT','size':90,'du':1.6})],head=('BA',Y,50,1350,150),mood='n'),
'tip4':dict(bg='world',props=[('kid',1300,860,1.2,{'c':'#4fc3ff'}),('stars',1500,500,.9,{'n':8}),pl('CHƠI CÙNG CON 1 VÁN',G_,s=44,x=1400,y=260)],head=('BỐN',Y,50,1350,150),mood='n'),
'cute':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1100,880,.7,{'n':4,'gap':160}),pl('TÈO THUA VÁN ĐẦU',R,s=48,x=1350,y=280)],mood='shock'),
'unknown':dict(bg='dusk',props=[('zzz',1300,430,1.3),pl('BAO LÂU? BAO GIỜ XONG?',R,s=44,x=1300,y=780)],mood='n'),
'noguess':dict(bg='night',props=[('mag',1300,500,1.1),pl('KHÔNG ĐOÁN',R,s=54,x=1300,y=800)],mood='n'),
'src2':dict(bg='grad:#2f8a5a:#3aa36c',props=[doc('BẢN TIN + TRANG CHÍNH THỨC','Iowa AG 14/5/2026','NGUỒN',G_,1.2)],mood='n'),
'sum1':dict(lay='st',props=[L(('30/12: Iowa công bố dàn xếp',B_),('20 triệu đô với Roblox',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Vụ kiện nộp từ 12/2025',B_),('Nhiều chi tiết chưa rõ',G_),gap=.9)],head=('CÒN',Y,56,540,90),mood='n'),
'verdict':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'CHƯA HOẢNG','rt':'PIN + GIỜ CHƠI','tilt':.25})],mood='n'),
'fish':dict(bg='world',props=[('bag',1300,560,1.3),pl('KIỂM TRA VÍ TRƯỚC',s=44,x=1350,y=850)],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: CẤM XUYÊN GAME','size':56,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
