import sys
from psd_tools import PSDImage
p=PSDImage.open(sys.argv[1])
print(p.size, p.color_mode, p.depth)
for l in p.descendants():
    print(repr(l.name), l.kind, l.bbox, l.visible, getattr(l,'opacity',None), l.blend_mode)
