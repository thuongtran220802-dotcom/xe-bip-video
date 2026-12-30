exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==43,len(C)
# ---- nhạc riêng của tập: điệu baila 6/8 vui kiểu đảo Sri Lanka: trống da, ghi ta gảy, kèn, sáo; tuba cho bước chân voi
AC={'C':(36,[60,64,67]),'G':(43,[59,62,67]),'F':(41,[60,65,69]),'Am':(45,[60,64,69]),'D':(38,[62,66,69]),'E':(40,[59,64,68]),'Dm':(38,[62,65,69]),'A':(45,[61,64,69])}
def tuba(m,d=.22):t=T(d);p=2*np.pi*np.cumsum(mid(m)*(1-.08*np.exp(-t*30)))/SR;return bp(np.tanh(1.6*sum(np.sin(p*k)/k**1.1 for k in range(1,9))),40,900)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*np.exp(-t*2)*.7
def rab(f=170,d=.2,op=1):t=T(d);return np.sin(2*np.pi*(f*t+f*.3*(1-np.exp(-45*t))/45))*np.exp(-t*(14 if op else 34))+.35*bp(rg.standard_normal(len(t)),700,4200)*np.exp(-t*70)
def gtr(ms,d=.26,up=0):
    o=np.zeros(int((d+.05)*SR))
    for i,m in enumerate(ms if not up else ms[::-1]):
        k=(m,d,'g')
        if k not in PC:PC[k]=pluck(m,d,1.0)
        j=int(i*.007*SR);x=PC[k];o[j:j+len(x)]+=x[:len(o)-j]
    return o/len(ms)*1.7
def shen(m,d):
    t=T(d);f=mid(m)*(1-.05*np.exp(-t*26))*(1+.009*np.sin(2*np.pi*6*t)*np.minimum(1,t*5));p=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(p*k)*g for k,g in((1,.5),(2,1),(3,.8),(4,.6),(5,.45),(6,.3),(7,.2)));return bp(np.tanh(x*.8),350,5200)*np.minimum(1,t*45)*np.minimum(1,(d-t)*22)*.36
def fid(m,d):t=T(d);v=mid(m)*(1+.01*np.sin(2*np.pi*6.2*t)*np.minimum(1,t*6));p=2*np.pi*np.cumsum(v)/SR;return bp(sum(np.sin(p*k)/k for k in range(1,16)),260,5500)*np.minimum(1,t*28)*np.minimum(1,(d-t)*20)*.5
def voi_(d=.8,f0=330,f1=620,g=1):
    t=T(d);u=t/d;f=(f0+(f1-f0)*np.sin(np.pi*np.minimum(1,u*1.25)*.5)**.8)*(1-.25*np.maximum(0,u-.7)/.3)*(1+.03*np.sin(2*np.pi*27*t));p=2*np.pi*np.cumsum(f)/SR
    x=np.tanh(2.2*sum(np.sin(p*k)/k**.55 for k in range(1,14)));x=bp(x,420,3400)+.3*bp(rg.standard_normal(len(t)),900,4200)*np.sin(np.pi*u);return x*np.minimum(1,t*22)*np.minimum(1,(d-t)*9)*.42*g
ML=[[76,None,79,84,None,83,81,None,79,76,None,None],[74,None,77,81,None,79,77,None,76,74,None,None],[72,74,76,79,None,76,81,None,79,76,74,72],[84,None,83,84,None,86,88,None,84,79,None,None]]
def baila(t0,t1,ch=('C','G'),lead='t',g=.34,dr=1,v=0,up=0,e=.135):
    t1-=.04
    for i in range(int((t1-t0)/e+.01)):
        q=t0+i*e;j=i%6;r,c=AC[ch[(i//6)%len(ch)]];c=[m+up for m in c]
        if j==0:add(mus,kick,q,.62*dr);add(mus,upbass(r+up,e*2.6),q,.72)
        if j==3:add(mus,kick,q,.4*dr);add(mus,upbass(r+up+7,e*2.4),q,.6)
        if j in(2,5):add(mus,clap(),q,.3*dr)
        if j in(1,2,4,5):add(mus,gtr(c,.2,j in(2,5)),q,.5 if j in(1,4) else .36,-.35)
        add(mus,rab([150,235,270,170,235,290][j],.18,j in(0,3)),q,[.5,.22,.36,.44,.22,.4][j]*dr,.35);add(mus,shaker(),q,.22*dr,-.2)
        m=ML[v][i%12]
        if m:
            m+=up;x=trump(m,e*1.7) if lead=='t' else shen(m,e*1.6) if lead=='s' else fid(m,e*1.8) if lead=='f' else flute(m+12,e*1.8) if lead=='l' else accor([m-12,m],e*1.8) if lead=='a' else marim(m,.4);add(mus,x,q,g*(1.5 if lead=='m' else 1),.2)
def drums(t0,t1,P='x..x..x.x.x.',st=.11,g=1):
    for i in range(int((t1-t0-.04)/st)):
        k=P[i%len(P)]
        if k=='x':add(mus,rab(130,.25),t0+i*st,.9*g,.2);add(mus,kick,t0+i*st,.45*g)
        elif k=='o':add(mus,rab(250,.14,0),t0+i*st,.65*g,-.3)
        else:add(mus,rab(330,.1,0),t0+i*st,.24*g,-.3)
def steps(t0,t1,ms,d=.2,g=.8,off=None):
    for i in range(int((t1-t0-.04)/d)):
        m=ms[i%len(ms)]
        if m:add(mus,tuba(m,d*.85),t0+i*d,g)
        if off:add(mus,off(i),t0+i*d+d/2,.4,.3)
def seqn(f_,t0,t1,ms,st,g=.4,d=None,sw=.5):
    for i,m in enumerate(ms):
        if m and t0+i*st<t1-.05:add(mus,f_(m,d or st*1.7),t0+i*st,g,np.sin(i*1.7)*sw)
def stab(t0,L):
    for ms,d,z in L:add(mus,brass(ms,d),t0+z,.4);add(mus,kick,t0+z,.8);add(mus,sn,t0+z,.4)
baila(C[0],C[1],('C',),'t',.36,1.1,0);baila(C[1],C[2],('F',),'s',.34,1.2,3)
steps(C[2],C[3],(31,24,31,24),.26,1.0);drums(C[2],C[3],'x..x..',.13,.9);seqn(shen,C[3],C[4],(67,66,65,64,63,62,61,60),.13,.36);[add(mus,tuba(m,.14),C[3]+i*.26,.7) for i,m in enumerate((36,35,34,33)) if C[3]+i*.26<C[4]-.1]
seqn(khim,C[4],C[5],(60,67,72,76,79,76,72,67,60),.15,.45,.7);add(mus,pad([48,55,60,64],C[5]-C[4]),C[4],.5)
add(mus,pad([48,55,60,64,67,72,76],C[6]-C[5]+.1),C[5],.6);seqn(flute,C[5],C[6],(79,None,84,86,88,None,91),.14,.36,.3)
baila(C[6],C[7],('C','F'),'f',.36,1,2);baila(C[7],C[8],('G','C'),'m',.36,1.1,1)
for i in range(int((C[9]-C[8]-.05)/.24)):
    q=C[8]+i*.24;add(mus,sn,q,.4);add(mus,sn,q+.12,.16);add(mus,tuba((36,31)[i%2],.18),q,.7);m=(72,72,76,72,79,76,72,67)[i%8];add(mus,flute(m+12,.2),q,.34,.2)
seqn(pizz,C[9],C[10],(60,63,66,69,72,75,78),.105,.5,.25);stab(C[10],(([45,51,57,63],.3,0),));drums(C[10]+.35,C[11],'x.o.x.oo',.125,.9);add(mus,brass([45,52,57],.6),C[10]+.75,.28);seqn(fid,C[10]+.4,C[11],(69,70,69,68,69,72,71,70,69,68),.2,.32,.26)
add(mus,pad([45,48,52,57],C[12]-C[11]),C[11],.6);seqn(clar,C[11],C[12],(64,None,62,None,60,None,57),.17,.4,.32)
stab(C[12],(([46,52,58],.35,0),));steps(C[13],C[14],(33,32,36,35),.27,.8,lambda i:clar((57,60,63,56)[i%4],.13))
baila(C[14],C[15],('C',),'t',.4,1.3,3);[add(mus,ep([60,64,67],.3),C[15]+i*.3,.4,-.3) for i in range(6) if C[15]+i*.3<C[16]-.1];[add(mus,upbass(m,.25),C[15]+i*.3,.6) for i,m in enumerate((36,40,43,45,43,40)) if C[15]+i*.3<C[16]-.1];seqn(marim,C[15],C[16],(72,None,76,79,None,76,74,77,None,81,79,None),.15,.42,.4)
baila(C[16],C[17],('C','F'),'t',.4,1.4,2)
dream(C[17],C[18]-.05,[48,55,60,64],(72,79,76,84,81,88,79,84),.5,.14);seqn(bell,C[18],C[19],(84,79,76,79,88,84,79,91),.13,.26,.8);add(mus,pad([53,57,60,65],C[19]-C[18]),C[18],.5);[add(mus,upbass(m,.4),C[18]+i*.3,.5) for i,m in enumerate((29,36,33))]
steps(C[19]+.2,C[20],(24,None,24),.2,1.2);baila(C[20],C[21],('F','C'),'l',.38,1.2,0)
add(mus,pad([45,52,57,60,64],C[22]-C[21]),C[21],.55);seqn(fid,C[21],C[22],(69,None,72,71,69,None,67,None,64,None),.19,.34,.36);drums(C[21],C[22],'x...o...',.17,.6)
[add(mus,tuba(m,.3),C[22]+i*.24,.8) for i,m in enumerate((33,32,31,30)) if C[22]+i*.24<C[23]-.05];seqn(clar,C[22],C[23],(60,59,58,57),.24,.36,.3)
baila(C[23],C[24],('Am','G'),'t',.4,1.4,3,0,.115)
w=wt('c3');[(add(mus,brass([43+i*2,50+i*2,55+i*2,59+i*2],.24),w[i]-.02,.44),add(mus,kick,w[i]-.02,1.),add(mus,rab(110,.3),w[i]-.02,1.)) for i in range(3)]
baila(C[25],C[26],('G','D'),'a',.34,1.2,2);add(mus,pad([53,57,60,65,69],C[27]-C[26]),C[26],.5);seqn(trump,C[26],C[27],(65,None,69,72,None,77),.13,.4,.2);steps(C[26],C[27],(29,24),.26,.9)
baila(C[27],C[28],('C','F','G','C'),'f',.38,1.2,0)
steps(C[28],C[29],(33,36,32,35,31),.28,.7,lambda i:rim());seqn(pizz,C[28],C[29],(57,None,60,None,63,None,62,None,59,None,56),.14,.5,.25)
seqn(ep_:=(lambda m,d:ep([m,m+3,m+6],d)),C[29],C[30],(60,None,59,None,57),.2,.4,.4);wahwah(C[29]+.35,mus,.34)
stab(C[30],(([48,60,64,67],.16,0),([48,60,64,67],.12,.2),([53,60,65,69],.34,.4)))
seqn(marim,C[31],C[32],(72,79,76,84,79,88,84,91),.12,.42,.4);add(mus,pad([48,55,60,64],C[32]-C[31]),C[31],.5);drums(C[32],C[33],'x.o.x.oo',.13,.8);seqn(fid,C[32],C[33],(69,72,71,69,68,69,64),.19,.34,.32)
baila(C[33],C[34],('Am',),'s',.36,1.2,1)
dream(C[34],C[35]-.05,[45,52,57,60],(69,76,72,81,79,76,84,81),.5,.13);baila(C[35],C[36],('G','C'),'a',.36,1.3,3,0,.115)
[add(mus,tick(1500),C[36]+i*.09,.6) for i in range(12) if C[36]+i*.09<C[37]-.05];seqn(pizz,C[36],C[37],(60,62,64,65,67,69,71,72,74,76),.105,.45,.25);baila(C[37],C[38],('C','G'),'l',.38,1.2,2)
steps(C[38],C[39],(36,31,33,31),.23,.8,lambda i:clar((60,59,57,59)[i%4],.12));baila(C[39],C[40],('F','G'),'f',.38,1.1,0)
baila(C[40],C[41],('C','Am','F','G'),'l',.36,1.1,2);baila(C[41],END-.55,('C','F','G','C'),'t',.36,1.2,0);add(mus,crash,C[41],.3)
[add(mus,gtr([m,m+4,m+7],.4),END-.72+i*.05,.5) for i,m in enumerate((60,64,67))];add(mus,tuba(36,.4),END-.7,.9);add(mus,trump(84,.45),END-.7,.34);add(mus,crash,END-.7,.25)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
KD={'whip':0,'drop':1,'zoom':2,'spin':3,'shake':4,'blocks':2,'ink':1,'iris':3,'bars':4}
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+KD[q[1]]*60),q[0]+.12,.4)
def thud(f=120):t=T(.2);return np.sin(2*np.pi*(f*t+f*.8*(1-np.exp(-35*t))/35))*np.exp(-t*20)+.5*bp(rg.standard_normal(len(t)),200,1400)*np.exp(-t*50)
def motor(d,f=70):t=T(d);p=2*np.pi*np.cumsum(f*(1+.25*np.minimum(1,t*2)))/SR;return bp(np.tanh(2*sum(np.sin(p*k)/k**.5 for k in range(1,18)))*(1+.5*np.sin(2*np.pi*31*t)),70,1500)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.4
def bub(d):
    o=np.zeros(int(d*SR)+6000)
    for i in range(int(d*9)):x=drop(rg.uniform(300,900))*.6;k=int(rg.uniform(0,d)*SR);o[k:k+len(x)]+=x
    return o
def creak(d=.3):t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(60+90*t/d)/SR)),500,2600)*np.minimum(1,t*30)*np.minimum(1,(d-t)*20)*.3
for i,(a,b) in enumerate(((0,2),(10,12),(20,23),(23,26),(32,34),(35,36),(37,38),(40,41))):add(fx,ocean(C[b]-C[a]),C[a],.32)
for i in(5,8,9,26,27,29,38,39):add(fx,ocean(C[i+1]-C[i]),C[i],.2,.3)
add(fx,voi_(.75),.22,.75,.3);add(fx,water(.6),.1,.7,-.4);[add(fx,water(.35),C[1]+.05+i*.24,.6,-.3) for i in range(4)];add(fx,gull(.3,1500),.75,.35,-.7)
[(add(fx,boom(.5,120,38),C[2]+.02+i*.39,1.1),add(fx,thud(70),C[2]+.02+i*.39,1.)) for i in range(3)];w=wt('h2');[add(fx,buzz(.22,120),z,.9) for z in(C[3]+.2,w[7]+.12)];[add(fx,rubber(.18,600),z,.5) for z in(C[3]+.04,w[7]-.02)]
add(fx,gull(.3,1400),C[5]+.3,.35,.6);add(fx,gull(.22,1700),C[5]+.65,.3,.3);add(fx,bell(91,1.2),C[5]+.5,.25);add(fx,slide(1600,500,.2),C[6]+.55,.2);add(fx,thud(150),C[6]+.76,1.1);add(fx,bell(88,1.),C[6]+.78,.4)
[add(fx,flip()*1.4,C[7]+.14+i*.22,1.1) for i in range(2)];add(fx,bell(91,1.),C[7]+.62,.4);[add(fx,step(260),C[8]+i*.175,.8,(-1)**i*.3) for i in range(int((C[9]-C[8])/.175))]
add(fx,tick(1800),C[9]+.15,.8);add(fx,creak(.25),C[9]+.3,.6);w=wt('a2');add(fx,pop(760),w[4]-.05,.9);add(fx,voi_(.7,260,430),w[8]-.1,.55);[add(fx,water(.4),C[10]+.2+i*.33,.65,(-1)**i*.4) for i in range(7) if C[10]+.2+i*.33<C[11]-.1]
add(fx,voi_(.9,300,190),C[11]+.2,.55);[add(fx,bell(100+i*2,.5),C[11]+.1+i*.22,.14,np.sin(i*2)*.6) for i in range(6)];add(fx,squeak(2,1200),C[13]+.3,.35,-.4)
add(fx,voi_(.55,380,700),C[14]+.05,.8);[add(fx,pop(420+i*90),C[15]+.14+i*.12,.7) for i in range(4)];add(fx,bell(93,1.2),C[15]+.55,.35);add(fx,crash,C[16]+.15,.35);add(fx,boom(.5,150,45),C[16]+.2,.9)
def applause(d):
    n=int(d*SR);o=np.zeros(n+3000);c=clap()
    for i in range(int(d*70)):k=rg.integers(0,n-1);x=c[:3000]*rg.uniform(.3,1);o[k:k+len(x)]+=x[:len(o)-k]
    return o*.35
add(fx,applause(C[17]-C[16]),C[16],.7);add(fx,bub(C[19]-C[17]),C[17],.9);add(fx,slide(300,1200,.4),C[17]+.15,.2);add(fx,water(.5),C[17]+.6,.7);add(fx,wind(.5),C[18]+.2,.6)
add(fx,boom(.8,110,32),C[19]+.22,1.3);add(fx,creak(.35),C[19]+.3,.9);[add(fx,tick(900),C[19]+.3+i*.06,.6) for i in range(5)];[add(fx,rubber(.2,300+i*40),C[20]+.1+i*.26,.5) for i in range(4)];add(fx,voi_(.5,400,680),C[20]+.45,.5)
[add(fx,slide(700-i*90,520-i*90,.14),C[21]+.55+i*.5,.25) for i in range(3)];[add(fx,buzz(.12,150),C[22]+.05+i*.28,.7) for i in range(4)];add(fx,bub(.8),C[22]+.2,.8)
add(fx,motor(C[24]-C[23],85),C[23],.75);[add(fx,water(.45),C[23]+.25+i*.35,.8,(-1)**i*.4) for i in range(4)];add(fx,whistle(1200,1900,.25),C[23]+.1,.12)
w=wt('c3');[(add(fx,creak(.28),w[i]-.02,1.),add(fx,water(.35),w[i]+.05,.6)) for i in range(3)];add(fx,motor(C[26]-C[25],60),C[25],.5);[add(fx,tick(1700+300*(i%2)),C[25]+.05+i*.12,.7) for i in range(12) if C[25]+.05+i*.12<C[26]]
[(add(fx,thud(75),C[26]+.1+i*.28,1.),add(fx,water(.35),C[26]+.1+i*.28,.6)) for i in range(3)];add(fx,voi_(.7,360,700),C[27]+.35,.65);add(fx,applause(1.6),C[27]+.5,.45);add(fx,pop(520),C[27]+.1,.5)
[add(fx,pop(360+i*50),C[28]+.06+i*.09,.55) for i in range(9)];[add(fx,pop(600+i*80),C[28]+.75+i*.1,.6) for i in range(3)];add(fx,pop(640),C[30]+.05,.8)
[add(fx,thud(110+i*20),C[31]+.2+i*.07,1.) for i in range(4)];[add(fx,water(.5),C[32]+.1+i*.36,.6,.4) for i in range(4)];[add(fx,pop(420+i*40),C[33]+.03+i*.035,.4) for i in range(13)];add(fx,bell(93,1.),C[33]+.22,.4)
add(fx,bub(C[35]-C[34]),C[34],1.);[add(fx,rubber(.16,260+i*40),C[34]+.25+i*.3,.4) for i in range(3)];add(fx,creak(.3),C[34]+.4,.6);add(fx,motor(C[36]-C[35],60),C[35],.45);[add(fx,tick(1700+300*(i%2)),C[35]+.05+i*.1,.8) for i in range(14) if C[35]+.05+i*.1<C[36]]
[add(fx,flip(),C[36]+.04+i*.087,1.) for i in range(12)];add(fx,voi_(.5,400,700),C[37]+.08,.6,-.5);add(fx,voi_(.5,480,820),C[37]+.38,.55,.5)
add(fx,squeak(2,1500),C[38]+.5,.3);add(fx,whistle(1500,2300,.16),C[39]+.1,.2);add(fx,whistle(1500,2300,.3),C[39]+.32,.2);[add(fx,water(.4),C[39]+.5+i*.5,.45,.3) for i in range(3)]
[add(fx,pop(500+i*130),C[40]+.14+i*.25,.9,-.5+i*.5) for i in range(3)];add(fx,voi_(.5,340,560),K['g1'][1]-.25,.45,.4)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,voi_(.7,360,720),K['z2'][1]+.1,.7,.3)
exec(open('voc.py').read())
