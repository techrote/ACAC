from pathlib import Path
import json,hashlib
d=Path(__file__).resolve().parent
terrain=[]
def rect(x,y,w,h,m):terrain.append([x,y,w,h,m])
# Storage under the low road. Recess and inlet first; steel liner after.
rect(1915,419,85,69,0)
rect(1915,419,85,3,63)
rect(1915,422,4,62,63)
rect(1996,422,4,62,63)
rect(1915,484,85,4,63)
rect(1949,399,8,23,0)
rect(1945,404,4,22,63)
rect(1957,404,4,22,63)
# Bright copper-capped drain slots. The cap is real solid Play geometry.
rect(1949,399,8,3,53)
rect(1939,401,8,3,58)
rect(1959,401,8,3,58)
# Static finite charge. Neither a source nor a scripted level change.
rect(1919,386,75,13,3)
for x in [1922,1940,1958,1976]:
 rect(x,482,8,2,76)
assert all(1915<=x and x+w<=2000 and 386<=y and y+h<=488 for x,y,w,h,m in terrain)
recipe=dict(schema=1,name='Exchange Sump Drain',parent_sha256=hashlib.sha256((d/'bypass.json').read_bytes()).hexdigest(),edits=terrain,cap=[1949,399,8,3],upper=[1900,370,115,29],receiver=[1919,422,77,62])
(d/'drain.json').write_text(json.dumps(recipe,indent=2)+'\n',encoding='utf8')
