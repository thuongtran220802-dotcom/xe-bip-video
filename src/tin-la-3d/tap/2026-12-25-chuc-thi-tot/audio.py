import numpy as np, wave, json
from scipy.signal import butter,sosfilt,resample_poly
J=json.load(open('t.json'));K=J['S'];END=J['END'];SR=44100;N=int(END*SR);rg=np.random.default_rng(11);B=.5
kk=lambda k,f=0:K[k][0]+(K[k][1]-K[k][0])*f
M=json.load(open('sh.json'));SH=M['SH'];TR=M['TR']
kk=lambda k,f=0:K[k][0]+(K[k][1]-K[k][0])*f
T=lambda d:np.arange(int(d*SR))/SR
mid=lambda m:440*2**((m-69)/12)
def bp(x,lo,hi):
    s=butter(2,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(2,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x)
mus=np.zeros((N+SR*5,2));fx=np.zeros((N+SR*5,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N or g==0:return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
t=T(.28);kick=np.sin(2*np.pi*(46*t+90/28*(1-np.exp(-28*t))))*np.exp(-t*12)
t=T(.2);sn=bp(rg.standard_normal(len(t)),900,7000)*np.exp(-t*24)*.7+np.sin(2*np.pi*195*t)*np.exp(-t*30)*.5
t=T(.06);hat=bp(rg.standard_normal(len(t)),7500,None)*np.exp(-t*70)
t=T(.18);jing=sum(np.sin(2*np.pi*f*t+rg.random()*6) for f in(5210,6130,7050,8240,9480))*np.exp(-t*24)*.2+bp(rg.standard_normal(len(t)),6000,None)*np.exp(-t*36)*.35
t=T(1.8);crash=bp(rg.standard_normal(len(t)),3500,None)*np.exp(-t*2.8)
def saw(f,t,n=10):return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,n) if f*k<15000)
def bell(m,d=1.2):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t+1.5*np.exp(-t*9)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4)+.25*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9))*np.minimum(1,t*900)
def pizz(m,d=.35):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*18)+.3*np.sin(6*np.pi*f*t)*np.exp(-t*30))*np.exp(-t*11)*np.minimum(1,t*500)
def bass(m,d=.42):
    t=T(d);return np.tanh(saw(mid(m),t,5)*1.1)*np.exp(-t*4)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)
def brass(ms,d):
    t=T(d);x=sum(saw(mid(m)*q,t,12) for m in ms for q in(.997,1.003));return bp(np.tanh(x*.45),120,3800)*np.minimum(1,t*30)*np.minimum(1,(d-t)*14)*np.exp(-t*.9)
def pad(ms,d):
    t=T(d);x=sum(np.sin(2*np.pi*mid(m)*q*t)+.3*np.sin(4*np.pi*mid(m)*q*t) for m in ms for q in(.996,1,1.004));return x/len(ms)*np.minimum(1,t*1.6)*np.minimum(1,(d-t)*1.6)
CH={'C':(48,[60,64,67]),'Am':(45,[60,64,69]),'F':(41,[60,65,69]),'G':(43,[59,62,67]),'Dm':(50,[62,65,69]),'Em':(52,[59,64,67])}
JB=[(0,76,1),(1,76,1),(2,76,2),(4,76,1),(5,76,1),(6,76,2),(8,76,1),(9,79,1),(10,72,1.5),(11.5,74,.5),(12,76,4),(16,77,1),(17,77,1),(18,77,1.5),(19.5,77,.5),(20,77,1),(21,76,1),(22,76,1),(23,76,.5),(23.5,76,.5),(24,79,1),(25,79,1),(26,77,1),(27,74,1),(28,72,4)]
JC=['C','C','C','C','F','C','G','C']
def groove(t0,t1,ch,kk_=1,h=1,s=1,j=1,b_=B,sw=0):
    n=int(round((t1-t0)/b_))
    for i in range(n):
        tt=t0+i*b_;r,c=CH[ch[(i//4)%len(ch)]]
        add(mus,kick,tt,(.85 if i%2==0 else .5)*kk_);
        if i%2:add(mus,sn,tt,.36*s)
        add(mus,hat,tt+b_*(.5+sw),.24*h,.3);add(mus,jing,tt,.3*j,-.35);add(mus,jing,tt+b_*(.5+sw),.2*j,-.35)
        add(mus,bass(r-12+(7 if i%4==2 else 12 if i%4==3 else 0)),tt,.34)
        for m in c:add(mus,pizz(m,.25),tt+b_*(.5+sw),.13,(m-64)/14)
def tune(t0,notes,g=.2,up=12,b_=B,tmax=99,lead=0):
    for p,m,d in notes:
        if t0+p*b_>=tmax:break
        add(mus,bell(m+up,max(.5,d*b_*1.4)),t0+p*b_,g,.15)
        if lead:add(mus,brass([m-12],d*b_*.95),t0+p*b_,lead,-.2)
def whoosh(d=.5,a=400,z=5000,up=.6):
    n=int(d*SR);x=rg.standard_normal(n);o=np.zeros(n);u=np.linspace(0,1,n)
    for k in range(12):
        c=a*(z/a)**(k/11);o+=bp(x,c*.7,min(c*1.5,20000))*np.exp(-((u-k/11)*7.5)**2)
    return o*np.where(u<up,(u/up)**1.6,((1-u)/(1-up))**1.3)
def pop(f=520):t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)*np.minimum(1,t*600)
def boom(d=1.0,f0=150,f1=36):t=T(d);return np.tanh(2*np.sin(2*np.pi*(f1*t+(f0-f1)/9*(1-np.exp(-9*t))))*np.exp(-t*4)+.6*bp(rg.standard_normal(len(t)),60,900)*np.exp(-t*7))

# nhạc: ban nhạc học đường vui tươi, tự sáng tác
def marim(m,d=.5):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.45*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*60))*np.minimum(1,t*900)
def clap():
    n=int(.16*SR);e=np.arange(n)/SR;x=bp(rg.standard_normal(n),900,5200);return x*(np.exp(-e*34)+.7*(e>.012)*np.exp(-(e-.012)*60)+.6*(e>.024)*np.exp(-(e-.024)*26))*.6
def wood(f=900):t=T(.08);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.4*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*80)
def step():n=int(.05*SR);return bp(rg.standard_normal(n),200,1400)*np.exp(-np.arange(n)/SR*75)
def boing(d=.5,f=190):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*7)*np.sin(2*np.pi*13*t)))/SR)*np.exp(-t*7)
def slide(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def noise(d,lo,hi,dec=30):n=int(d*SR);return bp(rg.standard_normal(n),lo,hi)*np.exp(-np.arange(n)/SR*dec)
def jet(d,up=1):
    n=int(d*SR);e=np.arange(n)/SR;u=e/d;x=bp(rg.standard_normal(n),120,900)*1.4+bp(rg.standard_normal(n),1000,5000)*.5+.25*np.sin(2*np.pi*np.cumsum((900+500*u*up))/SR);return x*np.minimum(1,e*5)*np.minimum(1,(d-e)*4)
def siren(d):
    e=np.arange(int(d*SR))/SR;f=760+320*np.sin(2*np.pi*1.7*e);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.35*np.sin(3*p))*np.minimum(1,e*6)*np.minimum(1,(d-e)*6)
def cheerS(d):n=int(d*SR);e=np.arange(n)/SR;return (bp(rg.standard_normal(n),450,1500)+.6*bp(rg.standard_normal(n),1500,3800))*(1+.25*np.sin(2*np.pi*5*e)+.2*np.sin(2*np.pi*7.3*e))*np.minimum(1,e*5)*np.minimum(1,(d-e)*4)
def bellS(d=.8):t=T(d);return (np.sin(2*np.pi*1480*t)+.7*np.sin(2*np.pi*1865*t))*(.5+.5*np.sign(np.sin(2*np.pi*18*t)))*np.minimum(1,(d-t)*10)
def ding(m=88):return bell(m,1.4)
CC={'G':(43,[62,67,71]),'D':(38,[62,66,69]),'Em':(40,[64,67,71]),'C':(36,[60,64,67]),'Am':(45,[60,64,69]),'Bm':(47,[62,66,71]),'E':(40,[59,64,68]),'Gm':(43,[62,67,70])}
B=.24
HK=[[79,None,83,79,86,None,83,None],[81,None,78,81,86,None,81,None],[79,76,79,83,None,83,81,79],[76,None,79,76,84,83,81,None]]
def pop_(t0,t1,ch,g=.22,b=B,dr=1,mel=1,up=0,off=0):
    n=int(round((t1-t0)/b))
    for i in range(n):
        tt=t0+i*b;q=i%8;r,c=CC[ch[(i//8)%len(ch)]]
        if q in(0,3,4):add(mus,kick,tt,(.8 if q!=3 else .45)*dr)
        if q in(2,6):add(mus,clap(),tt,.5*dr,.1);add(mus,sn,tt,.22*dr)
        add(mus,hat,tt,(.22 if q%2 else .13)*dr,.35)
        if q in(0,3,6):add(mus,bass(r-(0 if r<44 else 12)+(7 if q==6 else 0),b*1.8),tt,.4)
        if q%2==1:
            for m in c:add(mus,pizz(m,.2),tt,.14,(m-64)/12)
        m=HK[(i//8+off)%4][q]
        if mel and m and tt<t1-.05:add(mus,marim(m+up-12,.45),tt,g,-.2);add(mus,bell(m+up,.5),tt,g*.45,.25)
def tense(t0,t1,root=40,st=.2,g=.4):
    P=[0,None,0,3,None,0,5,None,0,None,0,6,5,3,None,-1];n=int((t1-t0)/st)
    for i in range(n):
        q=P[i%16]
        if q is not None:add(mus,pizz(root+q,.35),t0+i*st,g);add(mus,marim(root+q+24,.25),t0+i*st,.1,.4)
        add(mus,hat,t0+i*st,.2 if i%2 else .1,-.3)
        if i%4==0:add(mus,kick,t0+i*st,.5)
        if i%8==4:add(mus,wood(700),t0+i*st,.25,.5)
MC=['G','D','Em','C']
add(mus,crash,0,.35);add(mus,brass([43,50,55,58,62],.9),0,.26);tense(0,SH[1]-.05,43,.17,.44)
pop_(SH[1],SH[2]-.05,MC,.22);add(mus,pad([52,55,59,64],SH[3]-SH[2]),SH[2],.28);tense(SH[2],SH[3]-.1,40,.24,.3)
for i in range(18):add(mus,sn,SH[3]+.1+i*.105,.05+.012*i)
add(mus,pad([40,47,52,55],SH[4]-SH[3]+.1),SH[3],.3);t=kk('a0',.66);add(mus,brass([40,46,52],.6),t,.3)
tense(SH[4],kk('a1',.72),38,.2,.42);pop_(kk('a1',.74),SH[5]-.05,['Em','C'],.2,.22)
for i in range(int((SH[6]-SH[5])/.16)):add(mus,marim([67,71,74,79,83,79,74,71][i%8]+(5 if (i//8)%2 else 0),.5),SH[5]+i*.16,.2,np.sin(i*.8)*.7);(i%4==0) and add(mus,kick,SH[5]+i*.16,.45)
add(mus,pad([55,59,62,66],SH[6]-SH[5]+.2),SH[5],.34)
pop_(SH[6],SH[7]-.05,['Em','C','G','D'],.2,B,.9,1,-12,2);pop_(SH[7],SH[8]-.05,['Em','Am','Em','D'],.24,.18,1.1,1,0,1)
pop_(SH[8],SH[9]-.05,['G','C','D','G'],.22,.25,.9);pop_(SH[9],kk('c2',.5),['C','G'],.22);tense(kk('c2',.53),SH[10]-.1,41,.17,.4)
pop_(SH[10],kk('d1',.48),['G','C','D'],.22);tense(kk('d1',.5),SH[11]-.05,45,.13,.44)
add(mus,brass([38,44,50],.7),SH[11],.32);t=kk('e1',.27);add(mus,brass([43,50,55,59,62],.4),t,.3);pop_(t+.1,SH[12]-.05,['G','D','C','D'],.24)
pop_(SH[12],SH[13]-.05,['C','G','Am','D'],.22,.22,.8,1,0,3)
t1=kk('f1',.3);t2=kk('f1',.62);tense(SH[13],t1,39,.16,.46);add(mus,pad([48,55,59,64],t2-t1+.3),t1,.42);pop_(t2,SH[14]-.05,['D','G'],.24,.2)
d=SH[15]-SH[14];add(mus,pad([43,50,55,59,62],d/2+.3),SH[14],.42);add(mus,pad([48,52,55,60,64],d/2+.2),SH[14]+d/2,.42)
for i,m in enumerate((71,74,79,78,74,71,72,76,79,84,83,79)):add(mus,bell(m,1.3),SH[14]+.12+i*.25,.17,np.sin(i)*.4)
for i in range(12):add(mus,sn,SH[15]-.6+i*.05,.04+.02*i)
add(mus,crash,SH[15],.45);pop_(SH[15],SH[16]-.05,MC,.28,.2,1.15);T2=kk('f2',.76);add(mus,crash,T2,.5)
for p,ms in((0,[43,55,59,62,67]),(.4,[48,55,60,64,67])):add(mus,brass(ms,.55),T2+p,.26)
pop_(SH[16],SH[17]-.05,['C','D','G','Em'],.24);add(mus,crash,SH[17],.4);pop_(SH[17],END-.7,['G','D','C','D'],.26,.22)
for m in(43,55,59,62,67,71,79):add(mus,bell(m+12,1.6),END-.68,.14)
# tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5])
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,18):add(fx,pop(380+(i%5)*60),SH[i]+.1,.6);add(fx,pop(520+(i%4)*50),SH[i]+.24,.6)
add(fx,jet(1.2,-1),0,.4);add(fx,slide(2300,900,.45),.1,.12);c0=kk('h1',.56);add(fx,slide(2600,700,.42),c0+.02,.16);add(fx,noise(.5,900,5000,6),c0+.02,.35);add(fx,boom(.35,200,70),c0+.42,.8);add(fx,ding(88),c0+.45,.22)
add(fx,ding(84),kk('h2',.36),.26);add(fx,ding(91),kk('h2',.36)+.08,.22)
for i in range(3):add(fx,bell([79,83,86][i],1.0),SH[2]+.08+i*.18,.3)
for i in range(int((SH[3]-SH[2])/.11)):add(fx,noise(.05,2500,7000,50),SH[2]+i*.11,.14,np.sin(i*2))
for i in range(34):u=i/33;t=T(.035);add(fx,np.sin(2*np.pi*(450*3.2**u)*t)*np.exp(-t*110),SH[3]+.15+1.35*(1-(1-u)**(1/2.2)),.24)
t=kk('a0',.66);n=int(.8*SR);e=np.arange(n)/SR;add(fx,bp(rg.standard_normal(n),900,3600)*np.sin(np.pi*np.minimum(1,e/.8))**2,t,.34)
add(fx,bellS(.5),SH[4]+.15,.16);add(fx,ding(79),SH[4]+.3,.25)
for f in(.27,.47):q=kk('a1',f);tt=T(.3);add(fx,np.tanh(3*saw(110,tt,12))*np.minimum(1,(.3-tt)*20)*np.minimum(1,tt*200),q+.03,.2);add(fx,boom(.35),q+.03,.6)
for i in range(3):tt=T(.6);add(fx,bp(rg.standard_normal(len(tt)),180,900)*(.5+.5*np.sin(2*np.pi*24*tt))*np.sin(np.pi*tt/.6),SH[4]+.5+i*1.1,.4)
add(fx,siren(1.0),kk('a1',.72),.12);add(fx,jet(1.2),kk('a1',.72)-.1,.35)
for i in range(5):add(fx,jet(.75,(-1)**i),SH[5]+.05+i*.58,.2,(-1)**i*.7)
for i in range(int((SH[6]-SH[5])/.25)):add(fx,wood(1250 if i%2 else 950),SH[5]+i*.25,.24)
for i in range(14):add(fx,pop(400+i*30),SH[6]+.05+i*.03,.25);
add(fx,ding(86),SH[6]+.42,.24)
for i in range(2):tt=T(.55);add(fx,bp(rg.standard_normal(len(tt)),160,700)*(.5+.5*np.sin(2*np.pi*20*tt))*np.sin(np.pi*tt/.55),SH[6]+.7+i*1.0,.45)
q=kk('b1',.6);tt=T(.2);add(fx,bp(np.tanh(2*(saw(330,tt,10)+saw(415,tt,10))),250,3000)*np.minimum(1,(.2-tt)*30),q+.1,.28);add(fx,bp(np.tanh(2*(saw(330,tt,10)+saw(415,tt,10))),250,3000)*np.minimum(1,(.2-tt)*30),q+.38,.28)
add(fx,siren(SH[8]-SH[7]),SH[7],.17);add(fx,jet(SH[8]-SH[7]),SH[7],.26)
q=kk('c1',.74);add(fx,cheerS(SH[9]-q+.1),q,.34);[add(fx,ding(m),q+i*.06,.22) for i,m in enumerate((79,83,86,91))];[add(fx,clap(),q+.1+i*.13,.4,np.sin(i*2)) for i in range(7)]
t=kk('c2',.34);add(fx,slide(300,1300,.3),t-.27,.26);add(fx,noise(.12,200,1600,24),t,1.1);add(fx,boing(.7,170),t+.02,.9);add(fx,ding(88),t+.1,.24)
t=kk('c2',.84);add(fx,slide(1900,350,.45),t-.08,.36);add(fx,boom(.4,200,70),t+.32,.7);q=kk('c2',.55)
for i in range(7):add(fx,pop(260+rg.random()*160),q+i*.13,.32,.4)
add(fx,ding(84),SH[10]+.36,.24);add(fx,ding(91),SH[10]+.44,.2);q=kk('d1',.5)
for i in range(int((SH[11]-q-.05)/.088)):add(fx,step(),q+i*.088,.6,(-1)**i*.35)
for i in range(5):add(fx,boing(.3,210+i%2*60),q+.12+i*.34,.5,(-1)**i*.5)
t=kk('e1',.27);[add(fx,boom(.35,230,80),t+q_,.8) for q_ in(.05,.16)]
for i in range(4):add(fx,slide(280,520,.2),t+.35+i*.45,.2,(-1)**i*.5);add(fx,noise(.06,400,2400,50),t+.55+i*.45,.4)
a_=[SH[12],kk('e2',.5)-.06,kk('e2',.665)-.06,kk('e2',.84)-.08]
for i,q in enumerate(a_):add(fx,ding([79,83,86,91][i]),q+.1,.28)
tt=T(.6);add(fx,bp(rg.standard_normal(len(tt)),160,800)*(.5+.5*np.sin(2*np.pi*22*tt))*np.sin(np.pi*tt/.6),a_[0]+.9,.5)
for i in range(3):add(fx,noise(.09,300,2600,38),a_[1]+.12+i*.18,1.2)
for i in range(4):add(fx,pop(360+i*70),a_[2]+.12+i*.13,.8)
add(fx,noise(.25,2000,7000,12),a_[3]+.1,.35)
t0=SH[13];tt=T(.7);add(fx,np.tanh(2*saw(58,tt,8))*(.6+.4*np.sin(2*np.pi*14*tt))*np.sin(np.pi*tt/.7),t0+.05,.36)
n=int((t2-t1)*SR);e=np.arange(n)/n;add(fx,bp(rg.standard_normal(n),500,2600)*np.sin(np.pi*e)**1.5,t1,.5)
add(fx,slide(900,250,.35),t2+.03,.24);[add(fx,ding(m),t2+.06+i*.13,.26) for i,m in enumerate((83,86,91))]
[add(fx,ding(m),kk('f0',.5)+i*.12,.14) for i,m in enumerate((86,91,95))]
t=SH[15];add(fx,jet(kk('f2',.52)-t+.1),t,.42);add(fx,whoosh(.9,300,6000,.6),kk('f2',.27)-.2,.7);t=kk('f2',.52)
for i in range(9):add(fx,pop(330*1.13**i),t+i*.055,.8);add(fx,boom(.12,200,90),t+i*.055,.25)
add(fx,ding(96),t+.55,.26);add(fx,cheerS(SH[16]-T2+.2),T2,.5)
for q_,g_ in((.05,1.),(.4,.8),(.8,.8)):add(fx,slide(500,2200,.22),T2+q_-.24,.1);add(fx,boom(.6,190,50),T2+q_,.8*g_);add(fx,noise(.7,2500,9000,5),T2+q_+.05,.4*g_)
for i in range(6):add(fx,pop(420+i*70),SH[16]+.1+i*.08,.7)
add(fx,whoosh(.8,500,4000,.5),kk('g1',.62),.6);add(fx,ding(88),kk('g1',.62),.2)
for f,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',f),1.);add(fx,bell(m,1.2),kk('z2',f)+.03,.32)
# ---- voices
def load(f,hp):
    v=np.load(f).astype(float);v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=bp(v,hp,None);v=v+.35*bp(v,2500,7000);v/=np.abs(v).max()+1e-9;return np.tanh(v*2.4)/np.tanh(2.4)
v=load('voice.npy',90);kd=load('kid.npy',220);kd=bp(kd,350,4200)*1.15
en=np.maximum(np.abs(v),np.abs(kd));k=int(.03*SR);en=np.convolve(en,np.ones(k)/k,'same');q=np.clip(en/.08,0,1);a=int(.16*SR);q=np.clip(np.convolve(q,np.ones(a)/a,'same')*1.3,0,1)
mus=mus[:N];fx=fx[:N];mus=np.tanh(mus*1.15);mus/=np.abs(mus).max();fx=np.tanh(fx*.95);fx/=np.abs(fx).max()
out=mus*(.52*(1-.56*q))[:,None]+fx*(.62*(1-.42*q))[:,None]+v[:,None]*.84+kd[:,None]*.80
f=int(.3*SR);out[-f:]*=np.linspace(1,0,f)[:,None];out=np.tanh(out*1.05);out/=np.abs(out).max()/.93
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes());w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);m=q>.9;print('voice',rms((v*.84+kd*.8)[m]),'bed',rms((mus*.229+fx*.36)[m]))
