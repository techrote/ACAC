import json, hashlib
from pathlib import Path
p=Path(__file__).parent
edits=[]
def r(x,y,w,h,m): edits.append([x,y,w,h,m])
def elbow(x1,y1,x2,y2,m):
    for t in range(max(abs(x2-x1),abs(y2-y1))+1):
        n=max(abs(x2-x1),abs(y2-y1),1)
        r(round(x1+(x2-x1)*t/n),round(y1+(y2-y1)*t/n),3,2,m)
steel, metal, copper, brass, ceramic, glass, water=63,28,53,119,62,55,3
# A drive crown, isolated from both lift throats.
for x in (2119,2137):
    r(x,223,9,7,steel); r(x+2,224,5,4,brass); r(x+3,225,3,2,metal)
r(2110,217,37,4,steel)
r(2123,220,2,3,copper); r(2141,220,2,3,copper)
# Finned dry heat exchanger hung between the upper deck and roof.
r(2241,216,105,3,steel)
r(2250,219,87,3,copper)
for x in range(2252,2334,9):
    r(x,222,5,6,metal);r(x+1,227,3,2,brass)
r(2243,264,112,16,0)
# Heavy plinth and paired switchgear with glazed gauges, west and east of the wet header.
for x,w in ((2242,28),(2311,43)):
    r(x,269,w,11,steel);r(x+2,270,w-4,7,metal)
    for a in range(x+4,x+w-3,9): r(a,272,4,3,glass)
    r(x+1,278,w-2,2,copper)
# Raised feed header and continuous sealed downcomer.
r(2273,258,35,24,steel);r(2276,261,29,16,0)
r(2277,259,27,1,brass)
r(2276,262,29,8,water)
r(2286,274,8,30,0)
r(2283,278,3,29,copper);r(2294,278,3,29,copper)
# Hung receiver below deck, clear of the lower travel channel.
r(2258,302,64,27,steel);r(2261,305,58,21,0)
r(2286,300,8,8,0)
for x in (2263,2309):
    r(x,290,3,12,steel);r(x-3,299,9,3,metal)
r(2258,325,64,2,metal)
r(2258,327,64,2,brass)
# End services are visually distinct, not repeated central gear.
r(2367,217,38,4,steel);r(2373,221,14,4,copper);r(2379,225,3,6,brass)
r(2384,268,23,12,steel);r(2387,270,15,6,glass);r(2392,271,3,3,brass)
r(2477,221,10,7,steel);r(2481,221,3,18,copper);r(2477,235,10,3,metal)
assert all(2096<=x and x+w<=2495 and 203<=y and y+h<=329 for x,y,w,h,m in edits)
assert all(x+w<=2150 or x>=2213 for x,y,w,h,m in edits)
assert all(x+w<=2411 or x>=2474 for x,y,w,h,m in edits)
d={'schema':1,'name':'Condenser District | Exchanger Bridge','district_sha256':hashlib.sha256((p/'district.json').read_bytes()).hexdigest(),'edits':edits,'water_witness':{'crop':[2258,258,64,71],'header':[2276,261,29,16],'receiver':[2261,305,58,20]}}
(p/'exchanger.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
