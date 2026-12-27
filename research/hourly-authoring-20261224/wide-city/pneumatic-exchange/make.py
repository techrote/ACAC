"""Build reversible first-party terrain for the Pneumatic Exchange."""
import hashlib,json
from pathlib import Path
p=Path(__file__).parent
e=[]
def r(x,y,w,h,m):e.append([x,y,w,h,m])
steel,metal,copper,brass,ceramic,glass,trim,lamp=63,28,53,119,62,55,58,76
# Four connected volumes with a tall West headframe, no change to the old fixtures.
r(1740,102,348,273,0)
for x,y,w,h in [(1740,103,96,9),(1836,124,173,8),(2009,112,79,8)]:
 r(x,y,w,h,ceramic);r(x,y+h,w,2,trim)
r(2088,112,52,8,ceramic);r(2088,120,52,2,trim)
r(1740,111,7,264,ceramic);r(1740,365,348,10,ceramic);r(1747,362,341,3,trim)
# Carve only these mouths into existing West Loft and Pump Gallery geometry.
r(2088,142,59,39,0);r(2088,315,24,43,0);r(2112,326,59,27,0)
r(2088,121,52,21,ceramic);r(2088,181,52,11,steel)
r(2088,310,12,5,metal);r(2088,358,12,4,ceramic)
# Three upper machine bays divided by actual lintels and thresholds.
for x in (1827,2004):
 r(x,132,9,16,ceramic);r(x,148,9,3,steel)
 r(x,181,9,22,ceramic);r(x,178,9,3,steel)
for x,w,y in [(1809,88,201),(1897,67,198),(1964,43,203),(2007,81,197),(2088,52,192)]:
 r(x,y,w,8,ceramic);r(x,y+8,w,3,trim)
# Support stack between the upper track and the lower corridor, away from its air.
for x,w in [(1827,9),(1896,7),(1961,7),(2004,9),(2067,9)]:
 r(x,211,w,105,ceramic)
 r(x-3,225,w+6,4,steel);r(x-3,299,w+6,4,steel)
# Crane head, glass valve bank and copper manifolds.
r(1755,116,63,5,steel);r(1757,122,8,52,metal);r(1814,120,6,27,steel)
for x in (1767,1781,1795,1809):
 r(x,119,8,4,brass);r(x+3,123,3,13,copper)
for x in range(1851,1985,26):
 r(x,136,19,8,metal);r(x+2,137,15,6,glass);r(x+3,144,3,2,lamp)
for x in (1853,1902,1954):
 r(x,185,18,13,steel);r(x+2,185,14,4,brass);r(x+6,189,5,4,copper)
for x in (2027,2061):
 r(x,134,18,5,copper);r(x+2,139,13,5,steel);r(x+4,140,8,2,lamp)
r(2109,126,13,12,steel);r(2112,129,7,6,glass)
# Keep West Headframe open for a vertical descent. Hang staggered maintenance cages.
for x,y,w in [(1747,181,14),(1800,218,23),(1747,249,17),(1805,277,21),(1747,306,14)]:
 r(x,y,w,6,steel);r(x,y+6,w,2,copper)
 r(x+1,y-3,min(w-2,8),3,lamp)
# Bright lower crawl under two heavy piers. The actual floor ties into the old hall.
for x in (1818,1935,2046):
 r(x,317,30,8,steel);r(x+4,324,19,3,copper)
 r(x+4,326,7,2,lamp)
for x,w in ((1767,44),(1850,64),(1979,35),(2059,23)):
 r(x,357,w,5,ceramic);r(x+2,359,w-4,2,brass)
for x,y in ((1770,358),(1851,358),(1918,362),(2022,362),(2073,358)):
 r(x,y,7,3,glass)
assert all(1740<=x and x+w<=2171 and 102<=y and y+h<=375 for x,y,w,h,m in e)
d={'schema':1,'name':'Pneumatic Exchange','loft_sha256':hashlib.sha256((p/'loft.json').read_bytes()).hexdigest(),'edits':e,
   'openings':{'stlling_loft':[2088,142,59,39],'pump_hall':[2088,315,24,43]},
   'visual_studies':['Terra service-loops-1226-terra-0442','Terra service-loops-1226-terra-0890','Terra service-loops-1226-terra-1867']}
d['openings']['stilling_loft']=d['openings'].pop('stlling_loft')
(p/'exchange.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf8')
