import sys,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
from shot import page
SEG=[(0, 206), (206, 396), (396, 507), (507, 681), (681, 776), (776, 883), (883, 1035), (1035, 1175), (1175, 1261), (1261, 1425), (1425, 1507), (1507, 1619), (1619, 1860)]
with sync_playwright() as p:
    for i in map(int,sys.argv[1:]):
        b,g=page(p);a,z=SEG[i];t0=time.time()
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','mjpeg','-framerate','30','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-r','30','-video_track_timescale','30000',f'tmp{i}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,z): f.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t,.93)',n/30).split(',')[1]))
        f.stdin.close();assert f.wait()==0;os.rename(f'tmp{i}.mp4',f'part{i}.mp4');b.close();print('done',i,z-a,round(time.time()-t0),flush=True)
