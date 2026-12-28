from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
DF='Roblox DevForum 14/12/2026';PG='PocketGamer.biz 15/12/2026';PP='PPC Land 18/12/2026'
SRC={'date':DF,'roll':DF,'phones':PG,'more':DF,'skip5':DF,'exempt':DF,'share70':DF,'rewarded':DF,'why':DF,'nooptout':DF,'feb15':DF,'cap':DF,'mod':DF,'agegd':DF,'unknown':PP,'vn':'Chưa có nguồn nêu nước','newpt':PG,'tip3':'Nghị định 147/2024/NĐ-CP'}
SHAKE={'hook':.1,'unknown':.5}
SOFT=()
COVER=('ROBLOX','QUẢNG CÁO!','BỎ QUA SAU 5 GIÂY')
WHO={tag:who for who,_,tag,_ in script.EP['qc']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('phone',1300,560,1.0,{'msgs':ph(('QUẢNG CÁO VIDEO','#e8263c'),('Bỏ qua sau 5 giây','#3a6ad8'))})],head=('TRƯỚC KHI VÀO GAME',Y,64,1300,130),mood='shock'),
'gate':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,1.1,{'name':'CỔNG BẢO VỆ','q':0,'c':'#8a6ad8'}),('arrow',1700,560,.7,{'up':False,'c':'#e8263c'})],mood='shock'),
'para':dict(bg='sun:#5a35d8:#7450ee',props=[('big',1300,380,1,{'txt':'2 NHÓM ĐƯỢC MIỄN','size':100,'w':900}),('zzz',1300,640,1.2)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'date':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'14'}),pl('THÔNG BÁO CHÍNH THỨC',c='#3a6ad8',s=40,x=780,y=340)],head=('DIỄN ĐÀN NHÀ PHÁT TRIỂN',Y,40,540,90),mood='n'),
'm1':dict(myst=(1,'AI PHẢI XEM?',('#d83a5a','#ee5272')),mood='n'),
'roll':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('cal',1150,480,1.1,{'m':'THÁNG 12','dd':'15'}),('crowd',1600,860,.6,{'n':3,'gap':110}),pl('MỘT NHÓM NHỎ',s=50,x=1450,y=250)],mood='n'),
'phones':dict(bg='world',props=[('phone',1200,540,.8,{'msgs':ph(('iPhone','#4a78d8'))}),('phone',1600,540,.8,{'rot':.05,'msgs':ph(('Android','#1fae5a'))})],mood='n'),
'lucky':dict(bg='sun:#2f8a5a:#3aa36c',props=[('stars',1300,480,1.0,{'n':10}),('big',1300,420,1,{'txt':'MAY MẮN?','size':110,'w':900})],mood='sly'),
'more':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('arrow',1300,480,1.2,{'up':True,'c':'#ff9a2e'}),pl('SẼ MỞ THÊM NƠI KHÁC',c='#8a6ad8',s=50,y=800)],mood='n'),
'skip5':dict(bg='grad:#2a2470:#3a3390',props=[('clock',1250,470,1.3,{'sp':4}),('num',1650,470,1,{'a':0,'b':5,'u':' GIÂY','size':110,'du':1.3})],mood='n'),
'sip':dict(bg='ground:#ffd9a0:#ffb877',props=[('popcorn',1300,640,1.4),('clock',1700,420,.7,{'sp':6})],mood='smile'),
'tube':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('door',1300,860,1.1,{'name':'QUẢNG CÁO','q':0,'c':'#e8263c'}),('arrow',1700,560,.8,{'up':True,'c':'#ffd83a'})],mood='sly'),
'exempt':dict(bg='sun:#2f8a5a:#3aa36c',props=[('door',1150,860,1.0,{'name':'GAME TRẢ PHÍ','q':0,'c':'#1fae5a'}),('door',1650,860,1.0,{'name':'ROBLOX PLUS','q':0,'c':'#3a6ad8'})],mood='n'),
'plus':dict(bg='sun:#c23a8a:#d8509e',props=[('popcorn',1300,640,1.4),('check',1700,420,1.0),pl('KHÔNG QUẢNG CÁO',c='#1fae5a',s=50,x=1350,y=300)],mood='smile'),
'patience':dict(bg='dusk',props=[('clock',1300,470,1.3,{'sp':2}),pl('ĐĂNG KÝ KIÊN NHẪN',c='#8a6ad8',s=50,y=830)],mood='sly'),
'm2':dict(myst=(2,'AI ĐƯỢC LỢI?',('#2a7ad8','#3f92f0')),mood='n'),
'share70':dict(bg='ground:#ffd9a0:#ffb877',props=[('num',1300,430,1,{'a':0,'b':70,'u':'%','size':220,'du':1.3}),pl('DOANH THU QUẢNG CÁO, BẰNG ROBUX',c='#3a6ad8',s=40,x=1300,y=650,dl=.6)],mood='smile'),
'rewarded':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('scale',1300,520,1.2,{'lt':'XEM ĐỂ NHẬN THƯỞNG','rt':'TRƯỚC KHI VÀO','tilt':.0})],mood='n'),
'shop':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('pile',1300,860,1,{'n':10}),('coinrain',1700,420,.8)],mood='shock'),
'why':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Trải nghiệm đồng nhất','#1fae5a'),('Ủng hộ game mình chơi','#1fae5a'),('Ai cũng kiếm như nhau','#1fae5a')],'gap':.9})],head=('LÝ DO ROBLOX NÊU',Y,52,540,70),mood='n'),
'nooptout':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('lock',1250,520,1.1,{'closed':1}),pl('KHÔNG THỂ TẮT',s=64,x=1450,y=800)],mood='n'),
'feb15':dict(bg='sun:#2a2f8a:#3a42ae',props=[('cal',1300,480,1.3,{'m':'THÁNG 2','dd':'15'}),pl('NĂM 2027',c='#3a6ad8',s=60,x=1300,y=800,dl=.4)],mood='n'),
'cap':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('clock',1250,470,1.2,{'sp':3}),('zzz',1700,420,1.0),pl('GIỚI HẠN SỐ LẦN HIỆN',s=44,y=830)],mood='n'),
'sep':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,1.1,{'name':'PHÒNG SẾP','q':0,'c':'#8a6ad8'}),('zzz',1650,380,.9)],mood='shock'),
'm3':dict(myst=(3,'NHÀ CÓ CON?',('#e08a10','#f5a42a')),mood='n'),
'mod':dict(bg='grad:#2f8a5a:#3aa36c',props=[('shield',1300,500,1.3,{'c':'#1fae5a'}),pl('QUA KIỂM DUYỆT',c='#1fae5a',s=50,y=820)],mood='n'),
'agegd':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1300,860,1.2,{'name':'PHÙ HỢP LỨA TUỔI','q':0,'c':'#3a6ad8'})],mood='n'),
'unknown':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('zzz',1250,430,1.5),pl('DƯỚI 13 TUỔI CÓ THẤY?',c='#e8263c',s=50,x=1350,y=800)],mood='shock'),
'callme':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1250,540,.9,{'msgs':ph(('Chú ơi!','#4a78d8'),('Thấy gì lạ?','#ff9a2e'))}),('shield',1650,480,.9,{'c':'#1fae5a'})],head=('THẤY LẠ, GỌI CHÚ',Y,60,1450,130),mood='smile'),
'vn':dict(bg='world',props=[('flags',800,560,.9,{'f':[('VN','#d83a5a')]}),('zzz',1500,430,1.2),pl('CHƯA NÊU NƯỚC NÀO',s=48,x=1500,y=780)],mood='n'),
'newpt':dict(bg='sun:#c23a8a:#d8509e',props=[('arrow',1300,480,1.2,{'up':True,'c':'#ffd83a'}),pl('MỚI: VIDEO TRƯỚC KHI VÀO',c='#e8263c',s=48,y=820)],mood='n'),
'tip1':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Tặng Robux!','#e8263c'),('Bấm ngay','#ff9a2e'))}),('cross',760,400,.7)],head=('MẸO 1: ROBUX MIỄN PHÍ = LỪA',Y,40,540,80),mood='n'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Không bấm đường dẫn lạ','#1fae5a'),('Không nhập mật khẩu ngoài Roblox','#1fae5a')],'gap':.7})],head=('MẸO 2',Y,60,1350,230),mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('clock',1250,470,1.2,{'sp':4}),('num',1650,470,1,{'a':0,'b':180,'u':' PHÚT','size':90,'du':1.3})],head=('MẸO 3: HẸN GIỜ',Y,56,1400,160),mood='n'),
'tip4':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Bình tĩnh','#1fae5a'),('Hỏi con','#4a78d8'),('Báo Roblox','#ff9a2e'))}),('shield',760,400,.6,{'c':'#1fae5a'})],head=('MẸO 4',Y,56,540,80),mood='n'),
'tip5':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Chụp màn hình','#4a78d8'),('Báo Roblox','#ff9a2e'))}),('shield',760,400,.6,{'c':'#1fae5a'})],head=('MẸO 5',Y,56,540,80),mood='n'),
'fresh':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'12/2026','dd':'!'}),('clock',1650,520,.8,{'sp':4})],mood='n'),
'sit':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('XEM CÙNG CON',s=60,x=1450,y=300)],mood='smile'),
'why2':dict(bg='ground:#ffd9a0:#ffb877',props=[('coinrain',1300,560,1.0),('kid',1700,860,1.2,{'c':'#4fc3ff'})],head=('CON CHƠI · TIỀN QUA ROBUX',Y,50,1300,200),mood='n'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Từ 15/12/2026','#1fae5a'),('Bỏ qua sau 5 giây','#1fae5a'),('Miễn: game trả phí, Plus','#1fae5a')],'gap':.8})],head=('TÓM LẠI',Y,56,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1300,430,1,{'a':0,'b':70,'u':'%','size':200,'du':1.2}),pl('KHÔNG TẮT ĐƯỢC',c='#e8263c',s=50,x=1300,y=650,dl=.5)],mood='n'),
'sum3':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('zzz',1250,430,1.4),pl('CHƯA RÕ: DƯỚI 13 TUỔI, NƯỚC NÀO',c='#e8263c',s=40,x=1350,y=800)],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('BỎ QUA RỒI ĐI CÂU',Y,70,1300,820),mood='smile'),
'src':dict(lay='st',props=[('doc',540,320,.85,{'h':'NGUỒN','sub':'Roblox, PocketGamer, PPC Land','stamp':'ĐÃ KIỂM','sc':'#1fae5a'})],mood='n'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':'#3a6ad8'}),pl('KÊNH TỰ LÀM',c='#3a6ad8',s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG ROBLOX','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
