from pathlib import Path
import hashlib,json,sys

def load(path): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def verify(e):
    names=('headless_native','headless_drainheld','headless_quenchheld','classic_native')
    rows=[e[n] for n in names]
    h,d,q,c=rows
    stages=('initial','grown_t896','t960','t1152','t1792','t2048','t2112','t2752','reset')
    for arm in rows:
        assert arm['passed'] and arm['saved'] and arm['loaded'] and arm['restored']
        assert arm['actors']==6 and arm['valve_count']==4
        assert arm['initial']==arm['reopened']==arm['reset']
        assert arm['initial']['previous_region_hash']==e['previous_start_region_sha256']
        assert arm['reset']['previous_region_hash']==e['previous_start_region_sha256']
        for k in stages:
            a=arm[k]; b=a['heat']; g=a['counts']
            assert a['floor']==674 and a['gate_cells']==44 and g['elsewhere']==0
            assert g['left']==1712 and g['old_receiver']==48
            assert g['total']+b['furnace_glass']==3472 and b['outside_glass']==b['outside_lava']==0
            assert b['chemical_glass']==arm['initial']['heat']['chemical_glass']==3933
        assert arm['initial']['counts']['new_quartz']==48 and arm['initial']['counts']['right_source']==1664
        assert arm['initial']['heat']['water']==806
        assert arm['grown_t896']['counts']['new_quartz']==157 and arm['grown_t896']['counts']['new_solution']==114
        assert arm['grown_t896']['heat']['furnace_glass']==arm['grown_t896']['heat']['water_bath']==0
        assert arm['t1792']['heat']['hot_glass']==68 and arm['t1792']['heat']['cold_glass']==0
        assert arm['t1792']['heat']['mould_hot']==0 and arm['t1792']['heat']['mould_cold']==0
        assert arm['t1792']['heat']['lava']==468 and arm['t1792']['heat']['drain_gate']==64
    assert h['drain_valve_command_accepted'] and h['quench_valve_command_accepted']
    assert not d['drain_valve_command_accepted'] and d['quench_valve_command_accepted']
    assert q['drain_valve_command_accepted'] and not q['quench_valve_command_accepted']
    assert h['t2048']['heat']['mould_hot']==67 and h['t2048']['heat']['mould_lava']==417
    assert h['t2048']['heat']['mould_water']==0 and h['t2048']['heat']['quench_gate']==64
    assert h['t2752']['heat']['mould_cold']==22 and h['t2752']['heat']['mould_hot']==46
    assert h['t2752']['heat']['steam']==472 and h['t2752']['heat']['mould_water']==297
    assert d['t2752']['heat']['mould_hot']==d['t2752']['heat']['mould_cold']==0 and d['t2752']['heat']['cold_glass']==4
    assert q['t2752']['heat']['mould_hot']==68 and q['t2752']['heat']['mould_cold']==0
    for k in stages:
        assert h[k]==c[k], ('headless/Classic mismatch',k)
    assert h['grown_t896']==d['grown_t896']==q['grown_t896'] and h['t1792']==d['t1792']==q['t1792']
    assert h['t2048']==q['t2048']
    print('PASS all four arms, all native stages, matched negatives and exact Classic region parity')
if __name__=='__main__':
    verify(load(sys.argv[1]))

