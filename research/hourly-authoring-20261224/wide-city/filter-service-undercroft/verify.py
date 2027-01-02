import json, sys, hashlib
from pathlib import Path
base=Path(sys.argv[1])
def read(n): return json.loads((base/n/"roundtrip.json").read_text(encoding="utf-8-sig"))
native, live, upper=map(read,("Native2","Render2","Upper"))
for lower in (native,live):
    assert lower["pass"] and lower["pilot"]==4 and lower["actors"]==6
    assert lower["hop_cues"]==0 and lower["lower_route"]
    west,east=lower["crossed"]
    assert [g[0] for g in west[-4:]]==[2630,2600,2560,2540]
    assert west[-1][3]>343
    assert [g[0] for g in east]==[2560,2600,2630,2660] and east[-1][3]>332
assert upper["pass"] and upper["hop_cues"]==2 and upper["max_y"]<314
assert sum(map(len,upper["crossed"]))==16
assert native["play_sha"]==live["play_sha"]==upper["play_sha"]
assert "GTX 1650 SUPER" in (base/"Render2"/"native.log").read_text(encoding="utf-8-sig")
keys=("pass","play_sha","pilot","actors","start","finish","crossed","min_x","max_y","west_turn_tick","finish_tick","hop_cues","air_min_y","pit_tick")
result={k:{f:v[f] for f in keys} for k,v in (("lower_native",native),("lower_rendered",live),("upper_native",upper))}
result["comparison"]="Earlier Filter Gantry walk-only stopped in the catch trench; this variant reaches the west service room and returns along its floor."
result["recipe_sha256"]=hashlib.sha256((base/"undercroft.json").read_bytes()).hexdigest()
result["renderer"]="GTX 1650 SUPER, OpenGL Compatibility"
(base/"verified-summary.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
