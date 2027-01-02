extends SceneTree
const Setup=preload("res://scripts/workbench_setup.gd")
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
	push_error("WIDE_OIL_SALT_FAIL "+message)
	quit(2)

func ready()->bool:
	var timeout:=Time.get_ticks_msec()+80000
	while Time.get_ticks_msec()<timeout:
		if is_instance_valid(wb) and host.latest_snapshot!=null and not wb.busy(true) and not wb.applied.is_empty() and host.paused and host.latest_snapshot.paused:return true
		await process_frame
	return false

func snap(label:String)->Image:
	for k:int in 5:await RenderingServer.frame_post_draw
	var img:=root.get_texture().get_image()
	if not out.is_empty() and not img.is_empty():img.save_png(out.path_join(label+".png"))
	return img

func run()->void:
	OS.set_environment("CYBERSAND_PALETTE_MATERIAL_DOMAIN","off")
	root.size=Vector2i(1440,900)
	out=OS.get_environment("CLASP_WIDE_PROOF")
	var fixture:=OS.get_environment("WIDE_FIXTURE")
	var render:=OS.get_environment("CLASP_RENDER")=="1"
	var candidate:=OS.get_environment("SUTURE_DECK_VARIANT")!="0"
	var name:=OS.get_environment("WIDE_ARM")
	if name.is_empty():name="candidate"
	var meta:Variant=JSON.parse_string(FileAccess.get_file_as_string(fixture.path_join(name+"-setup.json")))
	var raw:=FileAccess.get_file_as_bytes(fixture.path_join(name+".play"))
	if not meta is Dictionary or raw.size()!=ZONE.x*ZONE.y*3:bail("bad exact input");return
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	if hh.finish().hex_encode()!=meta.sha256:bail("wrong material hash");return
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	if not await ready():bail("initial ready");return
	var setup:Dictionary=meta.starting_setup
	var old_policy:Array=setup.liquid_policy.duplicate()
	var old_edits:Array=setup.edits.duplicate(true)
	var decoded:=Setup.decode_start(setup)
	if not decoded.is_empty():bail("official migration refused "+decoded);return
	var same:bool=setup.liquid_policy.size()==old_policy.size() and setup.edits.size()==old_edits.size()
	for i:int in range(old_policy.size()):
		if i<3 or i>=19:same=same and int(setup.liquid_policy[i])==int(old_policy[i])
	for i:int in range(old_edits.size()):
		for j:int in range(old_edits[i].size()):same=same and int(setup.edits[i][j])==int(old_edits[i][j])
	if not same:bail("unexpected migration numeric changes "+str(setup.edits[0])+" vs "+str(old_edits[0]));return
	print("OFFICIAL_MIGRATION ", JSON.stringify({"old_policy":old_policy,"renewed_policy":setup.liquid_policy,"edits_exact":true}))
	setup=Setup.canonical_start(setup)
	# Witness-only start on original lower ramp; shipped setup has original spawns.
	setup.actors[3].spawn=[5690.0,338.0]
	var baseline:={"schema":2,"extent":ZONE,"cells":raw,"sha256":meta.sha256}
	if not wb.apply(setup,false,0,false,false,{},baseline) or not await ready():bail("Wide Play refused: "+wb.message);return
	var install_deadline:=Time.get_ticks_msec()+80000
	while Time.get_ticks_msec()<install_deadline and (Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6):await process_frame
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6:bail("Wide Play roster "+str(Setup.extent_of(wb.applied))+" actors="+str(wb.applied.actors.size())+" "+wb.message);return
	wb.workspace_layout.apply_preset("Studio")
	wb.set_camera(0)
	wb._set_view(Vector2(5790,300),Vector2i(360,180))
	var result:=await route()
	var row:={"read":result,"passed":result.get("passed",false),"play_sha":meta.sha256,"actors":wb.applied.actors.size(),"render":render}
	print("WIDE_OIL_SALT_RESULT ",JSON.stringify(row))
	var f:=FileAccess.open(out.path_join("gallery.json"),FileAccess.WRITE)
	if f==null:bail("receipt path");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	quit(0 if row.passed else 3)
func route()->Dictionary:
	if not wb.pilot_instance(4):return {"passed":false,"pilot":wb.message}
	var phase:=0
	var trace:Array=[]
	var marks:Array=[]
	var t0:int=host.physical_actor_session.tick
	var last:=-1
	var start:Vector2=wb.body_state(4).get("position",Vector2.ZERO)
	var pos:=start
	var dead:=Time.get_ticks_msec()+160000
	var launch_at:=-100
	var second_at:=-100
	host.active=true
	if not wb.toggle_pause():return {}
	while phase<4 and Time.get_ticks_msec()<dead:
		await process_frame
		var t:int=host.physical_actor_session.tick-t0
		if t==last:continue
		last=t
		if t>1100:break
		var body:Dictionary=wb.body_state(4)
		if body.is_empty():continue
		pos=body.position
		var obs:Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		var grounded:bool=obs.get("grounded",false)
		var velocity:Vector2=body.linear_velocity
		if t%5==0:trace.append([t,phase,pos.x,pos.y,velocity.x,velocity.y,grounded,host.jump])
		if t%30==0:print("ROUTE ",trace[-1])
		if phase==0 and grounded and pos.x>5960 and pos.y>306:
			marks.append(["existing lower ramp east landing",t,pos.x,pos.y]);phase=1;host.signx=-1.0
		if phase==1 and grounded and pos.x<5959 and pos.x>5938 and velocity.x<0:
			launch_at=t;phase=2;marks.append(["jump approach",t,pos.x,pos.y])
		if phase==2:
			host.jump=(t-launch_at)<4 or (t-launch_at>=16 and t-launch_at<20)
			if grounded and pos.x<5895 and pos.y<298:
				marks.append(["upper route grounded",t,pos.x,pos.y]);phase=3;host.jump=false
		if phase==3 and pos.x<5710 and grounded and pos.y>320:
			marks.append(["rejoined lower ramp west",t,pos.x,pos.y]);phase=4
		if pos.y>470 or pos.x<5600 or pos.x>6010:break
	host.active=false;host.jump=false
	if not host.paused and (not wb.toggle_pause() or not await ready()):return {}
	return {"passed":phase==4,"phase":phase,"start":[start.x,start.y],"end":[pos.x,pos.y],"marks":marks,"trace":trace,"accepted":host.accepted,"ticks":last}

