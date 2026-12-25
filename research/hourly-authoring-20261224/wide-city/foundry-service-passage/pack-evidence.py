
"""Summarize independently sampled native authoring evidence without private files."""
import json, sys
from pathlib import Path

root,out=map(Path,sys.argv[1:])
recipe=json.loads((root/'service.json').read_text(encoding='utf-8'))
def read(arm):
    path=root/arm/'roundtrip.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else None
final=read('SolidNative')
braked_return=read('PrecisionNative')
parent=read('ParentComparison')
full_return=read('SolidNative')
log=root/'FinalVisual/native.log'
view=None
if log.exists():
    for line in log.read_text(encoding='utf-8-sig').splitlines():
        if line.startswith('FOUNDRY_VIEW_WITNESS '):view=json.loads(line.split(' ',1)[1])
if view is not None:
    assert view['play_sha']==recipe['variant_sha256'] and view['grounded']
rendered=read('PrecisionRender')
assert final and final['play_sha']==recipe['variant_sha256'] and final['actors']==6
assert not final['pass'] and final['reached_lower_gallery'] and final['pilot']==4
assert final['crossed'][0][-1][0]==6658 and final['crossed'][1][-1][0]!=6018
assert final['max_y']>=340 and final['max_y']<385
assert parent and parent['play_sha']==recipe['prior_sha256'] and not parent['reached_lower_gallery']
if rendered:
    assert rendered['play_sha']==recipe['variant_sha256'] and rendered['pass'] and rendered['reached_lower_gallery']
    assert [[g[0] for g in band] for band in rendered['crossed']] == [[g[0] for g in band] for band in final['crossed']]
data=dict(schema=1,status='eastbound_verified_return_blocked',extent=recipe['extent'],baseline_sha256=recipe['baseline_sha256'],
    prior_sha256=recipe['prior_sha256'],variant_sha256=recipe['variant_sha256'],
    edited_cells_since_intake=recipe['edited_cells_since_intake'],
    actual_renderer='DevRig GTX 1650 SUPER Compatibility' if rendered or view is not None else None,
    actor='stock Acrobat, instance 4',launch='previous Triage intake landing',
    inputs='neutral 12 ticks then ordinary horizontal move; no jump, boost, scripted position or teleport; separate brake trial pulses C on the return',
    comparison_note='Parent arm shares the launch and eastbound control; it turned at x6518, not the revised east landing x6658. Compare gallery depth, not total time.',
    native=final,parent=parent,rendered=rendered,visual_witness=view,braked_return=braked_return,
    full_throttle_return_on_same_geometry=full_return if full_return and full_return['play_sha']==recipe['variant_sha256'] else None)
out.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(final['turn_tick'],final['finish_tick'],final['max_y'],bool(rendered))
