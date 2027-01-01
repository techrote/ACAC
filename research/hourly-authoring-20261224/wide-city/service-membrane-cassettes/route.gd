extends SceneTree
const Setup=preload("res://scripts/workbench_setup.gd")
const Doc=preload("res://scripts/depth/workbench_layer_document.gd")
const Source=preload("res://scripts/batch_lab/batch_lab_source.gd")
const ZONE:=Vector2i(8192,512)
const REGION:=Rect2i(5800,250,100,50)
var host:Control
var wb:Control
func _initialize()->void:run.call_deferred()
func bail(m:String)->void:
 push_error("CASSETTE_FAIL "+m)
 quit(2)
func ready()->bool:
 var end:=Time.get_ticks_msec()+120000
 while Time.get_ticks_msec()<end:
  if is_instance_valid(wb) and host.latest_snapshot!=null and not wb.busy(true) and not wb.applied.is_empty() and host.paused and host.latest_snapshot.paused and not wb.step_pending:return true
  await process_frame
 return false
func sha(a:PackedByteArray)->String:
 var h:=HashingContext.new()
 h.start(HashingContext.HASH_SHA256)
 h.update(a)
 return h.finish().hex_encode()
func capture()->PackedByteArray:
 var r:Dictionary=await Source.capture(wb,REGION)
 if not r.get("ok",false):return PackedByteArray()
 return r.config.source_cells
func sample(a:PackedByteArray)->Dictionary:
 var r:Dictionary={"tick":host.latest_snapshot.tick_index,"left_board":0,"right_board":0,"left_paste":0,"right_paste":0,"left_catch_paste":0,"right_catch_paste":0,"left_catch_water":0,"right_catch_water":0,"left_water":0,"right_water":0}
 for i:int in range(a.size()/2):
  var x:=5800+i%100
  @warning_ignore("integer_division")
  var y:=250+i/100
  var prefix:="left_" if x<5850 else "right_"
  var m:=a.decode_u16(i*2)
  if m==107:r[prefix+"board"]+=1
  if m==20:
   r[prefix+"paste"]+=1
   if y>274:r[prefix+"catch_paste"]+=1
  if m==3:
   r[prefix+"water"]+=1
   if y>274:r[prefix+"catch_water"]+=1
 return r
func run()->void:
 OS.set_environment("CYBERSAND_PALETTE_MATERIAL_DOMAIN","off")
 var fixture:=OS.get_environment("WIDE_FIXTURE")
 var out:=OS.get_environment("CLASP_WIDE_PROOF")
 var meta:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(fixture.path_join("candidate-setup.json")))
 var recipe:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(fixture.path_join("candidate-frame.json")))
 var raw:=FileAccess.get_file_as_bytes(fixture.path_join("candidate.play"))
 if raw.size()!=ZONE.x*ZONE.y*3 or sha(raw)!=meta.sha256:bail("raw identity");return
 set_meta("cybersand_feature","shared_workbench")
 host=load("res://main.tscn").instantiate()
 root.add_child(host);current_scene=host
 wb=host.shared_workbench
 if not await ready():bail("initial ready");return
 var setup:Dictionary=meta.starting_setup
 var edits:Array=setup.edits.duplicate(true)
 var actors:Array=setup.actors.duplicate(true)
 var error:=Setup.decode_start(setup)
 if not error.is_empty():bail(error);return
 setup=Setup.canonical_start(setup)
 for i:int in edits.size():edits[i]=Array(PackedInt32Array(edits[i]))
 for actor:Dictionary in actors:Setup.canonical_actor_numbers(actor)
 if setup.edits!=edits or setup.actors!=actors:bail("setup migration");return
 var baseline:={"schema":2,"extent":ZONE,"cells":raw,"sha256":meta.sha256}
 var doc:=Doc.default_document(ZONE)
 doc.presentation.merge(recipe.presentation,true)
 doc.planes[1].depth=0.08;doc.planes[2].depth=0.18
 doc.planes[1].rectangles=recipe.scripted_rectangles
 doc.planes[2].rectangles=recipe.effects_rectangles
 var label:="Wide-Service-Membrane-Cassettes"
 if not Doc.write_named(label,setup,{},baseline,doc).is_empty():bail("named save");return
 var saved:=Doc.read_named(label)
 if not saved.has_all(["setup","baseline","document"]) or saved.baseline.sha256!=meta.sha256 or saved.baseline.cells!=raw or saved.setup.actors!=actors or saved.setup.edits!=edits or saved.document.planes[1].rectangles!=Doc.canonical(doc).planes[1].rectangles or saved.document.planes[2].rectangles!=Doc.canonical(doc).planes[2].rectangles:bail("exact reopen");return
 if not wb.ensure_strata().load_document(saved) or not await ready():bail("ordinary load");return
 var deadline:=Time.get_ticks_msec()+120000
 while Time.get_ticks_msec()<deadline and (Setup.extent_of(wb.applied)!=ZONE or not wb.strata.has_document() or not wb.strata.enabled()):await process_frame
 if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6 or not wb.strata.enabled():bail("admission");return
 var initial:=await capture()
 if initial.size()!=10000:bail("capture initial");return
 for i:int in range(initial.size()/2):
  @warning_ignore("integer_division")
  var q:=3*((250+i/100)*8192+5800+i%100)
  if initial.decode_u16(i*2)!=raw.decode_u16(q):bail("initial local material mismatch");return
 var rows:Array=[sample(initial)]
 for target:int in [32,128,256]:
  while host.latest_snapshot.tick_index<target:
   if not wb.step_once() or not await ready():bail("step "+str(host.latest_snapshot.tick_index));return
  if host.latest_snapshot.tick_index!=target:bail("step overrun");return
  var current:=await capture()
  if current.size()!=initial.size():bail("capture sample");return
  rows.append(sample(current));print("CASSETTE_SAMPLE ",JSON.stringify(rows.back()))
 if not wb.strata.load_document(Doc.read_named(label)) or not await ready():bail("reset ordinary load");return
 var reset:=await capture()
 var final:Dictionary=rows.back()
 var passed:bool=reset==initial and final.left_catch_paste>0 and final.left_catch_water>0 and final.right_board==40 and final.right_paste==0 and final.right_water==0
 var result:={"passed":passed,"samples":rows,"initial_and_reset_sha256":sha(initial),"reset_equal":reset==initial,"full_saved_play_sha256":meta.sha256,"actors":actors.size(),"edits":edits.size(),"rear_count":doc.planes[1].rectangles.size()+doc.planes[2].rectangles.size()}
 var f:=FileAccess.open(out.path_join("gallery.json"),FileAccess.WRITE)
 f.store_string(JSON.stringify(result,"  "))
 f.close()
 print("CASSETTE_RESULT ",JSON.stringify(result))
 quit(0 if passed else 3)
