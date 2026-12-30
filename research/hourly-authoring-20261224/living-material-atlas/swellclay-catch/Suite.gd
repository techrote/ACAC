extends SceneTree

const Setup = preload("res://scripts/workbench_setup.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const POCKET := Rect2i(10,148,490,353)
const TICKS := [0, 96, 160, 240, 320, 480, 520, 600, 760, 1000, 1300]
const CAPTURE_TICKS := [0, 480, 600, 760, 1000, 1300]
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
	var coal: Array[int] = [0,0,0]
	var bloom: Array[int] = [0,0,0]
	var steel: Array[int] = [0,0,0]
	var lava: Array[int] = [0,0,0]
	var furnace_coal: Array[int] = [0,0,0]
	var furnace_dust: Array[int] = [0,0,0]
	var ice: Array[int] = [0,0,0]
	var water: Array[int] = [0,0,0]
	var steam: Array[int] = [0,0,0]
	var fire: Array[int] = [0,0,0]
	var swell: Array[int] = [0,0,0]
	var swollen: Array[int] = [0,0,0]
	var lower_water: Array[int] = [0,0,0]
	var lower_coal: Array[int] = [0,0,0]
	var coal_cells := []
	var coal_receiver: Array[int] = [0,0,0]
	var lava_receiver: Array[int] = [0,0,0]
	for v in range(POCKET.size.y):
		for u in range(POCKET.size.x):
			var c: int = cells[v*POCKET.size.x+u]
			var wx := POCKET.position.x+u
			var wy := POCKET.position.y+v
			if wx<15 or wx>=501: continue
			var bay := floori((wx-15)/162.0)
			if c==27 and wy>225 and wy<390: coal[bay]+=1
			if wy>=478:
				if c==233: swell[bay]+=1
				if c==234: swollen[bay]+=1
				if c==3: lower_water[bay]+=1
				if c==27: lower_coal[bay]+=1
			if wy>=401:
				if c==27: furnace_coal[bay]+=1
				if c==14: furnace_dust[bay]+=1
				if c==9: ice[bay]+=1
				if c==3: water[bay]+=1
				if c==22: steam[bay]+=1
				if c==6: fire[bay]+=1
			if c==268 and wy==289: bloom[bay]+=1
			if c==62 and wy==289: steel[bay]+=1
			if c==8: lava[bay]+=1
			if wy>=315 and wy<390 and c==27:
				coal_receiver[bay]+=1
				if bay==0: coal_cells.append(Vector2i(wx,wy))
			if wy>=315 and wy<390 and c==8: lava_receiver[bay]+=1
	var digest := HashingContext.new()
	digest.start(HashingContext.HASH_SHA256)
	digest.update(cells.to_byte_array())
	if tick()==480: set_meta("stock",coal_cells)
	return {"swell":swell,"swollen":swollen,"lower_water":lower_water,"lower_coal":lower_coal,"furnace_coal":furnace_coal,"furnace_dust":furnace_dust,"ice":ice,"water":water,"steam":steam,"fire":fire,"coal_below_screen":coal,"bloom":bloom,"steel":steel,"lava":lava,"coal_receiver":coal_receiver,"lava_receiver":lava_receiver,"tick":tick(),"crop_sha256":digest.finish().hex_encode()}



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
			wb._set_view(Vector2(10,148),Vector2i(490,353))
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
			if target==160:
				if row.steel!=[68,68,0] or row.bloom!=[0,0,68]:
					await report_failure("formation incomplete "+JSON.stringify(row));return
				var cells := PackedInt32Array()
				for y in [289,293]:
					for i in range(3):
						if y==289 and i==1: continue
						for x in range(15+162*i+55,15+162*i+95):
							cells.append_array(PackedInt32Array([x,y,0]))
				var result := {}
				wb.paint_editor.cells_operation_finished.connect(func(token: int, receipt: Dictionary) -> void: result.merge(receipt),CONNECT_ONE_SHOT)
				if not wb.paint_editor.commit_cells(cells,"Cut formed plate and open drain socket",1001):
					await report_failure("cut refused");return
				if not await wait_for(func() -> bool: return not result.is_empty() and not wb.paint_editor.busy() and not host.simulation_worker.paint_state().busy):
					await report_failure("cut not completed "+str(wb.message)+" "+str(wb.paint_editor.last_receipt));return
				var receipt: Dictionary=result
				print("CUT ",receipt.get("status")," ",receipt.get("reason")," ",receipt.get("changed"))
				if receipt.get("status")!="completed":
					await report_failure("cut not admitted "+JSON.stringify(receipt));return
				var cut_row := await sample(int(c.material))
				if cut_row.is_empty() or cut_row.steel!=[28,68,0] or cut_row.bloom!=[0,0,28]:
					await report_failure("cut material readback "+JSON.stringify(cut_row));return
				releases.append({"tick":tick(),"erased_count":cells.size()/3,"after":cut_row})
			if target==480:
				var stock: Array=get_meta("stock")
				if stock.size()!=479: await report_failure("expected recovered 479 coal, got "+str(stock.size()));return
				var erase := PackedInt32Array()
				for pos: Vector2i in stock: erase.append_array(PackedInt32Array([pos.x,pos.y,0]))
				var fill := PackedInt32Array()
				for rr in range(4):
					for b in [0,2]:
						for col in range(60 if b==0 or rr<3 else 59):
							fill.append_array(PackedInt32Array([15+162*b+44+col,471+rr,27]))
				var fire_cells := PackedInt32Array()
				for b in [0,1]: fire_cells.append_array(PackedInt32Array([15+162*b+43,474,6]))
				var batch_index:=1002
				for batch in [erase,fill,fire_cells]:
					var result := {}
					wb.paint_editor.cells_operation_finished.connect(func(token: int, receipt: Dictionary) -> void: result.merge(receipt),CONNECT_ONE_SHOT)
					if not wb.paint_editor.commit_cells(batch,"Meter recovered coal",batch_index): await report_failure("handoff refused");return
					if not await wait_for(func() -> bool: return not result.is_empty() and not wb.paint_editor.busy() and not host.simulation_worker.paint_state().busy): await report_failure("handoff incomplete");return
					print("HANDOFF ",batch_index," ",result.get("status")," ",result.get("reason")," ",result.get("changed"))
					if result.get("status")!="completed" or result.get("changed")!=batch.size()/3: await report_failure("exact batch failed");return
					batch_index+=1
				var after := await sample(int(c.material))
				print("HANDOFF after ",JSON.stringify(after))
				if after.furnace_coal!=[240,0,239]: await report_failure("meter failed");return
				releases.append({"tick":480,"moved":stock.size(),"after":after})

		var first: Dictionary=reads[0]
		var last: Dictionary=reads[-1]
		var ok: bool = first.bloom==[68,68,68] and first.steel==[0,0,0]
		if not ok: await report_failure(label+" outcome "+JSON.stringify(reads));return
		if last.water[1]!=0 or last.water[2]!=0 or last.ice[1]!=128 or last.ice[2]!=128:
			await report_failure("release not isolated "+JSON.stringify(reads));return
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













