import json
c=json.load(open('/home/user/song/cues2.json'))
def find(prefix, near):
    cs=[q for q in c if q['text'].startswith(prefix)]
    return min(cs,key=lambda q:abs(q['start']-near))
def shift(q,d): q['times']=[round(t+d,3) for t in q['times']]
def hit(q,txt,d): 
    for g in q['groups']:
        if g['text'].startswith(txt): g['hit']=round(g['hit']+d,3)
def red(q,hits):
    rs=[g for g in q['groups'] if g['lv']=='R']
    for g,h in zip(rs,hits): g['hit']=h; q['times'][g['k0']]=h
q=find('但愿',26); hit(q,'永驻',-1.0)
q=find('夏夜',55.5); shift(q,55.0-q['times'][0]); red(q,[56.0,56.23,56.59,56.89])
q=find('凝望',60.9); hit(q,'沉湎',-1.25)
q=find('焦灼',89.5); shift(q,-1.0)
q=find('伸手',122.3); shift(q,-1.25); red(q,[124.13,124.44,124.67,124.84])
q=find('凝望',129.6); hit(q,'沉湎',-0.75)
q=find('「ki',154.8)
gl=[ch for ch in q['text'] if ch!=' ']
st=q['times'][1]; toks=q['text'].strip('「」').split(' '); k=1; tt=[st-0.1]
for j,tk in enumerate(toks):
    for qq,_ in enumerate(tk): tt.append(round(st+j*0.19+qq*0.03,3))
tt.append(tt[-1]+0.15); q['times']=tt; assert len(tt)==len(gl)
for g in q['groups']: g['hit']=q['times'][g['k0']]
q=find('夏夜',161.6); shift(q,-0.6); rs=[g['hit'] for g in q['groups'] if g['lv']=='R']; red(q,[round(h-1.0,3) for h in rs])
q=find('凝望',166.7); hit(q,'沉湎',-1.5)
for q in c:
    if q['start']>=177: q['final']=1
json.dump(c,open('/home/user/song/cues3.json','w'),ensure_ascii=False)
for q in c:
    if any(g['lv']=='R' for g in q['groups']) or '沉湎' in q['text'] or '永驻' in q['text']:
        print(q['text'][:12], q['times'][0], [(g['text'],g['hit']) for g in q['groups']][:5])
