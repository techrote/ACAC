import hashlib,json,struct,sys,re,base64
from pathlib import Path
from make import plane,CASES
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
TICKS=[0,128,256,512]
def verify(root):
    v=root/'visual'
    log=(v/'native-render.log').read_text(encoding='utf-8-sig')
    assert 'OpenGL API 3.3.0 NVIDIA 616.92 - Compatibility - Using Device: NVIDIA - NVIDIA GeForce GTX 1650 SUPER' in log
    assert 'Godot Engine v4.7.stable.official' in log and 'Rapier2D v0.35.2' in log
    assert 'ERROR:' not in log and 'TREE_GRAPH_FAIL' not in log
    execution=json.loads((v/'execution.json').read_text(encoding='utf-8-sig'))
    assert 'exit=0' in execution['outcome'] and 'desktop=ACAC-TreeSupport-' in execution['outcome']
    heads={}
    for line in (root/'headless.txt').read_text(encoding='utf-8-sig').splitlines():
        m=re.search(r'TREE (\w+) (\d+) (\{.*\})',line)
        if m:
            case,t,d=m.groups()
            heads[case,int(t)]=json.loads(d)
    assert len(heads)==20
    receipts=[];frames={}
    for c,(species,bed) in CASES.items():
        r=json.loads((v/(c+'-receipt.json')).read_text())
        data=plane(c)
        assert r['case']==c and r['authored_sha256']==sha(data)
        assert (root/'planes'/c/'plane.v2').read_bytes()==data
        expected=sha(b''.join(struct.pack('<i',x[0]+(x[1]<<8)) for x in zip(data[::3],data[1::3])))
        assert r['initial_and_reset_material_sha256']==expected==r['rows'][0]['material_sha256']
        assert [x['tick'] for x in r['rows']]==TICKS
        assert 'TREE_GRAPH_PASS '+c in log
        for x in r['rows']:
            h=heads[c,x['tick']]
            assert x['counts']==h['counts']
            assert sum(x['counts'].values())==512*512
            assert x['counts'].get('1',0)==(648 if bed==56 else 4488)
            assert x['counts'][str(species)]>0
            a,b,d,e=x['tree_bounds']
            assert 0<=a<=d<512 and 0<=b<=e<512
        values=[x['counts'][str(species)] for x in r['rows']]
        assert values=={'oak_soil':[1,802,1258,2033],'spire_soil':[1,758,1182,1875],'oak_wall':[1,191,191,191],'spire_wall':[1,147,147,147]}[c]
        assert heads[c,1024]['counts'][str(species)]=={'oak_soil':3766,'spire_soil':3674,'oak_wall':191,'spire_wall':147}[c]
        if bed==56: assert [x['counts']['56'] for x in r['rows']]==[3840,3535,3535,3535]
        for t in TICKS:
            n=f'{c}-t{t:04d}.png';b=(v/n).read_bytes()
            assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1440,900)
            frames[n]={'sha256':sha(b),'bytes':len(b),'dimensions':[1440,900]}
        receipts.append(r)
    return {'renderer':'Native Workbench OpenGL Compatibility NVIDIA GTX 1650 SUPER driver 616.92','godot':'4.7.stable.official.5b4e0cb0f','rapier':'2D 0.35.2','lease':{'start':execution['start'],'end':execution['end'],'exit':0,'unswitched_isolated_desktop':True},'receipts':receipts,'headless':[dict(case=c,tick=t,**h) for (c,t),h in heads.items()],'count_parity_rows':16,'frames':frames,'status':'native_render_verified','case_count':4,'frames_count':16,'scope':'Fictional game simulation; no absent-support claim (wall grows initially), no physical timber/felling or real-world biology claim.'}
if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1])),indent=2))
