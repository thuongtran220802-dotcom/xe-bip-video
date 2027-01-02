exec(open('snd.py').read())
KEY=['h1','h2','h3','a1','a2','a3','b1','b2','b3','c1','c2','d1','d2','f1','f2','e1','e2','g1','z1']
A=sorted(set([0]+[q[0] for q in TR]+[END]));E_=[[a for a in A if SH[i]-1e-6<=a<SH[i+1]-1e-6] for i in range(len(KEY))]
def c(k,i=0):
    g=E_[KEY.index(k)];return g[i] if i<len(g) else SH[KEY.index(k)+1]
# ---- nhạc riêng của tập: trống darbuka, đàn oud, sáo ney, synth không gian
def dum():t=T(.3);return np.sin(2*np.pi*(78*t+60/26*(1-np.exp(-26*t))))*np.exp(-t*12)+.15*bp(rg.standard_normal(len(t)),200,1200)*np.exp(-t*50)
def tek():t=T(.09);return bp(rg.standard_normal(len(t)),1800,7500)*np.exp(-t*60)*.8+np.sin(2*np.pi*820*t)*np.exp(-t*70)*.5
def oud(m,d=.4):
    k=(m,d,'o')
    if k not in PC:PC[k]=pluck(m,d,.55)+.7*pluck(m+.06,d,.5)
    return PC[k]
def ney(m,d):t=T(d);f=mid(m)*(1+.014*np.sin(2*np.pi*5*t)*np.minimum(1,t*4))*(1-.06*np.exp(-t*30));p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.4*np.sin(2*p)+.15*np.sin(3*p)+.22*bp(rg.standard_normal(len(t)),900,5000))*np.minimum(1,t*25)*np.minimum(1,(d-t)*16)*.5
def syn(m,d):t=T(d);x=saw(mid(m),t,12)+saw(mid(m)*1.006,t,12);return bp(np.tanh(x*.5),250,5200)*np.exp(-t*5)*np.minimum(1,t*200)*np.minimum(1,(d-t)*30)*.5
def glk(m,d=.9):return bell(m,d)*.7
def zap(a,b,d=.3):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d)*(1+.05*np.sin(2*np.pi*18*t)))/SR)*np.exp(-t*6)*np.minimum(1,t*200)*.6
LD={'o':lambda m,d:oud(m,.42)*1.25,'n':ney,'s':syn,'g':lambda m,d:glk(m+12),'c':lambda m,d:clar(m,d)*1.1,'b':lambda m,d:trump(m,d)*1.1,'m':lambda m,d:marim(m+12,.4)*1.2}
HJ=[[62,None,63,66,None,67,66,63,62,None,66,67,69,None,67,None],[74,None,72,70,69,None,70,69,67,66,None,67,66,63,62,None],[69,69,None,70,69,67,66,None,67,67,None,69,67,66,63,None],[62,66,69,74,None,72,70,69,70,None,69,67,66,67,63,None]]
MJ=[[74,None,78,81,None,79,78,76,74,None,76,78,81,None,None,None],[69,71,74,None,76,None,74,71,69,None,66,69,71,None,74,None],[78,78,None,76,74,None,76,78,79,None,78,76,74,None,71,None]]
RT={'h':[38,38,39,38],'j':[38,43,45,38]};CHD={38:[62,66,69],39:[63,67,70],43:[62,67,71],45:[61,64,69]}
def mq(t0,t1,lead='o',v=0,md='h',e=.12,up=0,g=.4,dr=1,bs=1,ch=1):
    M_=HJ if md=='h' else MJ
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%8;r=RT[md][(i//8)%4]
        if j in(0,4):add(mus,dum(),q,(.95 if j==0 else .75)*dr)
        if j in(1,3,6):add(mus,tek(),q,(.5 if j!=1 else .32)*dr,.25)
        if j in(2,5,7):add(mus,tek(),q,.15*dr,-.3)
        add(mus,shaker(),q,.22*dr,.4)
        if j in(0,3,6):add(mus,sub(r+up-(12 if r+up>47 else 0),e*2.4),q,.55*bs)
        if j in(2,6) and ch:add(mus,ep([m+up for m in CHD[r]],.3),q,.3,-.3)
        m=M_[v%len(M_)][i%16]
        if m:add(mus,LD[lead](m+up,e*1.9),q,g,.12)
def space(t0,t1,ms=(50,57,62,66,69),seq=(74,78,81,86,81,78,76,81),st=.14,g=.5,up=0):
    add(mus,pad([m+up for m in ms],t1-t0+.25),t0,g)
    for i in range(int((t1-t0)/st)):add(mus,glk(seq[i%len(seq)]+up,.8),t0+i*st,.24,np.sin(i*1.9)*.7)
    for i in range(int((t1-t0)/(st*4))):add(mus,sub(38+up,.5),t0+i*st*4,.5)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.42);add(mus,dum(),t0+z,1.);add(mus,sn,t0+z,.35)
def roll(t0,t1,g=.35):
    n=int((t1-t0-.03)/.05)
    for i in range(n):add(mus,tek(),t0+i*.05,g*(.3+.9*i/max(1,n)),.1)
def dark(t0,t1,root=38,g=.45):
    add(mus,pad([root,root+7,root+12,root+13],t1-t0+.2),t0,g);add(mus,drone(t1-t0+.1,root),t0,1.)
    for i in range(int((t1-t0)/.42)+1):add(mus,taiko(50),t0+i*.42,.8)
add(mus,crash,.45,.35);roll(0,.45,.4);stab(.46,(([38,45,50,54],.5,0),));dark(.46,c('h1',1),38,.5);seqn(ney,.55,c('h1',1),(74,75,78,79),.17,.4);mq(c('h1',1),c('h2'),'o',0,'h',.115,0,.46,1.2)
mq(c('h2'),c('h2')+.45,'m',0,'j',.115,0,.4,.8);dark(c('h2')+.5,c('h2',1),39,.5);seqn(lambda m,d:glk(m,1.2),c('h2',1),c('h3'),(86,90,93,98,93,90,86,93,98,102),.13,.42);add(mus,pad([50,57,62,66],c('h3')-c('h2',1)),c('h2',1),.6)
mq(c('h3'),c('h3',1),'c',0,'j',.13,0,.4,.7);space(c('h3',1),c('a1'),(50,57,62,66,69),(81,86,90,86,93,90),.12)
stab(c('a1'),(([38,50,57,62,66],.4,0),));mq(c('a1',1),c('a2'),'b',0,'j',.12,0,.42,1.1)
space(c('a2'),c('a2',1),(43,50,55,59,62),(79,83,86,91),.12);mq(c('a2',1),c('a2',2),'s',1,'j',.115,0,.4,1);mq(c('a2',2),c('a3'),'m',2,'j',.12,5,.42,.9)
seqn(pizz,c('a3'),c('a3',1),(62,63,66,67,69,70,72,74,75,78),.095,.6);roll(c('a3'),c('a3',1),.3);dark(c('a3',1),c('a3',2),39,.5);stab(c('a3',2),(([38,50,57,62,66],.2,0),([38,50,57,62,66,74],.6,.22)));mq(c('a3',2)+.5,c('b1'),'n',1,'h',.115,0,.42,1.2)
mq(c('b1'),c('b1',1),'o',2,'j',.12,0,.44,1);space(c('b1',1),c('b1',2),(46,53,58,62,65),(77,82,86,89),.12);seqn(marim,c('b1',2),c('b1',3),(62,64,66,69,71,74,76,78),.09,.5);mq(c('b1',3),c('b2'),'c',3,'h',.115,0,.42,1.1)
dark(c('b2'),c('b2',1),38,.5);seqn(ney,c('b2'),c('b2',1),(69,70,69,66,67),.16,.4);mq(c('b2',1),c('b2',2),'s',2,'j',.115,0,.4,1.2);mq(c('b2',2),c('b3'),'b',0,'j',.115,5,.42,1.3)
seqn(lambda m,d:clar(m,d),c('b3'),c('b3',1),(62,None,66,None,69,None,68,None,69),.15,.42);[add(mus,upbass(m,.3),c('b3')+i*.3,.8) for i,m in enumerate((38,45,38,45))]
for i in range(int((c('c1')-c('b3',1))/.18)):add(mus,uke([62,66,69] if i//4%2==0 else [62,67,71],.3),c('b3',1)+i*.18,.4 if i%2 else .2,-.2);add(mus,upbass([38,45,43,45][i//2%4],.3),c('b3',1)+i*.18,.55 if i%2==0 else 0)
seqn(clar,c('b3',1),c('c1'),(74,None,71,69,None,66,None,62,None,64),.18,.36)
mq(c('c1'),c('c1',1),'m',3,'h',.1,0,.42,1.2);[add(mus,uke([62,66,69] if i//4%2==0 else [64,67,71],.25),c('c1',1)+i*.14,.45) for i in range(int((c('c1',2)-c('c1',1))/.14)-4)];seqn(lambda m,d:flute(m,d),c('c1',1),c('c1',2)-.5,(78,81,83,81,78,76,74,76,78),.14,.42);dark(c('c1',2)-.55,c('c1',2),39,.5)
seqn(pizz,c('c1',2),c('c2'),(74,None,69,None,66,None,62),.16,.35);add(mus,pad([50,57,62],c('c2')-c('c1',2)),c('c1',2),.3)
wahwah(c('c2')+.05,mus,.32,(69,68,67,66));mq(c('c2',1),c('d1'),'o',3,'h',.095,2,.46,1.3)
stab(c('d1'),(([39,45,51,57],.36,0),));dark(c('d1',1),c('d1',2),38,.45);seqn(syn,c('d1',1),c('d1',2),(50,51,50,54,50,51,50,49),.14,.4);stab(c('d1',2),(([39,45,51,57],.16,0),([38,44,50,56],.4,.2)))
space(c('d2'),c('d2',1),(50,57,62,66),(81,86,90,93),.12);mq(c('d2',1),c('d2',2),'n',0,'h',.12,0,.46,1.1);mq(c('d2',2),c('f1'),'o',1,'h',.11,0,.5,1.3)
mq(c('f1'),c('f1',1),'b',1,'j',.12,0,.42,1.2);mq(c('f1',1),c('f1',2),'c',0,'j',.115,5,.42,1.1);mq(c('f1',2),c('f1',3),'s',3,'h',.09,2,.44,1.4);mq(c('f1',3),c('f2'),'o',1,'h',.09,4,.5,1.5)
stab(c('f2'),(([43,55,59,62,67],.2,0),([45,57,61,64,69],.2,.22),([38,50,57,62,66,74],.7,.44)));seqn(lambda m,d:glk(m),c('f2')+.5,c('e1'),(86,90,93,98,102,98),.12,.4)
[add(mus,khim([62,64,66,69,71,74][i%6],.5),c('e1')+i*.14,.5,np.sin(i)*.4) for i in range(int((c('e1',1)-c('e1'))/.14))];add(mus,pad([50,57,62,66],c('e1',2)-c('e1')),c('e1'),.5);seqn(ney,c('e1',1),c('e1',2),(78,76,74,71,69,66,64),.17,.42);mq(c('e1',2),c('e2'),'m',1,'j',.115,0,.44,.9)
seqn(lambda m,d:trump(m,d),c('e2'),c('e2')+.5,(69,None,74,78),.1,.42);mq(c('e2')+.48,c('g1'),'s',2,'j',.115,0,.4,1.2)
dark(c('g1'),c('g1',1),38,.5);seqn(lambda m,d:oud(m,.5),c('g1'),c('g1',1),(62,63,66,67,66,63,62,None,66,69),.15,.55);mq(c('g1',1),c('z1'),'c',0,'j',.12,0,.42,1)
add(mus,crash,c('z1'),.3);mq(c('z1'),END-.7,'b',2,'j',.12,0,.34,1.1);stab(END-.72,(([38,50,57,62,66,74],.5,0),))
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.52,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.7)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.35)
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
def run(t0,t1,st=.1,g=.9):[add(fx,step(260+70*(i%2)),t0+i*st,g,(-1)**i*.3) for i in range(int((t1-t0)/st))]
def crick(d):t=T(d);return np.sin(2*np.pi*4300*t)*(.5+.5*np.sign(np.sin(2*np.pi*38*t)))*(np.sin(2*np.pi*2.2*t)>0)*.1
def jet(d):t=T(d);return (bp(rg.standard_normal(len(t)),120,1600)*.8+bp(rg.standard_normal(len(t)),2500,7000)*.25)*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)
def cluck(f=520):return quack(f,.1)*.8
def groan(d=.5):t=T(d);p=2*np.pi*np.cumsum(120*(1+.35*np.sin(np.pi*t/d)))/SR;return bp(sum(np.sin(p*k)/k**.7 for k in range(1,16)),200,1500)*np.minimum(1,t*20)*np.minimum(1,(d-t)*10)*.5
def crunch():t=T(.16);return bp(rg.standard_normal(len(t)),700,5200)*np.exp(-t*24)*(1+np.sign(np.sin(2*np.pi*46*t))*.5)
add(fx,slide(300,1500,.45),.02,.25);add(fx,boom(1.2,190,38),.46,1.);sparkle(.55,7,.18);add(fx,groan(),.85,.5,.5);add(fx,wind(1.4),c('h1',1),.5);add(fx,tick(1800),c('h1',1)+.5,1.);add(fx,tick(1500),c('h1',1)+.9,1.);add(fx,tick(1800),c('h1',1)+1.3,1.)
add(fx,slide(1400,200,.5),c('h2')+.15,.25);add(fx,boom(.9),c('h2')+.6,.7);[add(fx,cluck(480+40*i),c('h2')+.7+i*.13,.6,.2) for i in range(4)];[add(fx,pop(700+i*50),c('h2',1)+.05+i*.06,.45,np.sin(i*2)*.6) for i in range(12)];add(fx,crick(1.2),c('h2',1),1.)
add(fx,slide(400,1200,.3),c('h3',1),.2);add(fx,clap()*2,c('h3',1)+.34,1.);sparkle(c('h3',1)+.38,7,.18)
add(fx,boing(.4,160),c('a1')+.05,.8);add(fx,slide(200,900,.36),c('a1',1),.25);[add(fx,squeak(1,2400),c('a1',1)+.3+i*.32,.3,.5) for i in range(4)]
add(fx,zap(1600,300,.7),c('a2')+.05,.4);[add(fx,drop(700+60*i),c('a2',1)+.04+i*.045,.45,-.6+i*.1) for i in range(12)];add(fx,pop(420),c('a2',2)+.1,.9,-.5);add(fx,pop(560),c('a2',2)+.22,.9,.5);add(fx,bell(86,1),c('a2',2)+.38,.4)
run(c('a3'),c('a3',1),.1,1.);add(fx,squeak(2,1900),c('a3')+.35,.25,.4);add(fx,slide(900,180,.5),c('a3',1),.3);add(fx,boom(.9),c('a3',1)+.45,.9);add(fx,boom(1.2,200,36),c('a3',2)+.02,1.);sparkle(c('a3',2)+.1,8,.2);add(fx,groan(.4),c('a3',2)+.7,.5,.5)
[add(fx,pop(420+i*90),c('b1')+.1+i*.08,.9,-.4+i*.4) for i in range(3)];add(fx,zap(260,900,.8),c('b1',1)+.05,.35);add(fx,rubber(.3,260),c('b1',2)+.02,.9);add(fx,boing(.4,200),c('b1',2)+.1,.7);[add(fx,tick(2200 if i%2 else 1700),c('b1',3)+.06+i*.12,1.1,.5) for i in range(8)]
add(fx,wind(.9),c('b2'),.5);add(fx,groan(.4),c('b2')+.25,.5,-.4);add(fx,pop(300),c('b2',1)+.04,1.2);[add(fx,tick(2200 if i%2 else 1700),c('b2',1)+.15+i*.14,1.2) for i in range(8)];add(fx,bell(93,1.),c('b2',1)+.5,.35);sparkle(c('b2',2)+.15,10,.2);add(fx,clap(),c('b2',2)+.4,.8)
[add(fx,pop(420+i*90),c('b3')+.06+i*.1,.8,(-1)**i*.5) for i in range(2)];[add(fx,pop(380+i*60),c('b3',1)+.1+i*.07,.8,-.5+i*.33) for i in range(4)];[add(fx,bp(rg.standard_normal(int(.5*SR)),150,700)*np.sin(np.pi*np.arange(int(.5*SR))/(.5*SR))**2*(1+.8*np.sin(2*np.pi*26*np.arange(int(.5*SR))/SR)),c('b3',1)+.45+i*.75,.9) for i in range(2)]
add(fx,boom(.7),c('c1')+.3,.7);[add(fx,cluck(500+50*(i%3)),c('c1')+.3+i*.12,.7,.1) for i in range(6)];add(fx,bleat(250,.16),c('c1')+.5,.5,-.5);add(fx,buzz(c('c1',2)-c('c1',1)-.25),c('c1',1),.5);add(fx,buzz(c('c1',2)-c('c1',1)-.25,265),c('c1',1),.35,.5);add(fx,slide(700,160,.4),c('c1',2)-.3,.2);add(fx,pop(300),c('c1',2)+.1,.7);add(fx,crick(c('c2')-c('c1',2)),c('c1',2)+.15,1.3)
add(fx,groan(.6),c('c2')+.3,.55);add(fx,squeak(2,1500),c('c2')+.1,.25);run(c('c2',1),c('d1'),.075,1.1)
add(fx,squeak(1,700),c('d1')+.02,.4);[add(fx,coin_,c('d1',1)+.1+i*.38,.35,.4) for i,coin_ in enumerate([bell(91,.5),bell(91,.5)])];add(fx,zap(700,200,.9),c('d1',1),.3);add(fx,buzz(.5,120),c('d1',2)+.03,1.);add(fx,boom(.6,170,45),c('d1',2)+.1,.9)
add(fx,slide(500,1500,.6),c('d2')+.05,.22);[add(fx,pop(420+i*80),c('d2',1)+.06+i*.07,.8,-.3+i*.3) for i in range(3)];run(c('d2',1)+.3,c('d2',1)+1.6,.16,.6);add(fx,pop(500),c('d2',2)+.1,1.1,-.5);add(fx,slide(400,1100,.7),c('d2',2)+.15,.2);add(fx,pop(640),c('d2',2)+.66,1.1,.5)
[add(fx,pop(360+i*50),c('f1')+.02+i*.04,.7,-.6+i*.2) for i in range(7)];run(c('f1',1),c('f1',2),.13,.9);add(fx,jet(c('f1',2)-c('f1',1)+.2),c('f1',1),.35);add(fx,jet(c('f2')-c('f1',2)),c('f1',2),1.);add(fx,boom(1.1,160,34),c('f1',2)+.3,1.1);add(fx,whistle(700,2400,.5),c('f1',2)+.1,.1);run(c('f1',3),c('f2'),.085,.9);add(fx,squeak(3,2100),c('f1',3)+.2,.25,.5)
add(fx,boom(.8),c('f2')+.02,.7);sparkle(c('f2')+.2,10,.2);add(fx,clap(),c('f2')+.6,1.,-.3);add(fx,clap(),c('f2')+.78,1.,.3)
add(fx,gull(.3,1400),c('e1')+.3,.2,.5);add(fx,water(.7),c('e1',1)+.1,.4);add(fx,water(.7),c('e1',1)+.6,.35,.4);[add(fx,crunch(),c('e1',2)+.25+i*.39,1.2,.3) for i in range(5)];add(fx,squeak(1,900),c('e1',2)+.45,.3,-.4)
[(add(fx,pop(520+80*i),wt('e2')[3]+i*.07,1.,(i-1)*.5),add(fx,tick(2600),wt('e2')[3]+.03+i*.07,1.)) for i in range(3)];sparkle(wt('e2')[3]+.2,6,.18)
add(fx,wind(1.2),c('g1'),.4);add(fx,cluck(500),c('g1')+.5,.5);add(fx,crick(1.2),c('g1')+.2,.9);[add(fx,pop(420+i*80),c('g1',1)+.06+i*.09,.9,-.6+i*.6) for i in range(3)]
[add(fx,tick(1500+250*(i%3)),c('g1',1)+.45+i/3.2,.9) for i in range(6) if c('g1',1)+.45+i/3.2<c('z1')-.1]
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
sparkle(K['z2'][1]+.05,7,.18)
exec(open('voc.py').read())
