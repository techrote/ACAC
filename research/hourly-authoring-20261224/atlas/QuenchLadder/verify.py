"""Verify observed Workbench material-plane changes; publish no raw captures."""
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else '.')
read=lambda f:json.loads(f.read_text(encoding='utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
spec=read(p/'suite.json')
head=read(p/'receipts.json')
vis=read(p/'Render/visual-run-receipts.json')
assert len(spec)==len(head)==len(vis)==2
rows=[]
for s,h,v in zip(spec,head,vis):
 assert s['label']==h['label']==v['label']
 assert s['sha256']==h['input_sha256']==v['input_sha256']==sha(p/s['file'])
 assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
 assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
 assert [r['tick'] for r in h['reads']]==[0,12,32,72,144]
 samples=[]
 for a in h['reads']:
  m=dict(tick=a['tick'],liner=a['liner'],lower_stone=a['lower_stone'],upper_steam=a['upper_steam'],crop_sha256=a['crop_sha256'])
  for key,mid in [('water',3),('lava',8),('molten_glass',36)]:
   m[key]=[bay.get(str(mid),0) for bay in a['panels']]
  samples.append(m)
 f,b=samples[0],samples[-1]
 assert f['lava']==[576,576,576,0] and f['liner']==[350]*4 and f['water']==[408,408,0,408]
 assert b['upper_steam'][0]>0 and b['upper_steam'][1:]==[0]*3
 assert b['lower_stone'][1:]==[0]*3
 if s['material']==120:
  assert b['liner']==[0,0,0,350] and b['molten_glass'][1:]==[350,350,0]
 else:
  assert b['liner']==[350]*4 and b['molten_glass']==[0]*4 and b['lower_stone']==[77,0,0,0]
 frames=[dict(name=f.name,sha256=sha(f)) for f in sorted((p/'Render').glob(s['label']+'-t*.png'))]
 assert len(frames)==4
 rows.append(dict(board=s['label'],material=s['material'],input_sha256=s['sha256'],reset_material_sha256=h['reset_full_material_sha256'],native_matches_render=True,samples=samples,private_frame_hashes=frames))
(p/'verification.json').write_text(json.dumps(dict(title='Quench Ladder',renderer='Godot 4.7 Compatibility on GTX 1650 SUPER',pinned_workbench='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',bays=['open wet hot','sealed wet hot','open dry hot','open wet cold'],boards=rows),indent=2)+'\n',encoding='utf-8')
for row in rows: print(row['board'],row['samples'][-1])
