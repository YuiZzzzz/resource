import numpy as np, librosa, json
inst,sr=librosa.load('inst.wav',sr=22050); orig,_=librosa.load('orig.wav',sr=22050)
n=min(len(inst),len(orig)); inst,orig=inst[:n],orig[:n]
# alignment check via cross-correlation of onset envelopes
tempo,beats=librosa.beat.beat_track(y=inst,sr=sr)
bt=librosa.frames_to_time(beats,sr=sr)
print('tempo',tempo,'first beats',bt[:8])
# lag between orig and inst
a=librosa.onset.onset_strength(y=inst,sr=sr); b=librosa.onset.onset_strength(y=orig,sr=sr)
c=np.correlate(a-a.mean(),b-b.mean(),'full'); lag=c.argmax()-(len(b)-1)
print('lag frames',lag, lag*512/sr)
# gain-matched subtraction to get vocals
g=np.dot(orig,inst)/np.dot(inst,inst); voc=orig-g*inst; print('gain',g)
hop=2205 # 0.1s
def rms(x): return np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0,len(x)-hop,hop)])
rv=rms(voc); ri=rms(inst)
print('voc ratio', rms(voc).mean()/rms(orig).mean())
json.dump({'tempo':float(np.atleast_1d(tempo)[0]),'beats':bt.tolist(),'voc':rv.tolist(),'inst':ri.tolist()},open('ana.json','w'))
