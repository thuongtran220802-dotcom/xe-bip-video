from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
F='FTC, 22/12/2026';TC='TechCrunch, ABC News 22/12';TN='The Next Web 22/12'
SRC={'hook':F,'who':F,'states':F,'court':F,'quote':F,'filter':F,'unfilter':F,'signup':F,'noparent':F,'coppa':F,'data':F,'controls':F,'ceo':F,'profit':F,'aware':F,'kids5':F,'users':'Roblox, 8/12/2026','disagree':TC,'cert':'ABC News 22/12','agefirst':'ABC News 22/12','relief':'ABC News, The Next Web'}
SHAKE={'hook':.1,'stop':.1,'score':1.0}
SOFT=()
COVER=('KIỆN CẢ','GIÁM ĐỐC?','MỸ KIỆN ROBLOX')
WHO={tag:who for who,_,tag,_ in script.EP['ftc']}
Y='#ffd83a'
WHO['ctas']='nu'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('court',1250,560,1.2),('flags',1580,330,.5,{'f':[('FTC','#d83a5a'),('UT','#3a6ad8'),('PA','#3a8a5a')]})],head=('CHÍNH PHỦ MỸ KIỆN!',Y,100,1250,190),mood='shock'),
'boss':dict(bg='ground:#ffd9a0:#ffb877',props=[('warn',1300,480,1.3),pl('BỊ KIỆN ĐÍCH DANH',s=64,x=1300,y=800)],mood='shock'),
'week':dict(bg='sun:#2f8a5a:#3aa36c',props=[('bag',1200,520,1.5),('cal',1650,480,.9,{'m':'TUẦN NÀY','dd':'!','rot':.08,'dl':.6}),pl('75 TRIỆU ĐÔ TEXAS',s=64,x=1300,y=830)],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'who':dict(lay='st',props=[('cal',300,330,1.15,{'m':'THÁNG 12','dd':'22'}),('flags',640,320,.8,{'f':[('FTC','#d83a5a')]})],head=('FTC CÔNG BỐ',Y,66,540,100),mood='n'),
'states':dict(bg='world',props=[('flags',900,560,1.0,{'f':[('FTC','#d83a5a'),('UT','#3a6ad8'),('PA','#3a8a5a')]})],head=('MỸ + 2 BANG',Y,90,1350,170),mood='n'),
'court':dict(bg='grad:#3a2a4a:#6a4a8a',props=[('court',1250,540,1.2),pl('TÒA LIÊN BANG, UTAH',c='#3a6ad8',s=56,y=860)],mood='n'),
'score':dict(bg='sun:#2f8a5a:#3aa36c',props=[('big',1250,520,1,{'txt':'2 - 0','size':300,'c':Y}),('stars',1250,520,.8,{'n':9}),pl('CHƯA ĐÁ XONG',s=76,y=800,dl=1.2)],mood='sly'),
'notverdict':dict(bg='dusk',props=[('gavel',1250,500,1.4),pl('CHƯA PHÁN QUYẾT',s=76,y=830)],mood='n'),
'm1':dict(myst=(1,'HỌ CÁO BUỘC GÌ?',('#d83a5a','#ee5272')),mood='n'),
'quote':dict(lay='st',props=[('doc',540,320,.95,{'h':'AN TOÀN','sub':'là cốt lõi trong mọi việc','stamp':'ROBLOX NÓI','sc':'#3a6ad8'})],mood='n'),
'filter':dict(bg='grad:#1f7fae:#2b95c8',props=[('shield',1250,470,1.5,{'c':'#1fae5a'}),pl('"LỌC TOÀN BỘ CHAT"',c='#1fae5a',s=64,y=830)],mood='n'),
'unfilter':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('shield',1250,470,1.5,{'c':'#8a93a8','m':'x'}),pl('CÁO BUỘC: KHÔNG LỌC',s=64,y=830)],mood='sly'),
'sieve':dict(bg='sun:#ffb27a:#ffe6b0',props=[('sieve',1300,520,1.4)],head=('RỔ THỦNG?',Y,100,1300,200),mood='sly'),
'signup':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Ngày sinh','#4a78d8'),('Tên','#4a78d8'),('Mật khẩu','#4a78d8')],'gap':.5})],head=('ĐĂNG KÝ',Y,56,540,70),mood='n'),
'noparent':dict(bg='grad:#2a2f5a:#4a3a7a',props=[('kid',1050,860,2.0,{'c':'#4fc3ff'}),('cross',1600,520,1.3),pl('KHÔNG BÁO BỐ MẸ',s=60,x=1330,y=330)],mood='n'),
'birthday':dict(bg='ground:#ffd9a0:#ffb877',props=[('cal',1250,520,1.3,{'m':'NGÀY SINH','dd':'??'}),('kid',1680,890,2.0,{'c':'#5fdc8a','dis':1})],mood='sly'),
'coppa':dict(lay='st',props=[('shield',300,340,1.1,{'c':'#8a6ad8','m':'x'}),pl('TRẺ DƯỚI 13',c='#8a6ad8',s=60,x=740,y=340)],head=('LUẬT COPPA',Y,66,540,100),mood='n'),
'data':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1250,520,1.2,{'h':'DỮ LIỆU CỦA TRẺ','sub':'thiếu sự đồng ý của cha mẹ','stamp':'CÁO BUỘC','sd':1.0})],mood='n'),
'controls':dict(lay='st',props=[('steps',90,520,.85,{'n':5,'du':2.5})],head=('NHIỀU BƯỚC MỚI THẤY',Y,52,540,80),mood='n'),
'maze':dict(bg='world',props=[('steps',860,830,.9,{'n':6,'du':3.4})],head=('MÊ CUNG CÀI ĐẶT',Y,80,1350,180),mood='smile'),
'm2':dict(myst=(2,'VÌ SAO KIỆN CẢ GIÁM ĐỐC?',('#2a7ad8','#3f92f0')),mood='n'),
'ceo':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('doc',1250,520,1.2,{'h':'GIÁM ĐỐC','sub':'cùng công ty bị kiện','stamp':'ĐÍCH DANH','sd':1.0})],mood='n'),
'profit':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,1.3,{'lt':'AN TOÀN','rt':'LỢI NHUẬN','tilt':.2}),pl('THEO CÁO BUỘC',s=60,x=1300,y=880)],mood='sly'),
'aware':dict(bg='night',props=[('clock',1300,460,1.4,{'sp':2}),pl('BIẾT NHIỀU NĂM',c='#8a6ad8',s=70,y=830)],mood='n'),
'named':dict(bg='ground:#ffd9a0:#ffb877',props=[('mag',1300,500,1.0),pl('ĐÍCH DANH',s=90,x=1300,y=830)],mood='shock'),
'kids5':dict(bg='sun:#c23a8a:#d8509e',props=[('crowd',980,860,1.0,{'n':6,'gap':140})],head=('TỪ 5 TUỔI',Y,130,1350,260),mood='n'),
'users':dict(bg='grad:#2a2470:#3a3390',props=[('num',1350,420,1,{'a':0,'b':138,'u':' TRIỆU','size':170,'du':1.8}),('crowd',950,860,.7,{'n':7,'gap':110})],head=('NGƯỜI CHƠI MỖI NGÀY',Y,60,1350,560),mood='n'),
'm3':dict(myst=(3,'ROBLOX ĐÁP LẠI',('#e08a10','#f5a42a')),mood='n'),
'disagree':dict(bg='grad:#3a2a5a:#6a4a9a',props=[('bubbles',0,0,1,{'b':[('Chúng tôi không đồng ý!',1350,320,780)]}),('shield',1350,640,1.0,{'c':'#8a6ad8'})],mood='n'),
'cert':dict(bg='sun:#2a2f8a:#3a42ae',props=[('doc',1250,520,1.2,{'h':'CHỨNG NHẬN','sub':'quyền riêng tư của trẻ em','stamp':'VẪN GIỮ','sc':'#1fae5a'})],mood='n'),
'agefirst':dict(bg='world',props=[('door',1250,860,1.2,{'name':'KIỂM TRA TUỔI','q':0,'c':'#1fae5a'}),pl('MỘT TRONG NHỮNG NƠI ĐẦU TIÊN',c='#1fae5a',s=44,y=130)],mood='n'),
'twoviews':dict(bg='grad:#1f7fae:#2b95c8',props=[('scale',1300,520,1.3,{'lt':'FTC','rt':'ROBLOX'})],mood='n'),
'popcorn':dict(bg='ground:#ffd9a0:#ffb877',props=[('popcorn',1300,640,1.8)],head=('CHƯA CÓ PHÁN QUYẾT',Y,64,1300,300),mood='smile'),
'relief':dict(lay='st',props=[('list',540,140,1.2,{'items':[('Phạt tiền','#e8263c'),('Hoàn tiền','#1fae5a'),('Buộc thay đổi cách làm','#4a78d8')],'gap':.6})],head=('ĐÒI GÌ?',Y,52,540,66),mood='n'),
'long':dict(bg='grad:#4a3a2a:#8a6a4a',props=[('clock',1250,480,1.4,{'sp':9}),('cal',1650,520,.8,{'m':'NHIỀU NĂM','dd':'?','rot':.08,'dl':.6})],mood='n'),
'week2':dict(lay='st',props=[('flags',130,330,.8,{'f':[('TX','#d8263c'),('FTC','#d83a5a')]}),('gavel',860,330,.55)],head=('2 TIN PHÁP LÝ',Y,60,540,90),mood='n'),
'ask':dict(bg='ground:#ffd9a0:#ffb877',props=[('zzz',1300,420,1.2,{})],mood='shock'),
'tip1':dict(lay='st',props=[('list',540,170,1.2,{'items':[('Cài đặt quyền riêng tư','#1fae5a'),('Ai được nhắn tin cho con?','#1fae5a')]})],head=('MẸO 1',Y,56,540,70),mood='smile'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('kid',1150,860,2.0,{'c':'#ffc13a'}),('check',1600,500,1.2),pl('TUỔI ĐÚNG = CÀI ĐẶT ĐÚNG',c='#1fae5a',s=50,x=1350,y=270)],mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1200,520,1.0,{'msgs':[('Cho xin mật khẩu!','#e8263c'),('Qua app khác nói nhé','#ff9a2e')]})],head=('BÁO BỐ MẸ NGAY',Y,62,1660,420,480),mood='n'),
'scam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1350,520,1.1,{'msgs':[('NẠP ROBUX GIÁ 1/10','#e8263c'),('Gửi mã thẻ!','#ff9a2e')]})],mood='shock'),
'stop':dict(bg='grad:#5a1a1a:#8a2a2a',props=[('warn',1250,470,1.4),pl('MẬT KHẨU, MÃ THẺ = LỪA ĐẢO',s=52,y=800)],mood='angry'),
'phew':dict(bg='sun:#ffb27a:#ffe6b0',props=[('hook',1250,540,1.0,{})],mood='smile'),
'sum1':dict(lay='st',props=[('list',540,150,1.2,{'items':[('Mỹ + 2 bang kiện Roblox','#e8263c'),('Cáo buộc gây hiểu lầm về an toàn','#ff9a2e'),('Roblox: không đồng ý','#8a6ad8')],'gap':.8})],head=('TÓM LẠI',Y,50,540,70),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('court',1250,520,1.1),pl('TÒA CHƯA PHÁN QUYẾT',s=64,y=860)],mood='n'),
'tea':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('clock',1300,470,1.2,{'sp':1.5})],head=('CHỜ TIN TIẾP',Y,80,1300,820),mood='smile'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1250,260,1,{'txt':'TẬP TỚI: CHIÊU LỪA ROBUX','size':70,'w':1100}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
'ctas':dict(bg='sun:#2a7ad8:#3f92f0',props=[('bell',1780,330,0.9),('big',1150,260,1,{'txt':'XEM ĐỦ 3 HỘP BÍ ẨN','size':70,'w':1000}),('pill',1150,540,1,{'txt':'Ở VIDEO DÀI TRÊN KÊNH','c':'#1fae5a','size':56,'dl':.4}),('pill',1150,800,1,{'txt':'ĐĂNG KÝ KÊNH','c':'#e8263c','size':84,'dl':.8})],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
