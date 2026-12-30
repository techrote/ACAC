import json,hashlib,sys
from pathlib import Path
p=Path(sys.argv[1])
arms=['candidate','upstream-broken','relay-broken']
cases={arm:json.loads((p/dir/'gallery.json').read_text()) for arm,dir in zip(arms,['headless','upstream-control','relay-control'])}
for arm,row in cases.items():
 d=json.loads((p/'sanitized'/(arm+'-delta.json')).read_text())
 assert row['passed'] and row['actors']==6 and row['play_sha']==d['target_schema2_sha256']
 assert hashlib.sha256((p/(arm+'.play')).read_bytes()).hexdigest()==row['play_sha']
 r=row['read'];assert r['saved'] and r['loaded'] and r['restored'] and r['initial']==r['reopened']==r['reset']
 assert r['prior_initial']==r['prior_reset']==r['prior_reopened']
 assert r['prior_initial']['glass_sha256']=='ca505f3b0b1c2d2c541a585a2a367edfdbe7fe39728e840edf11e1c9bbc8ee49'
 assert r['prior_initial']['actors']==6 and r['prior_initial']['valves']==6 and r['prior_live']['floor']==210
 assert r['initial']['mesh']==16 and r['initial']['marker_sand']==9 and r['initial']['marker_released']==0
 assert all(x['oil']==280 and x['oilfloat']==20 and x['receiver_probes']==20 and x['marker_sand']==9 for x in r['samples'])
 rfinal=r['samples'][-1]; assert rfinal['received']>0 and rfinal['sensor_contact']>0 and rfinal['catch_gate']==rfinal['drain_gate']==rfinal['throat_clay']==rfinal['throat_swell']==0
 if arm=='upstream-broken':
  assert (rfinal['primary_bolt'],rfinal['mesh'],rfinal['receiver_brine'],rfinal['marker_bolt'],rfinal['marker_released'])==(1,16,0,1,0)
 else:
  assert rfinal['primary_bolt']==0 and rfinal['mesh']<16 and rfinal['receiver_brine']>0 and rfinal['receiver_probe_contact']>0
  assert rfinal['marker_bolt']==int(arm=='relay-broken') and rfinal['marker_released']==(0 if arm=='relay-broken' else 9)
loc={name:json.loads((p/('probe-'+name+'.json')).read_text()) for name in ['candidate','water','relay-broken']}
a=loc['candidate'][-1]['arms'][0]; b=loc['relay-broken'][-1]['arms'][0]; c=loc['water'][-1]['arms'][0]
assert a['mesh']==b['mesh']==5 and a['brine']==b['brine']==1 and a['active_probes']==b['active_probes']==2
assert a['released']==9 and b['released']==0 and b['bolt']==[253,0,0]
assert c['mesh']==16 and c['brine']==c['active_probes']==c['released']==0 and c['bolt']==[253,0,0]
print('PASS three full-native matched map arms; exact reset and old crop; same-coordinate direct probes')
if (p/'classic/gallery.json').exists():
 row=json.loads((p/'classic/gallery.json').read_text()); assert row['passed'] and row['play_sha']==cases['candidate']['play_sha']
 r=row['read'];assert r['initial']==r['reopened']==r['reset']==cases['candidate']['read']['initial']
 f=r['samples'][-1];assert f['primary_bolt']==0 and f['mesh']<16 and f['receiver_brine']>0 and f['marker_released']==9 and f['marker_bolt']==0
 assert len(list((p/'classic').glob('*.png')))>=7
 print('PASS actual Classic outcome and private captures')
if (p/'classic/gallery.json').exists():
 e=json.loads((p/'sanitized/evidence.json').read_text())
 assert e['classic_native']==row and e['full_native_headless']==cases
 assert r['samples'][-1]['crop_sha256']==cases['candidate']['read']['samples'][-1]['crop_sha256']
 assert {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in (p/'classic').glob('*.png')}==e['classic_capture_sha256']
 print('PASS final rendered crop exact parity and all private PNG identities')
