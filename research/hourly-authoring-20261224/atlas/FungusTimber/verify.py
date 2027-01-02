import hashlib,json,struct,sys,re
from pathlib import Path
from make import plane, CASES
sha=lambda b:hashlib.sha256(b).hexdigest()
TICKS=[0,16,64,128]
def verify(root):
    v=root/'visual'
    log=(v/'native-render.log').read_text()
    assert 'OpenGL API 3.3.0 NVIDIA 616.92 - Compatibility - Using Device: NVIDIA - NVIDIA GeForce GTX 1650 SUPER' in log
    assert 'Godot Engine v4.7.stable.official' in log and 'Rapier2D v0.35.2' in log
    assert 'ERROR:' not in log and 'FUNGUS_GRAPH_FAIL' not in log
    lease=(v/'lease.txt').read_text().strip()
    assert 'exit=0' in lease
    heads={}
    for line in (root/'headless.txt').read_text().splitlines():
        m=re.search(r'FUNGUS (7|1) (true|false) (\d+) (\{.*\})',line)
        if m:
            p,seed,t,d=m.groups()
            case='fungus_wall' if p=='1' else 'fungus_wood' if seed=='true' else 'wood_empty'
            heads[case,int(t)]=json.loads(d)
    assert len(heads)==12
    receipts=[];frames={}
    for c in CASES:
        r=json.loads((v/(c+'-receipt.json')).read_text())
        data=plane(c)
        assert r['case']==c and r['authored_sha256']==sha(data)
        assert (root/'planes'/c/'plane.v2').read_bytes()==data
        expected=sha(b''.join(struct.pack('<i',x[0]+(x[1]<<8)) for x in zip(data[::3],data[1::3])))
        assert r['initial_and_reset_material_sha256']==expected==r['rows'][0]['material_sha256']
        assert [x['tick'] for x in r['rows']]==TICKS
        assert 'FUNGUS_GRAPH_PASS '+c in log
        for x in r['rows']:
            h=heads[c,x['tick']]
            assert all(x[k]==h[k] for k in ('fungus','wood','wall'))
            assert len(x['fungus_xy'])==x['fungus']
            assert all(244<=a<264 and 254<=b<263 for a,b in x['fungus_xy'])
            if c=='fungus_wood': assert x['stock_wood']==x['wood'] and x['wood']+x['fungus']==180 and x['wall']==95
            else: assert x['material_sha256']==expected
        if c=='fungus_wood':
            assert [x['fungus'] for x in r['rows']]==[1,28,30,30]
            assert [x['wood'] for x in r['rows']]==[179,152,150,150]
        elif c=='fungus_wall':
            assert all(x['fungus']==1 and x['stock_wall']==179 and x['wall']==274 and x['wood']==0 for x in r['rows'])
        else:
            assert all(x['fungus']==0 and x['wood']==180 and x['wall']==95 for x in r['rows'])
        for t in TICKS:
            n=f'{c}-t{t:04d}.png';b=(v/n).read_bytes()
            assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1440,900)
            frames[n]={'sha256':sha(b),'bytes':len(b),'dimensions':[1440,900]}
        receipts.append(r)
    return {'renderer':'Native Workbench OpenGL Compatibility NVIDIA GTX 1650 SUPER, driver 616.92','godot':'4.7.stable.official.5b4e0cb0f','rapier':'2D 0.35.2','lease':lease.split(' pid=')[0],'receipts':receipts,'headless':[dict(case=c,tick=t,**h) for (c,t),h in heads.items()],'count_parity_rows':12,'frames':frames,'status':'native_render_verified','case_count':3,'frames_count':12,'scope':'Fictional game simulation only; no passage, physical integrity or real-world biology claims.'}
if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1])),indent=2))
