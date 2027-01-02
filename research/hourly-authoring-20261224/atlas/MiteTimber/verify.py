"""Verify captured native Workbench receipts, fixture/reset digests and PNG headers.
Run after native graphical execution; this script never generates render images.
"""
import hashlib, json, struct, sys
from pathlib import Path
from make import plane, CASES
sha=lambda b:hashlib.sha256(b).hexdigest()
TICKS=[0,16,64,128]
def verify(root):
    v=root/'visual'
    log=(v/'native-render.log').read_text()
    assert 'OpenGL API 3.3.0 NVIDIA 616.92 - Compatibility - Using Device: NVIDIA - NVIDIA GeForce GTX 1650 SUPER' in log
    assert 'Godot Engine v4.7.stable.official' in log and 'Rapier2D v0.35.2' in log
    assert not (v/'stderr.txt').read_text().strip()
    lease=(v/'lease.txt').read_text().strip()
    assert 'exit=0' in lease
    receipts=[]
    frames={}
    for c in CASES:
        r=json.loads((v/(c+'-receipt.json')).read_text())
        data=plane(c)
        assert r['case']==c and r['authored_sha256']==sha(data)
        assert (root/'planes'/c/'plane.v2').read_bytes()==data
        expected=sha(b''.join(struct.pack('<i',x[0]+(x[1]<<8)) for x in zip(data[::3],data[1::3])))
        assert r['initial_and_reset_material_sha256']==expected==r['rows'][0]['material_sha256']
        assert [x['tick'] for x in r['rows']]==TICKS
        assert 'MITE_GRAPH_PASS '+c in log
        assert [x['mite'] for x in r['rows']]==([0]*4 if c=='wood_empty' else [1]*4)
        if c=='mite_wood':
            assert [x['stock_wood'] for x in r['rows']]==[20,15,0,0]
            assert [x['wood'] for x in r['rows']]==[20,15,0,0]
        elif c=='mite_wall':
            assert all(x['stock_wall']==20 and x['wood']==0 for x in r['rows'])
        else:
            assert all(x['stock_wood']==20 and x['wood']==20 and x['material_sha256']==expected for x in r['rows'])
        assert all(x['wall']==(115 if c=='mite_wall' else 95) for x in r['rows'])
        for t in TICKS:
            name=f'{c}-t{t:04d}.png'
            b=(v/name).read_bytes()
            assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1440,900)
            frames[name]={'sha256':sha(b),'bytes':len(b),'dimensions':[1440,900]}
        receipts.append(r)
    assert len(set(x['sha256'] for x in frames.values()))==12
    return {'renderer':'Native Workbench OpenGL Compatibility NVIDIA GTX 1650 SUPER, driver 616.92','godot':'4.7.stable.official.5b4e0cb0f','rapier':'2D 0.35.2','lease':lease,'receipts':receipts,'frames':frames,'status':'native_render_verified','case_count':3,'frames_count':12,'scope':'Fictional game simulation only; native graphical witness, not live player route or current Vulkan performance.'}
if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1])),indent=2))
