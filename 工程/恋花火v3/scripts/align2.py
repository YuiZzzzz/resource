import numpy as np, json, re
from scipy.signal import find_peaks
z=np.load('/home/user/song/demo_feat2.npz'); t,E=z['t'],z['E']
Es=np.convolve(E,np.ones(5)/5,'same'); dt=t[1]-t[0]
pk,pr=find_peaks(Es,prominence=np.percentile(Es,70)*0.15,distance=int(0.08/dt))
thr=np.percentile(np.convolve(E,np.ones(9)/9,'same'),40)
pk=[p for p in pk if Es[p]>thr*0.8]
PT=np.array([t[p] for p in pk]); PS=np.array([Es[p] for p in pk]); PS=PS/np.percentile(PS,90); PS=np.minimum(PS,1.5)
# syllable "onset" = rise point before each peak (half-height crossing on the left)
def onset_of(p):
    j=p; h=Es[p]*0.5
    while j>0 and Es[j]>h and t[p]-t[j]<0.15: j-=1
    return t[j]
PO=np.array([max(onset_of(p),t[p]-0.07) for p in pk])
for q in range(1,len(PO)): PO[q]=max(PO[q],PO[q-1]+0.05)
mc=[]
for a,b in zip(PO,PS):
    if mc and a-mc[-1][0]<0.1:
        if b>mc[-1][1]: mc[-1]=(mc[-1][0],b)
    else: mc.append((a,b))
PO=np.array([a for a,_ in mc]); PS=np.array([b for _,b in mc])
cues0=json.load(open('/home/user/song/cues.json')); cues=[]
for c in cues0:
    if c['text'].startswith('花火夜色绽放时 '):
        a=dict(c); b=dict(c)
        a['text']='花火夜色绽放时'; a['groups']=[g for g in c['groups'] if g['k1']<=6]; mid=c['start']+1.25; a['end']=mid
        b['text']=c['text'][len('花火夜色绽放时 '):]; b['groups']=[]; b['start']=mid
        cues+= [a,b]
    else: cues.append(c)
def units(text):
    out=[]; k=0     # list of (unit_text, [glyph indices])
    toks=re.findall(r"[A-Za-z]+|[^\sA-Za-z]",text)
    for tk in toks:
        if re.match('[A-Za-z]+$',tk):
            syl=re.findall(r'[^aeiou]*[aeiou]+(?:n(?![aeiou]))?|[^aeiou]+$',tk.lower()) or [tk]
            for s in syl: out.append((s,list(range(k,k+len(s))))); k+=len(s)
        else:
            out.append((tk,[k])); k+=1
    return out
U=[]   # (cue index, unit idx, is_first, silent)
for ci,c in enumerate(cues):
    us=units(c['text'])
    c['_units']=us
    seen=False
    for ui,(s,g) in enumerate(us):
        silent = s in '「」！!'
        U.append((ci,ui,(not silent) and not seen,silent))
        if not silent: seen=True
spoken=[u for u in U if not u[3]]
n=len(spoken); m=len(PO)
INF=1e9
D=np.full((n+1,m+1),INF); B=np.zeros((n+1,m+1),np.int8)
D[0,:]=np.arange(m+1)*0.0
for j in range(1,m+1): D[0,j]=D[0,j-1]+0.15*PS[j-1]
for i in range(1,n+1):
    ci,ui,first,_=spoken[i-1]; c=cues[ci]
    lo=c['start']-1.3; hi=c['end']+1.2
    for j in range(1,m+1):
        best=D[i-1,j]+1.2; b=2                       # char without a peak
        tj=PO[j-1]
        if lo<=tj<=hi:
            mc=D[i-1,j-1]-PS[j-1]
            if first: mc+=8.0*max(0,abs(tj-c['start'])-0.25)
            if mc<best: best=mc; b=1
        sp=D[i,j-1]+0.15*PS[j-1]                       # skip a peak (melisma, breath)
        if sp<best: best=sp; b=3
        D[i,j]=best; B[i,j]=b
# backtrack
i,j=n,m; assign=[None]*n
j=int(np.argmin(D[n]))
while i>0:
    b=B[i,j]
    if b==1: assign[i-1]=PO[j-1]; i-=1; j-=1
    elif b==2: i-=1
    else: j-=1
# fill unassigned by interpolation inside each cue
res={}
for (ci,ui,first,_),a in zip(spoken,assign): res[(ci,ui)]=a
for ci,c in enumerate(cues):
    us=c['_units']; ts=[res.get((ci,ui)) for ui in range(len(us))]
    sp=[ui for ui,(s,g) in enumerate(us) if s not in '「」！!']
    known=[(ui,ts[ui]) for ui in sp if ts[ui] is not None]
    if not known: known=[(sp[0],c['start'])]; ts[sp[0]]=c['start']
    for ui in sp:
        if ts[ui] is None:
            prev=[(u,x) for u,x in known if u<ui]; nxt=[(u,x) for u,x in known if u>ui]
            if prev and nxt: (u0,x0),(u1,x1)=prev[-1],nxt[0]; ts[ui]=x0+(x1-x0)*(ui-u0)/(u1-u0)
            elif prev: ts[ui]=prev[-1][1]+0.22*(ui-prev[-1][0])
            else: ts[ui]=nxt[0][1]-0.22*(nxt[0][0]-ui)
    for ui,(s,g) in enumerate(us):
        if ts[ui] is None:
            ts[ui]= (ts[ui-1]+0.15) if ui>0 and ts[ui-1] is not None else (min(x for x in ts if x is not None)-0.1)
    # sanity pass: keep the line inside its window, monotone, anchored near the subtitle start
    nxt_start=cues[ci+1]['start'] if ci+1<len(cues) else c['end']+1.0
    first=sp[0]; s0=ts[first] if abs(ts[first]-c['start'])<=0.45 else c['start']
    e0=max(s0+0.3*len(sp)*0.5, min(nxt_start-0.12, c['end']+0.6))
    good={first:s0}; last=s0
    for ui in sp[1:]:
        x=ts[ui]
        if x is not None and last+0.08<=x<=e0 and res.get((ci,ui)) is not None: good[ui]=x; last=x
    endT=min(e0, max(good.values())+0.25*(len(sp)-len(good)) + 0.25)
    for ui in sp:
        if ui in good: ts[ui]=good[ui]; continue
        prev=max([u for u in good if u<ui]); nx=[u for u in good if u>ui]
        if nx: u1=min(nx); ts[ui]=good[prev]+(good[u1]-good[prev])*(ui-prev)/(u1-prev)
        else:
            rem=[u for u in sp if u>prev]; k=rem.index(ui)+1
            ts[ui]=good[prev]+(endT-good[prev])*k/(len(rem)+0.5)
    for ui,(su,g) in enumerate(us):
        if su in '「」！!': ts[ui]=(ts[ui-1]+0.15) if ui>0 else ts[sp[0]]-0.1
    # per-glyph times
    glyph_t={}
    for (s,g),x in zip(us,ts):
        for q,k in enumerate(g): glyph_t[k]=x+q*0.03
    nG=len([ch for ch in c['text'] if ch!=' '])
    c['times']=[round(float(glyph_t[k]),3) for k in range(nG)]
    c['vstart']=c['times'][0]
    c['nAssigned']=sum(1 for ui in sp if res.get((ci,ui)) is not None); c['nUnits']=len(sp)
# drums for gentle snapping
dr=[d for d,s in json.load(open('/home/user/song/onsets.json'))['drums'] if s>=3.5]
for c in cues:
    for g in c['groups']:
        x=c['times'][g['k0']]; near=[d for d in dr if abs(d-x)<0.09] if g['lv']=='O' else []
        g['hit']=round(min(near,key=lambda d:abs(d-x)),3) if near else round(x,3)
    del c['_units']
json.dump(cues,open('/home/user/song/cues2.json','w'),ensure_ascii=False)
for c in cues:
    if any(g['lv']=='R' for g in c['groups']) or 'Koi' in c['text']:
        print('   ', ' '.join(f"{ch}{x:.2f}" for ch,x in zip([q for q in c['text'] if q!=' '],c['times'])))
    print(f"{c['start']:7.2f}->{c['vstart']:7.2f} {c['nAssigned']:2d}/{c['nUnits']:2d} {c['text'][:16]:<16} "+(' '.join(f"{g['text']}@{g['hit']}" for g in c['groups'])[:90]))
