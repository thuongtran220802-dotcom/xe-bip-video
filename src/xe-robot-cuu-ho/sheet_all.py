import json,sys,scenes
from PIL import Image
tm=json.load(open('out/timing.json'))
shots=[]
for a in sys.argv[2:]:
    sid,li,off=a.split(':'); x=next(v for v in tm if v['id']==sid)
    shots.append(scenes.frame(sid,x['lt'][int(li)]+float(off),x['D'],x['lt'],x['ld']).resize((480,270),Image.LANCZOS))
s=Image.new("RGB",(1440,(len(shots)+2)//3*270))
for n,im in enumerate(shots): s.paste(im,((n%3)*480,(n//3)*270))
s.save(sys.argv[1])
