import cairocffi as C, math, numpy as np, random
from math import sin,cos,pi
W,H=1080,1920
F1='Fira Sans Black';F2='Fira Sans ExtraBold';F3='Anton'
def hx(s,a=1):
    if not isinstance(s,str):return tuple(s)+((a,) if len(s)==3 else ())
    s=s.lstrip('#');s=s if len(s)==6 else ''.join(q*2 for q in s);return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def mix(a,b,k):
    a,b=hx(a),hx(b);return tuple(p+(q-p)*k for p,q in zip(a,b))
def li(c,k):return mix(c,'#ffffff',k)
def dk(c,k):return mix(c,'#140a28',k)
def clamp(x,a=0,b=1):return max(a,min(b,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def back(x):
    x=clamp(x);s=1.9;x-=1;return x*x*((s+1)*x+s)+1
def seg(t,a,b):return clamp((t-a)/(b-a))
class G:
    def __init__(s,surf):s.c=C.Context(surf);s.c.set_line_cap(1);s.c.set_line_join(1)
    def push(s,x=0,y=0,r=0,k=1,ky=None):
        s.c.save();s.c.translate(x,y);s.c.rotate(r);k=k or 1e-4;s.c.scale(k,(ky if ky else k))
    def pop(s):s.c.restore()
    def col(s,c,a=1):s.c.set_source_rgba(*hx(c,a))
    def lin(s,x0,y0,x1,y1,*st):
        g=C.LinearGradient(x0,y0,x1,y1)
        for o,c in st:g.add_color_stop_rgba(o,*hx(c))
        s.c.set_source(g)
    def rad(s,x,y,r,*st,fx=0,fy=0):
        g=C.RadialGradient(x+fx,y+fy,0,x,y,r)
        for o,c in st:g.add_color_stop_rgba(o,*hx(c))
        s.c.set_source(g)
    def fin(s,c,ol=5,box=None,soft=True):
        x0,y0,x1,y1=box or s.c.path_extents()
        if soft:s.lin(x0+(x1-x0)*.25,y0,x0+(x1-x0)*.6,y1,(0,li(c,.33)),(.45,c),(1,dk(c,.2)))
        else:s.col(c)
        if ol:
            s.c.fill_preserve();s.col(dk(c,.62));s.c.set_line_width(ol);s.c.stroke()
        else:s.c.fill()
    def poly(s,p,c,ol=5,soft=True):
        s.c.new_path();s.c.move_to(*p[0]);[s.c.line_to(*q) for q in p[1:]];s.c.close_path();s.fin(c,ol,soft=soft)
    def blob(s,p,c,ol=5,soft=True):  # đường cong kín trơn
        n=len(p);s.c.new_path();s.c.move_to(*p[0])
        for i in range(n):
            a,b,d,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
            s.c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        s.c.close_path();s.fin(c,ol,soft=soft)
    def rr(s,x,y,w,h,r):
        r=min(r,w/2,h/2);c=s.c;c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
    def box(s,x,y,w,h,r,c,ol=5,soft=True):s.rr(x,y,w,h,r);s.fin(c,ol,soft=soft)
    def ell(s,x,y,a,b,c,ol=5,soft=True,al=1):
        s.c.save();s.c.translate(x,y);s.c.scale(a,b);s.c.new_path();s.c.arc(0,0,1,0,2*pi);
        if soft:s.rad(0,0,1.25,(0,li(c,.45)),(.45,c),(1,dk(c,.4)),fx=-.35,fy=-.45)
        else:s.col(c,al)
        s.c.fill_preserve();s.c.restore()
        if ol:s.col(dk(c,.62));s.c.set_line_width(ol);s.c.stroke()
        else:s.c.new_path()
    def glow(s,x,y,r,c,a=.6):
        s.rad(x,y,r,(0,hx(c,a)),(.4,hx(c,a*.4)),(1,hx(c,0)));s.c.arc(x,y,r,0,2*pi);s.c.fill()
    def ln(s,p,c,w,ol=0):
        def path():
            s.c.new_path();s.c.move_to(*p[0])
            if len(p)==3:s.c.curve_to(p[0][0]+(p[1][0]-p[0][0])*.75,p[0][1]+(p[1][1]-p[0][1])*.75,p[2][0]+(p[1][0]-p[2][0])*.75,p[2][1]+(p[1][1]-p[2][1])*.75,*p[2])
            else:[s.c.line_to(*q) for q in p[1:]]
        if ol:path();s.col(dk(c,.62));s.c.set_line_width(w+2*ol);s.c.stroke()
        path();s.col(c);s.c.set_line_width(w);s.c.stroke()
        if ol and w>18:
            s.c.save();s.c.translate(-w*.14,-w*.14);path();s.col(li(c,.3));s.c.set_line_width(w*.3);s.c.stroke();s.c.restore()
    def tw(s,t,size,f=F1):s.c.select_font_face(f);s.c.set_font_size(size);return s.c.text_extents(t)[4]
    def tx(s,t,x,y,size,c='#fff',f=F1,ol=0,oc='#1b1033',al='c',maxw=None):
        w=s.tw(t,size,f)
        if maxw and w>maxw:size*=maxw/w;w=s.tw(t,size,f)
        if al=='c':x-=w/2
        elif al=='r':x-=w
        s.c.new_path();s.c.move_to(x,y);s.c.text_path(t)
        if ol:s.col(oc);s.c.set_line_width(ol*2);s.c.stroke_preserve()
        s.col(c);s.c.fill();return w
    def shadow(s,x,y,a,b,al=.3):
        s.c.save();s.c.translate(x,y);s.c.scale(a,b);s.rad(0,0,1,(0,(0,0,0,al)),(.6,(0,0,0,al*.7)),(1,(0,0,0,0)));s.c.arc(0,0,1,0,2*pi);s.c.fill();s.c.restore()
def eye(g,x,y,r,lk=(0,0),blink=0,lid=0,mood='n',c='#3b2314'):
    if mood=='happy' :
        g.c.new_path();g.c.arc(x,y+r*.35,r*.8,pi*1.1,pi*1.9);g.col('#2a1530');g.c.set_line_width(r*.3);g.c.stroke();return
    if blink>.5:g.ln([(x-r*.8,y),(x,y+r*.35),(x+r*.8,y)],'#2a1530',r*.24);return
    g.ell(x,y,r*.92,r*1.08,'#ffffff',4,soft=False)
    if mood=='dizzy':
        g.c.new_path()
        for i in range(40):
            a=i*.42+lk[0]*6;q=r*.75*i/40;(g.c.move_to if i==0 else g.c.line_to)(x+cos(a)*q,y+sin(a)*q)
        g.col('#5a2a80');g.c.set_line_width(r*.13);g.c.stroke()
    else:
        k=.36 if mood=='shock' else .56
        px,py=x+lk[0]*r*.36,y+lk[1]*r*.4;g.ell(px,py,r*k,r*k*1.1,c,0);g.ell(px,py,r*k*.55,r*k*.6,'#120818',0,soft=False);g.ell(px-r*.17,py-r*.2,r*.17,r*.17,'#ffffff',0,soft=False)
    if lid>0:
        g.c.save();g.c.translate(x,y);g.c.scale(r*.97,r*1.12);g.c.arc(0,0,1,0,2*pi);g.c.restore();g.c.save();g.c.clip();g.c.rectangle(x-r*1.2,y-r*1.2,r*2.4,r*2.3*lid);g.col('#d99a72' if lid<2 else '#444');g.c.fill();g.c.restore()
        yy=y-r*1.2+r*2.3*lid;g.ln([(x-r*.85,yy),(x+r*.85,yy)],'#3a1c22',r*.12)
def mouth(g,x,y,w,op,mood='n',lip=None):
    o=clamp(op)
    if lip and o<.1 and mood=='smile':g.ln([(x-w*.5,y-w*.14),(x,y+w*.32),(x+w*.5,y-w*.14)],lip,max(8,w*.16),2);return
    if lip and o<.1:g.ell(x,y,w*.55,w*.2,lip,3);g.ln([(x-w*.45,y),(x,y+w*.07),(x+w*.45,y)],'#7a1030',4);return
    if o<.1:
        k={'n':.28,'smile':.6,'sad':-.45,'shock':0}.get(mood,.25)*w
        if mood=='shock':g.ell(x,y+4,w*.28,w*.36,'#5a1020',4,soft=False);return
        g.ln([(x-w*.5,y-k*.35),(x,y+k),(x+w*.5,y-k*.35)],'#4a1420',max(5,w*.1));return
    h=w*(.2+.55*o);ww=w*(.62-.1*o)
    if mood=='sad':ww*=.85
    if lip:g.ell(x,y,ww+w*.1,h*.62+w*.1,lip,3)
    g.c.save();g.c.translate(x,y);g.c.scale(ww,h*.62);g.c.new_path();g.c.arc(0,0,1,0,2*pi);g.c.restore()
    g.col('#5a1020');g.c.fill_preserve();g.c.save();g.c.clip();g.ell(x,y+h*.5,ww*.7,h*.38,'#f0627a',0,soft=False);g.c.rectangle(x-ww*.7,y-h*.7,ww*1.4,h*.28);g.col('#fff');g.c.fill();g.c.restore()
SK='#f2b48a'
def head(g,x,y,s,o,lk=(0,0),mood='n',bl=0,who='teo',rot=0,helmet=True,blush=.25,sweat=0,lid=0,cheek=0):
    """đầu nhân vật, bán kính ~100"""
    g.push(x,y,rot,s)
    girl=who=='nu';hel='#ffcf2e' if not girl else '#ff8fc0';hair='#2b1a22'
    if girl:g.blob([(-70,-10),(-120,40),(-135,130),(-105,190),(-70,140),(-60,60)],hair,5)
    g.ell(-98,14,20,27,SK,5);g.ell(98,14,20,27,SK,5)
    g.blob([(-97,-20),(-60,-92),(0,-104),(60,-92),(97,-20),(88+cheek*22,46),(50+cheek*8,90),(0,102),(-50-cheek*8,90),(-88-cheek*22,46)],SK,5)
    if blush:g.glow(-58,40,34,'#ff4a5a',blush*1.6);g.glow(60,40,34,'#ff4a5a',blush*1.6);
    if mood in('dizzy',):g.glow(8,26,30,'#ff3a4a',.7)
    if not helmet or girl:
        g.blob([(-100,-14),(-92,-80),(-40,-122),(30,-124),(88,-86),(102,-14),(78,-52),(30,-66),(-10,-52),(-50,-66),(-80,-44)],hair,5)
        if not girl:[g.ln([(i*18,-112),(i*18+8,-138+abs(i)*5),(i*18+20,-144+abs(i)*8)],hair,12) for i in(-1,0,1)]
    m='happy' if mood=='smile' and o<.1 and lk==(0,0) else mood
    for sx in(-1,1):eye(g,sx*38+6,-8,29 if mood!='shock' else 35,lk,bl,lid,m)
    by=-50 if mood!='shock' else -62;t={'sad':-.3,'angry':.3,'n':.02,'sly':.2}.get(mood,0)
    if not girl:
        for sx in(-1,1):g.ln([(sx*38+6-22,by+sx*t*22),(sx*38+6+22,by-sx*t*22)],'#3a2018',11)
    else:
        for sx in(-1,1):
            g.ln([(sx*38+6-18,by+2),(sx*38+6,by-7),(sx*38+6+18,by+2)],'#3a2018',6);g.ln([(sx*38+6+sx*24,-24),(sx*38+6+sx*38,-36)],'#2a1530',6)
    g.ell(8,24,13,10,dk(SK,.1),0);mouth(g,6,58,56,o,'smile' if mood=='smile' else mood,'#e8476a' if girl else None)
    if helmet:
        g.blob([(-112,-26),(-108,-90),(-60,-142),(0,-155),(60,-142),(108,-90),(114,-26),(60,-46),(0,-52),(-60,-46)],hel,6)
        g.c.save();g.blob([(-20,-153),(0,-155),(20,-153),(24,-100),(20,-50),(-20,-50),(-24,-100)],'#ffffff' if girl else '#e8453c',0);g.c.restore()
        g.ell(-55,-108,26,12,'#ffffff',0,soft=False,al=.55)
        g.blob([(40,-50),(118,-34),(142,-18),(112,-14),(50,-34)],dk(hel,.15),4)
        g.ln([(-90,-24),(-82,60),(-26,100)],'#33343f',8);g.ln([(94,-20),(84,62),(26,100)],'#33343f',8);g.box(-14,92,28,16,5,'#22242c',0)
    if sweat:
        for i in range(3):
            q=(sweat*1.4+i*.33)%1;g.ell(112+i*8-10,-30+q*110,8,13,'#6fc8ff',3)
    g.pop()
def hand(g,x,y,r=22):g.ell(x,y,r,r,SK,4)
def limb(g,a,b,bend,c,w=34):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy)or 1
    g.ln([a,(mx-dy/n*bend,my+dx/n*bend),b],c,w,4)
def shoe(g,x,y,r=0):  # dép tổ ong
    g.push(x,y,r);g.box(-34,-6,78,20,10,'#f3e3b0',4);g.blob([(-6,-8),(14,-30),(36,-24),(42,-6)],'#e8cf86',4)
    for i in range(3):g.ell(10+i*10,-16+i*2,3,3,'#8a7030',0,soft=False)
    g.pop()
def person(g,x,y,s,o=0,lh=(-95,60),rh=(95,60),walk=None,who='teo',lean=0,flip=1,shirt=None,seat=False,**k):
    """đứng, gốc (x,y)=mặt đất. tay tính từ ngực"""
    g.push(x,y,0,s*flip,s);shirt=shirt or('#2f9be8' if who=='teo' else '#ff7fae');pants='#3a4a80' if who=='teo' else '#f5f0ff'
    a=sin(walk)*46 if walk is not None else 0;b=max(0,cos(walk))*26 if walk is not None else 0;b2=max(0,-cos(walk))*26 if walk is not None else 0
    limb(g,(-26,-150),(-34+a,-14-b),-8,pants,40);shoe(g,-34+a,-8-b)
    limb(g,(26,-150),(34-a,-14-b2),-8,pants,40);shoe(g,34-a,-8-b2)
    g.c.translate(0,-150);g.c.rotate(lean);bo=abs(sin(walk))*8 if walk is not None else 0;g.c.translate(0,-bo)
    limb(g,(-50,-120),(lh[0],lh[1]-100),14,shirt if who=='teo' else SK,30);hand(g,lh[0],lh[1]-100)
    g.blob([(-62,-130),(0,-146),(62,-130),(66,-40),(58,18),(0,26),(-58,18),(-66,-40)],shirt,5)
    if who=='teo':g.poly([(0,-108),(9,-84),(34,-84),(14,-68),(22,-44),(0,-59),(-22,-44),(-14,-68),(-34,-84),(-9,-84)],'#ffd83a',0,soft=False)
    else:g.c.save();[g.ell(i*32,-70+(i%2)*34,10,10,'#ffffff',0,soft=False) for i in(-1,0,1)];g.c.restore()
    head(g,0,-226,1,o,who=who,**k)
    limb(g,(50,-120),(rh[0],rh[1]-100),-14,li(shirt,.08) if who=='teo' else SK,30);hand(g,rh[0],rh[1]-100)
    g.pop()
def wheel(g,x,y,r,a):
    g.ell(x,y,r,r,'#2b2c36',5);g.ell(x,y,r*.62,r*.62,'#c9d2de',4)
    for i in range(5):g.ln([(x,y),(x+cos(a+i*1.2566)*r*.56,y+sin(a+i*1.2566)*r*.56)],'#7d8797',7)
    g.ell(x,y,r*.18,r*.18,'#eef2f7',3)
def bike(g,x,y,s,a=0,col='#e8453c',face=None,rider=None,tilt=0,light=0,squash=0):
    """xe tay ga nhìn ngang, quay phải. gốc = mặt đất giữa xe. face=dict(o,mood,lk,bl) nếu xe biết nói"""
    g.shadow(x,y+4,310*s,34*s);g.push(x,y,tilt,s,s*(1-squash))
    if light:
        g.c.new_path();g.c.move_to(250,-330);g.c.line_to(760,-460);g.c.line_to(760,-60);g.c.close_path();g.lin(250,0,760,0,(0,hx('#fff3b0',.55*light)),(1,hx('#fff3b0',0)));g.c.fill()
    g.ln([(168,-300),(214,-80)],'#aab4c4',20,4);wheel(g,214,-78,78,a);wheel(g,-196,-78,78,a)
    g.ln([(-300,-70),(-160,-92)],'#8d96a5',30,5);g.ell(-304,-69,9,14,'#3b3d48',3)
    g.blob([(-292,-222),(-250,-262),(-120,-256),(-40,-206),(-20,-120),(90,-104),(120,-150),(142,-300),(180,-316),(204,-220),(196,-130),(140,-62),(20,-56),(-90,-66),(-120,-140),(-200,-168),(-282,-176)],col,6)
    g.blob([(-262,-222),(-180,-238),(-90,-216),(-60,-176),(-150,-196),(-250,-196)],li(col,.4),0)
    g.blob([(150,-150),(214,-178),(286,-128),(300,-96),(256,-132),(200,-150)],col,5)
    g.blob([(-296,-262),(-200,-292),(-80,-282),(-30,-256),(-46,-232),(-150,-236),(-280,-238)],'#3a2c38',5)
    g.ell(-296,-206,14,20,'#ff5a3c',4)
    if not face:
        g.ln([(166,-300),(150,-372)],'#5a6070',18,4);g.ln([(150,-372),(100,-392)],'#33343f',22,4)
        g.blob([(140,-398),(196,-402),(224,-360),(200,-318),(146,-322)],col,5);g.ell(212,-360,16,28,'#fff6c8',4)
        g.ln([(150,-396),(142,-452)],'#7d8797',7);g.ell(138,-462,26,18,'#a9c4dc',5)
    if rider:rider()
    if face:
        o,mood=face.get('o',0),face.get('mood','n');g.push(178,-372,face.get('rot',0))
        for sx in(-1,1):g.ln([(sx*84,-30),(sx*150,-62)],'#33343f',24,4);g.ln([(sx*70,-80),(sx*96,-136)],'#7d8797',8);g.ell(sx*100,-150,34,24,'#a9c4dc',5)
        g.blob([(-104,-30),(-76,-96),(0,-118),(76,-96),(104,-30),(88,52),(0,96),(-88,52)],col,6);g.ell(-46,-84,30,10,'#ffffff',0,soft=False,al=.5)
        for sx in(-1,1):eye(g,sx*42,-26,37,face.get('lk',(0,0)),face.get('bl',0),face.get('lid',0),'happy' if mood=='smile' and o<.1 else mood,'#2f6ea8')
        t={'angry':.35,'sad':-.35}.get(mood,0)
        for sx in(-1,1):g.ln([(sx*42-28,-78+sx*t*30),(sx*42+28,-78-sx*t*30)],dk(col,.6),13)
        mouth(g,0,44,74,o,mood);g.pop()
    g.pop()
def rider(g,o=0,who='teo',lean=0,rh=None,col=None,**k):
    """ngồi trên xe, toạ độ trong bike"""
    shirt=col or('#2f9be8' if who=='teo' else '#ff7fae');pants='#3a4a80' if who=='teo' else '#f5f0ff'
    def f():
        g.push(-120,-262,lean)
        limb(g,(14,-14),(150,30),-10,pants,44);limb(g,(150,30),(150,136),6,pants,38);shoe(g,152,142)
        g.blob([(-58,-150),(0,-168),(58,-150),(64,-50),(56,8),(0,16),(-56,8),(-62,-50)],shirt,5)
        if who=='teo':g.poly([(0,-128),(9,-104),(34,-104),(14,-88),(22,-64),(0,-79),(-22,-64),(-14,-88),(-34,-104),(-9,-104)],'#ffd83a',0,soft=False)
        head(g,8,-246,1,o,who=who,**k)
        h=rh or(238,-122);limb(g,(40,-132),h,-24,li(shirt,.1) if who=='teo' else SK,32);hand(g,*h);g.pop()
    return f
def lamp(g,x,y,s,on,o=0,mood='n',lk=(0,0),bl=0,rot=0,la=None,ra=None,num=None,pole=900,t=0):
    """Cô Đèn. gốc = giữa mặt"""
    g.push(x,y,0,s);g.box(-22,560,44,pole,8,'#7d8797',5);g.push(0,560,rot);g.c.translate(0,-560)
    H_='#2f3b52';la=la or(-190,300);ra=ra or(190,300)
    limb(g,(-110,190),la,26,'#46587a',26);hand2=lambda p:(g.ell(p[0],p[1],27,27,'#ffffff',4),[g.ln([(p[0]+dx*.6,p[1]-12),(p[0]+dx,p[1]-36)],'#ffffff',13,3) for dx in(-14,0,14)])
    limb(g,(110,190),ra,-26,'#46587a',26)
    g.box(-122,-128,244,690,54,H_,7);g.box(-104,-110,208,250,44,'#ffd9b8',5)
    # lô uốn tóc
    for i,(cx,cy) in enumerate([(-92,-140),(-32,-164),(32,-164),(92,-140)]):g.box(cx-32,cy-26,64,52,18,['#ff7fae','#7fd0ff'][i%2],5);[g.ln([(cx-16+j*16,cy-20),(cx-16+j*16,cy+20)],dk(['#ff7fae','#7fd0ff'][i%2],.25),4) for j in range(3)]
    for sx in(-1,1):
        eye(g,sx*46,-8,34,lk,bl,0,'happy' if mood=='smile' and o<.1 else mood)
        g.c.save();g.c.translate(sx*47,-6);g.c.scale(47,43);g.c.arc(0,0,1,0,2*pi);g.c.restore();g.col('#c2185b');g.c.set_line_width(9);g.c.stroke()
        g.ln([(sx*80,-34),(sx*106,-58)],'#c2185b',12)
        t_={'angry':.32,'sad':-.3}.get(mood,0);g.ln([(sx*46-24,-66+sx*t_*26),(sx*46+24,-66-sx*t_*26)],'#5a2f2a',10)
    g.ln([(-6,-8),(6,-8)],'#c2185b',8);g.glow(-70,60,30,'#ff4a5a',.4);g.glow(70,60,30,'#ff4a5a',.4);mouth(g,0,82,84,o,mood,'#e0244f')
    for i in range(7):g.ell(-84+i*28,150+14*sin(i/6*pi),13,13,'#fff4e0',3)
    for i,(n,c) in enumerate((('d','#ff3030'),('v','#ffc21a'),('x','#27d45a'))):
        yy=236+i*118;act=on==n
        g.ell(0,yy,52,52,c if act else dk(c,.72),6)
        if act:g.glow(0,yy,190+14*sin(t*7),c,.7)
        g.c.new_path();g.c.arc(0,yy,56,pi*1.08,pi*1.92);g.col('#18202f');g.c.set_line_width(13);g.c.stroke()
    if num is not None:
        g.box(136,-30,136,120,20,'#161c28',5);g.tx(str(num),204,62,92,{'d':'#ff5050','v':'#ffc21a','x':'#3df07a'}[on],F3)
    hand2(la);hand2(ra);g.pop();g.pop()
def rays(g,t,a,b,cx=540,cy=800):
    g.col(a);g.c.paint()
    for i in range(14):
        q=i*2*pi/14+t*.25;g.c.move_to(cx,cy);g.c.line_to(cx+cos(q)*1700,cy+sin(q)*1700);g.c.line_to(cx+cos(q+.22)*1700,cy+sin(q+.22)*1700);g.c.close_path()
    g.col(b);g.c.fill();g.glow(cx,cy,760,'#ffffff',.45)
def heart(g,x,y,s,c='#ff3b55',ol=5):
    g.push(x,y,0,s);g.c.new_path();g.c.move_to(0,38);g.c.curve_to(-70,-10,-48,-52,-22,-46);g.c.curve_to(-8,-44,0,-30,0,-24);g.c.curve_to(0,-30,8,-44,22,-46);g.c.curve_to(48,-52,70,-10,0,38);g.c.close_path();g.fin(c,ol);
    if ol:g.ell(-22,-26,8,6,'#ffffff',0,soft=False,al=.7)
    g.pop()
def bill(g,x,y,r,s,c='#3fae7a'):
    g.push(x,y,r,s);g.box(-60,-30,120,60,6,c,4);g.ell(0,0,18,18,li(c,.5),3);g.tx('đ',0,11,30,dk(c,.4));g.pop()
def cloud(g,x,y,s,c='#ffffff',a=.9):
    for dx,dy,r in((-60,8,38),(-20,-14,52),(34,-8,46),(72,12,32)):g.ell(x+dx*s,y+dy*s,r*s,r*s,c,0,soft=False,al=a)
def star(g,x,y,r,c='#ffd83a',ol=4,rot=0):
    g.poly([(x+cos(rot-pi/2+i*pi/5)*(r if i%2==0 else r*.45),y+sin(rot-pi/2+i*pi/5)*(r if i%2==0 else r*.45)) for i in range(10)],c,ol)
def bubble(g,x,y,w,h,k=1,tail=(0,0),c='#ffffff'):
    g.push(x,y,0,k)
    if tail!=(0,0):g.poly([(-30,h/2-20),(30,h/2-20),tail],c,6,soft=False)
    g.box(-w/2,-h/2,w,h,44,c,6,soft=False)
    if tail!=(0,0):g.poly([(-24,h/2-14),(24,h/2-14),(tail[0]*.6,h/2-2)],c,0,soft=False)
def tile(w,fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,H);fn(G(s));return s
def scroll(g,s,off,w):
    p=C.SurfacePattern(s);p.set_extend(C.EXTEND_REPEAT);p.set_filter(C.FILTER_BILINEAR)
    m=C.Matrix();m.translate(off%w,0);p.set_matrix(m);g.c.set_source(p);g.c.rectangle(-40,0,W+80,H);g.c.fill()
def house(g,x,w,h,c,base,night,rnd):
    g.box(x,base-h,w,h+20,6,c,4);n=int(h//170)
    for i in range(n):
        yy=base-h+40+i*165
        if i<n-1 or h%170>150:
            for j in range(2):
                on=night and rnd.random()<.6;xx=x+w*.12+j*w*.42
                g.box(xx,yy,w*.33,92,6,'#ffdf8a' if on else('#2c3a66' if night else '#a8dcf2'),4);g.ln([(xx+w*.165,yy),(xx+w*.165,yy+92)],dk(c,.4),4)
            g.box(x+w*.06,yy+98,w*.88,14,3,li(c,.35),3)
    cw=rnd.choice(['#e8453c','#2fa88a','#f29a2e','#5a6ee0']);g.box(x+w*.1,base-118,w*.8,120,4,'#4a3a44' if not night else '#ffcf7a',4)
    m=6
    for i in range(m):g.poly([(x-6+(w+12)*i/m,base-150),(x-6+(w+12)*(i+1)/m,base-150),(x-14+(w+28)*(i+1)/m,base-104),(x-14+(w+28)*i/m,base-104)],cw if i%2 else '#fff6e6',3)
    if rnd.random()<.6:g.box(x+w*.3,base-h-44,w*.3,46,10,'#c9d2de',4)
def tree(g,x,y,s,night=False):
    c='#4aa84a' if not night else '#2a6a58';g.push(x,y,0,s);g.ln([(0,0),(4,-190)],'#8a5a3a',34,4)
    for dx,dy,r in((-70,-220,72),(66,-226,76),(0,-290,92),(-6,-206,76)):g.ell(dx,dy,r,r*.92,c,4)
    g.pop()
GY=1290
class Street:
    def __init__(s,night=False,seed=3):
        s.n=night;r=random.Random(seed)
        def sky(g):
            if night:g.lin(0,0,0,1200,(0,'#151244'),(.6,'#3a2a78'),(1,'#a0508a'))
            else:g.lin(0,0,0,1200,(0,'#3fa9f0'),(.65,'#a6e0fb'),(1,'#fdf2cf'))
            g.c.paint()
            if night:
                for _ in range(70):g.ell(r.random()*W,r.random()*760,2+r.random()*3,2+r.random()*3,'#ffffff',0,soft=False,al=.7)
                g.glow(830,330,260,'#fff0b0',.5);g.ell(830,330,78,78,'#fff3c4',0)
            else:g.glow(190,350,380,'#fff3a0',.9);g.ell(190,350,86,86,'#ffe25a',0)
        s.sky=tile(W,sky)
        def far(g):
            x=0
            while x<1440:
                w=r.choice([120,160,180]);w=min(w,1440-x);h=r.randint(300,560);g.box(x,1120-h,w,h,4,'#3a3478' if night else '#a9d3ea',0,soft=False)
                for a in range(int(w//40)):
                    for b in range(int(h//56)):
                        if r.random()<.45:g.c.rectangle(x+12+a*40,1120-h+18+b*56,18,26);g.col('#ffd98a' if night else '#d8eefa',.8);g.c.fill()
                x+=w
        s.far=tile(1440,far)
        cs=['#f6c95a','#ef8a6a','#7ec8b8','#f2a7bd','#9ab4ee','#c9df83','#e8b98a'] if not night else ['#7a5a9a','#5a6aa8','#8a4a78','#4a7a98','#6a5a88']
        def near(g):
            x=0;i=0
            while x<2160:
                w=r.choice([200,230,250]);w=2160-x if 2160-x-w<180 else w;house(g,x,w,r.randint(420,760),cs[i%len(cs)],1160,night,r);x+=w;i+=1
            g.lin(0,1150,0,1215,(0,li('#c8bfb4',.2) if not night else '#6a6488'),(1,'#a89c90' if not night else '#4a4470'));g.c.rectangle(0,1156,2160,64);g.c.fill()
            for a in range(0,2160,90):g.ln([(a,1158),(a-16,1204)],'#8f857c' if not night else '#3e3862',3)
            g.c.rectangle(0,1204,2160,22);g.col('#e9e2d8' if not night else '#8a84a8');g.c.fill()
            for a in range(0,2160,120):g.c.rectangle(a,1204,60,22);g.col('#d8443a' if not night else '#90405a');g.c.fill()
            for a in(330,1050,1770):tree(g,a,1176,.95,night)
            for a in(0,720,1440,2160):
                g.ln([(a+40,1190),(a+40,560)],'#9a9288' if not night else '#4a4668',24,4);g.ln([(a-20,610),(a+100,610)],'#7a7268' if not night else '#3e3a5a',14,3);g.ell(a+70,662,26,34,'#5a6070',4)
            for a in(-680,40,760,1480):
                for j in range(5):g.ln([(a,590+j*13),(a+360,650+j*24+(j*37%23)),(a+720,590+j*13)],'#2c2a38',4)
        s.near=tile(2160,near)
        def road(g):
            g.lin(0,1226,0,H,(0,'#6b7080' if not night else '#3a3a5c'),(1,'#474b5a' if not night else '#20203c'));g.c.rectangle(0,1226,1080,H);g.c.fill()
            for a in(0,360,720):g.poly([(a+40,1372),(a+230,1372),(a+215,1392),(a+20,1392)],'#fff6da' if not night else '#c8c0d8',0,soft=False)
        s.road=tile(1080,road)
    def draw(s,g,off,t):
        g.c.set_source_surface(s.sky,0,0);g.c.paint()
        for i,(y,k) in enumerate(((250,1.2),(430,.8),(170,.7))):cloud(g,(i*470+t*14-off*.06)%1500-200,y,k,'#ffffff' if not s.n else '#8a78c0',.85 if not s.n else .35)
        scroll(g,s.far,off*.22,1440);scroll(g,s.near,off*.62,2160);scroll(g,s.road,off,1080)
