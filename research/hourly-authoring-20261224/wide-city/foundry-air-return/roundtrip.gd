extends "res://scripts/clasp_wide_city_v3.gd"
class RouteHost extends "res://scripts/main.gd":
	var push := false
	var drive_sign := 1.0
	var command := Vector2.ZERO
	var accepted := 0
	var jump := false
	var bullet := false
	var brake := false
	func _publish_workbench_keyboard() -> void:
		if OS.get_environment("SUTURE_MANUAL")=="1":
			super._publish_workbench_keyboard()
			return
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
	saved_six[0].spawn=[6018.0,313.0]
	var delta: Variant=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SUTURE_DECK_RECIPE")))
	var candidate:=OS.get_environment("SUTURE_DECK_VARIANT")!="0"
	var applied_sha:=str(meta.sha256)
	if not candidate:
		delta=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SUTURE_STOCK_RECIPE")))
	if not delta is Dictionary or delta.baseline_sha256!=meta.sha256: bail("wrong recipe");return
	for r: Array in delta.rects:
		for y in range(int(r[1]),int(r[1]+r[3])):
			for x in range(int(r[0]),int(r[0]+r[2])):
				raw.encode_u16((y*ZONE.x+x)*2,int(r[4]))
	var new_hash:=HashingContext.new()
	new_hash.start(HashingContext.HASH_SHA256)
	new_hash.update(raw)
	applied_sha=new_hash.finish().hex_encode()
	if applied_sha!=delta.variant_sha256: bail("variant content differs");return
	saved_six[1].spawn=delta.staging.drifter_bay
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
	var base:= {"schema":1,"extent":ZONE,"cells":raw,"sha256":applied_sha}
	if not wb.apply(setup,false,0,false,false,{},base) or not await ready():
		bail("Wide Play refused: "+wb.message);return
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6:
		bail("Wide Play ownership or actor roster");return
	var render:=OS.get_environment("CLASP_RENDER")=="1"
	var static_only:=OS.get_environment("CLASP_STATIC")=="1"
	var decorated:=OS.get_environment("CLASP_WIDE_CANDIDATE")=="1"
	var band_doc: Variant=JSON.parse_string(FileAccess.get_file_as_string(data_path.path_join("wide-room-band-candidate.json" if decorated else "wide-room-band.json")))
	var manual:=OS.get_environment("SUTURE_MANUAL")=="1"
	var present:=render or manual or OS.get_environment("CLASP_REAR_PARITY")=="1"
	if present and (not band_doc is Dictionary or not mount_band(band_doc)): bail("native decorative band");return
	if present:
		var east: Variant=JSON.parse_string(FileAccess.get_file_as_string(data_path.path_join("wide-east-rear-candidate.json" if decorated else "wide-east-rear.json")))
		var alias: Variant=host.world_shader
		if not east is Dictionary or not mount_tile(east) or host.world_shader!=alias:
			bail("rear-only tile route attachment");return
	wb.workspace_layout.apply_preset("Studio")
	if not wb.pilot_instance(5): bail("pilot not Drifter");return
	wb.set_camera(0)
	wb._set_view(Vector2(5980,210),Vector2i(700,190))
	if manual:
		if not wb.toggle_pause(): bail("native resume");return
		print("SUTURE_MANUAL_READY ",applied_sha)
		return
	if render and not await snap_valid("00-east-flight-bay"): return
	var initial: Dictionary=wb.body_state(5)
	if initial.is_empty(): bail("missing pilot");return
	var marks0: Array=[Vector2(6530,254),Vector2(6443,246),Vector2(6398,251),Vector2(6336,260),Vector2(6270,254),Vector2(6160,249),Vector2(6075,254),Vector2(6033,266)]
	var cross: Array=[]
	var g: int=0
	var t0: int=int(host.physical_actor_session.tick)
	var last: int=-1
	var dwell: int=0
	var pmin:=Vector2(INF,INF)
	var pmax:=Vector2(-INF,-INF)
	var deadline:=Time.get_ticks_msec()+175000
	host.push=true
	if not wb.toggle_pause(): bail("resume refused");return
	while g<marks0.size() and Time.get_ticks_msec()<deadline:
		await process_frame
		var t:int=int(host.physical_actor_session.tick)-t0
		if t==last: continue
		last=t
		if t>2300: break
		var pose: Dictionary=wb.body_state(5)
		if pose.is_empty(): continue
		var p0: Vector2=pose.position
		var v0: Vector2=pose.linear_velocity
		var aim: Vector2=marks0[g]
		pmin=pmin.min(p0)
		pmax=pmax.max(p0)
		host.command=((aim-p0)*0.07-v0*0.016).limit_length(1.0)
		if t%120==0: print("FLY_TICK ",[t,g,p0,v0])
		if p0.distance_to(aim)<(3.8 if g==7 else 5.5) and v0.length()<(9.0 if g==7 else 30.0):
			dwell+=1
		else: dwell=0
		if dwell>=(10 if g==7 else 3):
			cross.append([g,t,p0.x,p0.y,v0.length()])
			print("FLY_GATE ",cross[-1])
			if render and g==4:
				wb._set_view(Vector2(6200,211),Vector2i(360,130))
				if not await snap_valid("01-under-transfer-beam"): return
			g+=1
			dwell=0
		if p0.y<209 or p0.y>300: break
	host.push=false
	if not host.paused: wb.toggle_pause()
	if render:
		wb._set_view(Vector2(5985,217),Vector2i(270,125))
		if not await snap_valid("02-west-service-bay"): return
	var r0 := {"passed":g==marks0.size(),"marks":cross,"accepted":host.accepted, "pilot":5,
		"actors":wb.applied.actors.size(),"play_sha":applied_sha,"start":str(initial.position),
		"final":str(wb.body_state(5).position),"bounds":[pmin.x,pmin.y,pmax.x,pmax.y]}
	print("FOUNDRY_AIR ",JSON.stringify(r0))
	var f:=FileAccess.open(out.path_join("flight.json"),FileAccess.WRITE)
	if f==null: bail("failed receipt");return
	f.store_string(JSON.stringify(r0,"  "))
	f.close()
	quit(0 if g==marks0.size() else 3)

func snap_valid(label: String)->bool:
	var image: Image=await snap(label)
	if image.is_empty(): bail("framebuffer not available "+label);return false
	return true
