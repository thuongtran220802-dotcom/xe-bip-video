import sys,importlib,cv2
from rb16 import *
ep=sys.argv[1];tt=[float(a) for a in sys.argv[2].split(',')];M=importlib.import_module('sc_'+ep)
S=C.ImageSurface(C.FORMAT_RGB24,W,H);g=G(S);tags=list(M.SC);ims=[]
for n in tags:
    for t in tt:
        g.c.save();M.draw(g,n,t,4.5,t,lambda w:.6 if w==M.WHO[n] else 0.);g.c.restore();S.flush()
        a=np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];ims.append(cv2.putText(cv2.resize(a,(640,360),interpolation=cv2.INTER_AREA).copy(),n,(8,24),0,.8,(255,255,255),2))
for s in range(0,len(ims),15):
    r=ims[s:s+15];r+=[np.zeros_like(r[0])]*(15-len(r));cv2.imwrite(f'w/pv_{ep}_{s//15}.jpg',np.vstack([np.hstack(r[a:a+3]) for a in range(0,15,3)]),[1,80])
print(len(ims))
