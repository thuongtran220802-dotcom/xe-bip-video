import sys,cv2,numpy as np
o=sys.argv[1];n=int(sys.argv[2]);a=sys.argv[3:];w=400
fs=[cv2.resize(cv2.imread(f'sh_{k}.jpg'),(w,w*16//9),interpolation=cv2.INTER_AREA) for k in a]
for f,k in zip(fs,a): cv2.putText(f,k,(6,702),0,.8,(0,0,0),4);cv2.putText(f,k,(6,702),0,.8,(255,255,255),2)
while len(fs)%n: fs.append(np.zeros_like(fs[0]))
cv2.imwrite(o,np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)]))
