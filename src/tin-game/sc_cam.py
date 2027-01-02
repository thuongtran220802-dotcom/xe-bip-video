import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
S1='DevForum Roblox 9/11/2026 (chính thức)'
SRC={k:S1 for k in ['src','name','what','date','draft','who','share','api','multi','import','noex','own','risk','limits','scoped','scoped2','appeal','chain','unknown','link','why','lose','important','recap','calm']}
SRC.update({'src2':S1+'; Endgame Tools (hâm mộ, nhắc lại)','tip2':'Roblox Support (trang chính thức)','tip3':'Roblox, trang Parental Controls (chính thức)'})
SHAKE={'hook':.1,'wrong':.2}
SOFT=()
COVER=('BỊ CẤM','CẢ LOẠT?','DANH SÁCH CẤM XUYÊN GAME')
WHO={tag:who for who,_,tag,_ in script.EP['cam']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def bg(t,c=Y,s=130,x=1350,y=300,w=900,dl=0):return ('big',x,y,1,{'txt':t,'size':s,'w':w,'c':c,'dl':dl})
def doc(h,sub,st,sc,sd=1.0):return ('doc',1300,500,1.0,{'h':h,'sub':sub,'stamp':st,'sc':sc,'sd':sd})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('lock',1200,560,1.5,{'closed':1}),('cross',1650,430,1.2),pl('CẤM XUYÊN GAME',R,s=50,x=1450,y=860,dl=.4)],mood='shock'),
'boss':dict(bg='room',props=[('bubbles',0,0,1,{'b':[('Cấm hết!',1350,320,520)]}),('cross',1700,640,1.0)],mood='shock'),
'src':dict(bg='grad:#2f8a5a:#3aa36c',props=[doc('DIỄN ĐÀN NHÀ PHÁT TRIỂN','tin chính thức 9/11','CHÍNH THỨC',G_)],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'DANH SÁCH CẤM LÀ GÌ?',('#d83a5a','#ee5272')),mood='n'),
'name':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('shield',1250,470,1.2,{'c':B_}),pl('KIỂM DUYỆT XUYÊN GAME',B_,s=44,x=1350,y=830)],mood='n'),
'what':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,250,1.0,{'items':[('Người chơi bị cấm',R),('Gắn vào 1 hoặc nhiều game',B_),('Chặn vào chơi',G_)],'gap':.7})],mood='n'),
'ledger':dict(bg='room',props=[('doc',1300,500,1.0,{'h':'SỔ ĐEN TẠP HÓA','sub':'ghi một lần','stamp':'CẢ XÓM BIẾT','sc':R,'sd':1.2})],mood='sly'),
'date':dict(bg='sun:#7a3ae0:#9a5af0',props=[('cal',1250,470,1.3,{'m':'THÁNG 1','dd':'29'}),pl('DỰ KIẾN, CHƯA CÓ HIỆU LỰC',R,s=40,x=1400,y=850)],mood='n'),
'draft':dict(bg='dusk',props=[('warn',1300,440,1.0),pl('CHƯA PHẢI THIẾT KẾ CUỐI',R,s=44,x=1300,y=790)],mood='n'),
'ex1':dict(bg='world',props=[('door',1150,860,.8,{'name':'GAME 1','c':'#e08a10'}),('door',1600,860,.8,{'name':'GAME 2','c':'#3a6ad8'}),pl('VÍ DỤ: 3 GAME',B_,s=46,x=1400,y=260)],mood='n'),
'ex2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,250,1.0,{'items':[('1 danh sách',B_),('Chặn ở cả 3 game',G_)],'gap':.8}),('check',1700,700,.9)],mood='n'),
'lock':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1250,520,1.5,{'closed':1}),pl('KHÓA MỘT LẦN, CẢ DÃY TRỌ',B_,s=40,x=1350,y=850)],mood='smile'),
'link':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,250,1.0,{'items':[('Danh sách của bạn',B_),('Được chia sẻ cho bạn',G_),('Danh sách công khai','#e08a10')],'gap':.6})],mood='n'),
'why':dict(bg='dusk',props=[('arrow',1250,480,1.4,{'up':True,'c':'#ff9a2e'}),pl('MỘT LỆNH CẤM LAN RA NHIỀU GAME',R,s=40,x=1350,y=860)],mood='n'),
'lose':dict(bg='night',props=[('door',1150,860,.8,{'name':'GAME 1','c':'#e08a10'}),('door',1600,860,.8,{'name':'GAME 2','c':'#3a6ad8'}),pl('MẤT QUYỀN VÀO NHIỀU TRÒ',R,s=40,x=1400,y=260)],mood='shock'),
'important':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('scale',1300,520,.85,{'lt':'BỊ CẤM OAN','rt':'KHÁNG CÁO','tilt':.2})],mood='n'),
'recap':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'DÀNH CHO NGƯỜI LÀM GAME','sub':'chưa ra mắt','stamp':'29/1/2027','sc':B_,'sd':1.0})],mood='n'),
'calm':dict(bg='world',props=[('check',1300,480,1.5),pl('CHƯA CÓ HIỆU LỰC',G_,s=50,x=1300,y=800)],mood='smile'),
'ball':dict(bg='ground:#ffd9a0:#ffb877',props=[('stars',1400,480,1.0,{'n':8}),pl('CÒN KỊP CHƠI THÊM VÁN',B_,s=46,x=1350,y=800)],mood='smile'),
'm2':dict(myst=(2,'AI DÙNG, DÙNG THẾ NÀO?',('#2a7ad8','#3f92f0')),mood='n'),
'who':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('crowd',1150,880,.7,{'n':4,'gap':160}),pl('NGƯỜI LÀM GAME (CREATOR)',B_,s=40,x=1400,y=280)],mood='n'),
'share':dict(bg='world',props=[('bubbles',0,0,1,{'b':[('Chia sẻ riêng',1050,330,560),('Hoặc công khai',1600,330,560)]})],mood='n'),
'zalo':dict(bg='room',props=[('phone',1250,520,.8,{'msgs':[('Ai cũng xem!',R),('Nhóm xóm',B_)]})],mood='sly'),
'api':dict(bg='dusk',props=[('steps',1000,780,.9,{'n':3,'du':2.0}),pl('LỆNH CẤM + THAM SỐ MỚI',B_,s=42,x=1500,y=260,dl=.6)],mood='n'),
'multi':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,250,1.0,{'items':[('Danh sách A',B_),('Danh sách B',G_),('Danh sách C','#e08a10')],'gap':.6}),pl('CÙNG LÚC',R,s=50,x=1500,y=780,dl=1.5)],mood='n'),
'import':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'NHẬP TỪ NGOÀI','sub':'mã, lý do, ngày cấm','stamp':'OPEN CLOUD','sc':B_,'sd':1.0})],mood='n'),
'noex':dict(bg='night',props=[('cross',1250,450,1.4),pl('KHÔNG NGOẠI LỆ TỪNG GAME',R,s=44,x=1300,y=800)],mood='shock'),
'own':dict(bg='sun:#2a2f8a:#3a42ae',props=[('shield',1250,470,1.2,{'c':G_}),pl('DÙNG DANH SÁCH CỦA MÌNH',G_,s=46,x=1350,y=830)],mood='n'),
'risk':dict(bg='dusk',props=[('warn',1250,440,1.1),pl('DANH SÁCH CÔNG KHAI: RỦI RO',R,s=42,x=1300,y=790)],mood='shock'),
'wrong':dict(bg='room',props=[('bubbles',0,0,1,{'b':[('Cấm nhầm hàng xóm!',1350,320,800)]}),('cross',1700,650,1.0)],mood='sly'),
'limits':dict(bg='night',props=[('mag',1300,500,1.1),pl('GIỚI HẠN: BÀI KHÔNG NÊU',R,s=44,x=1300,y=800)],mood='n'),
'scoped':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('steps',1000,780,.9,{'n':2,'du':2.0}),pl('RA MẮT TRƯỚC MỘT THAY ĐỔI KHÁC',B_,s=36,x=1400,y=260,dl=.6)],mood='n'),
'scoped2':dict(bg='dusk',props=[('zzz',1300,430,1.3),pl('CHỈ NÊU THỨ TỰ, KHÔNG ĐOÁN',R,s=40,x=1300,y=790)],mood='n'),
'm3':dict(myst=(3,'BỐ MẸ CẦN BIẾT GÌ?',('#e08a10','#f5a42a')),mood='n'),
'appeal':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('kid',1300,860,1.3,{'c':'#4fc3ff','dis':1}),('bubbles',0,0,1,{'b':[('Con bị cấm oan!',1300,320,700)]})],mood='n'),
'chain':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('steps',1000,780,.9,{'n':3,'du':2.2}),pl('CHỦ GAME TRƯỚC, RỒI CHỦ DANH SÁCH',B_,s=36,x=1400,y=260,dl=.6)],mood='n'),
'tip1':dict(bg='world',props=[('bubbles',0,0,1,{'b':[('Vì sao bị cấm?',1300,330,640)]}),('kid',1700,880,1.0,{'c':'#4fc3ff'})],head=('MỘT',Y,50,1350,150),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1100,520,.8,{'msgs':[('GỠ CẤM CÓ PHÍ!',R),('ĐƯA MẬT KHẨU',R)]}),('cross',1650,520,1.0)],head=('HAI',Y,50,1300,150),mood='n'),
'tip3':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('lock',1100,520,1.0,{'closed':1}),('list',1520,300,.8,{'items':[('Mã PIN phụ huynh',G_),('Hẹn giờ chơi',G_)],'gap':.7})],head=('BA',Y,50,1350,150),mood='n'),
'tip4':dict(bg='world',props=[('kid',1300,860,1.2,{'c':'#4fc3ff'}),('stars',1500,500,.9,{'n':8}),pl('CHƠI CÙNG CON 1 VÁN',G_,s=44,x=1400,y=260)],head=('BỐN',Y,50,1350,150),mood='n'),
'cute':dict(bg='ground:#ffd9a0:#ffb877',props=[('cross',1300,480,1.3),pl('TÈO BỊ CẤM VÁN ĐẦU',R,s=48,x=1300,y=800)],mood='shock'),
'unknown':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'AI DÙNG?','dd':'?'}),pl('CHƯA RÕ',R,s=56,x=1500,y=850)],mood='n'),
'noguess':dict(bg='night',props=[('mag',1300,500,1.1),pl('KHÔNG ĐOÁN',R,s=54,x=1300,y=800)],mood='n'),
'src2':dict(bg='grad:#2f8a5a:#3aa36c',props=[doc('BẢN TIN CHÍNH THỨC','trang hâm mộ nhắc lại','NGUỒN',G_,1.2)],mood='n'),
'sum1':dict(lay='st',props=[L(('9/11: công bố danh sách cấm',B_),('cấm xuyên game',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Dự kiến ra mắt 29/1/2027',B_),('Chưa phải thiết kế cuối',G_),gap=.9)],head=('CÒN',Y,56,540,90),mood='n'),
'verdict':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'CHƯA HOẢNG','rt':'PIN + GIỜ CHƠI','tilt':.25})],mood='n'),
'fish':dict(bg='room',props=[('doc',1300,500,1.0,{'h':'SỔ ĐEN TẠP HÓA','sub':'xin xóa tên','stamp':'XÓA TÊN','sc':G_,'sd':1.5})],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG MỚI NHẤT','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
