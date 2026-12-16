import json,subprocess,sys,os
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import frames
OUT=sys.argv[1]
tm=json.load(open(OUT+'/timing.json'))
TOTAL=sum(x['D'] for x in tm)
os.makedirs(OUT+'/seg',exist_ok=True)
def run(x):
    out=f"{OUT}/seg/{x['id']}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    for i in range(int(round(x['D']*30))):
        im=frames.frame(x['id'],i/30,x['D'],x['lt'],x['ld'],x['start'],TOTAL)
        if i<5 and x['id']!="hook": im=im.point(lambda v,a=(i+2)/7: int(v*a))
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0
    return x['id']
if __name__=="__main__":
    with Pool(2) as pl:
        for r in pl.imap_unordered(run,tm): print(r,flush=True)
    open(OUT+"/list.txt","w").write("".join(f"file 'seg/{x['id']}.mp4'\n" for x in tm))
