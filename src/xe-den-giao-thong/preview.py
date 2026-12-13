import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scenes
from PIL import Image, ImageDraw
OUT=sys.argv[1]; tm=json.load(open(OUT+'/timing.json'))
# (scene, line index, offset)
shots=[tuple(a.split(':')) for a in sys.argv[2:]]
sheet=Image.new("RGB",(1920,(len(shots)+2)//3*360))
for n,(sid,li,off) in enumerate(shots):
    x=next(v for v in tm if v['id']==sid)
    im=scenes.frame(sid,x['lt'][int(li)]+float(off),x['D'],x['lt'],x['ld']).resize((640,360),Image.LANCZOS)
    sheet.paste(im,((n%3)*640,(n//3)*360))
sheet.save(OUT+"/sheet.png")
