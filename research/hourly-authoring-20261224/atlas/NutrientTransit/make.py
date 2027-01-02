"""Matched fictional CyberSand nutrient-transport pockets."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
cases=[]
for name,feed,gap,tip in [('FedIntact',1,0,1),('FedGap',1,1,1),('NoFeed',0,0,1),('NoTip',1,0,0)]:
    a=array('H',[0])*(512*512)
    def put(x,y,mid): a[y*512+x]=mid
    for y in range(64,76):
        for x in range(64,210): put(x,y,1)
    for y in range(30,63):
        if not (gap and y==45): put(160,y,166)
    for x,y in [(158,30),(159,31)]: put(x,y,35)
    if feed: put(159,30,139)
    if tip: put(64,63,164)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    fn=name+'.u16'
    (out/fn).write_bytes(raw)
    cases.append(dict(label=name,material=164,reference_count=tip,count_water=0,file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
