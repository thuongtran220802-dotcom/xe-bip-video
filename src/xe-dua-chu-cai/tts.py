import numpy as np, json, wave, io, os, sys, re
from scipy.signal import resample_poly
from piper import PiperVoice, SynthesisConfig
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SCENES
OUT=sys.argv[1]; SR=44100
v=PiperVoice.load("/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx")
cfg=SynthesisConfig(length_scale=1.10)
PITCH={"n":1.0,"b":1.13,"g":0.87,"s":1.2,"d":0.96}
os.makedirs(OUT+"/wav",exist_ok=True)
timing=[]; t0=0.0; spoken=[]
for sc in SCENES:
    t=0.8 if sc["id"]!="hook" else 0.2
    lt=[];ld=[];arrs={}
    for i,line in enumerate(sc["lines"]):
        sp,tx,pause=line[:3]; say=line[3] if len(line)>3 else tx
        assert "robot" not in say.lower(); spoken.append(say)
        b=io.BytesIO()
        with wave.open(b,"wb") as w: v.synthesize_wav(say,w,syn_config=cfg)
        b.seek(0); r=wave.open(b); x=np.frombuffer(r.readframes(r.getnframes()),dtype=np.int16).astype(np.float32)/32768
        x=resample_poly(x,SR*100,int(r.getframerate()*100*PITCH[sp])).astype(np.float32)
        arrs[f"l{i}"]=x
        lt.append(round(t,3)); ld.append(round(len(x)/SR,3)); t+=len(x)/SR+pause*0.85
    D=round((t+sc["tail"])*30)/30
    np.savez(f"{OUT}/wav/{sc['id']}.npz",**arrs)
    timing.append(dict(id=sc["id"],D=D,lt=lt,ld=ld,start=t0)); t0+=D
    print(sc["id"],round(D,1))
json.dump(timing,open(OUT+"/timing.json","w"))
open(OUT+"/spoken.txt","w").write("\n".join(spoken))
print("TOTAL",t0, t0/60, len(spoken))
