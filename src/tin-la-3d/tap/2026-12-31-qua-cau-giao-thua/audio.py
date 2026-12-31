exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==44,len(C)
# ---- nhạc riêng của tập: jazz swing New York, piano ragtime cho năm 1904, điệu thủy thủ cho nước Anh, disco pha lê
AC={'C':(36,[60,64,67,69]),'C7':(36,[58,64,67,72]),'F':(41,[60,65,69,72]),'F7':(41,[57,63,65,72]),'G7':(43,[59,62,65,71]),'Am':(45,[60,64,69,72]),'Dm':(38,[62,65,69,72]),'E7':(40,[59,62,68,71]),'A7':(45,[61,64,67,73]),'Bb':(46,[58,62,65,70]),'Fm':(41,[60,63,65,68]),'Cm':(36,[60,63,67,72]),'D7':(38,[60,62,66,69])}
def piano(m,d=.3):
    t=T(d);f=mid(m);x=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(3.5+1.7*k))/k**1.05 for k in range(1,9) if f*k<14000);return x*np.minimum(1,t*700)*np.minimum(1,(d-t)*30)*.5+.05*bp(rg.standard_normal(len(t)),1500,6000)*np.exp(-t*120)
PN={}
def pn(m,d=.28):
    k=(m,round(d,3))
    if k not in PN:PN[k]=piano(m,d)
    return PN[k]
def sax(m,d):
    t=T(d);f=mid(m)*(1-.04*np.exp(-t*30))*(1+.011*np.sin(2*np.pi*5.4*t)*np.minimum(1,t*4));p=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(p*k)*g for k,g in((1,1),(2,.75),(3,.6),(4,.35),(5,.3),(6,.18),(7,.12)))+.12*bp(rg.standard_normal(len(t)),1200,5000);return bp(np.tanh(x*.9),180,4200)*np.minimum(1,t*40)*np.minimum(1,(d-t)*20)*.36
def fid(m,d):t=T(d);v=mid(m)*(1+.01*np.sin(2*np.pi*6.2*t)*np.minimum(1,t*6));p=2*np.pi*np.cumsum(v)/SR;return bp(sum(np.sin(p*k)/k for k in range(1,16)),260,5500)*np.minimum(1,t*28)*np.minimum(1,(d-t)*20)*.5
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
def ride():t=T(.22);return (bp(rg.standard_normal(len(t)),6000,None)*.5+sum(np.sin(2*np.pi*f*t) for f in(4120,5480,7310))*.12)*np.exp(-t*20)
LD={'t':lambda m,d:trump(m,d),'x':lambda m,d:sax(m-12,d)*1.5,'c':lambda m,d:clar(m,d),'p':lambda m,d:pn(m,d*1.6)*1.3,'v':lambda m,d:marim(m,.45)*1.3,'b':lambda m,d:brass([m-12,m-5,m],d)*.8,'f':lambda m,d:fid(m,d),'l':lambda m,d:flute(m+12,d)}
MS=[[72,None,75,76,None,79,None,None,76,79,None,81],[84,None,81,79,None,76,77,None,76,74,None,72],[79,None,79,79,None,82,81,None,79,76,None,None],[76,None,77,78,None,79,None,None,84,None,None,83]]
def swing(t0,t1,ch=('C','F7'),lead='t',g=.34,dr=1,v=0,b=.3,up=0):
    e=b/3
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%12;r,c=AC[ch[(i//12)%len(ch)]];bt=j//3
        if j%3==0:
            add(mus,upbass(r+up+[0,4,7,9][bt] if (i//12)%2==0 else r+up+[12,9,7,4][bt],b*1.05),q,.8);add(mus,ride(),q,.36*dr,.35)
            if bt in(1,3):add(mus,hat,q,.5*dr);add(mus,sn,q,.22*dr)
            if bt in(0,2):add(mus,kick,q,.42*dr)
        if j in(5,11):add(mus,ride(),q,.26*dr,.35)
        if j in(2,8) and dr>0:add(mus,brass([m+up for m in c[:3]],.09),q,.2,-.35)
        if j in(3,9):[add(mus,pn(m+up,.16),q,.13,-.3) for m in c]
        m=MS[(v+i//12)%4][j]
        if m:add(mus,LD[lead](m+up,e*(2.4 if j%3==0 else 1.7)),q,g,.2)
RG=[[76,79,84,79,76,79,84,None],[81,84,88,84,81,None,79,None],[77,81,84,86,None,84,81,77],[79,83,86,83,79,77,74,None]]
def rag(t0,t1,ch=('C','G7'),g=.42,b=.24,v=0,up=0,dr=1,lead='p'):
    e=b/2
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%8;r,c=AC[ch[(i//8)%len(ch)]]
        if j%4==0:add(mus,pn(r+up+(0 if j==0 else 7),.3),q,.75,-.3);add(mus,tuba(r+up+(0 if j==0 else -5),.18),q,.45);add(mus,kick,q,.34*dr)
        if j%4==2:[add(mus,pn(m+up,.14),q,.26,-.2) for m in c[:3]];add(mus,sn,q,.18*dr)
        add(mus,shaker(),q,.14*dr,.3);m=RG[(v+i//8)%4][j]
        if m:add(mus,LD[lead](m+up,e*1.7),q,g,.2)
JG=[[79,76,79,84,None,79,81,None,77,79,None,None],[76,79,76,74,None,71,74,77,76,74,None,72],[72,76,79,84,None,86,84,81,77,79,76,74]]
def jig(t0,t1,ch=('C','G7'),g=.34,e=.125,v=0,dr=1):
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%6;r,c=AC[ch[(i//6)%len(ch)]]
        if j==0:add(mus,tuba(r,.22),q,.7);add(mus,taiko(70,.3),q,.55*dr)
        if j==3:add(mus,tuba(r+7,.2),q,.55);add(mus,taiko(100,.2),q,.35*dr)
        if j in(2,5):add(mus,uke([m for m in c[:3]],.2),q,.4,-.3);add(mus,clap(),q,.2*dr)
        m=JG[(v+i//12)%3][i%12]
        if m:add(mus,accor([m-12,m],e*1.7),q,g*.85,.15);add(mus,flute(m+12,e*1.5),q,g*.5,.35)
def disco(t0,t1,ch=('Am','F'),g=.36,b=.24,v=0,lead='b'):
    e=b/2;LN=[81,None,84,83,None,81,79,None,76,79,None,81,None,84,88,None]
    for i in range(int((t1-t0-.03)/e+.01)):
        q=t0+i*e;j=i%8;r,c=AC[ch[(i//8)%len(ch)]]
        if j%2==0:add(mus,kick,q,.75);
        if j in(2,6):add(mus,clap(),q,.55)
        if j%2:add(mus,hat,q,.5,.3)
        add(mus,sub(r-(0 if r>38 else -12)+(12 if j%2 else 0),e*1.5),q,.5);[add(mus,steel(m+12,.3),q,.1,(-1)**j*.4) for m in c[:3] if j in(0,3,6)]
        m=LN[(i+v*4)%16]
        if m:add(mus,LD[lead](m,e*1.8),q,g,.15);add(mus,bell(m+12,.4),q,.1,-.4)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def steps(t0,t1,ms,d=.2,g=.8,off=None):
    for i in range(int((t1-t0-.04)/d)):
        m=ms[i%len(ms)]
        if m:add(mus,tuba(m,d*.85),t0+i*d,g)
        if off:add(mus,off(i),t0+i*d+d/2,.4,.3)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.42);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.4)
def roll(t0,t1,g=.4,f=1):
    n=int((t1-t0-.03)/.05)
    for i in range(n):add(mus,sn,t0+i*.05,g*(.35+.65*i/max(1,n))*f,.1)
add(mus,crash,0,.4);swing(C[0],C[1],('C','A7'),'t',.36,1.1,0);swing(C[1],C[2],('Dm','G7'),'b',.34,1.2,1)
steps(C[2],C[3],(31,30,29,28),.24,1.);add(mus,brass([43,49,55],.5),C[2]+.26,.4);swing(C[3],C[4],('F7','C'),'x',.4,1.1,2)
seqn(lambda m,d:pn(m,d),C[4],C[5],(60,64,67,71,74,76,79,84),.14,.5,.7);add(mus,pad([48,55,60,64],C[5]-C[4]),C[4],.5)
w=wt('h3');seqn(fid,C[5],w[8]-.08,(69,68,67,66,65),.14,.3);roll(C[5],w[8]-.05,.35);stab(w[8]-.02,(([44,50,56,62],.34,0),([43,49,55,61],.5,.45)))
[add(mus,pn(m,.4),C[6]+.12+i*.12,.6) for i,m in enumerate((72,76,79,84))];rag(C[6]+.62,C[7],('C',),.4,.24,0);rag(C[7],C[8],('F','C','G7'),.46,.22,1,0,1.2)
rag(C[8],C[9]-.02,('F7',),.46,.2,2,0,1.2);w=wt('a2');stab(C[9]+.02,(([39,45,51,57],.3,0),));wahwah(w[6]+.1,mus,.42)
add(mus,pad([45,48,52,57],C[12]-C[10]),C[10],.6);seqn(fid,C[10],C[11],(81,80,79),.17,.34,.3);seqn(clar,C[11],C[12],(69,None,67,None,65,None,64,None,62,None,59),.18,.4,.34);seqn(pizz,C[11],C[12],(45,None,None,None,41,None,None,None,40),.18,.7,.4)
steps(C[12],C[13],(33,36,38,39),.23,.8,lambda i:rim());seqn(pizz,C[12],C[13],(57,60,62,63,64,67,69,70,72),.15,.45,.25);seqn(bell,C[13],C[13]+.4,(84,88,91),.09,.4,.9);swing(C[13]+.3,C[14],('C','C7'),'c',.42,1,1)
seqn(lambda m,d:trump(m,d),C[14],C[15],(60,64,67,72,76,79),.11,.36,.2);wahwah(C[14]+.6,mus,.2,(66,65))
roll(C[15],wt('b2')[6]-.04,.4);q=wt('b2')[6];seqn(lambda m,d:slide(mid(m),mid(m-7),d),C[15],q,(84,79,74),.14,.12,.14);stab(q+.28,(([48,55,60,64],.3,0),([48,60,64,72],.35,.36)))
rag(C[16],C[17],('Am','E7'),.34,.26,0,-12,.6);disco(C[17],C[18],('C','F'),.34,.24,0,'v')
steps(C[18],C[19],(29,None,28,None,27),.2,1.1);add(mus,brass([41,47,53],.6),C[18]+.22,.4)
for i in range(4):
    q=C[19]+i*.45
    if q<C[20]-.2:add(mus,brass([43+i,50+i,55+i],.24),q,.4);add(mus,taiko(60,.5),q,.9);add(mus,tuba(31+i,.22),q,.8);add(mus,clar(67+i,.18),q+.22,.4)
stab(C[20],(([45,51,57,63],.35,0),));seqn(fid,C[21],C[22],(72,71,70,69,68,67,66,65,64,63),.13,.32,.22);roll(C[21],wt('c1')[4]-.05,.35)
swing(C[22],C[23],('C',),'c',.42,1,2);[add(mus,tick(1500 if i%2 else 1900),C[23]+i*.2,1.) for i in range(9) if C[23]+i*.2<C[24]-.05];seqn(marim,C[23],C[24],(84,83,81,79,77,76,74,72,71,69,67),.145,.42,.4);add(mus,pad([48,52,55,59],C[24]-C[23]),C[23],.4)
seqn(bell,C[24],wt('c2')[11]-.05,(79,79,79,79),.16,.4,.5);q=wt('c2')[11]-.05;add(mus,crash,q,.5);disco(q,C[25],('C','F','G7'),.42,.24,1,'b')
jig(C[25],C[26],('C','G7'),.36,.125,0);jig(C[26],C[27],('F','C'),.36,.125,1,1.2)
[add(mus,bell(m,1.4),C[27]+i*.3,.4,-.3) for i,m in enumerate((76,72,74,67))];jig(C[27]+.05,C[28],('C','F','G7'),.24,.125,2,.5);jig(C[28],C[29],('Am','G7'),.4,.125,0,1.1);jig(C[29],C[30],('C',),.38,.115,1,1.2)
dream(C[30],C[31]-.12,[45,52,57,60],(69,72,76,81,84,88,91,93),.45,.1);swing(C[31],C[32],('C','F7'),'x',.42,1.2,0)
stab(C[32],(([48,60,64,67],.14,0),([48,60,64,67],.12,.2),([53,60,65,69],.24,.38)));disco(C[33],C[34],('Am','F','C','G7'),.4,.24,0,'b')
swing(C[34],C[35],('F','C'),'l',.36,1,1);[add(mus,pn(m,.3),C[35]+i*.09,.55,np.sin(i)*.5) for i,m in enumerate((60,64,67,72,76,79,84,88))];swing(C[35]+.6,C[36],('G7',),'t',.36,1.2,3)
swing(C[36],C[37],('C7',),'b',.4,1.2,2);rag(C[37],C[38],('F7',),.46,.2,1);steps(C[38],C[39],(31,33,34,36,38),.2,.9,lambda i:clar((60,62,63,65,67)[i%5],.12))
[add(mus,tick(1500 if i%2 else 1900),C[39]+i*.18,.8) for i in range(6)];swing(C[39]+.05,C[40],('Dm','G7'),'c',.36,.8,0);disco(C[40],C[41],('C',),.38,.24,0,'v')
swing(C[41],C[42],('C','A7','Dm','G7'),'x',.36,1,0);swing(C[42],END-.6,('C','F7','C','G7'),'t',.36,1.2,0);add(mus,crash,C[42],.3)
[add(mus,pn(m,.6),END-.7+i*.04,.5) for i,m in enumerate((60,64,67,72,76))];add(mus,tuba(36,.4),END-.68,.9);add(mus,trump(84,.45),END-.68,.34);add(mus,crash,END-.68,.25)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
KD={'whip':0,'drop':1,'zoom':2,'spin':3,'shake':4,'blocks':2,'ink':1,'iris':3,'bars':4}
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+KD[q[1]]*60),q[0]+.12,.35)
def thud(f=120):t=T(.2);return np.sin(2*np.pi*(f*t+f*.8*(1-np.exp(-35*t))/35))*np.exp(-t*20)+.5*bp(rg.standard_normal(len(t)),200,1400)*np.exp(-t*50)
def creak(d=.3):t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(60+90*t/d)/SR)),500,2600)*np.minimum(1,t*30)*np.minimum(1,(d-t)*20)*.3
def crowd(d,g=1):
    t=T(d);x=np.zeros(len(t))
    for i in range(16):f=rg.uniform(190,430);v=f*(1+.05*np.sin(2*np.pi*rg.uniform(.6,2.2)*t+rg.uniform(0,6)));p=2*np.pi*np.cumsum(v)/SR;x+=sum(np.sin(p*k)/k**.8 for k in range(1,9))*(.5+.5*np.sin(2*np.pi*rg.uniform(.7,2)*t+rg.uniform(0,6)))
    return (bp(x,500,2600)*.06+bp(rg.standard_normal(len(t)),700,3200)*.3)*np.minimum(1,t*6)*np.minimum(1,(d-t)*6)*g
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);c=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=c[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
def fwk(t,g=1,pan=0):
    add(fx,whistle(700,2600,.28),t-.3,.16*g,pan);add(fx,boom(.7,180,45),t,.8*g,pan)
    for i in range(16):add(fx,tick(rg.uniform(2500,6500)),t+.08+rg.uniform(0,.5),.45*g*rg.uniform(.3,1),pan+rg.uniform(-.3,.3))
def clang(f=1450):t=T(.5);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r,d in((1,9),(2.76,14),(5.4,22)))*.45+bp(rg.standard_normal(len(t)),2000,9000)*np.exp(-t*90)*.5
def sparkle(t,n=8,g=.2,st=.06):[add(fx,bell(96+int(rg.integers(0,12)),.6),t+i*st,g,np.sin(i*2)*.7) for i in range(n)]
add(fx,crowd(C[2]),0,.55);fwk(.95,.45,-.5);fwk(1.4,.4,.5);sparkle(.35,7,.16);add(fx,slide(1500,500,.5),C[1]+.6,.16)
add(fx,slide(1400,300,.22),C[2]+.01,.25);add(fx,thud(60),C[2]+.24,1.4);add(fx,boom(.8,110,32),C[2]+.24,1.3);add(fx,creak(.35),C[3]+.1,.8);add(fx,trump(58,.5),C[3]+.35,.5,.4);add(fx,trump(65,.35),C[3]+.62,.5,.4)
[add(fx,flip()*1.3,C[4]+.2+i*.4,.9) for i in range(2)];add(fx,bell(91,1.2),C[4]+.5,.2);w=wt('h3');add(fx,buzz(.9,320),C[5],.18);add(fx,thud(80),w[8]+.0,1.3);add(fx,buzz(.35,110),w[8]+.08,.9)
[add(fx,thud(110+i*15),C[6]+.42+i*.12,1.) for i in range(4)];[fwk(C[7]+.1+i*.29,.75,(-1)**i*.5) for i in range(6)];add(fx,crowd(C[9]-C[7]),C[7],.6);[fwk(C[8]+.15+i*.3,.7,(-1)**i*.4) for i in range(2)]
w=wt('a2');add(fx,boom(1.,160,34),C[9]+.02,1.4);add(fx,thud(70),w[8]-.02,1.3);add(fx,buzz(.4,110),w[8]+.05,.9);add(fx,slide(500,140,.35),w[6]+.2,.3)
add(fx,wind(C[12]-C[11]),C[11],.6);[add(fx,pop(380+i*60),C[11]+.12+i*.14,.7) for i in range(3)];add(fx,bleat(210,.4),C[11]+.9,.15)
[add(fx,flip(),C[12]+.1+i*.25,.9) for i in range(5)];add(fx,bell(96,1.6),C[13]+.08,.5);add(fx,pop(700),C[13]+.05,.9);[add(fx,flip(),C[13]+.2+i*.12,.6,np.sin(i)) for i in range(7)]
add(fx,whistle(500,1900,.3),C[14]+.1,.18);[add(fx,buzz(.12,140),C[14]+.36+i*.16,.8) for i in range(2)];q=wt('b2')[6];add(fx,slide(1500,300,.3),q-.02,.3);add(fx,thud(62),q+.28,1.4);add(fx,boom(.7,120,36),q+.28,1.1);add(fx,crowd(.7),q+.34,.5)
[add(fx,clang(1300+100*(i%2)),z,.55,.1) for i,z in enumerate(np.arange(np.ceil(C[16]*2.6)/2.6,C[17]-.1,1/2.6))]
[add(fx,pop(500+i*45),C[17]+.12+i*.05,.55,np.sin(i*2)*.5) for i in range(11)];sparkle(C[17]+.7,7,.2);add(fx,buzz(.5,118),C[17]+.1,.2)
add(fx,slide(1300,320,.2),C[18],.25);add(fx,thud(64),C[18]+.2,1.4);add(fx,creak(.4),C[18]+.28,.9);[(add(fx,creak(.24),z,.9,-.3),add(fx,thud(90),z,.5)) for z in np.arange(C[19]+.1,C[20]-.15,.449)]
add(fx,squeak(2,1200),C[20]+.05,.2);q=wt('c1')[4]-.02;add(fx,slide(1500,350,.28),q-.28,.3);add(fx,boom(.9,150,34),q,1.4);[add(fx,ice(),q+i*.045+rg.uniform(0,.03),.9*(.9**i),np.sin(i*2)*.7) for i in range(14)]
add(fx,boing(.4,260),C[22]+.05,.5);[add(fx,rubber(.14,500),C[22]+.1+i*.17,.25) for i in range(3)];add(fx,slide(900,260,1.4),C[23]+.1,.14);[add(fx,tick(2300),C[23]+i*.2,1.1,-.5) for i in range(8)]
q=wt('c2')[11]-.05;[fwk(q+i*.22,.85,(-1)**i*.5) for i in range(7) if q+i*.22<C[25]];add(fx,crowd(C[25]-q+.1),q,.95);add(fx,gong(1.4),q,.3)
add(fx,gull(.3,1400),C[25]+.4,.25,.6);[add(fx,step(300),C[25]+.1+i*.2,.4) for i in range(4)];[add(fx,thud(110+i*15),C[26]+.26+i*.13,1.) for i in range(4)]
add(fx,bell(72,2.),wt('d1')[10]-.05,.5,-.4);[add(fx,tick(2000),C[27]+i*.25,.8,-.4) for i in range(7)];add(fx,slide(1100,420,.5),wt('d1')[15]-.1,.25);add(fx,pop(420),wt('d1')[15]+.45,.8)
add(fx,ocean(C[30]-C[28]),C[28],.5);add(fx,gull(.3,1500),C[28]+.25,.35,.6);add(fx,gull(.22,1700),C[28]+.7,.3,-.5);add(fx,creak(.3),C[28]+.3,.5);[add(fx,tick(1800+300*(i%2)),C[29]+.06+i*.07,.8) for i in range(9)];add(fx,bell(88,1.4),C[29]+.6,.5)
add(fx,slide(300,1800,C[31]-C[30]-.25),C[30]+.1,.18);sparkle(C[30]+.4,14,.14,.08);add(fx,pop(760),C[31]+.05,1.);add(fx,chomp(),wt('e1')[10],1.2);add(fx,crowd(1.),C[31]+.2,.4)
[add(fx,pop(520+i*90),C[32]+.05+i*.07,.8) for i in range(4)];sparkle(C[33]+.02,30,.2,.066);[add(fx,ice(),C[33]+.2+i*.33,.4,(-1)**i*.6) for i in range(5)]
add(fx,crowd(C[35]-C[34]),C[34],.4);[(add(fx,creak(.14),C[35]+.05+i*.09,.6),add(fx,pop(420+i*70),C[35]+.14+i*.09,.8)) for i in range(4)]
add(fx,slide(1300,420,.24),C[36],.25);add(fx,creak(.3),C[36]+.25,.8);sparkle(C[36]+.3,7,.18);add(fx,slide(1500,500,.35),C[37]+.08,.25);add(fx,water(.6),C[37]+.46,1.3);add(fx,splat(),C[37]+.46,.8)
add(fx,creak(.3),C[38]+.26,.8);add(fx,thud(70),C[38]+.24,.9);[add(fx,flip()*1.4,C[38]+.4+i*.22,1.,.4) for i in range(3)]
[add(fx,tick(2000+300*(i%2)),C[39]+.06+i*.06,.8) for i in range(10)];add(fx,bell(84,1.6),C[39]+.72,.4);add(fx,pop(640),wt('f3')[3]-.02,.9);add(fx,crowd(C[41]-C[40]),C[40],.4);fwk(C[40]+.5,.35,.3)
[(add(fx,creak(.16),C[41]+.45+i*.28,.6),add(fx,pop(500+i*130),C[41]+.6+i*.28,.9,-.5+i*.5)) for i in range(3)]
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
fwk(K['z1'][0]+.6,.4,-.5);fwk(K['z2'][1]+.2,.7,.3)
exec(open('voc.py').read())
