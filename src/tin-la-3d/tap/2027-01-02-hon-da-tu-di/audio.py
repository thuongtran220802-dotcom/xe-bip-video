exec(open('snd.py').read())
KEY=['h1','h2','h3','a1','a2','a25','a3','b1','b2','c1','c2','d1','d2','e1','e2','e3','g1','z1']
A=sorted(set([0]+[q[0] for q in TR]+[END]));E_=[[a for a in A if SH[i]-1e-6<=a<SH[i+1]-1e-6] for i in range(len(KEY))]
def c(k,i=0):
    g=E_[KEY.index(k)];return g[i] if i<len(g) else SH[KEY.index(k)+1]
# ---- nhạc riêng của tập: kiểu cao bồi miền Viễn Tây: banjo, huýt sáo, kèn môi, trống lóc cóc
def bjo(m,d=.35):
    k=(m,d,'b')
    if k not in PC:PC[k]=pluck(m,d,1.0)
    return PC[k]
def hsao(m,d):t=T(d);f=mid(m)*(1+.012*np.sin(2*np.pi*5.4*t)*np.minimum(1,t*5))*(1-.07*np.exp(-t*28));p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.08*np.sin(2*p)+.07*bp(rg.standard_normal(len(t)),1500,5000))*np.minimum(1,t*22)*np.minimum(1,(d-t)*16)*.6
def kmoi(m,d):t=T(d);x=sum(saw(mid(m)*q,t,12) for q in(.996,1.004));return bp(np.tanh(x*.6),420,3600)*(1+.25*np.sin(2*np.pi*6*t))*np.minimum(1,t*26)*np.minimum(1,(d-t)*18)*.42
def twang(m,d=.8):t=T(d);f=mid(m)*(1+.03*np.exp(-t*9));p=2*np.pi*np.cumsum(f)/SR;return bp(sum(np.sin(p*k)/k**.9*np.exp(-t*(2+k*.9)) for k in range(1,12)),90,3800)*(1+.35*np.sin(2*np.pi*6.5*t))*np.minimum(1,t*300)*np.minimum(1,(d-t)*20)*.6
def glk(m,d=.9):return bell(m,d)*.7
def whip():t=T(.16);return bp(rg.standard_normal(len(t)),1600,9000)*np.exp(-np.abs(t-.03)*60)*1.3
LD={'h':lambda m,d:hsao(m+12,d),'k':kmoi,'b':lambda m,d:bjo(m,.4)*1.2,'f':lambda m,d:flute(m+12,d)*.9,'c':lambda m,d:clar(m,d)*1.1,'t':lambda m,d:trump(m,d)*1.05,'m':lambda m,d:marim(m+12,.4)*1.2,'w':lambda m,d:twang(m-12,.5)*1.2}
CQ={'Em':(40,[59,64,67]),'G':(43,[59,62,67]),'C':(36,[60,64,67]),'D':(38,[57,62,66]),'Am':(45,[57,60,64]),'B':(35,[59,63,66])}
ML=[[76,None,79,81,83,None,81,79,76,None,74,76,71,None,None,None],[79,None,83,None,86,83,81,79,81,None,83,81,79,None,76,None],[71,74,76,None,79,None,76,74,76,None,79,81,83,None,81,None],[83,None,83,81,79,None,81,None,76,None,74,None,76,None,None,None],[67,71,74,None,79,78,76,74,72,None,76,None,74,None,71,None]]
def west(t0,t1,lead='h',v=0,ch=('Em','G','C','D'),e=.12,up=0,g=.4,dr=1,bj=1):
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%16;r,cc=CQ[ch[(i//8)%len(ch)]]
        if j%4==0:add(mus,upbass(r+up+(0 if j%8==0 else 7),e*3),q,.95);add(mus,kick,q,.5*dr)
        if j%4==2:add(mus,uke([m+up for m in cc],.2,1),q,.42,-.3);add(mus,sn,q,.18*dr,.1)
        if j%8 in(0,3,4,7):add(mus,block(820 if j%8 in(0,4) else 620),q,.34*dr,.4)
        if bj:add(mus,bjo(cc[[0,2,1,2][j%4]]+up+(12 if j%4==1 else 0),.25),q,.2,.35)
        m=ML[v%5][j]
        if m:add(mus,LD[lead](m+up-(12 if lead in 'kcbt' and 0 else 0),e*2.0),q,g,.1)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.42);add(mus,taiko(56,.4),t0+z,.9);add(mus,sn,t0+z,.35)
def roll(t0,t1,g=.3):
    n=int((t1-t0-.03)/.05)
    for i in range(n):add(mus,sn,t0+i*.05,g*(.3+.9*i/max(1,n)),.1)
def myst(t0,t1,root=40,ms=(64,67,70,69),st=.17,g=.4):
    add(mus,pad([root,root+7,root+12,root+15],t1-t0+.2),t0,g);[add(mus,taiko(50),t0+i*.5,.6) for i in range(int((t1-t0)/.5)+1)];seqn(pizz,t0,t1,list(ms)*6,st,.45)
def ice_(t0,t1,ms=(76,79,83,88,86,83,79,83),st=.12,g=.5):
    add(mus,pad([52,59,64,67,71],t1-t0+.2),t0,g);[add(mus,glk(ms[i%len(ms)]+12,.9),t0+i*st,.24,np.sin(i*1.9)*.7) for i in range(int((t1-t0)/st))]
add(mus,twang(40,1.3),0,.8);seqn(hsao,.05,c('h1',1),(88,91,93,None,91,88,86,88),.15,.42);[add(mus,kick,i*.3,.7) for i in range(5)];[add(mus,block(820 if i%2==0 else 620),i*.15,.4,.4) for i in range(9)];west(c('h1',1),c('h2'),'w',0,e=.115,g=.5,dr=1.3)
myst(c('h2'),c('h2',1),40,(64,67,70,67),.13);west(c('h2',1),c('h3'),'h',1,('G','C','G','D'),.115,0,.4,1.1)
west(c('h3'),c('h3',1),'b',4,('G','C'),.13,0,.5,.7);add(mus,twang(45,1.2),c('h3',1),.7);seqn(kmoi,c('h3',1),c('h3',2),(76,None,74,72,71,69),.16,.45);west(c('h3',2),c('a1'),'t',0,('Em','D','C','Em'),.12,0,.4,1.3)
seqn(lambda m,d:trump(m,d),c('a1'),c('a1',1),(64,64,67,None,71,None,76),.12,.42);roll(c('a1')+.5,c('a1',1));west(c('a1',1),c('a2'),'c',2,('Am','Em','B','Em'),.12,0,.42,.9)
seqn(lambda m,d:syn_(m,d) if 'syn_' in globals() else steel(m,.5),c('a2'),c('a2',1),(64,65,64,68,64,65,71,70),.13,.5);[add(mus,upbass(40,.3),c('a2')+i*.26,.9) for i in range(5)]
def there(m,d):t=T(d);return np.sin(2*np.pi*np.cumsum(mid(m)*(1+.05*np.sin(2*np.pi*6.5*t)))/SR)*np.minimum(1,t*12)*np.minimum(1,(d-t)*8)*.6
seqn(there,c('a2',1),c('a2',2),(83,None,90,None,89,None,83,82),.17,.42,.3);add(mus,pad([40,46,52,58],c('a2',2)-c('a2',1)),c('a2',1),.5);seqn(pizz,c('a2',2),c('a25'),(64,None,67,68,69,None,71,None,70,69,68),.105,.6);[add(mus,upbass([40,46][i%2],.2),c('a2',2)+i*.21,.8) for i in range(6)]
west(c('a25'),c('a25',1),'t',1,('G','C','D','G'),.11,2,.42,1.4);west(c('a25',1),c('a25',2),'b',3,('Am','D'),.095,2,.5,1.4);wahwah(c('a25',2)+.03,mus,.34,(67,66,65,64))
west(c('a3'),c('a3',1),'c',4,('G','C'),.13,0,.4,.6);myst(c('a3',1),c('a3',2),40,(71,70,67,64),.15,.4);seqn(hsao,c('a3',2),c('b1'),(88,86,88,91,None,88,86,83),.12,.42);[add(mus,uke([59,62,67],.25),c('a3',2)+i*.24,.45) for i in range(4)];[add(mus,upbass([43,38][i%2],.25),c('a3',2)+i*.24,.7) for i in range(4)]
seqn(lambda m,d:trump(m,d),c('b1'),c('b1',1),(67,67,71,None,74,None,79),.12,.42);roll(c('b1')+.4,c('b1',1));west(c('b1',1),c('b1',2),'f',1,('G','C','D'),.115,0,.42,1);ice_(c('b1',2),c('b1',3),(76,80,83,88),.1,.4);west(c('b1',3),c('b2'),'k',3,('Am','Em'),.16,0,.42,.5,0)
west(c('b2'),c('b2',1),'c',0,('C','G','Am','D'),.13,0,.4,.7);add(mus,pad([48,52,55,59],c('c1')-c('b2',1)),c('b2',1),.6);seqn(lambda m,d:glk(m+12,1.2),c('b2',1),c('c1'),(67,64,60,64,67,64,60),.18,.38)
west(c('c1'),c('c1',1),'h',2,('Em','G','C','D'),.12,0,.42,1);stab(c('c1',1),(([40,47,52,58],.3,0),));ice_(c('c1',1)+.3,c('c1',2));ice_(c('c1',2),c('c2'),(83,88,91,95,91,88),.11,.55)
add(mus,pad([48,55,60,64,67],c('c2',1)-c('c2')),c('c2'),.6);seqn(hsao,c('c2'),c('c2')+.55,(83,86,91,95),.13,.4);[add(mus,rim(),c('c2')+.55+i*.06,.5,np.sin(i)*.6) for i in range(int((c('c2',1)-c('c2')-.55)/.06))];west(c('c2',1),c('c2',2),'t',0,('Em','G','C','D'),.105,0,.46,1.6);west(c('c2',2),c('d1'),'h',1,('G','C','D','G'),.11,0,.44,1.4)
stab(c('d1'),(([45,51,57,63],.36,0),));storm(c('d1',1),c('d1',2),40,.5);seqn(lambda m,d:flute(m,d),c('d1',2),c('d2'),(83,None,86,88,None,91,88,86,83),.14,.42);[add(mus,uke([59,62,67] if i<4 else [60,64,67],.3),c('d1',2)+i*.17,.42) for i in range(7)]
west(c('d2'),c('d2',1),'f',2,('C','G'),.115,0,.42,.9);west(c('d2',1),c('d2',2),'w',3,('Am','D'),.11,0,.5,1.3);west(c('d2',2),c('d2',3),'k',1,('G','C'),.1,2,.44,1.4);seqn(lambda m,d:clar(m,d),c('d2',3),c('e1'),(67,None,71,None,74,None,71),.14,.45);[add(mus,upbass([43,50,43,47][i%4],.2),c('d2',3)+i*.21,.9) for i in range(5)]
ice_(c('e1'),c('e1',1),(88,86,83,79,76,74,71),.13,.5);add(mus,twang(40,1.2),c('e1',1),.7);seqn(hsao,c('e1',1),c('e1',2),(88,None,91,93,91,88),.14,.42);seqn(lambda m,d:glk(m+12,1.1),c('e1',2),c('e2'),(76,80,83,88,92,95,92,88,83,88,95),.11,.42);add(mus,pad([52,56,59,64,68],c('e2')-c('e1',2)),c('e1',2),.6)
add(mus,pad([45,52,57,60],c('e2',1)-c('e2')),c('e2'),.6);seqn(kmoi,c('e2'),c('e2',1),(69,None,None,67,None,64,None,62,None,60),.15,.42);west(c('e2',1),c('e3'),'t',2,('G','C','D','G'),.11,0,.44,1.4)
west(c('e3'),c('e3',1),'w',0,('Em','Am'),.13,0,.5,1);myst(c('e3',1),c('g1'),40,(64,70,69,67),.12,.5);stab(c('e3',1),(([40,46,52,58],.25,0),))
west(c('g1'),c('g1',1),'c',4,('G','C'),.12,0,.42,.9);west(c('g1',1),c('z1'),'h',1,('G','C','D','G'),.115,0,.4,1.1)
add(mus,crash,c('z1'),.3);west(c('z1'),END-.7,'h',3,('G','C','D','G'),.12,0,.34,1.1);stab(END-.72,(([43,50,55,59,62,67],.5,0),))
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.52,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.7)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.35)
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
def run(t0,t1,st=.1,g=.9):[add(fx,step(260+70*(i%2)),t0+i*st,g,(-1)**i*.3) for i in range(int((t1-t0)/st))]
def grind(d):t=T(d);return bp(rg.standard_normal(len(t)),90,900)*(.6+.4*np.sign(np.sin(2*np.pi*17*t)))*np.minimum(1,t*10)*np.minimum(1,(d-t)*8)*1.1+.3*bp(rg.standard_normal(len(t)),1500,4000)*np.minimum(1,t*10)*np.minimum(1,(d-t)*8)
def prop(d):t=T(d);return bp(np.tanh(3*np.sin(2*np.pi*58*t))*(.6+.4*np.sin(2*np.pi*29*t)),60,1800)*np.minimum(1,t*6)*np.minimum(1,(d-t)*5)
def crack():return ice()*1.1
def zz(d=.7):t=T(d);return bp(rg.standard_normal(len(t)),150,700)*np.sin(np.pi*t/d)**2*(1+.8*np.sin(2*np.pi*26*t))
def cry(f=520,d=.22):return bleat(f,d)
def crick(d):t=T(d);return np.sin(2*np.pi*4300*t)*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*(np.sin(2*np.pi*2.2*t)>0)*.1
add(fx,grind(c('h1',1)),0,1.);add(fx,squeak(1,900),.15,.4,-.4);add(fx,pop(360),.5,.8,.4);add(fx,grind(c('h2')-c('h1',1)),c('h1',1),1.2);add(fx,boing(.4,150),c('h1',1)+.3,.6)
[add(fx,pop(420+i*90),c('h2')+.06+i*.1,.8,(-1)**i*.5) for i in range(2)];run(c('h2')+.1,c('h2',1),.14,.6);add(fx,slide(300,1100,1.),c('h2',1)+.1,.2);add(fx,grind(1.4),c('h2',1)+.1,.8)
add(fx,wind(1.),c('h3',1),.6);add(fx,drop(700),c('h3',1)+.4,.7);add(fx,drop(600),c('h3',1)+.75,.6);add(fx,boom(.5,160,50),c('h3',2)+.12,1.);add(fx,gull(.4,900),c('h3',2)+.7,.25,.5)
[add(fx,pop(360+i*60),c('a1')+.1+i*.07,.8,-.5+i*.33) for i in range(4)];[add(fx,tick(1500+200*(i%3)),c('a1',1)+.1+i*.17,.7,(-1)**i*.4) for i in range(10)];[add(fx,pop(480+i*90),c('a1',1)+.14+i*.1,.8,(-1)**i*.5) for i in range(3)]
add(fx,buzz(.9,110),c('a2')+.05,.8);add(fx,grind(.9),c('a2')+.15,.8);add(fx,whistle(400,1400,1.2),c('a2',1),.18);add(fx,whistle(1400,700,.7),c('a2',1)+.5,.12,.5);[add(fx,cry(700+60*i,.12),c('a2',1)+.3+i*.16,.3,.6) for i in range(5)];[add(fx,cry(330+50*i,.12),c('a2',2)+.1+i*.13,.4,-.5) for i in range(5)];add(fx,grind(1.),c('a2',2)+.1,.9)
add(fx,prop(c('a25',2)-c('a25')),c('a25'),1.);add(fx,slide(900,300,1.),c('a25')+.05,.15);add(fx,boom(.4,150,50),c('a25')+1.05,.7);add(fx,wind(1.1)*1.8,c('a25',1),1.2);add(fx,squeak(2,1300),c('a25',1)+.3,.25,.5)
add(fx,tick(2200),c('a3',1)+.1,1.);add(fx,tick(2600),c('a3',1)+.45,1.);[add(fx,whistle(1100+200*(i%2),1300+150*(i%3),.16),c('a3',2)+.08+i*.2,.14,(-1)**i*.3) for i in range(4)]
[add(fx,pop(360+i*60),c('b1')+.1+i*.07,.8,-.5+i*.33) for i in range(4)];[add(fx,step(120+10*(i%5))*1.6,c('b1',1)+.14+i*.035,1.,np.sin(i*2)*.6) for i in range(15)];[add(fx,bell(91,.25),c('b1',2)+.2+i*.19,.5) for i in range(4)];[add(fx,tick(1700 if i%2 else 1300),c('b1',3)+.05+i*.16,.9) for i in range(4)]
[add(fx,pop(400+i*100),c('b2')+.1+i*.1,.7) for i in range(2)];add(fx,zz(.6),c('b2',1)+.05,1.2,-.3);add(fx,zz(.6),c('b2',1)+.62,1.1,.3)
run(c('c1'),c('c1',1),.16,.9);add(fx,wind(1.3),c('c1'),.5);add(fx,ice()*1.3,c('c1',1)+.02,1.);sparkle(c('c1',1)+.3,9,.2);add(fx,bell(100,1.2),c('c1',2)+.15,.4);add(fx,tick(3200),c('c1',2)+.3,1.);sparkle(c('c1',2)+.3,6,.16)
[add(fx,crack(),c('c2')+.55+i*.085+float(rg.uniform(0,.03)),.8+.3*(i%2),np.sin(i*2)*.7) for i in range(10)];add(fx,grind(c('d1')-c('c2',1)),c('c2',1),1.5);[add(fx,crack(),c('c2',1)+.1+i*.2,.4,np.sin(i*2)*.7) for i in range(7)];add(fx,boom(.8,120,40),c('c2',1)+.02,.9);[add(fx,cry(400+80*(i%4),.14),c('c2',2)+.1+i*.12,.35,np.sin(i*2)*.6) for i in range(5)]
add(fx,squeak(1,700),c('d1')+.02,.4);add(fx,wind(1.3)*2.4,c('d1',1)-.05,1.5);add(fx,thunder(1.2),c('d1',1)+.1,.6);[add(fx,block(300+60*i),c('d1',1)+.15+i*.15,.9,np.sin(i*2)*.6) for i in range(6)];add(fx,wind(1.2),c('d1',2),.5);[add(fx,tick(1100),c('d1',2)+.1+i*.12,.35,.5) for i in range(8)]
add(fx,wind(.7)*1.6,c('d2'),1.);add(fx,ice(),c('d2',1)+.03,.9,-.4);add(fx,grind(.6),c('d2',1)+.08,1.2);add(fx,splat(),c('d2',2)+.05,1.1);add(fx,grind(.8),c('d2',2),1.3);add(fx,water(.5),c('d2',2)+.3,.5,.4);[add(fx,step(420),c('d2',3)+.05+i*.17,.7,(-1)**i*.3) for i in range(6)];add(fx,bleat(620,.3),c('d2',3)+.25,.4,-.4)
[add(fx,drop(600+80*(i%4)),c('e1')+.1+i*.14,.6,np.sin(i*2)*.6) for i in range(8)];add(fx,water(.7),c('e1')+.5,.4);add(fx,wind(1.),c('e1',1),.5);sparkle(c('e1',2)+.05,14,.22,.07);add(fx,slide(600,2200,.5),c('e1',2)+.1,.14)
[(add(fx,flip()*1.3,c('e2')+(c('e2',1)-c('e2'))*i/4+.02,1.2),) for i in range(4)];[add(fx,gull(.1,2600),c('e2')+.2+i*.3,.3,.4) for i in range(4)];add(fx,zz(.6),c('e2')+.4,.7);add(fx,rubber(.25,240),c('e2',1)+.03,.9);add(fx,grind(.8),c('e2',1)+.22,1.2);add(fx,flip(),c('e2',1)+.25,1.,-.5)
add(fx,boom(.6,110,38),c('e3')+.05,.8);add(fx,tick(900)*2,c('e3',1)+.04,1.4,-.5);add(fx,squeak(2,1500),c('e3',1)+.15,.3,.5);add(fx,crick(1.2),c('e3',1)+.2,1.)
[add(fx,pop(420+i*90),c('g1')+.08+i*.1,.8,(-1)**i*.5) for i in range(2)];add(fx,grind(.5),c('g1')+.05,.8);[add(fx,pop(420+i*80),c('g1',1)+.06+i*.09,.9,-.6+i*.6) for i in range(3)]
[add(fx,tick(1500+250*(i%3)),c('g1',1)+.45+i/3.2,.9) for i in range(6) if c('g1',1)+.45+i/3.2<c('z1')-.1]
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
sparkle(K['z2'][1]+.05,7,.18)
exec(open('voc.py').read())
