extends SceneTree
const Setup=preload("res://scripts/workbench_setup.gd")
const Doc=preload("res://scripts/depth/workbench_layer_document.gd")
const ZONE:=Vector2i(8192,512)
class RouteHost extends "res://scripts/main.gd":
	var active:=false
	var signx:=1.0
	var jump:=false
	var accepted:=0
	func _publish_workbench_keyboard()->void:
		if not active or paused or physical_actor_session==null or shared_workbench==null:return
		var action:Dictionary={"move":Vector2(signx,0),"aim":Vector2(signx,-0.6),"effort":1.0,"primary":jump,"secondary":false,"auxiliary":false}
		if physical_actor_session.submit_workbench_action(shared_workbench.pilot_id(),action,{"q":false,"e":false,"s":false,"boost":false},false):accepted+=1
var host:Control
var wb:Control
var out:String

func _initialize()->void:
	run.call_deferred()

func bail(message:String)->void:
	push_error("WIDE_TRANSITION_FAIL "+message)
	quit(2)

func ready()->bool:
	var timeout:=Time.get_ticks_msec()+120000
	while Time.get_ticks_msec()<timeout:
		if is_instance_valid(wb) and host.latest_snapshot!=null and not wb.busy(true) and not wb.applied.is_empty() and host.paused and host.latest_snapshot.paused:return true
		await process_frame
	return false

func snap(label:String)->void:
	for k:int in 5:await RenderingServer.frame_post_draw
	var img:=root.get_texture().get_image()
	if not out.is_empty() and not img.is_empty():img.save_png(out.path_join(label+".png"))

func run()->void:
	OS.set_environment("CYBERSAND_PALETTE_MATERIAL_DOMAIN","off")
	root.size=Vector2i(1440,900)
	out=OS.get_environment("CLASP_WIDE_PROOF")
	var fixture:=OS.get_environment("WIDE_FIXTURE")
	var render:=OS.get_environment("CLASP_RENDER")=="1"
	var name:=OS.get_environment("WIDE_ARM")
	var upper:=OS.get_environment("WIDE_ROUTE")=="upper"
	var meta:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(fixture.path_join(name+"-setup.json")))
	var recipe:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("WIDE_RECIPE")))
	var raw:=FileAccess.get_file_as_bytes(fixture.path_join(name+".play"))
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	if raw.size()!=ZONE.x*ZONE.y*3 or hh.finish().hex_encode()!=meta.sha256 :bail("exact play mismatch");return
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	if not await ready():bail("initial ready");return
	var setup:Dictionary=meta.starting_setup
	var edits:Array=setup.edits.duplicate(true)
	var actors:Array=setup.actors.duplicate(true)
	var decoded:=Setup.decode_start(setup)
	if not decoded.is_empty():bail("migration "+decoded);return
	setup=Setup.canonical_start(setup)
	for i:int in edits.size():edits[i]=Array(PackedInt32Array(edits[i]))
	for actor:Dictionary in actors:Setup.canonical_actor_numbers(actor)
	if setup.edits!=edits or setup.actors!=actors:bail("migration unexpectedly changed setup identities");return
	var baseline:={"schema":2,"extent":ZONE,"cells":raw,"sha256":meta.sha256}
	var doc:=Doc.default_document(ZONE)
	doc.presentation.merge(recipe.presentation,true)
	doc.planes[1].depth=0.08
	doc.planes[2].depth=0.18
	doc.planes[1].rectangles=recipe.scripted_rectangles
	doc.planes[2].rectangles=recipe.effects_rectangles
	# The ordinary saved start contains the 6 original actors, not the local witness spawn.
	var save_error:=Doc.write_named("Wide-East-AltitudeBypass",setup,{},baseline,doc)
	if not save_error.is_empty():bail("save "+save_error);return
	var saved:=Doc.read_named("Wide-East-AltitudeBypass")
	if not saved.has_all(["setup","baseline","document"]):bail("reopen "+str(saved.get("error","missing")));return
	if saved.baseline.sha256!=meta.sha256 or saved.setup.actors!=actors or saved.setup.edits!=edits or saved.document.planes[1].rectangles!=Doc.canonical(doc).planes[1].rectangles or saved.document.planes[2].rectangles!=Doc.canonical(doc).planes[2].rectangles:bail("persisted data mismatch");return
	# A localized actor movement proof is not an authored spawn modification.
	saved.setup.actors[3].spawn=[7040.0,310.0]
	if not wb.ensure_strata().load_document(saved) or not await ready():bail("layer admission "+wb.message);return
	var deadline:=Time.get_ticks_msec()+120000
	while Time.get_ticks_msec()<deadline and (Setup.extent_of(wb.applied)!=ZONE or not wb.strata.has_document() or not wb.strata.enabled()):await process_frame
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6 or not wb.strata.enabled():bail("layer adoption "+wb.message);return
	wb.workspace_layout.apply_preset("Studio")
	wb.set_camera(0)
	wb._set_view(Vector2(7510,270),Vector2i(340,150))
	if render:
		await snap("transition")
		print("WIDE_TRANSITION_STATIC_CAPTURE ",JSON.stringify({"arm":name,"play_sha":meta.sha256}))
		quit(0)
		return
	if not wb.pilot_instance(4):bail("pilot "+wb.message);return
	var phase:=0
	var trace:Array=[]
	var marks:Array=[]
	var t0:int=host.physical_actor_session.tick
	var last:=-1
	var start:Vector2=wb.body_state(4).get("position",Vector2.ZERO)
	var pos:=start
	var launch_at:=-100
	deadline=Time.get_ticks_msec()+240000
	host.active=true
	if not wb.toggle_pause():bail("start");return
	while phase<(5 if upper else 3) and Time.get_ticks_msec()<deadline:
		await process_frame
		var t:int=host.physical_actor_session.tick-t0
		if t==last:continue
		last=t
		if t>1500:break
		var body:Dictionary=wb.body_state(4)
		if body.is_empty():continue
		pos=body.position
		var obs:Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		var grounded:bool=obs.get("grounded",false)
		var velocity:Vector2=body.linear_velocity
		if t%5==0:trace.append([t,phase,pos.x,pos.y,velocity.x,velocity.y,grounded,host.jump])
		if t%30==0:print("TRANSITION_ROUTE ",t," ",phase," ",pos," ",velocity," grounded=",grounded)
		if not upper:
			if phase==0 and pos.x>7548 and grounded and pos.y<325:
				marks.append(["west shoulder",t,pos.x,pos.y]);phase=1
			elif phase==1 and pos.x>7640 and grounded and pos.y>345:
				marks.append(["lower service ramp",t,pos.x,pos.y]);phase=2;host.signx=-1.0
			elif phase==2 and pos.x<7548 and grounded and pos.y<325:
				marks.append(["returned lower route",t,pos.x,pos.y]);phase=3
			if pos.y>390 or pos.x<7000 or pos.x>7670:break
			continue
		if phase==0:
			if pos.x>7548 and grounded and pos.y>306 and pos.y<325:
				marks.append(["west shoulder",t,pos.x,pos.y]);phase=1;launch_at=t
		elif phase==1:
			host.signx=1.0;host.jump=(t-launch_at)<12
			if pos.x>7605 and grounded and pos.y>310 and pos.y<323:
				marks.append(["catwalk landing",t,pos.x,pos.y]);phase=2;host.jump=false
			if pos.y>333:break
		elif phase==2:
			host.signx=1.0;host.jump=false
			if pos.x>7810 and grounded and pos.y>310 and pos.y<323:
				marks.append(["connected east service floor",t,pos.x,pos.y]);phase=3;host.signx=-1.0
		elif phase==3:
			host.signx=-1.0;host.jump=false
			if pos.x<7620 and grounded and pos.y>310 and pos.y<323:
				marks.append(["return launch",t,pos.x,pos.y]);phase=4;launch_at=t
		elif phase==4:
			host.signx=-1.0;host.jump=(t-launch_at)<12
			if pos.x<7548 and grounded and pos.y>305 and pos.y<323:
				marks.append(["returned west shoulder",t,pos.x,pos.y]);phase=5;host.jump=false
			if pos.y>335:break
		if pos.y>370 or pos.x<7000 or pos.x>7830:break

	host.active=false;host.jump=false
	if not host.paused and (not wb.toggle_pause() or not await ready()):bail("pause");return
	var row:Dictionary={"passed":phase==(5 if upper else 3),"phase":phase,"route":"upper" if upper else "lower","arm":name,"start":[start.x,start.y],"end":[pos.x,pos.y],"marks":marks,"trace":trace,"accepted":host.accepted,"ticks":last,"saved_actor_count":actors.size(),"saved_edit_count":edits.size(),"play_sha":meta.sha256,"rear_rectangles":doc.planes[1].rectangles.size()+doc.planes[2].rectangles.size(),"admission":wb.strata.scene_admission_metrics()}
	print("WIDE_TRANSITION_RESULT ",JSON.stringify(row))
	var f:=FileAccess.open(out.path_join("gallery.json"),FileAccess.WRITE)
	if f==null:bail("receipt");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	quit(0 if row.passed else 3)



