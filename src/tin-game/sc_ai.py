import gen
from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
_P=gen.P
def obj(g,k,s):
    if k=='hat':
        g.ell(0,0,110*s,100*s,'#e8eef8',7);g.ell(14*s,8*s,72*s,48*s,'#3a6ad8',5);g.ell(-10*s,-8*s,18*s,10*s,'#ffffff',0,soft=False,al=.7)
    elif k=='shirt':
        g.push(0,0,0,s);g.blob([(-60,-90),(-20,-100),(0,-80),(20,-100),(60,-90),(120,-40),(90,0),(60,-20),(60,100),(-60,100),(-60,-20),(-90,0),(-120,-40)],'#4fb0ff',7);g.pop()
    elif k=='castle':
        g.push(0,0,0,s);g.box(-120,-20,240,140,6,'#c9ccd8',7)
        for sx in(-1,1):g.box(sx*130-30,-90,60,210,6,'#aab2c4',7);g.poly([(sx*130-38,-90),(sx*130,-150),(sx*130+38,-90)],'#e8453c',6)
        g.box(-30,40,60,80,22,'#7a4a2a',5);g.pop()
def P2(g,k,x,y,s,t,**a):
    z=pp(t,a.get('dl',0))
    if k=='chip' and z:
        g.push(x,y,0,s*z*(1+.04*sin(t*5)))
        for i in range(5):
            for sx in(-1,1):g.ln([(sx*100,-80+i*40),(sx*140,-80+i*40)],'#9aa3b8',10,2);g.ln([(-80+i*40,sx*100),(-80+i*40,sx*140)],'#9aa3b8',10,2)
        g.glow(0,0,190,'#7ad0ff',.5+.2*sin(t*6));g.box(-100,-100,200,200,28,'#2a2f5a',8);g.tx('AI',0,40,120,'#7ad0ff',F3,0);g.pop()
    elif k=='cube' and z:
        c=a.get('c','#ff7a90');g.push(x,y+sin(t*2.4)*12,sin(t*1.2)*.12,s*z)
        g.poly([(0,-100),(87,-50),(0,0),(-87,-50)],li(c,.4),7);g.poly([(-87,-50),(0,0),(0,100),(-87,50)],c,7);g.poly([(0,0),(87,-50),(87,50),(0,100)],dk(c,.25),7);g.pop()
    elif k=='typing':
        txt=a.get('txt','');n=int(max(0,t-.3)*13);w=a.get('w',760)*s
        g.push(x,y,0,1);g.box(-w/2,-60*s,w,110*s,26,'#ffffff',8);g.tx(txt[:n]+('|' if int(t*3)%2==0 else ''),0,14*s,48*s,'#2a2040',F1,0,maxw=w-50);g.pop()
        d=.3+len(txt)/13+.15;q=pp(t,d)
        if q:g.push(x,y+250*s,sin(t*3)*.05,1);obj(g,a.get('obj','hat'),1.3*s*q);g.pop()
    elif k=='pot' and z:
        g.push(x,y,0,s*z);g.box(-120,-30,240,160,26,'#8a93a8',8);g.box(-150,-50,300,36,14,'#aab2c4',7)
        for i in range(4):
            q=(t*.6+i/4)%1;g.ell(-70+i*46+sin(t*3+i)*10,-80-q*170,(26+q*24),(18+q*14),'#ffffff',0,soft=False,al=.7*(1-q))
        g.pop()
    elif k=='film' and z:
        g.push(x,y,sin(t*2)*.03,s*z);g.box(-170,-110,340,220,18,'#20284a',8)
        for i in range(8):g.box(-160+i*42,-104,24,16,4,'#ffffff',0);g.box(-160+i*42,88,24,16,4,'#ffffff',0)
        g.poly([(-40,-50),(60,0),(-40,50)],'#ffd83a',6);g.box(-150,70,300*((t*.4)%1),8,4,'#ff5a6a',0);g.pop()
    elif k=='wire':
        dx=a.get('dx',400)*s;g.ln([(x,y),(x+dx,y)],'#9aa3b8',10,2)
        for i in range(3):q=(t*.7+i/3)%1;g.ell(x+dx*q,y,14,14,'#ffd83a',3)
    else:_P(g,k,x,y,s,t,**a)
gen.P=P2
S1='Roblox 18/12/2026, qua Gaming.net, Superpower Daily';S2='PocketGamer.biz 21/12/2026'
SRC={'when':S1,'cust':S1+' / '+S2,'type':S1,'flow':S1+' / '+S2,'tech':S1,'job':'Gaming.net, Superpower Daily','price':S2+' (giá: không công bố)','studio':S1+' / '+S2,'build':'Roblox Newsroom 8/12/2026','nodate':'Superpower Daily','agent':'Gaming.net, Superpower Daily','models':'Gaming.net, Superpower Daily','eight':S1+' / '+S2,'selfsaid':'Số liệu do Roblox nêu','triple':S1+' / '+S2,'notlink':'Superpower Daily','prev':S2+' / Gaming.net','tip2':'Roblox Newsroom 8/12, Beebom 9/12/2026','tip3':'Beebom 9/12/2026, OpenTools','official':'Roblox Support (trang chính thức)','eighty':S1}
SHAKE={'hook':.1,'price':.2,'scam':.1}
SOFT=()
COVER=('MUA 2 HÃNG','AI!','GIÁ: CHƯA CÔNG BỐ')
WHO={tag:who for who,_,tag,_ in script.EP['ai']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('chip',1350,540,1.5),('big',1350,230,1,{'txt':'GIÁ: ???','size':150,'w':900}),pl('KHÔNG CÔNG BỐ GIÁ',s=54,x=1350,y=850,dl=.5)],mood='shock'),
'wallet':dict(bg='ground:#ffd9a0:#ffb877',props=[('bag',1300,560,1.5),('cross',1650,420,1.0),pl('KHÔNG HỎI GIÁ?',s=60,x=1300,y=850)],mood='shock'),
'eighty':dict(bg='grad:#2f8a5a:#3aa36c',props=[('num',1350,420,1,{'a':0,'b':80,'u':' / 100','size':190,'du':1.6}),pl('TRÒ HOT NHẤT DÙNG AI',c=B_,s=52,x=1350,y=640,dl=1.5),('crowd',1050,860,.5,{'n':8,'gap':100})],mood='n'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'when':dict(bg='dusk',props=[('cal',1250,480,1.3,{'m':'THÁNG 12','dd':'18'}),('clock',1680,520,.8,{'sp':-3})],head=('KHÔNG PHẢI TIN SÁNG NAY',Y,46,1450,170,900),mood='n'),
'reheat':dict(bg='ground:#ffd9a0:#ffb877',props=[('pot',1300,640,1.3),pl('TIN HÂM LẠI',c='#e08a10',s=56,x=1300,y=300)],mood='sly'),
'm1':dict(myst=(1,'HAI CÔNG TY LÀ AI?',('#d83a5a','#ee5272')),mood='n'),
'cust':dict(bg='sun:#2a7ad8:#3f92f0',props=[('cube',1300,540,1.5,{'c':'#ff7a90'}),('big',1300,250,1,{'txt':'CUSTOMUSE','size':110,'w':1000}),pl('ĐỒ 3D BẰNG TRÍ TUỆ NHÂN TẠO',s=40,x=1300,y=850,dl=.6)],mood='n'),
'type':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('typing',1300,330,1,{'txt':'mũ phi hành gia','obj':'hat'})],head=('GÕ MÔ TẢ → RA ĐỒ',Y,50,1300,170,900),mood='n'),
'shirt':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('typing',1300,330,1,{'txt':'áo sơ mi, không họp chiều thứ sáu','obj':'shirt','w':900})],mood='shock'),
'flow':dict(bg='sun:#7a3ae0:#9a5af0',props=[('film',1300,540,1.5),('big',1300,230,1,{'txt':'FLOWSTATE','size':110,'w':1000}),pl('AI CHO VIDEO',c=B_,s=54,x=1300,y=850,dl=.6)],mood='n'),
'tech':dict(bg='grad:#2f8a5a:#3aa36c',props=[('scale',1300,520,.85,{'lt':'CÔNG NGHỆ','rt':'CẢ CÔNG TY?','tilt':.3}),pl('CHƯA RÕ',s=60,x=1300,y=850)],mood='n'),
'job':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('list',1350,300,1.0,{'items':[('Nhóm AI nền tảng của Roblox',G_),('Đánh giá mô hình 3D',G_),('Cải thiện mô hình 3D',G_)],'gap':.7})],mood='n'),
'teacher':dict(bg='ground:#ffd9a0:#ffb877',props=[('doc',1300,500,1.0,{'h':'ĐIỂM CỦA MÁY','sub':'thầy giáo chấm bài','stamp':'ĐIỂM KÉM?','sc':R,'sd':1.2})],mood='shock'),
'price':dict(bg='night',props=[('big',1300,330,1,{'txt':'GIÁ: CHƯA CÔNG BỐ','size':84,'w':1000}),('cross',1300,600,1.4)],mood='n'),
'm2':dict(myst=(2,'MUA VỀ ĐỂ LÀM GÌ?',('#2a7ad8','#3f92f0')),mood='n'),
'studio':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,300,1.0,{'items':[('Roblox Studio',G_),('Công cụ Build',G_)],'gap':.8})],head=('SẼ SỚM ĐẾN',Y,56,1350,200),mood='n'),
'build':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('typing',1300,330,1,{'txt':'game đua xe bánh mì','obj':'castle','w':860})],head=('BUILD = GÕ RA TRÒ CHƠI',Y,44,1300,170,900),mood='n'),
'spell':dict(bg='sun:#7a3ae0:#9a5af0',props=[('stars',1300,520,1.4,{'n':14}),('big',1300,330,1,{'txt':'SẾP NGHỈ PHÉP','size':100,'w':1000}),('big',1300,500,1,{'txt':'DÀI HẠN!','size':120,'dl':.5,'w':1000,'c':'#ffffff'})],mood='shock'),
'nodate':dict(bg='night',props=[('cal',1250,480,1.3,{'m':'NGÀY RA MẮT','dd':'?'}),pl('CHƯA CÓ NGÀY',c=R,s=54,x=1450,y=830)],mood='n'),
'agent':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('chip',1100,520,.9),('wire',1230,520,1,{'dx':250}),('cube',1550,520,1.0,{'c':'#4fc3ff'}),pl('TRỢ LÝ AI TỰ TẠO, TỰ SỬA',c=B_,s=40,x=1330,y=850)],mood='n'),
'assistant':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1250,860,.9,{'name':'PHÒNG HỌP','c':'#3a6ad8'}),('chip',1700,560,.7)],mood='shock'),
'models':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('list',1350,300,1.0,{'items':[('Mô hình AI của bên khác',B_),('Công cụ làm chất liệu bề mặt',G_)],'gap':.8})],head=('DỰ KIẾN',Y,50,1350,200),mood='n'),
'eight':dict(bg='sun:#2a2f8a:#3a42ae',props=[('num',1350,430,1,{'a':0,'b':80,'u':' / 100 TRÒ','size':150,'du':1.5}),pl('DO ROBLOX NÊU',c=R,s=54,x=1350,y=650,dl=1.5)],mood='n'),
'selfsaid':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('doc',1300,500,1.0,{'h':'THÔNG CÁO','sub':'chưa ai kiểm lại','stamp':'TỰ NÓI','sc':R,'sd':1.3})],mood='n'),
'pho':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('door',1300,860,.9,{'name':'PHỞ NGON NHẤT PHỐ','c':'#e08a10'})],mood='sly'),
'triple':dict(bg='grad:#2f8a5a:#3aa36c',props=[('bars',1050,780,1,{'v':[(100,'#4fb0ff','TRƯỚC'),(300,'#5fdc8a','THÁNG 10')]}),('big',1550,380,1,{'txt':'GẤP 3','size':130,'w':500,'dl':1.2})],mood='n'),
'notlink':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('scale',1300,520,.85,{'lt':'GẤP 3','rt':'NHỜ AI?','tilt':.0}),('cross',1700,300,.8),pl('ROBLOX KHÔNG NÓI THẾ',s=44,x=1300,y=850)],mood='n'),
'prev':dict(bg='dusk',props=[('list',1350,260,1.0,{'items':[('Tháng 6: mua công ty AI',B_),('Tháng 10: mua công ty AI',B_),('Tháng 12: thêm hai hãng nữa',G_)],'gap':.8})],mood='n'),
'shop':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('door',1250,860,.9,{'name':'TẠP HÓA NHÀ TÔI','c':'#e08a10'}),('coinrain',1650,520,.7)],mood='sly'),
'm3':dict(myst=(3,'BỐ MẸ CẦN BIẾT GÌ?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(bg='grad:#2f8a5a:#3aa36c',props=[('cube',1250,520,1.1,{'c':'#ffb52e'}),('arrow',1650,520,.9),pl('ĐỒ RA NHANH HƠN?',c=G_,s=48,x=1400,y=850)],head=('MỘT',Y,50,1350,170),mood='n'),
'tip2':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('num',1300,440,1,{'a':0,'b':9,'u':' TUỔI+','size':170,'du':1.0}),pl('XÁC MINH TUỔI · MỚI MỞ Ở MỸ',c=B_,s=40,x=1300,y=700,dl=1.0)],head=('HAI',Y,50,1300,170),mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('shield',1700,520,.9,{'c':B_}),('list',1250,300,1.0,{'items':[('Game mặc định: 16+',B_),('Qua kiểm duyệt mới tới trẻ em',G_)],'gap':.7})],head=('BA',Y,50,1250,170),mood='n'),
'open':dict(bg='night',props=[('mag',1250,480,1.0),('zzz',1650,380,1.2),pl('DỮ LIỆU HUẤN LUYỆN? BẢN QUYỀN?',c=B_,s=36,x=1350,y=830)],head=('BỐN',Y,50,1350,170),mood='n'),
'scam':dict(bg='ground:#ffd9a0:#ffb877',props=[('phone',1300,520,.9,{'msgs':[('TẶNG ROBUX!','#e8263c'),('GỬI MẬT KHẨU','#e8263c')]}),('hook',1700,540,.6)],head=('NĂM',Y,50,1650,170),mood='shock'),
'official':dict(bg='grad:#2f8a5a:#3aa36c',props=[('doc',1300,500,1.0,{'h':'ROBLOX SUPPORT','sub':'đừng đưa mật khẩu cho ai','stamp':'CHÍNH THỨC','sc':G_,'sd':1.2})],mood='n'),
'key':dict(bg='ground:#ffd9a0:#ffb877',props=[('lock',1300,520,1.2,{'closed':1}),pl('KHÔNG AI ĐÒI CHÌA KHÓA NHÀ BẠN',s=36,x=1300,y=830)],mood='sly'),
'ask':dict(bg='sun:#2a2f8a:#3a42ae',props=[('chip',1300,520,1.3),('zzz',1700,360,1.0)],mood='n'),
'unknown':dict(bg='night',props=[('clock',1300,470,1.2,{'sp':2}),('zzz',1700,360,.9),pl('CHƯA NGÀY · CHƯA GIÁ',c=B_,s=48,x=1300,y=800)],mood='n'),
'sum1':dict(lay='st',props=[L(('Roblox mua 2 công ty AI',G_),('Giá không công bố',B_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Công cụ 3D sớm vào Studio, Build',G_),('Chưa có ngày',B_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'fish':dict(bg='world',props=[('hook',1300,520,1.0),('cube',1650,640,.7,{'c':'#5fdc8a'}),pl('CẦN CÂU TỰ CÂU CÁ',s=48,x=1350,y=850)],mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',c=B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: QUÀ TẶNG CUỐI NĂM','size':50,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)
