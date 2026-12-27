extends "res://scripts/clasp_wide_city_v3.gd"
class RouteHost extends "res://scripts/main.gd":
	var push := false
	var drive_sign := 1.0
	var accepted := 0
	var jump := false
	var bullet := false
	var brake := false
	func _publish_workbench_keyboard() -> void:
		if OS.get_environment("SUTURE_MANUAL")=="1":
			super._publish_workbench_keyboard()
			return
		if not push or paused or physical_actor_session == null or shared_workbench == null: return
		if physical_actor_session.submit_workbench_action(shared_workbench.pilot_id(),{"move":Vector2.RIGHT*drive_sign,"aim":Vector2(-0.20,-1.0).normalized() if bullet else Vector2.RIGHT*drive_sign,"effort":1.0,"trim":0.0,"primary":jump,"secondary":false,"auxiliary":false},{"q":false,"e":false,"s":false,"boost":false},false):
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
	saved_six[0].spawn=[3242.0,282.0]
	var delta: Variant=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SUTURE_DECK_RECIPE")))
	var candidate:=OS.get_environment("SUTURE_DECK_VARIANT")!="0"
	var applied_sha:=str(meta.sha256)
	if candidate:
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
		var limit:=mini(4447,int(spot[0])+int(spot[2]))
		if int(spot[0])<limit: setup.edits.append([spot[0],spot[1],limit-int(spot[0]),spot[3],spot[4]])
	# Dry transition from the main basin to the preserved donor rooms.
	if candidate:
		for i: int in range(start_rects.size()-1,-1,-1):
			var q: Array = start_rects[i]
			if int(q[0])>=3684 and int(q[0])<=3924 and int(q[1])>=280 and int(q[2])==7 and int(q[3])==3:
				setup.edits.erase(q)
			if (int(q[0]) in [3326,3350,3374] and int(q[2])==14 and int(q[3])==4) or (int(q[0]) in [3329,3353,3377] and int(q[2])==3 and int(q[3])==10):
				setup.edits.erase(q)
				setup.edits.append([int(q[0]),int(q[1])-30,int(q[2]),int(q[3]),int(q[4])])
		# Clear the soffit without opening the reaction bowl.
		setup.edits.append_array([[3897,294,7,3,0],[3942,305,26,5,0],[3942,298,26,5,62]])
		# Clear a continuous 29-cell walkway envelope below the retained switchgear.
		# Derive the rail datum from the actual transfer deck, not a second profile.
		for r: Array in delta.addition:
			if int(r[0])>=3240 and int(r[0])<3545 and int(r[2])==1 and int(r[3])==4 and int(r[4])==62:
				setup.edits.append([int(r[0]),int(r[1])-29,1,29,0])
	if OS.get_environment("CLASP_SEAM_ENTRANCE")=="1":
		setup.edits.append_array([[4320,327,127,7,62]])
	else:
		setup.edits.append_array([[4320,327,127,7,62],[4640,321,53,6,62]])
	# The isolated intake overlook branches off the west end of Transfer.
	if candidate:
		var room: Variant=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("WIDE_INTAKE_OVERLOOK")))
		if not room is Dictionary or room.parent_play_sha256!=applied_sha:
			bail("intake recipe parent differs");return
		for rect: Array in room.edits:
			setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		var gallery_source:=OS.get_environment("WIDE_PRESSURE_GALLERY")
		if not gallery_source.is_empty():
			var gallery: Variant=JSON.parse_string(FileAccess.get_file_as_string(gallery_source))
			if not gallery is Dictionary or gallery.overlook_sha256 != FileAccess.get_sha256(OS.get_environment("WIDE_INTAKE_OVERLOOK")):
				bail("wrong Intake Overlook overlay");return
			for rect: Array in gallery.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		var options:=OS.get_environment("WIDE_FILTER_GANTRY")
		var gantry: Variant=JSON.parse_string(FileAccess.get_file_as_string(options))
		if not gantry is Dictionary or gantry.pressure_gallery_sha256!=FileAccess.get_sha256(OS.get_environment("WIDE_PRESSURE_GALLERY")):
			bail("wrong Pressure Gallery parent");return
		for rect: Array in gantry.edits:
			setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		if OS.get_environment("WIDE_UNDERCROFT_OFF")!="1":
			var undercroft_path:=OS.get_environment("WIDE_UNDERCROFT")
			var undercroft: Variant=JSON.parse_string(FileAccess.get_file_as_string(undercroft_path))
			if not undercroft is Dictionary or undercroft.gantry_sha256!=FileAccess.get_sha256(options):
				bail("wrong Filter Gantry parent");return
			for rect: Array in undercroft.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		if OS.get_environment("WIDE_ASCENT_OFF")!="1":
			var ascent: Variant=JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("WIDE_FILTER_ASCENT")))
			if not ascent is Dictionary or ascent.undercroft_sha256!=FileAccess.get_sha256(OS.get_environment("WIDE_UNDERCROFT")):
				bail("wrong Filter Undercroft parent");return
			for rect: Array in ascent.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		var return_path:=OS.get_environment("WIDE_CONDENSATE")
		if not return_path.is_empty() and OS.get_environment("WIDE_CONDENSATE_OFF")!="1":
			var ret: Variant=JSON.parse_string(FileAccess.get_file_as_string(return_path))
			if not ret is Dictionary or ret.switchback_sha256!=FileAccess.get_sha256(OS.get_environment("WIDE_FILTER_ASCENT")):
				bail("wrong Switchback parent");return
			for rect: Array in ret.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
		var pump_path:=OS.get_environment("WIDE_PUMP_GALLERY")
		if not pump_path.is_empty() and OS.get_environment("WIDE_PUMP_OFF")!="1":
			var pump: Variant=JSON.parse_string(FileAccess.get_file_as_string(pump_path))
			if not pump is Dictionary or pump.condensate_sha256!=FileAccess.get_sha256(return_path):
				bail("wrong Condensate Return parent");return
			for rect: Array in pump.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
	setup[Setup.FINISH_REGION]=[342,268,32,52]
	var base:= {"schema":1,"extent":ZONE,"cells":raw,"sha256":applied_sha}
	if not wb.apply(setup,false,0,false,false,{},base) or not await ready():
		bail("Wide Play refused: "+wb.message);return
	var install_deadline := Time.get_ticks_msec()+20000
	while (Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6) and Time.get_ticks_msec()<install_deadline:
		await process_frame
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6 or not await ready():
		bail("Wide Play ownership or actor roster: %s, %d, %d edits, %s"%[str(Setup.extent_of(wb.applied)),wb.applied.actors.size(),setup.edits.size(),wb.message]);return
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
	if not wb.pilot_instance(4): bail("pilot not Acrobat");return
	wb.set_camera(0)
	wb._set_view(Vector2(2860,188),Vector2i(400,270))
	if manual:
		wb.set_camera(1)
		if not wb.toggle_pause(): bail("native resume");return
		print("SUTURE_MANUAL_READY ",applied_sha)
		return
	if render and not await snap_valid("00-overlook-approach"): return
	var initial: Dictionary=wb.body_state(4)
	if initial.is_empty(): bail("unavailable pilot");return
	var hop_count := 0
	var jump_until := -1
	var jump_phase := -1
	var jump_receipt := []
	var lowest_air_y := 999.0
	var pit_tick := -1
	var no_jump:=OS.get_environment("WIDE_NO_JUMP")=="1"
	var undercroft_run:=OS.get_environment("WIDE_LOWER_ROUTE")=="1"
	var ascend:=OS.get_environment("WIDE_ASCENT_ROUTE")=="1"
	var ascent_stage:=0
	var targets: Array = [[3210,3090,3018,2890,2760,2730,2624,2600],[2624,2685,2730,2890,3018,3090,3210,3240]]
	if undercroft_run:
		targets=[[3210,3090,3018,2890,2760,2730,2630,2600,2560,2540],[2560,2600,2630,2660]]
	if ascend:
		targets=[[3210,3090,3018,2890,2760,2730,2630,2600,2560,2540],[2560,2600,2630,2648,2663,2684,2730,2890,3018,3090,3210,3240]]
	var condensate:=OS.get_environment("WIDE_CONDENSATE_ROUTE")=="1"
	if condensate:
		targets=[[3210,3090,3018,2890,2760,2730,2630,2600,2560,2540,2510,2480,2440,2400,2355],[2400,2440,2480,2510,2560,2600,2630,2648,2663,2684,2730,2890,3018,3090,3210,3240]]
	var pump_route:=OS.get_environment("WIDE_PUMP_ROUTE")=="1"
	var pump_footing:=false
	if pump_route:
		targets[0].append_array([2310,2270,2220,2175,2140])
		for marker: int in [2355,2300,2240,2190]: targets[1].push_front(marker)
	var crossed: Array=[[],[]]
	var phase:=0
	var turn_tick:=-1
	var rest:=-1
	var west_capture:=false
	var up_capture:=false
	var tbase:=int(host.physical_actor_session.tick)
	var last_tick:=-1
	var deadline:=Time.get_ticks_msec()+150000
	var min_x:=3242.0
	var max_y:=282.0
	var overlook_y:=999.0
	host.push=true
	host.drive_sign=0
	if not wb.toggle_pause(): bail("native resume");return
	while Time.get_ticks_msec()<deadline and phase<2:
		await process_frame
		var tick:=int(host.physical_actor_session.tick)-tbase
		if tick==last_tick: continue
		last_tick=tick
		if tick>4000: break
		var pose: Dictionary=wb.body_state(4)
		var v: Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		if pose.is_empty(): continue
		var pt: Vector2=pose.position
		var grd: bool=v.get("grounded",false)
		min_x=minf(min_x,pt.x)
		max_y=maxf(max_y,pt.y)
		if tick%60==0: print("DECK_SAMPLE ",[tick,pt,pose.linear_velocity,grd,phase])
		if tick>=12:
			host.drive_sign=-1.0 if phase==0 else 1.0
		if not no_jump and grd and jump_phase!=phase and ((phase==0 and pt.x<=2684.0 and pt.x>2675.0) or (phase==1 and pt.x>=2622.0 and pt.x<2632.0)):
			jump_phase=phase
			jump_until=tick+22
			hop_count+=1
			jump_receipt.append([phase,tick,pt.x,pt.y])
		if ascend and phase==1 and grd:
			var tier:=0 if pt.y>341.0 else 1 if pt.y>324.0 else 2 if pt.y>309.0 else 3
			var at_cue: bool=(tier==0 and 2638.0<=pt.x and pt.x<2651.0) or (tier==1 and 2651.0<=pt.x and pt.x<2664.0) or (tier==2 and 2665.0<=pt.x and pt.x<2678.0)
			if at_cue and tick>=jump_until+26:
				ascent_stage=maxi(ascent_stage,tier+1)
				jump_until=tick+15
				hop_count+=1
				jump_receipt.append([phase,tick,pt.x,pt.y])
		if pump_route and phase==0 and grd and pt.x<2175.0 and pt.y<357.0: pump_footing=true
		host.jump=tick<jump_until
		if hop_count>0 and not grd and pt.x>2620.0 and pt.x<2690.0:
			lowest_air_y=minf(lowest_air_y,pt.y)
		if no_jump and grd and 2632.0<pt.x and pt.x<2675.0 and pt.y>314.0 and pit_tick<0:
			pit_tick=tick
			if not undercroft_run: break
		if grd:
			if pt.x<=3090.0: overlook_y=minf(overlook_y,pt.y)
			var n: int=crossed[phase].size()
			while n<targets[phase].size() and (pt.x<=float(targets[phase][n]) if phase==0 else pt.x>=float(targets[phase][n])):
				crossed[phase].append([targets[phase][n],tick,pt.x,pt.y])
				print("DECK_CROSS ",phase," ",crossed[phase][-1])
				n+=1
			if render and phase==0 and not west_capture and pt.x<=(2146.0 if pump_route else (2362.0 if condensate else (2545.0 if undercroft_run else 2623.0))):
				west_capture=true
				if pump_route:
					wb._set_view(Vector2(2067,259),Vector2i(270,162))
				elif condensate:
					wb._set_view(Vector2(2288,259),Vector2i(270,162))
				else:
					wb._set_view(Vector2(2470,214) if undercroft_run else Vector2(2524,192),Vector2i(375,211) if undercroft_run else Vector2i(400,255))
				if not await snap_valid("01-pump-gallery" if pump_route else ("01-condensate-return" if condensate else ("01-service-undercroft" if undercroft_run else "01-filter-gantry"))):return
			if render and ascend and phase==1 and not up_capture and pt.x>=2663.0 and pt.y<325.0:
				up_capture=true
				wb._set_view(Vector2(2530,232),Vector2i(273,171))
				if not await snap_valid("02-climb-landing"):return
			if n==targets[phase].size():
				if phase==0: turn_tick=tick
				phase+=1
				if phase==2: rest=tick
	host.push=false
	if not host.paused: wb.toggle_pause()
	var until:=Time.get_ticks_msec()+15000
	while not host.latest_snapshot.paused and Time.get_ticks_msec()<until: await process_frame
	if not host.latest_snapshot.paused: bail("pause not confirmed");return
	if render and not await snap_valid("02-overlook-return"):return
	var ok:=(pit_tick>=0 and phase==0 and hop_count==0) if no_jump else (phase==2 and hop_count==2 and lowest_air_y<294.0 and max_y<314.0 and overlook_y<276.0)
	if undercroft_run: ok=phase==2 and hop_count==0 and max_y>=343.0
	if ascend: ok=phase==2 and ascent_stage>=1 and max_y>=343.0
	if condensate: ok=ok and max_y>=363.0 and min_x<=2355.0
	if pump_route: ok=ok and pump_footing and min_x<=2140.0
	var receipt:={"pump_route":pump_route,"pump_footing":pump_footing,"condensate_route":condensate,"lower_route":undercroft_run,"variant":candidate,"pass":ok,"play_sha":applied_sha,"pilot":4,"actors":wb.applied.actors.size(),"start":str(initial.position),"finish":str(wb.body_state(4).position),"west_turn_tick":turn_tick,"finish_tick":rest,"crossed":crossed,"min_x":min_x,"max_y":max_y,"overlook_y":overlook_y,"accepted":host.accepted,"hop_cues":hop_count,"jump_receipt":jump_receipt,"air_min_y":lowest_air_y,"pit_tick":pit_tick,"no_jump":no_jump}
	print("SUTURE_ROUND_TRIP ",JSON.stringify(receipt))
	var f:=FileAccess.open(out.path_join("roundtrip.json"),FileAccess.WRITE)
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
