import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
_P=gen.P
def P2(g,k,x,y,s,t,**a):
    z=pp(t,a.get('dl',0))
    if k=='gift' and z:
        c=a.get('c','#ff5a7a');g.push(x,y+abs(sin(t*4))*-24,sin(t*3)*.05,s*z);g.shadow(0,170,170,22);g.box(-110,-70,220,200,20,c,8);g.box(-130,-110,260,56,14,li(c,.25),8);g.box(-22,-110,44,240,4,'#ffffff',0)
        g.poly([(0,-110),(-60,-160),(-20,-170)],'#ffffff',5);g.poly([(0,-110),(60,-160),(20,-170)],'#ffffff',5);g.pop()
    elif k=='portal':
        for i in range(4):g.c.new_path();g.c.save();g.c.translate(x,y);g.c.scale(1,1.4);g.c.arc(0,0,(60+i*30+((t*60)%30))*s,0,2*pi);g.c.restore();g.col(['#7a3ae0','#4fc3ff','#ff7ad0','#ffd83a'][i],.8);g.c.set_line_width(14*s);g.c.stroke()
        for i in range(3):
            q=(t*.35+i/3)%1;jelly(g,x-420*s+q*420*s,y+120*s,.45*s*(1-q*.6),JC[i],t,'smile',seed=i,arm=1)
    elif k=='tally':
        n=int(clamp((t-a.get('dl',0))/a.get('du',2.5))*29)
        for i in range(29):
            cx=x+(i%10)*70*s;cy=y+(i//10)*90*s;g.ell(cx,cy,26*s,26*s,'#5fdc8a' if i<n else '#ffffff',5)
            if i<n:check(g,cx,cy,.35*s,'#fff',8)
        g.tx(f'{n} / 29',x+330*s,y-90*s,90*s,'#ffd83a',F1,10)
    else:_P(g,k,x,y,s,t,**a)
gen.P=P2
S1='Beebom 22/12/2026, ProGameGuides 17/12/2026';S2='Of Zen and Computing 18/12/2026, Bloxodes 17/12/2026'
SRC={'when':S1+' / '+S2,'name':S1,'announce':'Beebom, Of Zen and Computing (tin báo ngày 15/12)','old':'Beebom, Of Zen and Computing','wrap':S1,'pick':S1,'days':S1+' / '+S2,'free':S1,'nobux':'Of Zen and Computing, Bloxodes, games.gg','partner':S1+' / '+S2,'collect':S1+' / '+S2,'hook':S1+' / '+S2,'ended':S1,'law':'Nghị định 147/2024/NĐ-CP, Điều 39','tip2':'Roblox, trang Parental Controls (chính thức)','official':'Roblox Support (trang chính thức)','mismatch':'Of Zen and Computing, ProGameGuides','caveat':'Beebom, games.gg, Bloxodes','sum1':''}
SRC.pop('sum1')
SHAKE={'hook':.1,'scam':.1}
SOFT=()
COVER=('GIÁ QUÀ','"MIỄN PHÍ"?','ROBLOX TẶNG QUÀ 2 TUẦN')
WHO={tag:who for who,_,tag,_ in script.EP['qua']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('gift',1150,560,1.2,{'c':'#ff5a7a'}),('gift',1500,600,1.0,{'c':'#4fb0ff','dl':.2}),('big',1350,230,1,{'txt':'29 GAME = 29 QUÀ','size':100,'w':1000}),pl('TẶNG 2 TUẦN',s=54,x=1350,y=860,dl=.5)],mood='shock'),
'wallet':dict(bg='ground:#ffd9a0:#ffb877',props=[('tally',1050,380,1,{'du':1.8}),pl('CHƠI HẾT 29 GAME?',s=52,x=1300,y=800)],mood='shock'),
'ended':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'THÁNG 12','dd':'31'}),('bell',1680,330,1.0),pl('SỰ KIỆN KHÉP LẠI',c=R,s=50,x=1450,y=830)],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'when':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('cal',1150,480,1.1,{'m':'BẮT ĐẦU','dd':'17'}),('cal',1650,480,1.1,{'m':'KẾT THÚC','dd':'31'})],head=('THÁNG 12: TIN VỪA KHÉP LẠI',Y,46,1400,170,1100),mood='n'),
'late':dict(bg='ground:#ffd9a0:#ffb877',props=[('doc',1300,500,1.0,{'h':'HÓA ĐƠN ĐIỆN','sub':'của tháng trước','stamp':'HẾT HẠN','sc':R,'sd':1.0})],mood='sly'),
'm1':dict(myst=(1,'SỰ KIỆN LÀ GÌ?',('#d83a5a','#ee5272')),mood='n'),
'name':dict(bg='sun:#7a3ae0:#9a5af0',props=[('gift',1000,600,.9,{'c':'#ff5a7a'}),('stars',1350,520,1.0,{'n':10}),('big',1350,250,1,{'txt':'GIFTSPLOSION','size':110,'w':1000})],mood='n'),
'announce':dict(bg='grad:#2f8a5a:#3aa36c',props=[('cal',1250,480,1.3,{'m':'THÁNG 12','dd':'15'}),('bell',1680,330,1.0),pl('TIN TRÊN TÀI KHOẢN X',c=B_,s=40,x=1450,y=830)],mood='n'),
'old':dict(bg='dusk',props=[('big',1350,300,1,{'txt':'2007 → 2015','size':130,'w':1000}),('clock',1350,640,.7,{'sp':-2}),pl('RỒI NGHỈ 11 NĂM',c=R,s=52,x=1350,y=880,dl=.8)],mood='n'),
'wrap':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('gift',1250,580,1.3,{'c':'#4fb0ff'}),('arrow',1700,560,.7,{'up':True,'c':'#ff5a7a'}),pl('GÓI ĐỒ BÍ ẨN, GỬI NGƯỜI KHÁC',s=40,x=1400,y=850)],mood='n'),
'pick':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1),pl('CHỌN 1 TRONG 3',c=G_,s=60,x=1350,y=260,dl=.8)],mood='n'),
'stranger':dict(bg='world',props=[('crowd',1100,860,.7,{'n':4,'gap':160}),('gift',1650,560,.8,{'c':'#ffb52e'}),pl('GÓI QUÀ CHO NGƯỜI LẠ?',s=44,x=1350,y=250)],mood='shock'),
'days':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,260,1.0,{'items':[('Ngày mở quà 1: 21/12',B_),('Ngày mở quà 2: 26/12',B_),('Ngày mở quà 3: 31/12',G_)],'gap':.8})],mood='n'),
'wait':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':6}),('zzz',1700,360,.9),pl('CHỜ LƯƠNG CÒN LÂU HƠN',c=B_,s=44,x=1300,y=800)],mood='sly'),
'free':dict(bg='ground:#ffd9a0:#ffb877',props=[('gift',1250,580,1.3,{'c':'#ff5a7a'}),('big',1650,330,1,{'txt':'MIỄN PHÍ','size':84,'w':500,'dl':.5})],mood='smile'),
'm2':dict(myst=(2,'MIỄN PHÍ THẬT KHÔNG?',('#2a7ad8','#3f92f0')),mood='n'),
'nobux':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,300,1.0,{'items':[('Không cần Robux',G_),('Không cần Roblox Plus',G_)],'gap':.8})],mood='n'),
'chores':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('door',1300,860,.9,{'name':'PHỞ MIỄN PHÍ','c':'#e08a10'}),pl('PHẢI RỬA CHÉN',s=50,x=1300,y=300)],mood='sly'),
'partner':dict(bg='sun:#7a3ae0:#9a5af0',props=[('portal',1300,520,1.1),pl('29 GAME ĐỐI TÁC',c=B_,s=56,x=1300,y=850,dl=.5)],mood='n'),
'collect':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('tally',1050,420,1,{'du':2.6})],mood='n'),
'cards':dict(bg='world',props=[('kid',1450,860,1.2,{'c':'#4fc3ff'}),('stars',1300,500,1.0,{'n':8}),pl('GOM ĐỦ BỘ!',s=60,x=1300,y=280)],mood='shock'),
'time':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1350,420,1,{'a':0,'b':290,'u':' PHÚT','size':160,'du':1.6}),pl('29 GAME × 10 PHÚT (GIẢ SỬ)',c=B_,s=40,x=1350,y=640,dl=1.5)],mood='n'),
'assume':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('scale',1300,520,.85,{'lt':'GIẢ SỬ','rt':'SỐ LIỆU','tilt':.3}),('clock',1700,800,.6,{'sp':3}),pl('QUÀ MIỄN PHÍ, THỜI GIAN THÌ KHÔNG',s=36,x=1300,y=850)],mood='n'),
'law':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('court',1150,540,.8),('num',1560,300,1,{'a':0,'b':180,'u':' PHÚT','size':76,'du':1.2})],mood='n'),
'meeting':dict(bg='ground:#ffd9a0:#ffb877',props=[('clock',1300,480,1.2,{'sp':5}),pl('HỌP CÒN LÂU HƠN',c=B_,s=50,x=1300,y=800)],mood='shock'),
'm3':dict(myst=(3,'BỐ MẸ LÀM GÌ?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(bg='grad:#2f8a5a:#3aa36c',props=[('clock',1250,500,1.1,{'sp':4}),('kid',1700,860,1.0,{'c':'#4fc3ff'}),pl('CÙNG CON ĐẶT GIỜ',c=G_,s=48,x=1350,y=830)],head=('MỘT',Y,50,1350,170),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('lock',1050,520,1.0,{'closed':1}),('list',1480,300,.8,{'items':[('Mã PIN phụ huynh',G_),('Hẹn giờ chơi',G_)],'gap':.7})],head=('HAI',Y,50,1300,150),mood='n'),
'tip3':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('coinrain',1250,560,1.0),('cross',1700,520,1.0),pl('QUÀ KHÔNG CẦN ROBUX',c=G_,s=48,x=1350,y=850)],head=('BA',Y,50,1350,170),mood='n'),
'scam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1300,520,.9,{'msgs':[('NHẬN QUÀ SỰ KIỆN!','#e8263c'),('NHẬP MẬT KHẨU','#e8263c')]}),('hook',1700,540,.6)],mood='shock'),
'official':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'ROBLOX SUPPORT','sub':'đừng đưa mật khẩu cho ai','stamp':'CHÍNH THỨC','sc':G_,'sd':1.2})],mood='n'),
'tip4':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('shield',1250,500,1.1,{'c':B_}),('cross',1700,520,.9),pl('KHÔNG BẤM LINK LẠ',c=R,s=48,x=1350,y=850)],head=('BỐN',Y,50,1350,170),mood='n'),
'tip5':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('gift',1250,580,1.0,{'c':'#4fb0ff'}),('cross',1650,520,1.0),pl('QUÀ ≠ ROBUX',c=R,s=60,x=1350,y=850)],head=('NĂM',Y,50,1350,170),mood='n'),
'moral':dict(bg='sun:#2a2f8a:#3a42ae',props=[('scale',1300,520,.85,{'lt':'QUÀ','rt':'THỜI GIAN','tilt':-.3})],mood='smile'),
'ask':dict(bg='sun:#2a2f8a:#3a42ae',props=[('gift',1300,560,1.3,{'c':'#ff5a7a'}),('zzz',1700,360,1.0)],mood='n'),
'verdict':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'VÀI VÁN','rt':'CÀY 29 GAME','tilt':.25})],mood='n'),
'nodata':dict(bg='dusk',props=[('cross',1300,480,1.4),pl('CHƯA THẤY SỐ NGƯỜI THAM GIA',c=R,s=36,x=1300,y=780)],mood='n'),
'caveat':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'TRANG HƯỚNG DẪN GAME','sub':'không phải thông cáo đầy đủ','stamp':'LƯU Ý','sc':B_,'sd':1.2})],mood='n'),
'mismatch':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':2}),('warn',1700,360,.7),pl('CÁC TRANG LỆCH GIỜ NGÀY CUỐI',c=R,s=38,x=1300,y=800)],mood='n'),
'sum1':dict(lay='st',props=[L(('Quà từ 17 đến 31/12',G_),('29 game đối tác',B_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Miễn phí, không cần Robux',G_),('Nhưng cần thời gian',B_),gap=.9)],head=('BỐ MẸ',Y,56,540,90),mood='n'),
'fish':dict(bg='world',props=[('hook',1300,520,1.0),('gift',1650,640,.7,{'c':'#5fdc8a'}),pl('GÓI CẦN CÂU TẶNG SẾP',s=48,x=1350,y=850)],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',c=B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: TIN NÓNG ĐẦU NĂM','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
