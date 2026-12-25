import sys,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
from shot import page
SEG=[(0, 80), (80, 180), (180, 246), (246, 347), (347, 478), (478, 569), (569, 661), (661, 752), (752, 875), (875, 998), (998, 1097), (1097, 1187), (1187, 1317), (1317, 1402), (1402, 1498), (1498, 1621), (1621, 1726), (1726, 1875)]
with sync_playwright() as p:
    for i in map(int,sys.argv[1:]):
        b,g=page(p);a,z=SEG[i];t0=time.time()
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','mjpeg','-framerate','30','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-r','30','-video_track_timescale','30000',f'tmp{i}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,z): f.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t,.93)',n/30).split(',')[1]))
        f.stdin.close();assert f.wait()==0;os.rename(f'tmp{i}.mp4',f'part{i}.mp4');b.close();print('done',i,z-a,round(time.time()-t0),flush=True)
