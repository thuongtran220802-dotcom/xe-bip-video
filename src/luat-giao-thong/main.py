import sys,json,subprocess,importlib,soundfile as sf
from lib import *
ep=sys.argv[1];M=importlib.import_module('sc_'+ep);J=json.load(open(f'w/{ep}.json'));L=J['lines'];D=J['dur'];FPS=30
y,sr=sf.read(f'w/{ep}.wav',dtype='f')
NF=int(D*FPS);h=sr//FPS;env=np.array([np.sqrt((y[i*h:(i+1)*h]**2).mean()) if i*h<len(y) else 0 for i in range(NF+2)]);env=np.clip(env/.16,0,1);env=(env+np.roll(env,1))/2
starts=[max(0,l['t']-.12) if i else 0 for i,l in enumerate(L)]+[D]
import script
S=C.ImageSurface(C.FORMAT_RGB24,W,H);g=G(S)
def caps(l,T):
    ws=l['text'].split();n=[len(w)+2+(3 if w[-1] in ',.!?' else 0) for w in ws];tot=sum(n);acc=0;tm=[]
    for w,k in zip(ws,n):tm.append((l['t']+l['d']*acc/tot,l['t']+l['d']*(acc+k)/tot));acc+=k
    # nhóm 3-6 từ, ngắt ở dấu câu
    ph=[[]]
    for i,w in enumerate(ws):
        ph[-1].append(i)
        if w[-1] in '.!?' or (w[-1]==',' and len(ph[-1])>1 and i<len(ws)-2):ph.append([])
    gr=[];ch=lambda z:sum(len(ws[j])+1 for j in z)-1
    for q in ph:
        if not q:continue
        k=max(1,math.ceil(ch(q)/22));tt=ch(q)/k;cur=[];done=0
        for i in q:
            if cur and ch(cur)+len(ws[i])/2>tt and done<k-1:gr.append(cur);cur=[];done+=1
            cur.append(i)
        gr.append(cur)
    A=[q for q in gr if tm[q[0]][0]<=T+.05];q=(A or gr[:1])[-1]
    if T>l['t']+l['d']+.35:return
    col={'co':'#ff5a78','teo':'#4ab8ff','nu':'#ff8fd0','xe':'#ffb52e'}.get(l['who'],'#5ad07a')
    lines=[[]];sz=74;x=0
    for i in q:
        w=g.tw(ws[i],sz)+22
        if x+w>860 and lines[-1]:lines.append([]);x=0
        lines[-1].append((i,w));x+=w
    k=1+.12*(1-ease((T-tm[q[0]][0])/.14));Y=1530
    g.push(520,Y,0,k)
    for r,ln_ in enumerate(lines):
        x=-sum(w for _,w in ln_)/2
        for i,w in ln_:
            a=tm[i][0]<=T<tm[i][1];
            if a:g.box(x+2,r*92-66,w-4,86,18,col,0,soft=False)
            g.tx(ws[i],x+w/2,r*92,sz,'#ffffff',F1,9 if not a else 5,dk(col,.75) if a else '#140a28');x+=w
    g.pop()
HEAD=getattr(M,'HEAD',None) or {'den':'CÔ ĐÈN ĐỎ KỂ LUẬT','bia':'XE BIẾT NÓI KỂ LUẬT'}[ep]
def frame(f):
    T=f/FPS;i=max(k for k in range(len(L)) if starts[k]<=T);t=T-starts[i];d=starts[i+1]-starts[i];l=L[i]
    def o(w):return float(env[f]) if l['who']==w else 0.
    c=g.c;c.save();z=1.0+.07*(1-ease(t/.28))+.02*ease(t/max(d,1));c.translate(540,900);c.scale(z,z);c.translate(-540,-900)
    M.draw(g,l['tag'],t,d,T,o);c.restore()
    if t<.1 and i:g.col('#ffffff',.55*(1-t/.1));c.paint()
    g.lin(0,1380,0,1920,(0,(0,0,0,0)),(1,(0,0,0,.45)));c.rectangle(0,1380,W,540);c.fill()
    w=g.tw(HEAD,36);g.rr(40,96,w+56,62,31);g.col('#140a28',.78);c.fill();g.tx(HEAD,68,140,36,'#ffd83a',al='l')
    if l['tag'] in getattr(M,'FINE_TAGS',('fine','lv1','lv2','lv3','lic1')):g.tx(__import__('time').strftime('Mức phạt cập nhật tháng %m/%Y'),40,1830,30,'#ffffff',F2,4,al='l')
    caps(l,T);return S
if __name__=='__main__':
    if sys.argv[2]=='sheet':
        import cv2,time;t0=time.time();ims=[];pk=[float(a) for a in sys.argv[3].split(',')]
        for k in range(len(L)):
            for p in pk:
                f=int((starts[k]+(starts[k+1]-starts[k])*p)*FPS);frame(f);S.flush();a=np.frombuffer(S.get_data(),np.uint8).reshape(H,-1)[:,:W*4].reshape(H,W,4)[:,:,:3];ims.append(cv2.resize(a,(360,640),interpolation=cv2.INTER_AREA))
        print('ms/frame',1000*(time.time()-t0)/len(ims))
        for s in range(0,len(ims),12):
            r=ims[s:s+12];r+=[np.zeros_like(r[0])]*(12-len(r));cv2.imwrite(f'w/{ep}_{s//12}.jpg',np.vstack([np.hstack(r[:6]),np.hstack(r[6:])]))
    else:
        a,b=int(sys.argv[2]),min(NF,int(sys.argv[3]));out=sys.argv[4]
        P=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 20 -threads 1 -g 60 -pix_fmt yuv420p tmp_{out}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):frame(f);S.flush();P.stdin.write(S.get_data())
        P.stdin.close();assert P.wait()==0;import os;os.replace('tmp_'+out,out)
