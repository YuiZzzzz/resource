import json,sys
X='/home/user/fontdl/cf/x/'
fonts=[X+'chinese-fonts-dymh-3.0.0/package/dist/DouyinSansBold/result.css',X+'chinese-fonts-mkzyt-3.0.0/package/dist/猫啃珠圆体/result.css']
s=open('/home/user/vj2/template.html').read()
s=s.replace('<!--FONTS-->',''.join(f'<link rel="stylesheet" href="file://{f}">' for f in fonts))
import base64,glob,os
img={os.path.basename(f)[:-4]:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in glob.glob('/home/user/vj2/a/*.png') if 'logoA' not in f}
s=s.replace('<!--SONG-->','<script>window.SONG='+open('/home/user/vj2/song.json').read()+';window.IMGSRC='+json.dumps(img)+';</script>')
open('/home/user/vj2/render.html','w').write(s)
