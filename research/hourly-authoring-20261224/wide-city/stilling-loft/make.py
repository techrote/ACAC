import json, hashlib
from pathlib import Path
p=Path(__file__).parent
e=[]
def r(x,y,w,h,m): e.append([x,y,w,h,m])
steel, metal, copper, brass, ceramic, glass, water, trim, lamp=63,28,53,119,62,55,3,58,76
# Separate valve chamber, settling vault and instrument room above the preserved deck.
r(2140,103,345,100,0)
for x,y,w in [(2140,122,99),(2239,106,144),(2383,116,102)]:
    r(x,y,w,7,ceramic); r(x,y+7,w,2,trim)
r(2140,129,7,74,ceramic); r(2478,123,7,80,ceramic)
r(2234,125,5,23,ceramic); r(2378,113,5,35,ceramic)
r(2234,178,5,25,ceramic); r(2378,178,5,25,ceramic)
for x in (2233,2377):
    r(x,147,8,2,steel);r(x,176,8,2,steel)
# Two through-deck lift throats align with the existing lower lifts.
for x in (2160,2420):
    r(x,202,43,27,0)
    r(x-3,194,3,27,steel);r(x+43,194,3,27,steel)
    r(x-3,197,3,5,lamp);r(x+43,197,3,5,lamp)
r(2148,182,9,21,steel);r(2149,185,6,10,brass)
r(2210,187,18,16,steel);r(2213,189,11,8,copper)
for x in (2153,2217):
    r(x-4,134,9,4,metal); r(x-2,138,5,4,brass)
# Suspended glazed holding vessel, fixture does not imply recirculation.
r(2260,116,103,26,steel);r(2263,119,97,20,0)
r(2263,129,97,10,water)
r(2260,139,103,3,glass)
for x in (2260,2283,2308,2333,2359):
    r(x,116,4,5,brass);r(x,139,4,4,copper)
r(2270,143,87,2,lamp)
for x,w in ((2251,21),(2300,27),(2350,17)):
    r(x,188,w,15,steel);r(x+2,191,w-4,10,metal);r(x+3,188,w-6,2,brass)
r(2390,181,25,22,steel); r(2393,185,19,12,glass)
for x in (2397,2404,2411):
    r(x,188,2,5,lamp)
r(2468,158,10,45,steel);r(2471,160,5,9,copper)
for x in (2162,2202,2401,2447):
    r(x,133,12,2,steel);r(x+3,135,6,2,lamp)
assert all(2140<=x and x+w<=2485 and 103<=y and y+h<=229 for x,y,w,h,m in e)
d={'schema':1,'name':'Condenser District | Stilling Loft','exchanger_sha256':hashlib.sha256((p/'exchanger.json').read_bytes()).hexdigest(),'edits':e,'rooms':{'valve_chamber':[2147,132,87,70],'stilling_vault':[2239,114,139,88],'instrument_bay':[2383,125,95,77]},'lift_openings':[[2160,202,43,27],[2420,202,43,27]]}
(p/'loft.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
