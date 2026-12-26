from pathlib import Path
import json,sys
d=Path(sys.argv[1])
def read(name): return json.loads((d/name/'roundtrip.json').read_text(encoding='utf-8-sig'))
native,render,negative=map(read,('Native3','Render2','NoJump3'))
keep=('pass','play_sha','pilot','actors','start','finish','crossed','min_x','max_y','west_turn_tick','finish_tick','hop_cues','jump_receipt','air_min_y','pit_tick','no_jump')
for row in (native,render):
 assert row['pass'] and row['pilot']==4 and row['actors']==6 and row['hop_cues']==2
 assert sum(map(len,row['crossed']))==16 and row['air_min_y']<294
assert native['play_sha']==render['play_sha']==negative['play_sha']
assert [[gate[0] for gate in leg] for leg in native['crossed']]==[[gate[0] for gate in leg] for leg in render['crossed']]
assert negative['pass'] and negative['no_jump'] and negative['pit_tick']>0 and negative['hop_cues']==0 and not negative['crossed'][1]
assert negative['crossed'][0][-1][0]==2730
assert 'GTX 1650 SUPER' in (d/'Render2/native.log').read_text(encoding='utf-8-sig')
out=dict(renderer='GTX 1650 SUPER Compatibility',comparison='Same ordered grounded gates, separate sampled timings',actors=native['actors'],
         headless={k:native[k] for k in keep},rendered={k:render[k] for k in keep},walk_only={k:negative[k] for k in keep})
(d/'verified-summary.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
