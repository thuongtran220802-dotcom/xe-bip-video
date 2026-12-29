import os,sys
exec(open('snd.py').read())
C=[0]+[q[0] for q in TR]+[END]
assert len(C)==50
P5=[0,2,4,7,9]
MEL=[[72,None,74,76,79,None,76,74,72,None,69,72,74,None,None,None],[79,81,79,76,None,74,76,None,79,None,84,81,79,None,76,None],[84,None,81,79,None,81,84,None,86,84,81,79,81,None,None,None],[76,74,72,None,69,None,72,74,76,79,76,None,74,None,72,None]]
CC2={'C':(36,[60,64,67]),'Am':(33,[57,60,64]),'F':(41,[60,65,69]),'G':(43,[62,67,71]),'Dm':(38,[62,65,69])}
def isan(t0,t1,ch=('C','Am'),lead='r',g=.34,dr=1,v=0,up=0,b=.32):
    e=b/2;t1-=.05
    for i in range(int((t1-t0)/e+.01)):
        q=t0+i*e;j=i%8;r,c=CC2[ch[(i//8)%len(ch)]]
        if j in(0,4):add(mus,kick,q,.62*dr)
        if j in(2,6):add(mus,clap(),q,.34*dr);add(mus,conga(240),q,.4*dr,-.3)
        if j in(3,7):add(mus,conga(170 if j==3 else 300),q,.34*dr,.3)
        if j%2==1:add(mus,ching(j in(3,7)),q,.13*dr,.45)
        add(mus,shaker(),q,.18*dr,-.4)
        if j in(0,3,6):add(mus,upbass(r+up+(0 if j<6 else 7),e*2.2),q,.62)
        if j in(2,5):add(mus,khaen([m+up for m in c],e*1.1),q,.36,-.35)
        m=MEL[v][i%16]
        if m:
            m+=up;x=ranat(m) if lead=='r' else khim(m,.5) if lead=='k' else khaen([m-12,m],e*1.7) if lead=='h' else flute(m,e*1.8) if lead=='f' else steel(m,.5)
            add(mus,x,q,g*(1.5 if lead=='r' else 1.2 if lead=='k' else .9),.2)
            if lead=='r':add(mus,ranat(m-12),q,g*.8,.2)
def sneak(t0,t1,root=45,b=.3,g=1,seq=(0,3,5,6,7,6,5,3),mel=None,dr=1):
    e=b/2;t1-=.05
    for i in range(int((t1-t0)/e+.01)):
        q=t0+i*e
        if i%2==0:add(mus,upbass(root-12+seq[(i//2)%len(seq)],.24),q,.7*g);add(mus,pizz(root+12+seq[(i//2)%len(seq)],.2),q,.3*g,-.3)
        if i%4==2:add(mus,rim(),q,.8*dr,.3)
        if i%4==0:add(mus,kick,q,.4*dr)
        add(mus,brush(.05),q,.28*dr if i%2 else .14*dr)
        if mel and mel[i%len(mel)] is not None:add(mus,clar(root+24+mel[i%len(mel)],e*1.3),q,.34,.25)
def swag(t0,t1,up=0):
    b=.36;t1-=.05
    for i in range(int((t1-t0)/(b/2)+.01)):
        q=t0+i*b/2
        if i%4==0:add(mus,upbass(33+up if (i//4)%2==0 else 40+up,.3),q,.8);add(mus,kick,q,.6)
        if i%4==2:add(mus,uke([57+up,60+up,64+up],.2),q,.6,-.2);add(mus,rim(),q,.9)
    for m,p,d in((76,0,.3),(81,.36,.5),(79,.9,.16),(76,1.08,.3)):
        if t0+p<t1-.1:add(mus,whistle(mid(m+up),mid(m+up),d),t0+p,.2,.2)
def wah(t0):wahwah(t0)
S_=[None]*49
isan(C[0],C[1],('C','Am'),'r',.36,1,0);[add(mus,khaen(ms,d),C[1]+z,.6) for ms,d,z in(([60,64,67],.18,.0),([64,67,72],.16,.24),([67,72,76],.36,.42))];isan(C[1]+.0,C[2],('F',),'k',.2,1.1,1)
sneak(C[2],C[3],45,.26,1,mel=[0,None,3,None,5,6,7,None]);wah(C[3]+.08)
add(mus,pad([45,52,57,60,64],C[5]-C[4]),C[4],.42);[add(mus,khim(m,.8),C[4]+.1+i*.2,.34,np.sin(i*2)*.6) for i,m in enumerate((69,72,76,79,76,81,79,84)) if C[4]+.1+i*.2<C[5]-.1]
add(mus,gong(),C[5],.5);isan(C[5],C[6],('C',),'f',.34,1.1,1)
[add(mus,upbass(36+(i%2)*1,.12),C[6]+i*.13,.6) for i in range(int((C[7]-C[6]-.05)/.13))];sneak(C[7],W_('a1',9),43,.24,1,(0,0,3,0,5,0,6,5));sneak(W_('a1',9),C[8],46,.24,1,(0,0,3,0,5,0,6,5),mel=[12,None,11,None])
t=W_('a2',3);[add(mus,pizz(m,.25),C[8]+i*.17,.55,(-1)**i*.3) for i,m in enumerate((52,59,55,59,51,58,54,58)) if C[8]+i*.17<t-.08];[add(mus,upbass(m,.2),C[8]+i*.34,.6) for i,m in enumerate((40,43,39,42)) if C[8]+i*.34<t-.1];isan(t-.02,C[9],('C','G'),'r',.36,1.2,2,0,.26)
isan(C[9],C[10],('G','C'),'h',.34,1.1,1);[(add(mus,brass([31,38,43],.3),C[10]+i*.32,.42),add(mus,taiko(56),C[10]+i*.32,.9)) for i in range(2)]
isan(C[11],C[12],('C','F'),'k',.32,1,3);t=W_('b1',10);[add(mus,pizz(m,.25),C[12]+i*.15,.5) for i,m in enumerate((60,61,62,63,64,65,66,67)) if C[12]+i*.15<t-.06];add(mus,brass([46,52,58],.5),t,.4);add(mus,kick,t,1);wahwah(t+.1,mus,.24,(66,65))
sneak(C[13],C[14],45,.32,1);sneak(C[14],C[15],45,.3,1,mel=[0,3,None,5,6,None,5,3])
for i,(u_,ld) in enumerate(((0,'r'),(2,'f'),(4,'k'))):isan(C[15+i],C[16+i],('C',),ld,.36,1.2,i,u_,.28)
wah(C[18]+.05)
sneak(C[19],C[20],47,.32,1,mel=[None,None,0,1,None,None,3,2]);wahwah(C[20]+.05,mus,.34,(55,54,53,50));add(mus,brass([42,48,54],.55),C[21],.4)
[add(mus,uke(c,.4),C[22]+i*.24,.5,-.2) for i,c in enumerate(([60,64,67],[67,72,76],[67,72,76],[59,62,67],[67,71,74])) if C[22]+i*.24<C[23]-.05];[add(mus,upbass(m,.4),C[22]+i*.72,.7) for i,m in enumerate((36,31)) if C[22]+i*.72<C[23]-.1]
isan(C[23],C[24],('C','F'),'s',.4,1.25,2,0,.26);isan(C[24],C[25],('G',),'r',.36,1.1,3)
dream(C[25],C[26]-.05,[48,55,60,64],(72,79,76,84,81,79,88,84),.5,.15)
for i,(ms,d) in enumerate((([48,60,64,67],.3),([48,60,64,67],.14),([48,60,64,67],.14),([53,65,69,72],.34),([55,67,71,74],.34),([60,72,76,79],.34))):
    z=(0,.32,.48,.64,.98,1.3)[i]
    if C[26]+z<C[27]-.1:add(mus,brass(ms,d),C[26]+z,.4);add(mus,sn,C[26]+z,.35);add(mus,kick,C[26]+z,.7)
[add(mus,bell(m,.8),C[27]+i*.16,.24,np.sin(i)) for i,m in enumerate((84,88,91,96,91,88,86,91)) if C[27]+i*.16<C[28]-.08];add(mus,pad([53,57,60,64],C[28]-C[27]),C[27],.4)
for i in range(3):add(mus,brass([m+i*2 for m in(48,55,60,64)],.3),C[28+i],.4);add(mus,taiko(70),C[28+i],.9);[add(mus,ranat(72+i*2+k_),C[28+i]+.12+j_*.08,.5) for j_,k_ in enumerate((0,4,7,12))]
sneak(C[31],C[32],48,.22,1,(0,0,3,3,5,5,6,6),mel=[12,11,10,9,8,7,6,5])
add(mus,pad([45,52,57,59],C[33]-C[32]),C[32],.4);[add(mus,khim(m,.8),C[32]+.05+i*.25,.3) for i,m in enumerate((81,76,72,69,71)) if C[32]+.05+i*.25<C[33]-.1];add(mus,pad([44,50,56,62],C[34]-C[33]),C[33],.42);[add(mus,upbass(33,.2),C[33]+.05+i*.3,.6) for i in range(5) if C[33]+.05+i*.3<C[34]-.1]
swag(C[35],C[36]);[add(mus,pizz(m,.3),C[36]+i*.2,.5) for i,m in enumerate((57,60,63,66,69,72)) if C[36]+i*.2<C[37]-.06];add(mus,crash,C[37],.3);isan(C[37],C[38],('C','G'),'h',.36,1.2,2,0,.28)
add(mus,bell(96,1.0),C[38]+.05,.3);[add(mus,upbass(m,.2),C[38]+z,.6) for m,z in((36,.05),(36,.4))];isan(C[39],C[40],('C','F'),'k',.36,1.1,3)
isan(C[40],C[41],('F','G'),'h',.34,1,1);swag(C[41],C[42]);swag(C[42],C[43],3)
for i in range(int((C[44]-C[43]-.05)/.12)):
    q=C[43]+i*.12
    if i%4==0:add(mus,kick,q,1.)
    if i%4==2:add(mus,hat,q,.5);add(mus,clap(),q,.5 if i%8==6 or i%8==2 else 0)
    add(mus,sub([33,33,45,33][i%4],.14),q,.6);add(mus,trump([69,72,76,81][(i//2)%4],.12),q,.2 if i%2==0 else 0,.3)
isan(C[44],C[45],('C','Am'),'s',.34,1,0)
[add(mus,clar(m,.3),C[45]+i*.26,.36) for i,m in enumerate((69,68,67,64)) if C[45]+i*.26<C[46]-.1];add(mus,pad([45,52,57,60],C[46]-C[45]),C[45],.45)
[add(mus,uke(c,.26,i%2),C[46]+i*.17,.5,-.2) for i,c in enumerate(([60,64,67],[60,64,67],[65,69,72],[60,64,67],[67,71,74],[72,76,79])) if C[46]+i*.17<C[47]-.05];add(mus,upbass(36,.4),C[46],.7);add(mus,upbass(41,.4),C[46]+.5,.7);[add(mus,whistle(mid(m),mid(m),.2),C[46]+z,.18) for m,z in((84,.1),(88,.35),(91,.6))]
isan(C[47],C[48],('C','Am','F','G'),'r',.36,1.1,1);isan(C[48],END-.55,('C','F','G','C'),'r',.36,1.1,0);add(mus,crash,C[48],.3)
[add(mus,ranat(m,.8),END-.72+i*.03,.4) for i,m in enumerate((60,64,67,72,76,79,84))];add(mus,gong(1.0),END-.7,.4)
# ---- tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.38,a_,z_,.5),q[0]-.19,.55,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.8)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.4)
    add(fx,drop(440+hash(q[1])%5*60),q[0]+.12,.4)
def grunt(f0=150,d=.16):t=T(d);u=t/d;p=2*np.pi*np.cumsum(f0*(1+.5*np.sin(np.pi*u)))/SR;return bp(sum(np.sin(p*k)/k**.7 for k in range(1,12)),200,1800)*np.sin(np.pi*u)**.6*.5
def chirp(d=.12,f0=900):t=T(d);u=t/d;return np.sin(2*np.pi*np.cumsum(f0*(1+.8*u))/SR)*np.sin(np.pi*u)*.5
def cric(d):t=T(d);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*(np.sin(2*np.pi*1.9*t)>.1)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.25
def propel(d,f0=170):t=T(d);return bp(np.tanh(2*np.sin(2*np.pi*np.cumsum(f0*(1+.06*np.sin(2*np.pi*2.3*t)))/SR)),150,2600)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.4
def ring_(d=.5):t=T(d);return (np.sin(2*np.pi*1900*t)+np.sin(2*np.pi*2400*t))*(np.sin(2*np.pi*24*t)>0)*np.minimum(1,(d-t)*30)*.4
def rain(d):t=T(d);return bp(rg.standard_normal(len(t)),2500,9000)*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)*.5
for a_,b_ in((C[2],C[6]),(C[8],C[11]),(C[13],C[15]),(C[31],C[33]),(C[34],C[38])):add(fx,cric(b_-a_),a_,.5,.5)
[add(fx,step(260),.08+i*.18,1.,(-1)**i*.3) for i in range(9)];add(fx,grunt(),.35,.5);add(fx,grunt(170),C[1]+.25,.5)
add(fx,propel(C[3]-C[2]),C[2],.45,-.3);[add(fx,step(300),C[2]+.1+i*.12,.7,np.sin(i*2)*.7) for i in range(12)];add(fx,pop(500),C[3]+.2,.9);add(fx,slide(300,900,.25),C[3]+.1,.15)
add(fx,wind(C[5]-C[4]),C[4],.25);add(fx,flip(),C[5]+.1,.8);add(fx,flip(),C[5]+.45,.7)
[add(fx,tick(2200+(i%2)*300),C[6]+i*.13,1.) for i in range(8)];[add(fx,ring_(.22),C[6]+z,.3) for z in(.1,.4,.7)];add(fx,ring_(.6),W_('a1',9),.6);[add(fx,slide(700,1050,.3),C[7]+.1+i*.36,.12,(-1)**i*.6) for i in range(4)]
add(fx,slide(380,620,.4),C[8]+.05,.22);[add(fx,step(230),C[8]+.3+i*.15,.7,np.sin(i)*.4) for i in range(6)];t=W_('a2',3);[add(fx,step(280),t+i*.09,1.,(-1)**i*.4) for i in range(11)];add(fx,grunt(190),t+.1,.5)
[add(fx,step(150),C[9]+.1+i*.42,1.2) for i in range(3)];add(fx,grunt(120,.3),C[9]+.3,.6);add(fx,boom(.7,170,40),C[10]+.05,1.1);add(fx,grunt(95,.35),C[10]+.25,.8)
t=W_('b1',5);[add(fx,pop(480+i*110),t+i*.06,.8,-.4+i*.27) for i in range(4)];t=W_('b1',10);add(fx,boom(.5,200,50),t-.02,1.1);[add(fx,rubber(.12,300+i*40),t+.12+i*.13,.35) for i in range(4)];add(fx,splat(),t+.1,.5)
def sniff():n=int(.13*SR);e=np.linspace(0,1,n);return bp(rg.standard_normal(n),1200,6000)*np.sin(np.pi*e)**1.5*.8
[add(fx,sniff(),C[13]+.12+i*.21,.9,(-1)**i*.5) for i in range(6)];[add(fx,sniff(),C[14]+.3+i*.23,.6,(-1)**i*.5) for i in range(4)];[add(fx,step(260),C[14]+.1+i*.13,.8,-.7+i*.14) for i in range(9)]
[add(fx,flip(),C[15]+.05+i*.1,1.,np.sin(i*2)*.6) for i in range(5)];[add(fx,water(.4),C[16]+.05+i*.3,1.,(-1)**i*.4) for i in range(2)];add(fx,propel(C[18]-C[17],190),C[17],.8);[add(fx,buzz(.12,130),C[18]+.16+i*.16,.7,(-1)**i*.4) for i in range(2)]
add(fx,ocean(C[21]-C[19]),C[19],.35);[add(fx,step(200),C[19]+.2+i*.16,.6) for i in range(5)];add(fx,splat(),C[20]+.05,1.2);[add(fx,rubber(.3,160),C[20]+.25,.5) for _ in range(1)];add(fx,buzz(.7,230),C[20]+.25,.22,.5)
add(fx,crash,C[21],.25);add(fx,grunt(90,.5),C[22]+.3,.7);[add(fx,chirp(.1,1600),C[22]+.2+i*.4,.25,.6) for i in range(3)];[add(fx,water(.5),C[23]+.05+i*.24,.9,np.sin(i*2)*.4) for i in range(4)]
add(fx,boing(.4,240),C[24]+.15,.6);add(fx,ocean(C[26]-C[25]),C[25],.25);[add(fx,drop(380+(i*97)%420),C[25]+.05+i*.13,.6,np.sin(i*2)*.7) for i in range(12)];t=W_('d2',7);add(fx,bell(91,1.),t,.35);add(fx,pop(700),t,.7)
add(fx,crash,C[26],.3);[add(fx,squeak(1,2400),C[26]+.15,.3,-.7),add(fx,squeak(2,1700),C[26]+.5,.35,-.3)];t=W_('d3',3);add(fx,boom(.6,190,45),t,1.);add(fx,bell(96,1.2),t+.35,.3);add(fx,squeak(3,1800),C[27]+.15,.5,-.4);add(fx,grunt(180,.2),C[27]+.6,.5,.3)
[add(fx,flip(),C[28+i]+.02,1.3) for i in range(3)];[add(fx,pop(500+i*120),C[28+i]+.1,.8) for i in range(3)];[add(fx,pop(700+(i*131)%600),C[31]+.05+i*.09,.4,np.sin(i*2)*.8) for i in range(11)]
[add(fx,tick(2000),C[32]+i*.2,.9) for i in range(6)];add(fx,bell(72,1.6),C[32]+.05,.3);add(fx,flip(),C[33]+.05,1.2);[add(fx,tick(1700),C[33]+.1+i*.25,.8) for i in range(5)]
[(add(fx,boom(.5,150,42),W_('e3',i)+.03,1.4,(-1)**i*.3),add(fx,step(120),W_('e3',i)+.03,1.5)) for i in range(3)];[add(fx,step(210),C[35]+.1+i*.28,1.1,(-1)**i*.3) for i in range(4)]
[add(fx,tick(1500),C[36]+.2+i*.4,.5) for i in range(3)];add(fx,slide(260,520,.35),C[37]+.02,.3);add(fx,chirp(.2,700),C[37]+.3,.5);add(fx,bell(91,1.),C[37]+.2,.3)
[add(fx,chomp(),C[38]+.12+i*.14,1.2) for i in range(4)];[add(fx,step(240),C[39]+.08+i*.17,.8,(-1)**i*.3) for i in range(6)];add(fx,pop(600),C[39]+.1,.7)
def haha(n=5,f0=300):
    o=np.zeros(int(.13*n*SR)+4000)
    for i in range(n):x=grunt(f0*(1.1-.04*i),.09);k=int(i*.13*SR);o[k:k+len(x)]+=x
    return o
add(fx,haha(6,310),C[40]+.1,.45,-.5);add(fx,haha(6,250),C[40]+.18,.45,.5);[add(fx,step(250),C[41]+.05+i*.16,.9) for i in range(4)];[add(fx,step(250),C[42]+.05+i*.16,.9) for i in range(4)];add(fx,crash,C[43],.4);add(fx,slide(1400,500,.2),C[43]+.02,.15);add(fx,bell(98,.8),C[43]+.24,.35)
[add(fx,pop(520+i*100),C[44]+.05+i*.11,.8,(-1)**i*.3) for i in range(5)];add(fx,rain(C[46]-C[45]),C[45],.8);add(fx,thunder(.9),C[45]+.02,.5);add(fx,water(.6),C[46]+.05,.9);add(fx,grunt(200,.3),C[46]+.4,.5)
t=W_('g1',2);[add(fx,pop(500+i*110),t+i*.2,.9,-.5+i*.5) for i in range(3)];add(fx,grunt(150,.2),K['g1'][1]-.3,.5)
for x_,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',x_),1.);add(fx,bell(m,1.2),kk('z2',x_)+.03,.32)
add(fx,grunt(190,.2),K['z2'][1]+.12,.5,.4);add(fx,chirp(.14,800),K['z2'][1]+.36,.5,.4)
exec(open('voc.py').read())
