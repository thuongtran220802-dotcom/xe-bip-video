"""Dựng Shorts dọc 1080x1920: cảnh ngang 1920x1080 thu vào khung giữa, tiêu đề lớn phía trên, phụ đề to phía dưới.
python3 main_v.py <ep> sheet .6 | fr tag:p ... | <a> <b> out.mp4"""
import sys,json,subprocess,importlib,os,soundfile as sf
from rb16 import *
ep=sys.argv[1];M=importlib.import_module('sc_'+ep);J=json.load(open(f'w/{ep}.json'));L=J['lines'];D=J['dur'];FPS=30
y,sr=sf.read(f'w/{ep}.wav',dtype='f')
NF=int(D*FPS);h=sr//FPS;env=np.array([np.sqrt((y[i*h:(i+1)*h]**2).mean()) if i*h<len(y) else 0 for i in range(NF+2)]);env=np.clip(env/.16,0,1);env=(env+np.roll(env,1))/2
starts=[max(0,l['t']-.12) if i else 0 for i,l in enumerate(L)]+[D]
VW,VH=1080,1920;K=VW/1920;PY=440;PH=int(1080*K)
S=C.ImageSurface(C.FORMAT_RGB24,W,H);g=G(S)
V=C.ImageSurface(C.FORMAT_RGB24,VW,VH);gv=G(V);cv=gv.c
COL={'teo':'#1b8fe8','nu':'#e8357f','bam':'#6a4be0'}
HK=getattr(M,'HOOKV',('TIN NÓNG','ROBLOX'));SRCV=getattr(M,'SRCV','')
def caps(l,T,N=19):
    ws=l['text'].split();n=[len(w)+2+(3 if w[-1] in ',.!?' else 0) for w in ws];tot=sum(n);acc=0;tm=[]
    for w,k in zip(ws,n):tm.append((l['t']+l['d']*acc/tot,l['t']+l['d']*(acc+k)/tot));acc+=k
    ph=[[]]
    for i,w in enumerate(ws):
        ph[-1].append(i)
        if w[-1] in '.!?' or (w[-1]==',' and len(ph[-1])>2 and i<len(ws)-2):ph.append([])
    gr=[];ch=lambda z:sum(len(ws[j])+1 for j in z)-1
    for q in ph:
        if not q:continue
        k=max(1,math.ceil(ch(q)/N));tt=ch(q)/k;cur=[];done=0
        for i in q:
            if cur and ch(cur)+len(ws[i])/2>tt and done<k-1:gr.append(cur);cur=[];done+=1
            cur.append(i)
        gr.append(cur)
    A=[q for q in gr if tm[q[0]][0]<=T+.05];q=(A or gr[:1])[-1]
    if T>l['t']+l['d']+.35:return
    col=COL.get(l['who'],'#5ad07a');sz=84;wd=[gv.tw(ws[i],sz)+22 for i in q];tw=sum(wd);k0=min(1,1000/tw)
    k=(1+.1*(1-ease((T-tm[q[0]][0])/.14)))*k0;gv.push(540,1262,0,k);x=-tw/2
    for i,w in zip(q,wd):
        a=tm[i][0]<=T<tm[i][1]
        if a:gv.box(x+1,-sz*.9,w-2,sz*1.2,20,col,0,soft=False)
        gv.tx(ws[i],x+w/2,0,sz,'#ffffff',F1,11 if not a else 6,dk(col,.75) if a else '#140a28');x+=w
    gv.pop()
def scene(f,i,T):
    t=T-starts[i];d=starts[i+1]-starts[i];l=L[i]
    def o(w):return float(env[f]) if l['who']==w else 0.
    c=g.c;c.save();z=1.0+.07*(1-ease(t/.28))+.025*ease(t/max(d,1));sh=getattr(M,'SHAKE',{}).get(l['tag']);dx=dy=0
    if sh and sh<t<sh+.45:a=(1-(t-sh)/.45)*16;dx,dy=sin(t*90)*a,cos(t*77)*a
    c.translate(960+dx,520+dy);c.scale(z,z);c.translate(-960,-520);M.draw(g,l['tag'],t,d,T,o);c.restore()
    if t<.1 and i:g.col('#ffffff',.5*(1-t/.1));c.paint()
def frame(f):
    T=f/FPS;i=max(k for k in range(len(L)) if starts[k]<=T);l=L[i];scene(f,i,T)
    gv.lin(0,0,0,VH,(0,'#1c1450'),(.55,'#34207a'),(1,'#10082e'));cv.paint()
    for k,(cx,cy,r,cc) in enumerate(((120,240,320,'#e8357f'),(980,980,380,'#1b8fe8'),(300,1500,300,'#6a4be0'))):gv.glow(cx+30*sin(T*.8+k),cy+24*cos(T*.7+k),r,cc,.28)
    # tiêu đề
    gv.box(44,62,gv.tw('TIN NÓNG ROBLOX',38)+104,70,35,'#d8203c',0,soft=False);gv.ell(84,97,11+2*sin(T*6),11+2*sin(T*6),'#ffffff',0,soft=False);gv.tx('TIN NÓNG ROBLOX',112,111,38,'#ffffff',al='l')
    p=back(T/.35) if T>0 else 0
    gv.push(540,300,sin(T*2.2)*.012,max(p,.01));gv.tx(HK[0],0,0,min(150,int(1000/max(1,len(HK[0]))*1.62)),'#ffd83a',F1,22,'#1b1033',maxw=1000);gv.pop()
    gv.tx(HK[1],540,395,50,'#ffffff',F2,9,'#140a28',maxw=1000)
    # khung cảnh
    cv.save();gv.rr(0,PY,VW,PH,0);cv.clip();cv.translate(0,PY);cv.scale(K,K);cv.set_source_surface(S,0,0);cv.get_source().set_filter(C.FILTER_BEST);cv.paint();cv.restore()
    gv.col('#ffffff');cv.set_line_width(7);cv.move_to(0,PY);cv.line_to(VW,PY);cv.move_to(0,PY+PH);cv.line_to(VW,PY+PH);cv.stroke()
    # nhãn người nói
    nm={'teo':'TÈO','nu':'NỤ','bam':'BẤM'}[l['who']];cc=COL[l['who']];w=gv.tw(nm,44)+56;gv.box(36,PY+PH+22,w,64,22,cc,0,soft=False);gv.tx(nm,36+w/2,PY+PH+68,44,'#ffffff')
    caps(l,T)
    # lời mời xem video dài + nguồn
    pu=1+.04*sin(T*5);gv.push(540,1470,0,pu);gv.box(-410,-46,820,92,46,'#e8263c',0,soft=False);gv.poly([(-352,-18),(-352,18),(-322,0)],'#ffffff',0,soft=False);gv.tx('XEM ĐỦ Ở VIDEO DÀI TRÊN KÊNH',20,14,38,'#ffffff',maxw=700);gv.pop()
    gv.tx(SRCV,540,1556,28,'#d8d0f0',F2,0,maxw=1000)
    cv.rectangle(0,0,VW*T/D,10);gv.col('#ffd83a');cv.fill()
    return V
def arr():V.flush();return np.frombuffer(V.get_data(),np.uint8).reshape(VH,VW,4)[:,:,:3]
if __name__=='__main__':
    if sys.argv[2]=='sheet':
        import cv2;ims=[];pk=[float(a) for a in sys.argv[3].split(',')]
        for k in range(len(L)):
            for p in pk:frame(int((starts[k]+(starts[k+1]-starts[k])*p)*FPS));ims.append(cv2.resize(arr(),(360,640),interpolation=cv2.INTER_AREA))
        for s in range(0,len(ims),12):
            r=ims[s:s+12];r+=[np.zeros_like(r[0])]*(12-len(r));cv2.imwrite(f'w/{ep}_{s//12}.jpg',np.vstack([np.hstack(r[a:a+6]) for a in range(0,12,6)]),[1,82])
        print('cảnh',len(L),'dài',D)
    elif sys.argv[2]=='fr':
        import cv2
        for a in sys.argv[3:]:
            k,p=a.split(':');k=[l['tag'] for l in L].index(k);frame(int((starts[k]+(starts[k+1]-starts[k])*float(p))*FPS));cv2.imwrite(f'w/fr_{ep}_{L[k]["tag"]}.png',arr())
    else:
        a,b=int(sys.argv[2]),min(NF,int(sys.argv[3]));out=sys.argv[4]
        P=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {VW}x{VH} -r 30 -i - -c:v libx264 -preset veryfast -crf 22 -threads 1 -g 60 -pix_fmt yuv420p tmp_{out}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):frame(f);V.flush();P.stdin.write(V.get_data())
        P.stdin.close();assert P.wait()==0;os.replace('tmp_'+out,out)
