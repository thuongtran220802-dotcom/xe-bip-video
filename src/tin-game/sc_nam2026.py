from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
SG='Roblox, báo cáo quý 3/2026';FTC='FTC, TechCrunch';TX='Bản tin AG Texas, TechCrunch';MDL='Các trang theo dõi MDL 3166 (chưa phải hồ sơ tòa)';ND='Nghị định 147/2024/NĐ-CP, Điều 39'
SRC={'bar1':SG,'bar2':SG,'up':SG,'rev':SG,'bookings':SG,'loss':SG,'line':'Oppenheimer, dẫn lại bởi EBC 22/12/2026','build':'Roblox Newsroom 8/12/2026','flood':'Roblox Newsroom 8/12/2026','age16':'Beebom 9/12/2026','ftc':FTC,'deny':FTC,'texas':TX,'five':TX,'mdl':MDL,'notclass':MDL,'hearing':MDL,'law':ND,'warn30':ND,'scam':'Roblox Support (trang chính thức)'}
SHAKE={'hook':.1,'loss':.5,'ftc':.9,'texas':.9}
SOFT=()
COVER=('ROBLOX','2026!','MỘT NĂM NHIỀU CHUYỆN')
WHO={tag:who for who,_,tag,_ in script.EP['nam2026']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1300,430,1,{'a':0,'b':14,'u':' TRIỆU','size':170,'du':1.4}),pl('NGƯỜI CHƠI HỤT MỖI NGÀY',s=50,x=1300,y=620,dl=.6),('coinrain',1700,420,.7)],mood='shock'),
'year':dict(bg='ground:#ffd9a0:#ffb877',props=[('bag',1300,560,1.2),('coinrain',1650,420,.8)],mood='sly'),
'para':dict(bg='sun:#5a35d8:#7450ee',props=[('big',1300,380,1,{'txt':'ĐIỀU BẤT NGỜ','size':110,'w':900}),('zzz',1300,640,1.2)],mood='shock'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'NGƯỜI CHƠI VÀ TIỀN',('#d83a5a','#ee5272')),mood='n'),
'bar1':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bars',1200,820,1.0,{'v':[(520,'#4fa8f0','QUÝ 3/2025')]}),('num',1500,330,1,{'a':0,'b':152,'u':' TRIỆU','size':90,'du':1.1,'c':'#fff'})],mood='n'),
'bar2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bars',1000,820,1.0,{'v':[(520,'#4fa8f0','QUÝ 3/2025'),(470,'#ff6a6a','QUÝ 3/2026')]}),('arrow',1560,520,.9,{'up':False,'c':'#e8263c'}),pl('−9%',s=96,x=1560,y=780,dl=.9)],mood='shock'),
'stadium':dict(bg='world',props=[('crowd',1000,860,.8,{'n':6,'gap':130}),pl('14 TRIỆU = MẤY TRĂM SÂN',s=46,x=1350,y=260)],mood='shock'),
'up':dict(bg='sun:#2f8a5a:#3aa36c',props=[('arrow',1300,480,1.4,{'up':True,'c':'#3fd07a'}),pl('+12% SO VỚI QUÝ TRƯỚC',c='#1fae5a',s=54,x=1300,y=800,dl=.4)],mood='smile'),
'rev':dict(bg='ground:#ffd9a0:#ffb877',props=[('num',1300,430,1,{'a':0,'b':16,'u':'%','size':200,'du':1.2}),pl('DOANH THU GHI SỔ',c='#3a6ad8',s=50,x=1300,y=650,dl=.5)],mood='n'),
'bookings':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('num',1300,430,1,{'a':0,'b':12,'u':'%','size':200,'du':1.2,'c':'#ff8a8a'}),('arrow',1700,620,.8,{'up':False,'c':'#e8263c'}),pl('TIỀN NẠP THẬT GIẢM',s=50,x=1300,y=700,dl=.5)],mood='n'),
'loss':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('num',1300,430,1,{'a':0,'b':230,'u':' TRIỆU ĐÔ','size':100,'du':1.3}),pl('LỖ TRONG QUÝ',s=64,x=1300,y=650,dl=.6),('warn',1740,230,.55)],mood='shock'),
'boss':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,1.1,{'name':'PHÒNG SẾP','q':0,'c':'#8a6ad8'}),('zzz',1650,380,.9)],mood='shock'),
'line':dict(bg='grad:#2a2470:#3a3390',props=[('arrow',1300,460,1.3,{'up':True,'c':'#3fd07a'}),pl('+24% NGƯỜI CHƠI CÙNG LÚC',c='#1fae5a',s=50,x=1300,y=800,dl=.5)],mood='smile'),
'ai':dict(bg='sun:#c23a8a:#d8509e',props=[('big',1300,380,1,{'txt':'TRÍ TUỆ NHÂN TẠO','size':96,'w':900}),('stars',1300,520,.8,{'n':8})],mood='smile'),
'build':dict(bg='sun:#2a2f8a:#3a42ae',props=[('phone',1300,560,1.0,{'msgs':ph(('Gõ vài câu...','#4a78d8'),('Ra một trò chơi!','#1fae5a'))}),('stars',1300,520,.9,{'n':6})],head=('ROBLOX BUILD',Y,80,1300,150),mood='smile'),
'flood':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1300,400,1,{'a':0,'b':300,'u':' NGHÌN TRÒ','size':100,'du':1.4}),pl('1,3 TRIỆU NGƯỜI THỬ',c='#3a6ad8',s=52,x=1300,y=620,dl=.7)],mood='n'),
'age16':dict(bg='grad:#2f8a5a:#3aa36c',props=[('door',1150,860,1.0,{'name':'TỪ 9 TUỔI','q':0,'c':'#1fae5a'}),('door',1650,860,1.0,{'name':'TRÒ: 16+','q':0,'c':'#3a6ad8'})],mood='n'),
'prompt':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('TRỐN SẾP ĐI CÂU!',Y,70,1300,820),mood='smile'),
'm2':dict(myst=(2,'NHỮNG VỤ KIỆN',('#2a7ad8','#3f92f0')),mood='n'),
'ftc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('court',1300,600,1.0,{'c':'#d83a5a'}),pl('FTC + UTAH + PENNSYLVANIA',s=46,x=1300,y=250),('cal',1730,560,.55,{'m':'THÁNG 12','dd':'22'})],mood='n'),
'deny':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('scale',1300,520,1.2,{'lt':'CÁO BUỘC','rt':'PHỦ NHẬN','tilt':.0})],mood='n'),
'texas':dict(bg='world',props=[('flags',800,560,.9,{'f':[('TX','#d83a5a')]}),('num',1500,420,1,{'a':0,'b':75,'u':' TRIỆU ĐÔ','size':100,'du':1.3}),('cal',1100,300,.55,{'m':'THÁNG 12','dd':'23'})],mood='n'),
'five':dict(bg='ground:#ffd9a0:#ffb877',props=[('pile',1250,860,1,{'n':5}),pl('5 LẦN × 15 TRIỆU ĐÔ',c='#3a6ad8',s=52,x=1450,y=300)],mood='n'),
'vase':dict(bg='sun:#c23a8a:#d8509e',props=[('cross',1300,480,1.4),pl('KHÔNG NHẬN LỖI',s=70,x=1300,y=760,dl=.4)],mood='sly'),
'mdl':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('court',1150,600,.8,{'c':'#3a6ad8'}),('num',1650,330,1,{'a':0,'b':203,'u':' VỤ','size':110,'du':1.3}),pl('MDL 3166 · BẮC CALIFORNIA',s=40,x=1400,y=800)],mood='n'),
'notclass':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('cross',1250,470,1.3),pl('KHÔNG QUỸ CHIA TIỀN',s=50,x=1350,y=780)],mood='n'),
'hearing':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 1','dd':'13'}),pl('ĐIỀU TRẦN',c='#3a6ad8',s=44,x=780,y=340)],head=('MỐC: 13/1/2027',Y,52,540,90),mood='n'),
'nojudg':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('scale',1300,520,1.2,{'lt':'AI ĐÚNG?','rt':'CHƯA KẾT LUẬN','tilt':.0})],mood='n'),
'lawyers':dict(bg='dusk',props=[('pile',1300,860,1,{'n':10}),('clock',1700,480,.8,{'sp':5})],mood='sly'),
'm3':dict(myst=(3,'BỐ MẸ LÀM GÌ?',('#e08a10','#f5a42a')),mood='n'),
'law':dict(lay='st',props=[('clock',300,380,.9,{'sp':4}),('num',760,320,.6,{'a':0,'b':180,'u':' PHÚT','size':110,'du':1.3})],head=('DƯỚI 18 TUỔI',Y,52,540,90),mood='n'),
'warn30':dict(bg='grad:#2f8a5a:#3aa36c',props=[('warn',1250,470,1.2),pl('CẢNH BÁO MỖI 30 PHÚT',c='#e8263c',s=48,x=1350,y=780)],mood='n'),
'scam':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('phone',1350,520,1.0,{'msgs':ph(('ROBUX MIỄN PHÍ!','#e8263c'),('Gửi mật khẩu','#ff9a2e'))})],head=('ĐÒI MẬT KHẨU = LỪA',Y,60,1350,130),mood='shock'),
'gift':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1250,520,1.1,{'closed':0}),('cross',1680,420,1.2),pl('KHÔNG ĐƯA MẬT KHẨU',s=52,y=860)],mood='sly'),
'steps':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Đổi mật khẩu ngay','#1fae5a'),('Đăng xuất thiết bị khác','#1fae5a')],'gap':.8})],head=('LỠ ĐƯA RỒI?',Y,64,1350,230),mood='n'),
'age':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('door',1250,860,1.2,{'name':'TUỔI KHAI','q':0,'c':'#1fae5a'}),('shield',1700,480,.9,{'c':'#1fae5a'})],mood='n'),
'control':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Hẹn giờ chơi','#1fae5a'),('Giới hạn trò chuyện','#1fae5a')],'gap':.7})],head=('CÔNG CỤ CHO BỐ MẸ',Y,50,1350,230),mood='n'),
'call':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Gọi 111','#1fae5a'),('Lưu tin nhắn','#4a78d8'))}),('shield',760,400,.6,{'c':'#1fae5a'})],head=('TỔNG ĐÀI 111',Y,50,540,80),mood='n'),
'sit':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('CHƠI VỚI AI?',s=60,x=1450,y=300)],mood='smile'),
'calm':dict(bg='sun:#ffb27a:#ffe6b0',props=[('shield',1300,500,1.2,{'c':'#1fae5a'}),pl('HỎI BẰNG QUAN TÂM',c='#1fae5a',s=54,y=820)],mood='smile'),
'three':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('flags',700,560,.9,{'f':[('NGƯỜI','#3a6ad8'),('TIỀN','#d8a23a'),('AN TOÀN','#1fae5a')]})],mood='n'),
'sum1':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,330,1.0,{'items':[('Người chơi giảm, chưa nguội','#ff9a2e'),('Tiền ghi sổ chậm','#ff9a2e'),('An toàn trẻ em nóng nhất','#e8263c')],'gap':.8})],head=('NHÌN LẠI',Y,64,1350,230),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('scale',1300,520,1.2,{'lt':'VỤ KIỆN','rt':'VIỆC BỐ MẸ LÀM','tilt':.1})],mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('NĂM SAU: NHIỀU CÁ HƠN',Y,60,1300,820),mood='smile'),
'src':dict(lay='st',props=[('doc',540,320,.85,{'h':'NGUỒN','sub':'báo cáo, thông cáo, nghị định','stamp':'ĐÃ KIỂM','sc':'#1fae5a'})],mood='n'),
'stale':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'27/12','dd':'✓'}),('clock',1650,520,.8,{'sp':4})],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: QUẢNG CÁO TRƯỚC GAME','size':48,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
