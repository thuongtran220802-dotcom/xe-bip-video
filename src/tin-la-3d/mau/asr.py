import sherpa_onnx,numpy as np,glob,json
from scipy.signal import resample_poly
d='/home/claude/tts/sherpa-onnx-zipformer-vi-int8-2025-04-20/';g=lambda p:sorted(glob.glob(d+p))[0]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g('encoder*'),decoder=g('decoder*'),joiner=g('joiner*'),tokens=d+'tokens.txt',num_threads=2)
J=json.load(open('t.json'));a=np.load('voice.npy')+np.load('kid.npy')
for k,(x,y) in J['S'].items():
    s=r.create_stream();s.accept_waveform(22050,np.pad(a[int(x*22050):int(y*22050)],(3000,6000)).astype(np.float32));r.decode_stream(s);print(k,s.result.text)
