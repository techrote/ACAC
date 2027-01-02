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
	saved_six[0].spawn=[5960.0,313.0]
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
	if not wb.pilot_instance(4): bail("pilot not Acrobat");return
	wb.set_camera(0)
	wb._set_view(Vector2(6070,243),Vector2i(370,197))
	if manual:
		if not wb.toggle_pause(): bail("native resume");return
		print("SUTURE_MANUAL_READY ",applied_sha)
		return
	if static_only and render:
		wb._set_view(Vector2(6068,230),Vector2i(390,220))
		if not await snap_valid("00-decant-sealed"):return
		var proof:=await open_annex(true)
		var f:=FileAccess.open(out.path_join("decant-render.json"),FileAccess.WRITE)
		if f==null: bail("decant render receipt could not be saved");return
		f.store_string(JSON.stringify(proof,"  "))
		f.close()
		print("DECANT_RENDER ",JSON.stringify(proof))
		quit(0 if proof.get("passed",false) else 3)
		return
	if render:
		wb._set_view(Vector2(5900,175),Vector2i(390,211))
		if not await snap_valid("00-apron-start"):return
	var initial: Dictionary=wb.body_state(4)
	if initial.is_empty(): bail("unavailable pilot");return
	var targets: Array = [[6030,6135,6210,6300,6380,6440],[6380,6300,6210,6135,6030,5960]]
	var crossed: Array=[[],[]]
	var phase:=0
	var turn_tick:=-1
	var rest:=-1
	var west_capture:=false
	var last_hop:=-100
	var hops:Array=[]
	var tbase:=int(host.latest_snapshot.tick_index)
	var last_tick:=-1
	var deadline:=Time.get_ticks_msec()+185000
	var min_x:=5960.0
	var max_y:=313.0
	var max_x:=5960.0
	host.push=true
	host.drive_sign=0
	if not wb.toggle_pause(): bail("native resume");return
	while Time.get_ticks_msec()<deadline and phase<2:
		await process_frame
		var tick:=int(host.physical_actor_session.tick)-tbase
		if tick==last_tick: continue
		last_tick=tick
		if tick>1350: break
		var pose: Dictionary=wb.body_state(4)
		var v: Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		if pose.is_empty(): continue
		var pt: Vector2=pose.position
		var grd: bool=v.get("grounded",false)
		min_x=minf(min_x,pt.x)
		max_x=maxf(max_x,pt.x)
		max_y=maxf(max_y,pt.y)
		if tick%60==0: print("DECK_SAMPLE ",[tick,pt,pose.linear_velocity,grd,phase])
		if tick>=12:
			host.drive_sign=1.0 if phase==0 else -1.0
		if grd and pt.x>6080.0 and pt.x<6420.0 and absf(pose.linear_velocity.x)<8.0 and tick-last_hop>90:
			last_hop=tick
			hops.append([tick,pt.x,pt.y,phase])
		host.jump=tick-last_hop<4
		if grd:
			var n: int=crossed[phase].size()
			while n<targets[phase].size() and (pt.x>=float(targets[phase][n]) if phase==0 else pt.x<=float(targets[phase][n])):
				crossed[phase].append([targets[phase][n],tick,pt.x,pt.y])
				print("DECK_CROSS ",phase," ",crossed[phase][-1])
				n+=1
			if render and phase==0 and not west_capture and pt.x>=6205.0:
				west_capture=true
				wb._set_view(Vector2(6068,230),Vector2i(390,220))
				if not await snap_valid("01-decant-deck"):return
			if n==targets[phase].size():
				if phase==0:
					turn_tick=tick
					if render:
						wb._set_view(Vector2(6100,230),Vector2i(400,220))
						if not await snap_valid("02-east-landing"):return
				phase+=1
				if phase==2: rest=tick
	host.push=false
	if not host.paused: wb.toggle_pause()
	var until:=Time.get_ticks_msec()+15000
	while not host.latest_snapshot.paused and Time.get_ticks_msec()<until: await process_frame
	if not host.latest_snapshot.paused: bail("pause not confirmed");return
	if render:
		wb._set_view(Vector2(5900,175),Vector2i(390,211))
		if not await snap_valid("03-return-apron"):return
	var ok:=phase==2 and max_y<375.0
	var finished_pose:=str(wb.body_state(4).position)
	var wet:Dictionary={}
	if candidate and OS.get_environment("CLASP_DECK_ONLY")!="1":
		wet=await open_annex(render)
		ok=ok and wet.get("passed",false)
	var receipt:={"variant":candidate,"pass":ok,"route_pass":phase==2 and max_y<375.0,"play_sha":applied_sha,"pilot":4,"actors":wb.applied.actors.size(),"start":str(initial.position),"finish":finished_pose,"wet":wet,"hops":hops,"west_turn_tick":turn_tick,"finish_tick":rest,"crossed":crossed,"min_x":min_x,"max_x":max_x,"max_y":max_y,"accepted":host.accepted}
	print("SUTURE_ROUND_TRIP ",JSON.stringify(receipt))
	var f:=FileAccess.open(out.path_join("roundtrip.json"),FileAccess.WRITE)
	if f==null: bail("receipt not saved");return
	f.store_string(JSON.stringify(receipt,"  "))
	f.close()
	quit(0 if ok else 3)

func annex_sample() -> Dictionary:
	for attempt in 3:
		await process_frame
		await process_frame
		var row:=await annex_snapshot()
		if not row.is_empty():return row
	return {}

func annex_snapshot() -> Dictionary:
	var area:=Rect2i(6197,365,107,59)
	var read:={}
	var ticket:Dictionary=wb.paint_editor.art_context_capture(area,func(row:Dictionary)->void: read.merge(row))
	if not ticket.get("ok",false): return {}
	var deadline:=Time.get_ticks_msec()+12000
	while read.is_empty() and Time.get_ticks_msec()<deadline: await process_frame
	var cells:PackedInt32Array=read.get("materials",PackedInt32Array())
	if read.get("status","")!="completed" or cells.size()!=area.get_area(): return {}
	var upper:=0
	var lower:=0
	var cap:=0
	var outside:=0
	for y in range(365,424):
		for x in range(6197,6304):
			var mat:=cells[(y-365)*107+x-6197]
			if mat==3:
				if x>=6202 and x<6241 and y<394: upper+=1
				elif x>=6202 and x<6299 and y>=394 and y<418: lower+=1
				else: outside+=1
			if mat==53 and x>=6218 and x<6234 and y>=394 and y<399: cap+=1
	return {"upper":upper,"receiver":lower,"cap":cap,"outside":outside,"tick":read.get("source",{}).get("tick",-1)}

func open_annex(render: bool) -> Dictionary:
	var sealed:=await annex_sample()
	if sealed.get("cap",0)!=80 or sealed.get("receiver",-1)!=0 or sealed.get("upper",0)<400 or sealed.get("outside",-1)!=0:
		print("ANNEX_BAD_SEAL ",JSON.stringify(sealed))
		return {"passed":false,"sealed":sealed}
	var cut:=PackedInt32Array()
	for y in range(394,399):
		for x in range(6218,6234): cut.append_array(PackedInt32Array([x,y,0]))
	var done:={}
	var listener:=func(token:int,row:Dictionary)->void:
		if token==4455: done.merge(row)
	wb.paint_editor.cells_operation_finished.connect(listener)
	var admitted:bool=wb.paint_editor.commit_cells(cut,"Open the decant chamber",4455)
	var deadline:=Time.get_ticks_msec()+14000
	while admitted and done.is_empty() and Time.get_ticks_msec()<deadline: await process_frame
	wb.paint_editor.cells_operation_finished.disconnect(listener)
	if not admitted or done.get("status","")!="completed" or not await ready(): return {"passed":false,"sealed":sealed,"edit":str(done.get("status",""))}
	var opened:=await annex_sample()
	if opened.get("cap",1)!=0 or sealed.tick!=opened.get("tick",-1): return {"passed":false,"sealed":sealed,"opened":opened}
	var tbase:=int(host.latest_snapshot.tick_index)
	if not wb.toggle_pause(): return {"passed":false}
	deadline=Time.get_ticks_msec()+45000
	while int(host.latest_snapshot.tick_index)-tbase<140 and Time.get_ticks_msec()<deadline: await process_frame
	if not host.paused: wb.toggle_pause()
	if not await ready(): return {"passed":false}
	var result:=await annex_sample()
	var passed:bool=result.get("receiver",0)>80 and result.get("upper",99999)<sealed.upper and result.get("outside",-1)==0
	if render:
		wb._set_view(Vector2(6068,230),Vector2i(390,220))
		if not await snap_valid("04-lower-decant-after-cut"): passed=false
	return {"passed":passed,"sealed":sealed,"opened":opened,"after":result,"edit":"completed","cut":[6218,394,16,5]}

func snap_valid(label: String)->bool:
	var image: Image=await snap(label)
	if image.is_empty(): bail("framebuffer not available "+label);return false
	return true
