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
	saved_six[0].spawn=[6535.0,314.0]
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
	if not wb.pilot_instance(4):bail("Acrobat pilot not selected");return
	wb.set_camera(0)
	wb._set_view(Vector2(6795,210),Vector2i(374,192))
	if manual:
		if not wb.toggle_pause():bail("resume refused");return
		print("EAST_FREIGHT_MANUAL ",applied_sha)
		return
	var static_demo:=render and OS.get_environment("CUTOVER_STATIC")=="1"
	var start:Dictionary=wb.body_state(4)
	var closed:=await walk(6946.0,1.0,true) if not static_demo else {}
	if not static_demo and not closed.get("passed",false):bail("physical closed approach rejected");return
	if render and not await snap_valid("00-freight-seal"):return
	var opening:=await operate()
	if not opening.get("passed",false):bail("confined operation rejected");return
	if render and not await snap_valid("01-cutover-open"):return
	if static_demo:
		save_result({"visual_only":true,"play_sha":applied_sha,"actors":wb.applied.actors.size(),"operated":opening})
		return
	var east:=await walk(7105.0,1.0,false)
	var back:=await walk(6535.0,-1.0,false) if east.get("passed",false) else {}
	var out_row={"passed":closed.passed and east.get("passed",false) and back.get("passed",false),"play_sha":applied_sha,"actors":wb.applied.actors.size(),"actor":4,"start":[start.position.x,start.position.y],"closed":closed,"operated":opening,"east":east,"return":back,"ordinary_inputs":host.accepted}
	save_result(out_row)

func save_result(data:Dictionary)->void:
	print("EAST_FREIGHT_RESULT ",JSON.stringify(data))
	var f:=FileAccess.open(out.path_join("freight.json"),FileAccess.WRITE)
	if f==null:bail("cannot save receipt");return
	f.store_string(JSON.stringify(data,"  "))
	f.close()
	quit(0 if data.get("passed",data.get("visual_only",false)) else 3)

func snap_valid(label:String)->bool:
	var img:Image=await snap(label)
	if img.is_empty():bail("framebuffer "+label);return false
	return true

func read_gate()->Dictionary:
	for attempt in range(3):
		await process_frame
		await process_frame
		var p:=await read_gate_once()
		if not p.is_empty():return p
	return {}

func read_gate_once()->Dictionary:
	var area:=Rect2i(6946,268,5,56)
	var data:={}
	var req:Dictionary=wb.paint_editor.art_context_capture(area,func(q:Dictionary)->void:data.merge(q))
	if not req.get("ok",false):return {}
	var deadline:=Time.get_ticks_msec()+14000
	while data.is_empty() and Time.get_ticks_msec()<deadline:await process_frame
	var cells:PackedInt32Array=data.get("materials",PackedInt32Array())
	if data.get("status","")!="completed" or cells.size()!=280:return {}
	var divider:=0
	var void_cells:=0
	var lintel:=0
	var floor:=0
	for y in range(56):
		for x in range(5):
			var m:=cells[y*5+x]
			if y<11 and m==62:lintel+=1
			elif y==55 and m==62:floor+=1
			elif y>=11 and y<55:
				if m==53:divider+=1
				if m==0:void_cells+=1
	return {"divider":divider,"open":void_cells,"lintel":lintel,"floor":floor,"tick":data.get("source",{}).get("tick",-1)}

func operate()->Dictionary:
	var sealed:=await read_gate()
	if sealed.get("divider",0)!=220 or sealed.get("lintel",0)!=55 or sealed.get("floor",0)!=5:return {"passed":false,"before":sealed}
	var cut:=PackedInt32Array()
	for y in range(279,323):
		for x in range(6946,6951):cut.append_array(PackedInt32Array([x,y,0]))
	var done:={}
	var listener:=func(token:int,row:Dictionary)->void:
		if token==8291:done.merge(row)
	wb.paint_editor.cells_operation_finished.connect(listener)
	var submitted:bool=wb.paint_editor.commit_cells(cut,"Open east freight seal",8291)
	var until:=Time.get_ticks_msec()+14000
	while submitted and done.is_empty() and Time.get_ticks_msec()<until:await process_frame
	wb.paint_editor.cells_operation_finished.disconnect(listener)
	if not submitted or done.get("status","")!="completed" or not await ready():return {"passed":false,"before":sealed}
	var opened:=await read_gate()
	var ok:bool=opened.get("open",0)==220 and opened.get("divider",1)==0 and opened.get("lintel",0)==55 and opened.get("floor",0)==5 and opened.get("tick",-2)==sealed.tick
	return {"passed":ok,"before":sealed,"after":opened,"edit":"completed"}

func walk(target:float,dir:float,stop:bool)->Dictionary:
	var actor:=4
	var tbase:int=host.physical_actor_session.tick
	var last:=-1
	var deadline:=Time.get_ticks_msec()+145000
	var ok:=false
	var waits:=0
	var same:=0
	var hop_until:=-60
	var hops:Array=[]
	var p:=Vector2.ZERO
	var lo:=10000.0
	var hi:=0.0
	host.command=Vector2.RIGHT*dir
	host.drive_sign=dir
	host.push=true
	if not wb.toggle_pause():return {}
	while Time.get_ticks_msec()<deadline and last<1400:
		await process_frame
		var t:int=host.physical_actor_session.tick-tbase
		if t==last:continue
		last=t
		var state:Dictionary=wb.body_state(actor)
		if state.is_empty():continue
		p=state.position
		var velocity:Vector2=state.linear_velocity
		var v:Dictionary=host.physical_actor_session._view(host.physical_actor_session.slot_for_instance(actor),false)
		var g:bool=v.get("grounded",false)
		lo=minf(lo,p.x)
		hi=maxf(hi,p.x)
		same=same+1 if absf(velocity.x)<11.0 and g else 0
		var touch:=stop and p.x>=6933.0 and p.x<6947.0
		waits=waits+1 if touch and absf(velocity.x)<11.0 and g else 0
		if (stop and waits>=24) or (not stop and g and absf(p.y-318.0)<10.0 and (p.x-target)*dir>=0.0):
			ok=true
			break
		if not touch and same>=15 and t-hop_until>55 and (p.x>6570 and p.x<7112):
			hop_until=t+4
			hops.append([t,p.x,p.y])
			same=0
		host.jump=t<hop_until
		if t%90==0:print("FREIGHT_WALK ",[dir,stop,t,p,velocity,g,waits])
		if p.y>365.0:break
	host.jump=false
	host.push=false
	if not host.paused and (not wb.toggle_pause() or not await ready()):return {}
	return {"passed":ok,"target":target,"direction":dir,"end":[p.x,p.y],"ticks":last,"x_bounds":[lo,hi],"closed_dwell":waits,"jumps":hops}
