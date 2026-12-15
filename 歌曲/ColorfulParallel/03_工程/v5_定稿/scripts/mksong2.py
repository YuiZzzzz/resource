import json
T=json.load(open('times_asr.json')); lines=[l.strip() for l in open('lyrics.txt').read().splitlines() if l.strip()]
RJ=[l.strip() for l in open('romaji.txt').read().splitlines() if l.strip()]; EN=[l.strip() for l in open('english.txt').read().splitlines() if l.strip()]
assert len(RJ)==len(lines)==len(EN)
byl={}
for li,k,u,t in T: byl.setdefault(li,[]).append([u,t])
PAT=[-3.42,-2.97,-2.58,-1.74,-1.34,-0.665]
# fix chorus 2 line 22 first phrase
l22=byl[22]; st=125.90-6.68
for k in range(6): l22[k][1]=round(st+k*0.23,3)
for li in (10,12,21,23,33,35):
    nx=byl[li+1][0][1]
    for k in range(6): byl[li][k][1]=round(nx+PAT[k],3)
MODES=['pop','pop','window','scatter','tilt','ring','pop','scatter','window','build','chant','pop','chant','tilt',
       'window','window','scatter','scatter','window','tilt','zoom','chant','pop','chant','tilt',
       'night','night','night','night','window','scatter','window','build','chant','pop','chant','tilt']
CH_RJ={10:['ra','pa','ri','ru','ra','wow'],12:['ru','pa','ra','re','ru','wow']}
out=[]
for li,l in enumerate(lines):
    us=[u for u,t in byl[li]]; ts=[t for u,t in byl[li]]
    if out: ts[0]=max(ts[0],out[-1]['times'][-1]+0.1)
    for k in range(1,len(ts)): ts[k]=max(ts[k],ts[k-1]+0.07)
    d={'text':l,'units':us,'times':[round(x,3) for x in ts],'mode':MODES[li],'rj':RJ[li],'en':EN[li]}
    if MODES[li]=='chant': d['syl']=CH_RJ[10] if l.startswith('啦') else CH_RJ[12]
    out.append(d)
for i,l in enumerate(out):
    nx=out[i+1]['times'][0] if i+1<len(out) else l['times'][-1]+2.5
    l['end']=round(min(nx-0.15,l['times'][-1]+1.6),3)
    if l['mode']=='chant': l['end']=round(l['times'][-1]+1.4,3)
    l['start']=round(l['times'][0]-0.25,3)
SEC=[[0,'title'],[20.0,'dots'],[46.4,'candy'],[61.1,'rainbow'],[77,'title'],[87.5,'dots'],[101.2,'candy'],[115.5,'rainbow'],[131.0,'title'],[136.8,'night'],[169.4,'candy'],[185.0,'rainbow'],[200.5,'title']]
ana=json.load(open('ana.json'))
json.dump({'beats':ana['beats'],'tempo':ana['tempo'],'lines':out,'sections':SEC,'dur':218.6,'title':'帕啦嘞噜','titlePy':'PA RA RE RU'},open('/home/user/vj2/song.json','w'),ensure_ascii=False)
for i,l in enumerate(out): print(i,l['start'],l['end'],l['mode'],l['text'])
