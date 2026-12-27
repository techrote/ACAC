from pathlib import Path
from struct import pack
import hashlib,json,sys
out=Path(sys.argv[1])
specs=[]
for label,host,seed in (('DeadwoodContact',7,True),('WallContact',1,True),('DeadwoodUnseeded',7,False)):
    plane=bytearray(512*512*2)
    def rect(x,y,w,h,m):
        for r in range(y,y+h):
            i=(r*512+x)*2
            plane[i:i+2*w]=pack('<H',m)*w
    for v in ((0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512),(1,470,510,1)):
        rect(*v,1)
    rect(1,430,510,40,56)
    rect(257,160,32,270,host)
    if seed: rect(256,399,1,1,194)
    file=label+'.u16'
    (out/file).write_bytes(plane)
    specs.append(dict(label=label,file=file,material=194,reference_count=int(seed),count_water=0,sha256=hashlib.sha256(plane).hexdigest()))
(out/'suite.json').write_text(json.dumps(specs,indent=2)+'\n',encoding='utf-8')
