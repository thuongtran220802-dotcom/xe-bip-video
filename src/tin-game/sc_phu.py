from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
RB='Roblox, trang kiểm soát của phụ huynh';IT='iTWire, 7/12/2026'
SRC={'roll':IT,'two':RB,'ondev':RB,'nodev':IT,'hand':RB,'onboard':RB,'pin':RB,'linked':IT+' (dẫn Roblox)','content':RB+' / '+IT,'voice':IT,'spend':RB,'time':RB,'friends':RB,'robux':RB,'report':IT,'kinds':'Roblox, 16/6/2026','chatage':'Roblox, 16/6/2026','tip4':'Nghị định 147/2024/NĐ-CP','unk':'Chưa có thông báo chính thức đọc được'}
SHAKE={'hook':.1}
SOFT=()
COVER=('BỐ MẸ','QUẢN','ROBLOX!')
WHO={tag:who for who,_,tag,_ in script.EP['phu']}
Y='#ffd83a'
def pl(t,c='#e8263c',s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('phone',1300,580,1.0,{'msgs':ph(('TRÊN MÁY CỦA CON','#4a78d8'),('KHÔNG CẦN TK RIÊNG',G_))})],head=('BỐ MẸ QUẢN ROBLOX',Y,64,1300,130),mood='smile'),
'email':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('lock',1300,520,1.0,{'closed':1}),pl('QUÊN MẬT KHẨU',s=50,x=1300,y=800)],mood='shock'),
'secret':dict(bg='night',props=[('lock',1300,520,1.2,{'closed':0}),pl('MÃ PIN',c=R,s=70,x=1300,y=820)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'roll':dict(lay='st',props=[('cal',300,350,1.1,{'m':'THÁNG 12','dd':'7'}),pl('ĐANG TRIỂN KHAI DẦN',c=B_,s=34,x=780,y=350)],head=('BÀI BÁO NGÀY 7/12',Y,44,540,90),mood='n'),
'm1':dict(myst=(1,'HOẠT ĐỘNG THẾ NÀO?',('#d83a5a','#ee5272')),mood='n'),
'two':dict(lay='st',props=[L(('Tài khoản phụ huynh riêng',G_),('Quản lý từ xa',G_),gap=.9)],head=('CÁCH 1',Y,56,540,90),mood='n'),
'ondev':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Trên máy của con','#4a78d8'),('Không cần tài khoản',G_))}),('check',760,400,.8)],head=('CÁCH 2',Y,56,540,80),mood='n'),
'nodev':dict(bg='world',props=[('phone',1300,560,.9,{'msgs':ph(('1 thiết bị','#4a78d8'))}),pl('KHÔNG CẦN MÁY THỨ 2',c=G_,s=44,x=1450,y=170)],mood='smile'),
'phone1':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1150,860,.7,{'n':3,'gap':170}),pl('1 ĐIỆN THOẠI, 3 NGƯỜI',s=44,x=1450,y=300)],mood='shock'),
'login':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1250,560,.8,{'msgs':ph(('Email 1',R),('Email 2','#ff9a2e'))}),('phone',1650,560,.8,{'rot':.05,'msgs':ph(('Đăng nhập','#4a78d8'))})],mood='n'),
'hand':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1150,560,.8,{'msgs':ph(('Bị giới hạn',R))}),('kid',1700,860,1.2,{'c':'#4fc3ff'}),pl('ĐƯA MÁY CHO BỐ MẸ',c=B_,s=40,x=1480,y=170)],mood='n'),
'onboard':dict(lay='st',props=[L(('Làm 1 lần',G_),('Cho phép',G_),('Hoặc từ chối',R))],head=('THIẾT LẬP',Y,56,540,90),mood='n'),
'pin':dict(lay='st',props=[('lock',300,400,.5,{'closed':0}),pl('MÃ PIN',c=B_,s=60,x=760,y=380)],head=('TẠO MÃ PIN',Y,52,540,90),mood='n'),
'fridge':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1300,520,1.0,{'closed':1}),pl('ĐỪNG DÁN TỦ LẠNH',s=44,x=1300,y=830)],mood='sly'),
'weak':dict(bg='dusk',props=[('cal',1250,480,1.2,{'m':'NGÀY SINH','dd':'?'}),('cross',1650,480,1.0)],mood='shock'),
'linked':dict(lay='st',props=[('doc',540,330,.85,{'h':'ĐÃ LIÊN KẾT?','sub':'cách này không bật được','stamp':'LƯU Ý','sc':R})],mood='n'),
'm2':dict(myst=(2,'CHỈNH ĐƯỢC GÌ?',('#2a7ad8','#3f92f0')),mood='n'),
'content':dict(lay='st',props=[L(('Mức độ nội dung',G_),('Trò chuyện trong game',G_),gap=.9)],head=('CHỈNH 1',Y,56,540,90),mood='n'),
'voice':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,330,1.0,{'items':[('Giọng nói với bạn bè',G_),('Máy chủ riêng',G_)],'gap':.8})],mood='n'),
'spend':dict(lay='st',props=[('pile',300,520,.8,{'n':8}),('cal',760,350,.9,{'m':'CUỐI THÁNG','dd':'0'})],head=('CHI TIÊU MỖI THÁNG',Y,46,540,90),mood='n'),
'wallet':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('coinrain',1300,560,1.0),pl('CUỐI THÁNG VỀ 0',s=50,x=1500,y=820)],mood='shock'),
'time':dict(lay='st',props=[('clock',300,360,.9,{'sp':4}),pl('KIDS + SELECT 9-12',c=B_,s=34,x=770,y=350)],head=('HẸN GIỜ CHƠI',Y,52,540,90),mood='n'),
'friends':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('crowd',1150,860,.6,{'n':3,'gap':130}),('clock',1750,520,.8,{'sp':4}),pl('DUYỆT TRONG 24 GIỜ',s=44,x=1450,y=170)],mood='n'),
'robux':dict(lay='st',props=[L(('Tối đa 500 Robux/ngày','#ff9a2e'),('Tối đa 1.000 Robux/tháng','#ff9a2e'),gap=.9)],head=('GỬI, NHẬN ROBUX',Y,50,540,90),mood='n'),
'allow':dict(bg='ground:#ffd9a0:#ffb877',props=[('pile',1300,860,1,{'n':6}),pl('ĐÒI RỒI CHIA HAI',s=50,x=1400,y=300)],mood='sly'),
'report':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Báo cáo','#4a78d8'),('Ít bước hơn',G_))}),('shield',760,400,.6,{'c':G_})],head=('DƯỚI 9 TUỔI',Y,52,540,80),mood='n'),
'kinds':dict(lay='st',props=[L(('Roblox Kids · 5-8 tuổi',G_),('Roblox Select · 9-15 tuổi',G_),gap=.9)],head=('RA MẮT 16/6/2026',Y,46,540,90),mood='n'),
'chatage':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,330,1.0,{'items':[('5-8 tuổi: chat tắt sẵn',R),('9-15 tuổi: mở dần',G_)],'gap':.8})],mood='n'),
'm3':dict(myst=(3,'5 CÀI ĐẶT NÊN BẬT',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(lay='st',props=[L(('Kids: 5-8 tuổi',G_),('Select: 9-15 tuổi',G_),gap=.9)],head=('MẸO 1: LOẠI TÀI KHOẢN',Y,40,540,90),mood='n'),
'tip2':dict(bg='grad:#2f8a5a:#3aa36c',props=[('lock',1300,500,1.2,{'closed':1}),pl('PIN RIÊNG, KHÔNG NGÀY SINH',c=G_,s=40,x=1300,y=830)],head=('MẸO 2',Y,60,1300,150),mood='n'),
'tip3':dict(lay='st',props=[('pile',300,520,.8,{'n':8}),pl('HẠN MỨC / THÁNG',s=40,x=770,y=350)],head=('MẸO 3',Y,56,540,90),mood='n'),
'tip4':dict(lay='st',props=[('clock',300,360,.9,{'sp':4}),('num',770,380,1,{'a':0,'b':180,'u':' PHÚT','size':80,'du':1.3})],head=('MẸO 4: HẸN GIỜ',Y,50,540,90),mood='n'),
'tip5':dict(lay='st',props=[('crowd',230,520,.6,{'n':2,'gap':150}),('check',760,380,.8)],head=('MẸO 5: DUYỆT CÙNG CON',Y,44,540,90),mood='n'),
'sit':dict(bg='ground:#ffd9a0:#ffb877',props=[('kid',1250,860,1.8,{'c':'#4fc3ff'}),pl('DUYỆT LẦN THỨ 4',s=56,x=1450,y=300)],mood='smile'),
'why2':dict(bg='ground:#ffd9a0:#ffb877',props=[('coinrain',1300,560,1.0),('kid',1700,860,1.2,{'c':'#4fc3ff'})],head=('TIỀN · AN TOÀN · 1 ỨNG DỤNG',Y,44,1300,200),mood='n'),
'limit':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('HỎI CON CHƠI GÌ',s=50,x=1300,y=820)],mood='n'),
'scene':dict(lay='st',props=[('phone',300,400,.7,{'msgs':ph(('Con xin mở trò','#4a78d8'),('Bố mẹ duyệt',G_))}),('check',760,400,.7)],head=('NGAY TẠI CHỖ',Y,52,540,80),mood='n'),
'unk':dict(lay='st',props=[('zzz',350,330,1.3),pl('CHƯA RÕ NGÀY CHÍNH THỨC',c=R,s=32,x=540,y=520)],head=('CHƯA NÓI RÕ',Y,52,540,90),mood='n'),
'fresh':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'12/2026','dd':'!'}),('clock',1650,520,.8,{'sp':4})],mood='n'),
'sum1':dict(lay='st',props=[L(('Quản lý ngay trên máy của con',G_),('Không cần tài khoản riêng',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(bg='sun:#2a2f8a:#3a42ae',props=[('list',1350,330,1.0,{'items':[('Làm 1 lần',G_),('Tạo mã PIN',G_),('Duyệt từng yêu cầu',G_)],'gap':.7})],mood='n'),
'sum3':dict(lay='st',props=[L(('Nội dung · trò chuyện',G_),('Chi tiêu · giờ chơi',G_),('Bạn bè tin cậy',G_))],head=('CHỈNH ĐƯỢC',Y,56,540,90),mood='n'),
'fish':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('hook',1250,540,1.0)],head=('DUYỆT XONG, ĐI CÂU',Y,60,1300,820),mood='smile'),
'src':dict(lay='st',props=[('doc',540,330,.85,{'h':'NGUỒN','sub':'Roblox, iTWire 7/12/2026','stamp':'ĐÃ KIỂM','sc':G_})],mood='n'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',c=B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG MỚI NHẤT','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)

def cover(g):
    sun(g,.4,'#ffb000','#ffcf2e',1350,560)
    pad(g,1640,780,1.2,.6,'shock',(-.6,-.5),1,rot=.12,la=(-190,-120),ra=(190,-120),legs=False)
    teo(g,1180,1240,2.35,.95,1,mood='shock',lk=(-.4,-.4),lh=(-150,-150),rh=(120,-160),bl=0)
    g.box(60,28,600,92,30,'#d8203c',6,soft=False);g.ell(108,74,16,16,'#fff',0,soft=False);g.tx('TIN NÓNG ROBLOX',142,94,56,'#fff',al='l')
    g.tx('BỐ MẸ',60,385,205,'#ffffff',F1,24,'#1b1033','l',820);g.tx('QUẢN',60,650,235,'#e8203c',F1,24,'#ffffff','l',900);g.box(60,790,800,160,30,'#1b1033',0,soft=False);g.tx('ROBLOX!',460,905,104,'#ffd83a',F1,maxw=740)
