import numpy as np, json
from PIL import Image, ImageFilter
A='/home/user/vj/a/'; meta=json.load(open(A+'meta.json'))
def load(n): return np.asarray(Image.open(A+n+'.png').convert('RGBA')).astype(float)/255
def hexc(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
def duo(im,dark,light,gamma=1.0):
    L=(0.299*im[...,0]+0.587*im[...,1]+0.114*im[...,2])**gamma
    rgb=hexc(dark)[None,None]*(1-L[...,None])+hexc(light)[None,None]*L[...,None]
    return np.dstack([rgb,im[...,3]])
def outline(img,px=10,col=(255,255,255)):
    a=img.split()[3].filter(ImageFilter.MaxFilter(px*2+1))
    base=Image.new('RGBA',img.size,col+(0,)); base.putalpha(a)
    sh=Image.new('RGBA',img.size,(150,110,220,0)); sh.putalpha(a.point(lambda v:int(v*.35)))
    out=Image.new('RGBA',(img.size[0]+20,img.size[1]+24),(0,0,0,0))
    out.alpha_composite(sh,(14,18)); out.alpha_composite(base,(4,4)); out.alpha_composite(img,(4,4)); return out
def save(arr,n): Image.fromarray((np.clip(arr,0,1)*255).astype('uint8'),'RGBA').save(n)
allim=load('all')
# A duotone pink
save(duo(allim,'#ff5fa2','#fff6fb',.8),'/tmp/A.png')
# C per-layer macaron
X0,Y0,WW,HH=meta['all']; S=0.5
canvas=Image.new('RGBA',(round(WW*S),round(HH*S)),(0,0,0,0))
cols={'diamond':('#ffd59e','#fffaf0'),'fan':('#b48cff','#f3ecff'),'fw0':('#7fd7ff','#eafaff'),'fw1':('#ffb3d1','#fff0f6'),'cloud':('#8fe3c8','#f0fff9'),'lan0':('#ff9bc4','#fff0f6'),'lan1':('#ff9bc4','#fff0f6'),'deco0':('#ff8fbf','#ffffff'),'deco1':('#ff8fbf','#ffffff'),'deco2':('#8fe3c8','#ffffff'),'text':('#ff5fa2','#ffe9f4')}
for k in ['diamond','fan','fw0','fw1','cloud','lan0','lan1','deco0','deco1','deco2','text']+[f'star{i}' for i in range(9)]:
    im=load(k); c=cols.get(k,('#ffd36b','#fffbe6'))
    t=Image.fromarray((np.clip(duo(im,*c,.85),0,1)*255).astype('uint8'),'RGBA')
    x,y,w,h=meta[k]; canvas.alpha_composite(t,(round((x-X0)*S),round((y-Y0)*S)))
canvas.save('/tmp/C.png')
for n in 'AC':
    im=Image.open(f'/tmp/{n}.png'); outline(im,8).save(f'/home/user/vj2/a/logo{n}.png')
# preview
bg=Image.new('RGB',(1920,1080),(255,228,241))
for i,n in enumerate('AC'):
    im=Image.open(f'/home/user/vj2/a/logo{n}.png'); im.thumbnail((900,560)); bg.paste(im,(40+i*960,240),im)
bg.save('/tmp/logos.jpg'); print(Image.open('/home/user/vj2/a/logoC.png').size)
