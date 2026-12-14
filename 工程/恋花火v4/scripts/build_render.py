import json,sys
src,srt,ana,out=sys.argv[1:5]
s=open(src,encoding='utf-8').read()
beats=json.load(open(ana))['beats']
CAM=len(sys.argv)>5 and sys.argv[5]=='cam'
SONG={'cues':json.load(open('/home/user/song/cues3.json')),'beats':[round(b,4) for b in beats],'srt':open(srt,encoding='utf-8').read(),'duration':200.44,
 'sections':[[0,0],[17.0,1],[50.8,2],[76.5,1],[118.9,2],[142.5,1],[157.0,2],[194.5,3]]}
SONG['trans']=[['shoji',38.9],['fan',50.6],['shoji',84.9],['fan',118.9],['blind',142.6],['fan',157.0]]
SONG['ending']=1
SONG['wm']=[9,10,11,12,13,15,16,17,18]
SONG['logo']=[[58.3,71.9,'wm'],[85.2,97.9,'wm'],[142.9,157.2,'dim']]
if CAM:
    SONG['camSecs']=[[0,'calm'],[40.4,'push'],[50.6,'burst'],[76.5,'wide'],[84.8,'calm'],[108.6,'push'],[118.9,'burst'],[134.5,'wide'],[142.6,'low'],[157.0,'burst'],[194.5,'wide']]
    SONG['trans']=[['shoji',39.9],['fan',50.6],['shoji',84.9],['fan',118.9],['blind',142.6],['fan',157.0]]
inj='<link rel="stylesheet" href="file:///home/user/fontdl/package/900.css"><link rel="stylesheet" href="file:///home/user/fontdl/cf/x/chinese-fonts-ysfxt-3.0.0/package/dist/Slidefu-Regular/result.css">\n<script>window.SONG='+json.dumps(SONG,ensure_ascii=False)+';</script>\n'
s=s.replace('<script>\nconst A',inj+'<script>\nconst A',1)
open(out,'w',encoding='utf-8').write(s)
