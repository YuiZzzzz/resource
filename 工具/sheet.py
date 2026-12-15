import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]),key=lambda f:float(f.rsplit('_',1)[1][:-4])); out=sys.argv[2]
s=Image.new('RGB',(1280,360*((len(fs)+1)//2)))
for i,f in enumerate(fs): s.paste(Image.open(f).resize((640,360)),((i%2)*640,(i//2)*360))
s.save(out)
