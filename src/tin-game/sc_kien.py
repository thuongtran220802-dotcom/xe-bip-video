from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
S1='Trang theo dõi MDL 3166 (chưa phải hồ sơ tòa)';S2='Nhiều trang theo dõi vụ kiện'
SRC={'date':'Báo cáo ngày 1/12/2026','panel':S2,'court':S2,'fam':S2,'accuse':S2,'start':S2,'end':S2,'states':'TechCrunch, bản tin AG Texas','ftc':'FTC, TechCrunch','arb':S2,'hearing':S2,'misu':S2,'agechk':'Roblox Newsroom','kids':'Roblox Newsroom','src':S1,'stale':S2}
SHAKE={'hook':.1}
SOFT=()
COVER=('HÀNG TRĂM','VỤ KIỆN','GOM VỀ MỘT TÒA')
WHO={tag:who for who,_,tag,_ in script.EP['kien']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1300,430,1,{'a':0,'b':203,'u':' VỤ KIỆN','size':130,'du':1.4}),('gavel',1300,700,.5)],mood='shock'),
'boss':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,1.1,{'name':'PHÒNG SẾP','q':0,'c':'#8a6ad8'}),('zzz',1650,380,.9)],mood='shock'),
'not':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('big',1300,380,1,{'txt':'KHÔNG PHẢI','size':110,'w':900}),pl('KIỆN TẬP THỂ',c='#e8263c',s=64,x=1300,y=620)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'date':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'1'}),pl('BÁO CÁO GẦN NHẤT',c='#3a6ad8',s=40,x=780,y=340)],head=('SỐ LIỆU 1/12/2026',Y,48,540,90),mood='n'),
'm1':dict(myst=(1,'VÌ SAO GOM?',('#d83a5a','#ee5272')),mood='n'),
'panel':dict(lay='st',props=[('court',300,350,.5,{'c':'#3a6ad8'}),pl('GOM VỀ MỘT NƠI',s=44,c='#3a6ad8',x=780,y=330)],head=('THÁNG 12 NĂM NGOÁI',Y,50,540,90),mood='n'),
'court':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('court',1300,600,1.0,{'c':'#3a6ad8'}),pl('MDL 3166 · BẮC CALIFORNIA',s=48,x=1300,y=250)],mood='n'),
'bills':dict(bg='ground:#ffd9a0:#ffb877',props=[('pile',1300,860,1,{'n':8}),pl('MỘT XẤP HÓA ĐƠN',s=56,x=1450,y=300)],mood='smile'),
'judge':dict(bg='sun:#c23a8a:#d8509e',props=[('gavel',1300,640,.9),pl('1 THẨM PHÁN, VIỆC CHUNG',s=46,x=1350,y=250)],mood='n'),
'fam':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('crowd',1150,860,.8,{'n':4,'gap':150}),pl('TỪNG GIA ĐÌNH NỘP RIÊNG',c='#8a6ad8',s=46,x=1350,y=300)],mood='n'),
'accuse':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('scale',1300,520,1.2,{'lt':'CÁO BUỘC','rt':'CHƯA PHÁN QUYẾT','tilt':.0})],mood='n'),
'deny':dict(bg='sun:#2a2f8a:#3a42ae',props=[('cross',1300,480,1.5),pl('PHỦ NHẬN',c='#e8263c',s=84,x=1300,y=760)],mood='n'),
'nojudg':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('scale',1300,520,1.2,{'lt':'AI ĐÚNG?','rt':'CHƯA KẾT LUẬN','tilt':.0})],mood='n'),
'm2':dict(myst=(2,'TĂNG THẾ NÀO?',('#2a7ad8','#3f92f0')),mood='n'),
'start':dict(lay='st',props=[('num',540,300,1,{'a':0,'b':85,'u':' VỤ','size':150,'du':1.2}),('crowd',200,520,.5,{'n':3,'gap':110})],head=('ĐẦU NĂM',Y,56,540,100),mood='n'),
'end':dict(bg='grad:#2a2470:#3a3390',props=[('num',1350,420,1,{'a':85,'b':203,'u':' VỤ','size':170,'du':1.5}),('arrow',1700,700,1.0,{'up':True,'c':'#e8263c'})],head=('ĐẦU THÁNG 12',Y,60,1350,260),mood='n'),
'plus7':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1300,430,1,{'a':0,'b':7,'u':' VỤ MỚI','size':150,'du':1.0}),pl('RIÊNG THÁNG 11',c='#3a6ad8',s=54,x=1300,y=650)],mood='n'),
'serious':dict(bg='dusk',props=[('bars',1000,820,1.0,{'v':[(85,'#3a6ad8','ĐẦU NĂM'),(203,'#e8263c','THÁNG 12')]})],mood='n'),
'states':dict(bg='world',props=[('flags',700,560,.9,{'f':[('TX','#d83a5a'),('FL','#3a6ad8'),('IA','#d8a23a')]}),pl('TEXAS: 75 TRIỆU ĐÔ',c='#e8263c',s=50,x=1350,y=300)],mood='n'),
'ftc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('court',1300,600,.9,{'c':'#d83a5a'}),pl('FTC + 2 BANG KIỆN',s=50,x=1350,y=250)],mood='n'),
'three':dict(bg='world',props=[('flags',700,560,.9,{'f':[('NHÀ','#3a6ad8'),('BANG','#d83a5a'),('FTC','#8a3ad8')]})],mood='n'),
'sleep':dict(bg='night',props=[('moon',1300,420,1.2,{'bgc':'#181550'})],mood='smile'),
'ask':dict(bg='sun:#2a2f8a:#3a42ae',props=[('zzz',1300,430,1.4)],mood='sly'),
'arb':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('door',1150,860,1.0,{'name':'TÒA ÁN','q':0,'c':'#3a6ad8'}),('arrow',1450,600,.9,{'up':True,'c':'#ff9a2e'}),('door',1700,860,1.0,{'name':'TRỌNG TÀI','q':0,'c':'#8a6ad8'})],mood='n'),
'ifyes':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('arrow',1300,480,1.2,{'up':True,'c':'#ff9a2e'}),pl('CHUYỂN SANG TRỌNG TÀI',c='#8a6ad8',s=50,y=800)],mood='n'),
'whatarb':dict(bg='ground:#ffd9a0:#ffb877',props=[('big',1300,380,1,{'txt':'NGOÀI TÒA ÁN','size':100,'w':900})],mood='n'),
'hearing':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 1','dd':'13'}),pl('ĐIỀU TRẦN',c='#3a6ad8',s=44,x=780,y=340)],head=('MỐC: 13/1',Y,60,540,90),mood='n'),
'wait':dict(bg='dusk',props=[('clock',1300,470,1.3,{'sp':4})],mood='smile'),
'confused':dict(bg='ground:#ffd9a0:#ffb877',props=[('zzz',1300,420,1.4)],mood='shock'),
'nodate':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('cal',1300,480,1.3,{'m':'XỬ?','dd':'?'})],mood='n'),
'misu':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('cross',1250,470,1.3),pl('KHÔNG QUỸ CHIA TIỀN',s=50,x=1350,y=780)],mood='n'),
'adscam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.1,{'msgs':[('Nhận đền bù ngay!','#e8263c'),('Gửi thông tin!','#ff9a2e')]})],mood='shock'),
'run':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.3),pl('ĐÒI MẬT KHẨU = LỪA ĐẢO',s=48,y=800)],mood='angry'),
'bridge':dict(bg='sun:#ffb27a:#ffe6b0',props=[('shield',1300,500,1.2,{'c':'#1fae5a'})],mood='smile'),
'm3':dict(myst=(3,'NHÀ CÓ CON LÀM GÌ?',('#e08a10','#f5a42a')),mood='n'),
'agechk':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'KIỂM TRA TUỔI','q':0,'c':'#1fae5a'}),('shield',1700,480,.9,{'c':'#1fae5a'})],mood='n'),
'kids':dict(bg='sun:#2f8a5a:#3aa36c',props=[('door',1150,860,1.0,{'name':'KIDS','q':0,'c':'#1fae5a'}),('door',1650,860,1.0,{'name':'SELECT','q':0,'c':'#3a6ad8'})],mood='n'),
'tip1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Mở tài khoản của con','#1fae5a'),('Tuổi khai có đúng?','#1fae5a')],'gap':.9})],head=('MẸO 1',Y,56,540,80),mood='smile'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Xem danh sách bạn bè','#1fae5a'),('Hẹn giờ chơi','#1fae5a'),('Giới hạn trò chuyện','#1fae5a')],'gap':.7})],head=('MẸO 2',Y,60,1350,230),mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1300,520,1.0,{'msgs':[('Sang app khác nhé','#e8263c')]}),('shield',1700,460,.9,{'c':'#e8263c','m':'x'})],head=('MẸO 3',Y,60,1300,160),mood='n'),
'tip4':dict(lay='st',props=[('phone',300,400,.7,{'msgs':[('Gọi 111','#1fae5a'),('Lưu tin nhắn','#4a78d8')]}),('shield',760,400,.6,{'c':'#1fae5a'})],head=('MẸO 4: GỌI 111',Y,50,540,80),mood='n'),
'sit':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('CHƠI VỚI AI?',s=60,x=1450,y=300)],mood='smile'),
'calm':dict(bg='sun:#ffb27a:#ffe6b0',props=[('shield',1300,500,1.2,{'c':'#1fae5a'}),pl('HỎI BẰNG QUAN TÂM',c='#1fae5a',s=54,y=820)],mood='smile'),
'more':dict(bg='dusk',props=[('clock',1300,470,1.3,{'sp':5}),pl('CÒN NHIỀU NGÀY TỚI',c='#8a6ad8',s=54,y=830)],mood='n'),
'src':dict(lay='st',props=[('doc',540,320,.85,{'h':'NGUỒN','sub':'trang theo dõi vụ kiện','stamp':'CHƯA PHẢI HỒ SƠ TÒA','sc':'#ff9a2e'})],mood='n'),
'stale':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'1/12','dd':'203'}),('clock',1650,520,.8,{'sp':4})],mood='sly'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Hàng trăm vụ riêng lẻ','#1fae5a'),('Gom về tòa Bắc California','#1fae5a'),('Không phải kiện tập thể','#ff9a2e')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('cal',1000,480,1.2,{'m':'THÁNG 1','dd':'13'}),('scale',1560,560,.55,{'lt':'PHỦ NHẬN','rt':'CHƯA KẾT LUẬN','tilt':0})],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('HỎI CHÁU TRƯỚC!',Y,70,1300,820),mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: ROBLOX 2026 NHÌN LẠI','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
