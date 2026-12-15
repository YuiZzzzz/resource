import json, re, numpy as np
from pypinyin import lazy_pinyin
A=json.load(open('asr_demo.json')); TT=[a[0] for a in A]; TK=[a[1] for a in A]
lines=[l.strip() for l in open('lyrics.txt').read().splitlines() if l.strip()]
def units(l): return re.findall(r'wow|[一-鿿]',l)
U=[(li,k,u) for li,l in enumerate(lines) for k,u in enumerate(units(l))]
def py(c): return lazy_pinyin(c)[0] if re.match(r'[一-鿿]',c) else c.lower()
PU=[py(u) for _,_,u in U]; PT=[py(c) for c in TK]
def sim(a,b):
    if a==b: return 2.0
    # same final or initial
    if a[1:]==b[1:] or a[-2:]==b[-2:]: return 0.8
    if a[0]==b[0]: return 0.4
    return -1.0
n,m=len(U),len(A); D=np.full((n+1,m+1),-1e9); Bk=np.zeros((n+1,m+1),np.int8); D[0,:]=0
for i in range(1,n+1): D[i,0]=D[i-1,0]-0.6
for i in range(1,n+1):
    for j in range(1,m+1):
        c=[D[i-1,j-1]+sim(PU[i-1],PT[j-1]), D[i-1,j]-0.6, D[i,j-1]-0.5]
        k=int(np.argmax(c)); D[i,j]=c[k]; Bk[i,j]=k
i,j=n,m; match={}
while i>0 and j>0:
    k=Bk[i,j]
    if k==0:
        if sim(PU[i-1],PT[j-1])>0: match[i-1]=TT[j-1]
        i-=1;j-=1
    elif k==1: i-=1
    else: j-=1
print('matched',len(match),'of',n)
# per line
old=json.load(open('align.json'))
out=[]
for li,l in enumerate(lines):
    idx=[q for q,(a,k,u) in enumerate(U) if a==li]
    ts=[match.get(q) for q in idx]
    out.append(ts)
    s=' '.join(f"{U[q][2]}{'' if t is None else f'{t:.2f}'}" for q,t in zip(idx,ts))
    print(li, f"old {old[li]['times'][0]:.2f}", s[:150])
json.dump({'match':{str(k):v for k,v in match.items()}},open('asr_match.json','w'))
