from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
N='Roblox Newsroom, 8/12/2026';B='Beebom, 9/12/2026';T='Roblox Newsroom + Beebom'
SRC={'date':N,'what':N,'us':N,'age':B,'five':N,'later':N,'users':N,'games':N,'cost':N,'free':'OpenTools (một nguồn)','sixteen':N,'review':N,'src':T,'sum1':N}
SHAKE={'hook':.1,'wow':.3,'stop':.1}
SOFT=()
COVER=('GÕ VÀI CÂU','RA CẢ GAME?','ROBLOX BUILD')
WHO={tag:who for who,_,tag,_ in script.EP['build']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return list(m)
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('phone',1300,560,1.0,{'msgs':ph(('Làm game bắn cá!','#4a78d8'),('Xong rồi!','#1fae5a'))})],head=('GÕ VÀI CÂU = RA GAME',Y,70,1300,130),mood='shock'),
'pay':dict(bg='ground:#ffd9a0:#ffb877',props=[('big',1300,400,1,{'txt':'300.000 TRÒ','size':120,'w':900}),('stars',1300,420,.7,{'n':9})],mood='shock'),
'who':dict(bg='sun:#2f8a5a:#3aa36c',props=[('zzz',1250,430,1.6)],head=('AI DÙNG? AI CHƠI?',Y,76,1300,200),mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'date':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'8'}),pl('TRANG TIN CHÍNH THỨC',c='#3a6ad8',s=40,x=770,y=340)],head=('TIN NGÀY 8/12',Y,60,540,90),mood='n'),
'what':dict(lay='st',props=[('phone',300,330,.85,{'msgs':ph(('Mô tả trò chơi','#4a78d8'),('AI dựng giúp','#1fae5a'))}),('stars',760,320,.5,{'n':6})],head=('ROBLOX BUILD',Y,60,540,80),mood='n'),
'menu':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,330,1.0,{'items':[('Bạn gọi món bằng lời','#1fae5a'),('Nhà bếp AI nấu cho','#1fae5a')],'gap':.9})],head=('NHƯ GỌI MÓN',Y,72,1350,180),mood='smile'),
'dish':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1180,860,1.0,{'n':3,'gap':160}),('zzz',1500,380,.9)],mood='smile'),
'type':dict(bg='world',props=[('phone',1300,520,1.0,{'msgs':ph(('Sếp biến thành cá!','#4a78d8'))}),('hook',1700,420,.7)],mood='smile'),
'idea':dict(bg='sun:#c23a8a:#d8509e',props=[('mag',1300,500,1.1),pl('PHẢI THỬ MỚI BIẾT',s=54,y=860)],mood='sly'),
'm1':dict(myst=(1,'AI ĐƯỢC DÙNG BUILD?',('#d83a5a','#ee5272')),mood='n'),
'us':dict(lay='st',props=[('flags',130,330,.8,{'f':[('MỸ','#3a6ad8')]}),('check',760,330,.9)],head=('MỞ DẦN Ở MỸ',Y,60,540,90),mood='n'),
'age':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'TỪ 9 TUỔI','q':0,'c':'#1fae5a'}),pl('ĐÃ XÁC MINH TUỔI',c='#3a6ad8',s=44,x=1600,y=500)],mood='n'),
'tiny':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.6,{'c':'#4fc3ff'}),pl('9 TUỔI',s=90,x=1400,y=300)],mood='smile'),
'alpha':dict(lay='st',props=[('crowd',160,520,.6,{'n':5,'gap':120}),pl('5 NƯỚC THỬ',c='#8a6ad8',s=50,x=780,y=240)],head=('THỬ NGHIỆM TRƯỚC',Y,50,540,80),mood='n'),
'five':dict(bg='world',props=[('flags',700,560,.9,{'f':[('CA','#d83a5a'),('NZ','#3a6ad8'),('SG','#d8a23a'),('RS','#3a8a5a'),('TH','#8a3ad8')]})],mood='n'),
'vn':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('big',1300,420,1,{'txt':'VIỆT NAM?','size':130,'w':900}),('zzz',1450,300,1.2)],mood='shock'),
'later':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('cal',1250,480,1.3,{'m':'TOÀN CẦU','dd':'2027'}),('clock',1650,520,.9,{'sp':4})],mood='n'),
'm2':dict(myst=(2,'NHỮNG CON SỐ BẤT NGỜ',('#2a7ad8','#3f92f0')),mood='n'),
'users':dict(lay='st',props=[('num',540,300,1,{'a':0,'b':1.3,'u':' TRIỆU','size':150,'du':1.6}),('crowd',200,520,.55,{'n':6,'gap':110})],head=('NGƯỜI DÙNG THỬ',Y,56,540,100),mood='n'),
'games':dict(bg='grad:#2a2470:#3a3390',props=[('num',1350,420,1,{'a':0,'b':300,'u':'.000','size':170,'du':1.6}),('crowd',950,860,.7,{'n':7,'gap':110})],head=('TRÒ CHƠI ĐƯỢC ĐĂNG',Y,60,1350,560),mood='n'),
'ratio':dict(bg='sun:#2f8a5a:#3aa36c',props=[('crowd',950,700,.8,{'n':4,'gap':140}),('big',1350,300,1,{'txt':'4 NGƯỜI : 1 TRÒ','size':84,'w':900})],mood='n'),
'wow':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1100,860,1.0,{'n':4,'gap':180})],head=('NHÀ NHÀ LÀM GAME',Y,70,1350,240),mood='shock'),
'reach':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('crowd',1150,860,.8,{'n':2,'gap':150}),('zzz',1500,380,1.0),pl('AI SẼ CHƠI?',c='#8a6ad8',s=60,y=300,x=1350)],mood='sly'),
'cost':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bars',1000,820,1.0,{'v':[(420,'#e8263c','THÁNG 9'),(42,'#1fae5a','THÁNG 12')]}),('arrow',1650,500,1.0,{'up':False,'c':'#1fae5a'})],head=('CHI PHÍ -90%',Y,80,1350,200),mood='n'),
'veg':dict(bg='ground:#ffd9a0:#ffb877',props=[('arrow',1250,480,1.2,{'up':False,'c':'#1fae5a'}),pl('GIÁ RAU?',s=80,x=1450,y=820)],mood='sly'),
'why':dict(bg='sun:#c23a8a:#d8509e',props=[('scale',1300,520,1.3,{'lt':'RẺ HƠN','rt':'NHIỀU NGƯỜI','tilt':.2})],mood='n'),
'free':dict(lay='st',props=[('list',540,160,1.2,{'items':[('Lượt miễn phí mỗi ngày','#1fae5a'),('Hết lượt: mua bằng Robux','#ff9a2e')],'gap':.9})],head=('GIÁ NGƯỜI DÙNG',Y,56,540,80),mood='n'),
'unknown':dict(bg='dusk',props=[('big',1300,400,1,{'txt':'CHƯA CÔNG BỐ','size':100,'w':900}),('zzz',1500,300,1.0)],mood='n'),
'wallet':dict(bg='ground:#ffd9a0:#ffb877',props=[('bag',1250,520,1.4),('coinrain',1650,560,.8)],mood='shock'),
'watch':dict(bg='grad:#2f8a5a:#3aa36c',props=[('mag',1250,500,1.2),pl('XEM TIỀN NẠP',c='#3a6ad8',s=56,y=860)],mood='n'),
'm3':dict(myst=(3,'AI ĐƯỢC CHƠI?',('#e08a10','#f5a42a')),mood='n'),
'sixteen':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'TỪ 16 TUỔI','q':0,'c':'#8a6ad8'}),('shield',1700,480,.9,{'c':'#8a6ad8'})],mood='n'),
'review':dict(bg='sun:#2a2f8a:#3a42ae',props=[('steps',900,860,.9,{'n':4,'du':2.5}),('shield',1700,480,1.0,{'c':'#1fae5a'})],head=('QUA KIỂM DUYỆT',Y,70,1350,180),mood='n'),
'kidjoke':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#ff7a90'}),('cross',1650,480,1.2),pl('CHƯA ĐƯỢC CHƠI',s=54,x=1350,y=300)],mood='smile'),
'gate':dict(bg='sun:#2a2f8a:#3a42ae',props=[('door',1150,860,.95,{'name':'LÀM: 9+','q':0,'c':'#1fae5a'}),('door',1650,860,.95,{'name':'CHƠI: 16+','q':0,'c':'#8a6ad8'})],mood='n'),
'news':dict(lay='st',props=[('gavel',300,330,.55),pl('2 TIN PHÁP LÝ',s=50,x=780,y=330)],head=('SOI KỸ AN TOÀN',Y,56,540,90),mood='n'),
'ask':dict(bg='ground:#ffd9a0:#ffb877',props=[('zzz',1300,420,1.2)],mood='shock'),
'tip1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Mở tài khoản của con','#1fae5a'),('Tuổi khai có đúng?','#1fae5a')],'gap':.9})],head=('MẸO 1',Y,56,540,80),mood='smile'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('kid',1150,860,2.0,{'c':'#ffc13a'}),('check',1600,500,1.2),pl('HỎI CON KHOE GAME',c='#1fae5a',s=50,x=1350,y=270)],mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('lock',1250,500,1.2,{'closed':1}),pl('GIỚI HẠN NẠP + KHÔNG ĐƯA MẬT KHẨU',s=40,y=850)],mood='n'),
'scam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.1,{'msgs':ph(('Tặng lượt Build!','#e8263c'),('Gửi mật khẩu!','#ff9a2e'))})],mood='shock'),
'stop':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.4),pl('ĐÒI MẬT KHẨU = LỪA ĐẢO',s=52,y=800)],mood='angry'),
'phew':dict(bg='sun:#ffb27a:#ffe6b0',props=[('hook',1250,540,1.0)],mood='smile'),
'change':dict(bg='dusk',props=[('clock',1300,470,1.3,{'sp':5}),pl('THEO DÕI TIẾP',c='#8a6ad8',s=60,y=830)],mood='n'),
'src':dict(lay='st',props=[('doc',540,320,.85,{'h':'NGUỒN CHÍNH','sub':'trang tin của Roblox','stamp':'8/12/2026','sc':'#3a6ad8'})],mood='n'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Gõ lời ra trò chơi','#1fae5a'),('Mở cho người đủ điều kiện ở Mỹ','#1fae5a'),('Toàn cầu: hẹn năm 2027','#ff9a2e')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('door',1150,860,1.0,{'name':'TỪ 9 TUỔI','q':0,'c':'#1fae5a'}),('door',1650,860,1.0,{'name':'CHƠI: 16+','q':0,'c':'#8a6ad8'})],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('CÁ THẬT!',Y,80,1300,820),mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1250,260,1,{'txt':'TẬP TỚI: LUẬT GAME Ở VIỆT NAM','size':60,'w':1100}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
