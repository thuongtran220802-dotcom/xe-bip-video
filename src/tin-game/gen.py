"""Bộ dựng cảnh theo dữ liệu: mỗi cảnh = nền + đạo cụ có chuyển động + nhân vật đang nói + chữ lớn. Dùng cho sc_<ep>.py"""
from rb16 import *

def pp(t,dl=0,sp=.3):return back((t-dl)/sp) if t>dl else 0

def bgx(g,t,b):
    a=b.split(':')
    if a[0]=='sun':sun(g,t,a[1],a[2])
    elif a[0]=='world':world(g,t)
    elif a[0]=='dusk':world(g,t,0,1)
    elif a[0]=='room':room(g,t)
    elif a[0]=='grad':bgl(g,(0,a[1]),(1,a[2]))
    elif a[0]=='night':
        bgl(g,(0,'#0c1240'),(1,'#2a1a6a'));r=random.Random(4)
        for i in range(60):g.ell(r.random()*W,r.random()*700,3,3,'#ffffff',0,soft=False,al=.4+.5*sin(t*3+i))
    elif a[0]=='ground':
        bgl(g,(0,a[1]),(1,a[2]));g.c.rectangle(0,840,W,240);g.col('#8a7a80');g.c.fill()

def check(g,x,y,s,c='#ffffff',w=22):g.ln([(x-45*s,y),(x-10*s,y+38*s),(x+55*s,y-40*s)],c,w*s,0)
def cross(g,x,y,s,c='#ffffff',w=22):g.ln([(x-40*s,y-40*s),(x+40*s,y+40*s)],c,w*s,0);g.ln([(x+40*s,y-40*s),(x-40*s,y+40*s)],c,w*s,0)

def dis(g):
    g.ln([(-46,-60),(46,-60)],'#1a1420',7);[g.box(sx*24-20,-74,40,28,9,'#1a1420',0) for sx in(-1,1)]
    g.blob([(-34,-40),(0,-48),(34,-40),(50,-28),(20,-32),(0,-36),(-20,-32),(-50,-28)],'#3a2418',3)

def P(g,k,x,y,s,t,**a):
    z=pp(t,a.get('dl',0))
    if k=='coinrain':
        for i in range(16):q=(t*.55+i/16)%1;coin(g,x+((i*211)%700-350)*s,y-380*s+q*760*s,32*s,t+i)
    elif k=='pile':
        m=int(clamp((t-a.get('dl',0))/1.6)*a.get('n',12))
        for i in range(m):g.ell(x+sin(i*2.3)*8*s,y-i*22*s,120*s,30*s,'#ffc62e',6)
        if m:coin(g,x,y-m*22*s-30*s,40*s,t)
    elif k=='bag' and z:
        g.push(x,y,sin(t*3)*.04,s*z);g.blob([(-90,60),(-120,-20),(-60,-90),(-30,-130),(30,-130),(60,-90),(120,-20),(90,60),(0,80)],'#8a6a2a',7);g.box(-40,-150,80,30,10,'#c9a050',5);g.tx('$',0,30,120,'#ffd83a',F3,8);g.pop()
    elif k=='shield' and z:
        g.push(x,y,sin(t*2)*.05,s*z);g.blob([(-110,-100),(0,-130),(110,-100),(100,40),(0,130),(-100,40)],a.get('c','#3a8ae8'),8)
        (check if a.get('m','ok')=='ok' else cross)(g,0,0,1.1);g.pop()
    elif k=='lock' and z:lock(g,x,y,3*s*z,1 if a.get('closed',1) else clamp(t/1.2))
    elif k=='moon':
        g.ell(x,y,100*s,100*s,'#ffe9a0',6);g.ell(x+55*s,y-30*s,92*s,92*s,a.get('bgc','#181550'),0,soft=False)
        for i in range(3):g.tx('z',x+170*s+i*50*s,y-60*s-((t*60+i*40)%130)*s,60*s*(1+i*.3),'#ffffff',F1,6,al='c')
    elif k=='gavel':
        w=abs(sin(t*3));g.box(x-140*s,y+70*s,280*s,56*s,10,'#7a4a2a',7);g.push(x+20*s,y+30*s,-.95*w,s);g.ln([(0,0),(0,-210)],'#a06a3a',24,4);g.box(-90,-290,180,96,18,'#6a3a1a',7);g.pop()
        if w<.12:[star(g,x+cos(i*1.26)*150*s,y+40*s+sin(i*1.26)*90*s,24*s,rot=t*5) for i in range(5)]
    elif k=='court' and z:
        g.push(x,y,0,s*z);g.poly([(-300,-80),(0,-270),(300,-80)],'#e8e0d0',7)
        for i in range(5):g.box(-250+i*125,-80,70,300,10,'#f4efe4',6)
        g.box(-320,220,640,50,10,'#d8d0c0',6);g.ell(0,-150,34,34,a.get('c','#d8263c'),5);g.pop()
    elif k=='scale':
        tl=a.get('tilt',sin(t*2)*.18);g.poly([(x-70*s,y+190*s),(x+70*s,y+190*s),(x,y-120*s)],'#6a5a7a',6);g.push(x,y-120*s,tl,s);g.ln([(-250,0),(250,0)],'#8a6a2a',18,4)
        for sx,lt,c in((-1,a.get('lt',''),'#4fb0ff'),(1,a.get('rt',''),'#ff5a6a')):
            g.push(sx*250,0,-tl,1);g.ln([(0,0),(-60,110)],'#8a6a2a',6);g.ln([(0,0),(60,110)],'#8a6a2a',6);g.box(-90,108,180,26,12,c,5);g.tx(lt if sx<0 else a.get('rt',''),0,70,40,'#fff',F1,6);g.pop()
        g.pop()
    elif k=='cal' and z:
        g.push(x,y,a.get('rot',0),s*z);g.box(-150,-170,300,340,24,'#ffffff',8);g.box(-150,-170,300,90,24,'#e8263c',8);g.tx(a.get('m',''),0,-100,52,'#fff',F1);g.tx(a.get('dd',''),0,64,150,'#2a2040',F3);g.pop()
    elif k=='phone' and z:
        def fn():
            for i,(m,c) in enumerate(a.get('msgs',[])):
                if t>.3+i*.7:
                    w=pp(t,.3+i*.7);g.box(-130,-250+i*150,260*w,120,22,c,5)
                    if w>.9:g.tx(m,0,-250+i*150+75,34,'#fff',F1,0,maxw=240)
        phone(g,x,y,s*z,a.get('rot',0)+sin(t*3)*.02,fn)
    elif k=='doc' and z:
        paper(g,x,y,s*z,a.get('rot',.04),a.get('h',''),a.get('sub',''))
        if a.get('stamp') and t>a.get('sd',1.0):pill(g,a['stamp'],x+170*s,y+170*s,a.get('sc','#e8263c'),t-a.get('sd',1.0),64*s+10,rot=.2)
    elif k=='mag':
        mx=x+cos(t*1.6)*170*s;my=y+sin(t*2.1)*70*s;g.ln([(mx+96*s,my+96*s),(mx+210*s,my+210*s)],'#8a5230',34*s,6);g.ell(mx,my,136*s,136*s,'#ffffff',0,soft=False,al=.35)
        g.c.new_path();g.c.arc(mx,my,136*s,0,2*pi);g.col('#5a3a70');g.c.set_line_width(20*s);g.c.stroke()
    elif k=='bell' and z:
        g.push(x,y-120*s,sin(t*14)*.22*max(0,1-t*.25),s*z);g.blob([(-110,150),(-90,40),(-50,-60),(0,-100),(50,-60),(90,40),(110,150)],'#ffc62e',7);g.ell(0,170,24,24,'#a86a00',4);g.pop()
    elif k=='clock' and z:
        g.push(x,y,0,s*z);g.ell(0,0,170,170,'#ffffff',12)
        for i in range(12):g.ln([(cos(i*pi/6)*140,sin(i*pi/6)*140),(cos(i*pi/6)*158,sin(i*pi/6)*158)],'#2a2040',8)
        a1=-pi/2+t*a.get('sp',3);g.ln([(0,0),(cos(a1)*120,sin(a1)*120)],'#2a2040',12);g.ln([(0,0),(cos(a1/12)*80,sin(a1/12)*80)],'#e8263c',14);g.ell(0,0,14,14,'#2a2040',0);g.pop()
    elif k=='bubbles':
        for i,(m,bx,by,bw) in enumerate(a.get('b',[])):
            w=pp(t,.2+i*.6)
            if w:bubble(g,bx,by,bw,150,w,(-90 if bx<960 else 90,170));g.tx(m,0,18,46,'#3a2a5a',F1,0,maxw=bw-50);g.pop()
    elif k=='kid':jelly(g,x,y,s,a.get('c','#4fc3ff'),t,a.get('mood','smile'),arm=1,seed=a.get('sd',0),**({'hat':dis} if a.get('dis') else {}))
    elif k=='crowd':
        for i in range(a.get('n',5)):jelly(g,x+i*a.get('gap',130)*s,y-abs(sin(t*6+i*1.7))*16,s,JC[i%6],t,a.get('mood','smile'),seed=i,arm=1)
    elif k=='warn' and z:
        g.push(x,y,sin(t*10)*.04,s*z*(1+.05*sin(t*8)));g.poly([(-150,110),(0,-150),(150,110)],'#ffc62e',9);g.tx('!',0,86,170,'#3a2a1a',F3);g.pop()
    elif k=='list':
        for i,(m,c) in enumerate(a.get('items',[])):
            f=pp(t,a.get('dl',.2)+i*a.get('gap',.55));yy=y+i*110*s
            if f:
                g.push(x,yy,0,f);g.box(-330*s,-45*s,660*s,90*s,22,'#ffffff',6);g.ell(-280*s,0,28*s,28*s,c,5);check(g,-280*s,0,.45*s,'#fff',9) if c!='#e8263c' else cross(g,-280*s,0,.4*s,'#fff',9);g.tx(m,40*s,12*s,40*s,'#2a2040',F1,0,maxw=560*s);g.pop()
    elif k=='num':
        q=ease((t-a.get('dl',0))/a.get('du',1.4));v=a.get('a',0)+(a.get('b',100)-a.get('a',0))*q
        if z:g.push(x,y,0,z);g.tx(f"{v:.0f}{a.get('u','')}".replace('.',','),0,0,a.get('size',200)*s,a.get('c','#ffd83a'),F1,16);g.pop()
    elif k=='arrow' and z:arrow(g,x,y+sin(t*5)*14,s*z,a.get('up',True),a.get('c','#3fd07a'))
    elif k=='hook':
        g.ln([(x,y-500),(x,y+40)],'#ffffff',5);g.c.new_path();g.c.arc(x-22*s,y+40,22*s,0,pi);g.col('#c3cad6');g.c.set_line_width(8);g.c.stroke()
        q=(t*.5)%1;fx_=x-300*s+q*600*s;g.push(fx_,y+110+sin(t*6)*12,0,s);g.blob([(-70,0),(0,-40),(70,-8),(110,-40),(110,40),(70,8),(0,40)],a.get('c','#ff9a2e'),6);g.ell(-40,-6,7,7,'#2a1c44',0);g.pop()
    elif k=='flags':
        for i,(m,c) in enumerate(a.get('f',[])):
            w=pp(t,.1+i*.3);fx_=x+i*250*s
            if w:g.ln([(fx_,y+260*s),(fx_,y-120*s)],'#7a6a5a',10,3);g.blob([(fx_,y-120*s),(fx_+190*s,y-90*s+sin(t*6+i)*14*s),(fx_+180*s,y+30*s+sin(t*6+i)*14*s),(fx_,y+20*s)],c,6);g.tx(m,fx_+92*s,y-30*s,56*s,'#fff',F1,5)
    elif k=='sieve' and z:
        g.push(x,y,0,s);g.blob([(-190,0),(190,0),(150,150),(0,190),(-150,150)],'#8a93a8',8)
        for i in range(7):g.ell(-110+i*37,60+(i%2)*40,9,9,'#2a2040',0,soft=False)
        for i in range(6):
            q=(t*.7+i/6)%1;g.ell(-120+i*48,-260+q*640,20,20,'#ff5a6a',4)
        g.pop()
    elif k=='steps':
        n=a.get('n',5)
        for i in range(n):w=pp(t,.1+i*.25);g.box(x+i*140*s,y-i*70*s+(1-w)*300,150*s,(i+1)*70*s+30,10,JC[i%6],6);w and g.tx(str(i+1),x+i*140*s+75*s,y-i*70*s+55*s,60*s,'#fff',F1,6)
        q=ease((t-.3)/(a.get('du',2.5)));jelly(g,x+q*(n-1)*140*s+70*s,y-q*(n-1)*70*s,.7*s,'#ff7a90',t,'n',arm=1)
    elif k=='popcorn' and z:
        g.push(x,y,0,s*z);g.box(-110,-20,220,200,16,'#ffffff',7)
        for i in range(4):g.box(-110+i*55,-20,28,200,0,'#e8263c',0)
        for i in range(9):g.ell(-80+i*20,-40-(i%3)*20-abs(sin(t*6+i))*10,30,26,'#fff3c0',5)
        g.pop()
    elif k=='boxes':
        for i in range(3):
            w=pp(t,i*.35)
            if w:
                c=['#ff5a7a','#4fb0ff','#ffb52e'][i];g.push(x+i*330*s,y,sin(t*20+i)*.03*(i==2 and t>1.7),w*s);g.shadow(0,170,200,24);g.box(-130,-70,260,220,22,c,8);g.box(-150,-120,300,64,16,li(c,.25),8);g.box(-24,-120,48,270,4,'#ffffff',0);g.tx('?',0,80,180,'#fff',F3,10);g.pop()
    elif k=='zzz':
        for i in range(3):g.tx('?',x+i*100*s,y-18*sin(t*5+i)*s,120*s,'#fff',F1,12)
    elif k=='stars':
        for i in range(a.get('n',9)):star(g,x+cos(i+t*2)*(300*s+i*14),y+sin(i*1.7+t*2)*280*s,26*s,rot=t*3)
    elif k=='pill' and z:pill(g,a['txt'],x,y,a.get('c','#e8263c'),t-a.get('dl',0),a.get('size',72),rot=a.get('rot',-.02))
    elif k=='big':big(g,a['txt'],x,y,a.get('size',100),t-a.get('dl',0),a.get('c','#ffd83a'),a.get('ol',13),a.get('w',1500),rot=a.get('rot',0))
    elif k=='door':door(g,x,y,300*s,400*s,a.get('q',0) if 'q' in a else ease((t-.4)/.5),a.get('name',''),a.get('c','#3a6ad8'),t,a.get('sub'))
    elif k=='check' and z:
        g.push(x,y,0,s*z);g.ell(0,0,120,120,'#1fae5a',8);check(g,0,0,1.6);g.pop()
    elif k=='cross' and z:
        g.push(x,y,0,s*z);g.ell(0,0,120,120,'#e8263c',8);cross(g,0,0,1.8);g.pop()
    elif k=='bars':
        for i,(h,c,l) in enumerate(a.get('v',[])):
            q=ease((t-.2-i*.4)/.8);hh=h*q;g.box(x+i*230*s,y-hh*s,170*s,hh*s,14,c,7);g.tx(l,x+i*230*s+85*s,y+46*s,38*s,'#fff',F1,5)

def body(g,t,S,s):
    for p in s.get('props',[]):
        k,x,y,sc=p[:4];P(g,k,x,y,sc,t,**(p[4] if len(p)>4 else {}))

def spk(g,who,t,o,mood,x=430):
    bl=1 if t%3.1<.12 else 0
    if who=='teo':teo(g,x,1040,1.5,o,t,mood=mood,lk=(.9,-.1),rh=(170,-60+sin(t*7)*14),lh=(-80,30))
    elif who=='nu':person(g,x,1040,1.5,o,who='nu',helmet=False,shirt='#ff4f8f',mood=mood,lk=(.8,-.1),bl=bl,lh=(-70,34),rh=(160,-70+sin(t*6)*12))
    else:pad(g,x,700,1.3,o,mood,(.9,-.1),t,la=(-200,40),ra=(200,-70+sin(t*6)*20))

def make(SC,WHO):
    def draw(g,n,t,d,T,o):
        s=SC[n];who=WHO[n];mood=s.get('mood','n')
        if s.get('lay')=='st' and who=='nu':
            def fn():body(g,t,SC,s);hd=s.get('head');hd and big(g,hd[0],hd[3] if len(hd)>3 else 540,hd[4] if len(hd)>4 else 110,hd[2] if len(hd)>2 else 80,t-.2,hd[1],12,950)
            studio(g,t,o('nu'),fn,mood,(.8,-.1),1);return
        if 'myst' in s:mystery(g,t,*s['myst'])
        else:bgx(g,t,s.get('bg','sun:#2a2f8a:#3a42ae'))
        body(g,t,SC,s)
        for e in s.get('chars',[]):
            nm,ex,ey,esc,em=e;ex_=ex
            if nm=='teo':teo(g,ex,ey,esc,0,t,mood=em,lk=(-.8,0),rh=(150,-50),lh=(-60,20))
            elif nm=='nu':person(g,ex,ey,esc,0,who='nu',helmet=False,shirt='#ff4f8f',mood=em,lk=(-.8,0),lh=(-70,34),rh=(70,34))
            elif nm=='bam':pad(g,ex,ey,esc,0,em,(-.9,0),t,la=(-170,40),ra=(170,40))
            elif nm=='jelly':jelly(g,ex,ey,esc,JC[int(ex)%6],t,em,arm=1,seed=int(ex))
        if not s.get('nospk'):spk(g,who,t,o(who),mood,s.get('sx',430))
        hd=s.get('head')
        if hd:big(g,hd[0],hd[3] if len(hd)>3 else 1250,hd[4] if len(hd)>4 else 190,hd[2] if len(hd)>2 else 90,t-.2,hd[1],13,hd[5] if len(hd)>5 else 1000)
    return draw

def sfx_make(SC):
    def sfx(s):
        A=s.A
        for n,sp in SC.items():
            if n not in s.at:continue
            A(n,.05,s.pop(),.25);ks=[p[0] for p in sp.get('props',[])]
            if 'coinrain' in ks:[A(n,.2+k*.22,s.coin(),.1) for k in range(8)]
            if 'gavel' in ks:[A(n,k*1.05,s.thud(),.4) for k in range(3)]
            if 'doc' in ks:A(n,1.0,s.thud(),.4)
            if 'warn' in ks:A(n,.3,s.buzz(.4,120),.2)
            if 'check' in ks:A(n,.3,s.ding(1568),.2)
            if 'cross' in ks:A(n,.3,s.buzz(.35,110),.25)
            if 'bell' in ks:[A(n,.2+k*.35,s.ding(1760,.4),.12) for k in range(4)]
            if n.startswith('m') and len(n)==2:A(n,.05,s.buzz(.5,60),.2);A(n,.8,s.up(),.25)
            if 'pile' in ks:[A(n,.2+k*.13,s.coin(),.08) for k in range(10)]
    return sfx
