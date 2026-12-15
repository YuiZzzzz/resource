import numpy as np, librosa, json
sr=22050; hop=256
y,_=librosa.load('voc.wav',sr=sr)
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop)); f=librosa.fft_frequencies(sr=sr,n_fft=2048)
env=librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[(f>150)&(f<5000)],ref=np.max),sr=sr,hop_length=hop)
on=librosa.onset.onset_detect(onset_envelope=env,sr=sr,hop_length=hop,units='frames',delta=0.05,wait=4)
z=np.load('feat.npz'); t,E=z['t'],z['E']; Es=np.convolve(E,np.ones(6)/6,'same')
thr=np.percentile(Es,40)*1.5
P=[]
for k in on:
    a=k; b=min(len(Es)-1,k+8)
    if Es[a:b+1].max()>thr: P.append((round(float(t[k]),3),round(float(env[k]),2),round(float(Es[a:b+1].max()),1)))
# gap before each onset: frames below thr
for q in range(len(P)):
    k=int(P[q][0]/(hop/sr)); j=k-1; 
    while j>0 and Es[j]<thr: j-=1
    P[q]=P[q]+(round(float(t[k]-t[j]),2),)
json.dump(P,open('peaks.json','w'))
print(len(P))
import re
txt=open('lyrics.txt').read()
lines=[l.strip() for l in txt.splitlines() if l.strip()]
n=sum(len(re.findall(r'[一-鿿]|wow',l)) for l in lines); print('lines',len(lines),'syl',n)
