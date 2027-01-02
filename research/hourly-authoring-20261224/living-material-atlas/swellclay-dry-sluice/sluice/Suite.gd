extends SceneTree

const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const POCKET := Rect2i(10,218,490,73)
const TICKS := [0, 48, 320, 640, 1600, 2352, 2560, 3000, 4000]
const CAPTURE_TICKS := [0, 320, 640, 2560, 4000]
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
	if not request.get("ok",false): return {}
	if not await wait_for(func() -> bool: return not receipt.is_empty()): return {}
	if receipt.get("status","")!="completed" or int(receipt.get("source",{}).get("tick",-1))!=tick(): return {}
	var cells: PackedInt32Array = receipt.get("materials",PackedInt32Array())
	if cells.size()!=POCKET.get_area(): return {}
	var result := {"tick":tick(),"clay":[0,0,0],"swollen":[0,0,0],"opening_swollen":[0,0,0],"opening_empty":[0,0,0],"opening_water":[0,0,0],"oil":[0,0,0],"oil_received":[0,0,0],"water":[0,0,0],"opening":[],"water_in_feed":[0,0,0],"opening_clay":[0,0,0],"clay_catch":[0,0,0],"water_catch":[0,0,0]}
	for i in range(3):
		var a := 15+162*i
		var opening := []
		for wy in range(222,287):
			for wx in range(a+4,a+152):
				var c: int = cells[(wy-POCKET.position.y)*POCKET.size.x+wx-POCKET.position.x]
				if c==233:
					result.clay[i]+=1
					if wx>=a+49 and wx<a+73 and wy>=258 and wy<=260: result.clay_catch[i]+=1
				if c==234: result.swollen[i]+=1
				if c==3:
					result.water[i]+=1
					if wy<=258: result.water_in_feed[i]+=1
					if wx>=a+49 and wx<a+73 and wy>=258 and wy<=260: result.water_catch[i]+=1
				if c==16:
					result.oil[i]+=1
					if wx>=a+129: result.oil_received[i]+=1
				if wy==256 and wx>=a+29 and wx<a+126:
					opening.append(c)
					if c==234: result.opening_swollen[i]+=1
					if c==233: result.opening_clay[i]+=1
					if c==0: result.opening_empty[i]+=1
					if c==3: result.opening_water[i]+=1
		result.opening.append(opening)
	var digest := HashingContext.new()
	digest.start(HashingContext.HASH_SHA256)
	digest.update(cells.to_byte_array())
	result.crop_sha256=digest.finish().hex_encode()
	return result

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
		var base := {"schema":2,"extent":size,"cells":raw,"sha256":c.sha256}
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
			wb._set_view(Vector2(10,218),Vector2i(490,73))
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
			print("SAMPLE ", JSON.stringify(row))
			if target in CAPTURE_TICKS and not await take_frame(label,target): await report_failure(label+" framebuffer not captured");return
			if target==320:
				var cells := PackedInt32Array()
				for i in range(3):
					for x in range(15+162*i+26,15+162*i+29):
						cells.append_array(PackedInt32Array([x,256,0]))
				for x in range(89,98):
					cells.append_array(PackedInt32Array([x,259,0]))
				var result := {}
				wb.paint_editor.cells_operation_finished.connect(func(token: int, receipt: Dictionary) -> void: result.merge(receipt),CONNECT_ONE_SHOT)
				if not wb.paint_editor.commit_cells(cells,"Open oil challenge gates and first feed drainage floor",1001):
					await report_failure("cut refused");return
				if not await wait_for(func() -> bool: return not result.is_empty() and not wb.paint_editor.busy() and not host.simulation_worker.paint_state().busy):
					await report_failure("cut not completed");return
				if result.get("status")!="completed" or result.get("changed")!=18:
					await report_failure("cut not admitted "+JSON.stringify(result));return
				var after := await sample(int(c.material))
				releases.append({"tick":tick(),"erased_count":18,"after":after})

			if target==640:
				var floor_cells := PackedInt32Array()
				for y in range(258,260):
					for i in range(3):
						for x in range(15+162*i+49,15+162*i+73):
							floor_cells.append_array(PackedInt32Array([x,y,0]))
				var floor_result := {}
				wb.paint_editor.cells_operation_finished.connect(func(token: int, receipt: Dictionary) -> void: floor_result.merge(receipt),CONNECT_ONE_SHOT)
				if not wb.paint_editor.commit_cells(floor_cells,"Open dry rubble catch under each clay plug",1002):
					await report_failure("floor cut refused");return
				if not await wait_for(func() -> bool: return not floor_result.is_empty() and not wb.paint_editor.busy() and not host.simulation_worker.paint_state().busy):
					await report_failure("floor cut not completed");return
				if floor_result.get("status")!="completed" or floor_result.get("changed")!=144:
					await report_failure("floor cut not admitted "+JSON.stringify(floor_result));return
				var after_floor := await sample(int(c.material))
				releases.append({"tick":tick(),"erased_count":144,"after":after_floor})

		var first: Dictionary=reads[0]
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















