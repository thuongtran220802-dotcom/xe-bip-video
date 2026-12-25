from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
GT='Texas AG Paxton 23/12/2026, TechCrunch 24/12'
SRC={k:GT for k in('hook','date','sued','accuse','deny')};SRC.update({'five':'PPC Land, OpenClassActions','cal':'PPC Land, OpenClassActions','judge':'PPC Land, OpenClassActions','compare':'EBC 22/12/2026','parity':'PPC Land, Pocketgamer.biz','sep':'PPC Land, OpenClassActions','agecheck':'PPC Land, OpenClassActions','adult':'PPC Land, OpenClassActions','trusted':'PPC Land, OpenClassActions','night':'PPC Land, OpenClassActions','limits':'PPC Land, OpenClassActions','ban24':'PPC Land, OpenClassActions','ftcnote':'FTC 22/12/2026','notall':'PPC Land, OpenClassActions'})
SHAKE={'hook':.1,'judge':1.0,'stop':.1,'tiny':1.5}
SOFT=()
COVER=('75 TRIỆU','ĐÔ!','ROBLOX CHỊU TRẢ')
WHO={tag:who for who,_,tag,_ in script.EP['texas']}
Y='#ffd83a'
WHO['ctas']='nu'
SC={
'hook':dict(bg='sun:#d83a5a:#ee5272',props=[('coinrain',1300,520,1.3),('bag',1330,760,1.6,{'dl':.3})],head=('75 TRIỆU ĐÔ',Y,150,1250,210),mood='shock'),
'wallet':dict(bg='sun:#2f8a5a:#3aa36c',props=[('pile',1300,800,1.3,{'n':15}),('pill',1300,260,1,{'txt':'CẢ ĐỜI TIẾT KIỆM?','c':'#e8263c','size':70})],mood='shock'),
'nofault':dict(bg='grad:#2a2f5a:#4a3a7a',props=[('doc',1300,520,1.2,{'h':'THỎA THUẬN','sub':'Roblox không nhận lỗi','stamp':'KHÔNG NHẬN LỖI','sd':1.0})],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'date':dict(lay='st',bg='',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'23'}),('flags',640,320,.8,{'f':[('TX','#d8263c'),('RB','#3a6ad8')]})],head=('TEXAS × ROBLOX',Y,66,540,100),mood='n'),
'sued':dict(bg='world',props=[('court',1250,560,1.1),('gavel',1680,700,.7)],head=('KIỆN TỪ THÁNG 11/2025',Y,70,1250,170),mood='n'),
'accuse':dict(bg='grad:#3a2a4a:#6a3a5a',props=[('warn',1250,470,1.4),('pill',1250,780,1,{'txt':'CÁO BUỘC','c':'#e8263c','size':84})],mood='sly'),
'deny':dict(lay='st',props=[('shield',320,330,1.3,{'c':'#8a6ad8','m':'x'}),('pill',700,330,1,{'txt':'PHỦ NHẬN','c':'#8a6ad8','size':80})],head=('KHÔNG VI PHẠM LUẬT?',Y,56,540,100),mood='n'),
'hmm':dict(bg='grad:#ffcf8a:#ff9f6a',props=[('bag',1200,560,1.3),('zzz',1500,420,1,{}),('pill',1300,820,1,{'txt':'NHẬN LỖI KHÔNG?','c':'#e8263c','size':70})],mood='sly'),
'why':dict(bg='grad:#1f7fae:#2b95c8',props=[('scale',1300,520,1.3,{'lt':'KIỆN','rt':'DÀN XẾP'})],mood='n'),
'm1':dict(myst=(1,'TIỀN TRẢ THẾ NÀO?',('#d83a5a','#ee5272')),mood='n'),
'five':dict(lay='st',props=[('bars',80,500,.8,{'v':[(150+i*30,'#ffc62e','15') for i in range(5)]})],head=('5 LẦN × 15 TRIỆU ĐÔ',Y,56,540,90),mood='smile'),
'cal':dict(bg='grad:#2f8a5a:#3aa36c',props=[('cal',1050,520,1.15,{'m':'THÁNG 2','dd':'3'}),('cal',1480,540,1.0,{'m':'THÁNG 9','dd':'1','rot':.07,'dl':.9}),('pill',1270,830,1,{'txt':'HẠN ĐẦU TIÊN','c':'#e8263c','size':64,'dl':.4})],mood='n'),
'instal':dict(bg='world',props=[('steps',900,820,.9,{'n':5,'du':3})],head=('TRẢ GÓP 5 LẦN',Y,80,1400,200),mood='smile'),
'judge':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('gavel',1250,500,1.5),('pill',1250,840,1,{'txt':'CHỜ THẨM PHÁN KÝ','c':'#e8263c','size':70})],mood='n'),
'compare':dict(lay='st',props=[('bars',200,520,1,{'v':[(400,'#4fa8f0','QUÝ 3'),(22,'#ff6a6a','75 TRIỆU')]})],head=('HƠN 1,5 TỶ ĐÔ',Y,60,700,200),mood='n'),
'tiny':dict(bg='sun:#5a35d8:#7450ee',props=[('num',1300,560,1,{'a':0,'b':5,'u':'%','size':300,'du':1.6}),('pill',1300,800,1,{'txt':'CHƯA TỚI','c':'#e8263c','size':80,'dl':1.6})],mood='sly'),
'pocket':dict(bg='sun:#2f8a5a:#3aa36c',props=[('coinrain',1300,500,1.2)],head=('TIỀN LẺ TRONG TÚI?',Y,76,1300,820),mood='sly'),
'm2':dict(myst=(2,'ĐIỀU KHOẢN BẤT NGỜ',('#2a7ad8','#3f92f0')),mood='n'),
'parity':dict(lay='st',props=[('scale',540,330,1.0,{'lt':'BANG KHÁC','rt':'TEXAS'})],head=('ĐỀN CAO HƠN?',Y,60,540,90),mood='n'),
'topup':dict(bg='sun:#d83a5a:#ee5272',props=[('arrow',1250,480,1.5,{'up':True}),('coinrain',1620,520,.9),('pill',1250,840,1,{'txt':'BÙ PHẦN CHÊNH','c':'#1fae5a','size':80})],mood='shock'),
'menu':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('door',1250,860,1.3,{'name':'TẠP HÓA','c':'#1b8fe8'}),('pill',1250,150,1,{'txt':'HOÀN TIỀN CHÊNH','c':'#e8263c','size':70})],mood='smile'),
'states':dict(bg='dusk',props=[('flags',900,560,1.0,{'f':[('TX','#d8263c'),('?','#4a78d8'),('?','#3a8a5a'),('?','#8a5ad8')]}),('mag',1620,300,.5)],head=('GIÁ THAM CHIẾU?',Y,80,1250,150),mood='n'),
'ftcnote':dict(lay='st',props=[('flags',160,330,.85,{'f':[('FTC','#d83a5a'),('UT','#3a6ad8'),('PA','#3a8a5a')]}),('warn',900,320,.8)],head=('LIÊN BANG CŨNG KIỆN',Y,56,540,90),mood='sly'),
'sep':dict(bg='world',props=[('door',1050,860,1.1,{'name':'TEXAS','q':0,'c':'#3a6ad8'}),('door',1550,860,1.1,{'name':'VỤ KHÁC','q':1,'c':'#8a7a9a'})],mood='n'),
'm3':dict(myst=(3,'NHÀ CÓ TRẺ CON: ĐỔI GÌ?',('#e08a10','#f5a42a')),mood='n'),
'agecheck':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Kiểm tra tuổi thật','#1fae5a'),('Tự khai ngày sinh: không tính','#e8263c')]})],head=('1',Y,56,540,70),mood='n'),
'beard':dict(bg='room',props=[('kid',1300,880,2.9,{'c':'#5fdc8a','dis':1}),('bubbles',0,0,1,{'b':[('Cháu 35 tuổi ạ!',1330,300,720)]})],mood='sly'),
'adult':dict(bg='grad:#1f7fae:#2b95c8',props=[('kid',1000,860,2.0,{'c':'#4fc3ff'}),('kid',1650,860,2.0,{'c':'#ffc13a','sd':3}),('lock',1325,540,1.3),('pill',1325,780,1,{'txt':'TRỪ BẠN TIN CẬY','c':'#e8263c','size':60})],mood='n'),
'trusted':dict(lay='st',props=[('kid',280,560,1.5,{'c':'#4fc3ff'}),('shield',760,340,1.0,{'c':'#1fae5a'})],head=('CẦN BỐ MẸ ĐỒNG Ý',Y,52,540,90),mood='n'),
'robux':dict(bg='sun:#c23a8a:#d8509e',props=[('coinrain',1250,450,1.1),('lock',1250,680,1.2),('pill',1250,860,1,{'txt':'BỐ MẸ DUYỆT','c':'#1fae5a','size':70})],mood='n'),
'robuxjoke':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.1,{'msgs':[('Chuyển Robux!','#4a78d8'),('Chờ bố mẹ duyệt...','#e8263c')]})],mood='shock'),
'night':dict(bg='night',props=[('moon',1250,420,1.5),('bell',1700,400,.8),('pill',1250,800,1,{'txt':'22H - 6H: IM LẶNG','c':'#8a6ad8','size':70})],mood='smile'),
'sleep':dict(bg='night',props=[('moon',1300,420,1.2),('zzz',1650,360,1.0,{}),('pill',1300,800,1,{'txt':'ĐẾN GIỜ NGỦ','c':'#3a6ad8','size':70})],mood='smile'),
'limits':dict(bg='grad:#2a7ad8:#3f92f0',props=[('clock',1300,480,1.4,{'sp':4}),('pill',1300,840,1,{'txt':'HẸN GIỜ CHƠI','c':'#e8263c','size':70})],mood='n'),
'ban24':dict(lay='st',props=[('clock',540,330,.9,{'sp':8})],head=('KHÓA TRONG 24 GIỜ',Y,56,540,80),mood='n'),
'notall':dict(bg='dusk',props=[('flags',1000,520,1.0,{'f':[('TX','#d8263c')]}),('zzz',1500,420,1,{})],head=('NGOÀI TEXAS?',Y,90,1350,170),mood='sly'),
'ask':dict(bg='ground:#ffd9a0:#ffb877',props=[('zzz',1300,420,1.2,{})],mood='shock'),
'tip1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Liên kết tài khoản của con','#1fae5a'),('Xem chat đang mở hay tắt','#1fae5a')]})],head=('MẸO 1',Y,56,540,70),mood='smile'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('bubbles',0,0,1,{'b':[('Con chơi trò gì?',1050,330,520),('Chơi với ai?',1600,330,500)]}),('kid',1100,880,1.8,{'c':'#ffc13a'})],head=('HỎI NHIỀU HƠN CẤM',Y,70,1300,160),mood='smile'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('lock',1250,500,1.0),('pill',1250,840,1,{'txt':'KHÔNG ĐƯA MẬT KHẨU','c':'#e8263c','size':64})],mood='n'),
'scam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.1,{'msgs':[('TẶNG ROBUX MIỄN PHÍ','#e8263c'),('Bấm vào link!','#ff9a2e')]})],mood='shock'),
'stop':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.4),('pill',1250,800,1,{'txt':'LINK LẠ = LỪA ĐẢO','c':'#e8263c','size':70})],mood='angry'),
'phew':dict(bg='sun:#ffb27a:#ffe6b0',props=[('hook',1250,540,1.0,{})],mood='smile'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Trả 75 triệu đô','#1fae5a'),('Vẫn phủ nhận lỗi','#8a6ad8'),('Chờ thẩm phán ký','#ff9a2e')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a7ad8:#3f92f0',props=[('shield',1250,470,1.6),('pill',1250,830,1,{'txt':'BÙ THÊM NẾU BANG KHÁC ĐÒI HƠN','c':'#1fae5a','size':52})],mood='n'),
'fish':dict(bg='sun:#ffb27a:#ffe6b0',props=[('hook',1300,540,1.0,{'c':'#4fc3ff'})],mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1250,260,1,{'txt':'TẬP TỚI: KIỆN CẢ GIÁM ĐỐC?','size':76,'w':1100}),('pill',1250,800,1,{'txt':'ĐĂNG KÝ KÊNH','c':'#e8263c','size':84,'dl':.8})],mood='smile'),
'ctas':dict(bg='sun:#2a7ad8:#3f92f0',props=[('bell',1780,330,0.9),('big',1150,260,1,{'txt':'XEM ĐỦ 3 HỘP BÍ ẨN','size':70,'w':1000}),('pill',1150,540,1,{'txt':'Ở VIDEO DÀI TRÊN KÊNH','c':'#1fae5a','size':56,'dl':.4}),('pill',1150,800,1,{'txt':'ĐĂNG KÝ KÊNH','c':'#e8263c','size':84,'dl':.8})],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
