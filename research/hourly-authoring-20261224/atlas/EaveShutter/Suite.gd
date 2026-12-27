extends SceneTree

const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const POCKET := Rect2i(10,178,490,154)
const TICKS := [0, 16, 48, 96, 144, 256, 384]
var host: Node
var wb: Variant
var home: String
var only := OS.get_environment("LIVING_ATLAS_SELECT")
var frame_dir := OS.get_environment("LIVING_ATLAS_FRAMES")

func _initialize() -> void:
	run.call_deferred()

func wait_for(test: Callable) -> bool:
	var end := Time.get_ticks_msec()+22000
	while Time.get_ticks_msec()<end:
		if test.call(): return true
		await process_frame
	return false

func ready() -> bool:
	return host.latest_snapshot!=null and host.latest_snapshot.paused and host.paused and wb!=null and not wb.applied.is_empty() and not wb.busy(true) and not wb.step_pending

func tick() -> int:
	return host.latest_snapshot.tick_index if host.latest_snapshot!=null else -1

func report_failure(why: String) -> void:
	printerr("LIVING_ATLAS_FAIL ",why)
	if is_instance_valid(host):
		host.queue_free()
		await process_frame
		await process_frame
	quit(1)

func full_material_sha() -> String:
	var receipt := {}
	var request: Dictionary = wb.paint_editor.art_context_capture(Rect2i(0, 0, 512, 512),func(row: Dictionary) -> void: receipt.merge(row))
	if not request.get("ok",false): return ""
	if not await wait_for(func() -> bool: return not receipt.is_empty()): return ""
	if receipt.get("status","")!="completed" or int(receipt.get("source",{}).get("tick",-1))!=0: return ""
	var cells: PackedInt32Array = receipt.get("materials",PackedInt32Array())
	if cells.size()!=262144: return ""
	var hash := HashingContext.new()
	hash.start(HashingContext.HASH_SHA256)
	hash.update(cells.to_byte_array())
	return hash.finish().hex_encode()

func sample(mid: int) -> Dictionary:
	var receipt := {}
	var request: Dictionary = wb.paint_editor.art_context_capture(POCKET,func(row: Dictionary) -> void: receipt.merge(row))
	if not request.get("ok",false):
		printerr("ATLAS CAPTURE request ",JSON.stringify(request))
		return {}
	if not await wait_for(func() -> bool: return not receipt.is_empty()): return {}
	if receipt.get("status","")!="completed" or int(receipt.get("source",{}).get("tick",-1))!=tick(): return {}
	var cells: PackedInt32Array = receipt.get("materials",PackedInt32Array())
	if cells.size()!=POCKET.get_area(): return {}
	var hist := {}
	var panels: Array[Dictionary] = [{},{},{},{}]
	var above_water: Array[int] = [0,0,0,0]
	var starter_water: Array[int] = [0,0,0,0]
	var shutter_cells := 0
	var output_stock: Array[int] = [0,0,0,0]
	var downstream_embers: Array[int] = [0,0,0,0]
	var vertical_sums := {}
	var gate_cells := 0
	var mobile_water := 0
	var min_x := 512
	var min_y := 512
	var max_x := -1
	var max_y := -1
	var surface_cells := 0
	var acid_below := 0
	var water_right := 0
	var collected_water := 0
	var xsum := 0
	var mask := PackedByteArray()
	mask.resize(POCKET.get_area())
	var below := 0
	var above := 0
	var outline_faces := [0,0,0,0]
	for v in range(POCKET.size.y):
		for u in range(POCKET.size.x):
			var c: int = cells[v*POCKET.size.x+u]
			var wx := POCKET.position.x+u
			var wy := POCKET.position.y+v
			if wx>=12 and wx<500:
				var bay := floori((wx-12)/122.0)
				var dx := (wx-12)%122
				if dx<118:
					var k := str(c)
					panels[bay][k] = int(panels[bay].get(k,0))+1
					if c==3 and wy<235: above_water[bay]+=1
					if c==3 and dx>=8 and dx<42 and wy>=260 and wy<275: starter_water[bay]+=1
					if bay==3 and c==28 and dx>=7 and dx<25 and wy>=223 and wy<226: shutter_cells+=1
					if c==mid and dx>=98 and dx<110 and wy>=247 and wy<273:
						output_stock[bay] += 1
					if c==6 and dx>=62:
						downstream_embers[bay] += 1
			if c == 12 and v+16>=70: acid_below+=1
			if c == 3:
				mobile_water += 1
				if v+16>=64 and u+16>=40 and u+16<160: collected_water+=1
				if u+16>=110: water_right+=1
			if c == mid:
				gate_cells += 1
				min_x = mini(min_x,u+POCKET.position.x)
				min_y = mini(min_y,v+POCKET.position.y)
				max_x = maxi(max_x,u+POCKET.position.x)
				max_y = maxi(max_y,v+POCKET.position.y)
				if v+16 < 78: surface_cells += 1
				xsum+=u+16
				mask[v*POCKET.size.x+u]=1
				if v+16 >= 85 and u+16 >= 81: below += 1
				if v+16 < 44: above += 1
			if c == 145:
				if v+16 == 63: outline_faces[0] += 1
				if u+16 == 88: outline_faces[1] += 1
				if v+16 == 76: outline_faces[2] += 1
				if u+16 == 63: outline_faces[3] += 1
			if c != 0:
				var other := str(c)
				hist[other] = int(hist.get(other, 0)) + 1
			if c == mid:
				var key := str(c)
				vertical_sums[key] = int(vertical_sums.get(key,0)) + v + 16
	var digest := HashingContext.new()
	digest.start(HashingContext.HASH_SHA256)
	digest.update(cells.to_byte_array())
	return {"panels":panels,"starter_water":starter_water,"shutter_cells":shutter_cells,"above_water":above_water,"output_stock":output_stock,"downstream_embers":downstream_embers,"tick":tick(),"bounds":[min_x,min_y,max_x,max_y] if gate_cells else [],"at_or_above_surface":surface_cells,"outline_faces":outline_faces,"acid_below":acid_below,"water_cells":mobile_water,"water_right":water_right,"collected_water":collected_water,"xsum":xsum,"body_sha256":mask.hex_encode().sha256_text(),"hist":hist,"count":gate_cells,"below":below,"above":above,"live_wave":host.latest_snapshot.lab_context.get("wave_flow",{}).get("enabled",null),"water_policy":wb.applied.get("water_policy",wb.applied.get("liquid_policy",{})),"vertical_sums":vertical_sums,"crop_sha256":digest.finish().hex_encode()}

func take_frame(label: String, at: int) -> bool:
	if frame_dir.is_empty(): return true
	for i in range(3): await RenderingServer.frame_post_draw
	var image: Image=root.get_texture().get_image()
	if image==null or image.is_empty() or image.get_size().x < 500: return false
	return image.save_png(frame_dir.path_join("%s-t%02d.png" % [label,at]))==OK

func run() -> void:
	home=OS.get_environment("LIVING_ATLAS_ROOT")
	var cases: Variant=JSON.parse_string(FileAccess.get_file_as_string(home.path_join("suite.json")))
	if not cases is Array: await report_failure("malformed suite");return
	var bridge: Object=ClassDB.instantiate(&"CyberDemoBridge")
	if bridge==null: await report_failure("native bridge unavailable");return
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	root.add_child(host)
	current_scene=host
	if not await wait_for(func() -> bool:
		wb=host.shared_workbench
		return ready()):
		await report_failure("workbench owner not ready");return
	var records := []
	for c: Dictionary in cases:
		var label := str(c.label)
		if not only.is_empty() and label!=only: continue
		var raw := FileAccess.get_file_as_bytes(home.path_join(c.file))
		var size := Vector2i(512,512)
		var setup: Dictionary=Setup.fresh(bridge.default_liquid_policy(),size)
		var base := {"schema":1,"extent":size,"cells":raw,"sha256":c.sha256}
		var error := Baseline.write_named(label,setup,base)
		if not error.is_empty(): await report_failure(label+" "+error);return
		var saved: Dictionary=Baseline.read_named(label)
		if not saved.get("flattened",false) or saved.baseline.cells!=raw:
			await report_failure(label+" saved plane did not round trip");return
		wb._name.text=label
		if not wb.load_setup() or not await wait_for(func() -> bool: return ready() and tick()==0 and Setup.extent_of(wb.applied)==size):
			await report_failure(label+" could not install paused: "+wb.message);return
		if DisplayServer.get_name()!="headless":
			wb.set_camera(0)
			wb._set_view(Vector2(10,178),Vector2i(490,154))
			if frame_dir.is_empty(): return
		var start_plane := await full_material_sha()
		if start_plane.is_empty(): await report_failure("whole 512 material capture unavailable");return
		var reads := []
		for target: int in TICKS:
			while tick()<target:
				if not wb.step_once() or not await wait_for(func() -> bool: return ready()):
					await report_failure(label+" step refused "+wb.message);return
			if tick()!=target: await report_failure(label+" tick overrun");return
			var row := await sample(int(c.material))
			if row.is_empty(): await report_failure(label+" capture empty");return
			reads.append(row)
			if not await take_frame(label,target): await report_failure(label+" framebuffer not captured");return
			if target==0:
				var shutter := PackedInt32Array()
				var plug: Array=c.plug
				for y in range(int(plug[1]),int(plug[1])+int(plug[3])):
					for x in range(int(plug[0]),int(plug[0])+int(plug[2])):
						shutter.append_array(PackedInt32Array([x,y,0]))
				if not wb.paint_editor.commit_cells(shutter,"Release quick shutter") or not await wait_for(func() -> bool: return ready() and tick()==0):
					await report_failure("quick shutter edit refused");return
				var open := await sample(int(c.material))
				if open.get("shutter_cells",-1)!=0 or open.get("water_cells",-1)!=row.get("water_cells",-2):
					await report_failure("shutter edit did not only open the outlet");return
				if not await take_frame(label+"-open",0): await report_failure("open frame capture");return
		var first: Dictionary=reads[0]
		var last: Dictionary=reads[-1]
		var ok: bool = int(first.count)==int(c.reference_count) and int(first.water_cells)==int(c.count_water)
		if not ok: await report_failure(label+" outcome "+JSON.stringify(reads));return
		wb._name.text=label
		if not wb.load_setup() or not await wait_for(func() -> bool: return ready() and tick()==0):
			await report_failure(label+" reset refused");return
		var reset := await sample(int(c.material))
		var reset_plane := await full_material_sha()
		if start_plane!=reset_plane: await report_failure("whole 512 material reset hash drift");return
		if reset.get("crop_sha256","")!=first.crop_sha256:
			await report_failure(label+" reset not identical");return
		var record := {"label":label,"input_sha256":c.sha256,"initial_full_material_sha256":start_plane,"reset_full_material_sha256":reset_plane,"reads":reads,"reset":reset,"saved_path":ProjectSettings.globalize_path(Setup._path(label))}
		print("LIVING_ATLAS_PASS ",JSON.stringify(record))
		records.append(record)
	var fp := FileAccess.open((home.path_join("receipts.json") if frame_dir.is_empty() else frame_dir.path_join("visual-run-receipts.json")),FileAccess.WRITE)
	if fp==null: await report_failure("receipt path unavailable");return
	fp.store_string(JSON.stringify(records,"\t")+"\n")
	fp.close()
	host.queue_free()
	await process_frame
	await process_frame
	quit(0)
