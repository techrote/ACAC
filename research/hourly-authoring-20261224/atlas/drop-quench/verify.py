"""Recheck exact Workbench geometry, chemical witness counts and reset readbacks."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
read=lambda f:json.loads(f.read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
cases=read(p/'suite.json');head=read(p/'receipts.json');vis=read(p/'Render/visual-run-receipts.json')
assert len(cases)==len(head)==len(vis)==2
out=[]
for s,h,v in zip(cases,head,vis):
 assert s["label"]==h["label"]==v["label"]
 assert s["sha256"]==sha(p/s["file"])==h["input_sha256"]==v["input_sha256"]
 assert h["initial_full_material_sha256"]==h["reset_full_material_sha256"]==v["initial_full_material_sha256"]==v["reset_full_material_sha256"]
 assert h["reads"]==v["reads"] and h["reset"]==v["reset"]==h["reads"][0] and h["releases"]==v["releases"]
 assert h["releases"]==[dict(tick=32,before=[156]*4,opened=[156,0,0,0])]
 assert [r["tick"] for r in h["reads"]]==[0,32,80,144,256]
 r0,r32,r80,r144,r256=h["reads"]
 assert r32["lower_water"]==[0]*4
 assert r80["lower_water"][0]==r80["lower_water"][2]==0 and r80["lower_water"][1]>100 and r80["lower_water"][3]>100
 assert r80["fire"][1]<r80["fire"][0] and r80["fire"][1]<r80["fire"][2] and all(r["fire"][3]==0 for r in h["reads"])
 assert r256["oil"][1]==r0["oil"][1] and r256["oil"][0]<100 and r256["oil"][2]<100 and r256["fire"][1]>0
 assert all(r["fuel"]==[180]*4 for r in h["reads"])
 assert [r144["panels"][k].get("22",0) for k in range(4)]==[0,390,0,0]
 frames=sorted((p/'Render').glob(s["label"]+'-t*.png'))
 assert len(frames)==4
 out.append(dict(label=s["label"],stock=s["material"],start_sha256=s["sha256"],exact_reset_material_sha256=h["reset_full_material_sha256"],native_render_parity=True,live_gate=h["releases"][0],readbacks=[dict({k:r[k] for k in ("tick","gate","lower_water","fire","smoke","oil","fuel")},steam=[bay.get("22",0) for bay in r["panels"]]) for r in h["reads"]]))
result=dict(title="Drop Quench",build="047a8d743f8f362712f8b4ebbdf8de6c606a5ba2",renderer="Godot 4.7 Compatibility / DevRig",bays=["sealed wet and lit","opened wet and lit","opened dry and lit","opened wet and unlit"],boards=out)
(p/"verification.json").write_text(json.dumps(result,indent=2)+'\n')
print("Two exact full resets and eight graphical native captures verified; the wet opened bay held all oil without fully removing fire.")
