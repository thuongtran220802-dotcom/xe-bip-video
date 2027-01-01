import gen
from gen import *
import script
import sc_ai
HEAD='TIN NÓNG ROBLOX'
_P=gen.P
def P2(g,k,x,y,s,t,**a):
    z=pp(t,a.get('dl',0))
    if k=='winless' and z:
        g.push(x,y,0,s*z);g.box(-200,-140,400,300,18,'#3a3f6a',8);g.box(-170,-110,340,240,10,'#1a1d3a',6)
        for i in range(5):g.ln([(-140,-70+i*40),(-140+(60+(i*53)%160)*(.6+.4*abs(sin(t*2+i))),-70+i*40)],'#7ad0ff',10,3)
        g.pop()
    else:_P(g,k,x,y,s,t,**a)
gen.P=P2
S1='DevForum Roblox, Weekly Recap 14-18/12/2026 (chính thức)'
SRC={'src':S1,'headless':S1,'light':S1,'mem':S1,'what':S1,'bg':S1,'early':S1,'signup':S1,'cloud':S1,'gid':S1+', TechOrCoffee 19/12','link':'Gaming.net, PocketGamer.biz 21/12/2026','tip2':'Roblox Support (trang chính thức)','tip3':'Roblox, trang Parental Controls (chính thức)','limits':'TechOrCoffee (chỉ một trang)','groups':'TechOrCoffee (chỉ một trang)','caveat':S1}
SHAKE={'hook':.1}
SOFT=()
COVER=('AI TỰ','LÀM GAME?','STUDIO KHÔNG CỬA SỔ')
WHO={tag:who for who,_,tag,_ in script.EP['mcp']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
def bg(t,c=Y,s=130,x=1350,y=300,w=900,dl=0):return ('big',x,y,1,{'txt':t,'size':s,'w':w,'c':c,'dl':dl})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('winless',1150,560,1.0),bg('350+',s=150,x=1620,y=300,w=560),pl('ĐIỂM KẾT NỐI MỚI',s=46,x=1500,y=860,dl=.5)],mood='shock'),
'boss':dict(bg='room',props=[('winless',1300,540,1.0),pl('KHÔNG CỬA SỔ',R,s=50,x=1300,y=830)],mood='shock'),
'src':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'DIỄN ĐÀN NHÀ PHÁT TRIỂN','sub':'tin chính thức 18/12','stamp':'CHÍNH THỨC','sc':G_,'sd':1.0})],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'm1':dict(myst=(1,'STUDIO KHÔNG CỬA SỔ?',('#d83a5a','#ee5272')),mood='n'),
'studio':dict(bg='world',props=[('winless',1300,520,1.1),pl('PHẦN MỀM LÀM GAME',B_,s=48,x=1350,y=260)],mood='n'),
'mcp':dict(bg='sun:#7a3ae0:#9a5af0',props=[bg('MCP',s=200,y=330),('chip',1150,700,.7),('cube',1650,700,.8,{'c':'#ff7a90'})],mood='n'),
'agentdef':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('steps',1000,780,.9,{'n':4,'du':2.4}),pl('TỰ NHẬN VIỆC, TỰ LÀM',G_,s=44,x=1500,y=260,dl=.6)],mood='n'),
'headless':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('winless',1150,560,1.0),('cross',1650,420,.9),pl('KHÔNG MỞ GIAO DIỆN',R,s=44,x=1500,y=850)],mood='n'),
'robot':dict(bg='ground:#ffd9a0:#ffb877',props=[('chip',1250,540,1.1),('popcorn',1700,720,1.0),pl('ROBOT LÀM, TÈO UỐNG TRÀ',B_,s=40,x=1450,y=260)],mood='sly'),
'light':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'ÍT BỘ NHỚ','rt':'ÍT SỨC MÁY','tilt':.2})],mood='n'),
'team':dict(bg='world',props=[('crowd',1050,880,.7,{'n':5,'gap':150}),pl('NHIỀU TÁC NHÂN CÙNG LÚC',G_,s=44,x=1400,y=300)],mood='n'),
'mem':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1350,420,1,{'a':0,'b':18,'u':'%','size':220,'du':1.4}),pl('ÍT BỘ NHỚ HƠN, LÚC KHỞI ĐỘNG',B_,s=36,x=1350,y=680,dl=1.2)],mood='n'),
'ram':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':1.5}),pl('MÁY NHÀ TÈO Ì ẠCH',R,s=48,x=1300,y=800)],mood='shock'),
'what':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,250,1.0,{'items':[('Sửa lúc chơi thử',G_),('Mở và lưu địa điểm game',G_),('Xây thử công cụ bổ trợ',G_)],'gap':.7})],mood='n'),
'bg':dict(bg='dusk',props=[('clock',1150,500,1.0,{'sp':4}),pl('CHƠI THỬ CHẠY Ở NỀN',B_,s=46,x=1550,y=300),pl('KHUNG HÌNH ĐẦY ĐỦ',G_,s=40,x=1550,y=460,dl=.6)],mood='n'),
'early':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('warn',1250,440,1.0),pl('BẢN XEM TRƯỚC RẤT SỚM',R,s=46,x=1400,y=820)],mood='shock'),
'signup':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'ĐĂNG KÝ TRUY CẬP SỚM','sub':'thêm người mỗi ngày','stamp':'CHỜ DUYỆT','sc':'#e08a10','sd':1.2})],mood='n'),
'queue2':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('crowd',1050,880,.7,{'n':5,'gap':150}),pl('XẾP HÀNG MUA BÁNH MÌ',B_,s=44,x=1400,y=280)],mood='sly'),
'm2':dict(myst=(2,'350 ĐIỂM KẾT NỐI?',('#2a7ad8','#3f92f0')),mood='n'),
'cloud':dict(bg='sun:#2a2f8a:#3a42ae',props=[bg('350+',s=200,y=330),pl('OPEN CLOUD, HƠN 20 NHÓM',B_,s=44,x=1350,y=660,dl=.6)],mood='n'),
'plug':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('chip',1150,520,.9),('cube',1650,520,.9,{'c':'#4fb0ff'}),pl('CẮM VÀO ĐỂ HỎI, RA LỆNH',G_,s=44,x=1400,y=850)],mood='n'),
'teoplug':dict(bg='room',props=[('warn',1300,460,1.0),pl('CẮM ẨU LÀ CHẬP ĐIỆN',R,s=48,x=1300,y=800)],mood='shock'),
'groups':dict(bg='night',props=[('cross',1300,460,1.2),pl('NHÓM CỤ THỂ: CHỈ 1 TRANG NÓI',R,s=38,x=1300,y=780)],mood='n'),
'gid':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('cal',1250,480,1.2,{'m':'THÁNG 1','dd':'14'}),pl('MÃ GAME MỚI KHÔNG LẦN LƯỢT',B_,s=36,x=1500,y=850)],mood='n'),
'house':dict(bg='world',props=[('door',1300,860,.9,{'name':'SỐ NHÀ?','c':'#e08a10'}),pl('KHÔNG AI HIỂU NỔI',R,s=46,x=1300,y=280)],mood='sly'),
'noreason':dict(bg='dusk',props=[('mag',1300,520,1.0),pl('LÝ DO CHƯA NÊU',R,s=46,x=1350,y=260)],mood='n'),
'm3':dict(myst=(3,'BỐ MẸ CẦN BIẾT GÌ?',('#e08a10','#f5a42a')),mood='n'),
'link':dict(bg='sun:#7a3ae0:#9a5af0',props=[('chip',1150,560,.9),('cube',1650,560,.9,{'c':'#ff7a90'}),pl('MUA 2 HÃNG AI, 18/12',B_,s=46,x=1400,y=250)],mood='n'),
'trend':dict(bg='grad:#2f8a5a:#3aa36c',props=[('steps',1000,780,.9,{'n':4,'du':2.4}),pl('AI VÀO SÂU KHÂU LÀM GAME',G_,s=40,x=1500,y=260,dl=.8)],mood='n'),
'tip1':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'DÀNH CHO NGƯỜI LÀM GAME','sub':'phải đăng ký','stamp':'ĐĂNG KÝ','sc':B_,'sd':1.0})],head=('MỘT',Y,50,1350,150),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('phone',1100,520,.8,{'msgs':[('ĐĂNG KÝ SỚM!',R),('ĐƯA MẬT KHẨU',R)]}),('cross',1650,520,1.0)],head=('HAI',Y,50,1300,150),mood='n'),
'tip3':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('lock',1100,520,1.0,{'closed':1}),('list',1520,300,.8,{'items':[('Mã PIN phụ huynh',G_),('Hẹn giờ chơi',G_)],'gap':.7})],head=('BA',Y,50,1350,150),mood='n'),
'tip4':dict(bg='world',props=[('kid',1300,860,1.2,{'c':'#4fc3ff'}),('stars',1500,500,.9,{'n':8}),pl('CHƠI CÙNG CON 1 VÁN',G_,s=44,x=1400,y=260)],head=('BỐN',Y,50,1350,150),mood='n'),
'cute':dict(bg='ground:#ffd9a0:#ffb877',props=[('crowd',1100,880,.7,{'n':4,'gap':160}),pl('TÈO CHẾT VÁN ĐẦU',R,s=48,x=1350,y=280)],mood='shock'),
'unknown':dict(bg='dusk',props=[('zzz',1300,430,1.3),pl('BAO GIỜ MỞ CHO MỌI NGƯỜI?',R,s=40,x=1300,y=780)],mood='n'),
'caveat':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'BẢN TIN CHÍNH THỨC','sub':'hai trang công nghệ nhắc lại','stamp':'NGUỒN','sc':G_,'sd':1.2})],mood='n'),
'limits':dict(bg='night',props=[('warn',1300,440,.9),pl('GIỚI HẠN: CHỈ 1 TRANG NÓI',R,s=40,x=1300,y=780)],mood='n'),
'undo':dict(bg='ground:#ffd9a0:#ffb877',props=[('cross',1300,480,1.3),pl('KHÔNG CÓ NÚT HOÀN TÁC?',R,s=44,x=1300,y=800)],mood='shock'),
'sum1':dict(lay='st',props=[L(('18/12: Studio không cửa sổ',B_),('AI điều khiển qua MCP',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('350+ điểm kết nối mới',B_),('Bản xem trước rất sớm',G_),gap=.9)],head=('CÒN',Y,56,540,90),mood='n'),
'verdict':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'CHƯA HOẢNG','rt':'PIN + GIỜ CHƠI','tilt':.25})],mood='n'),
'fish':dict(bg='world',props=[('hook',1300,520,1.0),pl('AI LÀM BÁO CÁO, TÈO ĐI CÂU',s=40,x=1350,y=850)],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG MỚI NHẤT','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
