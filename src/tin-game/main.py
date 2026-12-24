import sys,json,subprocess,importlib,os,soundfile as sf
from rb16 import *
ep=sys.argv[1];M=importlib.import_module('sc_'+ep);J=json.load(open(f'w/{ep}.json'));L=J['lines'];D=J['dur'];FPS=30
y,sr=sf.read(f'w/{ep}.wav',dtype='f')
NF=int(D*FPS);h=sr//FPS;env=np.array([np.sqrt((y[i*h:(i+1)*h]**2).mean()) if i*h<len(y) else 0 for i in range(NF+2)]);env=np.clip(env/.16,0,1);env=(env+np.roll(env,1))/2
starts=[max(0,l['t']-.12) if i else 0 for i,l in enumerate(L)]+[D]
S=C.ImageSurface(C.FORMAT_RGB24,W,H);g=G(S)
COL={'teo':'#1b8fe8','nu':'#e8357f','bam':'#6a4be0'}
def caps(l,T):
    ws=l['text'].split();n=[len(w)+2+(3 if w[-1] in ',.!?' else 0) for w in ws];tot=sum(n);acc=0;tm=[]
    for w,k in zip(ws,n):tm.append((l['t']+l['d']*acc/tot,l['t']+l['d']*(acc+k)/tot));acc+=k
    ph=[[]]
    for i,w in enumerate(ws):
        ph[-1].append(i)
        if w[-1] in '.!?' or (w[-1]==',' and len(ph[-1])>2 and i<len(ws)-2):ph.append([])
    gr=[];ch=lambda z:sum(len(ws[j])+1 for j in z)-1
    for q in ph:
        if not q:continue
        k=max(1,math.ceil(ch(q)/34));tt=ch(q)/k;cur=[];done=0
        for i in q:
            if cur and ch(cur)+len(ws[i])/2>tt and done<k-1:gr.append(cur);cur=[];done+=1
            cur.append(i)
        gr.append(cur)
    A=[q for q in gr if tm[q[0]][0]<=T+.05];q=(A or gr[:1])[-1]
    if T>l['t']+l['d']+.35:return
    col=COL.get(l['who'],'#5ad07a');sz=66;wd=[g.tw(ws[i],sz)+20 for i in q];tw=sum(wd);k0=min(1,1640/tw)
    k=(1+.1*(1-ease((T-tm[q[0]][0])/.14)))*k0;g.push(960,985,0,k);x=-tw/2
    for i,w in zip(q,wd):
        a=tm[i][0]<=T<tm[i][1]
        if a:g.box(x+1,-60,w-2,80,16,col,0,soft=False)
        g.tx(ws[i],x+w/2,0,sz,'#ffffff',F1,9 if not a else 5,dk(col,.75) if a else '#140a28');x+=w
    g.pop()
HEAD=getattr(M,'HEAD','TIN NÓNG GAME');SRC=getattr(M,'SRC',{})
def frame(f):
    T=f/FPS;i=max(k for k in range(len(L)) if starts[k]<=T);t=T-starts[i];d=starts[i+1]-starts[i];l=L[i]
    def o(w):return float(env[f]) if l['who']==w else 0.
    c=g.c;c.save();z=1.0+.07*(1-ease(t/.28))+.025*ease(t/max(d,1));sh=getattr(M,'SHAKE',{}).get(l['tag']);dx=dy=0
    if sh and sh<t<sh+.45:a=(1-(t-sh)/.45)*16;dx,dy=sin(t*90)*a,cos(t*77)*a
    c.translate(960+dx,520+dy);c.scale(z,z);c.translate(-960,-520);M.draw(g,l['tag'],t,d,T,o);c.restore()
    if t<.1 and i:g.col('#ffffff',.5*(1-t/.1));c.paint()
    g.lin(0,860,0,1080,(0,(0,0,0,0)),(1,(0,0,0,.5)));c.rectangle(0,860,W,220);c.fill()
    w=g.tw(HEAD,34);g.rr(36,30,w+92,60,30);g.col('#d8203c');c.fill();g.ell(68,60,10+2*sin(T*6),10+2*sin(T*6),'#ffffff',0,soft=False);g.tx(HEAD,92,72,34,'#ffffff',al='l')
    if l['tag'] in SRC:g.tx('Nguồn: '+SRC[l['tag']],1890,1062,26,'#ffffff',F2,4,al='r')
    g.c.rectangle(0,1072,W*T/D,8);g.col('#ffd83a');g.c.fill()
    caps(l,T);return S
def arr():S.flush();return np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
if __name__=='__main__':
    if sys.argv[2]=='sheet':
        import cv2,time;t0=time.time();ims=[];pk=[float(a) for a in sys.argv[3].split(',')]
        for k in range(len(L)):
            for p in pk:frame(int((starts[k]+(starts[k+1]-starts[k])*p)*FPS));ims.append(cv2.resize(arr(),(640,360),interpolation=cv2.INTER_AREA))
        print('ms/frame',1000*(time.time()-t0)/len(ims),'cảnh',len(L),'dài',D)
        for s in range(0,len(ims),15):
            r=ims[s:s+15];r+=[np.zeros_like(r[0])]*(15-len(r));cv2.imwrite(f'w/{ep}_{s//15}.jpg',np.vstack([np.hstack(r[a:a+3]) for a in range(0,15,3)]),[1,82])
    elif sys.argv[2]=='fr':
        import cv2
        for a in sys.argv[3:]:
            k,p=a.split(':');k=[l['tag'] for l in L].index(k);frame(int((starts[k]+(starts[k+1]-starts[k])*float(p))*FPS));cv2.imwrite(f'w/fr_{L[k]["tag"]}.png',arr())
    else:
        a,b=int(sys.argv[2]),min(NF,int(sys.argv[3]));out=sys.argv[4]
        P=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 22 -threads 1 -g 60 -pix_fmt yuv420p tmp_{out}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):frame(f);S.flush();P.stdin.write(S.get_data())
        P.stdin.close();assert P.wait()==0;os.replace('tmp_'+out,out)
