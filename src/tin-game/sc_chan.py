from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
AA='Anadolu, 11/2/2026';AS='AppStatusLab, 27/12/2026';GM='GamerMarkt, 6/2026'
SRC={'src2':'Anadolu và AppStatusLab','tr':GM+' / '+AA,'gulf':AA+' / '+AS,'more6':AA+' / '+AS,'six':AA+' / '+AS,'caveat':'Bài tổng hợp bên thứ ba','ru':AA+' / '+GM,'chatoff':'Anadolu, Bloomberg 4/9/2025','why':AA,'values':AA+' (một nguồn)','kw':AA,'jo':AA+' / '+AS,'deal':AA+' / '+AS,'resp':AA,'agechk':AA,'vn':AA+' / '+AS,'law':'Nghị định 147/2024/NĐ-CP','sum1':AA+' / '+AS,'sum2':AA+' / '+AS}
SHAKE={'hook':.1}
SOFT=()
COVER=('6 NƠI','CHẶN','ROBLOX?')
WHO={tag:who for who,_,tag,_ in script.EP['chan']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
R='#e8263c';G_='#1fae5a'
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('flags',800,600,.62,{'f':[('TNK','#e8263c'),('OM','#1fae5a'),('QA','#8a2a4a'),('IQ','#3a6ad8'),('PS','#2a2a3a'),('EG','#d8863a')]})],head=('6 NƠI CHẶN ROBLOX',Y,70,1300,160),mood='shock'),
'nephew':dict(bg='room',props=[('kid',1300,860,1.6,{'c':'#4fc3ff'}),pl('CHẶN CHÁU?',s=60,x=960,y=250)],mood='shock'),
'same':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('big',1300,400,1,{'txt':'LÝ DO GIỐNG NHAU?','size':90,'w':900}),('zzz',1300,640,1.2)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'src2':dict(lay='st',props=[('doc',540,330,.85,{'h':'2 BÀI TỔNG HỢP','sub':'tháng 2 và 27/12/2026','stamp':'ĐỐI CHIẾU','sc':G_})],mood='n'),
'm1':dict(myst=(1,'NƠI NÀO CHẶN?',('#d83a5a','#ee5272')),mood='n'),
'tr':dict(lay='st',props=[('cal',300,350,1.1,{'m':'8/2024','dd':'TNK'}),pl('LO TRẺ BỊ BÓC LỘT',c='#3a6ad8',s=36,x=780,y=350)],head=('THỔ NHĨ KỲ',Y,50,540,90),mood='n'),
'quiet':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('clock',1250,470,1.3,{'sp':2}),('zzz',1580,420,1.0),pl('HƠN 2 NĂM',c='#3a6ad8',s=56,x=1350,y=800)],mood='smile'),
'gulf':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Oman · 6/2025',R),('Qatar · 8/2025',R),('Iraq · 10/2025',R)],'gap':.9})],head=('3 NƠI TIẾP THEO',Y,52,540,90),mood='n'),
'more6':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Thổ Nhĩ Kỳ · 8/2024',R),('Palestine · 11/2025',R),('Ai Cập · 2/2026',R)],'gap':.8})],head=('NỐT 3 NƠI',Y,52,540,90),mood='n'),
'six':dict(bg='sun:#2f8a5a:#3aa36c',props=[('num',1300,430,1,{'a':0,'b':6,'u':' NƠI','size':200,'du':1.2}),pl('CẢ 2 BÀI KHỚP',c=G_,s=44,x=1300,y=650,dl=.6)],mood='smile'),
'caveat':dict(lay='st',props=[('doc',540,330,.85,{'h':'BÊN THỨ BA','sub':'chưa phải thông báo chính phủ','stamp':'LƯU Ý','sc':R})],mood='n'),
'fridge':dict(bg='ground:#ffd9a0:#ffb877',props=[('popcorn',1300,640,1.4),pl('CẤM ĂN VẶT',s=56,x=1300,y=300)],mood='sly'),
'ru':dict(lay='st',props=[('flags',150,330,.9,{'f':[('NGA','#3a6ad8')]}),('zzz',650,330,1.2)],head=('NƯỚC NGA',Y,52,540,90),mood='n'),
'chatoff':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1300,560,.9,{'msgs':ph(('CHAT: TẮT',R),('Vẫn chơi được',G_))}),pl('Ả RẬP XÊ ÚT · UAE',c='#3a6ad8',s=40,x=1550,y=140)],mood='n'),
'mic':dict(bg='dusk',props=[('kid',1300,860,1.6,{'c':'#4fc3ff'}),pl('TẮT MIC',s=60,x=1450,y=330)],mood='smile'),
'm2':dict(myst=(2,'VÌ SAO CHẶN?',('#2a7ad8','#3f92f0')),mood='n'),
'why':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Bóc lột trẻ em',R),('Quấy rối',R),('Lừa đảo',R)],'gap':.9})],head=('LÝ DO HAY GẶP',Y,52,540,90),mood='n'),
'values':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('flags',950,560,.9,{'f':[('IQ','#8a2a4a')]}),pl('GIÁ TRỊ XÃ HỘI',s=48,x=1500,y=300),pl('CHỈ 1 NGUỒN',c='#ff9a2e',s=40,x=1500,y=800)],mood='n'),
'night':dict(bg='night',props=[('moon',1400,350,1.0),pl('ĐI CHƠI KHUYA',s=50,x=1400,y=800)],mood='shock'),
'rev':dict(lay='st',props=[('door',300,540,.8,{'q':0,'name':'CHẶN','c':R}),('door',760,540,.8,{'q':0,'name':'MỞ LẠI','c':G_})],mood='n'),
'kw':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Chặn · 8/2025',R),('Mở lại · 10/2025',G_)],'gap':.9})],head=('KUWAIT',Y,56,540,90),mood='n'),
'jo':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Hạn chế · từ 2020',R),('Mở lại · 12/2025',G_)],'gap':.9})],head=('JORDAN',Y,56,540,90),mood='n'),
'deal':dict(bg='sun:#2f8a5a:#3aa36c',props=[('scale',1300,520,1.2,{'lt':'GIỚI HẠN CHAT','rt':'MỞ LẠI','tilt':0})],mood='smile'),
'boss':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,1.1,{'name':'HỌP','q':0,'c':'#8a6ad8'}),pl('SÁNG CẤM, CHIỀU GỌI',s=44,x=1540,y=230)],mood='sly'),
'resp':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Siết trò chuyện',G_),('Kiểm tra tuổi',G_),('Công cụ cho bố mẹ',G_)],'gap':.8})],head=('ROBLOX LÀM GÌ?',Y,52,540,90),mood='n'),
'agechk':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1300,560,.9,{'msgs':ph(('Quét khuôn mặt','#4a78d8'),('Hoặc giấy tờ','#ff9a2e'))}),pl('TỪ THÁNG 1/2026',s=44,x=1600,y=140)],mood='n'),
'vn':dict(lay='st',props=[('flags',150,330,.9,{'f':[('VN','#d83a5a')]}),('check',700,330,1.0),pl('KHÔNG CÓ TRONG DANH SÁCH',c=G_,s=34,x=540,y=520)],head=('VIỆT NAM',Y,52,540,90),mood='n'),
'law':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('clock',1250,470,1.2,{'sp':4}),('num',1650,470,1,{'a':0,'b':180,'u':' PHÚT','size':90,'du':1.3})],head=('NGHỊ ĐỊNH 147',Y,56,1400,160),mood='n'),
'three':dict(bg='ground:#ffd9a0:#ffb877',props=[('clock',1300,470,1.2,{'sp':5}),pl('3 TIẾNG / NGÀY',s=50,x=1450,y=800)],mood='shock'),
'm3':dict(myst=(3,'NHÀ MÌNH LÀM GÌ?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(lay='st',props=[('mag',420,340,1.0)],head=('MẸO 1: XEM NGUỒN, NGÀY ĐĂNG',Y,38,540,80),mood='n'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('shield',1300,480,1.3,{'c':G_}),pl('TỰ BẬT KIỂM SOÁT',c=G_,s=50,x=1300,y=820)],head=('MẸO 2',Y,60,1300,160),mood='n'),
'tip3':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Hẹn giờ chơi',G_),('Giới hạn chi tiêu',G_),('Xem con chơi gì',G_)],'gap':.8})],head=('MẸO 3',Y,56,540,90),mood='n'),
'tip4':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Tặng Robux!',R),('Bấm ngay','#ff9a2e'))}),('cross',760,400,.7)],head=('MẸO 4: ROBUX MIỄN PHÍ = LỪA',Y,40,540,80),mood='n'),
'tip5':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Hỏi con chơi gì','#4a78d8'),('Ngồi cùng',G_))}),('shield',760,400,.6,{'c':G_})],head=('MẸO 5',Y,56,540,80),mood='n'),
'sit':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('CHƠI CÙNG CHÁU',s=56,x=1450,y=300)],mood='smile'),
'why2':dict(bg='ground:#ffd9a0:#ffb877',props=[('coinrain',1300,560,1.0),('kid',1700,860,1.2,{'c':'#4fc3ff'})],head=('RỦI RO CHO CON · DOANH THU',Y,44,1300,200),mood='n'),
'fresh':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'12/2026','dd':'!'}),('clock',1650,520,.8,{'sp':4})],mood='n'),
'sum1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Thổ Nhĩ Kỳ, Oman, Qatar',R),('Iraq, Palestine, Ai Cập',R)],'gap':.9})],head=('TÓM LẠI: 6 NƠI CHẶN',Y,38,540,80),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('list',1350,330,1.0,{'items':[('Kuwait: mở lại',G_),('Jordan: mở lại',G_),('Nga: chưa rõ',R)],'gap':.7})],mood='n'),
'sum3':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Lý do: an toàn trẻ em',G_),('Việt Nam: không có tên',G_)],'gap':.9})],head=('CHỐT LẠI',Y,56,540,90),mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('CẤM GÌ THÌ CẤM, ĐI CÂU',Y,60,1300,820),mood='smile'),
'src':dict(lay='st',props=[('doc',540,330,.85,{'h':'NGUỒN','sub':'Anadolu, 2 trang tổng hợp, NĐ 147','stamp':'ĐÃ KIỂM','sc':G_})],mood='n'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':'#3a6ad8'}),pl('KÊNH TỰ LÀM',c='#3a6ad8',s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: BỐ MẸ QUẢN ROBLOX','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
