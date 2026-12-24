import sys;ep=sys.argv[1];args=sys.argv[2:];sys.argv=['main.py',ep,'x']
import cv2
from main import *
ims=[]
for a in args:
    k,p=a.split(':');k=[l['tag'] for l in L].index(k);f=int((starts[k]+(starts[k+1]-starts[k])*float(p))*FPS);frame(f);S.flush();ims.append(cv2.resize(np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(480,853),interpolation=cv2.INTER_AREA))
cv2.imwrite('w/fr.jpg',np.hstack(ims))
