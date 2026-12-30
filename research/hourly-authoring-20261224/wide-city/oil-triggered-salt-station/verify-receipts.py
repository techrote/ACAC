import json,sys
from pathlib import Path
p=Path(sys.argv[1])
pos=json.loads((p/'headless-v2f/gallery.json').read_text())
neg=json.loads((p/'control-v2b/gallery.json').read_text())
assert pos['play_sha']=='0a9a0f176c35e45756ef1166621d53818f5b97d59f6568946c64667cb5a72562'
assert neg['play_sha']=='235386cdbfe5fa9e5f4bef893304689d54ac15e176f340c28815820a044d573d'
for row in (pos,neg):
 r=row['read']; assert row['actors']==6 and r['saved'] and r['loaded'] and r['restored']
 assert r['initial']==r['reopened']==r['reset']
 assert r['prior_initial']==r['prior_reopened']==r['prior_reset']
 assert r['prior_initial']['valves']==6
 assert all(s['oil']==280 and s['oilfloat']==20 for s in r['samples'])
 assert r['samples'][-1]['received']>0 and r['samples'][-1]['sensor_contact']>0
 assert r['samples'][-1]['catch_gate']==0 and r['samples'][-1]['drain_gate']==0
 assert r['samples'][-1]['throat_clay']==0 and r['samples'][-1]['throat_swell']==0
 assert r['prior_initial']['floor']==r['prior_live']['floor']
a=pos['read']['samples'][-1];b=neg['read']['samples'][-1]
assert (a['tripbolt'],a['salt'],a['brine'])==(0,0,18)
assert (b['tripbolt'],b['salt'],b['brine'])==(1,9,0)
assert pos['passed'] and neg['passed']
print('PASS exact map save/reset, 6 actors/valves, both physical arrival arms, matched output break')
import hashlib
classic=json.loads((p/'classic-v2/gallery.json').read_text())
assert classic['passed'] and classic['play_sha']==pos['play_sha']
cr=classic['read']; pr=pos['read']
assert cr['initial']==cr['reopened']==cr['reset']==pr['initial']
assert cr['prior_initial']==cr['prior_reset']==pr['prior_initial']
assert cr['samples'][-1]['crop_sha256']==pr['samples'][-1]['crop_sha256']
assert cr['samples'][-1]['brine']==18 and cr['samples'][-1]['salt']==0
assert cr['samples'][-1]['tripbolt']==0 and cr['samples'][-1]['sensor_contact']>0
assert len(list((p/'classic-v2').glob('*.png')))==7
e=json.loads((p/'sanitized/evidence.json').read_text())
assert e['positive']==pos and e['broken_output_control']==neg and e['classic_native']==classic
assert {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in (p/'classic-v2').glob('*.png')}==e['classic_capture_sha256']
print('PASS rendered exact final-crop parity and seven actual capture identities')
