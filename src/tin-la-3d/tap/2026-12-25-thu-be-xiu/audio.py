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

def marim(m,d=.5):
    t=T(d);f=mid(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.45*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*60))*np.minimum(1,t*900)
def block(f=900):t=T(.08);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.4*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*80)
def squeak(n=2,f=2600):
    out=np.zeros(int(.12*n*SR))
    for i in range(n):
        t=T(.09);x=np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/.09)))/SR)*np.sin(np.pi*t/.09);k=int(i*.11*SR);out[k:k+len(x)]+=x[:len(out)-k]
    return out
def boing(d=.5,f=190):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*7)*np.sin(2*np.pi*13*t)))/SR)*np.exp(-t*7)
def chomp():
    n=int(.09*SR);e=np.arange(n)/SR;return bp(rg.standard_normal(n),300,2600)*np.exp(-e*38)
def slide(a,b,d):t=T(d);return np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def ding(m=88):return bell(m,1.4)
B=.41
RF=[[69,None,72,74,76,None,74,72],[65,None,69,72,74,None,72,69],[67,None,71,74,79,None,76,74],[72,71,69,67,64,None,67,69]]
def riff(t0,t1,g=.26,up=0,step=B/2):
    n=int((t1-t0)/step)
    for i in range(n):
        m=RF[(i//8)%4][i%8]
        if m:add(mus,marim(m+up,.5),t0+i*step,g,np.sin(i*1.7)*.4)
        if i%4==2:add(mus,block(1150 if i%8==2 else 860),t0+i*step,.16,.5)
def sneaky(t0,t1,root=45,g=.4):
    st=.24;n=int((t1-t0)/st);P=[0,None,3,None,6,5,None,3,0,None,-2,None,-1,0,None,None]
    for i in range(n):
        q=P[i%16]
        if q is not None:add(mus,pizz(root+q,.42),t0+i*st,g);add(mus,marim(root+q+24,.3),t0+i*st,.12,.4)
        if i%2:add(mus,hat,t0+i*st,.2,-.3)
        if i%4==0:add(mus,kick,t0+i*st,.4)
        if i%8==6:add(mus,block(700),t0+i*st,.2,.5)
# nhạc theo từng đoạn
add(mus,crash,0,.35);groove(0,SH[2]-.05,['Am','F','G','C'],1,1,.85,0,B);riff(0,SH[2]-.1)
sneaky(SH[2],SH[3]-.1,45);add(mus,pad([45,52,57],SH[3]-SH[2]),SH[2],.24)
groove(SH[3],SH[4]-.05,['C','G'],.7,1,.5,0,B);riff(SH[3],SH[4]-.1,.22)
sneaky(SH[4],SH[5]-.1,43,.44)
add(mus,pad([50,57,62,65],SH[6]-SH[5]+.3),SH[5],.34)
for i in range(int((SH[6]-SH[5])/.25)):add(mus,bell([86,81,77,81,84,81,77,74][i%8],.6),SH[5]+i*.25,.09,np.sin(i)*.6)
groove(SH[6],SH[7]-.1,['F','G'],.9,1,.8,0,B);riff(SH[6],SH[7]-.1,.2)
add(mus,pad([45,52,57,64],SH[8]-SH[7]+.3),SH[7],.3)
for i in range(int((SH[8]-SH[7])/.23)):add(mus,hat if i%2 else block(980),SH[7]+i*.23,.26);add(mus,marim([57,60,64,69,72,69,64,60][i%8]+min(12,i),.4),SH[7]+i*.23,.2,np.sin(i)*.5)
groove(SH[8],SH[10]-.05,['C','G','Am','F'],1,1,.9,0,B);riff(SH[8],SH[10]-.1,.24)
groove(SH[10],SH[13]-.05,['F','C','G','Am'],.95,1,.8,0,B)
for i in range(int((SH[13]-SH[10])/(B/2))):
    m=[77,None,81,None,84,82,81,None,79,None,76,None,72,74,76,None][i%16]
    if m:add(mus,marim(m-12,.5),SH[10]+i*B/2,.26,np.sin(i)*.5);add(mus,pizz(m-24,.3),SH[10]+i*B/2,.14)
add(mus,pad([52,59,64,67,71],SH[14]-SH[13]+.2),SH[13],.34)
for i in range(int((SH[14]-SH[13])/.2)):add(mus,bell([88,83,79,83,86,91,86,83][i%8],.6),SH[13]+i*.2,.1,np.sin(i*2)*.7);add(mus,kick if i%2==0 else hat,SH[13]+i*.2,.4 if i%2==0 else .2)
add(mus,brass([38,44,50],.7),SH[14],.3);sneaky(SH[14]+.7,SH[15]-.1,46,.42)
groove(SH[15],SH[16]-.05,['C','F'],.7,1,.6,0,B);riff(SH[15],SH[16]-.1,.22,0)
add(mus,pad([53,57,60,64],SH[17]-SH[16]+.2),SH[16],.34)
for i in range(int((SH[17]-SH[16])/.3)):add(mus,marim([65,69,72,76,72,69,67,64][i%8]+12,.6),SH[16]+i*.3,.18,np.sin(i)*.5)
groove(SH[17],END-.4,['Am','F','C','G'],1,1,.9,0,B);riff(SH[17],END-.5,.26);add(mus,crash,SH[19],.4)
for m in(48,60,64,67,72,76):add(mus,bell(m+12,1.6),END-.75,.14)
# tiếng động
W=[(700,7000),(400,5000),(250,2200),(500,6000),(900,8000),(400,5000)]
for i,q in enumerate(TR):a_,z_=W[i%6];add(fx,whoosh(.4,a_,z_,.5),q[0]-.2,.7,[0,.6,-.6,.3,-.3][i%5]);
for q in TR:
    if q[1]=='shake':add(fx,boom(.8),q[0],.9)
    if q[1]=='zoom':add(fx,boom(.45,200,60),q[0],.5)
for i in range(1,20):add(fx,pop(380+(i%5)*60),SH[i]+.12,.6);add(fx,pop(520+(i%4)*50),SH[i]+.26,.6)
add(fx,squeak(3),.18,.3,.4);add(fx,boing(.5,170),.05,.5);add(fx,squeak(2,2900),1.85,.24,.3)
for i in range(12):add(fx,block(500+i%2*90),kk('h2',.0)+i*.15,.28,-.2)
t=kk('h2',.5);add(fx,slide(1500,300,.32),t+.04,.25);add(fx,boom(.4,220,70),t+.33,.7);add(fx,squeak(2),t+.55,.3);add(fx,ding(88),kk('h2',.72),.26)
for i in range(6):q=SH[2]+.15+i*.36;add(fx,pop(300+i*35),q+.55,.4);add(fx,slide(900,320,.4),q+.55,.09);add(fx,block(420+i*40),q+1.35,.35)
add(fx,ding(84),kk('h3',.66)+.05,.24)
for i in range(8):add(fx,block(330+i%2*50),SH[3]+.1+i*.13,.3)
add(fx,boom(.35,180,70),SH[3]+1.75,.5)
add(fx,ding(91),kk('a2',.17),.24)
for i in range(6):add(fx,block(900+i%2*120),kk('a2',.49)+i*.06,.25,.5-i*.1)
j=kk('a2',.72);l=kk('a2',.86);add(fx,squeak(1,2900),j-.02,.35);add(fx,slide(1700,260,l-j),j,.34);add(fx,boom(.5,240,60),l,1.);add(fx,boing(.55,210),l+.02,.6);add(fx,squeak(2,2500),l+.25,.35)
for i in range(4):add(fx,slide(700,1100,.08),SH[5]+.15+i*.2,.12)
q=kk('b1',.4);add(fx,brass([50,56,62],.5),q,.3);add(fx,ding(93),kk('b1',.68),.25);[add(fx,pop(700+i*70),kk('b1',.7)+i*.07,.4) for i in range(5)]
for i in range(46):u=i/45;tm=SH[6]+.12+1.03*(1-(1-u)**(1/2.2));t=T(.035);add(fx,np.sin(2*np.pi*(450*3.2**u)*t)*np.exp(-t*110),tm,.25)
add(fx,brass([48,54],.5),SH[6]+1.25,.22);add(fx,slide(500,220,.4),SH[6]+1.25,.25)
for i in range(13):add(fx,block(640+i*45),SH[7]+.35+i*.176,.45)
for f,p in((.66,-.4),(.78,.4)):q=kk('b4',f);add(fx,boing(.4,230),q-.1,.6,p);add(fx,squeak(2,2700),q+.05,.36,p);add(fx,ding(88 if p<0 else 92),q+.05,.2,p)
for i in range(8):add(fx,bell(76+[0,4,7,12,16,19,24,28][i],.5),SH[9]+.05+i*.07,.16,np.sin(i))
q=kk('b5',.46);add(fx,whoosh(.35,300,6000,.9),q-.33,.6);add(fx,boom(.9),q,1.1);[add(fx,bell(m,1.5),q+.03+i*.05,.24) for i,m in enumerate((76,80,83,88))]
add(fx,slide(300,900,.25),SH[10]+.08,.2);add(fx,boom(.3,260,120),SH[10]+.35,.45);add(fx,squeak(1),SH[10]+.6,.3)
q=kk('c1',.55);add(fx,slide(1400,400,.26),q+.02,.22);add(fx,boom(.45,200,60),q+.28,.8);[add(fx,block(1300),q+.5+i*.09,.3) for i in range(3)];add(fx,ding(95),q+.8,.22)
q=SH[11]+.42;add(fx,slide(1800,600,.35),q-.36,.16);add(fx,bell(98,1.8),q,.34);add(fx,bell(105,1.6),q+.02,.2);add(fx,boom(.35,220,80),q,.6);add(fx,slide(350,1300,.3),q+.05,.28);add(fx,squeak(2,3000),q+.3,.3)
for i in range(4):add(fx,pop(500+i*110),SH[12]+.3+i*.1,.5)
q=kk('c3',.46)
for i in range(int((SH[13]-q-.1)/.13)):add(fx,chomp(),q+.08+i*.13,1.1,.2)
add(fx,squeak(2,2300),SH[13]-.25,.2)
q=kk('c4',.42)
for i in range(int((SH[14]-SH[13]-.1)/.075)):add(fx,bp(rg.standard_normal(int(.05*SR)),1800,6000)*np.hanning(int(.05*SR)),SH[13]+i*.075,.16 if SH[13]+i*.075<q else .3)
add(fx,whoosh(1.0,300,3000,.5),q+.1,.6,-.3);add(fx,squeak(3,2800),q+.3,.26)
q=kk('e1',.72);add(fx,pop(420),kk('e1',.29)+.1,.7);t=T(.5);add(fx,np.tanh(3*saw(104,t,12))*np.minimum(1,(.5-t)*20)*np.minimum(1,t*200),q,.26);add(fx,boom(.6),q,.8)
for f,p in((.5,-.5),(.78,.5)):q=kk('e2',f);add(fx,whoosh(.3,500,3500,.6),q-.2,.4,p);add(fx,boing(.35,200),q+.1,.45,p);add(fx,bell(84 if p<0 else 88,1),q+.12,.22,p)
q=kk('f1',.72);[add(fx,bell(m,1.2),q+i*.06,.2) for i,m in enumerate((88,91,95,100))];add(fx,squeak(2,3200),q+.25,.3)
for i in range(9):q=SH[17]+.12+i*.105;add(fx,pop(420+i*60),q,.7,(i%3-1)*.5);add(fx,squeak(1,2500+i*90),q+.03,.16,(i%3-1)*.5)
q=kk('f2',.66);n=int(.05*SR);add(fx,bp(rg.standard_normal(n),1500,9000)*np.exp(-np.arange(n)/SR*90),q,.9);add(fx,bp(rg.standard_normal(n),900,6000)*np.exp(-np.arange(n)/SR*90),q+.09,.7);add(fx,whoosh(.35,500,5000,.4),q+.02,.6,.5);add(fx,slide(500,900,.3),q+.25,.12);add(fx,brass([52,58],.35),q+.5,.16)
add(fx,squeak(3,2700),SH[18]+.5,.26,.4);add(fx,ding(88),kk('g1',.3),.2)
for f,m in((.3,84),(.56,88),(.8,91)):add(fx,pop(520+(m-84)*40),kk('z2',f),1.);add(fx,bell(m,1.2),kk('z2',f)+.03,.32)
add(fx,squeak(2),SH[19]+1.4,.24,.4)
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
