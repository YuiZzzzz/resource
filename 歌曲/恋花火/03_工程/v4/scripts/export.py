import sys, os
from psd_tools import PSDImage
p=PSDImage.open(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
p.composite().save(f'{out}/full.png')
tops=list(p)
for gi,g in enumerate(tops):
    if g.kind!='group': 
        g.composite().save(f'{out}/bg_{gi}.png'); print('bg',g.bbox); continue
    tag='red' if '红' in g.name else 'pink'
    # whole group composite on transparent
    g.composite(viewport=p.viewbox).save(f'{out}/{tag}_all.png')
    for i,c in enumerate(g):
        name={'烟花':'fireworks','背景菱形':'diamond','扇子':'fan','背景-祥云':'cloud','文字':'text','前景-花/祥云':'fgdeco','前景-花/祥云 拷贝':'fgdeco','灯笼':'lantern','星星':'stars'}.get(c.name,f'l{i}')
        im=c.composite(viewport=p.viewbox)
        if im: im.save(f'{out}/{tag}_{name}.png'); print(tag,name,c.bbox)
