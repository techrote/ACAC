extends SceneTree
const Contract = preload("res://scripts/microscenario_contract.gd")
var bridge:Object
func _initialize()->void:
	var args:=OS.get_cmdline_user_args()
	bridge=ClassDB.instantiate(&"CyberDemoBridge")
	var world:=make(Vector2i(512,512),FileAccess.get_file_as_bytes(args[0]),args[1],4,true)
	if world==null:quit(1);return
	var tick:=0
	var rows:Array=[]
	for target:int in [0,48,128,256,512,768,1024]:
		while tick<target:
			world.water_driver_before_tick()
			if not world.simulation_tick():quit(1);return
			tick+=1
		var rr:Array=[]
		for offset:int in [20]:
			var m:Dictionary={"mesh":0,"max_mesh_a":0,"brine":0,"active_probes":0,"bolt":[],"sand":0,"released":0}
			for x:int in range(1729,1745):
				var c:Dictionary=bridge.inspect_cell(world,Vector2i(x-1728+offset,341-310+50))
				if c.material==316:
					m.mesh+=1;m.max_mesh_a=maxi(m.max_mesh_a,c.state_a)
			for y:int in range(335,370):
				for x:int in range(1752,1772):
					var c:Dictionary=bridge.inspect_cell(world,Vector2i(x-1728+offset,y-310+50))
					if c.material==24:m.brine+=1
					if c.material==287 and c.state_a>=240:m.active_probes+=1
			var gate:Dictionary=bridge.inspect_cell(world,Vector2i(1786-1728+offset,346-310+50))
			m.bolt=[gate.material,gate.state_a,gate.state_b]
			for y:int in range(335,367):
				for x:int in range(1777,1791):
					var c:Dictionary=bridge.inspect_cell(world,Vector2i(x-1728+offset,y-310+50))
					if c.material==2:
						m.sand+=1
						if y>346:m.released+=1
			rr.append(m)
		rows.append({"tick":tick,"arms":rr})
		print("LOCAL ",JSON.stringify(rows[-1]))
	var f:=FileAccess.open(args[2],FileAccess.WRITE);f.store_string(JSON.stringify(rows,"  "));f.close()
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




