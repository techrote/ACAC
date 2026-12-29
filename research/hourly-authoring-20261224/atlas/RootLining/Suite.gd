extends SceneTree

const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const POCKET := Rect2i(10,178,490,154)
const TICKS := [0, 32, 64, 128, 256]
const CAPTURE_TICKS := [0, 32, 128, 256]
var host: Node
var wb: Variant
var home: String
var stop_ids: Array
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
	var census: Array[Dictionary] = [{},{},{},{}]
	var roots := [[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
	var bridges := [false,false,false,false]
	var seam := [{},{},{},{}]
	var growth: Array[int] = [0,0,0,0]
	var growth_top: Array[int] = [512,512,512,512]
	var above_rail: Array[int] = [0,0,0,0]
	var steel: Array[int] = [0,0,0,0]
	var feed: Array[int] = [0,0,0,0]
	var waste: Array[int] = [0,0,0,0]
	var oil: Array[int] = [0,0,0,0]
	var water_cells := 0
	var stock_count := 0
	for v in range(POCKET.size.y):
		for u in range(POCKET.size.x):
			var c: int = cells[v*POCKET.size.x+u]
			var wx := POCKET.position.x+u
			var wy := POCKET.position.y+v
			if c==3: water_cells+=1
			if c==195: stock_count+=1
			if wx<12 or wx>=500: continue
			var bay := floori((wx-12)/122.0)
			var dx := (wx-12)%122
			if dx>=118: continue
			census[bay][str(c)] = int(census[bay].get(str(c),0))+1
			if c==180:
				roots[bay][0 if dx<61 else 1 if dx<64 else 2]+=1
			if dx>=61 and dx<64 and wy>=284 and wy<306:
				seam[bay][str(c)]=int(seam[bay].get(str(c),0))+1
			if c==195:
				growth[bay]+=1
				growth_top[bay]=mini(growth_top[bay],wy)
				if wy<250: above_rail[bay]+=1
			if c==90: oil[bay]+=1
			if c==181: steel[bay]+=1
			if c==56: feed[bay]+=1
			if c==156: waste[bay]+=1
	for bay: int in range(4):
		var sx := 12+122*bay+60-POCKET.position.x
		var seen := {}
		var todo: Array[Vector2i] = []
		for y in range(284-POCKET.position.y,306-POCKET.position.y):
			if cells[y*POCKET.size.x+sx]==180: todo.append(Vector2i(sx,y))
		while not todo.is_empty():
			var pt: Vector2i=todo.pop_back()
			if seen.has(pt): continue
			seen[pt]=true
			if pt.x==sx+4:
				bridges[bay]=true
				break
			for off: Vector2i in [Vector2i.LEFT,Vector2i.RIGHT,Vector2i.UP,Vector2i.DOWN]:
				var n := pt+off
				if n.x>=sx and n.x<=sx+4 and n.y>=284-POCKET.position.y and n.y<306-POCKET.position.y and cells[n.y*POCKET.size.x+n.x]==180:
					todo.append(n)
	var digest := HashingContext.new()
	digest.start(HashingContext.HASH_SHA256)
	digest.update(cells.to_byte_array())
	return {"bridges":bridges,"roots":roots,"seam":seam,"census":census,"timber":oil,"puffball":growth,"highest_puffball_y":growth_top,"puffball_above_y250":above_rail,"tower":steel,"earth":feed,"spore":waste,"tick":tick(),"water_cells":water_cells,"count":stock_count,"crop_sha256":digest.finish().hex_encode()}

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
		stop_ids = c.stops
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
		var releases := []
		for target: int in TICKS:
			while tick()<target:
				if not wb.step_once() or not await wait_for(func() -> bool: return ready()):
					await report_failure(label+" step refused "+wb.message);return
			if tick()!=target: await report_failure(label+" tick overrun");return
			var row := await sample(int(c.material))
			if row.is_empty(): await report_failure(label+" capture empty");return
			reads.append(row)
			if target in CAPTURE_TICKS and not await take_frame(label,target): await report_failure(label+" framebuffer not captured");return
			if target in [32,128]:
				var edits := PackedInt32Array()
				for y in range(284,306):
					for bay: int in ([1,2,3] if target==32 else [2,3]):
						for x in range(12+bay*122+61,12+bay*122+64):
							edits.append_array(PackedInt32Array([x,y,0 if target==32 else (1 if bay==3 else 56)]))
				var done := {}
				var listener := func(token: int, receipt: Dictionary) -> void:
					if token==8401: done.merge(receipt)
				wb.paint_editor.cells_operation_finished.connect(listener)
				var admitted: bool = wb.paint_editor.commit_cells(edits,"Open root isolation trenches" if target==32 else "Refill selected trenches with Earth",8401)
				var completed := await wait_for(func() -> bool: return not done.is_empty())
				wb.paint_editor.cells_operation_finished.disconnect(listener)
				if not admitted or not completed or done.get("status","")!="completed" or not await wait_for(func() -> bool: return ready() and tick()==target):
					await report_failure("root seam edit refused "+JSON.stringify(done));return
				var edited := await sample(int(c.material))
				if edited.is_empty(): await report_failure("root seam readback absent");return
				var wanted := "0" if target==32 else "56"
				for bay: int in ([1,2,3] if target==32 else [2,3]):
					if edited.seam[bay]!= {("1" if target==128 and bay==3 else wanted):66}:
						await report_failure("root seam edit was not exact "+JSON.stringify(edited.seam));return
				releases.append(edited)
				if not await take_frame(label+("-cut" if target==32 else "-refill"),target): await report_failure("edited framebuffer unavailable");return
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
		var record := {"label":label,"input_sha256":c.sha256,"initial_full_material_sha256":start_plane,"reset_full_material_sha256":reset_plane,"reads":reads,"releases":releases,"reset":reset,"saved_path":ProjectSettings.globalize_path(Setup._path(label))}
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







