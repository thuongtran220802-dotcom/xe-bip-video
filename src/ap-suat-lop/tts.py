import numpy as np, json, wave, io, os, sys, re
from scipy.signal import resample_poly
from piper import PiperVoice, SynthesisConfig
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SCENES, REP
OUT=sys.argv[1]; SR=44100
U=["không","một","hai","ba","bốn","năm","sáu","bảy","tám","chín"]
def n2v(n):
    if n<10: return U[n]
    if n<20: return "mười"+("" if n==10 else " "+("lăm" if n==15 else U[n-10]))
    if n<100:
        t,o=divmod(n,10); s=U[t]+" mươi"
        if o==0: return s
        return s+" "+("mốt" if o==1 else "lăm" if o==5 else U[o])
    h,r=divmod(n,100); s=U[h]+" trăm"
    if r==0: return s
    return s+(" lẻ "+U[r] if r<10 else " "+n2v(r))
def numw(m):
    s=m.group(0)
    return " ".join(U[int(c)] for c in s) if len(s)>=4 else n2v(int(s))
def speak(x):
    for a,b in REP.items(): x=x.replace(a,b)
    x=x.replace("%"," phần trăm").replace("/"," ")
    x=re.sub(r"\d+",numw,x)
    x=re.sub(r"(?i)robot","rô bốt",x)
    return x
v=PiperVoice.load("/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx")
cfg=SynthesisConfig(length_scale=1.3)
os.makedirs(OUT+"/wav",exist_ok=True)
timing=[]; t0=0.0; spoken=[]
for sc in SCENES:
    t=0.15 if sc["id"]=="hook" else 0.4
    lt=[];ld=[];arrs={}
    for i,ln in enumerate(sc["lines"]):
        say=speak(ln["say"] or ln["tx"])
        assert "robot" not in say.lower(); spoken.append(say)
        b=io.BytesIO()
        with wave.open(b,"wb") as w: v.synthesize_wav(say,w,syn_config=cfg)
        b.seek(0); r=wave.open(b); x=np.frombuffer(r.readframes(r.getnframes()),dtype=np.int16).astype(np.float32)/32768
        x=resample_poly(x,SR,r.getframerate()).astype(np.float32)
        arrs[f"l{i}"]=x
        lt.append(round(t,3)); ld.append(round(len(x)/SR,3)); t+=len(x)/SR+ln["pause"]+1.05
    D=round((t+sc["tail"])*30)/30
    np.savez(f"{OUT}/wav/{sc['id']}.npz",**arrs)
    timing.append(dict(id=sc["id"],D=D,lt=lt,ld=ld,start=t0)); t0+=D
json.dump(timing,open(OUT+"/timing.json","w"))
open(OUT+"/spoken.txt","w").write("\n".join(spoken))
print("TOTAL",round(t0),"s =",round(t0/60,2),"min,",len(spoken),"câu")
