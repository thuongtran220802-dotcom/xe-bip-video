import numpy as np, wave, json
from scipy.signal import butter,sosfilt,resample_poly
J=json.load(open('t.json'));K=J['S'];END=J['END'];SR=44100;N=int(END*SR);rg=np.random.default_rng(11);B=.5
SH=[0,K['h2'][0]-.1,K['h3'][0]-.12,K['a2'][0]-.3,K['a3'][0]-.22,K['k1'][0]-.55,K['b1'][0]-.35,K['b2'][0]-.15,K['b4'][0]-.2,K['c1'][0]-.4,K['c3'][0]-.2,K['c4'][0]-.22,K['d1'][0]-.4,K['e1'][0]-.45,K['f1'][0]-.4,END]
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
# A hook
add(mus,crash,0,.35);add(mus,brass([45,52,57,60,64],1.9),0,.24);groove(.0,3.5,['Am','F'],1,1,.8,1.1);groove(3.5,7.0,['C','G'],1,1,.9,1.1)
for i in range(28):add(mus,bell([81,84,88,84,77,81,84,81][i%8],.5),i*.25,.09,np.sin(i)*.6)
# B phone
add(mus,pad([45,52,57],3.6),7.0,.26);add(mus,brass([44,50,53,56],.5),kk('h3',.28),.2)
# C 1955 swing
s0=SH[3];groove(s0,SH[4]-.05,['C','Am','Dm','G'],.55,1,.35,.35,B,.12)
for i,(p,m) in enumerate([(0,76),(.62,79),(1,81),(2,79),(3,76),(4,72),(4.62,76),(5,77),(6,76),(7,74),(8,77),(8.62,81),(9,84),(10,81),(11,79),(12,74),(13,71),(14,72)]):
    if s0+p*B<SH[4]-.2:add(mus,bell(m+12,.6),s0+p*B,.1,.2);add(mus,pizz(m,.4),s0+p*B,.16,-.2)
add(mus,pad([40,47,52,55],SH[5]-SH[4]+.4),SH[4],.3)
for i in range(int((SH[5]-SH[4])/B)):add(mus,kick,SH[4]+i*B,.42);add(mus,hat,SH[4]+i*B+.25,.2)
for i,m in enumerate((52,51,50,49)):add(mus,brass([m-12,m],.9),K['a4'][0]+i*.62,.11)
for i,m in enumerate((84,88,91,88,86,84)):add(mus,bell(m,1.2),SH[5]+.05+i*.36,.14,.2)
add(mus,pad([53,57,60,64],2.4),SH[5],.2)
for i,m in enumerate((45,44,45,48,45)):add(mus,pizz(m,.4),K['a5'][0]+i*.32,.42)
# D drawing: sneaky pizz build
s0=SH[6];n=int((SH[7]-s0)/.25)
for i in range(n):
    m=[57,60,64,60,56,59,64,59,55,60,64,60,54,57,62,57][i%16];add(mus,pizz(m+(12 if i>n*.6 else 0),.3),s0+i*.25,.26,np.sin(i*1.3)*.5)
    if i%2==0:add(mus,hat,s0+i*.25,.2)
    if i%4==0:add(mus,bass([45,44,43,42][(i//4)%4],.4),s0+i*.25,.3)
for i in range(16):add(mus,sn,SH[7]-.9+i*.055,.05+.018*i)
s0=SH[7]
for i in range(int((K['b3'][0]-s0)/.25)):add(mus,sn,s0+i*.25,.26 if i%4 in(0,3) else .14);add(mus,kick,s0+i*.25,.6 if i%2==0 else 0)
s0=K['b3'][0]-.02;add(mus,crash,s0,.45)
for i,(p,ms,d) in enumerate([(0,[48,60,64,67],.5),(.5,[48,60,64,67],.25),(.75,[48,60,64,67],.25),(1.0,[53,60,65,69],.75),(1.75,[55,62,67,71],1.0)]):add(mus,brass(ms,d),s0+p,.32)
for i in range(11):add(mus,sn,s0+i*.25,.3 if i%2==0 else .16);add(mus,kick,s0+i*.25,.7 if i%2==0 else 0);
s0=SH[8]+.05;groove(s0,SH[9]-.1,['C','G'],1,1,.8,1.3,.4);tune(s0,JB,.2,12,.4,SH[9]-.25,.08)
# E today
s0=SH[9];groove(s0,SH[10]-.1,['Am','F','C','G'],1,1,.9,.9)
for i in range(int((SH[10]-s0)/.25)):add(mus,bell([69,76,72,76,65,72,69,72,67,76,72,76,67,74,71,74][i%16]+12,.4),s0+i*.25,.09,np.sin(i)*.6)
s0=SH[10];add(mus,pad([45,52,60,64,71],SH[11]-s0+.3),s0,.36)
for i in range(int((SH[11]-s0)/.25)):add(mus,bell([88,83,95,91][i%4],.7),s0+i*.25,.07,np.sin(i*2)*.8)
for i in range(12):add(mus,sn,SH[11]-.7+i*.058,.05+.02*i)
s0=SH[11];add(mus,crash,s0,.5);groove(s0,SH[12]-.1,['F','G'],1.1,1.1,1.1,.6,.4)
for p,ms in((0,[53,60,65,69,72]),(1.25,[55,62,67,71,74])):add(mus,brass(ms,1.2),s0+p,.32)
s0=SH[12];groove(s0,SH[13]-.05,JC,1,1,.9,1.2,.42);tune(s0,JB,.19,12,.42,SH[13]-.2,.06)
# G myth
s0=SH[13]
for i in range(int((K['e3'][0]-s0-.1)/.5)):
    add(mus,pizz([45,48,44,47,43,46,42,45][i%8],.45),s0+.75+i*.5,.42);add(mus,hat,s0+1.0+i*.5,.22)
add(mus,pad([44,50,53,59],K['e2'][1]-K['e2'][0]+.8),K['e2'][0],.2)
x0=K['e3'][0]+.35;add(mus,crash,x0,.5);add(mus,brass([36,43,48,54],.8),x0,.34)
s1=kk('e3',.34)
for i in range(int((SH[14]-s1)/.5)):
    r,c=CH[['F','G','Am','G'][(i//2)%4]];add(mus,bass(r-12),s1+i*.5,.32);add(mus,kick,s1+i*.5,.5);[add(mus,pizz(m+12,.3),s1+i*.5+.25,.14) for m in c]
# H finale
s0=SH[14];add(mus,crash,s0,.4);groove(s0,END-1.0,JC,1,1,.85,1.4);tune(s0,JB,.22,12,B,END-.9,.08)
for i in range(3):add(mus,pad([[48,60,64,67],[53,60,65,69],[55,59,62,67]][i],4.1),s0+i*4*.8,.2)
for m in(48,60,64,67,72,76,84):add(mus,bell(m,2.4),END-1.0,.2)
# ---- FX
def whoosh(d=.5,a=400,z=5000,up=.6):
    n=int(d*SR);x=rg.standard_normal(n);o=np.zeros(n);u=np.linspace(0,1,n)
    for k in range(12):
        c=a*(z/a)**(k/11);o+=bp(x,c*.7,min(c*1.5,20000))*np.exp(-((u-k/11)*7.5)**2)
    return o*np.where(u<up,(u/up)**1.6,((1-u)/(1-up))**1.3)
def pop(f=520):t=T(.12);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)*np.minimum(1,t*600)
def boom(d=1.0,f0=150,f1=36):t=T(d);return np.tanh(2*np.sin(2*np.pi*(f1*t+(f0-f1)/9*(1-np.exp(-9*t))))*np.exp(-t*4)+.6*bp(rg.standard_normal(len(t)),60,900)*np.exp(-t*7))
def ring(d=.62,f=1040):t=T(d);am=.5+.5*np.sign(np.sin(2*np.pi*22*t));return (np.sin(2*np.pi*f*t)+np.sin(2*np.pi*f*1.26*t)+.4*np.sin(2*np.pi*f*2.52*t))*am*np.minimum(1,(d-t)*30)*np.minimum(1,t*200)
def ping(f=1180):t=T(.9);return np.sin(2*np.pi*f*t)*np.exp(-t*6)*np.minimum(1,t*300)
def ticks(a,b,n,f0,f1,pw=1,g=.26):
    for i in range(n):
        u=i/(n-1);t=T(.035);f=f0*(f1/f0)**u;add(fx,np.sin(2*np.pi*f*t)*np.exp(-t*120),a+(b-a)*u**pw,g)
for i in range(1,15):
    if i not in(4,5):add(fx,whoosh(.5),SH[i]-.3,.62);add(fx,pop(260),SH[i]+.1,.5)
for i in(4,5):add(fx,whoosh(.3,900,7000,.3),SH[i]-.05,.4)
add(fx,whoosh(1.2,300,3000,.4),0,.6);add(fx,pop(400),.02,.8);add(fx,pop(560),.18,.8)
for i in range(34):add(fx,jing,i*.105,.36,np.sin(i*.4)*.6)
for t0 in(.5,1.4,2.3,3.2,4.4,5.3,6.2):add(fx,ping(),t0,.2);add(fx,ping(),t0+.27,.05,.6)
add(fx,pop(500),kk('h2',.55),.8);add(fx,bell(88,1),kk('h2',.55)+.04,.24)
for i in range(3):add(fx,ring(.7),SH[2]+i*1.1,.12)
add(fx,bell(84,1.2),kk('h3',.28),.24);add(fx,pop(440),kk('h3',.28),.8)
add(fx,pop(420),SH[3]+.4,.7);
for i in range(5):add(fx,pop(420+i*70),K['a2'][0]+.35+i*.13,.6);add(fx,ring(.07,900+i*60),K['a2'][0]+.35+i*.13,.05)
sw=kk('a2',.62);add(fx,whoosh(.7,500,2600,.5),sw,.6);t=T(.35);add(fx,np.sign(np.sin(2*np.pi*150*t))*np.exp(-t*4)*np.minimum(1,(.35-t)*30),sw+.75,.16)
for i in range(6):
    if SH[4]+i*1.15<SH[5]-.5:add(fx,ring(.74),SH[4]+.02+i*1.15,.115 if i<3 else .05)
for i in range(5):add(fx,ping(700),K['a4'][0]+.3+i*.5,.14)
add(fx,pop(220),SH[5]+.15,.9);add(fx,pop(560),K['k1'][0]-.05,.6);t=T(.4);add(fx,np.sin(2*np.pi*(260*t+500*t*t))*np.exp(-t*6),K['k1'][0]+.75,.24);add(fx,pop(300),K['a5'][0]+.15,.8)
a,b=kk('b1',.2),K['b1'][1]-.1
for i in range(int((b-a)/.075)):
    n=int((.035+rg.random()*.04)*SR);e=np.arange(n)/n;add(fx,bp(rg.standard_normal(n),2200,6800)*np.sin(np.pi*e),a+i*.075,.13+.06*rg.random(),.3)
    if i%3==0:add(fx,pop(700+i*9),a+i*.075,.16)
add(fx,bell(88,1.2),b+.05,.26);add(fx,pop(520),kk('b1',.36),.6)
add(fx,whoosh(.8,300,4000,.85),SH[7]-.05,.9);add(fx,boom(.6),SH[7]+.75,.7);add(fx,whoosh(.45,700,4000,.4),K['b3'][0]-.2,.6)
for i in range(6):add(fx,boom(.25,220,90),K['b3'][0]+.08+i*.06,.2)
for i in range(24):add(fx,jing,K['b3'][0]+.1+i*.1,.36,np.sin(i*.4)*.6)
ticks(SH[8]+.05,SH[9]-.35,46,500,1700,1.0);add(fx,bell(91,1.4),SH[9]-.35,.3)
n=int((SH[10]-SH[9])*SR);u=np.linspace(0,1,n);add(fx,bp(rg.standard_normal(n),300,1300)*(1+.5*np.sin(2*np.pi*.7*u*5))*np.minimum(1,u*8)*np.minimum(1,(1-u)*8),SH[9],.11)
for i in range(6):add(fx,ping(1000+i*60),K['c2'][0]+i*.45,.18,(-1)**i*.5)
ticks(K['c2'][0],K['c2'][0]+.85,18,700,1300);add(fx,whoosh(1.3,300,2600,.5),K['c2'][0]+.8,.45);add(fx,bell(86,.8),SH[10]-.9,.2)
tv=kk('c3',.44)
for i in range(9):t=T(.07);add(fx,np.sin(2*np.pi*[1500,1900,1700][i%3]*t)*np.exp(-t*30),SH[10]+.25+i*.17,.16)
add(fx,whoosh(.35,3000,300,.3),tv-.05,.6);n=int((SH[11]-tv)*SR);e=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*95*e)+.4*np.sin(2*np.pi*190*e))*np.minimum(1,e*8)*np.minimum(1,(e[-1]-e)*8),tv,.12)
for i in range(6):add(fx,ping(1500),tv+.35+i*.3,.13+.02*i)
n=int((SH[12]-SH[11]+.2)*SR);e=np.arange(n)/SR;u=e/e[-1];add(fx,(bp(rg.standard_normal(n),120,900)*1.6+bp(rg.standard_normal(n),1200,5200)*.45)*np.minimum(1,u*5)*np.minimum(1,(1-u)*5)*(1+.2*np.sin(2*np.pi*9*e)),SH[11],.27)
add(fx,whoosh(1.0,200,5000,.45),SH[11]+.05,.9,-.6);add(fx,whoosh(1.0,200,5000,.45),SH[11]+.3,.9,.6)
for i in range(13):add(fx,ring(.42,820+rg.random()*700),SH[12]+.1+i*.36+rg.random()*.1,.06 if i>3 else .1,rg.random()*1.4-.7)
ticks(K['d2'][0]+.5,kk('d2',.86),52,500,2300,.72);add(fx,bell(84,1.4),kk('d2',.87),.3);add(fx,bell(91,1.4),kk('d2',.87)+.08,.25);add(fx,pop(440),K['d3'][0],.7);add(fx,pop(560),K['d3'][0]+.14,.7)
t=T(.42);sc=np.sin(2*np.pi*np.cumsum(900+700*np.sin(2*np.pi*5*t))/SR)*.4+bp(rg.standard_normal(len(t)),900,5000)*(.5+.5*np.sin(2*np.pi*10*t));add(fx,sc*np.minimum(1,(.42-t)*12),SH[13]+.12,.5);add(fx,boom(.6),SH[13]+.55,.8);add(fx,pop(330),SH[13]+.42,.7)
for i in range(3):add(fx,ring(.7,1180),K['e2'][0]+.7+i*1.0,.075)
add(fx,pop(520),kk('e2',.55),.7);add(fx,whoosh(.35,600,4000,.6),kk('e2',.7),.5);add(fx,pop(400),kk('e2',.73),.7)
t=T(.65);add(fx,np.tanh(3*saw(98,t,12))*np.minimum(1,(.65-t)*20)*np.minimum(1,t*200),x0-.02,.26);add(fx,boom(1.1),x0,1.1)
n=int(1.0*SR);r=np.zeros(n)
for _ in range(34):
    i=int(rg.random()**1.6*n*.8);m=int((.02+rg.random()*.07)*SR);c=700+rg.random()*3600;e=np.arange(m)/SR;q=(np.sin(2*np.pi*c*e)*.5+bp(rg.standard_normal(m),c*.7,min(18000,c*1.6)))*np.exp(-e*55);r[i:i+m]+=q[:n-i]
add(fx,r,x0+.02,.75)
td=kk('e3',.52);add(fx,whoosh(.45,800,5000,.5),td,.7)
for i in range(7):add(fx,pop(500+i*30),td+i*.055,.25)
add(fx,bell(88,1.4),td+.5,.32);add(fx,bell(95,1.4),td+.58,.24)
for i in range(int((END-SH[14]-.6)/.105)):add(fx,jing,SH[14]+i*.105,.26,np.sin(i*.3)*.7)
add(fx,pop(420),kk('f1',.02),.7);add(fx,bell(84,1.2),kk('f1',.17),.24);add(fx,pop(520),kk('f1',.5),.8);add(fx,bell(91,1.4),kk('f1',.55),.26);add(fx,whoosh(.3,900,7000,.3),K['f2'][0]-.2,.4);add(fx,pop(440),K['f2'][0]+.3,.7);add(fx,pop(540),K['f2'][0]+.44,.7);add(fx,pop(640),kk('f2',.78),.9)
for d in(.0,.42,.84):t=T(.38);h=sum(saw(f,t,14)*g for f,g in((118,1),(119,1)))*np.sin(np.pi*t/.38)**.7;add(fx,bp(h,250,1100),kk('f2',1.0)+.12+d,.13)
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
