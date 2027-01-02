extends SceneTree
const Contract = preload("res://scripts/microscenario_contract.gd")
var bridge: Object
func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	bridge = ClassDB.instantiate(&"CyberDemoBridge")
	var world := make(Vector2i(512,512),FileAccess.get_file_as_bytes(args[0]),args[1],6,true)
	if world == null: quit(1); return
	var tick := 0
	var records := []
	for target: int in [0,1,4,8,16,24,32,48,64,80,96,112,128,160,256,512]:
		while tick<target:
			world.water_driver_before_tick()
			if not world.simulation_tick():
				printerr("PROBE FAIL at ",tick);quit(1);return
			tick+=1
		var row := {"tick":tick,"sensors":[],"bolt":[],"lower_wire":[],"upper_wire":[],"sensor_oil":[],"cart_wire":[]}
		for i in range(3):
			var base := 15+162*i
			var sensor: Array = []
			for x in range(base+129,base+149):
				var q: Dictionary=bridge.inspect_cell(world,Vector2i(x,284))
				sensor.append(q)
			row.sensors.append(sensor)
			var oil: Array=[]
			for x in range(base+129,base+149):
				oil.append(bridge.inspect_cell(world,Vector2i(x,283)))
			row.sensor_oil.append(oil)
			row.cart_wire.append(bridge.inspect_cell(world,Vector2i(base+138,236)))
			row.bolt.append(bridge.inspect_cell(world,Vector2i(base+137,236)))
			row.lower_wire.append(bridge.inspect_cell(world,Vector2i(base+149,270)))
			row.upper_wire.append(bridge.inspect_cell(world,Vector2i(base+149,245)))
		records.append(row)
		print("PROBE ",tick," ", JSON.stringify(row))
		if world.has_failed():quit(1);return
	var f:=FileAccess.open(args[2],FileAccess.WRITE)
	f.store_string(JSON.stringify(records)+"\n")
	print("PROBE PASS")
	f.close()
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

