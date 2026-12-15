import numpy as np, librosa, soundfile as sf
sr=22050; hop=256; LAG=0.731; nfft=2048
d,_=librosa.load('/home/user/song/demo.wav',sr=sr); i,_=librosa.load('/home/user/song/inst.wav',sr=sr)
sh=int(round(LAG*sr)); i2=i[sh:]; m=min(len(d),len(i2)); d=d[:m]; i2=i2[:m]
Dc=librosa.stft(d,n_fft=nfft,hop_length=hop); D=np.abs(Dc); I=np.abs(librosa.stft(i2,n_fft=nfft,hop_length=hop))
t=np.arange(D.shape[1])*hop/sr+LAG
mask=((t>2)&(t<16.5))|((t>31.8)&(t<40))|((t>77)&(t<84.5))|((t>99)&(t<108))|((t>135)&(t<142.5))|((t>187)&(t<195))
g=(D[:,mask]*I[:,mask]).sum(1)/((I[:,mask]**2).sum(1)+1e-9)
res_in=np.sqrt(((D[:,mask]-g[:,None]*I[:,mask]).clip(0)**2).sum()/ (D[:,mask]**2).sum())
V=np.maximum(D-1.15*g[:,None]*I,0)
print('instr-only residual ratio',res_in)
# vocal-only audio (soft mask) for listening/debug
M=V/(D+1e-9); y=librosa.istft(Dc*M,hop_length=hop,length=m)
sf.write('/home/user/song/demo_voc2.wav',y,sr)
f=librosa.fft_frequencies(sr=sr,n_fft=nfft); band=(f>150)&(f<4000)
E=V[band].sum(0); 
np.savez('/home/user/song/demo_feat2.npz',t=t,E=E)
print('vocal-frames energy ratio', E[~mask].mean()/ (E[mask].mean()+1e-9))
