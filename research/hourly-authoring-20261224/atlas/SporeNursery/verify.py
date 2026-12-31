"""Verify the exact fictional native graphical sample and named-reset receipts."""
from hashlib import sha256
from pathlib import Path
from struct import pack,unpack
import argparse,json
from make import CASES,plane
TICKS=(0,16,64,192,512)
FRAMES=(0,64,192,512)
PIN='4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496'
SOURCE='8d24de345fb70859bb09fbfa2bc53853f54634f4'

def sha(b): return sha256(b).hexdigest()
def verify(planes,output,native):
    assert sha(native.read_bytes())==PIN,'native source pin'
    log=(output/'native-render.log').read_text(encoding='utf-8')
    assert 'OpenGL API 3.3.0 NVIDIA' in log and 'NVIDIA GeForce GTX 1650 SUPER' in log
    assert 'SPORE_GRAPH_FAIL' not in log
    records={}; frames={}
    for case in CASES:
        raw=plane(case); assert raw==(planes/case/'plane.v2').read_bytes()
        report=json.loads((output/(case+'-receipt.json')).read_text(encoding='utf-8'))
        assert report['case']==case and report['authored_sha256']==sha(raw)
        expected=sha(b''.join(pack('<i',int.from_bytes(raw[i:i+2],'little')) for i in range(0,len(raw),3)))
        assert report['initial_and_reset_material_sha256']==report['rows'][0]['material_sha256']==expected
        assert tuple(x['tick'] for x in report['rows'])==TICKS
        assert 'SPORE_GRAPH_PASS '+case in log
        assert all(x['other_living']==x['colony_below_bed']==x['spore_below_bed']==0 for x in report['rows'])
        records[case]=report; frames[case]={}
        for tick in FRAMES:
            f=output/f'{case}-t{tick:04d}.png'; b=f.read_bytes()
            assert b[:8]==b'\x89PNG\r\n\x1a\n' and unpack('>II',b[16:24])==(1440,900)
            frames[case][str(tick)]=sha(b)
    p=records['timber_spores']['rows']; n=records['wall_spores']['rows']; e=records['timber_empty']['rows']
    assert [r['spore'] for r in p]==[10,10,0,0,0]
    assert [r['mycelium'] for r in p]==[0,0,126,130,130]
    assert [r['colony_above_bed'] for r in p]==[0,0,126,130,130]
    assert all(r['wood']==246 and r['waste']==0 for r in p)
    assert p[-2]['material_sha256']==p[-1]['material_sha256']
    assert all(r['mycelium']==0 and r['wood']==0 for r in n)
    assert [r['spore'] for r in n]==[10,10,10,10,0] and [r['waste'] for r in n]==[0,0,0,0,10]
    assert all(r['mycelium']==r['spore']==r['waste']==0 and r['wood']==246 for r in e)
    assert len(set(r['material_sha256'] for r in e))==1
    return {'status':'native graphical spore settlement, timber germination, bounded colony and inert expiry verified','source':SOURCE,'native_sha256':PIN,'renderer':'NVIDIA GeForce GTX 1650 SUPER OpenGL 3.3 Compatibility','cases':records,'frame_sha256':frames,'named_exact_resets':3,'native_sample_rows':15,'native_graphical_frames':12,'new_admitted_material_ids':[155,156]}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('planes',type=Path);ap.add_argument('output',type=Path);ap.add_argument('--native-lib',required=True,type=Path);ap.add_argument('--receipt',required=True,type=Path);a=ap.parse_args()
    result=verify(a.planes,a.output,a.native_lib);a.receipt.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print('PASS: 3 named exact resets, 15 live sample rows, 12 native frame hashes; material IDs 155 and 156')