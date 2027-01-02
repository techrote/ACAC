from pathlib import Path
from hashlib import sha256
import json,sys

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
dirs={
 'narrow':root/'ACAC-Atlas-20261230-1440-SwellClayDryDrain',
 'wide':root/'ACAC-Atlas-20261230-1440-SwellClayDryDrainWide',
 'sluice':root/'ACAC-Atlas-20261230-1440-SwellClayDrySluice',
 'high':root/'ACAC-Atlas-20261230-1440-SwellClayDrySluiceHigh',
}
ticks=[0,48,320,640,1600,2352,2560,3000,4000]

def read(p): return json.loads(p.read_text(encoding='utf-8'))[0]
def sha(p): return sha256(p.read_bytes()).hexdigest()
def clean_row(r): return {k:v for k,v in r.items() if k!='opening'}
def check(name,p):
    a=read(p/'receipts.json'); label=a['label']; inp=p/(label+'.play')
    assert a['input_sha256']==sha(inp)
    assert a['initial_full_material_sha256']==a['reset_full_material_sha256']
    assert a['reset']==a['reads'][0]
    assert [r['tick'] for r in a['reads']]==ticks
    rs={r['tick']:r for r in a['reads']}
    assert rs[0]['clay']==[25,25,25] and rs[0]['water_in_feed']==[8,8,0]
    assert rs[48]['swollen']==[48,48,0] and rs[48]['opening_swollen']==[23,23,0]
    assert all(r['oil']==[140 if name=='high' else 70]*3 for r in rs.values())
    assert all(r['opening_swollen']==[x.count(234) for x in r['opening']] and r['opening_clay']==[x.count(233) for x in r['opening']] for r in rs.values())
    assert all(r['opening_water']==[0,0,0] and r['oil_received'][1]==0 for r in rs.values())
    assert a['releases'][0]['tick']==320 and a['releases'][0]['erased_count']==(17 if name=='narrow' else 18)
    for k in ['clay','swollen','opening_swollen','oil','water']:
        assert a['releases'][0]['after'][k]==rs[320][k]
    if name=='narrow':
        assert rs[4000]['water_in_feed']==[1,9,0] and rs[4000]['opening_swollen']==[23,23,0] and rs[4000]['oil_received'][0]==0
    else:
        assert rs[640]['water_in_feed']==[0,9,0] and rs[2352]['opening_swollen']==[0,23,0]
        assert rs[2352]['clay'][0]==47 and rs[2352]['swollen'][0]==1
        if name=='wide':
            assert rs[4000]['opening_clay']==[22,0,0] and rs[4000]['oil_received'][0]==0
        else:
            assert a['releases'][1]['tick']==640 and a['releases'][1]['erased_count']==144
            for k in ['clay','swollen','opening_swollen','oil','water']:
                assert a['releases'][1]['after'][k]==rs[640][k]
            assert all(rs[t]['opening_clay'][0]==0 and rs[t]['opening_swollen'][0]==0 and rs[t]['clay_catch'][0]==47 and rs[t]['water_catch'][0]==0 for t in [2352,2560,3000,4000])
            assert rs[2560]['oil_received'][0]>0 and rs[4000]['oil_received'][0]>0 and rs[4000]['opening_swollen'][1]==23
    output={k:a[k] for k in ['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256']}
    output['reads']=[clean_row(r) for r in a['reads']]
    output['releases']=[{**r,'after':clean_row(r['after'])} for r in a['releases']]
    log=(p/'Head.out').read_text(encoding='utf-8',errors='replace')
    assert 'LIVING_ATLAS_PASS' in log and 'LIVING_ATLAS_FAIL' not in log
    visual=p/'Render'/'visual-run-receipts.json'
    if visual.exists():
        b=read(visual); keys=set(a)-{'saved_path'}
        assert {k:a[k] for k in keys}=={k:b[k] for k in keys}
        l=(p/'Render'/'native-render.log').read_text(encoding='utf-8',errors='replace')
        assert 'Compatibility' in l and 'GTX 1650 SUPER' in l and 'LIVING_ATLAS_PASS' in l and 'LIVING_ATLAS_FAIL' not in l
        output['graphics_exact_parity']=True
        output['capture_hashes']={}
        for t in [0,320,640,2560,4000]:
            png=p/'Render'/f'{label}-t{t:02d}.png'
            b=png.read_bytes(); assert b[:8]==b'\x89PNG\r\n\x1a\n'
            output['capture_hashes'][t]={'sha256':sha(png),'size_bytes':len(b),'dimensions':[int.from_bytes(b[o:o+4],'big') for o in (16,20)]}
    else: output['graphics_exact_parity']=False
    return output
out={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','fixtures':{}}
for k,d in dirs.items():
    if (d/'receipts.json').is_file(): out['fixtures'][k]=check(k,d)
assert {'narrow','wide','sluice'}<=set(out['fixtures'])
for key in ['wide','sluice']: assert out['fixtures'][key]['graphics_exact_parity']
dst=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'verification.json'
dst.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('PASS',[(k,v['reads'][-1]['oil_received'],v['graphics_exact_parity']) for k,v in out['fixtures'].items()])
