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
	var lower_witness:=OS.get_environment("CROSSOVER_FOOT")=="1"
	saved_six[0].spawn=[6418.0,314.0] if lower_witness else [5960.0,313.0]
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
	saved_six[1].spawn=delta.staging.drifter_bay if lower_witness else [6425.0,302.0]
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
	if not wb.pilot_instance(4 if lower_witness else 5):bail("crossover pilot not selected");return
	if lower_witness:
		await cross_foot(applied_sha)
		return
	wb.set_camera(0)
	wb._set_view(Vector2(6410,139),Vector2i(467,214))
	if manual:
		if not wb.toggle_pause():bail("native manual resume");return
		print("CROSSOVER_MANUAL ",applied_sha)
		return
	if render and not await snap_valid("00-east-service-crossover"):return
	if render and OS.get_environment("CROSSOVER_STATIC")=="1":quit(0);return
	var start:Dictionary=wb.body_state(5)
	var aims:Array=[Vector2(6510,297),Vector2(6510,207),Vector2(6591,208),Vector2(6719,208),Vector2(6813,207),Vector2(6813,298),Vector2(6719,298),Vector2(6580,298),Vector2(6508,298),Vector2(6426,302)]
	var run:=await fly(aims,render)
	var full:Dictionary={"passed":run.get("passed",false),"play_sha":applied_sha,"start":[start.position.x,start.position.y],"actor":5,"actors":wb.applied.actors.size(),"ordinary_inputs":host.accepted,"result":run,"rendered":render}
	print("EAST_CROSSOVER_RESULT ",JSON.stringify(full))
	var file:=FileAccess.open(out.path_join("crossover.json"),FileAccess.WRITE)
	if file==null:bail("cannot write crossover receipt");return
	file.store_string(JSON.stringify(full,"  "))
	file.close()
	quit(0 if full.passed else 3)

func snap_valid(label:String)->bool:
	var img:Image=await snap(label)
	if img.is_empty():bail("framebuffer "+label);return false
	return true

func fly(aims:Array, render:bool)->Dictionary:
	var g:=0
	var steady:=0
	var rows:Array=[]
	var tbase:int=host.physical_actor_session.tick
	var last:=-1
	var end:=Time.get_ticks_msec()+210000
	var pos:=Vector2.ZERO
	var y_min:=10000.0
	var y_max:=-10000.0
	host.push=true
	if not wb.toggle_pause():return {}
	while g<aims.size() and Time.get_ticks_msec()<end:
		await process_frame
		var t:int=host.physical_actor_session.tick-tbase
		if t==last:continue
		last=t
		if t>1650:break
		var state:Dictionary=wb.body_state(5)
		if state.is_empty():continue
		pos=state.position
		var vel:Vector2=state.linear_velocity
		y_min=minf(y_min,pos.y)
		y_max=maxf(y_max,pos.y)
		var aim:Vector2=aims[g]
		host.command=((aim-pos)*0.072-vel*0.022).limit_length(1.0)
		steady=steady+1 if pos.distance_to(aim)<7.0 and vel.length()<23.0 else 0
		if steady>=3:
			rows.append([g,t,pos.x,pos.y,vel.length()])
			print("CROSSOVER_MARK ",rows[-1])
			if render and g in [2,5,9] and not await snap_valid("loop-%02d"%g):return {}
			g+=1
			steady=0
		if t%120==0: print("CROSSOVER_TICK ",[t,g,pos,vel])
	host.push=false
	host.command=Vector2.ZERO
	if not host.paused and (not wb.toggle_pause() or not await ready()):return {}
	return {"passed":g==aims.size() and y_min<215.0 and y_max<316.0,"positions":rows,"end":[pos.x,pos.y],"min_y":y_min,"max_y":y_max,"ticks":last}

func cross_foot(sha:String)->void:
	var phase:=0
	var at:int=host.physical_actor_session.tick
	var last:=-1
	var start:Dictionary=wb.body_state(4)
	var end:=Time.get_ticks_msec()+95000
	var settled:=0
	var sweep:Array=[]
	var pulse:=-100
	var hops:Array=[]
	host.push=true
	if not wb.toggle_pause():bail("lower resume refused");return
	while phase<2 and Time.get_ticks_msec()<end:
		await process_frame
		var t:=int(host.physical_actor_session.tick)-at
		if t==last:continue
		last=t
		if t>620:break
		var state:Dictionary=wb.body_state(4)
		if state.is_empty():continue
		var pos:Vector2=state.position
		var v:Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		var supported:bool=v.get("grounded",false)
		host.drive_sign=1.0 if phase==0 else -1.0
		host.command=Vector2.RIGHT*host.drive_sign
		var vel:Vector2=state.linear_velocity
		settled=settled+1 if supported and absf(vel.x)<5.0 else 0
		if settled>=22 and t-pulse>60:
			pulse=t
			hops.append([t,pos.x,pos.y,phase])
		host.jump=t-pulse<4
		if supported and (pos.x>=6550.0 if phase==0 else pos.x<=6418.0):
			sweep.append([t,pos.x,pos.y])
			phase+=1
		if t%75==0:print("CROSSOVER_FOOT_TICK ",[t,phase,pos,vel])
	host.push=false
	host.jump=false
	if not host.paused and (not wb.toggle_pause() or not await ready()):bail("lower pause refused");return
	var row:Dictionary={"passed":phase==2,"actor":4,"actors":wb.applied.actors.size(),"play_sha":sha,"start":[start.position.x,start.position.y],"crossing":sweep,"hops":hops,"ordinary_inputs":host.accepted}
	var f:=FileAccess.open(out.path_join("crossover-foot.json"),FileAccess.WRITE)
	if f==null:bail("cannot write foot receipt");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	print("CROSSOVER_FOOT ",JSON.stringify(row))
	quit(0 if row.passed else 3)
