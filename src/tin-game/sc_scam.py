from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
R='Roblox Support (trang chính thức)';E='Hãng bảo mật ESET, 10/2026';G='Gridinsoft, 11/2025'
SRC={'official':R,'goal':R,'delete':R,'sign2':E,'sign3':E,'gen':E,'giveaway':E,'chatfake':G,'old':G,'step2':E,'legit':E,'step3':E,'parent':R}
SHAKE={'hook':.1,'oops':.1,'trust':.6}
SOFT=()
COVER=('ROBUX','MIỄN PHÍ?','CHIÊU LỪA')
WHO={tag:who for who,_,tag,_ in script.EP['scam']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('phone',1300,560,1.0,{'msgs':ph(('ROBUX MIỄN PHÍ!','#e8263c'),('Bấm nhận ngay','#ff9a2e'))})],head=('MIỄN PHÍ = LỪA ĐẢO',Y,74,1300,130),mood='shock'),
'mine':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.0,{'msgs':ph(('Tặng Robux!','#e8263c'),('Bấm vào đây','#ff9a2e'))})],mood='shock'),
'tell':dict(bg='sun:#2f8a5a:#3aa36c',props=[('mag',1300,520,1.2)],head=('NHẬN RA TỪ XA',Y,80,1300,200),mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'official':dict(lay='st',props=[('doc',540,320,.95,{'h':'ROBUX MIỄN PHÍ','sub':'đều là lừa đảo','stamp':'ROBLOX NÓI','sc':'#e8263c'})],mood='n'),
'goal':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('lock',1150,520,1.0,{'closed':0}),('bag',1600,520,1.0),pl('LẤY SẠCH TÀI KHOẢN',s=56,y=860)],mood='sly'),
'wish':dict(bg='ground:#ffd9a0:#ffb877',props=[('coinrain',1250,560,1.0),('cross',1650,430,1.1),pl('KHÔNG CÓ BỮA TRƯA MIỄN PHÍ',s=50,y=870)],mood='n'),
'trap':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('hook',1250,540,1.0),pl('MỒI CÂU',s=76,y=860)],mood='sly'),
'old':dict(lay='st',props=[('cal',300,330,1.1,{'m':'NĂM NGOÁI','dd':'!'}),('phone',760,320,.6,{'msgs':ph(('Tin nhắn lạ','#e8263c'))})],head=('KHÔNG MỚI',Y,60,540,100),mood='n'),
'm1':dict(myst=(1,'LỪA BẰNG CÁCH NÀO?',('#d83a5a','#ee5272')),mood='n'),
'chatfake':dict(lay='st',props=[('phone',300,320,.85,{'msgs':ph(('[HỆ THỐNG] Tặng Robux!','#e8263c'))}),('warn',760,330,.7)],head=('GIẢ THÔNG BÁO HỆ THỐNG',Y,44,540,50),mood='n'),
'link':dict(bg='world',props=[('door',1250,860,1.2,{'name':'TRANG LẠ','q':0,'c':'#8a6ad8'}),('arrow',1650,500,.8,{'up':False,'c':'#e8263c'})],mood='sly'),
'trust':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,2.0,{'c':'#4fc3ff'}),('check',1650,500,1.2),pl('TIN NGAY!',c='#1fae5a',s=60,x=1350,y=300)],mood='smile'),
'gen':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Nhập tên tài khoản','#e8263c'),('Làm khảo sát','#e8263c'),('Cài phần mềm lạ','#e8263c')],'gap':.8})],head=('"MÁY TẠO ROBUX"',Y,52,540,70),mood='n'),
'survey':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('steps',900,860,.9,{'n':6,'du':3.4})],head=('KHẢO SÁT KHÔNG HẾT',Y,64,1350,200),mood='sly'),
'fakelogin':dict(lay='st',props=[('phone',300,320,.85,{'msgs':ph(('Tên đăng nhập','#4a78d8'),('MẬT KHẨU?','#e8263c'))}),('lock',760,330,.8,{'closed':0})],head=('ĐĂNG NHẬP GIẢ',Y,50,540,50),mood='n'),
'key':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1250,520,1.1,{'closed':0}),('cross',1680,420,1.2),pl('ĐÒI CHÌA KHÓA NHÀ',s=56,y=860)],mood='shock'),
'giveaway':dict(lay='st',props=[('clock',300,340,1.0,{'sp':6}),pl('TẶNG QUÀ GIẢ!',s=56,x=780,y=330)],head=('QUÀ GIẢ + ĐẾM NGƯỢC',Y,46,540,80),mood='n'),
'urgent':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('clock',1250,470,1.5,{'sp':10}),pl('CHỈ CÒN 10 PHÚT!',s=64,y=860)],mood='n'),
'slow':dict(bg='ground:#ffd9a0:#ffb877',props=[('clock',1300,470,1.2,{'sp':1.0}),('zzz',1680,380,1.0)],mood='smile'),
'm2':dict(myst=(2,'DẤU HIỆU NHẬN RA',('#2a7ad8','#3f92f0')),mood='n'),
'sign1':dict(lay='st',props=[('shield',300,330,1.0,{'c':'#e8263c','m':'x'}),pl('HỎI MẬT KHẨU?',s=54,x=770,y=340)],head=('DẤU HIỆU 1',Y,60,540,100),mood='n'),
'sign2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1250,520,1.0,{'msgs':ph(('Gửi mã xác minh!','#e8263c'),('Quà thật không hỏi','#1fae5a'))})],head=('DẤU HIỆU 2',Y,64,1650,300,420),mood='n'),
'sign3':dict(lay='st',props=[('door',300,520,.8,{'name':'NGOÀI ROBLOX','q':0,'c':'#8a6ad8'}),('cross',760,300,1.0)],head=('DẤU HIỆU 3',Y,60,540,90),mood='n'),
'human':dict(bg='ground:#ffd9a0:#ffb877',props=[('check',1650,450,1.2),('big',1150,420,1,{'txt':'TÔI LÀ NGƯỜI!','size':90,'w':800})],mood='smile'),
'sign4':dict(bg='sun:#c23a8a:#d8509e',props=[('warn',1250,470,1.3),pl('ÉP GẤP, HỨA QUÁ TO',s=56,y=830)],head=('DẤU HIỆU 4',Y,64,1650,300,420),mood='n'),
'delete':dict(lay='st',props=[('doc',540,320,.85,{'h':'TÀI KHOẢN','sub':'có thể bị xóa','stamp':'XÓA?','sc':'#e8263c'})],mood='n'),
'wow':dict(bg='ground:#ffd9a0:#ffb877',props=[('bag',1250,520,1.4),('cross',1680,430,1.2)],mood='shock'),
'legit':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Mua trong ứng dụng','#1fae5a'),('Trang chính thức','#1fae5a'),('Thẻ quà tặng chính hãng','#1fae5a')],'gap':.9})],head=('ROBUX THẬT',Y,56,540,70),mood='n'),
'parent':dict(bg='sun:#2f8a5a:#3aa36c',props=[('kid',1150,860,2.0,{'c':'#ffc13a'}),('check',1600,500,1.2),pl('HỎI BỐ MẸ TRƯỚC',c='#1fae5a',s=56,x=1350,y=300)],mood='n'),
'm3':dict(myst=(3,'LỠ BẤM NHẦM RỒI?',('#e08a10','#f5a42a')),mood='n'),
'oops':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.4),pl('LỠ NHẬP MẬT KHẨU!',s=56,y=830)],mood='shock'),
'calm':dict(bg='sun:#2f8a5a:#3aa36c',props=[('lock',1250,500,1.2,{'closed':1}),pl('BƯỚC 1: ĐỔI MẬT KHẨU',c='#1fae5a',s=54,y=830)],mood='n'),
'step2':dict(lay='st',props=[('shield',300,330,1.0,{'c':'#1fae5a'}),('phone',760,320,.6,{'msgs':ph(('Mã xác thực','#1fae5a'))})],head=('BƯỚC 2: XÁC MINH 2 BƯỚC',Y,44,540,80),mood='n'),
'step3':dict(bg='dusk',props=[('mag',1300,520,1.0),pl('BƯỚC 3: KIỂM TRA',c='#3a6ad8',s=56,y=850)],mood='n'),
'step4':dict(lay='st',props=[('list',540,200,.9,{'items':[('Gọi ngân hàng','#1fae5a'),('Liên hệ hỗ trợ Roblox','#1fae5a')],'gap':.9})],head=('BƯỚC 4',Y,60,540,90),mood='n'),
'done':dict(bg='ground:#ffd9a0:#ffb877',props=[('check',1300,480,1.4),pl('MẬT KHẨU CŨ: 123',s=56,y=830)],mood='sly'),
'strong':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,330,1.0,{'items':[('Dài, khó đoán','#1fae5a'),('Mỗi nơi một khác','#1fae5a')],'gap':.9})],head=('MẬT KHẨU MẠNH',Y,64,1350,180),mood='n'),
'report':dict(lay='st',props=[('phone',300,320,.8,{'msgs':ph(('Tặng Robux!','#e8263c'))}),pl('BÁO CÁO VI PHẠM',c='#3a6ad8',s=46,x=780,y=330)],head=('BẤM BÁO CÁO',Y,50,540,50),mood='n'),
'family':dict(lay='st',props=[('kid',300,520,.9,{'c':'#4fc3ff'}),('kid',680,520,.9,{'c':'#ffc13a'}),('check',860,300,.7)],head=('NÓI CHUYỆN TRƯỚC',Y,56,540,90),mood='smile'),
'rule':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1250,520,1.0,{'msgs':ph(('Cho xin mật khẩu','#e8263c'),('Báo bố mẹ ngay!','#1fae5a'))})],mood='n'),
'kid':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,2.0,{'c':'#ff7a90'}),('bubbles',0,0,1,{'b':[('Chú mới hay bấm bậy!',1550,300,700)]})],mood='shock'),
'twist':dict(bg='sun:#2a2f8a:#3a42ae',props=[('lock',1250,480,1.3,{'closed':0}),pl('TỰ ĐƯA MẬT KHẨU',s=60,y=830)],mood='shock'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Robux miễn phí = lừa','#e8263c'),('Theo chính Roblox','#1fae5a'),('Chúng chỉ cần mật khẩu','#ff9a2e')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('shield',1250,500,1.5,{'c':'#1fae5a'}),pl('THẤY LẠ: DỪNG TAY',s=64,y=860)],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('CÁ THẬT!',Y,80,1300,820),mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1250,260,1,{'txt':'TẬP TỚI: GÕ CÂU RA TRÒ CHƠI','size':64,'w':1100}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
