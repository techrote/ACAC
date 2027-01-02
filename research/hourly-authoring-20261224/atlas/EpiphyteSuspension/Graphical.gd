extends SceneTree
# Actual graphical Workbench witness. Uses the ordinary native Step, cells-plan
# brush, named baseline reader/writer and live viewport, never reconstructs images.
const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const EXTENT := Vector2i(512,512)
const TICKS := [0,128,512,1024,1025,1280,1536,2048]
const CAPTURE := [0,128,1024,1025,1280,2048]
const CASES := ["intact","cut","no_feed","no_host"]
var host: Node
var wb: Variant
var out: String
func _initialize() -> void: run.call_deferred()
func wait_for(predicate: Callable) -> bool:
	var timeout := Time.get_ticks_msec()+30000
	while Time.get_ticks_msec()<timeout:
		if predicate.call(): return true
		await process_frame
	return false
func ready() -> bool:
	return is_instance_valid(host) and host.latest_snapshot!=null and host.latest_snapshot.paused and host.paused and wb!=null and not wb.applied.is_empty() and not wb.busy(true) and not wb.step_pending
func tick() -> int:
	return host.latest_snapshot.tick_index if host.latest_snapshot!=null else -1
func die(reason: String) -> void:
	printerr("EPIPHYTE_GRAPH_FAIL ",reason)
	if is_instance_valid(host): host.queue_free()
	await process_frame
	quit(1)
func sha(data: PackedByteArray) -> String:
	var h:=HashingContext.new()
	h.start(HashingContext.HASH_SHA256)
	h.update(data)
	return h.finish().hex_encode()
func capture_cells() -> PackedInt32Array:
	var result := {}
	var request: Dictionary = wb.paint_editor.art_context_capture(Rect2i(Vector2i.ZERO,EXTENT),func(r: Dictionary) -> void: result.merge(r))
	if not request.get("ok",false): return PackedInt32Array()
	if not await wait_for(func() -> bool: return not result.is_empty()): return PackedInt32Array()
	if result.get("status","")!="completed" or int(result.get("source",{}).get("tick",-1))!=tick(): return PackedInt32Array()
	return result.get("materials",PackedInt32Array())
func measure(cells: PackedInt32Array) -> Dictionary:
	var row: Dictionary={"tick":tick(),"material_sha256":sha(cells.to_byte_array()),"epiphyte_cells":0,"original_host_wood_cells":0,"wood_cells":0,"feed_cells":0,"waste_cells":0,"dust_cells":0,"live_y_extent":null}
	var top:=512
	var bottom:=-1
	for index in range(cells.size()):
		var ident: int=cells[index]
		@warning_ignore("integer_division")
		var y: int=index/512
		var x: int=index%512
		match ident:
			193:
				row.epiphyte_cells+=1
				top=mini(top,y)
				bottom=maxi(bottom,y)
			7:
				row.wood_cells+=1
				if x>=160 and x<352 and y>=78 and y<80: row.original_host_wood_cells+=1
			139: row.feed_cells+=1
			140: row.waste_cells+=1
			14: row.dust_cells+=1
	if bottom>=0: row.live_y_extent=[top,bottom]
	return row
func capture_frame(case: String,target: int) -> bool:
	for i in range(3): await RenderingServer.frame_post_draw
	var image: Image=root.get_texture().get_image()
	if image==null or image.is_empty() or image.get_size().x<500: return false
	return image.save_png(out.path_join("%s-t%04d.png"%[case,target]))==OK
func run() -> void:
	var args:=OS.get_cmdline_user_args()
	if args.size()<2: await die("arguments: fixture directory, output directory [case]"); return
	out=args[1]
	ProjectSettings.set_setting("cybersand/native_worker_threads",1)
	var bridge: Object=ClassDB.instantiate(&"CyberDemoBridge")
	if bridge==null or DisplayServer.get_name()=="headless": await die("native graphical bridge unavailable");return
	set_meta("cybersand_feature","shared_workbench")
	host=load("res://main.tscn").instantiate()
	var water:Dictionary=ClassDB.class_call_static(&"CyberNativeCellWorld",&"gameplay_water_options")
	water.workbench_wave_flow=false
	for k: String in water.keys():
		if k.begins_with("workbench_wave_") and k!="workbench_wave_flow": water.erase(k)
	host.workbench_water_options=water
	root.add_child(host)
	current_scene=host
	if not await wait_for(func() -> bool: wb=host.shared_workbench;return ready()):
		await die("workbench not ready");return
	var records:=[]
	for case: String in CASES:
		if args.size()>2 and args[2]!=case: continue
		var raw:=FileAccess.get_file_as_bytes(args[0].path_join(case).path_join("plane.v2"))
		var label:="AtlasEpiphyte_"+case
		var authored:=sha(raw)
		if raw.size()!=EXTENT.x*EXTENT.y*3: await die("invalid plane");return
		var error:=Baseline.write_named(label,Setup.fresh(bridge.default_liquid_policy(),EXTENT),{"schema":2,"extent":EXTENT,"cells":raw,"sha256":authored})
		if not error.is_empty(): await die(error);return
		var saved:=Baseline.read_named(label)
		if not saved.get("flattened",false) or saved.baseline.cells!=raw: await die("saved baseline mismatch");return
		wb._name.text=label
		if not wb.load_setup() or not await wait_for(func() -> bool: return ready() and tick()==0 and Setup.extent_of(wb.applied)==EXTENT):
			await die("ordinary load refused "+str(wb.message));return
		wb.set_camera(0)
		wb._set_view(Vector2(144,64),Vector2i(224,115))
		var initial:=await capture_cells()
		if initial.size()!=262144: await die("initial capture missing");return
		for i in range(initial.size()):
			if initial[i]!=(raw[3*i]+(raw[3*i+1]<<8)): await die("authored IDs differ at "+str(i));return
		var rows:=[]
		var cut_applied:=false
		for target: int in TICKS:
			while tick()<target:
				if case=="cut" and tick()==1024 and not cut_applied:
					var points:=PackedInt32Array()
					for y in range(78,80):
						for x in range(160,352): points.append_array(PackedInt32Array([x,y,0]))
					if not wb.paint_editor.commit_cells(points,"Remove host beam") or not await wait_for(func() -> bool: return ready() and not wb.paint_editor.busy()):
						await die("ordinary cut not admitted "+str(wb.message));return
					var edited:=await capture_cells()
					if edited.size()!=initial.size(): await die("cut capture missing");return
					for y in range(78,80):
						for x in range(160,352):
							if edited[y*512+x]!=0: await die("host beam remained");return
					cut_applied=true
				if not wb.step_once() or not await wait_for(func() -> bool: return ready()):
					await die("step refused at "+str(tick())+" "+str(wb.message));return
			if tick()!=target: await die("tick overrun");return
			var cells:=await capture_cells()
			if cells.size()!=initial.size(): await die("full material capture missing");return
			var row:=measure(cells)
			rows.append(row)
			print("EPIPHYTE_GRAPH_SAMPLE ",case," ",JSON.stringify(row))
			if target in CAPTURE and not await capture_frame(case,target): await die("framebuffer missing");return
		if case=="cut" and not cut_applied: await die("cut never applied");return
		wb._name.text=label
		if not wb.load_setup() or not await wait_for(func() -> bool: return ready() and tick()==0):
			await die("ordinary reload refused");return
		var reset:=await capture_cells()
		if reset!=initial: await die("complete authored material reset differs");return
		records.append({"case":case,"authored_sha256":authored,"initial_and_reset_material_sha256":sha(initial.to_byte_array()),"cut_applied":cut_applied,"rows":rows})
		var file:=FileAccess.open(out.path_join(case+"-receipt.json"),FileAccess.WRITE)
		if file==null: await die("receipt unavailable");return
		file.store_string(JSON.stringify(records.back(),"\t")+"\n")
		file.close()
		print("EPIPHYTE_GRAPH_PASS ",case)
	host.queue_free()
	await process_frame
	await process_frame
	quit(0)
