extends SceneTree
# Actual graphical Workbench witness. Uses the ordinary native Step, cells-plan
# brush, named baseline reader/writer and live viewport, never reconstructs images.
const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const EXTENT := Vector2i(512,512)
const TICKS := [0,32,96,192]
const CAPTURE := [0,32,96,192]
const CASES := ["moss_ledge","plain_ledge","moss_open"]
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
	printerr("MOSS_GRAPH_FAIL ",reason)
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
	var row: Dictionary={"tick":tick(),"material_sha256":sha(cells.to_byte_array()),"counts":{},"dust_bounds":[512,512,-1,-1],"zones":{"above_ledge":0,"ledge_contact":0,"receiver":0,"spawn":0,"under_ledge":0}}
	for index in range(cells.size()):
		var ident: int=cells[index]
		var key:=str(ident)
		row.counts[key]=int(row.counts.get(key,0))+1
		if ident==14:
			@warning_ignore("integer_division")
			var y: int=index/512
			var x:=index%512
			row.dust_bounds[0]=mini(row.dust_bounds[0],x)
			row.dust_bounds[1]=mini(row.dust_bounds[1],y)
			row.dust_bounds[2]=maxi(row.dust_bounds[2],x)
			row.dust_bounds[3]=maxi(row.dust_bounds[3],y)
			if y<280: row.zones.above_ledge+=1
			if x>=192 and x<320 and y>=264 and y<280: row.zones.ledge_contact+=1
			if y>=385 and y<400: row.zones.receiver+=1
			if x>=248 and x<264 and y>=232 and y<236: row.zones.spawn+=1
			if y>=284 and y<400: row.zones.under_ledge+=1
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
		var label:="AtlasMossWall_"+case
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
		wb._set_view(Vector2(256,320),Vector2i(224,202))
		var initial:=await capture_cells()
		if initial.size()!=262144: await die("initial capture missing");return
		for i in range(initial.size()):
			if initial[i]!=(raw[3*i]+(raw[3*i+1]<<8)): await die("authored IDs differ at "+str(i));return
		var rows:=[]
		for target: int in TICKS:
			while tick()<target:
				if not wb.step_once() or not await wait_for(func() -> bool: return ready()):
					await die("step refused at "+str(tick())+" "+str(wb.message));return
			if tick()!=target: await die("tick overrun");return
			var cells:=await capture_cells()
			if cells.size()!=initial.size(): await die("full material capture missing");return
			var row:=measure(cells)
			rows.append(row)
			print("MOSS_GRAPH_SAMPLE ",case," ",JSON.stringify(row))
			if target in CAPTURE and not await capture_frame(case,target): await die("framebuffer missing");return
		wb._name.text=label
		if not wb.load_setup() or not await wait_for(func() -> bool: return ready() and tick()==0):
			await die("ordinary reload refused");return
		var reset:=await capture_cells()
		if reset!=initial: await die("complete authored material reset differs");return
		records.append({"case":case,"authored_sha256":authored,"initial_and_reset_material_sha256":sha(initial.to_byte_array()),"rows":rows})
		var file:=FileAccess.open(out.path_join(case+"-receipt.json"),FileAccess.WRITE)
		if file==null: await die("receipt unavailable");return
		file.store_string(JSON.stringify(records.back(),"\t")+"\n")
		file.close()
		print("MOSS_GRAPH_PASS ",case)
	host.queue_free()
	await process_frame
	await process_frame
	quit(0)



