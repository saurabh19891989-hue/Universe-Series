import sys,time; sys.path.insert(0,'/home/user/Universe-Series/production/tools/look')
import cinema as C, numpy as np
from PIL import Image
class A: moon='nasa/art001e002581.jpg'; surface='nasa/art001e002160.jpg'; mira=sys.argv[1]
S=C.Shots(A)
for name,t,d in [('A',4.2,6),('B',1.4,7),('C',3.6,5),('D',2.0,3.5)]:
    if len(sys.argv)>2 and name not in sys.argv[2]: continue
    img=S.__getattribute__(name)(t,d); out=C.grade(img,0,name!='D')
    Image.fromarray((out*255).astype(np.uint8)).resize((1280,720)).save(f'cin/test_{name}.jpg',quality=85)
