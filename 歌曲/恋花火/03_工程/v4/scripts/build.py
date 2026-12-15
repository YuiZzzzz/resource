import json,base64,glob,os,sys
d=sys.argv[1]; tpl=open(sys.argv[2],encoding='utf-8').read()
meta=json.load(open(f'{d}/meta.json'))
assets={os.path.basename(p)[:-4]:'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode() for p in glob.glob(f'{d}/*.png')}
out=tpl.replace('/*ASSETS*/{}',json.dumps(assets)).replace('/*META*/{}',json.dumps(meta))
open(sys.argv[3],'w',encoding='utf-8').write(out); print(len(out))
