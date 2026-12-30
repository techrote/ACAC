extends SceneTree
const Setup=preload("res://scripts/workbench_setup.gd")
const ZONE:=Vector2i(8192,512)
var host:Control
var wb:Control
var out:String

func _initialize()->void:
	run.call_deferred()

func bail(message:String)->void:
	push_error("WIDE_OIL_SALT_FAIL "+message)
	quit(2)

func ready()->bool:
	var timeout:=Time.get_ticks_msec()+80000
	while Time.get_ticks_msec()<timeout:
		if is_instance_valid(wb) and host.latest_snapshot!=null and not wb.busy(true) and not wb.applied.is_empty() and host.paused and host.latest_snapshot.paused:return true
		await process_frame
	return false

func snap(label:String)->Image:
	for k:int in 5:await RenderingServer.frame_post_draw
	var img:=root.get_texture().get_image()
	if not out.is_empty() and not img.is_empty():img.save_png(out.path_join(label+".png"))
	return img

func run()->void:
	OS.set_environment("CYBERSAND_PALETTE_MATERIAL_DOMAIN","off")
	root.size=Vector2i(1440,900)
	out=OS.get_environment("CLASP_WIDE_PROOF")
	var fixture:=OS.get_environment("WIDE_FIXTURE")
	var render:=OS.get_environment("CLASP_RENDER")=="1"
	var candidate:=OS.get_environment("SUTURE_DECK_VARIANT")!="0"
	var name:=OS.get_environment("WIDE_ARM")
	if name.is_empty():name="candidate"
	var meta:Variant=JSON.parse_string(FileAccess.get_file_as_string(fixture.path_join(name+"-setup.json")))
	var raw:=FileAccess.get_file_as_bytes(fixture.path_join(name+".play"))
	if not meta is Dictionary or raw.size()!=ZONE.x*ZONE.y*3:bail("bad exact input");return
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	if hh.finish().hex_encode()!=meta.sha256:bail("wrong material hash");return
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	root.add_child(host)
	current_scene=host
	wb=host.shared_workbench
	if not await ready():bail("initial ready");return
	var setup:Dictionary=meta.starting_setup
	var old_policy:Array=setup.liquid_policy.duplicate()
	var old_edits:Array=setup.edits.duplicate(true)
	var decoded:=Setup.decode_start(setup)
	if not decoded.is_empty():bail("official migration refused "+decoded);return
	var same:bool=setup.liquid_policy.size()==old_policy.size() and setup.edits.size()==old_edits.size()
	for i:int in range(old_policy.size()):
		if i<3 or i>=19:same=same and int(setup.liquid_policy[i])==int(old_policy[i])
	for i:int in range(old_edits.size()):
		for j:int in range(old_edits[i].size()):same=same and int(setup.edits[i][j])==int(old_edits[i][j])
	if not same:bail("unexpected migration numeric changes "+str(setup.edits[0])+" vs "+str(old_edits[0]));return
	print("OFFICIAL_MIGRATION ", JSON.stringify({"old_policy":old_policy,"renewed_policy":setup.liquid_policy,"edits_exact":true}))
	setup=Setup.canonical_start(setup)
	var baseline:={"schema":2,"extent":ZONE,"cells":raw,"sha256":meta.sha256}
	if not wb.apply(setup,false,0,false,false,{},baseline) or not await ready():bail("Wide Play refused: "+wb.message);return
	var install_deadline:=Time.get_ticks_msec()+80000
	while Time.get_ticks_msec()<install_deadline and (Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6):await process_frame
	if Setup.extent_of(wb.applied)!=ZONE or wb.applied.actors.size()!=6:bail("Wide Play roster "+str(Setup.extent_of(wb.applied))+" actors="+str(wb.applied.actors.size())+" "+wb.message);return
	wb.workspace_layout.apply_preset("Studio")
	wb.set_camera(0)
	wb._set_view(Vector2(1590,295),Vector2i(218,114))
	var result:=await check_exchange(render)
	var row:={"read":result,"passed":result.get("passed",false),"play_sha":meta.sha256,"actors":wb.applied.actors.size(),"render":render}
	print("WIDE_OIL_SALT_RESULT ",JSON.stringify(row))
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



func measure()->Dictionary:
	var rect:=Rect2i(1602,310,196,71)
	var raw:=await capture_rect(rect)
	if raw.size()!=rect.get_area()*2:return {}
	var r:Dictionary={"oil":0,"received":0,"sensor_contact":0,"oilfloat":0,"salt":0,"upper_brine":0,"upper_water":0,"primary_bolt":0,"mesh":0,"rust_outlet":0,"receiver_brine":0,"receiver_water":0,"receiver_probe_contact":0,"receiver_probes":0,"marker_bolt":0,"marker_sand":0,"marker_released":0,"marker_filings":0,"throat_swell":0,"throat_clay":0,"catch_gate":0,"drain_gate":0,"cullet":0}
	for y:int in range(rect.position.y,rect.end.y):
		for x:int in range(rect.position.x,rect.end.x):
			var m:=raw.decode_u16(((y-rect.position.y)*rect.size.x+x-rect.position.x)*2)
			var a:=x-1598
			var b:=y-88
			if m==16:
				r.oil+=1
				if a>=129 and a<149:r.received+=1
				if b==283 and a>=129 and a<149:r.sensor_contact+=1
			if m==286:r.oilfloat+=1
			if m==213:r.cullet+=1
			if m==253 and x==1735 and y==324:r.primary_bolt+=1
			if m==253 and x==1786 and y==346:r.marker_bolt+=1
			if m==316 and x>=1729 and x<=1744 and y==341:r.mesh+=1
			if m==29 and x>=1729 and x<=1771 and y>=342 and y<=369:r.rust_outlet+=1
			if x>=1729 and x<=1744 and y>=314 and y<=340:
				if m==23:r.salt+=1
				if m==24:r.upper_brine+=1
				if m==3:r.upper_water+=1
			if x>=1752 and x<=1771 and y>=335 and y<=369:
				if m==24:r.receiver_brine+=1
				if m==3:r.receiver_water+=1
				if m==287:r.receiver_probes+=1
				if m==24 and y==368:r.receiver_probe_contact+=1
			if x>=1777 and x<=1790 and y>=335 and y<=366:
				if m==2:
					r.marker_sand+=1
					if y>346:r.marker_released+=1
				if m==235:r.marker_filings+=1
			if b==256 and a>=29 and a<126:
				if m==233:r.throat_clay+=1
				if m==234:r.throat_swell+=1
			if a>=49 and a<73 and b==258 and m==300:r.catch_gate+=1
			if a==74 and b==259 and m==300:r.drain_gate+=1
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	r.crop_sha256=hh.finish().hex_encode()
	return r

func preserved()->Dictionary:
	var raw:=await capture_rect(Rect2i(1440,294,154,138))
	var floor:=await capture_rect(Rect2i(1600,432,210,1))
	var hh:=HashingContext.new()
	hh.start(HashingContext.HASH_SHA256)
	hh.update(raw)
	var h:=hh.finish().hex_encode()
	var n:=0
	for i:int in range(floor.size()/2):
		if floor.decode_u16(i*2)==62:n+=1
	return {"glass_sha256":h,"floor":n,"actors":wb.applied.actors.size(),"valves":wb.equipment.valve_count()}

func check_exchange(render:bool)->Dictionary:
	var initial:=await measure()
	var prior:=await preserved()
	if initial.is_empty():return {"passed":false,"reason":"capture absent"}
	wb._name.text="wide-brine-relay"
	var saved:bool=wb.save_setup()
	var loaded:bool=saved and wb.load_setup() and await ready()
	var reopened:=await measure()
	var prior_reopened:=await preserved()
	if render:
		var banner:Variant=wb._status.get_meta(preload("res://scripts/export_path_actions.gd").META,null)
		if banner is Control:banner.hide()
		await snap("01-existing-and-new-stations")
		wb._set_view(Vector2(1718,306),Vector2i(88,79))
		await snap("02-relay-start")
	var samples:Array=[]
	var start_tick:int=host.latest_snapshot.tick_index
	for target:int in [48,512,1024,2200,2500,2600,2800,3000,3200,3400,4000,5000,6000]:
		var left:int=target-(host.latest_snapshot.tick_index-start_tick)
		if left>0 and await cycle(left)<left:return {"passed":false,"reason":"cycle refused","samples":samples}
		var sample:=await measure()
		if sample.is_empty():return {"passed":false,"reason":"native crop absent","samples":samples}
		sample.tick=host.latest_snapshot.tick_index-start_tick
		samples.append(sample)
		print("BRINE_SAMPLE ",JSON.stringify(sample))
		if render and target in [512,2500,2800,3200,4000,6000]:await snap("t"+str(target))
	var live_prior:=await preserved()
	var restored:bool=wb.load_setup() and await ready()
	var reset:=await measure()
	var prior_reset:=await preserved()
	var final:Dictionary=samples[-1]
	var arm:=OS.get_environment("WIDE_ARM")
	var passed:bool=saved and loaded and restored and initial==reopened and initial==reset and prior==prior_reopened and prior==prior_reset and initial.oil==280 and initial.salt==9 and initial.primary_bolt==1 and initial.mesh==16 and initial.receiver_brine==0 and initial.marker_bolt==1 and initial.marker_sand==9 and initial.marker_released==0 and prior.actors==6 and prior.valves==6 and prior.floor==210 and live_prior.floor==210
	for sample:Dictionary in samples:passed=passed and sample.oil==280 and sample.oilfloat==20 and sample.receiver_probes==20 and sample.marker_sand==9
	passed=passed and final.received>0 and final.sensor_contact>0 and final.drain_gate==0 and final.catch_gate==0 and final.throat_clay==0 and final.throat_swell==0
	if arm=="upstream-broken":passed=passed and final.primary_bolt==1 and final.salt==9 and final.mesh==16 and final.receiver_brine==0 and final.marker_bolt==1 and final.marker_released==0
	elif arm=="relay-broken":passed=passed and final.primary_bolt==0 and final.mesh<16 and final.receiver_brine>0 and final.receiver_probe_contact>0 and final.marker_bolt==1 and final.marker_released==0
	else:passed=passed and final.primary_bolt==0 and final.mesh<16 and final.receiver_brine>0 and final.receiver_probe_contact>0 and final.marker_bolt==0 and final.marker_released==9
	return {"passed":passed,"initial":initial,"reopened":reopened,"reset":reset,"prior_initial":prior,"prior_reopened":prior_reopened,"prior_live":live_prior,"prior_reset":prior_reset,"samples":samples,"arm":arm,"saved":saved,"loaded":loaded,"restored":restored}

