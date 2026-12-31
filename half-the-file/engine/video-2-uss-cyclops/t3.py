exec(open('/tmp/c2/thumb2.py').read().split("if __name__")[0])
from hook2 import *
from kit2 import page
D='/mnt/project-files/mystery/video-2-uss-cyclops/thumbnails/'
o=Image.new('RGB',(1960,540))
for i,(n,t) in enumerate((('bending-shell-last','\u201cSHE\u2019LL LAST.\u201d'),('bending-he-was-warned','HE WAS WARNED'))):
    m=grainy(a1(330,-95,t),7).resize((1280,720),Image.LANCZOS);m.save(D+n+'.jpg',quality=93);o.paste(m.resize((960,540)),(i*980,0))
o.save('mat.png')
