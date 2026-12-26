
"""Author the Foundry inspection loop against the exact Wide City Play plane."""
from pathlib import Path
import hashlib,json,struct,sys
src,upstream,dest=map(Path,sys.argv[1:])
original=src.read_bytes()
sha=lambda b: hashlib.sha256(b).hexdigest()
assert sha(original)=='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
parent=json.loads(upstream.read_text(encoding='utf-8'))
assert parent['variant_sha256']=='a87ae94c0b4daa41757f4e091acc3c9aa69020215cd57a17ca4655fc588985b3'
extent=(8192,512)
b=bytearray(original)
def apply(rects):
    for x,y,w,h,m in rects:
        assert w>0 and h>0 and 0<=x<=8192-w and 0<=y<=512-h
        for yy in range(y,y+h):
            i=(yy*8192+x)*2
            b[i:i+w*2]=struct.pack('<H',m)*w
apply(parent['rects']); before=bytes(b); assert sha(before)==parent['variant_sha256']
r=[]
for x in range(6030,6651):
    # Two gentle service grades meet a lower machine gallery. Preserve the old
    # upper catwalk through the central span, not across either mouth.
    y=323+min(30,max(0,(x-6030)*30//300),max(0,(6650-x)*30//260))
    roof=321 if 6284<=x<6382 else 322
    if y>roof:r.append([x,roof,1,y-roof,0])
    r.append([x,y,1,386-y,62])
# Rebuild the overhead catwalk across the machinery, with the legs deliberately
# kept above the walking clearance. The wider top landings can serve future flight.
r.extend([[6284,312,98,5,62],[6288,317,90,3,58],
          [6289,320,11,5,50],[6356,320,11,5,50],
          [6300,320,56,4,52],[6304,324,46,3,69],
          [6306,320,8,6,58],[6332,320,8,6,58],
          [6316,321,18,4,83],
          [6218,375,20,7,58],[6260,375,20,7,58],[6302,375,23,7,58],
          [6346,375,20,7,58],[6386,375,20,7,58],
          [6638,328,12,10,58],[6650,323,24,5,62]])
apply(r)
assert before[:6030*2]==b[:6030*2]
changed=0
for y in range(512):
    first=(y*8192+6030)*2; end=(y*8192+6674)*2
    lo=y*8192*2;hi=(y+1)*8192*2
    assert b[lo:first]==before[lo:first] and b[end:hi]==before[end:hi]
    changed+=sum(a!=c for a,c in zip(memoryview(before)[first:end].cast('H'),memoryview(b)[first:end].cast('H')))
p=dict(schema=1,extent=extent,baseline_sha256=sha(original),prior_sha256=sha(before),variant_sha256=sha(b),
       edited_cells_since_intake=changed,rects=parent['rects']+r,addition=r,
       staging={'acrobat_spawn':[6018,313],'drifter_bay':parent['staging']['drifter_bay']})
dest.write_text(json.dumps(p,indent=2)+'\n',encoding='utf-8',newline='\n')
print('FOUNDRY LOOP',changed,p['variant_sha256'])
