import numpy as np, json, wave, os, io
from scipy.signal import resample_poly
from piper import PiperVoice, SynthesisConfig
from script import SCENES
v=PiperVoice.load("/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx")
sc_cfg=SynthesisConfig(length_scale=1.15)
def gen(tx):
    b=io.BytesIO()
    with wave.open(b,"wb") as w: v.synthesize_wav(tx,w,syn_config=sc_cfg)
    b.seek(0); r=wave.open(b); n=r.readframes(r.getnframes())
    return np.frombuffer(n,dtype=np.int16).astype(np.float32)/32768,r.getframerate()
SR=44100
os.makedirs("wav",exist_ok=True)
meta=[]
for si,sc in enumerate(SCENES):
    lines=[]
    for li,(sp,tx) in enumerate(sc["lines"]):
        assert "robot" not in tx.lower()
        x,sr=gen(tx)
        # pitch/speed shift by playback-rate change
        f={"n":1.0,"b":1.12,"t":0.86}[sp]
        x=resample_poly(x,SR*100,int(sr*100*f))
        lines.append(x.astype(np.float32))
    meta.append([len(l)/SR for l in lines])
    np.save(f"wav/{sc['id']}.npy",np.array(lines,dtype=object),allow_pickle=True)
json.dump(meta,open("meta.json","w"))
tot=0
for sc,m in zip(SCENES,meta):
    d=max(sc["min"],sum(m)+len(m)*0.9+2.0); tot+=d
    print(sc["id"],round(sum(m),1),round(d,1))
print("total",tot)
