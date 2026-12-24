from voice_smooth import *
import voice_smooth as VS, tts_common as K, json
L=json.load(open('w/bia.json'))['lines']
C='highpass=f=70,acompressor=threshold=0.12:ratio=2:attack=8:release=120'
def rb(st,o):return f'rubberband=pitch={2**(st/12)}'+o
P={'goc':lambda x,sr,st:x,'nen':lambda x,sr,st:af(x,sr,C),
 'cu':lambda x,sr,st:af(x,sr,rb(st,':formant=preserved:pitchq=quality:transients=smooth:window=long')),
 'crisp':lambda x,sr,st:af(x,sr,rb(st,':formant=preserved:pitchq=quality')),
 'shifted':lambda x,sr,st:af(x,sr,rb(st,':pitchq=quality')),
 'resamp':lambda x,sr,st:af(x,sr,f'asetrate={int(sr*2**(st/12))},aresample={sr},rubberband=tempo={2**(-st/12)}')}
R={k:[] for k in P};RN={k:[] for k in P};rng=np.random.default_rng(0)
for i in(0,1,2,5,12,16,18,20,22,24):
    l=L[i];sid,sp,st=K.V[l['who']];x,sr=raw(l['text'],sid,sp*1.2)
    for k,f in P.items():
        z=f(x,sr,st);z=z*(.13/np.sqrt((z[abs(z)>.01]**2).mean()));z=np.concatenate([z,np.zeros(sr*2,'f')])
        R[k].append(wer(K.nz(l['text']),K.nz(hear(z,sr))));RN[k].append(wer(K.nz(l['text']),K.nz(hear((z+rng.normal(size=len(z))*.012).astype('f'),sr))))
for k in P:print(k,'%.3f'%np.mean(R[k]),'on %.3f'%np.mean(RN[k]))
