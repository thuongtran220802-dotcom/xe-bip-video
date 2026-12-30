import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
_P=gen.P
def P2(g,k,x,y,s,t,**a):
    z=pp(t,a.get('dl',0))
    if k=='spatula' and z:
        r=sin(t*5)*.55 if a.get('sw',1) else -.3
        g.push(x,y,r-.3,s*z);g.ln([(0,-40),(0,230)],'#7a4a2a',24,5);g.box(-70,-230,140,200,30,'#c9ccd8',7)
        for i in range(3):g.box(-40+i*30,-205,16,120,6,'#8a93a8',0)
        g.pop()
    elif k=='lane':
        q=ease((t-.3)/a.get('du',2.2)) if a.get('mv',0) else 0
        g.box(x-430*s,y-45*s,860*s,90*s,34,'#6a7088',7);g.ln([(x-380*s,y),(x+380*s,y)],'#ffe28a',6)
        for sx,c in((-1,'#4fb0ff'),(1,'#ff5a6a')):
            nx=x+sx*(380-q*340)*s;g.push(nx,y-80*s+sin(t*3+sx)*6,0,s);g.poly([(0,-70),(55,0),(0,70),(-55,0)],c,7);g.pop()
        for i in range(4):jelly(g,x-300*s+i*200*s,y-30*s,.4*s,JC[i],t,'smile',seed=i,arm=1)
    elif k=='house' and z:
        hx=x+sin(t*1.5)*300*s;g.push(hx,y,sin(t*6)*.05,s*z);g.box(-110,-60,220,160,10,'#ffd9a0',7);g.poly([(-140,-60),(0,-170),(140,-60)],'#e8453c',7);g.box(-30,10,60,90,8,'#7a4a2a',5);g.pop()
    else:_P(g,k,x,y,s,t,**a)
gen.P=P2
SRC_R='Roblox Newsroom, 7/12/2026';RG='Trang tin của Riot Games, 7/12/2026';IG='Insider Gaming, 8/12/2026';DE='Dot Esports, 8/12/2026'
SRC={'announce':SRC_R+' / '+RG,'official':SRC_R,'partner':SRC_R+' / '+DE,'launch':SRC_R+' / '+IG,'g1':RG,'lane':IG+' / '+DE,'nexus':IG+' / '+DE,'chaos':RG+' (lời hãng)','g2':RG,'spat':RG+' / '+IG,'shop':IG+' / '+DE,'basic':RG+' (lời hãng)','lighter':RG,'minutes':DE,'where':DE+' (Dot Esports)','crowd':'GamesBeat (báo cáo quý 3), Dot Esports','notyet':RG+' (nguyên văn tiếng Anh)','tip3':'Roblox Support (trang chính thức)'}
SHAKE={'hook':.1,'spat':.3}
SOFT=()
COVER=('ĐẬP BẰNG','CÁI SẠN!','LIÊN MINH LÊN ROBLOX')
WHO={tag:who for who,_,tag,_ in script.EP['riot']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('spatula',1350,520,1.5),('stars',1350,420,1.0,{'n':8}),pl('SẠN LÀM VŨ KHÍ?',s=60,x=1350,y=860)],mood='shock'),
'sansan':dict(bg='ground:#ffd9a0:#ffb877',props=[('spatula',1300,520,1.1,{'sw':0}),pl('SẠN CHỈ XÀO RAU',s=56,x=1300,y=830)],mood='sly'),
'tease':dict(bg='night',props=[('zzz',1250,450,1.8),pl('HÃNG CHƯA HỨA GÌ?',c=B_,s=60,x=1400,y=820)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'when':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'THÁNG 12','dd':'7'}),('clock',1680,520,.8,{'sp':-3})],head=('KHÔNG PHẢI TIN SÁNG NAY',Y,46,1450,170,900),mood='n'),
'announce':dict(bg='sun:#2a7ad8:#3f92f0',props=[('cal',1250,480,1.3,{'m':'THÁNG 12','dd':'7'}),('bell',1680,330,1.0),pl('CÔNG BỐ 2 GAME',c=R,s=50,x=1450,y=830)],mood='n'),
'official':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'TRANG CHÍNH THỨC','sub':'Roblox · hãng game','stamp':'ĐÃ KIỂM','sc':G_})],mood='n'),
'partner':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,300,1.0,{'items':[('Chơi miễn phí',G_),('Điện thoại',G_),('Máy tính',G_),('Máy console',G_)],'gap':.6})],mood='n'),
'launch':dict(bg='ground:#ffd9a0:#ffb877',props=[('cal',1250,480,1.3,{'m':'THỨ TƯ','dd':'9'}),pl('RA MẮT THÁNG 12',c=B_,s=50,x=1450,y=830)],mood='smile'),
'm1':dict(myst=(1,'HAI GAME ĐÓ LÀ GÌ?',('#d83a5a','#ee5272')),mood='n'),
'g1':dict(bg='sun:#7a3ae0:#9a5af0',props=[('lane',1300,620,1.0),('big',1300,260,1,{'txt':'WRECK THE NEXUS','size':92,'w':1000})],mood='n'),
'lane':dict(bg='sun:#2a7ad8:#3f92f0',props=[('lane',1300,700,1.0),('num',1300,360,1,{'a':0,'b':12,'u':' TƯỚNG','size':130,'du':1.2})],mood='n'),
'nexus':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('lane',1300,560,1.0,{'mv':1,'du':3.0}),pl('NHÀ CHÍNH TRÔI RA GIỮA',c=R,s=44,x=1300,y=250)],mood='n'),
'house':dict(bg='world',props=[('house',1300,700,1.0)],head=('NHÀ TRÔI RA ĐƯỜNG',Y,52,1300,200),mood='shock'),
'chaos':dict(bg='sun:#e08a10:#f5a42a',props=[('stars',1300,500,1.4,{'n':14}),('warn',1300,500,1.0),pl('HỖN LOẠN HƠN, BỚT NGẪU NHIÊN',c=R,s=36,x=1300,y=830)],mood='n'),
'g2':dict(bg='sun:#7a3ae0:#9a5af0',props=[('spatula',1300,560,1.2),('big',1300,230,1,{'txt':'SPATULA SMACKDOWN','size':80,'w':1000})],mood='n'),
'spat':dict(bg='world',props=[('spatula',1100,560,1.3),('crowd',1400,860,.8,{'n':3,'gap':140,'mood':'shock'}),('stars',1450,600,.6,{'n':6})],mood='n'),
'hide1':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1300,520,1.2,{'closed':1}),pl('GIẤU SẠN TRONG BẾP',s=48,x=1300,y=830)],mood='shock'),
'shop':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,300,1.0,{'items':[('Không có trang bị',R),('Xếp tướng đơn giản',G_),('Cửa hàng: vòng quay tướng',B_)],'gap':.7})],mood='n'),
'basic':dict(bg='sun:#2a7ad8:#3f92f0',props=[('big',1300,330,1,{'txt':'CƠ BẢN + ĐẬP SẠN','size':76,'w':1000}),('spatula',1450,720,.7)],mood='n'),
'm2':dict(myst=(2,'VÌ SAO HÃNG LỚN ĐẾN ROBLOX?',('#2a7ad8','#3f92f0')),mood='n'),
'lighter':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'GỐC','rt':'BẢN NHẸ','tilt':.25})],mood='n'),
'minutes':dict(bg='sun:#d83a5a:#ee5272',props=[('clock',1300,470,1.3,{'sp':8}),pl('VÀI PHÚT LÀ CHƠI',c=B_,s=54,x=1300,y=800)],mood='n'),
'learn':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('flags',1050,500,.9,{'f':[('LUẬT','#e8263c'),('BÓNG','#3a6ad8')]}),pl('HỌC LUẬT ĐÁ BÓNG',s=50,x=1400,y=830)],mood='shock'),
'where':dict(bg='world',props=[('crowd',1100,860,.7,{'n':4,'gap':160}),pl('ĐẾN NƠI NGƯỜI CHƠI CÓ MẶT',s=40,x=1450,y=250)],mood='n'),
'seek':dict(bg='world',props=[('mag',1250,480,1.0),('crowd',1500,860,.6,{'n':3,'gap':120}),pl('AI TÌM AI?',s=60,x=1300,y=250)],mood='shock'),
'crowd':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1350,420,1,{'a':0,'b':138,'u':' TRIỆU','size':170,'du':1.6}),('crowd',1000,860,.5,{'n':8,'gap':110}),pl('MỖI NGÀY · QUÝ 3',c=B_,s=46,x=1350,y=620,dl=1.4)],mood='n'),
'shop2':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('coinrain',1300,560,1.0),('bag',1700,760,.9),pl('MỞ QUÁN Ở ĐÓ',s=54,x=1350,y=830)],mood='shock'),
'stage':dict(bg='night',props=[('stars',1300,450,1.4,{'n':12}),('big',1300,300,1,{'txt':'SÂN KHẤU QUÁ RỘNG','size':64,'w':900})],mood='n'),
'nephew':dict(bg='room',props=[('kid',1550,860,1.5,{'c':'#4fc3ff'}),pl('CHÁU THẮNG TÔI',s=50,x=1300,y=860)],mood='shock'),
'newgen':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('steps',1000,820,1,{'n':4,'du':2.5}),pl('THẾ HỆ CHƠI TRẺ HƠN',c=B_,s=40,x=1400,y=200)],mood='n'),
'm3':dict(myst=(3,'BỐ MẸ CẦN BIẾT GÌ?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,300,1.0,{'items':[('Mã PIN phụ huynh',G_),('Giờ chơi',G_),('Hạn mức chi tiêu',G_)],'gap':.6})],head=('MẸO 1',Y,50,1350,200),mood='n'),
'buy':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('coinrain',1300,560,1.0),('warn',1700,700,.7),pl('CÓ MỤC MUA ĐỒ KHÔNG?',s=44,x=1300,y=830)],mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('clock',1300,500,1.2,{'sp':4}),('kid',1700,860,1.0,{'c':'#4fc3ff'}),pl('CÙNG CON ĐẶT GIỜ',c=G_,s=48,x=1300,y=830)],head=('MẸO 2',Y,50,1300,160),mood='n'),
'tip3':dict(bg='ground:#ffd9a0:#ffb877',props=[('warn',1150,480,1.1),('hook',1650,540,.7),pl('TẶNG ROBUX = MỒI CÂU',c=R,s=44,x=1400,y=830)],head=('MẸO 3',Y,50,1400,150),mood='n'),
'tip4':dict(bg='room',props=[('kid',1650,860,1.3,{'c':'#4fc3ff'}),pl('CHƠI CÙNG CON 1 VÁN',c=G_,s=48,x=1300,y=300)],head=('MẸO 4',Y,50,1300,170),mood='n'),
'try':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('scale',1300,520,.85,{'lt':'CON','rt':'TÔI','tilt':-.3})],mood='shock'),
'promise':dict(bg='night',props=[('zzz',1300,450,1.6)],head=('ĐIỀU HÃNG CHƯA HỨA',Y,56,1300,230,900),mood='sly'),
'notyet':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'CHƯA CÓ QUYẾT ĐỊNH DÀI HẠN','sub':'về tương lai hai game','stamp':'TRANG CHÍNH THỨC','sc':B_})],mood='n'),
'unknown':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':2}),('zzz',1700,360,.9),pl('Ở LẠI BAO LÂU?',c=B_,s=54,x=1300,y=800)],mood='n'),
'tea':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,.9,{'name':'TRÀ SỮA MỚI MỞ','c':'#e08a10'})],mood='sly'),
'nodata':dict(bg='dusk',props=[('cross',1300,480,1.4),pl('CHƯA THẤY SỐ NGƯỜI CHƠI RIÊNG',c=R,s=36,x=1300,y=780)],mood='n'),
'sum1':dict(lay='st',props=[L(('Hãng Liên Minh lên Roblox',G_),('2 game nhẹ, miễn phí',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Chưa rõ ở lại bao lâu',B_),('Xem cài đặt, chơi cùng con',G_),gap=.9)],head=('BỐ MẸ',Y,56,540,90),mood='n'),
'hide2':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('spatula',1300,520,1.1,{'sw':0}),('cross',1650,760,.8),pl('GIẤU SẠN TRƯỚC KHI BÀ XÃ XEM',c=R,s=34,x=1300,y=830)],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',c=B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG ROBLOX MỚI NHẤT','size':46,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)

def cover(g):
    sun(g,.4,'#ffb000','#ffcf2e',1350,560)
    P2(g,'spatula',1560,600,1.9,1.0,sw=0)
    teo(g,1180,1240,2.35,.95,1,mood='shock',lk=(-.4,-.4),lh=(-150,-150),rh=(120,-160),bl=0)
    g.box(60,28,600,92,30,'#d8203c',6,soft=False);g.ell(108,74,16,16,'#fff',0,soft=False);g.tx('TIN NÓNG ROBLOX',142,94,56,'#fff',al='l')
    g.tx('ĐẬP BẰNG',60,385,205,'#ffffff',F1,24,'#1b1033','l',820);g.tx('CÁI SẠN!',60,650,235,'#e8203c',F1,24,'#ffffff','l',900);g.box(60,790,800,160,30,'#1b1033',0,soft=False);g.tx('LIÊN MINH LÊN ROBLOX',460,905,84,'#ffd83a',F1,maxw=740)
