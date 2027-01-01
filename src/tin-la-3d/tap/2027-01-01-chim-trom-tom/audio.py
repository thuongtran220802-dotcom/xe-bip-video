exec(open('snd.py').read())
import re as _re
KEY=['h1','h2','h3','a1','a2','a3','a4','b1','b2','b3','b4','c1','c2','d1','d2','d3','e1','e2','g1','z1']
A=sorted(set([0]+[q[0] for q in TR]+[END]));E_=[[a for a in A if SH[i]-1e-6<=a<SH[i+1]-1e-6] for i in range(len(KEY))]
def c(k,i=0):
    g=E_[KEY.index(k)];return g[i] if i<len(g) else SH[KEY.index(k)+1]
# ---- nhạc riêng của tập: điệp viên rón rén đi chợ: công bát, kèn bịt, đàn rung, búng tay
def snap():t=T(.09);return (np.sin(2*np.pi*1500*t)*np.exp(-t*90)+.9*bp(rg.standard_normal(len(t)),1800,6500)*np.exp(-t*75))*.8
def vibe(m,d=.9):t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4*t)*np.exp(-t*9))*np.exp(-t*3.6)*(1+.28*np.sin(2*np.pi*6.2*t))*np.minimum(1,t*500)*np.minimum(1,(d-t)*20)*.7
def twang(m,d=.4):t=T(d);f=mid(m)*(1+.02*np.exp(-t*20)*np.sin(2*np.pi*9*t));p=2*np.pi*np.cumsum(f)/SR;return bp(np.tanh(1.8*sum(np.sin(p*k)/k for k in range(1,13))*np.exp(-t*4.5)),180,4200)*(1+.35*np.sin(2*np.pi*7.5*t))*np.minimum(1,t*300)*np.minimum(1,(d-t)*30)*.5
def organ(ms,d):t=T(d);return sum(np.sin(2*np.pi*mid(m)*t)+.6*np.sin(4*np.pi*mid(m)*t)+.35*np.sin(6*np.pi*mid(m)*t) for m in ms)/len(ms)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)*.5
def ocarina(m,d):return flute(m+12,d,.02)*.8+.25*np.sin(2*np.pi*mid(m+12)*T(d))*np.minimum(1,T(d)*20)*np.minimum(1,(d-T(d))*18)
def log(f=180):t=T(.3);return np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-50*t))/50))*np.exp(-t*13)+.3*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*40)
LD={'t':lambda m,d:twang(m,min(.6,d*1.6))*1.2,'p':lambda m,d:pizz(m+12,.3)*1.1,'v':lambda m,d:vibe(m+12,.7),'c':lambda m,d:clar(m,d)*1.1,'h':lambda m,d:trump(m,d),'m':lambda m,d:marim(m+12,.4)*1.2,'o':lambda m,d:organ([m,m+12],d*.8)*.8,'s':lambda m,d:steel(m+12,.45)*.9}
BL=[[0,None,3,None,5,None,6,7,None,None,10,None,7,None,3,None],[0,None,0,3,None,5,None,3,7,None,6,None,5,3,None,None],[0,None,7,None,10,None,7,None,8,None,7,None,5,None,3,2]]
ML=[[72,None,None,75,None,78,79,None,None,None,82,79,None,78,75,None],[84,None,82,None,79,None,None,78,None,79,None,75,72,None,None,None],[None,67,70,72,None,75,None,72,None,78,77,75,72,None,70,None],[79,79,None,82,None,79,None,84,None,None,82,79,78,77,75,72]]
MJ=[[72,None,76,None,79,None,81,79,None,76,None,79,84,None,None,None],[81,None,79,76,None,72,None,74,76,None,79,None,76,74,72,None]]
def spy(t0,t1,lead='t',v=0,e=.14,up=0,g=.4,dr=1,maj=0,b=0):
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%16;n=BL[b][j]
        if maj and n is not None:n={3:4,6:7,10:9,8:9,2:2}.get(n,n)
        if n is not None:add(mus,upbass(36+up+n,e*2.6),q,.85);add(mus,sub(36+up+n,e*1.6),q,.26)
        if j%8==4:add(mus,snap(),q,.6*dr,.25);add(mus,clap(),q,.2*dr)
        if j in(0,7,10):add(mus,kick,q,.55*dr)
        add(mus,brush(.07),q,(.34 if j%4==2 else .18)*dr,.3)
        if j in(3,6,11,14):add(mus,ep([60+up,63+up+maj,67+up,70+up-maj],.22),q,.3,-.35)
        m=(MJ if maj else ML)[v%(2 if maj else 4)][j]
        if m:add(mus,LD[lead](m+up,e*2.2),q,g,.15)
def dr_az(t0,t1,e=.13,g=1,P='X.ooX.o.X.ooXoo.',mel=(64,None,67,None,69,67,None,64,62,None,64,None,57,None,None,None),off=0):
    for i in range(int((t1-t0-.03)/e)):
        k=P[i%16]
        if k=='X':add(mus,taiko(58,.6),t0+i*e,1.0*g)
        elif k=='o':add(mus,log(170+40*(i%3)),t0+i*e,.55*g,(-1)**i*.45)
        add(mus,shaker(),t0+i*e,.34*g,.4);m=mel[(i+off)%16]
        if m:add(mus,ocarina(m+5,e*2.4),t0+i*e,.34*g,-.2)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.42);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.35)
def roll(t0,t1,g=.35):
    n=int((t1-t0-.03)/.05)
    for i in range(n):add(mus,sn,t0+i*.05,g*(.3+.7*i/max(1,n)),.1)
tip=lambda t0,t1,ms,st=.16:seqn(lambda m,d:pizz(m,.3),t0,t1,ms,st,.55)
add(mus,crash,0,.3);spy(0,c('h1',1),'t',0,.135,0,.5,1.1);stab(c('h1',1),(([48,55,58,64],.16,0),([53,60,63,69],.34,.2)));spy(c('h1',1)+.5,c('h2'),'h',3,.13,0,.4,1.1,1)
tip(c('h2'),c('h2',1),(60,63,66,69,72,75,78,81),.14);tip(c('h2',1),c('h2',2),(67,None,66,None),.13);add(mus,wind(.5)*.3,c('h2',1),.2);stab(c('h2',2),(([51,57,60,66],.4,0),));roll(c('h2',2)+.35,c('h2',3));spy(c('h2',3),c('h3'),'h',1,.12,2,.42,1.3)
[add(mus,vibe(m+12,1.2),c('h3')+.05+i*.15,.34,np.sin(i)*.5) for i,m in enumerate((72,67,63,60,63,67,70,72))];add(mus,pad([48,55,58,63],c('h3',1)-c('h3')),c('h3'),.5);spy(c('h3',1),c('h3',2),'p',0,.14,5,.5,1,1,2);spy(c('h3',2),c('a1'),'s',1,.14,0,.44,1,1,2)
spy(c('a1'),c('a1',1),'t',0,.13,-2,.55,1.2,1);seqn(lambda m,d:steel(m,.6),c('a1',1),c('a2'),(67,70,74,79,82,86,91,86,82),.13,.34);add(mus,pad([43,50,55,58],1.3),c('a1',1),.5)
spy(c('a2'),c('a2',1),'c',2,.145,0,.42,.8,0,1);wahwah(c('a2',1)+.02,mus,.3,(67,));tip(c('a2',2),c('a3'),(60,None,63,None,66,None,67,66,65,63,60),.15)
spy(c('a3'),c('a3',1),'m',0,.12,3,.5,1.1,1);seqn(lambda m,d:marim(m,.3),c('a3',1),c('a3',2),(72,None,72,73,None,73,74,None),.11,.55);[add(mus,upbass(m,.22),c('a3',1)+i*.22,.9) for i,m in enumerate((36,37,38,39))];tip(c('a3',2),c('a4'),(79,None,78,None,77,None,76,None),.13)
stab(c('a4'),(([48,55,60,64],.13,0),([50,57,62,66],.13,.16),([53,60,65,69],.3,.32)));roll(c('a4',1),c('a4',2),.3);seqn(lambda m,d:twang(m,.3),c('a4',1),c('a4',2),(60,63,66,69,72,75,78),.12,.5);spy(c('a4',2),c('b1'),'h',3,.115,4,.45,1.4)
seqn(lambda m,d:clar(m,d),c('b1'),c('b1',1),(67,66,65,63),.16,.5,.2);[add(mus,upbass(m,.3),c('b1')+i*.3,.8) for i,m in enumerate((36,34))];spy(c('b1',1),c('b2'),'p',2,.13,-3,.5,1)
spy(c('b2'),c('b2',1),'c',3,.135,0,.4,1,0,2);spy(c('b2',1),c('b3'),'m',1,.12,5,.5,1.2,1,2)
seqn(lambda m,d:vibe(m,.5),c('b3'),c('b3',1),(72,76,79,84,88,84),.13,.45);roll(c('b3')+.4,c('b3',1),.25);spy(c('b3',1),c('b4'),'h',0,.12,5,.42,1.4,1)
spy(c('b4'),c('b4',1),'s',1,.13,0,.44,1,1);spy(c('b4',1),c('c1'),'t',0,.14,0,.5,1)
stab(c('c1'),(([45,51,57,63],.36,0),));tip(c('c1',1),c('c2'),(64,67,70,73,76,73,70,67,64),.14)
spy(c('c2'),c('c2',1),'c',2,.145,0,.42,.8,0,1);add(mus,pad([53,60,65,69],c('c2',2)-c('c2',1)),c('c2',1),.55);seqn(lambda m,d:bell(m,.9),c('c2',1),c('c2',2),(77,81,84,89,93,96,93,89),.13,.3);spy(c('c2',2),c('d1'),'o',0,.13,5,.36,1,1,2)
spy(c('d1'),c('d1',1),'p',1,.135,2,.5,1,1,1);seqn(lambda m,d:vibe(m,.6),c('d1',1),c('d1',2),(74,None,77,None,81,None,84,None,81,None),.12,.42);add(mus,pad([50,57,62,65],c('d1',2)-c('d1',1)),c('d1',1),.5);seqn(lambda m,d:clar(m,d),c('d1',2),c('d2'),(62,61,60,59,58),.17,.45,.2)
for i in range(4):add(mus,marim(60+i*4,.5),c('d2')+.3+i*.42,.7);add(mus,upbass(36+i*2,.4),c('d2')+i*.42,.9)
tip(c('d2'),c('d2',1),(67,None,None,67,69,None,None,69,71,None,None),.14);n=int((c('d2',2)-c('d2',1))/.06);[add(mus,marim(60+i,.25),c('d2',1)+i*.06,.45,np.sin(i)*.5) for i in range(n)];stab(c('d2',2),(([48,55,60,64,67],.35,0),));spy(c('d2',2)+.3,c('d3'),'h',1,.12,0,.44,1.4,1)
spy(c('d3'),c('e1'),'s',0,.135,7-12,.46,1,1,2)
add(mus,gong(2.),c('e1'),.5);dr_az(c('e1'),c('e1',2),.13);dr_az(c('e1',2),c('e1',3),.115,1.15,'XoooXooXoXooXooo',(69,69,None,72,None,69,67,None,64,67,None,69,None,None,None,None));stab(c('e1',3),(([45,52,57,60],.3,0),));dr_az(c('e1',3)+.3,c('e2'),.13,.9)
dr_az(c('e2'),c('e2',1),.14,.9);spy(c('e2',1),c('g1'),'t',0,.125,0,.55,1.3)
spy(c('g1'),c('g1',1),'p',0,.14,0,.5,1,1,2);spy(c('g1',1),c('z1'),'s',1,.135,0,.44,1,1)
spy(c('z1'),END-.6,'h',0,.13,0,.36,1.2,1);add(mus,crash,c('z1'),.3);stab(END-.72,(([48,55,60,64,67],.5,0),));add(mus,vibe(84,.8),END-.7,.5)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.52,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.7)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.35)
def caw(f=900,d=.22):t=T(d);u=t/d;q=f*(1+.7*u-.5*u*u);return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(q)/SR)+1.2*np.sin(2*np.pi*np.cumsum(q*1.51)/SR)),700,5200)*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*48*t))*.34
def flap():return bp(rg.standard_normal(int(.12*SR)),180,1500)*np.sin(np.pi*np.arange(int(.12*SR))/int(.12*SR))*1.3
def flaps(t0,t1,st=.11,g=.8):[add(fx,flap(),t0+i*st,g,np.sin(i)*.4) for i in range(int((t1-t0)/st))]
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
def coin():t=T(.4);return (np.sin(2*np.pi*1975*t)*(t<.07)+np.sin(2*np.pi*2637*t)*(t>=.07))*np.exp(-t*8)*.6
def beep(f=1900):t=T(.1);return np.sin(2*np.pi*f*t)*np.minimum(1,t*200)*np.minimum(1,(.1-t)*100)*.5
def crowd(d,g=1):
    t=T(d);x=np.zeros(len(t))
    for i in range(16):f=rg.uniform(190,430);v=f*(1+.05*np.sin(2*np.pi*rg.uniform(.6,2.2)*t+rg.uniform(0,6)));p=2*np.pi*np.cumsum(v)/SR;x+=sum(np.sin(p*k)/k**.8 for k in range(1,9))*(.5+.5*np.sin(2*np.pi*rg.uniform(.7,2)*t+rg.uniform(0,6)))
    return (bp(x,500,2600)*.06+bp(rg.standard_normal(len(t)),700,3200)*.25)*np.minimum(1,t*6)*np.minimum(1,(d-t)*6)*g
def laugh(t0,n=5,f=420,pan=0):
    for i in range(n):add(fx,quack(f*(1-.03*i),.1)*.5,t0+i*.13,.5,pan)
def cart(t0,t1,g=.5):[add(fx,tick(rg.uniform(1500,4200)),t0+i*.05,g*rg.uniform(.3,1),.3) for i in range(int((t1-t0)/.05))];add(fx,squeak(2,1500),t0+.2,.16)
def scrub(t0,t1):[add(fx,rubber(.13,700+250*(i%2)),t0+i*.15,.34,(-1)**i*.5) for i in range(int((t1-t0)/.15))]
for k,i in(('h2',1),('a3',0),('a3',1),('a3',2)):add(fx,ice(),c(k,i)+.05,.5)
add(fx,caw(820),.14,.9,.4);add(fx,caw(980,.18),1.2,.5,.4);add(fx,ice(),.5,.4)
t0=c('h1',1);[add(fx,step(500),t0+.06+i*.13,.9) for i in range(7)];add(fx,coin(),t0+.1,.4,.5);add(fx,beep(1200),t0+.55,.4,.5)
flaps(c('h2'),c('h2')+.4);add(fx,slide(1500,400,.35),c('h2')+.05,.25);add(fx,ice(),c('h2')+.42,1.1);add(fx,boom(.4,140,50),c('h2')+.42,.7)
add(fx,squeak(2,2300),c('h2',1)+.1,.3,-.5);add(fx,squeak(2,2700),c('h2',1)+.3,.3,.5);add(fx,chomp(),c('h2',2)+.03,1.4);add(fx,pop(520),c('h2',2)+.04,.8);add(fx,caw(900),c('h2',2)+.25,.6);flaps(c('h2',3),c('h3')-.1,.1,1.);add(fx,slide(400,1600,.6),c('h2',3)+.1,.2)
cart(c('h3',1),c('h3',2));sparkle(c('h3',2)+.1,7,.16);add(fx,pop(480),c('h3',2)+.04,1.);add(fx,bp(rg.standard_normal(int(1.2*SR)),2500,7000)*.1,c('h3',2)+.1,1.)
add(fx,horn(.35),c('a1')+.25,.35,-.6);[add(fx,step(330),c('a1')+.1+i*.2,.7) for i in range(4)];add(fx,slide(300,900,.45),c('a1',1),.25);add(fx,pop(700),c('a1',1)+.4,1.1);add(fx,bell(88,1.2),c('a1',1)+.42,.35)
cart(c('a2'),c('a2')+.8);[add(fx,chomp(),c('a2')+.35+i*.34,.5,.5) for i in range(3)];add(fx,boing(.3,330),c('a2',1)+.02,.9);add(fx,ice(),c('a2',2)+.3,.5);add(fx,caw(860,.16),c('a2',2)+.6,.45,.4)
[add(fx,boing(.24,230+30*i),c('a3')+.02+i*.45,.5) for i in range(3)];[add(fx,ice(),c('a3')+.44+i*.45,.7) for i in range(2)];[add(fx,chomp(),c('a3',1)+.1+i*.21,1.1) for i in range(4)];add(fx,slide(600,1000,.22),c('a3',2)+.05,.25,-.5);add(fx,slide(1000,600,.24),c('a3',2)+.45,.25,.5)
add(fx,coin(),c('a4')+.15,.6);add(fx,boom(.5,170,50),c('a4')+.05,.8);add(fx,chomp(),c('a4',1)+.2,1.5);add(fx,pop(430),c('a4',1)+.22,1.);flaps(c('a4',2),c('b1')-.05,.1,1.1);add(fx,caw(1000),c('a4',2)+.25,.7);add(fx,squeak(1,1500),c('a4',2)+.1,.3,-.6)
add(fx,slide(500,220,.5),c('b1')+.1,.22);[add(fx,buzz(.1,170),c('b1',1)+.1+i*.14,.5) for i in range(2)]
[add(fx,splat(),c('b2')+.1+i*.17,.5,.4) for i in range(7)];add(fx,slide(900,300,.5),c('b2')+.05,.15);scrub(c('b2',1)+.03,c('b3')-.05);sparkle(c('b2',1)+.2,9,.15,.11);[add(fx,drop(600+80*(i%4)),c('b2',1)+.1+i*.13,.3,np.sin(i)) for i in range(7)]
add(fx,tick(2500),c('b3')+.05,1.);add(fx,pop(560),c('b3')+.06,.8);[add(fx,pop(500+(i*70)%500),c('b3',1)+.03+i*.065,.55,np.sin(i*2)*.7) for i in range(20)];add(fx,crowd(1.3),c('b3',1)+.1,.6);add(fx,caw(940),c('b3',1)+.5,.5)
laugh(c('b4')+.1,7,430,-.5);laugh(c('b4')+.2,7,340,0);laugh(c('b4')+.15,7,520,.5);add(fx,beep(),c('b4',1)+.12,.8,.5);add(fx,pop(640),c('b4',1)+.08,.9,.5);sparkle(c('b4',1)+.15,5,.18)
add(fx,squeak(1,700),c('c1')+.02,.4);[add(fx,pop(420+i*90),c('c1',1)+.1+i*.1,.8,(-1)**i*.5) for i in range(2)];[add(fx,tick(1800),c('c1',1)+.25+i*.25,.7) for i in range(4)]
add(fx,slide(500,800,.3),c('c2')+.2,.15);sparkle(c('c2',1)+.15,12,.17,.08);add(fx,caw(900),c('c2',1)+.6,.6);[add(fx,flip(),c('c2',2)+.1+i*.2,.9,.4) for i in range(4)];add(fx,bell(91,1.),c('c2',2)+.1,.35)
[add(fx,step(420),c('d1')+.05+i*.16,.7) for i in range(8)];[add(fx,drop(520+60*(i%3)),c('d1',1)+.05+i*.2,.6) for i in range(6)];[add(fx,rubber(.16,500),c('d1',2)+.1+i*.3,.5) for i in range(3)]
for i in range(5):
    q=c('d2')+.36+i*.42
    if q<c('d2',1):add(fx,drop(500+i*70),q,1.3);add(fx,splat(),q,.5);add(fx,tick(1200),q+.05,.9)
add(fx,water(1.)*1.2,c('d2',1)+.05,.8);add(fx,slide(300,1300,c('d2',2)-c('d2',1)),c('d2',1),.25);add(fx,chomp(),c('d2',2)+.04,1.5);add(fx,caw(1000),c('d2',2)+.3,.6);sparkle(c('d2',2)+.1,8,.16)
add(fx,flip()*1.4,c('d3')+.05,1.2);add(fx,flip()*1.4,c('d3')+.18,1.);add(fx,caw(620,.25),c('d3')+.7,.5,.5)
flaps(c('e1'),c('e1',1),.15,.7);add(fx,crowd(c('e2',1)-c('e1',1),.5),c('e1',1),.8);add(fx,caw(930),c('e1',1)+.3,.5,.4);[add(fx,step(260),c('e1',2)+.03+i*.17,1.) for i in range(8)];add(fx,buzz(.14,160),c('e1',3)+.16,.8);add(fx,buzz(.2,130),c('e1',3)+.34,.8)
add(fx,bell(86,1.4),c('e2')+.1,.4);add(fx,caw(700,.3),c('e2')+.4,.5);cart(c('e2',1),c('g1')-.05,.6);[add(fx,squeak(1,2300+200*(i%2)),c('e2',1)+.2+i*.3,.14,.4) for i in range(4)]
flaps(c('g1'),c('g1')+.5);[add(fx,ice(),c('g1')+.5+i*.07,.5-.08*i) for i in range(4)];add(fx,boom(.4,140,50),c('g1')+.5,.6)
[add(fx,pop(420+i*60),c('g1',1)+.07+i*.08,.7,-.6+i*.3) for i in range(5)];[add(fx,tick(1500+250*(i%5)),c('g1',1)+.65+i/3.4,.9) for i in range(7) if c('g1',1)+.65+i/3.4<c('z1')-.1];add(fx,caw(880,.18),c('z1')-.45,.4,.4)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,caw(950),K['z2'][1]+.1,.5,.4);sparkle(K['z2'][1]+.05,7,.18)
exec(open('voc.py').read())
