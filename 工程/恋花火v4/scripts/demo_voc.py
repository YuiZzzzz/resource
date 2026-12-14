import numpy as np, librosa, json
sr=22050; hop=256; LAG=0.731
d,_=librosa.load('/home/user/song/demo.wav',sr=sr); i,_=librosa.load('/home/user/song/inst.wav',sr=sr)
sh=int(round(LAG*sr)); i2=i[sh:]                     # inst shifted into demo timeline
m=min(len(d),len(i2)); d=d[:m]; i2=i2[:m]
D=np.abs(librosa.stft(d,n_fft=2048,hop_length=hop)); I=np.abs(librosa.stft(i2,n_fft=2048,hop_length=hop))
f=librosa.fft_frequencies(sr=sr,n_fft=2048); band=(f>180)&(f<5000)
# per-frame gain fit on low band where vocals are weak
g=np.median((D[(f>40)&(f<150)].sum(0)+1e-6)/(I[(f>40)&(f<150)].sum(0)+1e-6))
V=np.maximum(D-g*I*1.1,0)[band]
venergy=V.sum(0); venergy/=np.percentile(venergy,99)
logV=np.log1p(V*20)
flux=np.maximum(np.diff(logV,axis=1),0).sum(0); flux=np.r_[0,flux]; flux/=np.percentile(flux,99)
t=np.arange(len(flux))*hop/sr + LAG                  # convert to song (inst) time
np.savez('/home/user/song/demo_feat.npz',t=t,flux=flux,energy=venergy,g=g)
print('gain',g,len(t))
