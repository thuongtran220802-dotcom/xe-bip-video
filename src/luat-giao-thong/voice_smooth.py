# giọng mượt: đọc nhanh ngay từ lúc tạo giọng, KHÔNG tua nhanh (atempo/rubberband làm nhòe phụ âm); làm êm đầu/cuối câu
import subprocess
from voice import *
def af(x,sr,f):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f,'-f','f32le','-ar',str(sr),'-'],input=x.astype('f').tobytes(),capture_output=True,check=True);return np.frombuffer(r.stdout,'f').copy()
def raw(s,sid,sp,steps=20):
    g=so.GenerationConfig();g.sid=sid;g.speed=sp;g.num_steps=steps;g.extra={'lang':'vi'}
    a=tts.generate(s,g);sr=a.sample_rate;x=np.array(a.samples,dtype='f');i=np.where(abs(x)>.006)[0];return x[max(0,i[0]-int(.03*sr)):i[-1]+int(.09*sr)],sr
def lift(x,sr,st):  # đọc chậm hơn rồi nâng cao độ bằng đổi tần số mẫu: không kéo giãn nên không rè
    return af(x,sr,f'asetrate={int(sr*2**(st/12))},aresample={sr}:resampler=soxr') if HAS_SOXR else af(x,sr,f'asetrate={int(sr*2**(st/12))},aresample={sr}')
HAS_SOXR='--enable-libsoxr' in subprocess.run(['ffmpeg','-version'],capture_output=True,text=True).stdout
def polish(x,sr):
    x=af(x,sr,'highpass=f=70,acompressor=threshold=0.12:ratio=2:attack=8:release=120')
    a,b=int(.01*sr),int(.05*sr);x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b)
    return x*(.13/np.sqrt((x[abs(x)>.01]**2).mean()))
