import numpy as np, librosa, json, re
sr=22050
inst,_=librosa.load('/home/user/song/inst.wav',sr=sr); orig,_=librosa.load('/home/user/song/orig.wav',sr=sr)
n=min(len(inst),len(orig)); inst,orig=inst[:n],orig[:n]
voc=orig-1.02*inst
# drum hits: percussive part of instrumental, low+mid onset strength
H,P=librosa.effects.hpss(inst)
oenv=librosa.onset.onset_strength(y=P,sr=sr,hop_length=256)
dr=librosa.onset.onset_detect(onset_envelope=oenv,sr=sr,hop_length=256,units='time',backtrack=False,delta=0.08)
st=oenv[librosa.time_to_frames(dr,sr=sr,hop_length=256)]
# vocal note onsets
venv=librosa.onset.onset_strength(y=voc,sr=sr,hop_length=256)
vo=librosa.onset.onset_detect(onset_envelope=venv,sr=sr,hop_length=256,units='time',delta=0.05)
json.dump({'drums':[[round(float(t),3),round(float(s),2)] for t,s in zip(dr,st)],'vocal':[round(float(t),3) for t in vo]},open('/home/user/song/onsets.json','w'))
print(len(dr),len(vo), np.percentile(st,[50,80,95]))
