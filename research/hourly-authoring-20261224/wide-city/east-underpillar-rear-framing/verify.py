"""Verify exact inherited geometry, new native rear support and matched lower passage."""
from pathlib import Path
from hashlib import sha256
import argparse,json,struct
P=Path(__file__).resolve().parent
PARENT='9051d17af521ba1d948e1ea77572b71a6ace6730fb621b8b2a73389c5bac3162'
FRAME='6357bf570858fd130a0869bb9e2b0b0ed0ea1f31b8888c24d11337477f7df09f'
RUNTIME={
 "Godot_v4.7-stable_win64_console.exe":"d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c",
 "godot/scripts/main.gd":"8802e4635c2530393a8eadd7f23c90c2388b75fcc85c9f41dbf83d8dc80064d9",
 "godot/scripts/workbench_setup.gd":"9c4db9e9bea6be45fed85938afa09320cff7542f25c499538f09c64b097414fb",
 "godot/scripts/player_acrobat_controller.gd":"9cf4d6a65a9c8d7ee1c94179c53aaaf4e118662b52e4ad9469c78deef3fb04a7",
 "godot/scripts/depth/workbench_layer_document.gd":"20ed6a68ac993b4bb2e81b3ea2b85e783a545680d7cc046c1af1b9ed35c1a4bb",
 "godot/scripts/depth/workbench_strata_controller.gd":"f634733b83fba2bcbf39c709d5a0cf126558627b4173013dc0c03a26c111a320",
 "godot/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll":"2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447"}
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def hashfile(p):return sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('prior',type=Path);p.add_argument('runtime',type=Path);p.add_argument('--visual',action='store_true');a=p.parse_args();old=a.prior
 raw=(old/'candidate.play').read_bytes(); assert sha256(raw).hexdigest()==PARENT
 assert hashfile(old/'frame-recipe.json')==FRAME
 prior=load(old/'frame-recipe.json'); doc=load(P/'frame-recipe.json'); delta=load(P/'rear-delta.json')
 assert doc['parent_play_sha256']==doc['play_sha256']==PARENT
 assert doc['previous_rear_recipe_sha256']==FRAME
 assert doc['scripted_rectangles']==prior['scripted_rectangles']+delta['near_added']
 assert doc['effects_rectangles']==prior['effects_rectangles']+delta['effects_added']
 assert doc['presentation']==prior['presentation']
 assert len(delta['near_added'])==32 and len(delta['effects_added'])==2
 def mat(x,y):return int.from_bytes(raw[3*(y*8192+x):3*(y*8192+x)+2],'little')
 for x in (6464,6495):
  assert all(mat(xx,304)==62 for xx in range(x-8,x+9))
  assert all(mat(xx,323)==1 for xx in range(x-6,x+7))
  assert all(mat(xx,y)==0 for xx in range(x-8,x+9) for y in range(305,323))
 runtime={f:hashfile(a.runtime/f) for f in RUNTIME};assert runtime==RUNTIME
 stock=load(old/'candidate-lower'/'gallery.json');c=load(P/'candidate-lower'/'gallery.json')
 assert all(stock[k]==c[k] for k in ('trace','marks','start','end','ticks','saved_actor_count','saved_edit_count','play_sha','passed','phase','route'))
 assert c['saved_actor_count']==6 and c['saved_edit_count']==870 and len(c['trace'])==56 and c['ticks']==282 and c['passed']
 assert stock['rear_rectangles']==105 and c['rear_rectangles']==139 and c['play_sha']==PARENT
 log=(P/'candidate-lower'/'native.log').read_text(encoding='utf-8',errors='replace');assert 'Rapier2D v0.35.2' in log and 'WIDE_TRANSITION_RESULT' in log and 'SCRIPT ERROR' not in log
 evidence={'runtime':runtime,'delta':delta,'parent_play_sha256':PARENT,'matched_control':{'identity':'archived admitted candidate-lower, exact preceding Play+105 rear rectangles','receipt_sha256':hashfile(old/'candidate-lower'/'gallery.json'),'trace_count':len(c['trace']),'all_sampled_states_equal':True,'end':c['end'],'ticks':c['ticks'],'source_actor_count':6,'source_edit_count':870},'candidate':c,'limit':'decorative rear layer only; no new collision or physical load claim; same previously proved lower approach'}
 if a.visual:
  v=P/'candidate-visual';log=(v/'native.log').read_text(encoding='utf-8',errors='replace');assert 'OpenGL API 3.3.0 NVIDIA' in log and 'GTX 1650 SUPER' in log and 'WIDE_TRANSITION_STATIC_CAPTURE' in log and PARENT in log
  image=(v/'transition.png').read_bytes();assert image[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',image[16:24])==(1440,900)
  evidence['visual']={'sha256':sha256(image).hexdigest(),'prior_same_view_sha256':hashfile(old/'candidate-visual'/'transition.png'),'extent':[1440,900],'renderer':'NVIDIA GTX1650 SUPER OpenGL Compatibility','scope':'static native ordinary Workbench render; no graphical actor run'}
 (P/'evidence.json').write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')
 print('PASS exact Play, full pre-existing frame prefix, all 56 sampled native rows and endpoint,', 'render verified' if a.visual else 'render not yet verified')
if __name__=='__main__':main()
