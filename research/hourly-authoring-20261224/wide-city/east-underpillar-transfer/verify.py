"""Validate exact authored cells and matched actual native traversal receipts."""
import argparse,json,struct,math
from hashlib import sha256
from pathlib import Path

PARENT="d6b3d9520e14e405fa89cced7ddad8cbd9bb0da4bf30a10ed28bc338223cdf7e"
TARGET="9051d17af521ba1d948e1ea77572b71a6ace6730fb621b8b2a73389c5bac3162"
RUNTIME={
 "Godot_v4.7-stable_win64_console.exe":"d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c",
 "godot/scripts/main.gd":"8802e4635c2530393a8eadd7f23c90c2388b75fcc85c9f41dbf83d8dc80064d9",
 "godot/scripts/workbench_setup.gd":"9c4db9e9bea6be45fed85938afa09320cff7542f25c499538f09c64b097414fb",
 "godot/scripts/player_acrobat_controller.gd":"9cf4d6a65a9c8d7ee1c94179c53aaaf4e118662b52e4ad9469c78deef3fb04a7",
 "godot/scripts/depth/workbench_layer_document.gd":"20ed6a68ac993b4bb2e81b3ea2b85e783a545680d7cc046c1af1b9ed35c1a4bb",
 "godot/scripts/depth/workbench_strata_controller.gd":"f634733b83fba2bcbf39c709d5a0cf126558627b4173013dc0c03a26c111a320",
 "godot/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll":"2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447"}
def load(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def hashfile(p):return sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser()
 p.add_argument("fixture",type=Path);p.add_argument("runtime",type=Path)
 p.add_argument("--receipt",type=Path,required=True)
 p.add_argument("--visual",type=Path)
 args=p.parse_args();f=args.fixture
 recipe=load(f/"transition-recipe.json");frame=load(f/"frame-recipe.json")
 stock=(f/"stock.play").read_bytes();candidate=(f/"candidate.play").read_bytes()
 assert sha256(stock).hexdigest()==PARENT==recipe["parent_sha256"]
 assert sha256(candidate).hexdigest()==TARGET==recipe["target_sha256"]
 assert len(stock)==len(candidate)==8192*512*3
 old,new=(load(f/(label+"-setup.json")) for label in ("stock","candidate"))
 assert old["starting_setup"]==new["starting_setup"]
 assert len(old["starting_setup"]["actors"])==6 and len(old["starting_setup"]["edits"])==870
 assert old["sha256"]==PARENT and new["sha256"]==TARGET
 expected=set()
 for x,y,w,h,m in recipe["rects"]:
  assert m==62
  for yy in range(y,y+h):
   for xx in range(x,x+w):
    i=(yy*8192+xx)*3;assert i not in expected;expected.add(i)
    assert stock[i:i+3]==b"\0"*3 and candidate[i:i+3]==struct.pack("<HB",m,0)
 assert len(expected)==300
 changed={i for i in range(0,len(stock),3) if stock[i:i+3]!=candidate[i:i+3]}
 assert changed==expected
 assert len(frame["scripted_rectangles"])+len(frame["effects_rectangles"])==105
 assert hashfile(f/"frame-recipe.json")==recipe["rear_recipe_sha256"]
 runtime={name:hashfile(args.runtime/name) for name in RUNTIME};assert runtime==RUNTIME
 receipts={}
 for arm,route in (("candidate","upper"),("candidate","lower"),("stock","lower"),("stock","upper")):
  folder=f/(arm+"-"+route);r=load(folder/"gallery.json")
  log=(folder/"native.log").read_text(encoding="utf-8",errors="replace")
  assert "Rapier2D v0.35.2" in log and "WIDE_TRANSITION_RESULT" in log
  assert "WIDE_TRANSITION_FAIL" not in log and "SCRIPT ERROR" not in log
  assert r["arm"]==arm and r["route"]==route
  assert r["play_sha"]==(TARGET if arm=="candidate" else PARENT)
  assert r["start"]==[6130.0,305.0] and r["accepted"]>0
  assert r["saved_actor_count"]==6 and r["saved_edit_count"]==870 and r["rear_rectangles"]==105
  assert r["passed"]==(route=="lower" or arm=="candidate")
  assert all(b[0]>a[0] and math.hypot(b[2]-a[2],b[3]-a[3])<90 for a,b in zip(r["trace"],r["trace"][1:]))
  if route=="lower": assert r["end"][0]>6600 and r["end"][1]>307 and r["phase"]==1
  receipts[arm+"_"+route]=r
 c=receipts["candidate_upper"];s=receipts["stock_upper"]
 assert c["phase"]==5 and len(c["marks"])==5
 assert c["marks"][1][2]>6450 and 285<c["marks"][1][3]<299
 assert c["marks"][2][2]>6502 and 285<c["marks"][2][3]<299
 assert c["marks"][3][2]>6540 and 307<c["marks"][3][3]<335
 assert c["end"][0]<6435 and 307<c["end"][1]<335
 assert s["phase"]==1 and not s["passed"]
 assert c["marks"][0][0]==s["marks"][0][0]=="preceding lower lane under west deck"
 for mark in (c["marks"][0],s["marks"][0]): assert 6393<mark[2]<6410 and 307<mark[3]<335
 lower_equal=receipts["candidate_lower"]["trace"]==receipts["stock_lower"]["trace"]
 explorations=[]
 for d in (f.parent/"candidate-upper",f.parent/"candidate-upper-v2",f.parent/"candidate-upper-v3"):
  if (d/"gallery.json").is_file():
   r=load(d/"gallery.json")
   explorations.append({k:r[k] for k in ("start","end","phase","ticks","marks","passed","play_sha")})
 result={"runtime":runtime,"recipe":recipe,"checks":{"added_empty_cell_count":300,"actors_preserved":6,"source_edit_stamps_preserved":870,"rear_rectangles_preserved":105,"same_lower_trace":lower_equal,"upper_stock_negative":True,"upper_candidate_return":True},"native_matched":receipts,"exploratory_failures":explorations}
 if args.visual:
  log=(args.visual/"native.log").read_text(encoding="utf-8",errors="replace")
  assert "NVIDIA GeForce GTX 1650 SUPER" in log and "OpenGL API 3.3.0 NVIDIA" in log
  assert "WIDE_TRANSITION_STATIC_CAPTURE" in log and TARGET in log
  image=(args.visual/"transition.png").read_bytes()
  assert image[:8]==b"\x89PNG\r\n\x1a\n" and struct.unpack(">II",image[16:24])==(1440,900)
  result["visual"]={"source_play_sha":TARGET,"renderer":"NVIDIA GeForce GTX 1650 SUPER OpenGL 3.3 Compatibility","sha256":sha256(image).hexdigest(),"size":[1440,900],"scope":"static normal native viewport; no graphical movement claim"}
 args.receipt.write_text(json.dumps(result,indent=2)+"\n")
 print("PASS four matched ordinary-native cases, 300 guarded additions; lower traces identical:",lower_equal)
if __name__=="__main__":main()

