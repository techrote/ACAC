from pathlib import Path
import json,sys
def read(p): return json.loads(Path(p).read_text("utf-8-sig"))[0]
a,b=map(read,sys.argv[1:3])
keys=("label","input_sha256","initial_full_material_sha256","reset_full_material_sha256","reads","reset")
assert all(a[k]==b[k] for k in keys)
assert a["initial_full_material_sha256"]==a["reset_full_material_sha256"]
by={x["tick"]:x for x in a["reads"]}
assert list(by)==[0,8,16,32,48,64,96,128,208,416]
assert by[48]["sludge"]==[0,341,341,341]
assert by[64]["pan_water"][1]==0 and by[64]["pan_brine"][2]==36
assert by[96]["sludge"]==[0,51,341,341] and by[96]["pan_brine"]==[0,94,648,0]
assert by[128]["sludge"]==[0,0,341,341] and by[128]["pan_water"][1]==630
assert by[128]["pan_brine"][1]==100
assert all(x["sludge"][2:]==[341,341] and x["pan_water"][2:]==[0,0] and x["pan_brine"][3]==0 for x in by.values())
print(json.dumps({"runtime":"Workbench-047a8d743f8f","render_path":"OpenGL 3.3 Compatibility","result":{k:a[k] for k in keys}},indent=2))

