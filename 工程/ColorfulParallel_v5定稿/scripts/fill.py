import json,re,numpy as np
m={int(k):v for k,v in json.load(open('asr_match.json'))['match'].items()}
P=json.load(open('peaks.json')); PT=np.array([p[0] for p in P]); PS=np.array([p[2] for p in P]); PS=PS/np.percentile(PS,80)
lines=[l.strip() for l in open('lyrics.txt').read().splitlines() if l.strip()]
U=[(li,k,u) for li,l in enumerate(lines) for k,u in enumerate(re.findall(r'wow|[一-鿿]',l))]
n=len(U); T=[m.get(i) for i in range(n)]
# drop non-monotone anchors
last=-1
for i in range(n):
    if T[i] is not None:
        if T[i]<=last+0.05: T[i]=None
        else: last=T[i]
i=0
while i<n:
    if T[i] is not None: i+=1; continue
    j=i
    while j<n and T[j] is None: j+=1
    tA=T[i-1] if i>0 else None; tB=T[j] if j<n else None
    run=j-i
    if tA is None: tA=tB-0.25*(run+1)
    if tB is None: tB=tA+0.25*(run+1)
    # if run crosses a line boundary, allow a gap
    cand=[q for q in range(len(PT)) if tA+0.1<PT[q]<tB-0.1]
    if len(cand)>=run:
        # DP choose run peaks in order maximizing strength - spacing irregularity
        best={}
        import itertools
        K=len(cand)
        D=np.full((run+1,K+1),-1e9); D[0,:]=0; Bk={}
        for a in range(1,run+1):
            for b in range(a,K+1):
                v1=D[a,b-1]; v2=D[a-1,b-1]+PS[cand[b-1]]
                if v2>=v1: D[a,b]=v2; Bk[(a,b)]=1
                else: D[a,b]=v1; Bk[(a,b)]=0
        a,b=run,K; pick=[]
        while a>0:
            if Bk[(a,b)]==1: pick.append(cand[b-1]); a-=1
            b-=1
        pick=pick[::-1]
        for q,c in zip(range(i,j),pick): T[q]=float(PT[c])
    else:
        for q in range(i,j): T[q]=tA+(tB-tA)*(q-i+1)/(run+1)
    i=j
json.dump([[U[i][0],U[i][1],U[i][2],round(T[i],3)] for i in range(n)],open('times_asr.json','w'),ensure_ascii=False)
for li in range(len(lines)):
    q=[(u,t) for (a,k,u),t in zip(U,T) if a==li]
    print(li,' '.join(f'{u}{t:.2f}' for u,t in q)[:160])
