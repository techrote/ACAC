from pathlib import Path
import argparse,json,hashlib
from make import CASES,plane
TICKS=[0,32,96,192]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def verify(root):
    logfile=root/'headless.txt'; rows={}
    for line in logfile.read_text(encoding='utf-8-sig').splitlines():
        if not line.startswith('MOSS '):continue
        _,case,t,receipt=line.split(' ',3); key=(case,int(t))
        assert key not in rows
        rows[key]=json.loads(receipt)
    assert set(rows)=={(c,t) for c in CASES for t in TICKS}
    for c in CASES:
        expected={'0':260544,'1':1536,'14':64} if c=='plain_ledge' else {'0':260544,'1':1024,'14':64,'97':512}
        for t in TICKS:
            r=rows[c,t]
            assert r['counts']==expected and sum(r['counts'].values())==512*512
            assert len(r['hash'])==16
        assert rows[c,0]['zones']=={'above_ledge':64,'ledge_contact':0,'receiver':0,'spawn':64,'under_ledge':0}
        assert rows[c,32]['zones']['spawn']==0
    for t in TICKS:
        assert rows['moss_ledge',t]['zones']==rows['plain_ledge',t]['zones']
    for c in ['moss_ledge','plain_ledge']:
        for t in [96,192]:
            assert rows[c,t]['zones']=={'above_ledge':64,'ledge_contact':64,'receiver':0,'spawn':0,'under_ledge':0}
    assert rows['moss_open',96]['zones']=={'above_ledge':0,'ledge_contact':0,'receiver':0,'spawn':0,'under_ledge':64}
    assert rows['moss_open',192]['zones']=={'above_ledge':0,'ledge_contact':0,'receiver':64,'spawn':0,'under_ledge':64}
    return {'qualification':'native_headless_only','native_render_verified':False,'headless_rows':len(rows),'artifact_sha256':{'headless_log':sha(logfile.read_bytes())},
            'fixture_sha256':{c:sha(plane(c)) for c in CASES},'samples':{c:[{'tick':t,**rows[c,t]} for t in TICKS] for c in CASES},
            'roster_native_render_verified_unchanged':132,'source':{'atlas_base':'b9f9da5b8acb49b7b37f19de594d8853f71983a6','roster_blob':'c1da87a549dbaf4564363fc807863cd44e349de4',
            'package_commit':'cca90f792582099047a5809de7c142fdd81883b1','embedded_native_source_commit':'4a45d2381a54532edbcf67304cd76afaf795ad81',
            'native_sha256':'4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496','godot_sha256':'d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c','workers':1,'extent':[512,512],'wave_flow':False}}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('root',type=Path);args=a.parse_args();v=verify(args.root)
    (args.root/'verification.json').write_text(json.dumps(v,indent=2)+'\n')
    print('12 native complete rows, equal material/stock census, plain control and equal-stock open negative PASS; no native rendering claim')
