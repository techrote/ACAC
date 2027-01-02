from pathlib import Path
import json,hashlib,sys
root=Path(sys.argv[1]);out=root/'evidence.json'
read=lambda n:json.loads((root/n).read_text('utf-8-sig'))
a=read('FirstLoop/ballast-result.json')
b=read('FirstLoopRendered/ballast-result.json')
assert a['passed'] and b['passed'] and not a['rendered'] and b['rendered']
assert a['actor']==b['actor']==5 and a['actors']==b['actors']==6
for f in (a,b):
 assert len(f['outbound']['positions'])==4 and len(f['return']['positions'])==7
 assert f['return']['end'][0]>2170 and f['return']['end'][1]>326
def cells(rects):
 return {(x,y):m for a,b,w,h,m in rects for x in range(a,a+w) for y in range(b,b+h)}
road=cells(read('bypass.json')['edits']+read('drain.json')['edits'])
new=cells(read('ballast-return.json')['edits'])
assert len(road)==31571 and not (road.keys()&new.keys()) and max(y for _,y in new)<349
assert read('ballast-return.json')['parent_sha256']==hashlib.sha256((root/'counterflow.json').read_bytes()).hexdigest()
e=dict(renderer='DevRig GTX 1650 SUPER, Godot Compatibility',actor='4ly_drifter #5',actor_count=6,headless=a,rendered=b,protected_road_and_drain_cells=31571,changed_protected_cells=0)
e['exact_matching_waypoints']=sum(q==r for k in ('outbound','return') for q,r in zip(a[k]['positions'],b[k]['positions']))
out.write_text(json.dumps(e,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(end=b['return']['end'],rise_ticks=b['outbound']['ticks'],return_ticks=b['return']['ticks'],waypoint_match=e['exact_matching_waypoints'],inputs=b['ordinary_inputs'])))
