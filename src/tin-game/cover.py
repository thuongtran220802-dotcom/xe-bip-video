# python3 cover.py <ep> -> w/<ep>_cover.png. COVER trong sc_<ep>.py: (dòng 1, dòng 2, dòng 3)
import sys,importlib
from rb16 import *
ep=sys.argv[1];M=importlib.import_module('sc_'+ep);a,b,c=M.COVER
S=C.ImageSurface(C.FORMAT_RGB24,W,H);g=G(S)
if hasattr(M,'cover'):M.cover(g)
else:
    sun(g,.4,'#ffb000','#ffcf2e',1350,560)
    pad(g,1640,780,1.2,.6,'shock',(-.6,-.5),1,rot=.12,la=(-190,-120),ra=(190,-120),legs=False)
    teo(g,1180,1240,2.35,.95,1,mood='shock',lk=(-.4,-.4),lh=(-150,-150),rh=(120,-160),bl=0)
    g.box(60,28,600,92,30,'#d8203c',6,soft=False);g.ell(108,74,16,16,'#fff',0,soft=False);g.tx('TIN NÓNG ROBLOX',142,94,56,'#fff',al='l')
    g.tx(a,60,418,215,'#ffffff',F1,24,'#1b1033','l',820);g.tx(b,60,640,250,'#e8203c',F1,24,'#ffffff','l',900);g.box(60,770,800,170,30,'#1b1033',0,soft=False);g.tx(c,460,890,104,'#ffd83a',F1,maxw=740)
S.write_to_png(f'w/{ep}_cover.png')
