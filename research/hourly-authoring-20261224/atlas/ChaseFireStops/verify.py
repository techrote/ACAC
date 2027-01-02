"""Verify the authored stop and the live Workbench breach without publishing captures."""
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else '.')
read=lambda f:json.loads(f.read_text(encoding='utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
spec=read(p/'suite.json');head=read(p/'receipts.json');vis=read(p/'Render/visual-run-receipts.json')
assert len(spec)==len(head)==len(vis)==2
boards=[]
for s,h,v in zip(spec,head,vis):
 assert s['label']==h['label']==v['label']
 assert s['sha256']==h['input_sha256']==v['input_sha256']==sha(p/s['file'])
 assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
 assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0] and h['releases']==v['releases']
 assert [r['tick'] for r in h['reads']]==[0,32,80,144,256]
 samples=[{k:r[k] for k in ('tick','stopper','upper_fire','upper_smoke','upper_oil','upper_stock','crop_sha256')} for r in h['reads']]
 assert samples[0]['stopper']==[0,63,63,0] and samples[0]['upper_oil']==[156]*4
 assert samples[-2]['upper_fire']==[58,0,0,0] and samples[-2]['upper_smoke']==[133,0,0,0]
 assert all(r['upper_fire'][3]==r['upper_smoke'][3]==0 for r in samples)
 if s['cut']:
  assert h['releases']==[dict(tick=144,before=[0,63,63,0],opened=[0,63,0,0],upper_fire_at_cut=[58,0,0,0])]
  assert samples[-1]['stopper']==[0,63,0,0] and samples[-1]['upper_fire']==[49,0,51,0] and samples[-1]['upper_smoke']==[625,0,388,0]
 else:
  assert not h['releases'] and samples[-1]['stopper']==[0,63,63,0] and samples[-1]['upper_fire']==[49,0,0,0] and samples[-1]['upper_smoke']==[625,0,0,0]
 frames=[dict(name=f.name,sha256=sha(f)) for f in sorted((p/'Render').glob(s['label']+'-t*.png'))]
 assert len(frames)==4
 boards.append(dict(name=s['label'],inserts=s['stops'],input_sha256=s['sha256'],reset_material_sha256=h['reset_full_material_sha256'],native_matches_render=True,samples=samples,live_opening=h['releases'],private_frame_hashes=frames))
out=dict(title='Chase Fire Stops',renderer='Godot 4.7 Compatibility on GTX 1650 SUPER',pinned_workbench='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',bays=['open lit control','insert A, lit','insert B, lit','open unlit control'],boards=boards)
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('Confirmed 8 rendered frames, two full reset matches, and a live fire-stop breach.')
