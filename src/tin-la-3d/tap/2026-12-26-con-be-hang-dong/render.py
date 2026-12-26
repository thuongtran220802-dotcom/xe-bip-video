import sys,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
from shot import page
SEG=[(0, 156), (156, 308), (308, 439), (439, 579), (579, 723), (723, 912), (912, 1031), (1031, 1221), (1221, 1398), (1398, 1613), (1613, 1793), (1793, 1950)]
with sync_playwright() as p:
    for i in map(int,sys.argv[1:]):
        b,g=page(p);a,z=SEG[i];t0=time.time()
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','mjpeg','-framerate','30','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-r','30','-video_track_timescale','30000',f'tmp{i}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,z): f.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t,.93)',n/30).split(',')[1]))
        f.stdin.close();assert f.wait()==0;os.rename(f'tmp{i}.mp4',f'part{i}.mp4');b.close();print('done',i,z-a,round(time.time()-t0),flush=True)
