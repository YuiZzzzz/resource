import numpy as np, librosa, soundfile as sf
sr=22050; hop=256; nfft=2048; LAG=0.343
d,_=librosa.load('demo.wav',sr=sr); i,_=librosa.load('inst.wav',sr=sr)
sh=int(round(LAG*sr)); d2=d[sh:]; m=min(len(d2),len(i)); d2=d2[:m]; i2=i[:m]   # d2 now in inst timeline
Dc=librosa.stft(d2,n_fft=nfft,hop_length=hop); D=np.abs(Dc); I=np.abs(librosa.stft(i2,n_fft=nfft,hop_length=hop))
t=np.arange(D.shape[1])*hop/sr
# global per-freq gain using frames where inst loud but demo≈inst (robust: median ratio)
r=D/(I+1e-6); g=np.median(np.where(I>np.percentile(I,60,axis=1,keepdims=True),r,np.nan),axis=1); g=np.nan_to_num(g,nan=1.0)
V=np.maximum(D-1.2*g[:,None]*I,0)
M=V/(D+1e-9); y=librosa.istft(Dc*M,hop_length=hop,length=m); sf.write('voc.wav',y,sr)
f=librosa.fft_frequencies(sr=sr,n_fft=nfft); band=(f>150)&(f<4000)
E=V[band].sum(0); np.savez('feat.npz',t=t,E=E)
Es=np.convolve(E,np.ones(20)/20,'same'); thr=np.percentile(Es,35)*1.6
act=Es>thr
segs=[];s=None
for k,a in enumerate(act):
    if a and s is None: s=k
    if not a and s is not None:
        if t[k]-t[s]>0.25: segs.append((t[s],t[k]))
        s=None
# merge gaps < .35
mg=[]
for a,b in segs:
    if mg and a-mg[-1][1]<0.35: mg[-1]=(mg[-1][0],b)
    else: mg.append((a,b))
for a,b in mg: print(f'{a:6.2f}-{b:6.2f} ({b-a:4.1f})')
print(len(mg))
