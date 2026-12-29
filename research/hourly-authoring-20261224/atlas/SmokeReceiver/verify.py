from pathlib import Path
import json,sys
def read(p): return json.loads(Path(p).read_text("utf-8-sig"))[0]
a,b=map(read,sys.argv[1:3])
keys=("label","input_sha256","initial_full_material_sha256","reset_full_material_sha256","reads","reset")
assert all(a[k]==b[k] for k in keys)
assert a["initial_full_material_sha256"]==a["reset_full_material_sha256"]
by={x["tick"]:x for x in a["reads"]}
assert list(by)==[0,8,16,32,48,64,96,128,208,416]
assert by[96]["upper_smoke"]==[7,4,0,0] and by[416]["upper_smoke"]==[487,508,0,0]
assert by[416]["smoke"][2]==659 and by[208]["upper_fire"]==[119,114,0,0]
assert all(x["water"]==[0,360,360,360] and not any(x["upper_fire"][2:]) and not any(x["steam"]) and not any(x["receiver_smoke"]) and x["oil"][3]==680 and not any(x["upper_smoke"][2:]) for x in by.values())
print(json.dumps({"runtime":"Workbench-047a8d743f8f","render_path":"OpenGL 3.3 Compatibility","result":{k:a[k] for k in keys}},indent=2))

