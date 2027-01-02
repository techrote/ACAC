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
	if OS.get_environment("SUTURE_MANUAL")!="1" and OS.get_environment("WIDE_GROUND")!="1": saved_six[1].spawn=[2181.0,340.0]
	if OS.get_environment("WIDE_COUNTERFLOW_PRACTICE")=="1":saved_six[1].spawn=[2181.0,340.0]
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
		var district_path:=OS.get_environment("WIDE_DISTRICT")
		if OS.get_environment("WIDE_DISTRICT_STOCK")!="1":
			var district: Variant=JSON.parse_string(FileAccess.get_file_as_string(district_path))
			if not district is Dictionary or district.pump_sha256!=FileAccess.get_sha256(pump_path):
				bail("wrong Pump Gallery parent");return
			for rect: Array in district.edits:
				setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
			var exchanger_path:=OS.get_environment("WIDE_EXCHANGER")
			if not exchanger_path.is_empty():
				var exchanger: Variant=JSON.parse_string(FileAccess.get_file_as_string(exchanger_path))
				if not exchanger is Dictionary or exchanger.district_sha256!=FileAccess.get_sha256(district_path):
					bail("wrong Condenser District parent");return
				for rect: Array in exchanger.edits:
					setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
			var loft_path:=OS.get_environment("WIDE_LOFT")
			if not loft_path.is_empty() and OS.get_environment("WIDE_LOFT_OFF")!="1":
				var loft: Variant=JSON.parse_string(FileAccess.get_file_as_string(loft_path))
				if not loft is Dictionary or loft.exchanger_sha256!=FileAccess.get_sha256(exchanger_path):
					bail("wrong Exchanger Bridge parent");return
				for rect: Array in loft.edits:
					setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
			var exchange_path:=OS.get_environment("WIDE_EXCHANGE")
			if not exchange_path.is_empty() and OS.get_environment("WIDE_EXCHANGE_OFF")!="1":
				var exchange: Variant=JSON.parse_string(FileAccess.get_file_as_string(exchange_path))
				if not exchange is Dictionary or exchange.loft_sha256!=FileAccess.get_sha256(loft_path):
					bail("wrong Stilling Loft parent");return
				for rect: Array in exchange.edits:
					setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
				var bypass_path:=OS.get_environment("WIDE_BYPASS")
				if not bypass_path.is_empty() and OS.get_environment("WIDE_BYPASS_OFF")!="1":
					var bypass: Variant=JSON.parse_string(FileAccess.get_file_as_string(bypass_path))
					if not bypass is Dictionary or bypass.exchange_sha256!=FileAccess.get_sha256(exchange_path):
						bail("wrong Pneumatic Exchange parent");return
					for rect: Array in bypass.edits:
						setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
	var drain_path:=OS.get_environment("WIDE_DRAIN")
	var drain_on:=not drain_path.is_empty()
	if drain_on:
		var drain:Variant=JSON.parse_string(FileAccess.get_file_as_string(drain_path))
		if not drain is Dictionary or drain.parent_sha256!=FileAccess.get_sha256(OS.get_environment("WIDE_BYPASS")):
			bail("wrong Sump Bypass parent");return
		for rect: Array in drain.edits:
			setup.edits.append([int(rect[0]),int(rect[1]),int(rect[2]),int(rect[3]),int(rect[4])])
	var counterflow_path:=OS.get_environment("WIDE_COUNTERFLOW")
	var counterflow_on:=not counterflow_path.is_empty()
	if counterflow_on:
		var recipe:Variant=JSON.parse_string(FileAccess.get_file_as_string(counterflow_path))
		if not recipe is Dictionary or recipe.parent_sha256!=FileAccess.get_sha256(drain_path):
			bail("wrong counterflow parent");return
		for q: Array in recipe.edits:
			setup.edits.append([int(q[0]),int(q[1]),int(q[2]),int(q[3]),int(q[4])])
		if OS.get_environment("WIDE_COUNTERFLOW_OPEN")=="1":
			setup.edits.append([2016,245,56,5,0])

	var ground:=OS.get_environment("WIDE_GROUND")=="1"
	if ground: setup.actors[0].spawn=[1753.0,348.0]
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
	var pilot:=1 if ground else 5
	if not wb.pilot_instance(pilot): bail("pilot not selected");return
	wb.set_camera(0)
	wb._set_view(Vector2(1720,220),Vector2i(522,270)) if ground else wb._set_view(Vector2(1730,88),Vector2i(494,298))
	if counterflow_on:
		wb._set_view(Vector2(1875,126),Vector2i(339,279))
		if manual:
			print("COUNTERFLOW_MANUAL_READY")
			return
		await interlock_replay(render)
		return
	if manual and drain_on:
		wb._set_view(Vector2(1875,333),Vector2i(172,185))
		print("SUMP_DRAIN_READY",applied_sha)
		return
	if drain_on:
		await drain_replay(render)
		return
	if manual:
		if not wb.toggle_pause(): bail("native resume");return
		print("PNEUMATIC_EXCHANGE_READY ",applied_sha)
		return
	if ground:
		await ground_replay(render)
		return
	if render and not await snap_valid("00-east-condenser"): return
	var wet_start: Dictionary=await exchanger_sample()
	var initial: Dictionary=wb.body_state(5)
	if initial.is_empty(): bail("missing pilot");return
	var marks0: Array=[Vector2(2181,244),Vector2(2181,162),Vector2(2132,162),Vector2(2030,164),Vector2(1927,164),Vector2(1782,163),Vector2(1782,333),Vector2(1848,336),Vector2(1955,343),Vector2(2055,336),Vector2(2105,336),Vector2(2181,340)]
	var cross: Array=[]
	var g: int=0
	var t0: int=int(host.physical_actor_session.tick)
	var last: int=-1
	var dwell: int=0
	var pmin:=Vector2(INF,INF)
	var pmax:=Vector2(-INF,-INF)
	var deadline:=Time.get_ticks_msec()+235000
	host.push=true
	if not wb.toggle_pause(): bail("resume refused");return
	while g<marks0.size() and Time.get_ticks_msec()<deadline:
		await process_frame
		var t:int=int(host.physical_actor_session.tick)-t0
		if t==last: continue
		last=t
		if t>3200: break
		var pose: Dictionary=wb.body_state(5)
		if pose.is_empty(): continue
		var p0: Vector2=pose.position
		var v0: Vector2=pose.linear_velocity
		var aim: Vector2=marks0[g]
		pmin=pmin.min(p0)
		pmax=pmax.max(p0)
		host.command=((aim-p0)*0.07-v0*0.016).limit_length(1.0)
		if t%120==0: print("FLY_TICK ",[t,g,p0,v0])
		if p0.distance_to(aim)<(3.8 if g==marks0.size()-1 else 5.5) and v0.length()<(9.0 if g==marks0.size()-1 else 30.0):
			dwell+=1
		else: dwell=0
		if dwell>=(10 if g==marks0.size()-1 else 3):
			cross.append([g,t,p0.x,p0.y,v0.length()])
			print("FLY_GATE ",cross[-1])
			if render and g==5:
				wb._set_view(Vector2(1730,88),Vector2i(494,298))
				if not await snap_valid("01-west-headframe"): return
			g+=1
			dwell=0
		if p0.y<104 or p0.y>369: break
	host.push=false
	if not host.paused: wb.toggle_pause()
	if render:
		wb._set_view(Vector2(1730,88),Vector2i(494,298))
		if not await snap_valid("02-pump-return"): return
	var wet_end: Dictionary=await exchanger_sample()
	var wet_pass: bool=wet_start.get("header",0)>0 and wet_start.get("receiver",-1)==0 and wet_end.get("receiver",0)>100 and wet_end.get("outside",-1)==0
	var r0 := {"hydraulics_pass":wet_pass,"wet_start":wet_start,"wet_end":wet_end,"passed":g==marks0.size(),"marks":cross,"accepted":host.accepted, "pilot":5,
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




func exchanger_sample() -> Dictionary:
	var capture := {}
	var pocket := Rect2i(2258,258,64,71)
	var request: Dictionary = wb.paint_editor.art_context_capture(pocket,func(row: Dictionary) -> void: capture.merge(row))
	if not request.get("ok",false): return {}
	var end := Time.get_ticks_msec()+15000
	while capture.is_empty() and Time.get_ticks_msec()<end: await process_frame
	var cells: PackedInt32Array=capture.get("materials",PackedInt32Array())
	if cells.size()!=pocket.get_area(): return {}
	var header:=0
	var receiver:=0
	var pipe:=0
	var outside:=0
	for y in range(258,329):
		for x in range(2258,2322):
			if cells[(y-258)*64+x-2258]!=3: continue
			if Rect2i(2276,261,29,16).has_point(Vector2i(x,y)): header+=1
			elif Rect2i(2261,305,58,20).has_point(Vector2i(x,y)): receiver+=1
			elif Rect2i(2286,274,8,34).has_point(Vector2i(x,y)): pipe+=1
			else: outside+=1
	return {"header":header,"receiver":receiver,"pipe":pipe,"outside":outside,"tick":capture.get("source",{}).get("tick",-1)}




func ground_replay(render: bool) -> void:
	# Same physical actor and unchanged controls for the entire crossing.
	var initial: Dictionary=wb.body_state(1)
	if initial.is_empty(): bail("missing Scout");return
	var marks:Array[Vector2]=[Vector2(1815,364),Vector2(1924,386),Vector2(1990,386),Vector2(2135,356),Vector2(2202,352),Vector2(2104,362),Vector2(1930,386),Vector2(1768,353)]
	var gates:Array=[]
	var phase:=0
	var base:int=int(host.physical_actor_session.tick)
	var last:=-1
	var t:=0
	var floor_samples:=0
	host.push=true
	if not wb.toggle_pause(): bail("resume refused");return
	while phase<marks.size():
		await process_frame
		t=int(host.physical_actor_session.tick)-base
		if t==last: continue
		last=t
		if t>1800: break
		var pose:Dictionary=wb.body_state(1)
		if pose.is_empty(): continue
		var pos:Vector2=pose.position
		var vel:Vector2=pose.linear_velocity
		var direction:=1.0 if phase<5 else -1.0
		host.drive_sign=direction
		host.command=Vector2.RIGHT*direction
		if phase<5 and pos.y>380.0 and absf(vel.y)<5.0: floor_samples+=1
		var mark:=marks[phase]
		if t%90==0: print("SCOUT_STEP ",[phase,t,pos,vel])
		if (pos.x-mark.x)*direction>=0.0 and absf(pos.y-mark.y)<15.0:
			gates.append([phase,t,pos.x,pos.y])
			print("SCOUT_GATE ",gates[-1])
			var captured_phase:=phase
			phase+=1
			if phase==5:
				host.drive_sign=-1.0
				host.command=Vector2.LEFT
			if render and captured_phase in [1,4,6]:
				# The turn is already commanded; screenshot wait must not
				# continue to accelerate into the next room.
				if not await snap_valid("scout-%d"%captured_phase):return
	host.push=false
	if not host.paused: wb.toggle_pause()
	var finished_ok:=phase==marks.size() and floor_samples>=1
	var receipt={"passed":finished_ok,"gates":gates,"start":str(initial.position),"finish":str(wb.body_state(1).position),
		"scout":1,"actors":wb.applied.actors.size(),"floor_samples":floor_samples,"accepted":host.accepted,
		"controls":"native left and right; no jump, jet, gun, teleport or published raw map"}
	print("SUMP_SCOUT ",JSON.stringify(receipt))
	var f:=FileAccess.open(out.path_join("scout.json"),FileAccess.WRITE)
	if f==null: bail("failed receipt");return
	f.store_string(JSON.stringify(receipt,"  "))
	f.close()
	quit(0 if finished_ok else 3)
func drain_sample() -> Dictionary:
	# The native capture binds one paused publication. A frame queued before
	# Pause can invalidate the first request; read the next paused publication.
	for attempt in 3:
		await process_frame
		await process_frame
		var row:Dictionary=await drain_snapshot()
		if not row.is_empty():return row
	return {}

func drain_snapshot() -> Dictionary:
	var pocket:=Rect2i(1850,370,210,118)
	var receipt:Dictionary={}
	var request:Dictionary=wb.paint_editor.art_context_capture(pocket,func(x: Dictionary) -> void: receipt.merge(x))
	if not request.get("ok",false):
		print("SUMP_CAPTURE_REJECTED ",request);return {}
	var deadline:=Time.get_ticks_msec()+18000
	while receipt.is_empty() and Time.get_ticks_msec()<deadline:await process_frame
	var cells:PackedInt32Array=receipt.get("materials",PackedInt32Array())
	if cells.size()!=pocket.get_area():
		print("SUMP_CAPTURE_MISSING ",receipt.get("status","timeout")," ",receipt.get("message",""));return {}
	var upper:=0
	var receiver:=0
	var cap:=0
	var below:=0
	for y in range(370,488):
		for x in range(1850,2060):
			var m:=cells[(y-370)*210+x-1850]
			if m==3:
				if y<399:upper+=1
				if x>=1919 and x<1996 and y>=422 and y<484: receiver+=1
				if y>=399:below+=1
			if m==53 and x>=1949 and x<1957 and y>=399 and y<402:cap+=1
	return {"upper":upper,"receiver":receiver,"below":below,"cap":cap,"tick":receipt.get("source",{}).get("tick",-1)}

func drain_wait(ticks: int) -> bool:
	var at:int=host.latest_snapshot.tick_index
	if not wb.toggle_pause():return false
	var deadline:=Time.get_ticks_msec()+45000
	while host.latest_snapshot.tick_index-at<ticks and Time.get_ticks_msec()<deadline:await process_frame
	if not wb.toggle_pause(): return false
	while (not host.latest_snapshot.paused or not host.paused or wb.busy()) and Time.get_ticks_msec()<deadline:
		await process_frame
	return host.latest_snapshot.paused and host.paused and not wb.busy() and host.latest_snapshot.tick_index-at>=ticks

func drain_replay(render: bool) -> void:
	wb._set_view(Vector2(1875,333),Vector2i(172,185))
	var start:=await drain_sample()
	if start.is_empty() or not await drain_wait(120):bail("closed drain unavailable");return
	var closed:=await drain_sample()
	if render and not await snap_valid("closed-drain"):return
	var cut:=PackedInt32Array()
	for y in range(399,402):
		for x in range(1949,1957):
			cut.append_array(PackedInt32Array([x,y,0]))
	if not wb.paint_editor.commit_cells(cut,"Open sump drain cap") or not await ready():
		bail("native cap edit refused");return
	var opened:=await drain_sample()
	if not await drain_wait(210):bail("open drain unavailable");return
	var drained:=await drain_sample()
	if render and not await snap_valid("receiver-after-drain"):return
	var passed:bool=start.get("cap",0)==24 and closed.get("cap",0)==24 and closed.get("receiver",-1)==0 and opened.get("cap",1)==0 and opened.get("upper",-1)==closed.get("upper",0) and opened.get("tick",0)==closed.get("tick",-1) and drained.get("receiver",0)>80 and drained.get("upper",99999)<closed.get("upper",0)
	var report:Dictionary={"passed":passed,"start":start,"closed":closed,"opened":opened,"drained":drained,"profile":str(host.tower_context.get("water_runtime_profile", "")) if host.tower_context is Dictionary else ""}
	if OS.get_environment("WIDE_DRAIN_DRIVE")=="1":
		report.scout=await drive_open_drain()
		passed=passed and report.scout.get("went_past",false) and report.scout.get("gap_near_road_samples",0)>0
		report.passed=passed
	print("SUMP_DRAIN ",JSON.stringify(report))
	var f:=FileAccess.open(out.path_join("drain-result.json"),FileAccess.WRITE)
	if f==null:bail("drain receipt unavailable");return
	f.store_string(JSON.stringify(report,"  "))
	f.close()
	quit(0 if passed else 3)

func drive_open_drain() -> Dictionary:
	var start:Dictionary=wb.body_state(1)
	var initial:int=host.physical_actor_session.tick
	host.push=true
	host.command=Vector2.RIGHT
	if not wb.toggle_pause(): return {}
	var last:=-1
	var contacts:=0
	var pos:=Vector2.ZERO
	var finish:=Time.get_ticks_msec()+72000
	while Time.get_ticks_msec()<finish:
		await process_frame
		var t:int=host.physical_actor_session.tick
		if t==last:continue
		last=t
		if t-initial>1200:break
		var pose:Dictionary=wb.body_state(1)
		if pose.is_empty():continue
		pos=pose.position
		if pos.x>1942.0 and pos.x<1964.0 and absf(pos.y-386.0)<8.0:contacts+=1
		if pos.x>=2030.0:break
	host.push=false
	if not host.paused:wb.toggle_pause()
	return {"start":str(start.get("position","")),"end":str(pos),"went_past":pos.x>=2030.0 and pos.y<410.0,"gap_near_road_samples":contacts,"ordinary_inputs":host.accepted}

func interlock_open(area: Rect2i) -> bool:
	var cut:=PackedInt32Array()
	for y in range(area.position.y,area.end.y):
		for x in range(area.position.x,area.end.x):
			cut.append_array(PackedInt32Array([x,y,0]))
	return wb.paint_editor.commit_cells(cut,"Release Counterflow shutter") and await ready()


func interlock_fly(label: String, aims: Array, max_ticks: int) -> Dictionary:
	var g:=0
	var settled:=0
	var samples:Array=[]
	var clock_start:int=host.physical_actor_session.tick
	var last:=-1
	var lowest:=10000.0
	var highest:=-10000.0
	var pos:=Vector2.ZERO
	var deadline:=Time.get_ticks_msec()+80000
	host.push=true
	if not wb.toggle_pause():return {}
	while g<aims.size() and Time.get_ticks_msec()<deadline:
		await process_frame
		var t:int=host.physical_actor_session.tick-clock_start
		if t==last:continue
		last=t
		var body:Dictionary=wb.body_state(5)
		if body.is_empty():continue
		pos=body.position
		var velo:Vector2=body.linear_velocity
		lowest=minf(lowest,pos.y)
		highest=maxf(highest,pos.y)
		var aim:Vector2=aims[g]
		host.command=((aim-pos)*0.072-velo*0.022).limit_length(1.0)
		if pos.distance_to(aim)<7.0 and velo.length()<23.0:
			settled+=1
		else:settled=0
		if settled>=3:
			samples.append([g,t,pos.x,pos.y])
			g+=1
			settled=0
		if t>=max_ticks:break
		if t%120==0:print("COUNTERFLOW_TICK ",[label,t,g,pos,velo])
	host.push=false
	host.command=Vector2.ZERO
	if not host.paused and (not wb.toggle_pause() or not await ready()):return {}
	return {"label":label,"passed":g==aims.size(),"positions":samples,"end":[pos.x,pos.y],"min_y":lowest,"max_y":highest,"ticks":last}


func interlock_replay(render: bool) -> void:
	wb._set_view(Vector2(1875,126),Vector2i(339,279))
	if render and not await snap_valid("closed-interlock"):return
	var preopened:=OS.get_environment("WIDE_COUNTERFLOW_OPEN")=="1"
	var closed:=await interlock_fly("closed",[Vector2(2044,333),Vector2(2044,207)],420) if not preopened else {}
	print("COUNTERFLOW_CLOSED ",JSON.stringify(closed))
	if not preopened and (closed.get("positions",[]).size()!=1 or closed.get("min_y",0.0)<246.0):
		bail("Closed shutter did not physically block the attempted ascent");return
	if not preopened and not await interlock_open(Rect2i(2016,245,56,5)):bail("Opening shutter refused");return
	var rise:Array=[Vector2(2044,205),Vector2(2044,163),Vector2(1927,163)]
	if preopened:rise.push_front(Vector2(2044,333))
	var fore:=await interlock_fly("open-up",rise,1000)
	if render and not await snap_valid("upper-exchange-arrival"):return
	var back:=await interlock_fly("open-down",[Vector2(2044,163),Vector2(2044,335),Vector2(2163,337),Vector2(2181,340)],980) if fore.get("passed",false) else {}
	if render and not await snap_valid("lower-pump-return"):return
	var result:Dictionary={"passed":fore.get("passed",false) and back.get("passed",false),"closed":closed,"outbound":fore,"return":back,"actor":5,"rig":str(wb.applied.actors[4]),"actors":wb.applied.actors.size(),"ordinary_inputs":host.accepted,"rendered":render,"preopened":preopened}
	print("COUNTERFLOW_RESULT ",JSON.stringify(result))
	var f:=FileAccess.open(out.path_join("counterflow-result.json"),FileAccess.WRITE)
	if f==null:bail("result path");return
	f.store_string(JSON.stringify(result,"  "))
	f.close()
	quit(0 if result.passed else 3)
