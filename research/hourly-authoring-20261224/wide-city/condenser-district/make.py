import pathlib,json,hashlib
from functools import partial
p=pathlib.Path(__file__).parent
edits=[]
def rect(*args): edits.append(list(args))
# Independent upper architecture: west drive hall, middle bridge and east service bay.
rect(2096,203,399,84,0)
for x,w in [(2096,135),(2231,132),(2363,132)]:
    rect(x,203,w,6,62);rect(x,209,w,3,58)
    rect(x,280,w,7,62);rect(x,287,w,3,58)
for x in [2096,2489]: rect(x,209,6,71,62)
for x in [2223,2358]:
    rect(x,212,8,14,62);rect(x,269,8,11,62)
for x in range(2110,2480,26):
    rect(x,214,7,2,76)
for x,w,h in [(2109,20,12),(2238,21,9),(2285,25,13),(2331,17,8),(2390,29,9),(2459,18,12)]:
    rect(x,280-h,w,h,28)
    rect(x+3,280-h,w-6,2,68)
for x,w in [(2111,113),(2254,75),(2382,93)]:
    rect(x,218,w,3,68)
    rect(x,221,3,7,68);rect(x+w-3,221,3,7,68)
for x in [2139,2213,2402,2472]:
    rect(x,287,5,28,58)
# End lifts physically join the older ground-level pump and condenser halls.
rect(2150,263,63,91,0)
rect(2411,263,63,89,0)
rect(2147,290,3,29,62);rect(2213,290,3,29,62)
rect(2408,290,3,28,62);rect(2474,290,3,28,62)
for x in [2147,2213,2408,2474]:
    rect(x,292,3,4,76)
# The deck, ramp, sump walls and water below remain untouched.
receipt={'schema':1,'name':'Condenser District','pump_sha256':hashlib.sha256((p/'pump.json').read_bytes()).hexdigest(),'edits':edits}
(p/'district.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf8')
