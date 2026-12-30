extends SceneTree
const Contract = preload("res://scripts/microscenario_contract.gd")
var bridge: Object
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	bridge=ClassDB.instantiate(&"CyberDemoBridge")
	var world:=make(Vector2i(512,512),FileAccess.get_file_as_bytes(args[0]),args[1],6,true)
	if world==null: quit(1);return
	var tick:=0
	var rows: Array=[]
	for target: int in [0,1,4,8,16,32,48,64,96,112,128,144,160,192,224,256,384,512]:
		while tick<target:
			world.water_driver_before_tick()
			if not world.simulation_tick(): printerr("PROBE FAIL ",tick);quit(1);return
			tick+=1
		var r: Dictionary={"tick":tick,"mesh":[],"above":[],"below":[],"bladder":[],"substrate":[],"protected":[]}
		for i in range(3):
			var base:=15+i*162
			var mesh: Array=[];var above: Array=[];var below: Array=[]
			for x in range(base+131,base+147):
				mesh.append(bridge.inspect_cell(world,Vector2i(x,246)))
				above.append(bridge.inspect_cell(world,Vector2i(x,245)))
				below.append(bridge.inspect_cell(world,Vector2i(x,247)))
			r.mesh.append(mesh);r.above.append(above);r.below.append(below)
			var bl: Array=[];var sub: Array=[]
			for x in [base+132,base+136,base+140]:
				bl.append(bridge.inspect_cell(world,Vector2i(x,249)))
				sub.append(bridge.inspect_cell(world,Vector2i(x,250)))
			r.bladder.append(bl);r.substrate.append(sub)
			r.protected.append([bridge.inspect_cell(world,Vector2i(base+145,249)),bridge.inspect_cell(world,Vector2i(base+145,250))])
		rows.append(r)
		print("PROBE ",tick)
		if world.has_failed():quit(1);return
	var f:=FileAccess.open(args[2],FileAccess.WRITE)
	f.store_string(JSON.stringify(rows)+"\n");f.close()
	print("PROBE PASS")
	quit(0)
func make(extent: Vector2i, raw: PackedByteArray, sha: String, workers: int, wave: bool) -> Object:
	var world: Object = ClassDB.instantiate(&"CyberNativeCellWorld")
	var d := Contract.base(Contract.WORKBENCH_ID)
	d.schema_version = 2
	d["extent"] = [extent.x,extent.y]
	d["presentation"] = {"title":"Atlas","instructions":"Atlas","duration_ticks":1,"baseline":"workbench","profile":"panorama","regions":[]}
	d.tools = ["paint","erase"]
	d.interest = {"policy":"fixed","region":[0,0,extent.x,extent.y]}
	d.execution.cadence_lod_enabled = false
	var checked := Contract.validate(d)
	if not checked.ok: print("RA FAIL contract ",checked.error); return null
	var o: Dictionary = ClassDB.class_call_static(&"CyberNativeCellWorld",&"gameplay_water_options")
	o.merge({"workbench_extent":extent,"workbench_response":"LA-SELECTIVE","workbench_worker_threads":workers,
		"workbench_sample":{"session":1,"epoch":1,"states":PackedFloat64Array(),"geometry":PackedFloat64Array(),"bodies":[],"emitters":[]},
		"definition_hash":checked.hash,"intent":"exploratory","seed":d.seed,"region":PackedInt32Array([0,0,extent.x,extent.y]),
		"cadence_lod_enabled":false,"workbench_material_baseline":{"schema":2,"extent":extent,"cells":raw,"sha256":sha,"edits":[]}},true)
	if not wave:
		o["workbench_wave_flow"] = false
		for k: String in o.keys():
			if k.begins_with("workbench_wave_") and k != "workbench_wave_flow": o.erase(k)
	if o.get("workbench_wave_flow",false): o["workbench_wave_substeps"] = 2
	var token: int = bridge.prepare_liquid_world(world,PackedInt32Array(),checked.transport.packed,
		PackedInt32Array(checked.definition.water_semantics),PackedInt32Array(),bridge.default_liquid_policy(),o)
	if token <= 0 or not bridge.commit_liquid_world(world,token):
		print("RA FAIL prepare ",bridge.get_last_error()); return null
	world.set_simulation_window(Vector2i.ZERO,extent,16,16)
	world.set_simulation_window_enabled(true)
	return world

