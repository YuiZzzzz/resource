import numpy as np, librosa, json
sr=22050
d,_=librosa.load('demo.wav',sr=sr); i,_=librosa.load('inst.wav',sr=sr)
hop=512
a=librosa.onset.onset_strength(y=i,sr=sr,hop_length=hop); b=librosa.onset.onset_strength(y=d,sr=sr,hop_length=hop)
c=np.correlate(a-a.mean(),b-b.mean(),'full'); lag=c.argmax()-(len(b)-1)
print('lag frames',lag,'sec',lag*hop/sr)
# refine with raw-waveform xcorr around lag
L=lag*hop
best=None
for s in range(L-600,L+600,4):
    if s>=0: x=i[s:s+sr*60]; y=d[:sr*60]
    else: x=i[:sr*60]; y=d[-s:-s+sr*60]
    v=np.dot(x,y)/ (np.linalg.norm(x)*np.linalg.norm(y)+1e-9)
    if best is None or v>best[0]: best=(v,s)
print('refined',best[1]/sr,best[0])
tempo,beats=librosa.beat.beat_track(y=i,sr=sr)
bt=librosa.frames_to_time(beats,sr=sr); print('tempo',tempo,len(bt),bt[:6])
json.dump({'tempo':float(np.atleast_1d(tempo)[0]),'beats':bt.tolist(),'lag':best[1]/sr},open('ana.json','w'))
