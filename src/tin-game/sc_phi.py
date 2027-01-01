import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
S1='DevForum Roblox 4/12/2026, GamesBeat 9/12/2026';S2='GamesBeat 16/6/2026, PocketGamer.biz 19/6/2026'
SRC={'delay':S1,'late':S1,'why':'GamesBeat 9/12/2026 (chỉ một trang)','api':S1+', Hello Partner 11/12/2026','us':S2,'mid':S2,'low':S2,'vn':S2,'flat':S2,'lock':S2,'quote':S2,'origin':'Reuters (Yahoo Finance) 20/3/2026','cpm':S2,'caveat':S2,'cap':'Hello Partner (chỉ một trang)','tip2':'Roblox Support (trang chính thức)','kids':'Reuters 20/3/2026, Outlook Respawn 25/3/2026','candy':'Reuters 20/3/2026, Outlook Respawn 25/3/2026','tip3':'Roblox, trang Parental Controls (chính thức)','calc':'Phép tính của kênh từ bảng CPM','calc2':'Phép tính của kênh từ bảng CPM'}
SHAKE={'hook':.1,'wallet':.1}
SOFT=()
COVER=('PHÍ DỜI','ĐẾN 1/3?','ROBLOX HOÃN PHÍ QUẢNG CÁO')
WHO={tag:who for who,_,tag,_ in script.EP['phi']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
def bg(t,c=Y,s=130,x=1350,y=300,w=900,dl=0):return ('big',x,y,1,{'txt':t,'size':s,'w':w,'c':c,'dl':dl})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('cal',1150,500,1.2,{'m':'NGÀY MỚI','dd':'1/3'}),bg('PHÍ QUẢNG CÁO',s=64,x=1560,y=250,w=620),pl('KHÔNG PHẢI 1/1',s=54,x=1450,y=860,dl=.5)],mood='shock'),
'wallet':dict(bg='ground:#ffd9a0:#ffb877',props=[('doc',1300,500,1.0,{'h':'HÓA ĐƠN ĐIỆN','sub':'nhà Tèo','stamp':'KHÔNG DỜI','sc':R,'sd':1.0})],mood='shock'),
'late':dict(bg='dusk',props=[('bell',1250,330,1.0),('cal',1700,500,1.0,{'m':'ĐỔI HẸN','dd':'?'}),pl('PHÍ ĐÁNH VÀO NGƯỜI LÀM GAME',s=36,x=1400,y=850)],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'PHÍ NÀY LÀ PHÍ GÌ?',('#d83a5a','#ee5272')),mood='n'),
'brand':dict(bg='grad:#2f8a5a:#3aa36c',props=[('coinrain',1250,560,1.0),('door',1720,860,.7,{'name':'GAME','c':B_}),pl('THƯƠNG HIỆU TRẢ TIỀN',c=G_,s=50,x=1350,y=250)],mood='n'),
'pho':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('door',1300,860,.9,{'name':'PHỞ NHÀ TÈO','c':'#e08a10'}),pl('BANNER NƯỚC NGỌT',s=50,x=1300,y=300)],mood='smile'),
'cut':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('pile',1250,820,1.0,{'n':10}),pl('ROBLOX LẤY MỘT PHẦN',R,s=54,x=1400,y=260,dl=.6)],mood='n'),
'payer':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,300,1.0,{'items':[('Người làm game trả',B_),('Theo phần lớn các bài',G_)],'gap':.8})],mood='n'),
'origin':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'THÁNG 3','dd':'20'}),pl('NĂM NGOÁI (2026)',c=B_,s=50,x=1650,y=420),pl('HÃNG REUTERS ĐƯA TIN',c=G_,s=44,x=1450,y=850)],mood='n'),
'cpm':dict(bg='sun:#7a3ae0:#9a5af0',props=[bg('CPM',s=210,y=330),pl('PHÍ CHO MỖI 1.000 LƯỢT GHÉ',B_,s=40,x=1350,y=650,dl=.6)],mood='n'),
'thousand':dict(bg='world',props=[('crowd',1050,880,.7,{'n':5,'gap':150}),pl('MỖI 1.000 LƯỢT',s=56,x=1400,y=300)],mood='shock'),
'us':dict(bg='grad:#2a3a5a:#3a5a8a',props=[bg('$1,50',s=220,y=360),pl('MỸ, MỖI 1.000 LƯỢT',B_,s=50,x=1350,y=680,dl=.5)],mood='n'),
'mid':dict(bg='grad:#2f8a5a:#3aa36c',props=[bg('$0,75',s=210,y=360),pl('ANH, CANADA, ÚC, NEW ZEALAND, BẮC ÂU',B_,s=32,x=1350,y=700,dl=.5)],mood='n'),
'low':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,300,1.0,{'items':[('Tây Âu, Nhật, Hàn: $0,20',B_),('Phần còn lại: $0,05',G_)],'gap':.8})],mood='n'),
'vn':dict(bg='world',props=[('mag',1300,520,1.0),pl('VIỆT NAM: NHÓM CÒN LẠI',c=B_,s=46,x=1350,y=260)],mood='n'),
'cheap':dict(bg='ground:#ffd9a0:#ffb877',props=[bg('5 XU',s=200,y=400),('stars',1350,520,.9,{'n':8})],mood='shock'),
'flat':dict(bg='night',props=[('clock',1150,500,1.1,{'sp':5}),bg('28 NGÀY',s=100,x=1620,y=330,w=520),pl('SAU ĐÓ: $0,10',G_,s=50,x=1500,y=780,dl=.8)],mood='n'),
'calc':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1350,420,1,{'a':0,'b':1500,'u':' ĐÔ','size':170,'du':1.6}),pl('1 TRIỆU LƯỢT Ở MỸ (GIẢ SỬ)',B_,s=36,x=1350,y=700,dl=1.2)],mood='n'),
'calc2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('num',1350,420,1,{'a':0,'b':50,'u':' ĐÔ','size':170,'du':1.2}),pl('CÙNG SỐ LƯỢT, NHÓM CÒN LẠI',B_,s=40,x=1350,y=700,dl=1.0)],mood='n'),
'lock':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('lock',1100,520,1.0,{'closed':1}),pl('KHÓA MỨC TỐI ĐA',G_,s=46,x=1600,y=400),pl('56 NGÀY GẦN NHẤT',B_,s=40,x=1600,y=560,dl=.6)],mood='n'),
'quote':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('doc',1300,500,1.0,{'h':'GAMESBEAT + POCKETGAMER','sub':'con số đầu cao hơn','stamp':'KHỚP NHAU','sc':G_,'sd':1.2})],mood='n'),
'm2':dict(myst=(2,'VÌ SAO PHẢI DỜI?',('#2a7ad8','#3f92f0')),mood='n'),
'delay':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('cal',1100,480,1.0,{'m':'TRƯỚC','dd':'1/1'}),('cal',1650,480,1.0,{'m':'NAY','dd':'1/3','dl':.6}),pl('BÁO NGÀY 4/12/2026',B_,s=44,x=1400,y=850,dl=.9)],mood='n'),
'snooze':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':1.5}),('zzz',1700,360,.9),pl('NGỦ THÊM 2 THÁNG',B_,s=50,x=1300,y=800)],mood='sly'),
'why':dict(bg='dusk',props=[('doc',1300,500,1.0,{'h':'GAMESBEAT','sub':'đại diện giấu tên','stamp':'LỜI KỂ LẠI','sc':'#e08a10','sd':1.2})],mood='n'),
'only':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('warn',1250,440,1.0),pl('CHỈ MỘT TRANG NÓI',R,s=50,x=1400,y=820)],mood='n'),
'api':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'CÔNG CỤ ĐO LƯỢT XEM','sub':'hạn chót 1/3/2027','stamp':'HẠN','sc':R,'sd':1.0})],mood='n'),
'tool':dict(bg='sun:#2a2f8a:#3a42ae',props=[('steps',1000,780,.9,{'n':4,'du':2.4}),pl('DÙNG SỚM',G_,s=56,x=1500,y=260,dl=.8)],mood='n'),
'exam':dict(bg='ground:#ffd9a0:#ffb877',props=[('clock',1300,480,1.2,{'sp':8}),pl('NỘP PHÚT CHÓT',R,s=52,x=1300,y=800)],mood='shock'),
'm3':dict(myst=(3,'NHÀ CÓ TRẺ CON THÌ SAO?',('#e08a10','#f5a42a')),mood='n'),
'ads':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1300,520,.9,{'msgs':[('QUẢNG CÁO TRONG GAME',B_),('DO NGƯỜI LÀM GAME KÝ',B_)]})],mood='n'),
'kids':dict(bg='grad:#2f8a5a:#3aa36c',props=[('sieve',1250,470,.9),pl('DƯỚI 13: KHÔNG QUẢNG CÁO THƯỞNG',B_,s=34,x=1400,y=850)],mood='n'),
'candy':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('cross',1250,480,1.3),('list',1620,300,.7,{'items':[('Đồ ăn',R),('Mỹ phẩm',R),('Thuốc, tài chính',R)],'gap':.5})],mood='n'),
'tip1':dict(bg='grad:#2f8a5a:#3aa36c',props=[('mag',1250,520,1.0),('kid',1700,860,1.0,{'c':'#4fc3ff'}),pl('AI QUẢNG CÁO GÌ?',G_,s=48,x=1350,y=280)],head=('MỘT',Y,50,1350,170),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1100,520,.8,{'msgs':[('ROBUX MIỄN PHÍ!',R),('NHẬP MẬT KHẨU',R)]}),('cross',1650,520,1.0)],head=('HAI',Y,50,1300,150),mood='n'),
'tip3':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('lock',1100,520,1.0,{'closed':1}),('list',1520,300,.8,{'items':[('Mã PIN phụ huynh',G_),('Hẹn giờ chơi',G_)],'gap':.7})],head=('BA',Y,50,1350,150),mood='n'),
'tele':dict(bg='room',props=[('popcorn',1300,700,1.2),pl('TIVI MỚI CỦA BÀ NGOẠI',B_,s=40,x=1150,y=560)],mood='sly'),
'nodata':dict(bg='dusk',props=[('cross',1300,480,1.4),pl('CHƯA THẤY TỔNG SỐ TIỀN',R,s=40,x=1300,y=780)],mood='n'),
'caveat':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'BẢNG MỨC PHÍ','sub':'hai bài tháng 6/2026','stamp':'KHỚP','sc':G_,'sd':1.2})],mood='n'),
'cap':dict(bg='night',props=[('warn',1300,440,.9),pl('MỨC TRẦN: CHỈ 1 TRANG NÓI',R,s=40,x=1300,y=780)],mood='n'),
'sum1':dict(lay='st',props=[L(('Phí quảng cáo thương hiệu',B_),('Dời sang 1/3/2027',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Tính theo 1.000 lượt',B_),('Từ $0,05 đến $1,50',G_),gap=.9)],head=('MỨC PHÍ',Y,56,540,90),mood='n'),
'fish':dict(bg='world',props=[('hook',1300,520,1.0),pl('CẦN CÂU TẶNG SẾP',s=48,x=1350,y=850)],mood='smile'),
'verdict':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'CHƯA ĐỔI NGAY','rt':'GIỜ CHƠI + PIN','tilt':.25})],mood='n'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: AI TỰ CHẠY STUDIO','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
