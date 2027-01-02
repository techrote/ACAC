from pathlib import Path
import json,sys
def load(path): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def verify(e):
    h,d,c=[e[k] for k in ('headless_native','headless_coldheld','classic_native')]
    stages=('initial','grown_t896','t960','t1152','t1792','t2048','t2112','t2752','closure_sample','t3536','t3600','t3792','t4432','reset')
    for a in (h,d,c):
        assert a['passed'] and a['saved'] and a['loaded'] and a['restored'] and a['actors']==6 and a['valve_count']==6
        assert a['initial']==a['reopened']==a['reset']
        assert a['initial']['previous_region_hash']==a['reset']['previous_region_hash']==e['previous_start_region_sha256']
        assert a['heat_valve_command_accepted'] and a['drain_valve_command_accepted'] and a['skim_valve_command_accepted'] and a['closure_command_accepted']
        for k in stages:
            row=a[k];g=row['counts'];b=row['heat']
            assert row['floor']==674 and row['gate_cells']==44 and g['left']==1712 and g['old_receiver']==48 and g['elsewhere']==0
            assert g['total']+b['furnace_glass']==3472 and b['outside_glass']==b['outside_lava']==0
            assert b['chemical_glass']==3933 and b['lava']==468 and b['skim_lava']==b['skim_pocket_lava']==0
            assert b['quench_gate']==64
        assert a['initial']['heat']['water']==1118 and a['initial']['heat']['cold_water_feed']==312
        assert a['t1792']['heat']['furnace_glass']==68 and a['t1792']['heat']['skim_hot']==0
        assert a['t2048']['heat']['mould_hot']==67 and a['t2048']['heat']['skim_hot']==0
        assert a['t2752']['heat']['skim_gate']==0 and a['t2752']['heat']['skim_hot']>=24
        assert a['closure_receipt']['closed_cells']==4 and a['closure_receipt']['displaced_cells']==3 and a['closure_receipt']['waiting']==4
        z=a['sealed_receipt']
        assert z['state']=='closed' and z['closed_cells']==8 and z['displaced_cells']==7 and z['waiting']==z['trimmed_water']==0
        for k in ('t3536','t3600','t3792','t4432'):
            b=a[k]['heat']
            assert b['skim_gate']==8 and b['skim_pocket_hot']+b['skim_pocket_cold']==b['skim_hot']+b['skim_cold']
            assert b['skim_hot']+b['skim_cold']==a['t2752']['heat']['skim_hot']
            assert b['mould_hot']+b['skim_hot']+b['skim_cold']==68
    for a,n,initial_cold in ((h,27,1),(c,25,0)):
        assert a['cold_gate_command_accepted'] and not a['cold_gate_held']
        assert a['t3536']['heat']['skim_pocket_cold']==initial_cold
        assert a['t3600']['heat']['skim_pocket_cold']>=25 and a['t3600']['heat']['steam']==25
        assert a['t4432']['heat']['skim_pocket_cold']==n and a['t4432']['heat']['skim_pocket_hot']==0
        assert a['t4432']['heat']['cold_gate']==0
    assert d['cold_gate_held'] and not d['cold_gate_command_accepted']
    assert d['t4432']['heat']['skim_pocket_hot']==24 and d['t4432']['heat']['skim_pocket_cold']==0
    for k in ('initial','grown_t896','t960','t1152','t1792','reset'):
        assert h[k]==c[k],k
    # Supporting experiments use the predecessor geometry without the cold-feed reservoir.
    x=e['exploratory_skimmer_only']; assert x['continuous']['t2752']['skim_lava']==0
    assert x['continuous']['t4288']['skim_lava']==28 and x['continuous']['t4288']['skim_pocket_lava']==11
    assert x['held']['t4304']['skim_hot']==x['held']['t4304']['skim_cold']==0
    assert x['pulse']['t4304']['skim_pocket_hot']==25 and x['pulse']['t4304']['skim_pocket_lava']==0
    print('PASS native/Classic full solidification, sealed separation, matched water-valve negative and distinct exploratory controls')
if __name__=='__main__':
    verify(load(sys.argv[1]))

