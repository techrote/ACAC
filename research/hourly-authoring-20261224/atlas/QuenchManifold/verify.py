"""Compare the native and graphical material readbacks for Quench Manifold."""
import hashlib,json,sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
read=lambda p:json.loads(p.read_text('utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
spec=read(root/'suite.json')
head=read(root/'receipts.json')
visual=read(root/'Render/visual-run-receipts.json')
assert len(spec)==len(head)==len(visual)==2
boards=[]
for s,h,v in zip(spec,head,visual):
 assert s['label']==h['label']==v['label']
 assert s['sha256']==h['input_sha256']==v['input_sha256']==sha(root/s['file'])
 assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
 assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
 assert [r['tick'] for r in h['reads']]==[0,12,32,72,144]
 rows=[]
 for r in h['reads']:
  row={k:r[k] for k in ('tick','liner','lower_stone','upper_steam','upper_water','crop_sha256')}
  row['lava']=[p.get('8',0) for p in r['panels']]
  row['molten_glass']=[p.get('36',0) for p in r['panels']]
  row['glass']=[p.get('35',0) for p in r['panels']]
  rows.append(row)
 assert rows[0]['liner']==[392]*4 and rows[0]['lava']==[420,420,420,0]
 assert all(r['upper_steam'][1:]==[0,0,0] and r['lower_stone'][2:]==[0,0] for r in rows)
 assert all(r['upper_water']==[0]*4 and r['liner'][3]==392 for r in rows)
 assert rows[-1]['upper_steam'][0]>0 and rows[-1]['lower_stone'][0]>0 and rows[-1]['lower_stone'][1]>0
 assert rows[-1]['liner'][2]<392
 frames=[dict(name=f.name,sha256=sha(f)) for f in sorted((root/'Render').glob(h['label']+'-t*.png'))]
 assert len(frames)==4
 boards.append(dict(label=s['label'],liner=s['material'],plane_sha256=s['sha256'],reset_material_sha256=h['reset_full_material_sha256'],native_matches_render=True,rows=rows,private_frame_hashes=frames))
assert boards[0]['rows'][-1]['molten_glass']==[0]*4
assert boards[1]['rows'][-1]['molten_glass'][2]>0
out=dict(title='Quench Manifold',bays=['open water over lava','sealed water over lava','open lava only','open water only'],render='Godot 4.7 Compatibility, GTX 1650 SUPER',boards=boards)
(root/'verification.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
for d in boards: print(d['label'],d['rows'][-1])
