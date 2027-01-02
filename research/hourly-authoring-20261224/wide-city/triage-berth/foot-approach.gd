extends "res://scripts/clasp_wide_city_v3.gd"
class RouteHost extends "res://scripts/main.gd":
	var push := false
	var drive_sign := 1.0
	var accepted := 0
	var jump := false
	var bullet := false
	var brake := false
	func _publish_workbench_keyboard() -> void:
		if not push or paused or physical_actor_session == null or shared_workbench == null: return
		if physical_actor_session.submit_workbench_action(shared_workbench.pilot_id(),{"move":Vector2.RIGHT*drive_sign,"aim":Vector2(-0.20,-1.0).normalized() if bullet else Vector2.RIGHT*drive_sign,"effort":1.0,"trim":0.0,"primary":jump,"secondary":bullet,"auxiliary":brake},{"q":false,"e":false,"s":false,"boost":false},false):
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
	var render:=OS.get_environment("CLASP_RENDER")=="1"
	var static_only:=OS.get_environment("CLASP_STATIC")=="1"
	var candidate:=OS.get_environment("CLASP_WIDE_CANDIDATE")=="1"
	var band_doc: Variant=JSON.parse_string(FileAccess.get_file_as_string(data_path.path_join("wide-room-band-candidate.json" if candidate else "wide-room-band.json")))
	var present:=render or OS.get_environment("CLASP_REAR_PARITY")=="1"
	if present and (not band_doc is Dictionary or not mount_band(band_doc)): bail("native decorative band");return
	if present:
		var east: Variant=JSON.parse_string(FileAccess.get_file_as_string(data_path.path_join("wide-east-rear-candidate.json" if candidate else "wide-east-rear.json")))
		var alias: Variant=host.world_shader
		if not east is Dictionary or not mount_tile(east) or host.world_shader!=alias:
			bail("rear-only tile route attachment");return
	wb.workspace_layout.apply_preset("Studio")
	if not wb.pilot_instance(4): bail("pilot not Acrobat");return
	wb.set_camera(0)
	var xy:=Vector2(5930.0,110.0)
	var cover:=Vector2i(740,400)
	var view:=OS.get_environment("CLASP_SHOT").split(",",false)
	if view.size()==4:
		xy=Vector2(view[0].to_float(),view[1].to_float())
		cover=Vector2i(view[2].to_int(),view[3].to_int())
	wb._set_view(xy,cover)
	if render and not await snap_valid("00-approach-decor"): return
	if render: toggle_band()
	if render and not await snap_valid("01-approach-play-only"): return
	if static_only:
		print("WIDE_STATIC ",meta.sha256)
		quit(0)
		return
	if render: toggle_band()
	var start: Dictionary=wb.body_state(4)
	if start.is_empty(): bail("no Acrobat initial state");return

	var west_arm := OS.get_environment("CLASP_EAST_WEST")=="1"
	var target: Array = [6580,6539,6517,6455,6355,6325,6315,6280,6235,6205,6180,6045] if west_arm else [5306,5325,5348,5370,5415,5450,5505,5540,5560]
	var rows: Array=[]
	var support: Array=[]
	var moves: Array=[]
	var trace: Array=[]
	var capture: Array=[]
	var tbase:=int(host.physical_actor_session.tick)
	var last_tick:=-1
	var deadline:=Time.get_ticks_msec()+180000
	var furthest:float=start.position.x
	var min_y:float=start.position.y
	var max_y:float=start.position.y
	var landed:=-1
	var stop_samples:=0
	var stopped: Array=[]
	host.push=true
	host.drive_sign=-1.0 if west_arm else 1.0
	if not wb.toggle_pause(): bail("native resume");return
	while Time.get_ticks_msec()<deadline and int(host.physical_actor_session.tick)<tbase+320:
		await process_frame
		var t:=int(host.physical_actor_session.tick)-tbase
		if t==last_tick: continue
		last_tick=t
		var pose: Dictionary=wb.body_state(4)
		var v: Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		if pose.is_empty(): continue
		var pt:Vector2=pose.position
		var vel:Vector2=pose.linear_velocity
		var grounded:bool=v.get("grounded",false)
		if t%2==0: trace.append([t,pt.x,pt.y,vel.x,vel.y,grounded,host.drive_sign])
		furthest=minf(pt.x,furthest) if west_arm else maxf(pt.x,furthest)
		min_y=minf(min_y,pt.y)
		max_y=maxf(max_y,pt.y)
		if grounded:
			support.append([t,pt.x,pt.y])
			while rows.size()<target.size() and (pt.x<=float(target[rows.size()]) if host.drive_sign<0 else pt.x>=float(target[rows.size()])):
				if false and not west_arm and rows.size()==6 and stopped.is_empty(): break
				rows.append([target[rows.size()],t,pt.x,pt.y]);print("ADVANCE ",rows[-1])
			if false and not west_arm and rows.size()==6 and stopped.is_empty() and pt.x>=6808 and absf(vel.x)<0.5:
				stop_samples+=1
				if stop_samples>=12:
					stopped=[t,pt.x,pt.y,vel.x,stop_samples]
					print("END_STOP ",stopped)
					host.drive_sign=-1.0
			if rows.size()==target.size() and landed<0:
				landed=t
				host.drive_sign=0
				host.brake=true
		if landed>=0 and t-landed>23: break
		if pt.y>365: break
	host.push=false
	if not host.paused: wb.toggle_pause()
	var ok:=rows.size()==target.size() and landed>=0 and max_y<335
	print("SERVICE_NATIVE ",[ok,stopped,landed,host.accepted])
	var until:=Time.get_ticks_msec()+15000
	while not host.latest_snapshot.paused and Time.get_ticks_msec()<until: await process_frame
	if not host.latest_snapshot.paused: bail("pause not confirmed after drive");return
	if render:
		wb._set_view(Vector2(5262.0,145.0),Vector2i(381,275))
		if not await snap_valid("02-return-decor"): return
		toggle_band()
		if not await snap_valid("03-return-play-only"): return
		toggle_band()
	var live_info:=measure_reactor()
	var receipt={"candidate":candidate,"play_actor":4,"input":"normal workbench action gateway, scripted held movement, not physical keyboard","end_stop":stopped,"live_reactor":live_info,"play_sha":meta.sha256,"extent":[8192,512],"actors":wb.applied.actors.size(),"start":str(start.position),"finish":str(wb.body_state(4).position),"bounds":[furthest,min_y,max_y],"nodes":rows,"support":support,"jumps":moves,"frames":capture,"trace":trace,"landed":landed,"accepted":host.accepted,"passed":ok}
	print("TRIAGE_OUTLET ",JSON.stringify({"acid_runtime":live_info,"bounds":receipt.bounds,"nodes":rows,"support":support,"jumps":moves,"landed":landed,"frames":capture.size(),"passed":ok}))
	var f:=FileAccess.open(out.path_join("outlet.json"),FileAccess.WRITE)
	if f==null: bail("receipt not saved");return
	f.store_string(JSON.stringify(receipt,"  "))
	f.close()
	quit(0 if ok else 3)

func snap_valid(label: String)->bool:
	var image: Image=await snap(label)
	if image.is_empty(): bail("framebuffer not available "+label);return false
	return true




func measure_reactor() -> Dictionary:
	if host.latest_snapshot==null: return {"available":false}
	var raw:PackedByteArray=host.latest_snapshot.cells
	if raw.size()!=ZONE.x*ZONE.y and raw.size()!=ZONE.x*ZONE.y*2: return {"available":false,"snapshot_bytes":raw.size()}
	var stride:=2 if raw.size()==ZONE.x*ZONE.y*2 else 1
	var result:Dictionary={"available":true,"stride":stride}
	for t: Array in [["reservoir",6196,120,6364,175],["hall",6160,180,6410,360],["catch",6206,360,6354,490]]:
		var tally:=0
		var glass:=0
		for y in range(t[2],t[4]):
			for x in range(t[1],t[3]):
				var q: int = (y*ZONE.x+x)*stride
				var m:int=raw.decode_u16(q) if stride==2 else raw[q]
				if m==12: tally+=1
				if m==35: glass+=1
		result[t[0]]={"acid":tally,"glass":glass}
	return result
