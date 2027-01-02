from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent; edits=[]
def rect(x,y,w,h,m): edits.append([x,y,w,h,m])
# Reuse the existing upper east-west gallery and the lower pump approach.
# Clear the new counterflow shaft only; keep the lower sump and receivers intact.
rect(2016,174,56,205,0)
rect(2007,145,72,42,0)
rect(2007,310,164,45,0)
for x,y,w,h in [(2012,187,4,116),(2072,187,4,116)]:
 rect(x,y,w,h,62)
for x in (2012,2072):
 for y in (196,228,260,291):
  rect(x,y,4,3,76)
# Main shutter spans the whole airway, with shallow collar and copper telltales.
rect(2007,242,9,12,58)
rect(2072,242,9,12,58)
rect(2016,245,56,5,53)
# Four short maintenance fingers, well outside the primary center column.
for x,y in ((2016,214),(2064,271),(2016,294)):
 rect(x,y,8,3,66)
assert not any(x<2000 and y+h>385 for x,y,w,h,m in edits)
v=dict(schema=1,name='Exchange Counterflow Interlock',parent_sha256=hashlib.sha256((p/'drain.json').read_bytes()).hexdigest(),edits=edits,hatch=[2016,245,56,5],lower_start=[2181,340],center_x=2044,upper_exit=[1927,163])
(p/'counterflow.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf8')
