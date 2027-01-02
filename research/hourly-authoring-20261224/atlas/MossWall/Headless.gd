extends SceneTree
func _initialize() -> void: run.call_deferred()
func count_at(world: Variant, origin: Vector2i, extent: Vector2i, ident: int) -> int:
	var s: Dictionary=world.diagnostic_snapshot(origin,extent)
	return int(s.counts[ident]) if s.counts.size()>ident else -1
func run() -> void:
	var cases: Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://cases.json"))
	var bridge: Variant=ClassDB.instantiate(&"CyberDemoBridge")
	if bridge==null: quit(4);return
	var policy: PackedInt32Array=bridge.default_liquid_policy()
	for case: String in cases:
		var world: Variant=ClassDB.instantiate(&"CyberNativeCellWorld")
		if not world.diagnostic_reset({"workers":1,"extent":Vector2i(512,512),"liquid_policy":policy,"wave_flow":false}): quit(1);return
		world.set_simulation_window_enabled(true)
		world.set_simulation_window(Vector2i.ZERO,Vector2i(512,512),0,0)
		for row: Array in cases[case]:
			if not world.diagnostic_fill_rect(Vector2i(int(row[0]),int(row[1])),Vector2i(int(row[2]),int(row[3])),int(row[4])): quit(2);return
		for t: int in [0,32,96,192]:
			while int(world.tick_index)<t:
				if not world.simulation_tick(): quit(3);return
			var snap: Dictionary=world.diagnostic_snapshot(Vector2i.ZERO,Vector2i(512,512))
			var count: Dictionary={}
			for i in range(snap.counts.size()):
				if snap.counts[i]>0: count[str(i)]=snap.counts[i]
			var zones: Dictionary={
				"above_ledge":count_at(world,Vector2i.ZERO,Vector2i(512,280),14),
				"under_ledge":count_at(world,Vector2i(0,284),Vector2i(512,116),14),
				"ledge_contact":count_at(world,Vector2i(192,264),Vector2i(128,16),14),
				"spawn":count_at(world,Vector2i(248,232),Vector2i(16,4),14),
				"receiver":count_at(world,Vector2i(0,385),Vector2i(512,15),14)
			}
			print("MOSS ",case," ",t," ",JSON.stringify({"counts":count,"zones":zones,"hash":world.get_physical_state_hash()}))
		world=null
	quit(0)
