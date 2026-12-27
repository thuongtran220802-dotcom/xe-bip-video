from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
N='Nghị định 147/2024/NĐ-CP, Điều 39';Q='Báo Quảng Ninh, Đời sống và Pháp luật';V='VietNamNet 21/11/2024'
SRC={'decree':N,'date':N,'sixty':N,'total':N,'warn':N,'reg':N,'watch':N,'data':Q,'phone':Q,'vng':'Một trang công nghệ (chưa đối chiếu VNG)','scope':V,'src':N,'g1':Q}
SHAKE={'hook':.1,'cap':.3}
SOFT=()
COVER=('GAME DƯỚI 18','CÓ LUẬT?','60 PHÚT / 180 PHÚT')
WHO={tag:who for who,_,tag,_ in script.EP['luat']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return list(m)
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('clock',1300,520,1.3,{'sp':5}),('big',1300,230,1,{'txt':'180 PHÚT / NGÀY?','size':90,'w':900})],mood='shock'),
'nephew':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('KHỞI ĐỘNG THÔI',s=56,x=1500,y=330)],mood='shock'),
'para':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('zzz',1250,430,1.6),('stars',1300,500,.7,{'n':8})],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'LUẬT NÀO?',('#d83a5a','#ee5272')),mood='n'),
'decree':dict(lay='st',props=[('doc',540,300,.85,{'h':'NGHỊ ĐỊNH 147','sub':'Chính phủ, 9/11/2024','stamp':'ĐÃ BAN HÀNH','sc':'#3a6ad8'})],mood='n'),
'date':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'25'}),pl('HIỆU LỰC 2024',c='#3a6ad8',s=44,x=780,y=340)],head=('HIỆU LỰC 25/12/2024',Y,50,540,90),mood='n'),
'gov':dict(bg='ground:#ffd9a0:#ffb877',props=[('court',1300,560,.8,{'c':'#3a6ad8'}),pl('CHÍNH PHỦ QUẢN?',s=54,x=1350,y=250)],mood='shock'),
'firm':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'CÔNG TY GAME','q':0,'c':'#3a6ad8'}),('clock',1700,500,.8,{'sp':4}),pl('PHẢI CÀI GIỚI HẠN',c='#1fae5a',s=50,x=1450,y=130)],mood='n'),
'sixty':dict(bg='sun:#c23a8a:#d8509e',props=[('big',1300,380,1,{'txt':'60 PHÚT','size':170,'w':900}),pl('MỖI TRÒ CHƠI',s=60,x=1300,y=640)],mood='n'),
'g1':dict(bg='world',props=[('crowd',1100,860,.8,{'n':5,'gap':130}),pl('G1: NHIỀU NGƯỜI QUA MÁY CHỦ',c='#3a6ad8',s=40,x=1380,y=300)],mood='n'),
'total':dict(bg='grad:#2f8a5a:#3aa36c',props=[('big',1300,380,1,{'txt':'180 PHÚT','size':170,'w':900}),pl('CẢ NGÀY, MỌI TRÒ',s=56,x=1300,y=650)],mood='n'),
'swap':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1150,860,1.6,{'c':'#ff7a90'}),('arrow',1600,500,1.0,{'up':True,'c':'#ff9a2e'})],mood='smile'),
'cap':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bars',1000,820,1.0,{'v':[(100,'#ff9a2e','TRÒ 1'),(100,'#ff9a2e','TRÒ 2'),(100,'#ff9a2e','TRÒ 3')]}),pl('TỔNG = 180',c='#e8263c',s=64,x=1450,y=330)],mood='n'),
'math':dict(bg='sun:#2a2f8a:#3a42ae',props=[('big',1300,380,1,{'txt':'60+60+60','size':130,'w':900}),('clock',1650,600,.6,{'sp':6})],mood='smile'),
'warn':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.4),pl('QUÁ 180 PHÚT HẠI SỨC KHỎE',s=44,x=1350,y=820)],mood='n'),
'remind':dict(lay='st',props=[('clock',300,330,.9,{'sp':6}),pl('30 PHÚT NHẮC 1 LẦN',c='#e8263c',s=40,x=780,y=340)],head=('CẢNH BÁO TRÊN MÀN HÌNH',Y,46,540,90),mood='n'),
'm2':dict(myst=(2,'BỐ MẸ LÀM GÌ?',('#2a7ad8','#3f92f0')),mood='n'),
'reg':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'DƯỚI 16 TUỔI','q':0,'c':'#8a6ad8'}),('doc',1700,480,.5,{'h':'ĐĂNG KÝ','sub':'cha mẹ','sc':'#1fae5a'})],mood='n'),
'watch':dict(bg='grad:#2f8a5a:#3aa36c',props=[('mag',1250,500,1.2),pl('GIÁM SÁT GIỜ + NỘI DUNG',c='#3a6ad8',s=46,y=860)],mood='n'),
'meeting':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1150,860,.9,{'n':3,'gap':170}),pl('HỌP PHỤ HUYNH?',s=60,x=1450,y=300)],mood='shock'),
'data':dict(lay='st',props=[('list',540,160,1.2,{'items':[('Họ tên','#1fae5a'),('Ngày sinh','#1fae5a'),('Số điện thoại','#1fae5a')],'gap':.6})],head=('NHÀ PHÁT HÀNH LƯU',Y,50,540,80),mood='n'),
'phone':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1300,520,1.0,{'msgs':ph(('Mã xác thực','#4a78d8'),('Đã xác thực','#1fae5a'))}),('check',1700,420,.8)],mood='n'),
'code':dict(bg='ground:#ffd9a0:#ffb877',props=[('pile',1300,860,1,{'n':8}),pl('MÃ GIẢM GIÁ',s=60,x=1450,y=300)],mood='smile'),
'ask':dict(bg='sun:#2a2f8a:#3a42ae',props=[('zzz',1300,430,1.4),pl('ROBLOX CÓ THEO?',s=64,x=1350,y=760)],mood='sly'),
'vng':dict(lay='st',props=[('clock',300,330,.9,{'sp':4}),pl('180 PHÚT / NGÀY',c='#e8263c',s=44,x=780,y=340)],head=('TIN TỪ TRANG CÔNG NGHỆ',Y,46,540,90),mood='n'),
'careful':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('mag',1250,500,1.2),pl('CHƯA CÓ THÔNG BÁO CHÍNH THỨC',c='#ff9a2e',s=44,y=860)],mood='sly'),
'lockout':dict(bg='dusk',props=[('lock',1250,500,1.3,{'closed':1}),('kid',1650,860,1.0,{'c':'#ffc13a'})],mood='smile'),
'm3':dict(myst=(3,'TỐI NAY LÀM GÌ?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Mở tài khoản của con','#1fae5a'),('Tuổi khai có đúng?','#1fae5a')],'gap':.9})],head=('MẸO 1',Y,56,540,80),mood='smile'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Hẹn giờ chơi','#1fae5a'),('Giới hạn tiền nạp','#1fae5a'),('Chặn từng trò','#1fae5a')],'gap':.7})],head=('MẸO 2',Y,60,1350,230),mood='n'),
'tip3':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1150,860,2.0,{'c':'#ffc13a'}),('check',1600,500,1.2),pl('HỎI CON CHƠI GÌ, VỚI AI',c='#1fae5a',s=44,x=1350,y=270)],mood='n'),
'hide':dict(bg='room',props=[('phone',1500,540,.9,{'msgs':ph(('Tìm ra rồi!','#4a78d8'))})],mood='smile'),
'fine':dict(lay='st',props=[('big',540,320,1,{'txt':'MỨC PHẠT?','size':110,'w':520}),('zzz',400,480,.8)],head=('NHẦM SỐ 1',Y,60,540,90),mood='n'),
'duty':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'NHÀ PHÁT HÀNH','q':0,'c':'#3a6ad8'}),('shield',1700,480,.9,{'c':'#3a6ad8'})],mood='n'),
'scope':dict(lay='st',props=[('flags',130,330,.7,{'f':[('G1','#3a6ad8')]}),('mag',700,330,.7)],head=('NHẦM SỐ 2',Y,60,540,90),mood='n'),
'check':dict(bg='sun:#2f8a5a:#3aa36c',props=[('mag',1250,500,1.2),pl('XEM THÔNG BÁO NHÀ PHÁT HÀNH',c='#3a6ad8',s=44,y=860)],mood='n'),
'update':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'NĂM 2024','dd':'?'}),('clock',1650,520,.8,{'sp':4})],head=('NHẦM SỐ 3',Y,60,1350,200),mood='sly'),
'cry':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('HẾT GIỜ RỒI CON',s=54,x=1450,y=300)],mood='smile'),
'src':dict(lay='st',props=[('doc',540,320,.85,{'h':'NGUỒN CHÍNH','sub':'Nghị định 147/2024','stamp':'ĐIỀU 39','sc':'#3a6ad8'})],mood='n'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Dưới 18: 60 phút / trò','#1fae5a'),('Tối đa 180 phút / ngày','#1fae5a'),('Cảnh báo mỗi 30 phút','#ff9a2e')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('door',1150,860,1.0,{'name':'DƯỚI 16: BỐ MẸ','q':0,'c':'#8a6ad8'}),('door',1650,860,1.0,{'name':'NHÀ PHÁT HÀNH','q':0,'c':'#3a6ad8'})],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('GIỜ CÂU CÁ!',Y,80,1300,820),mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'SÁNG MAI: HÀNG TRĂM VỤ KIỆN','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
