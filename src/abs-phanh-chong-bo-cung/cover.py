import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes import topcar,crate
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080)); d=D2(ImageDraw.Draw(im))
d.rectangle([0,0,960,540],fill=(255,204,30))
d.rectangle([0,270,960,520],fill=(50,56,76))
for k in range(8): d.rectangle([k*130+30,392,k*130+100,400],fill=(250,235,130))
topcar(d,330,360,(46,200,120),-0.25); crate(d,640,330)
txt(d,480,80,"ĐẠP PHANH GẤP",90,NAVY,0,WHITE,maxw=900)
txt(d,480,195,"VẪN LÁI ĐƯỢC?",90,(214,40,40),0,WHITE,maxw=900)
d.rounded_rectangle([640,430,920,505],28,fill=(214,40,40),outline=WHITE,width=5)
txt(d,780,468,"PHANH ABS",44,WHITE,maxw=240)
im.save(sys.argv[1],optimize=True)
