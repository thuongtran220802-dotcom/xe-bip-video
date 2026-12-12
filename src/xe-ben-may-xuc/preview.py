import json,sys
import scenes
tm=json.load(open('timing.json'))
import os; os.makedirs('prev',exist_ok=True)
from PIL import Image
tiles=[]
for x in tm:
    for f in (0.35,0.75):
        im=scenes.frame(x['id'],x['D']*f,x['D'],x['lt'],x['ld']).resize((640,360))
        tiles.append(im)
cols=4; rows=(len(tiles)+cols-1)//cols
sheet=Image.new("RGB",(640*cols,360*rows))
for i,im in enumerate(tiles): sheet.paste(im,((i%cols)*640,(i//cols)*360))
sheet.save('prev/sheet.png'); print(sheet.size)
