import sherpa_onnx as so,numpy as np,soundfile as sf,re,unicodedata
d='dl/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
def T(n=2):return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(d+'duration_predictor.int8.onnx',d+'text_encoder.int8.onnx',d+'vector_estimator.int8.onnx',d+'vocoder.int8.onnx',d+'tts.json',d+'unicode_indexer.bin',d+'voice.bin'),num_threads=n)))
tts=T()
def say(s,sid,sp=1.1,steps=12):
    g=so.GenerationConfig();g.sid=sid;g.speed=sp;g.num_steps=steps;g.extra={'lang':'vi'}
    a=tts.generate(s,g);x=np.array(a.samples,dtype='f');i=np.where(abs(x)>.012)[0];return x[max(0,i[0]-600):i[-1]+1800],a.sample_rate
w='dl/sherpa-onnx-whisper-small/small-'
asr=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='vi',task='transcribe',num_threads=2)
def hear(x,sr):
    s=asr.create_stream();s.accept_waveform(sr,x);asr.decode_stream(s);return s.result.text.strip()
def words(s):return re.findall(r'\w+',unicodedata.normalize('NFC',s.lower()))
def wer(a,b):
    a,b=words(a),words(b);D=list(range(len(b)+1))
    for i,x in enumerate(a):
        p=D[:];D[0]=i+1
        for j,y in enumerate(b):D[j+1]=min(p[j]+(x!=y),p[j+1]+1,D[j]+1)
    return D[-1]/len(a)
def pitch(x,sr):
    f=[];n=int(.04*sr)
    for i in range(0,len(x)-n,int(.02*sr)):
        y=x[i:i+n]
        if np.sqrt((y*y).mean())<.03:continue
        y=y-y.mean();r=np.fft.irfft(abs(np.fft.rfft(y,2*n))**2)[:n];lo,hi=sr//400,sr//75;k=lo+r[lo:hi].argmax()
        if r[k]>.5*r[0]:f.append(sr/k)
    f=np.array(f);return np.median(f),np.std(12*np.log2(f/np.median(f)))
