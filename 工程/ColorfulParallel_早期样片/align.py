import numpy as np, json, re
P=json.load(open('peaks.json')); PT=np.array([p[0] for p in P]); PS=np.array([p[2] for p in P]); PG=np.array([p[3] for p in P])
PS=np.minimum(PS/np.percentile(PS,80),1.5)
lines=[l.strip() for l in open('lyrics.txt').read().splitlines() if l.strip()]
SEC=[((20,77.5),range(0,14)),((87.5,132.8),range(14,25)),((136.5,153),range(25,29)),((169,201.8),range(29,37))]
def units(l):
    out=[];sp=False
    for m in re.finditer(r'wow|[一-鿿A-Za-z]|\s|・',l):
        s=m.group()
        if s.isspace() or s=='・': sp=True; continue
        out.append({'u':s,'after_space':sp}); sp=False
    return out
res={}
for (a,b),R in SEC:
    idx=np.where((PT>=a)&(PT<=b))[0]; pt,ps,pg=PT[idx],PS[idx],PG[idx]
    U=[]
    for li in R:
        for k,u in enumerate(units(lines[li])): U.append((li,k,u))
    n,m=len(U),len(pt); D=np.full((n+1,m+1),1e9); B=np.zeros((n+1,m+1),np.int8); D[0,0]=0
    for j in range(1,m+1): D[0,j]=D[0,j-1]+.3*ps[j-1]
    for i in range(1,n+1):
        li,k,u=U[i-1]
        for j in range(0,m+1):
            best=D[i-1,j]+1.6; bb=2
            if j>0:
                c=D[i-1,j-1]-ps[j-1]
                if k==0: c+= 2.5*max(0,.25-pg[j-1])/.25 - .8*min(pg[j-1],1)
                elif not u['after_space'] and pg[j-1]>.35: c+=1.2
                if c<best: best,bb=c,1
                s=D[i,j-1]+.3*ps[j-1]
                if s<best: best,bb=s,3
            D[i,j]=best;B[i,j]=bb
    i,j=n,int(np.argmin(D[n]))
    while i>0:
        bb=B[i,j]
        if bb==1: res[(U[i-1][0],U[i-1][1])]=float(pt[j-1]); i-=1;j-=1
        elif bb==2: i-=1
        else: j-=1
out=[]
for li,l in enumerate(lines):
    us=units(l); ts=[res.get((li,k)) for k in range(len(us))]
    kn=[k for k,x in enumerate(ts) if x is not None]
    for k in range(len(us)):
        if ts[k] is None:
            pv=[q for q in kn if q<k]; nx=[q for q in kn if q>k]
            if pv and nx: q0,q1=pv[-1],nx[0]; ts[k]=ts[q0]+(ts[q1]-ts[q0])*(k-q0)/(q1-q0)
            elif pv: ts[k]=ts[pv[-1]]+.21*(k-pv[-1])
            elif nx: ts[k]=ts[nx[0]]-.21*(nx[0]-k)
    out.append({'text':l,'units':[u['u'] for u in us],'times':[round(x,3) for x in ts],'nmatch':len(kn)})
    print(f"{li:2d} {ts[0]:7.2f}-{ts[-1]:7.2f} {len(kn):2d}/{len(us):2d} {l}")
json.dump(out,open('align.json','w'),ensure_ascii=False)
