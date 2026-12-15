import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scenes
from PIL import Image
OUT=sys.argv[1]; tm={x['id']:x for x in json.load(open(OUT+'/timing.json'))}
shots=[]
for a in sys.argv[2:]:
    sid,k=a.split(':'); x=tm[sid]; k=int(k)
    t=x['lt'][k]+x['ld'][k]+0.25
    shots.append(scenes.frame(sid,t,x['D'],x['lt'],x['ld']).resize((640,360)))
n=len(shots); sheet=Image.new('RGB',(1920,360*((n+2)//3)),'black')
for i,im in enumerate(shots): sheet.paste(im,((i%3)*640,(i//3)*360))
sheet.save(OUT+'/sheet.jpg',quality=88)
