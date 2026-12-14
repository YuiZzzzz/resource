import json, sys, numpy as np
from PIL import Image
from scipy import ndimage
S=0.5; src=sys.argv[1]; out=sys.argv[2]; TAG=sys.argv[3]; meta={}
def save(name, im, box):
    c=im.crop(box); c=c.resize((max(1,round(c.width*S)),max(1,round(c.height*S))),Image.LANCZOS)
    c.save(f'{out}/{name}.png',optimize=True)
    meta[name]=[box[0],box[1],box[2]-box[0],box[3]-box[1]]
L=lambda n: Image.open(f'{src}/{TAG}_{n}.png').convert('RGBA')
for n in ['diamond','fan','text','cloud']:
    im=L(n); save(n,im,im.getbbox())
def comps(n, prefix, dil):
    im=L(n); a=np.array(im)[:,:,3]>8
    lab,k=ndimage.label(ndimage.binary_dilation(a,iterations=dil))
    for i,sl in enumerate(ndimage.find_objects(lab)):
        y,x=sl; save(f'{prefix}{i}',im,(x.start,y.start,x.stop,y.stop))
comps('fireworks','fw',25); comps('lantern','lan',10); comps('fgdeco','deco',6); comps('stars','star',14)
json.dump(meta,open(f'{out}/meta.json','w'))
print(json.dumps(meta,indent=0))
