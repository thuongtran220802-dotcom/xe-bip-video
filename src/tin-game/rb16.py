"""Bộ vẽ khung ngang 1920x1080 cho loạt tin game. Dùng lại Tèo, Nụ trong lib.py; thêm Bấm (tay cầm biết nói) và cư dân thạch."""
import lib
lib.W,lib.H=1920,1080
from lib import *
W,H=1920,1080
JC=['#ff7a90','#ffc13a','#4fc3ff','#5fdc8a','#b58cff','#ff9d5a']
def bgl(g,*st):g.lin(0,0,0,H,*st);g.c.paint()
def sun(g,t,a,b,cx=960,cy=500):rays(g,t,a,b,cx,cy)
def big(g,s,x,y,size,t=1,c='#ffd83a',ol=12,w=1500,rot=0,f=F1):
    k=back(t/.3) if t>0 else 0
    if k:g.push(x,y,rot+sin(t*3)*.008,k);g.tx(s,0,size*.35,size,c,f,ol,maxw=w);g.pop()
def pill(g,s,x,y,c,t=1,size=46,fc='#fff',rot=-.02):
    k=back(t/.28) if t>0 else 0
    if k:tw=g.tw(s,size,F1);g.push(x,y,rot,k);g.box(-tw/2-32,-size*.82,tw+64,size*1.64,24,c,7);g.tx(s,0,size*.36,size,fc);g.pop()
def jelly(g,x,y,s,c,t=0,mood='n',lk=(0,0),sq=None,arm=0,hat=None,seed=0,al=1):
    """cư dân thạch: gốc = chân. sq = độ nén"""
    q=sin(t*7+seed)*.06 if sq is None else sq;g.push(x,y,0,s*(1+q),s*(1-q))
    g.shadow(0,2,70,12,.25)
    if arm:
        for sx in(-1,1):a=sin(t*11+seed)*16;g.ln([(sx*50,-58),(sx*84,-96-a)],c,16,3)
    g.blob([(-60,0),(-66,-52),(-46,-104),(0,-120),(46,-104),(66,-52),(60,0),(0,6)],c,5);g.ell(-26,-94,17,9,'#ffffff',0,soft=False,al=.6)
    bl=1 if (t+seed*.7)%3.3<.12 else 0
    for sx in(-1,1):eye(g,sx*23,-58,16,lk,bl,0,mood)
    mouth(g,0,-26,22,.7 if mood=='shock' else 0,'smile' if mood in('smile','n') else mood)
    if hat:hat(g)
    g.pop()
def pad(g,x,y,s,o=0,mood='n',lk=(0,0),t=0,rot=0,la=(-190,60),ra=(190,60),legs=True,walk=None):
    """Bấm: tay cầm chơi game biết nói. gốc = giữa thân"""
    c='#6a4be0';g.push(x,y,rot,s);bl=1 if t%3.4<.12 else 0
    if legs:
        a=sin(walk)*26 if walk is not None else 0
        for sx in(-1,1):limb(g,(sx*46,70),(sx*50+a*sx,150),4*sx,'#4a32a8',24);g.ell(sx*50+a*sx+sx*8,156,30,17,'#ffcf2e',5)
    limb(g,(-130,10),la,10,'#4a32a8',24);limb(g,(130,10),ra,-10,'#4a32a8',24)
    for p in(la,ra):g.ell(p[0],p[1],24,24,'#ffffff',4)
    g.blob([(-150,-70),(-80,-104),(0,-96),(80,-104),(150,-70),(182,30),(170,104),(128,112),(84,56),(0,48),(-84,56),(-128,112),(-170,104),(-182,30)],c,7)
    g.ell(-70,-82,40,9,'#ffffff',0,soft=False,al=.45)
    g.box(-138,-20,56,18,6,'#2c1f6a',0);g.box(-119,-39,18,56,6,'#2c1f6a',0)
    for i,(dx,dy) in enumerate(((0,-24),(24,0),(0,24),(-24,0))):g.ell(112+dx,-10+dy,12,12,['#ffcf2e','#ff5a6a','#4fe08a','#4fc3ff'][i],3)
    for sx in(-1,1):eye(g,sx*36,-34,31,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
    k={'angry':.32,'sad':-.32,'sly':.16}.get(mood,0)
    for sx in(-1,1):g.ln([(sx*36-22,-76+sx*k*24),(sx*36+22,-76-sx*k*24)],'#24175a',10)
    mouth(g,0,18,50,o,mood);g.pop()
def island(g,x,y,w,t=0,seed=0,c='#5fcf6a'):
    y+=sin(t*1.3+seed)*7
    g.blob([(x-w*.46,y+18),(x+w*.46,y+18),(x+w*.3,y+w*.2),(x+w*.05,y+w*.36),(x-w*.22,y+w*.22)],'#b07a4a',6)
    g.box(x-w/2,y-16,w,50,25,c,6);return y-14
def world(g,t,off=0,dusk=0):
    if dusk:bgl(g,(0,'#2a1f5e'),(.6,'#7a3f8a'),(1,'#ff9a70'))
    else:bgl(g,(0,'#36a7f5'),(.6,'#9fe0ff'),(1,'#fff3cf'))
    for i in range(6):cloud(g,(i*390+t*22-off*.3)%2300-200,110+(i*97)%330,.7+.25*(i%3),'#ffffff',.85 if not dusk else .3)
def room(g,t):
    bgl(g,(0,'#ffd9a0'),(1,'#ffb877'));g.c.rectangle(0,820,W,260);g.col('#a5653a');g.c.fill()
    for x in range(0,W,240):g.ln([(x,820),(x-90,1080)],'#8a5230',4)
    g.box(130,130,430,330,16,'#7fd0ff',12);g.ln([(345,136),(345,456)],'#7a4a2a',12);cloud(g,240+(t*16)%180,250,.5)
    g.box(1390,170,360,230,14,'#ffffff',10);g.tx('Cấm quấy',1570,270,54,'#e8453c');g.tx('khi cháu chơi game',1570,335,34,'#7a5a50',F2)
    g.shadow(960,860,760,40)
def scr(g,x,y,w,h,fn,c='#20284a'):
    g.box(x-18,y-18,w+36,h+36,34,'#141a34',8);g.c.save();g.rr(x,y,w,h,20);g.c.clip();g.col(c);g.c.paint();g.c.translate(x,y);fn();g.c.restore()
def studio(g,t,o,fn,mood='n',lk=(.4,.1),hand_=0):
    """trường quay: Nụ bên trái, màn hình lớn bên phải (toạ độ trong fn: 1080x600)"""
    bgl(g,(0,'#1c1f5a'),(1,'#5a2a8a'));r=random.Random(5)
    for i in range(16):
        x=i*125;h=180+r.random()*330;g.c.rectangle(x,840-h,112,h);g.col('#2c2f7a');g.c.fill()
        for a in range(3):
            for b in range(int(h//62)):
                if r.random()<.5:g.c.rectangle(x+14+a*32,854-h+b*60,18,26);g.col('#ffd98a',.6+.3*sin(t*2+i+b));g.c.fill()
    g.glow(430,470,470,'#ff7ad0',.35);scr(g,770,100,1080,640,fn)
    bl=1 if t%3.1<.12 else 0
    person(g,400,1120,1.5,o,who='nu',helmet=False,shirt='#ff4f8f',mood=mood,lk=lk,bl=bl,lh=(-60,34),rh=(150,-70+sin(t*6)*12) if hand_ else(70,34))
    g.poly([(0,820),(1920,820),(1920,1080),(0,1080)],'#e8264f',0);g.c.rectangle(0,820,1920,14);g.col('#ffd83a');g.c.fill()
    g.box(640,868-6,0.1,0.1,1,'#fff',0)
def crowd(g,pts,t,mood='smile',s=.6,arm=1):
    for i,(x,y) in enumerate(sorted(pts,key=lambda p:p[1])):jelly(g,x,y-abs(sin(t*6+i*1.7))*16,s,JC[i%6],t,mood,seed=i,arm=arm)
def door(g,x,y,w,h,q,name,c,t=0,sub=None):
    """cửa cuốn: q=0 mở, 1 đóng"""
    g.box(x-w/2-22,y-h-60,w+44,h+66,20,'#5a4a6a',7);g.c.save();g.rr(x-w/2,y-h,w,h,10);g.c.clip();g.lin(0,y-h,0,y,(0,'#ffe9a0'),(1,'#ffb84a'));g.c.paint()
    jelly(g,x,y-4,min(1.05,w/170),c,t,'smile' if q<.4 else 'shock',arm=1)
    for i in range(12):g.box(x-w/2-4,y-h*2+h*q+i*h/12,w+8,h/12+2,2,'#c3cad6',3)
    g.c.restore();g.box(x-w/2-34,y-h-104,w+68,76,16,c,6);g.tx(name,x,y-h-50,46,'#fff',F1,maxw=w+40)
    if sub:g.tx(sub,x,y+58,38,'#fff',F2,6)
def mystery(g,t,n,s,cs=('#7a3ae0','#9a5af0')):
    sun(g,t,*cs);k=back(t/.35);j=sin(t*26)*.05*(t<.9);op=ease((t-.8)/.3)
    g.push(960,560,j,k*1.15);g.shadow(0,170,260,30)
    if op:g.glow(0,-60,360,'#fff3a0',.8*op)
    g.box(-170,-90,340,250,24,'#ffb52e',8);g.box(-30,-90,60,250,0,'#e8453c',0);g.push(-180*0,-90-op*150,-op*.5);g.box(-195,-62,390,72,18,'#ffc95a',8);g.box(-32,-62,64,72,4,'#e8453c',0);g.pop()
    g.tx(str(n),0,90,150,'#fff',F3,10);g.pop()
    big(g,s,960,235,92,t-.25,'#fff',14,1650)
    for i in range(10):
        if op:q=(t*.8+i/10)%1;star(g,960+cos(i*.63)*(220+q*480),500+sin(i*.63)*(120+q*330),26*(1-q)+4,rot=t*3)
def arrow(g,x,y,s,up,c):
    g.push(x,y,0 if up else pi,s);g.poly([(0,-110),(92,-6),(40,-6),(40,110),(-40,110),(-40,-6),(-92,-6)],c,8);g.pop()
def phone(g,x,y,s,rot,fn):
    g.push(x,y,rot,s);g.box(-170,-330,340,660,44,'#20243a',8);g.c.save();g.rr(-150,-300,300,600,26);g.c.clip();g.col('#eef3ff');g.c.paint();fn();g.c.restore();g.box(-40,-318,80,14,7,'#0c0f1e',0);g.pop()
def lock(g,x,y,s,q=1):
    g.push(x,y,0,s);g.c.new_path();g.c.arc(0,-40-(1-q)*30,44,pi,2*pi);g.col('#7d8797');g.c.set_line_width(18);g.c.stroke();g.box(-66,-40,132,104,18,'#ffb52e',7);g.ell(0,4,14,14,'#5a3a10',0);g.box(-6,6,12,34,4,'#5a3a10',0);g.pop()
def coin(g,x,y,r,t=0):
    k=abs(cos(t*4)) if t else 1;g.push(x,y,0,1);g.ell(0,0,r*max(.15,k),r,'#ffc62e',5);
    if k>.4:g.tx('$',0,r*.42,r*1.15,'#a86a00')
    g.pop()
def paper(g,x,y,s,rot,head_,sub):
    g.push(x,y,rot,s);g.box(-330,-210,660,420,10,'#f7f1e2',7,soft=False);g.tx('BÁO GAME',0,-140,64,'#2a2030');g.ln([(-300,-112),(300,-112)],'#2a2030',5)
    g.tx(head_,0,-30,72,'#d8263c',F1,maxw=600);g.tx(sub,0,34,42,'#2a2030',F2,maxw=600)
    for i in range(4):g.c.rectangle(-290,76+i*28,[580,520,560,360][i],12);g.col('#bdb39c');g.c.fill()
    g.pop()
def teo(g,x,y,s,o=0,t=0,**k):
    k.setdefault('bl',1 if (t%2.9)<.12 else 0);person(g,x,y,s,o,helmet=False,**k)
