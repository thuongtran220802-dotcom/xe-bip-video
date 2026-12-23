import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
from PIL import Image, ImageDraw
im=Image.new("RGB",(1920,1080),(255,204,30))
d=D2(ImageDraw.Draw(im))
# đường phối cảnh nửa dưới (tọa độ nửa kích thước 960x540)
d.polygon([(330,540),(630,540),(520,262),(440,262)],fill=(40,48,76))
d.polygon([(0,540),(330,540),(440,262),(0,262)],fill=(60,170,100))
d.polygon([(630,540),(960,540),(960,262),(520,262)],fill=(60,170,100))
for i in range(5):
    y0=520-i*55; y1=y0-30; w0=6-i*0.9; 
    d.polygon([(480-w0*(1+i*0.2),y0),(480+w0*(1+i*0.2),y0),(480+w0*0.5,y1),(480-w0*0.5,y1)],fill=WHITE)
txt(d,480,74,"AI VẼ VẠCH",110,NAVY,0,WHITE,maxw=900)
d.rounded_rectangle([160,140,800,230],34,fill=(214,40,40),outline=WHITE,width=5)
txt(d,480,192,"ĐẦU TIÊN?",62,WHITE,0,NAVY,maxw=560)
im.save(sys.argv[1],optimize=True)
