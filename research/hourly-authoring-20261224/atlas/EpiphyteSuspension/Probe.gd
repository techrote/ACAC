extends SceneTree
# Native World material-baseline probe for schema 2. State snapshots are not
# framebuffer captures. No Workbench GUI, shader or real-world plant claim.
const Contract = preload("res://scripts/microscenario_contract.gd")
const Baseline = preload("res://scripts/workbench_material_baseline.gd")
const Setup = preload("res://scripts/workbench_setup.gd")
const TICKS = [0,128,512,1024,1025,1280,1536,2048]
const EXTENT := Vector2i(512,512)
var bridge: Object
func fail(message: String) -> void:
	printerr("SUSPENSION FAIL ", message)
	quit(1)

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size()!=4 or args[3] not in ["intact","cut","no_feed","no_host"]: fail("arguments: case_directory sha256 output case"); return
	var raw := FileAccess.get_file_as_bytes(args[0].path_join("plane.v2"))
	var edits = JSON.parse_string(FileAccess.get_file_as_string(args[0].path_join("edits.json")))
	if raw.size()!=EXTENT.x*EXTENT.y*3 or not edits is Array: fail("input malformed"); return
	bridge = ClassDB.instantiate(&"CyberDemoBridge")
	var label := "AtlasEpiphyte_"+args[3]
	var baseline := {"schema":2,"extent":EXTENT,"cells":raw,"sha256":args[1]}
	var error := Baseline.write_named(label,Setup.fresh(bridge.default_liquid_policy(),EXTENT),baseline)
	if not error.is_empty(): fail("named baseline save: "+error); return
	var reopened := Baseline.read_named(label)
	if not reopened.get("flattened",false) or reopened.baseline.cells!=raw or reopened.baseline.sha256!=args[1]:
		fail("named baseline did not round trip"); return
	var world := make(reopened.baseline.cells,reopened.baseline.sha256)
	if world==null: return
	var f := FileAccess.open(args[2],FileAccess.WRITE)
	if f==null: fail("output unavailable"); return
	var tick := 0
	var initial: PackedByteArray
	for target: int in TICKS:
		while tick<target:
			while not edits.is_empty() and int(edits[0][0])<=tick:
				var e: Array = edits.pop_front()
				for y: int in range(int(e[2]),int(e[2])+int(e[4])):
					for x: int in range(int(e[1]),int(e[1])+int(e[3])):
						world.paint_disc(x,y,0,int(e[5]))
			world.water_driver_before_tick()
			if not world.simulation_tick(): fail("native tick refused: "+str(world.get_tick_index())); return
			tick+=1
		# Wide snapshots have material low byte, visual state, high byte, alpha.
		var packet: Dictionary = world.take_render_snapshot(true,true)
		if world.get_tick_index()!=target or packet.get("channels")!=4 or not packet.get("full_refresh",false):
			fail("snapshot metadata incorrect"); return
		var cells: PackedByteArray = packet.cells
		if cells.size()!=EXTENT.x*EXTENT.y*4: fail("snapshot length"); return
		if target==0: initial=cells.duplicate()
		world.get_water_spray()
		if world.has_failed(): fail("native ledger: "+world.get_last_tick_error()); return
		var z := cells.compress(FileAccess.COMPRESSION_GZIP)
		f.store_32(target); f.store_32(z.size()); f.store_buffer(z)
	f.close()
	if not edits.is_empty(): fail("unscheduled edits"); return
	# Reconstruct from the exact same named baseline after the run and compare
	# every wide published cell. This is an engine reset witness, not a UI one.
	reopened=Baseline.read_named(label)
	if not reopened.get("flattened",false) or reopened.baseline.cells!=raw: fail("baseline changed during test"); return
	var reset := make(reopened.baseline.cells,reopened.baseline.sha256)
	if reset==null: return
	var reset_packet: Dictionary=reset.take_render_snapshot(true,true)
	if reset.get_tick_index()!=0 or reset_packet.get("channels")!=4 or reset_packet.get("cells")!=initial:
		fail("exact fresh material/visual-state reconstruction mismatch"); return
	var reset_file:=FileAccess.open(args[2]+".reset.sha256",FileAccess.WRITE)
	if reset_file==null: fail("reset receipt path"); return
	var digest:=HashingContext.new()
	digest.start(HashingContext.HASH_SHA256)
	digest.update(reset_packet.cells)
	reset_file.store_string(digest.finish().hex_encode()+"\n")
	reset_file.close()
	print("SUSPENSION PASS ", tick, " named save/reopen + exact fresh reset")
	quit(0)

func make(raw: PackedByteArray, sha: String) -> Object:
	var world: Object = ClassDB.instantiate(&"CyberNativeCellWorld")
	var d := Contract.base(Contract.WORKBENCH_ID)
	d.schema_version=2
	d["extent"]=[EXTENT.x,EXTENT.y]
	d["presentation"]={"title":"Atlas","instructions":"Atlas","duration_ticks":1,"baseline":"workbench","profile":"panorama","regions":[]}
	d.tools=["paint","erase"]
	d.interest={"policy":"fixed","region":[0,0,EXTENT.x,EXTENT.y]}
	d.execution.cadence_lod_enabled=false
	var checked := Contract.validate(d)
	if not checked.ok: fail("contract: "+str(checked.error)); return null
	var o: Dictionary=ClassDB.class_call_static(&"CyberNativeCellWorld",&"gameplay_water_options")
	o.merge({"workbench_extent":EXTENT,"workbench_response":"LA-SELECTIVE","workbench_worker_threads":1,
		"workbench_sample":{"session":1,"epoch":1,"states":PackedFloat64Array(),"geometry":PackedFloat64Array(),"bodies":[],"emitters":[]},
		"definition_hash":checked.hash,"intent":"exploratory","seed":d.seed,"region":PackedInt32Array([0,0,EXTENT.x,EXTENT.y]),
		"cadence_lod_enabled":false,"workbench_material_baseline":{"schema":2,"extent":EXTENT,"cells":raw,"sha256":sha,"edits":[]}},true)
	o["workbench_wave_flow"]=false
	for k: String in o.keys():
		if k.begins_with("workbench_wave_") and k!="workbench_wave_flow": o.erase(k)
	var token: int = bridge.prepare_liquid_world(world,PackedInt32Array(),checked.transport.packed,
		PackedInt32Array(checked.definition.water_semantics),PackedInt32Array(),bridge.default_liquid_policy(),o)
	if token<=0 or not bridge.commit_liquid_world(world,token):
		fail("prepare: "+bridge.get_last_error()); return null
	world.set_simulation_window(Vector2i.ZERO,EXTENT,16,16)
	world.set_simulation_window_enabled(true)
	return world
