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
	if not wb.pilot_instance(4): bail("exchange pilot refused");return
	wb.set_camera(0)
	wb._set_view(Vector2(7685,202),Vector2i(480,270))
	if manual:
		if not wb.toggle_pause():bail("manual resume refused");return
		print("HEADER_CISTERN_MANUAL_READY ",applied_sha)
		return
	var result:=await cistern_run(render)
	var row:={"read":result,"passed":result.get("passed",false),"play_sha":applied_sha,"actors":wb.applied.actors.size(),"updates":host.accepted,"render":render}
	print("HEADER_CISTERN_RESULT ",JSON.stringify(row))
	var f:=FileAccess.open(out.path_join("cistern.json"),FileAccess.WRITE)
	if f==null:bail("receipt path");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	quit(0 if row.passed else 3)


func cistern_sample() -> Dictionary:
	var receipt:={}
	var crop:=Rect2i(8070,260,80,186)
	var f:Dictionary=wb.paint_editor.art_context_capture(crop,func(x:Dictionary)->void:receipt.merge(x))
	if not f.get("ok",false):return {}
	var until:=Time.get_ticks_msec()+12000
	while receipt.is_empty() and Time.get_ticks_msec()<until:await process_frame
	if receipt.get("status","")!="completed":return {}
	var cells:PackedInt32Array=receipt.get("materials",PackedInt32Array())
	if cells.size()!=crop.get_area():return {}
	var counts:={"header":0,"deck":0,"tank":0,"west":0,"upper_plug":0,"lower_plug":0}
	for yy in range(260,446):
		for xx in range(8070,8150):
			var c:=cells[(yy-260)*80+xx-8070]
			if c==76 and xx>=8110 and xx<8128 and yy>=308 and yy<315: counts.upper_plug+=1
			if c==76 and xx>=8108 and xx<8124 and yy>=361 and yy<382: counts.lower_plug+=1
			if c!=3:continue
			if yy<308:counts.header+=1
			elif yy>=382:counts.tank+=1
			elif yy>=315 and xx>=8108 and xx<8139:counts.deck+=1
			elif yy>=315 and xx<8104:counts.west+=1
	return counts

func release_plug(rect:Rect2i,token:int)->bool:
	var done:={}
	var cb:=func(id:int,reply:Dictionary)->void:
		if id==token:done.merge(reply)
	wb.paint_editor.cells_operation_finished.connect(cb)
	var patch:=PackedInt32Array()
	for yy in range(rect.position.y,rect.end.y):
		for xx in range(rect.position.x,rect.end.x):patch.append_array(PackedInt32Array([xx,yy,0]))
	var sent:bool=wb.paint_editor.commit_cells(patch,"Service cistern plug",token)
	var end:=Time.get_ticks_msec()+12000
	while sent and done.is_empty() and Time.get_ticks_msec()<end:await process_frame
	wb.paint_editor.cells_operation_finished.disconnect(cb)
	return sent and done.get("status","")=="completed" and await ready()

func cistern_steps(turns:int)->bool:
	for j in range(turns):
		if not wb.step_once() or not await ready():return false
	return true

func cistern_run(render:bool)->Dictionary:
	wb._set_view(Vector2(7968,233),Vector2i(216,216))
	var initial:=await cistern_sample()
	if not await cistern_steps(45):return {}
	var sealed:=await cistern_sample()
	if render:await snap("01-cistern-sealed")
	if not await release_plug(Rect2i(8110,308,18,7),23201) or not await cistern_steps(112):return {"initial":initial,"sealed":sealed}
	var charged:=await cistern_sample()
	if render:await snap("02-deck-charge")
	if not await release_plug(Rect2i(8108,361,16,21),23202) or not await cistern_steps(123):return {"initial":initial,"sealed":sealed,"charged":charged}
	var drained:=await cistern_sample()
	if render:await snap("03-drained-to-tank")
	var passed:bool=initial.get("header")==1056 and sealed.get("tank")==0 and sealed.get("deck")==0 and sealed.get("upper_plug")==126 and sealed.get("lower_plug")==336 and charged.get("upper_plug")==0 and charged.get("lower_plug")==336 and charged.get("deck",0)>100 and charged.get("tank")==0 and charged.get("west")==0 and drained.get("lower_plug")==0 and drained.get("tank",0)>100 and drained.get("west")==0 and drained.get("deck",9999)<charged.get("deck",0)
	return {"passed":passed,"initial":initial,"sealed":sealed,"charged":charged,"drained":drained,"turn_windows":[45,112,123]}
