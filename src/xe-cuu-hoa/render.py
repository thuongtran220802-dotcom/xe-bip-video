import json,subprocess,sys,os
from multiprocessing import Pool
sys.path.insert(0,'.')
import scenes
tm=json.load(open('timing.json'))
os.makedirs('seg',exist_ok=True)
def run(x):
    out=f"seg/{x['id']}.mp4"
    n=int(round(x['D']*30))
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","24","-pix_fmt","yuv420p","-r","30",out],stdin=subprocess.PIPE)
    for i in range(n):
        im=scenes.frame(x['id'],i/30,x['D'],x['lt'],x['ld'])
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    return x['id']
if __name__=="__main__":
    todo=[x for x in tm if not os.path.exists(f"seg/{x['id']}.done")]
    with Pool(2) as pl:
        for r in pl.imap_unordered(run,[x for x in tm if x["id"] not in ("hook","meet")]): print(r,flush=True)
