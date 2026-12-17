import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import frames
from PIL import Image
OUT=sys.argv[1]; tm=json.load(open(OUT+'/timing.json')); tot=sum(x['D'] for x in tm)
# mỗi câu có hình mới -> 1 ô
shots=[]
for x in tm:
    ls=frames.BY[x['id']]["lines"]
    idx=[i for i,l in enumerate(ls) if l["vis"] is not None]
    for n,i in enumerate(idx):
        j=(idx[n+1] if n+1<len(idx) else len(ls))-1
        shots.append(frames.frame(x['id'],x['lt'][j]+x['ld'][j]*0.9,x['D'],x['lt'],x['ld'],x['start'],tot).resize((480,270)))
for page in range(0,len(shots),24):
    part=shots[page:page+24]; sheet=Image.new('RGB',(1920,270*((len(part)+3)//4)),'white')
    for i,im in enumerate(part): sheet.paste(im,((i%4)*480,(i//4)*270))
    sheet.save(f"{OUT}/sheet{page//24}.jpg",quality=85)
print(len(shots))
