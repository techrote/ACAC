# Triage Foundry Drifter berth witness, 24 Dec 21:20 UK.
# Requires the existing archived Clasp Wide City project and the exact Play input below.
# CLASP_WIDE_DATA is read-only input; CLASP_WIDE_PROOF is a fresh isolated output directory.
# Clear other CLASP_* overrides; use CLASP_SEAM_SPAWN=5551,300 and run --headless in an isolated profile.
# Play and six actor roster unchanged except test starts. Workbench pilot selection is not boarding.
# Flight returned within the low berth envelope; no touchdown, dismount, visual or human claim.
# Native DevRig proof: {"accepted":645,"acrobat":[5551,300],"actors":6,"bounds":[5556.8046875,281.897613525391,5591.66943359375,301.95166015625],"extent":[8192,512],"input":"scripted normal Workbench roster and action gateway; not physical mounting","passed":true,"play_sha":"9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a","reached":[[0,86,5581.83935546875,285.626556396484,11.3206777572632],[1,153,5559.8603515625,282.253051757813,17.2763557434082],[2,246,5586.78173828125,286.381256103516,20.9955081939697],[3,302,5590.6884765625,295.283813476563,9.55421924591064]],"start":[5590,300],"stop":[5590.6884765625,295.283813476563],"stop_velocity":[-2.8433563709259,9.12131690979004],"targets":[[5582,283],[5558,283],[5588,287],[5590,298]]}

extends "res://scripts/clasp_wide_city_v3.gd"
class RouteHost extends "res://scripts/main.gd":
	var push := false
	var command:=Vector2.ZERO
	var drive_sign := 1.0
	var accepted := 0
	var jump := false
	var bullet := false
	var brake := false
	func _publish_workbench_keyboard() -> void:
		if not push or paused or physical_actor_session == null or shared_workbench == null: return
		if physical_actor_session.submit_workbench_action(shared_workbench.pilot_id(),{"move":command,"aim":Vector2(-0.20,-1.0).normalized() if bullet else Vector2.RIGHT*drive_sign,"effort":1.0,"trim":0.0,"primary":jump,"secondary":bullet,"auxiliary":brake},{"q":false,"e":false,"s":false,"boost":false},false):
			accepted+=1


func run() -> void:
	OS.set_environment("CYBERSAND_PALETTE_MATERIAL_DOMAIN","off")
	root.size=Vector2i(1440,900)
	out=OS.get_environment("CLASP_WIDE_PROOF")
	var data_path:=OS.get_environment("CLASP_WIDE_DATA")
	if data_path.is_empty(): data_path="res://clasp_wide"
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	host.set_script(RouteHost)
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	if not await ready(): bail("initial ready");return
	var raw:=FileAccess.get_file_as_bytes(data_path.path_join("wide-play.u16"))
	var meta: Variant=JSON.parse_string(FileAccess.get_file_as_string(data_path.path_join("wide-play.json")))
	if raw.size()!=ZONE.x*ZONE.y*2 or not meta is Dictionary: bail("unverified wide bytes");return
	var marks := HashingContext.new()
	marks.start(HashingContext.HASH_SHA256)
	marks.update(raw)
	if marks.finish().hex_encode()!=str(meta.sha256): bail("Play SHA");return
	var setup:Dictionary=meta.setup
	var saved_six: Array=setup.actors.duplicate(true)
	setup.actors=[]
	for spec: Array in [["pixeltank_scout",244,294],["pxf_wisp",410,64],["pixelboat_motor",3560,316]]:
		setup.actors.append(Setup.instance(spec[0],setup.actors.size()+1,Vector2(spec[1],spec[2])))
	var spawn_override:=OS.get_environment("CLASP_SEAM_SPAWN").split(",",false)
	saved_six[0].spawn=[5056.0,301.0]
	if spawn_override.size()==2:
		saved_six[0].spawn=[spawn_override[0].to_float(),spawn_override[1].to_float()]
	saved_six[1].spawn=[5590.0,300.0]
	setup.actors.append_array(saved_six)
	var start_rects:Array=[]
	Map._clasp_foundation(start_rects)
	Map._clasp(start_rects)
	for spot: Array in start_rects:
		var limit:=mini(4460,int(spot[0])+int(spot[2]))
		if int(spot[0])<limit: setup.edits.append([spot[0],spot[1],limit-int(spot[0]),spot[3],spot[4]])
	# Dry transition from the main basin to the preserved donor rooms.
	if OS.get_environment("CLASP_SEAM_ENTRANCE")=="1":
		setup.edits.append_array([[4320,327,138,7,62]])
	else:
		setup.edits.append_array([[4320,327,313,7,62],[4458,334,174,6,50],[4640,321,53,6,62],[4630,324,20,7,62]])
	setup[Setup.FINISH_REGION]=[342,268,32,52]
	if OS.get_environment("CLASP_WIDE_CANDIDATE")=="1":
		for i in range(61):
			var y := 299+int(float(i)/3.0)
			if y<319: setup.edits.append([5318+i,y,1,319-y,62])
	var base:= {"schema":1,"extent":ZONE,"cells":raw,"sha256":meta.sha256}
	if not wb.apply(setup,false,0,false,false,{},base) or not await ready():
		bail("Wide Play refused: "+wb.message);return
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6:
		bail("Wide Play ownership or actor roster");return
	# Pilot handoff is a Workbench roster selection, not a physical mounting action.
	if not wb.pilot_instance(4) or wb.pilot_id()!=4: bail("Acrobat selection");return
	var observer:Dictionary=wb.body_state(4)
	if observer.is_empty(): bail("Acrobat state missing");return
	if not wb.pilot_instance(5) or wb.pilot_id()!=5: bail("Drifter selection");return
	if not await ready(): bail("Drifter not ready");return
	var start:Dictionary=wb.body_state(5)
	if start.is_empty(): bail("Drifter state missing");return
	var points:Array=[Vector2(5582,283),Vector2(5558,283),Vector2(5588,287),Vector2(5590,298)]
	var gate:int=0
	var stable:int=0
	var by_gate:Array=[]
	var trace:Array=[]
	var bounds:Rect2=Rect2(start.position,Vector2.ZERO)
	var elapsed:int=0
	var origin:int=int(host.physical_actor_session.tick)
	var previous:int=-1
	var deadline:int=Time.get_ticks_msec()+95000
	host.push=true
	if not wb.toggle_pause(): bail("resume refused");return
	while Time.get_ticks_msec()<deadline and elapsed<620 and gate<points.size():
		await process_frame
		elapsed=int(host.physical_actor_session.tick)-origin
		if elapsed==previous: continue
		previous=elapsed
		var pose:Dictionary=wb.body_state(5)
		if pose.is_empty(): continue
		var p:Vector2=pose.position
		var v:Vector2=pose.linear_velocity
		var target:Vector2=points[gate]
		bounds=bounds.expand(p)
		if elapsed%6==0: trace.append([elapsed,p.x,p.y,v.x,v.y,gate])
		host.command=((target-p)*0.07-v*0.016).limit_length(1.0)
		if p.distance_to(target)<3.8 and v.length()<25.0:
			stable+=1
			if stable>=6:
				by_gate.append([gate,elapsed,p.x,p.y,v.length()])
				gate+=1
				stable=0
		else: stable=0
		if p.x>5615 or p.x<5510 or p.y>355 or p.y<250: break
	host.push=false
	if not host.paused: wb.toggle_pause()
	var finish:Dictionary=wb.body_state(5)
	var success:bool=gate==points.size() and host.accepted>0
	var receipt={"passed":success,"play_sha":meta.sha256,"extent":[8192,512],"actors":wb.applied.actors.size(),
		"input":"scripted normal Workbench roster and action gateway; not physical mounting",
		"acrobat":[observer.position.x,observer.position.y],"start":[start.position.x,start.position.y],
		"targets":points.map(func(q:Vector2)->Array:return [q.x,q.y]),"reached":by_gate,
		"trace":trace,"accepted":host.accepted,"stop":[finish.position.x,finish.position.y],
		"stop_velocity":[finish.linear_velocity.x,finish.linear_velocity.y],
		"bounds":[bounds.position.x,bounds.position.y,bounds.end.x,bounds.end.y]}
	var f:=FileAccess.open(out.path_join("flyer.json"),FileAccess.WRITE)
	if f==null: bail("receipt not saved");return
	f.store_string(JSON.stringify(receipt,"  ")+"\n")
	f.close()
	print("BERTH_FLYER ",JSON.stringify({"passed":success,"targets":by_gate,"accepted":host.accepted}))
	quit(0 if success else 3)

