import numpy as np, librosa, json
sr=22050; hop=256; LAG=0.731
y,_=librosa.load('/home/user/song/demo_voc2.wav',sr=sr)
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop))
f=librosa.fft_frequencies(sr=sr,n_fft=2048)
env=librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[(f>150)&(f<5000)],ref=np.max),sr=sr,hop_length=hop)
on=librosa.onset.onset_detect(onset_envelope=env,sr=sr,hop_length=hop,units='frames',delta=0.04,wait=3)
times=on*hop/sr+LAG; st=env[on]
# pitch track for note-change onsets
f0,vf,vp=librosa.pyin(y,fmin=110,fmax=900,sr=sr,hop_length=hop,frame_length=2048)
json.dump({'on':[[round(float(a),3),round(float(b),2)] for a,b in zip(times,st)]},open('/home/user/song/demo_on.json','w'))
np.savez('/home/user/song/demo_f0.npz',t=np.arange(len(f0))*hop/sr+LAG,f0=np.nan_to_num(f0),v=vf.astype(float))
print(len(times))
