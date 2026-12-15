import sys, importlib, os
os.environ.setdefault('EP', sys.argv[1])
e = importlib.import_module(sys.argv[1])
import common as C, render as R
from PIL import Image
ims = [C.pic(f['kind']) for f in e.FRIENDS] + [C.pic('car')]
W = 2400; out = Image.new('RGB', (W, 1300), (150, 200, 240))
x = y = 10; rh = 0
for im in ims:
    if x + im.width > W: x = 10; y += rh + 20; rh = 0
    out.paste(im, (x, y), im); x += im.width + 20; rh = max(rh, im.height)
out.save(sys.argv[2])
