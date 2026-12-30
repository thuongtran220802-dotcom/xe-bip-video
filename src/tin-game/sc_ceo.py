from gen import *
import script
HEAD='TIN NÓNG ROBLOX'
GB='GamesBeat, 22/12/2026';PG='PocketGamer.biz, 23/12/2026';CJ='Claims Journal, 28/12/2026'
SRC={'recap':CJ+' / KPCW','defend':CJ,'accuse':CJ+' / Reclaim The Net','reply':GB,'one':GB,'leave':GB,'ninety':GB+' (Roblox nêu)','own':GB,'aus':GB+' (Roblox dẫn)','checkbox':GB,'real':GB,'first':GB+' (lời công ty)','std':GB+' / '+PG,'p1':GB,'p2':GB,'faster':GB,'chair':GB+' (lời bên kiện)','lawyers':GB,'hearing':GB,'deny':'Reclaim The Net, 28/12/2026','tip2':'Roblox, trang kiểm soát của phụ huynh','nobody':'Các bài đã đọc, đến 30/12/2026'}
SHAKE={'hook':.1,'hold':.2}
SOFT=()
COVER=('BỊ KIỆN','LẠI NHỜ','CHÍNH PHỦ?')
WHO={tag:who for who,_,tag,_ in script.EP['ceo']}
Y='#ffd83a';R='#e8263c';G_='#1fae5a';B_='#3a6ad8'
def pl(t,c=R,s=70,x=1250,y=820,dl=0):return ('pill',x,y,1,{'txt':t,'c':c,'size':s,'dl':dl})
def ph(*m):return [(a,b) for a,b in m]
def L(*it,gap=.8):return ('list',540,170,1.2,{'items':list(it),'gap':gap})
SC={
'hook':dict(bg='sun:#2a2f8a:#3a42ae',props=[('court',1350,600,.9,{'c':R}),('gavel',1700,820,.6),pl('BỊ KIỆN, LẠI NHỜ',s=64,x=1350,y=170)],mood='shock'),
'boss':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('bag',1300,560,1.2),('cross',1700,480,1.0),pl('NỢ SẾP, KHÔNG DÁM NHỜ',s=44,x=1400,y=830)],mood='shock'),
'tease':dict(bg='night',props=[('zzz',1250,450,1.8),pl('VIỆC GÌ ĐÂY?',c=B_,s=70,x=1400,y=820)],mood='sly'),
'boxes':dict(bg='sun:#2a2f8a:#3a42ae',props=[('boxes',1000,640,1.1)],head=('3 HỘP BÍ ẨN',Y,90,1350,240),mood='smile'),
'recap':dict(lay='st',props=[('cal',300,350,1.1,{'m':'THÁNG 12','dd':'22'}),pl('VỤ KIỆN CÔNG BỐ',c=B_,s=36,x=780,y=350)],head=('NHẮC LẠI',Y,50,540,90),mood='n'),
'defend':dict(lay='st',props=[L(('Cơ quan Thương mại Liên bang',B_),('Bang Utah và Pennsylvania',B_),('Bị đơn: Roblox và CEO',R),gap=.8)],head=('AI KIỆN AI',Y,50,540,90),mood='n'),
'accuse':dict(bg='dusk',props=[('doc',1300,500,1.0,{'h':'CÁO BUỘC','sub':'chưa phải phán quyết','stamp':'CHƯA XÉT XỬ','sc':R})],mood='n'),
'surr':dict(bg='ground:#ffd9a0:#ffb877',props=[('scale',1350,520,.85,{'lt':'KIỆN','rt':'ĐÁP'}),pl('THUA CHƯA?',s=64,x=1350,y=170)],mood='sly'),
'reply':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1300,560,.95,{'msgs':ph(('Bài phản bác',R),('Cùng ngày 22/12','#4a78d8')),'rot':.03}),('bell',1700,330,.8)],mood='n'),
'm1':dict(myst=(1,'ÔNG BASZUCKI NÓI GÌ?',('#d83a5a','#ee5272')),mood='n'),
'one':dict(lay='st',props=[('shield',300,400,.7,{'c':R,'m':'no'}),pl('HẠN CHẾ 1 NỀN TẢNG',c=B_,s=34,x=780,y=350)],head=('Ý CHÍNH',Y,52,540,90),mood='n'),
'leave':dict(lay='st',props=[('crowd',120,500,.55,{'n':3,'gap':120}),('door',800,520,.8,{'name':'ÍT BẢO VỆ HƠN','c':R,'q':0})],head=('TRẺ BỎ ĐI?',Y,52,540,90),mood='n'),
'icecream':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1250,860,.9,{'name':'NHÀ HÀNG XÓM','c':'#e8453c','q':0}),('kid',1700,860,1.1,{'c':'#4fc3ff','mood':'smile'}),pl('ĂN KEM LÉN',s=56,x=1450,y=250)],mood='shock'),
'ninety':dict(bg='sun:#2a7ad8:#3f92f0',props=[('num',1300,500,1,{'a':0,'b':90,'u':'%','size':300,'du':1.5}),pl('TRẺ 8-12 TUỔI',c=R,s=60,x=1300,y=700,dl=1.0),pl('ROBLOX NÊU',c=B_,s=40,x=1300,y=800,dl=1.6)],mood='n'),
'own':dict(lay='st',props=[('doc',540,330,.85,{'h':'DO ROBLOX NÊU','sub':'chưa bên độc lập kiểm lại','stamp':'CHƯA KIỂM','sc':R})],mood='n'),
'aus':dict(bg='sun:#e08a10:#f5a42a',props=[('num',1300,500,1,{'a':0,'b':80,'u':'%','size':300,'du':1.5}),pl('THIẾU NIÊN 13-16 TUỔI QUAY LẠI',c=R,s=42,x=1300,y=700,dl=1.0),pl('ÚC · ROBLOX DẪN',c=B_,s=38,x=1300,y=800,dl=1.6)],mood='n'),
'pot':dict(bg='ground:#ffcf8a:#ff9f6a',props=[('sieve',1300,520,1.0),pl('CHẶN CHỖ NÀY, CHUI CHỖ KIA',s=40,x=1300,y=830)],mood='sly'),
'checkbox':dict(lay='st',props=[L(('Ô tự khai tuổi',B_),gap=.8),pl('DỄ VƯỢT VỚI TRẺ QUYẾT TÂM',c=R,s=30,x=540,y=420)],head=('TỰ KHAI',Y,52,540,90),mood='n'),
'tick':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('check',1300,480,1.5),pl('TÍCH Ô LÀ XONG?',s=56,x=1300,y=760)],mood='shock'),
'real':dict(bg='grad:#2f8a5a:#3aa36c',props=[('list',1350,300,1.0,{'items':[('Ảnh giấy tờ',G_),('Cha mẹ đồng ý',G_),('Ước tính tuổi qua khuôn mặt',G_)],'gap':.7})],mood='n'),
'first':dict(lay='st',props=[('shield',300,400,.7,{'c':G_}),pl('LỜI CỦA CÔNG TY',c=B_,s=34,x=780,y=350)],head=('ĐI ĐẦU?',Y,52,540,90),mood='n'),
'm2':dict(myst=(2,'LỜI ĐỀ NGHỊ BẤT NGỜ',('#2a7ad8','#3f92f0')),mood='n'),
'std':dict(lay='st',props=[('crowd',120,500,.5,{'n':5,'gap':110}),('shield',860,400,.6,{'c':B_}),pl('CẢ NGÀNH 1 CHUẨN',c=G_,s=34,x=540,y=190,dl=.6)],head=('CHUẨN CHUNG',Y,52,540,90),mood='n'),
'p1':dict(lay='st',props=[('lock',300,400,.5,{'closed':0}),pl('KIỂM TRA TUỔI TRƯỚC',c=B_,s=34,x=780,y=350)],head=('NGUYÊN TẮC 1',Y,50,540,90),mood='n'),
'p2':dict(lay='st',props=[('crowd',130,500,.5,{'n':2,'gap':110}),('cross',540,380,.8),('crowd',860,500,.45,{'n':2,'gap':100})],head=('NGUYÊN TẮC 2',Y,50,540,90),mood='n'),
'hood':dict(bg='world',props=[('crowd',1150,860,.7,{'n':4,'gap':140}),pl('NỘI QUY CẢ KHU PHỐ',s=50,x=1450,y=250)],mood='smile'),
'faster':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('clock',1300,470,1.3,{'sp':6}),pl('NHANH HƠN LUẬT?',s=56,x=1300,y=800)],mood='n'),
'invite':dict(bg='sun:#d83a5a:#ee5272',props=[('court',1300,600,.7,{'c':G_}),('stars',1300,420,1.0,{'n':7}),pl('MỜI LÀM TRƯỞNG NHÓM',s=44,x=1300,y=170)],mood='shock'),
'hold':dict(bg='dusk',props=[('warn',1300,480,1.4),pl('ĐỪNG VỘI KHEN',c=R,s=64,x=1300,y=800)],mood='sly'),
'chair':dict(lay='st',props=[('court',300,420,.5,{'c':R}),pl('QUAN ĐIỂM BÊN KIỆN',c=R,s=34,x=780,y=350)],head=('CHỦ TỊCH CƠ QUAN KIỆN',Y,40,540,90),mood='n'),
'lawyers':dict(lay='st',props=[('crowd',120,500,.5,{'n':4,'gap':110}),('num',760,350,1,{'a':0,'b':200,'u':'+ GIA ĐÌNH','size':64,'du':1.4})],head=('LUẬT SƯ NÓI',Y,50,540,90),mood='n'),
'hearing':dict(bg='ground:#ffd9a0:#ffb877',props=[('cal',1250,480,1.3,{'m':'THÁNG 1','dd':'13'}),('gavel',1700,760,.6),pl('TÒA BẮC CALIFORNIA',c=B_,s=40,x=1450,y=170)],mood='n'),
'deny':dict(lay='st',props=[('shield',300,400,.7,{'c':B_}),pl('PHÍA ROBLOX ĐÁP',c=B_,s=34,x=780,y=350)],head=('KHÔNG ĐỒNG Ý',Y,50,540,90),mood='n'),
'tv':dict(bg='room',props=[('scale',1300,560,.85,{'lt':'TÔI','rt':'BÀ XÃ'}),pl('AI GIỮ ĐIỀU KHIỂN?',s=50,x=1300,y=860)],mood='shock'),
'm3':dict(myst=(3,'BỐ MẸ LÀM GÌ TỐI NAY?',('#e08a10','#f5a42a')),mood='n'),
'tip1':dict(lay='st',props=[('cal',300,350,.9,{'m':'NGÀY SINH','dd':'?'}),('check',760,380,.7)],head=('MẸO 1: XEM TUỔI KHAI',Y,44,540,90),mood='n'),
'tip2':dict(lay='st',props=[('lock',300,400,.5,{'closed':1}),pl('MÃ PIN PHỤ HUYNH',c=G_,s=36,x=780,y=350)],head=('MẸO 2',Y,52,540,90),mood='n'),
'tip3':dict(bg='grad:#4a3a7a:#6a4a9a',props=[('phone',1250,540,.9,{'msgs':ph(('Số điện thoại?',R),('Mật khẩu?',R))}),('kid',1700,860,1.1,{'c':'#4fc3ff'}),pl('KHÔNG ĐƯA AI',c=R,s=54,x=1500,y=170)],head=('MẸO 3',Y,50,1500,260,900),mood='n'),
'tip4':dict(bg='ground:#ffd9a0:#ffb877',props=[('door',1300,860,.9,{'name':'ỨNG DỤNG KHÁC','c':R,'q':0}),('bell',1780,330,.7),pl('MẸO 4: RỦ SANG CHỖ KHÁC, BÁO NGAY',s=34,x=1250,y=170)],mood='warn' if False else 'n'),
'talk':dict(bg='room',props=[('kid',1650,860,1.3,{'c':'#4fc3ff'}),('bubbles',0,0,1,{'b':[('Hôm nay con chơi gì?',1200,330,560)]})],mood='shock'),
'open':dict(lay='st',props=[('zzz',350,330,1.3),pl('AI SOẠN CHUẨN?',c=B_,s=36,x=540,y=520)],head=('CÂU HỎI MỞ',Y,52,540,90),mood='n'),
'nobody':dict(bg='night',props=[('zzz',1250,420,1.6),('gavel',1650,780,.6),pl('CHƯA HÃNG NÀO NHẬN LỜI',c=R,s=40,x=1350,y=170),pl('TÒA CHƯA PHÁN',c=B_,s=40,x=1350,y=860,dl=.8)],mood='n'),
'sum1':dict(lay='st',props=[L(('Ông giám đốc phản bác',G_),('Đề nghị chuẩn chung kiểm tra tuổi',G_),gap=.9)],head=('TÓM LẠI',Y,56,540,90),mood='n'),
'sum2':dict(lay='st',props=[L(('Bên kiện: Roblox chưa làm đủ',R),('Tòa: chưa phán',B_),gap=.9)],head=('CÒN LẠI',Y,56,540,90),mood='n'),
'home':dict(bg='night',props=[('moon',1300,330,1.0,{'bgc':'#14183f'}),('hook',1550,560,.8)],head=('ĐỢI SẾP NGỦ ĐÃ',Y,56,1300,820),mood='smile'),
'disc':dict(bg='grad:#2a3a5a:#3a5a8a',props=[('shield',1300,500,1.2,{'c':B_}),pl('KÊNH TỰ LÀM',c=B_,s=54,y=820)],mood='n'),
'cta':dict(bg='sun:#d83a5a:#ee5272',props=[('bell',1650,330,1.0),('big',1150,260,1,{'txt':'TẬP TỚI: LIÊN MINH HUYỀN THOẠI','size':46,'w':1000}),pl('ĐĂNG KÝ KÊNH',s=84,y=800,dl=.8)],mood='smile'),
}
draw=make(SC,WHO);sfx=sfx_make(SC)

def cover(g):
    sun(g,.4,'#ffb000','#ffcf2e',1350,560)
    pad(g,1640,780,1.2,.6,'shock',(-.6,-.5),1,rot=.12,la=(-190,-120),ra=(190,-120),legs=False)
    teo(g,1180,1240,2.35,.95,1,mood='shock',lk=(-.4,-.4),lh=(-150,-150),rh=(120,-160),bl=0)
    g.box(60,28,600,92,30,'#d8203c',6,soft=False);g.ell(108,74,16,16,'#fff',0,soft=False);g.tx('TIN NÓNG ROBLOX',142,94,56,'#fff',al='l')
    g.tx('BỊ KIỆN',60,385,205,'#ffffff',F1,24,'#1b1033','l',820);g.tx('LẠI NHỜ',60,650,235,'#e8203c',F1,24,'#ffffff','l',900);g.box(60,790,800,160,30,'#1b1033',0,soft=False);g.tx('CHÍNH PHỦ?',460,905,104,'#ffd83a',F1,maxw=740)
