from pathlib import Path
import json,hashlib
d=Path(__file__).resolve().parent
def load(p):return json.loads((d/p).read_text(encoding='utf-8-sig'))[0]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
a,b=load('receipts.json'),load('Render/visual-run-receipts.json')
assert a['input_sha256']==b['input_sha256']==sha(d/'ThermalStock.u16')
assert a['initial_full_material_sha256']==b['initial_full_material_sha256']==a['reset_full_material_sha256']==b['reset_full_material_sha256']
assert a['reads']==b['reads'] and a['reset']==b['reset']==a['reads'][0]
assert [r['tick'] for r in a['reads']]==[0,64,128,160,208,288,416]
ticks={}
for r in a['reads']:
 vals={k:r[v] for k,v in [('stock','vein'),('oil','oil'),('fire','feed'),('smoke','waste'),('lava','growth')]}
 for j in [1,3]:assert [vals[k][j] for k in vals]==[308,440,0,0,0]
 ticks[r['tick']]=dict(vals,crop_sha256=r['crop_sha256'])
assert ticks[64]['lava'][0]>0 and ticks[128]['oil'][2]>440 and ticks[416]['oil'][0]<440 and ticks[416]['oil'][2]<440
frames={p.name:sha(p) for p in sorted((d/'Render').glob('ThermalStock-t*.png'))}
assert len(frames)==4
out=dict(title='Thermal Stock',pinned_workbench='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',headless_native_exact=True,reset_full_material_sha256=a['reset_full_material_sha256'],input_sha256=a['input_sha256'],bays=['Thermite Brick lit','Thermite Brick unlit','Wax Block lit','Wax Block unlit'],new_ids=[116,125],occupied_cells=ticks,private_frame_hashes=frames)
(d/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
