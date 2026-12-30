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
		var action:Dictionary={"move":command,"aim":(Vector2(0.38*drive_sign,-1.0) if bullet else Vector2.RIGHT*drive_sign),"effort":1.0,"trim":0.0,"primary":jump,"secondary":bullet,"auxiliary":brake}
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
	pass
	pass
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
	pass
	setup.actors.append_array(saved_six)
	setup.equipment={"version":1,"valves":[[688,297,2,22],[1516,342,16,4],[1560,342,16,4],[1499,397,16,4],[1484,425,4,2],[1456,406,16,4]],"drain":[],"nozzle":[],"supply":0,"pump":false,"pipe_capacity":20000}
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
	pass
	wb.set_camera(0)
	wb._set_view(Vector2(7903,181),Vector2i(151,96))
	if manual:
		if not wb.toggle_pause():bail("manual resume refused");return
		print("CRYSTAL_EXCHANGE_MANUAL_READY ",applied_sha)
		return
	var result:=await check_exchange(render)
	var row:={"read":result,"passed":result.get("passed",false),"play_sha":applied_sha,"actors":wb.applied.actors.size(),"updates":host.accepted,"render":render}
	print("CRYSTAL_EXCHANGE_RESULT ",JSON.stringify(row))
	var f:=FileAccess.open(out.path_join("gallery.json"),FileAccess.WRITE)
	if f==null:bail("receipt path");return
	f.store_string(JSON.stringify(row,"  "))
	f.close()
	quit(0 if row.passed else 3)






func capture_rect(rect:Rect2i)->PackedByteArray:
	var source:=preload("res://scripts/batch_lab/batch_lab_source.gd")
	var r:Dictionary=await source.capture(wb,rect)
	if not r.get("ok",false):return PackedByteArray()
	return r.config.source_cells

func cycle(ticks:int)->int:
	var t0:int=host.latest_snapshot.tick_index
	if not wb.toggle_pause():return -1
	var deadline:=Time.get_ticks_msec()+150000
	while host.latest_snapshot.tick_index-t0<ticks and Time.get_ticks_msec()<deadline:
		await process_frame
	if not wb.toggle_pause() or not await ready():return -1
	return host.latest_snapshot.tick_index-t0

func count_pair(raw:PackedByteArray,size:Vector2i)->Dictionary:
	var sol:=0
	var quartz:=0
	for i:int in range(size.x*size.y):
		var m:=raw.decode_u16(i*2)
		if m==161:sol+=1
		elif m==122:quartz+=1
	return {"solution":sol,"quartz":quartz}

func measure()->Dictionary:
	var rect:=Rect2i(1136,165,674,275)
	var raw_a:=await capture_rect(Rect2i(1136,165,336,275))
	var raw_b:=await capture_rect(Rect2i(1472,165,338,275))
	if raw_a.size()!=336*275*2 or raw_b.size()!=338*275*2:return {}
	var raw:=PackedByteArray()
	for row:int in range(275):
		raw.append_array(raw_a.slice(row*336*2,(row+1)*336*2))
		raw.append_array(raw_b.slice(row*338*2,(row+1)*338*2))
	var bath:=await capture_rect(Rect2i(1440,294,154,138))
	var bath_file:=FileAccess.open(out.path_join("bath-"+str(host.latest_snapshot.tick_index)+".u16"),FileAccess.WRITE)
	if bath_file!=null:
		bath_file.store_buffer(bath)
		bath_file.close()
	var gate:=await capture_rect(Rect2i(688,297,2,22))
	var earlier:=await capture_rect(Rect2i(726,160,410,277))
	if raw.size()!=674*275*2 or gate.size()!=88 or earlier.size()!=410*277*2:return {}
	var heat_counts:Dictionary={"lava":0,"receiver_lava":0,"hot_glass":0,"cold_glass":0,"furnace_glass":0,"chemical_glass":0,"outside_glass":0,"outside_lava":0,"heat_gate":0,"quench_gate":0,"water":0,"water_feed":0,"water_bath":0,"steam":0,"stone":0,"glass_bath":0,"drain_gate":0,"mould_hot":0,"mould_cold":0,"mould_lava":0,"mould_water":0,"skim_gate":0,"skim_hot":0,"skim_cold":0,"skim_lava":0,"skim_pocket_hot":0,"skim_pocket_cold":0,"skim_pocket_lava":0,"skim_water":0,"cold_gate":0,"cold_water_feed":0}
	var counts:= {"left":0,"right_source":0,"old_receiver":0,"duct":0,"new_solution":0,"new_quartz":0,"mould_solution":0,"mould_quartz":0,"skim_solution":0,"skim_quartz":0,"elsewhere":0,"total":0}
	for y:int in range(165,440):
		for x:int in range(1136,1810):
			var m:=raw.decode_u16(((y-165)*674+x-1136)*2)
			if m==8:
				heat_counts.lava+=1
				if Rect2i(1488,411,68,18).has_point(Vector2i(x,y)):heat_counts.mould_lava+=1
				if Rect2i(1444,408,44,24).has_point(Vector2i(x,y)):heat_counts.skim_lava+=1
				if Rect2i(1448,410,30,20).has_point(Vector2i(x,y)):heat_counts.skim_pocket_lava+=1
				if Rect2i(1482,347,108,50).has_point(Vector2i(x,y)):heat_counts.receiver_lava+=1
				if not Rect2i(1440,303,154,129).has_point(Vector2i(x,y)):heat_counts.outside_lava+=1
			if m==71:heat_counts.chemical_glass+=1
			if m==58 and Rect2i(1499,397,16,4).has_point(Vector2i(x,y)):heat_counts.drain_gate+=1
			if m==58 and Rect2i(1484,425,4,2).has_point(Vector2i(x,y)):heat_counts.skim_gate+=1
			if m==58 and Rect2i(1456,406,16,4).has_point(Vector2i(x,y)):heat_counts.cold_gate+=1
			if m==58 and Rect2i(1560,342,16,4).has_point(Vector2i(x,y)):heat_counts.quench_gate+=1
			if m==3:
				heat_counts.water+=1
				if Rect2i(1448,394,26,12).has_point(Vector2i(x,y)):heat_counts.cold_water_feed+=1
				if Rect2i(1488,411,68,18).has_point(Vector2i(x,y)):heat_counts.mould_water+=1
				if Rect2i(1444,408,44,24).has_point(Vector2i(x,y)):heat_counts.skim_water+=1
				if Rect2i(1560,302,26,36).has_point(Vector2i(x,y)):heat_counts.water_feed+=1
				if Rect2i(1482,347,50,50).has_point(Vector2i(x,y)):heat_counts.water_bath+=1
			if m==22:heat_counts.steam+=1
			if m==13:heat_counts.stone+=1
			if m==35 and Rect2i(1482,347,50,50).has_point(Vector2i(x,y)):heat_counts.glass_bath+=1
			if m==58 and Rect2i(1516,342,16,4).has_point(Vector2i(x,y)):heat_counts.heat_gate+=1
			if m==35 or m==36:
				if m==35:heat_counts.cold_glass+=1
				else:heat_counts.hot_glass+=1
				if Rect2i(1488,411,68,18).has_point(Vector2i(x,y)):
					if m==35:heat_counts.mould_cold+=1
					else:heat_counts.mould_hot+=1
				if Rect2i(1444,408,44,24).has_point(Vector2i(x,y)):
					if m==35:heat_counts.skim_cold+=1
					else:heat_counts.skim_hot+=1
				if Rect2i(1448,410,30,20).has_point(Vector2i(x,y)):
					if m==35:heat_counts.skim_pocket_cold+=1
					else:heat_counts.skim_pocket_hot+=1
				if Rect2i(1444,347,146,85).has_point(Vector2i(x,y)):heat_counts.furnace_glass+=1
				else:heat_counts.outside_glass+=1
			if m!=122 and m!=161:continue
			counts.total+=1
			var pos:=Vector2i(x,y)
			if x<1310:counts.left+=1
			elif Rect2i(1330,228,64,41).has_point(pos):counts.right_source+=1
			elif Rect2i(1324,333,76,62).has_point(pos):counts.old_receiver+=1
			elif Rect2i(1482,347,108,50).has_point(pos):
				if m==122:counts.new_quartz+=1
				else:counts.new_solution+=1
			elif Rect2i(1394,234,118,113).has_point(pos):counts.duct+=1
			elif Rect2i(1482,397,78,35).has_point(pos):
				if m==122:counts.mould_quartz+=1
				else:counts.mould_solution+=1
			elif Rect2i(1444,408,44,24).has_point(pos):
				if m==122:counts.skim_quartz+=1
				else:counts.skim_solution+=1
			else:counts.elsewhere+=1
	var floor_count:=0
	for x:int in range(1136,1810):
		if raw.decode_u16(((432-165)*674+x-1136)*2)==62:floor_count+=1
	var gate_count:=0
	for i:int in range(44):
		if gate.decode_u16(i*2)==58:gate_count+=1
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	var region_hash:=hh.finish().hex_encode()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(earlier)
	return {"counts":counts,"heat":heat_counts,"floor":floor_count,"gate_cells":gate_count,"region_hash":region_hash,"previous_region_hash":hh.finish().hex_encode()}

func check_exchange(render:bool)->Dictionary:
	var initial:=await measure()
	if initial.is_empty():return {"passed":false,"reason":"capture absent"}
	wb._name.text="glass-isolation-wing"
	var saved:bool=wb.save_setup()
	var loaded:bool=saved and wb.load_setup() and await ready()
	var reopened:=await measure()
	if render:
		var banner:Variant=wb._status.get_meta(preload("res://scripts/export_path_actions.gd").META,null)
		if banner is Control:banner.hide()
		wb._set_view(Vector2(1280,166),Vector2i(530,297))
		await snap("01-connected-overview")
		wb._set_view(Vector2(1316,223),Vector2i(302,183))
		await snap("02-extraction-start")

	var n1:=await cycle(896)
	var grown:=await measure()
	if render:await snap("03-grown-before-heat")
	var cold:=OS.get_environment("SUTURE_COLD")=="1"
	var opened:=false
	if not cold:opened=wb.equipment.toggle("valve",1)
	var n2:=await cycle(64)
	var early:=await measure()
	if render:await snap("04-hot-charge")
	var n3:=await cycle(192)
	var reacted:=await measure()
	if render:await snap("05-glass-melt")
	var n4:=await cycle(640)
	var final:=await measure()
	if render:await snap("06-final")


	# Preserve the earlier pour, then skim before any quench.
	var drain_opened:bool=wb.equipment.toggle("valve",3)
	var n5:=await cycle(256)
	var q1:=await measure()
	if render:
		wb._set_view(Vector2(1438,331),Vector2i(162,111))
		await snap("07-mould-feed")
	var held:=OS.get_environment("SUTURE_NOSKIM")=="1"
	var skim_opened:=false
	if not held:skim_opened=wb.equipment.toggle("valve",4)
	var n6:=await cycle(64)
	var q2:=await measure()
	if render:await snap("08-skimmer-flow")
	var n7:=await cycle(640)
	var q3:=await measure()
	if render:await snap("09-skimmer-settle")
	var continuous:=OS.get_environment("SUTURE_CONTINUOUS")=="1"
	var close_accepted:=false
	if not held and not continuous:close_accepted=wb.equipment.toggle("valve",4)
	var settle:=await cycle(16)
	var closed_sample:=await measure()
	var equipment_receipt:Dictionary=host.latest_snapshot.lab_context.get("workbench_equipment",{})
	var closure_receipt:Dictionary={}
	var valves:Array=equipment_receipt.get("valves",[])
	if valves.size()==6:closure_receipt=valves[4]
	var n8:=await cycle(768)
	var q4:=await measure()
	if render:await snap("10-isolated-cooling")

	var sealed_receipt:Dictionary={}
	var equipment_now:Dictionary=host.latest_snapshot.lab_context.get("workbench_equipment",{})
	var current_valves:Array=equipment_now.get("valves",[])
	if current_valves.size()==6:sealed_receipt=current_valves[4]
	var no_cold:=OS.get_environment("SUTURE_NOCOLD")=="1"
	var cold_opened:=false
	if not no_cold and q4.heat.skim_gate==8 and q4.heat.skim_lava==0 and q4.heat.skim_pocket_hot>0:
		cold_opened=wb.equipment.toggle("valve",5)
	var n9:=await cycle(64)
	var q5:=await measure()
	if render:await snap("11-cold-contact")
	var n10:=await cycle(192)
	var q6:=await measure()
	if render:await snap("12-glass-formation")
	var n11:=await cycle(640)
	var q7:=await measure()
	if render:await snap("13-isolated-glass")
	var restored:bool=wb.load_setup() and await ready()
	var reset:=await measure()
	var passed:bool=saved and loaded and restored and initial==reopened and reset==initial and n1>=896 and n2>=64 and n3>=192 and n4>=640 and n5>=256 and n6>=64 and n7>=640 and settle>=16 and n8>=768 and n9>=64 and n10>=192 and n11>=640
	for row:Dictionary in [initial,grown,early,reacted,final,q1,q2,q3,closed_sample,q4,q5,q6,q7,reset]:
		passed=passed and row.get("floor",0)==674 and row.get("gate_cells",0)==44 and row.get("counts",{}).get("elsewhere",-1)==0 and row.get("counts",{}).get("left",0)==1712 and row.get("heat",{}).get("outside_lava",-1)==0
	return {"passed":passed,"initial":initial,"reopened":reopened,"grown_t896":grown,"t960":early,"t1152":reacted,"t1792":final,"t2048":q1,"t2112":q2,"t2752":q3,"closure_sample":closed_sample,"closure_receipt":closure_receipt,"closure_command_accepted":close_accepted,"continuous":continuous,"t3536":q4,"sealed_receipt":sealed_receipt,"t3600":q5,"t3792":q6,"t4432":q7,"reset":reset,"ticks":[n1,n2,n3,n4,n5,n6,n7,settle,n8,n9,n10,n11],"saved":saved,"loaded":loaded,"restored":restored,"actors":wb.applied.actors.size(),"valve_count":wb.equipment.valve_count(),"cold":cold,"heat_valve_command_accepted":opened,"drain_valve_command_accepted":drain_opened,"skim_valve_command_accepted":skim_opened,"skim_held":held,"cold_gate_held":no_cold,"cold_gate_command_accepted":cold_opened}
