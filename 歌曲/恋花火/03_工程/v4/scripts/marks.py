import re, json, bisect
s=open('/home/user/docx/x/word/document.xml',encoding='utf-8').read()
lines=[]
for p in re.findall(r'<w:p[ >].*?</w:p>',s,flags=re.S):
    segs=[]
    for r in re.findall(r'<w:r[ >].*?</w:r>',p,flags=re.S):
        t=''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>',r,flags=re.S))
        if not t: continue
        c=re.search(r'<w:color w:val="([0-9A-Fa-f]{6})"',r); c=c.group(1) if c else ''
        segs.append((t,'O' if c=='EE822F' else 'R' if c=='C00000' else ''))
    txt=''.join(t for t,_ in segs)
    if txt.strip(): lines.append((txt.rstrip(),segs))
srt=open('/mnt/project-files/design/vj/恋花火_中文歌词.srt',encoding='utf-8').read().strip().split('\n\n')
def tsec(x):
    h,m,r=x.split(':'); a,b=r.split(','); return int(h)*3600+int(m)*60+int(a)+int(b)/1000
ons=json.load(open('/home/user/song/onsets.json')); V=[t for t in ons['vocal']]; D=ons['drums']
strong=[t for t,st in D if st>=4.0]
out=[]
for i,b in enumerate(srt):
    _,tl,txt=b.split('\n',2); a,e=[tsec(x) for x in tl.split(' --> ')]
    dl,segs=lines[i]
    assert dl.replace(' ','')==txt.replace(' ',''), (i,dl,txt)
    # per-char emphasis level
    lv=[]
    for t,k in segs:
        for ch in t: lv.append(k)
    chars=[(ch,lv[j]) for j,ch in enumerate(dl)]
    idx=[j for j,(ch,_) in enumerate(chars) if ch!=' ']
    n=len(idx); end=e-0.15
    vo=[t for t in V if a-0.12<=t<=end]
    times=[]; last=a-0.2
    for k in range(n):
        tgt=a+(end-a)*k/max(n,1)
        cand=[t for t in vo if t>last+0.05 and abs(t-tgt)<0.22]
        tt=min(cand,key=lambda t:abs(t-tgt)) if cand else max(tgt,last+0.06)
        times.append(round(tt,3)); last=tt
    # emphasis groups: consecutive chars with same level (spaces break red groups into per-char hits)
    groups=[]; cur=None
    for k,j in enumerate(idx):
        L=chars[j][1]
        if L and cur and cur['lv']==L and (L=='O' and (j==cur['j1']+1 or chars[j-1][0]==' ' and False) or (L=='O' and j==cur['j1']+1)):
            cur['j1']=j; cur['k1']=k
        elif L:
            cur={'lv':L,'j0':j,'j1':j,'k0':k,'k1':k}; groups.append(cur)
        else: cur=None
    for g in groups:
        t0=times[g['k0']]; near=[d for d in strong if abs(d-t0)<0.2]
        g['hit']=round(min(near,key=lambda d:abs(d-t0)),3) if near else round(t0,3)
        g['text']=''.join(chars[j][0] for j in range(g['j0'],g['j1']+1))
    out.append({'start':a,'end':e,'text':dl,'times':times,'groups':[{k:g[k] for k in ('lv','k0','k1','hit','text')} for g in groups]})
json.dump(out,open('/home/user/song/cues.json','w'),ensure_ascii=False)
for c in out:
    if c['groups']: print(c['start'],c['text'],[(g['lv'],g['text'],g['hit']) for g in c['groups']])
