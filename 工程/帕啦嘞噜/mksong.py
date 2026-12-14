import json
from pypinyin import pinyin, Style
A=json.load(open('align.json')); ana=json.load(open('ana.json'))
MODES=['pop','pop','window','scatter','tilt','window','pop','scatter','ring','build','chant','pop','chant','tilt',
       'window','window','scatter','scatter','ring','tilt','zoom','chant','pop','chant','tilt',
       'night','night','night','night','window','scatter','window','build','chant','pop','chant','tilt']
lines=[]
for i,a in enumerate(A):
    ts=a['times']
    if i>0: ts[0]=max(ts[0],lines[-1]['times'][-1]+0.12)
    for k in range(1,len(ts)): ts[k]=max(ts[k],ts[k-1]+0.08)
    py=[]
    for u in a['units']:
        py.append('wow' if u=='wow' else pinyin(u,style=Style.NORMAL)[0][0])
    lines.append({'text':a['text'],'units':a['units'],'times':[round(x,3) for x in ts],'py':py,'mode':MODES[i]})
for i,l in enumerate(lines):
    nx=lines[i+1]['times'][0] if i+1<len(lines) else l['times'][-1]+2
    l['end']=round(min(nx-0.15,l['times'][-1]+1.6),3)
    l['start']=round(l['times'][0]-0.2,3)
SEC=[[0,'title'],[20.2,'dots'],[43.9,'candy'],[61.0,'rainbow'],[75.5,'title'],[87.4,'dots'],[100.4,'candy'],[115.5,'rainbow'],[131.0,'title'],[136.6,'night'],[152,'night'],[168.9,'candy'],[181.9,'rainbow'],[198.6,'title']]
json.dump({'beats':ana['beats'],'tempo':ana['tempo'],'lines':lines,'sections':SEC,'dur':218.6,'title':'帕啦嘞噜','titlePy':'PA RA RE RU'},open('/home/user/vj2/song.json','w'),ensure_ascii=False)
print(len(lines))
