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
		var action:Dictionary={"move":command,"aim":Vector2.RIGHT*drive_sign,"effort":1.0,"trim":0.0,"primary":jump,"secondary":bullet,"auxiliary":brake}
		if shared_workbench.pilot_id()==3:action["boat"]={"brace":true}
		if physical_actor_session.submit_workbench_action(shared_workbench.pilot_id(),action,{"q":false,"e":false,"s":false,"boost":false},false):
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
	var boat_case:=false
	for spec: Array in [["pixeltank_scout",244,294],["pxf_wisp",410,64],["pixelboat_motor",3560,316]]:
		setup.actors.append(Setup.instance(spec[0],setup.actors.size()+1,Vector2(7220,392) if boat_case and spec[0]=="pixelboat_motor" else Vector2(spec[1],spec[2])))
	saved_six[0].spawn=[7510.0,314.0]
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
	if not wb.pilot_instance(4): bail("pump gallery pilot refused");return
	wb.set_camera(0)
	wb._set_view(Vector2(7500,238),Vector2i(444,250))
	if manual:
		if not wb.toggle_pause():bail("manual resume refused");return
		print("PUMP_GALLERY_MANUAL_READY ",applied_sha)
		return
	if not render:
		var walk:=await walk_gallery()
		finish_receipt({"mode":"foot","read":walk,"passed":walk.get("passed",false),"play_sha":applied_sha,"actors":wb.applied.actors.size(),"updates":host.accepted})
		return
	var water:=await sluice_run()
	finish_receipt({"mode":"water","read":water,"passed":water.get("passed",false),"play_sha":applied_sha,"actors":wb.applied.actors.size()})

func finish_receipt(row:Dictionary)->void:
	print("PUMP_GALLERY_RESULT ",JSON.stringify(row))
	var f:=FileAccess.open(out.path_join("gallery.json"),FileAccess.WRITE)
	if f==null:bail("receipt path");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	quit(0 if row.passed else 3)

func walk_gallery()->Dictionary:
	var stage:Vector2=wb.body_state(4).get("position",Vector2.ZERO)
	var at:int=host.physical_actor_session.tick
	var stop:=Time.get_ticks_msec()+95000
	var last:=-1
	var phase:=0
	var pos:=stage
	var marks:Array=[]
	var jumps:Array=[]
	var stair_hits:Array=[]
	var highest_y:=0.0
	var jump_stop:=-80
	host.push=true
	host.command=Vector2.RIGHT
	if not wb.toggle_pause():return {}
	while phase<2 and Time.get_ticks_msec()<stop:
		await process_frame
		var t:int=host.physical_actor_session.tick-at
		if t==last:continue
		last=t
		if t>850:break
		var ob:Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(4),false)
		var state:Dictionary=wb.body_state(4)
		if state.is_empty():continue
		pos=state.position
		highest_y=maxf(highest_y,pos.y)
		var direction:=1.0 if phase==0 else -1.0
		host.drive_sign=direction
		host.command=Vector2.RIGHT*direction
		var down:bool=ob.get("grounded",false)
		if down and 7545.0<pos.x and pos.x<7610.0 and (stair_hits.is_empty() or absf(float(stair_hits[-1][2])-pos.y)>4.0):
			stair_hits.append([t,pos.x,pos.y])
		var v:Vector2=state.linear_velocity
		if phase==1 and down and 7540.0<pos.x and pos.x<7604.0 and t-jump_stop>15 and absf(v.x)<35.0:
			jump_stop=t+4
			jumps.append([t,pos.x,pos.y])
		host.jump=t<jump_stop
		if down and ((phase==0 and pos.x>=7865.0) or (phase==1 and pos.x<=7510.0)):
			marks.append([phase,t,pos.x,pos.y])
			phase+=1
		if pos.y>390.0:break
		if t%90==0: print("PUMP_WALK_TRACE ",[t,phase,pos,v,down])
	host.push=false
	host.jump=false
	if not host.paused and (not wb.toggle_pause() or not await ready()):return {}
	return {"passed":phase==2,"start":[stage.x,stage.y],"end":[pos.x,pos.y],"floor_marks":marks,"stair_hits":stair_hits,"jumps":jumps,"lowest_body_y":highest_y,"ticks":last}

func sample_liquid() -> Dictionary:
	var receipt:={}
	var crop:=Rect2i(7588,396,340,69)
	var f:Dictionary=wb.paint_editor.art_context_capture(crop,func(x:Dictionary)->void:receipt.merge(x))
	if not f.get("ok",false):return {}
	var until:=Time.get_ticks_msec()+12000
	while receipt.is_empty() and Time.get_ticks_msec()<until:await process_frame
	if receipt.get("status","")!="completed":return {}
	var cells:PackedInt32Array=receipt.get("materials",PackedInt32Array())
	if cells.size()!=crop.get_area():return {}
	var gate:=0
	var catchment:=0
	var approach:=0
	for j in range(69):
		for i in range(340):
			var c:=cells[j*340+i]
			if c==62 and i>=5 and i<11 and j>=18 and j<46:gate+=1
			if c==3 and i>=11:catchment+=1
			if c==3 and i<5:approach+=1
	return {"gate":gate,"catchment":catchment,"approach":approach,"tick":int(receipt.get("source",{}).get("tick",-1))}

func sluice_run() -> Dictionary:
	if (await snap("00-pump-gallery-closed")).is_empty():return {}
	var start:=await sample_liquid()
	if start.get("gate")!=168 or start.get("catchment")!=0:return {"start":start}
	for i in range(90):
		if not wb.step_once() or not await ready():return {}
	var closed:=await sample_liquid()
	if closed.get("gate")!=168 or closed.get("catchment")!=0:return {"start":start,"closed":closed}
	var done:={}
	var callback:=func(token:int,x:Dictionary)->void:
		if token==1320:done.merge(x)
	wb.paint_editor.cells_operation_finished.connect(callback)
	var patch:=PackedInt32Array()
	for y in range(414,442):
		for x in range(7593,7599):
			patch.append_array(PackedInt32Array([x,y,0]))
	if not wb.paint_editor.commit_cells(patch,"Open the east pump gallery spillway",1320):return {}
	var until:=Time.get_ticks_msec()+12000
	while done.is_empty() and Time.get_ticks_msec()<until:await process_frame
	wb.paint_editor.cells_operation_finished.disconnect(callback)
	if done.get("status","")!="completed" or not await ready():return {"edit":done}
	var immediate:=await sample_liquid()
	for i in range(175):
		if not wb.step_once() or not await ready():return {}
	var opened:=await sample_liquid()
	if (await snap("01-pump-gallery-transfer")).is_empty():return {}
	return {"passed":immediate.get("gate")==0 and immediate.get("catchment")==0 and opened.get("gate")==0 and opened.get("catchment",0)>150,"before":start,"closed":closed,"immediate":immediate,"open":opened,"planned_edit_cells":168}
