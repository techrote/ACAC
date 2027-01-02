"""First-party editable bed and clearance for the Exchange Sump Bypass."""
from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).parent
e=[]
def box(x,y,w,h,m):
    e.append([x,y,w,h,m])
steel, ceramic, trim, copper, light = 63,62,58,53,76
west, wx, ex, crest, east = 1758,1916,1997,2178,2228
def surface(x):
    if x<wx: return 362+(x-west)*37//(wx-west)
    if x<ex: return 399
    if x<crest: return 399-(x-ex)*41//(crest-ex)
    return 358+(x-crest)*12//(east-crest)
# A single load-bearing road profile: at most a one-cell rise per column.
# Clear the full approach and swept hull, not just the visual centerline.
for x in range(west,east+1):
    y=surface(x)
    box(x,y-35,1,35,0)
    box(x,y,1,9,ceramic)
    box(x,y+9,1,3,trim)
# Anchor the sunken road to the existing y=433 footing. Keep all new
# brackets under the road and out of the preceding Drifter clearance.
for x in (1798,1843,1888,1933,1978,2023,2068):
    base=surface(x)+7
    box(x,base,15,436-base,steel)
    box(x+5,base+3,5,433-base-3,ceramic)
    box(x-3,427,21,9,trim)
    box(x+2,421,11,3,copper)
    box(x+6,421,3,2,light)
assert all(1758<=x and x+w<=2229 and 323<=y and y+h<=436 for x,y,w,h,m in e)
out={"schema":1,"name":"Exchange Sump Bypass","exchange_sha256":sha256((d/"exchange.json").read_bytes()).hexdigest(),
     "edits":e,"south_workroom":[1916,364,81,72],"practice_spawn":[1753,348],
     "road":{"x":[west,wx,ex,crest,east],"y":[362,399,399,358,370],"clearance":35}}
(d/"bypass.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
