import numpy as np, json, wave, io, os, sys
from scipy.signal import resample_poly
from piper import PiperVoice, SynthesisConfig
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import SCENES
OUT=sys.argv[1]; SR=44100
REP={"Dayton Engineering Laboratories":"Đây tơn En gi nia rinh La bô ra to ries","General Motors":"Gien nơ rồ Mô tơ","Byron Carter":"Bai rần Các tơ","Henry Leland":"Hen ri Li lần","Edward Deeds":"Éc uốt Đít","Belle Isle":"Bê Ai","Cadillac":"Ca đi lắc","Kettering":"Két tơ ring","Hagerty":"Hét ghơ ti","Leland":"Li lần","Detroit":"Đi troi","Delco":"Đen cô","Dayton":"Đây tơn"}
v=PiperVoice.load("/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx")
cfg=SynthesisConfig(length_scale=1.3)
os.makedirs(OUT+"/wav",exist_ok=True)
timing=[]; t0=0.0; spoken=[]
for sc in SCENES:
    t=0.15 if sc["id"]=="hook" else 0.45
    lt=[];ld=[];arrs={}
    for i,ln in enumerate(sc["lines"]):
        say=ln["say"] or ln["tx"]
        for a,b in REP.items(): say=say.replace(a,b)
        assert "robot" not in say.lower(); spoken.append(say)
        b=io.BytesIO()
        with wave.open(b,"wb") as w: v.synthesize_wav(say,w,syn_config=cfg)
        b.seek(0); r=wave.open(b); x=np.frombuffer(r.readframes(r.getnframes()),dtype=np.int16).astype(np.float32)/32768
        x=resample_poly(x,SR,r.getframerate()).astype(np.float32)
        arrs[f"l{i}"]=x
        lt.append(round(t,3)); ld.append(round(len(x)/SR,3)); t+=len(x)/SR+ln["pause"]+0.45
    D=round((t+sc["tail"])*30)/30
    np.savez(f"{OUT}/wav/{sc['id']}.npz",**arrs)
    timing.append(dict(id=sc["id"],D=D,lt=lt,ld=ld,start=t0)); t0+=D
json.dump(timing,open(OUT+"/timing.json","w"))
open(OUT+"/spoken.txt","w").write("\n".join(spoken))
print("TOTAL",round(t0),"s =",round(t0/60,2),"min,",len(spoken),"câu")
