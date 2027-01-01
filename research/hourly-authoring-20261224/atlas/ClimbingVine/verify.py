from pathlib import Path
import argparse,json,hashlib
from make import CASES,plane
TICKS=[0,32,128,256,512]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def verify(root):
    logfile=root/'headless.txt'; rows={}
    for line in logfile.read_text(encoding='utf-8-sig').splitlines():
        if not line.startswith('VINE '):continue
        _,case,t,receipt=line.split(' ',3);key=(case,int(t))
        assert key not in rows
        rows[key]=json.loads(receipt)
    assert set(rows)=={(c,t) for c in CASES for t in TICKS}
    for c in CASES:
        expected_wall=512 if c=='floor_only' else 1232
        for t in TICKS:
            r=rows[c,t];assert sum(r['counts'].values())==512*512
            assert r['counts']['1']==expected_wall and r['zones']['high']==0
            assert len(r['hash'])==16
            assert 0<=r['zones']['above_seed']<=r['counts']['176']
        assert rows[c,0]['counts']['176']==1
    assert [rows['adjacent_left',t]['counts']['176'] for t in TICKS]==[1,75,144,144,144]
    assert [rows['adjacent_right',t]['counts']['176'] for t in TICKS]==[1,75,132,132,132]
    assert rows['adjacent_left',512]['zones']=={'above_seed':120,'high':0,'left':0,'right':117}
    assert rows['adjacent_right',512]['zones']=={'above_seed':123,'high':0,'left':104,'right':0}
    for c in ['distant_wall','floor_only']:
        assert all(rows[c,t]['counts']['176']==1 and all(x==0 for x in rows[c,t]['zones'].values()) for t in TICKS)
    return {'qualification':'native_headless_only','native_render_verified':False,'headless_rows':len(rows),
            'artifact_sha256':{'headless_log':sha(logfile.read_bytes())},
            'fixture_sha256':{c:sha(plane(c)) for c in CASES},'samples':{c:[{'tick':t,**rows[c,t]} for t in TICKS] for c in CASES},
            'roster_native_render_verified_unchanged':132,
            'source':{'atlas_base':'cd18c4eb611dfccce1a1a7ec3a2d3e64faaa35ed','roster_blob':'c1da87a549dbaf4564363fc807863cd44e349de4',
            'package_commit':'cca90f792582099047a5809de7c142fdd81883b1','embedded_native_source_commit':'4a45d2381a54532edbcf67304cd76afaf795ad81',
            'embedded_native_source_tree':'14436285883b55ee3358b162c730d48ef6ea3f0c','native_sha256':'4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496',
            'godot_sha256':'d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c','workers':1,'extent':[512,512],'wave_flow':False}}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('root',type=Path);args=a.parse_args()
    v=verify(args.root);(args.root/'verification.json').write_text(json.dumps(v,indent=2)+'\n')
    print('20 exact headless rows, matched wall census, four controls PASS; no native rendering claim')

