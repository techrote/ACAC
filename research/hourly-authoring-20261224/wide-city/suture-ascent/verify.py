"""Verify and summarize this Suture ramp's native return-route trials."""
import hashlib
import json
import struct
import sys
from pathlib import Path

root = Path(sys.argv[1])
names = ['Stock','StockStepHop','MountedStepHop']
frames = ['00-approach-decor','01-approach-play-only','02-return-decor','03-return-play-only']
runs = {c:json.loads((root/c/'outlet.json').read_text()) for c in names}
out = []
targets = [5257,5223,5189,5155,5121,5103]
for case,r in runs.items():
    assert r['actors']==6 and r['play_actor']==4 and r['extent']==[8192,512]
    assert r['candidate']==(case=='MountedStepHop') and r['accepted']>0
    assert r['play_sha']=='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
    assert [n[0] for n in r['nodes']] == targets[:len(r['nodes'])]
    assert bool(r['passed'])==(len(r['nodes'])==6 and r['landed']>=0 and r['bounds'][2]<327)
    assert r['start']==runs['Stock']['start']
    pics = {}
    for name in frames:
        p=(root/case/(name+'.png')).read_bytes()
        assert p[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',p[16:24])==(1440,900)
        pics[name]=hashlib.sha256(p).hexdigest()
    out.append(dict(case=case, hop=(case!='Stock'), passed=r['passed'],
                    ticks_last_sample=r['trace'][-1][0], start=r['start'], finish=r['finish'],
                    crossings=r['nodes'], grounded_samples=len(r['support']),
                    x_min=r['bounds'][0], y_range=r['bounds'][1:], capture_sha256=pics))
a,b=(runs[k] for k in names[1:])
ar,br=({t[0]:t[1:] for t in r['trace']} for r in [a,b])
overlap=sorted(ar.keys()&br.keys())
assert len(overlap)>=40
diff=[max(abs(ar[t][i]-br[t][i]) for t in overlap) for i in range(4)]
assert not runs['Stock']['passed'] and not runs['Stock']['nodes'] and runs['Stock']['trace'][-1][0]==2000
print(json.dumps(dict(extent=a['extent'],play_sha256=a['play_sha'],actors=6,pilot=4,
    input='scripted held movement and optional primary tap through ordinary Workbench action gateway',
    matched_hop_sampled_ticks=len(overlap), max_abs_xy_vxy_delta=diff,
    ground_or_input_different=sum(ar[t][4:]!=br[t][4:] for t in overlap),
    exact_hop_crossing_samples=(a['nodes']==b['nodes']), cases=out),indent=2))
