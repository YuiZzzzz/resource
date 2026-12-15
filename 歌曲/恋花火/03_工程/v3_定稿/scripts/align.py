import numpy as np, json
sr=22050
z=np.load('/home/user/song/demo_feat2.npz'); tE,E=z['t'],z['E']
Es=np.convolve(E,np.ones(9)/9,'same'); thr=np.percentile(Es,45); act=Es>thr
P=np.load('/home/user/song/demo_f0.npz'); tf,f0,vf=P['t'],P['f0'],P['v']
on=json.load(open('/home/user/song/demo_on.json'))['on']
cues=json.load(open('/home/user/song/cues.json'))
# pitch-change candidates
midi=np.where(f0>0,12*np.log2(np.maximum(f0,1)/440)+69,np.nan)
pc=[]
for j in range(3,len(midi)-3):
    a=np.nanmedian(midi[j-3:j]); b=np.nanmedian(midi[j:j+3])
    if np.isfinite(a) and np.isfinite(b) and abs(b-a)>0.8: pc.append((tf[j],0.6))
# voiced starts
for j in range(1,len(vf)):
    if vf[j]>0.5 and vf[j-1]<=0.5: pc.append((tf[j],1.0))
cand=sorted([(t,s) for t,s in on]+pc)
# merge candidates closer than 60ms keeping max score
mc=[]
for t,s in cand:
    if mc and t-mc[-1][0]<0.06: mc[-1]=(mc[-1][0],max(mc[-1][1],s))
    else: mc.append((t,s))
def act_start(t0,t1):
    m=(tE>=t0)&(tE<=t1)&act
    return tE[m][0] if m.any() else None
out=[]
for ci,c in enumerate(cues):
    chars=[ch for ch in c['text'] if ch!=' ']
    if c['text'].startswith('「'): chars=[ch for ch in c['text'] if ch not in ' 「」']
    N=len(chars)
    nxt=cues[ci+1]['start'] if ci+1<len(cues) else c['end']+1
    s=act_start(c['start']-0.6,c['start']+0.7); s=s if s is not None else c['start']
    e=min(c['end']+0.3,nxt-0.05)
    C=[(t,sc) for t,sc in mc if s-0.08<=t<=e-0.12]
    if not C or abs(C[0][0]-s)>0.08: C=[(s,2.0)]+C
    else: C[0]=(C[0][0],2.0)
    M=len(C)
    if M>=N:
        # DP choose N of M (first fixed) maximizing score, gap>=0.09
        NEG=-1e9; dp=np.full((N,M),NEG); bk=np.zeros((N,M),int); dp[0][0]=C[0][1]
        for k in range(1,N):
            for j in range(1,M):
                best=NEG;bi=-1
                for q in range(j):
                    if dp[k-1][q]>NEG and C[j][0]-C[q][0]>=0.09 and dp[k-1][q]>best: best=dp[k-1][q];bi=q
                if bi>=0: dp[k][j]=best+C[j][1]; bk[k][j]=bi
        j=int(np.argmax(dp[N-1]))
        if dp[N-1][j]<=NEG/2: times=list(np.linspace(s,e-0.2,N))
        else:
            idx=[j]
            for k in range(N-1,0,-1): j=bk[k][j]; idx.append(j)
            times=[C[q][0] for q in reversed(idx)]
    else:
        times=[t for t,_ in C]
        while len(times)<N:   # split the longest gap
            g=[(times[i+1]-times[i],i) for i in range(len(times)-1)]+[(e-0.15-times[-1],len(times)-1)]
            L,i=max(g); times.insert(i+1,times[i]+L/2)
    out.append({'start':round(float(s),3),'end':c['end'],'times':[round(float(x),3) for x in times],'N':N,'M':M})
json.dump(out,open('/home/user/song/align.json','w'),ensure_ascii=False)
for c,o in zip(cues,out):
    ch=[x for x in c['text'] if x!=' ' and x not in '「」']
    print(f"{o['start']:7.2f} M{o['M']:2d}/N{o['N']:2d} "+' '.join(f"{a}{t:.2f}" for a,t in zip(ch,o['times'])))
