extends SceneTree
func _initialize() -> void: run.call_deferred()
func run() -> void:
	var bridge: Variant=ClassDB.instantiate(&"CyberDemoBridge")
	var policy: PackedInt32Array=bridge.default_liquid_policy()
	for arm: Array in [[7,true],[1,true],[7,false]]:
		var partner: int=arm[0]
		var has_mite: bool=arm[1]
		var world: Variant=ClassDB.instantiate(&"CyberNativeCellWorld")
		if not world.diagnostic_reset({"workers":1,"extent":Vector2i(64,64),"liquid_policy":policy,"wave_flow":false}): quit(1);return
		world.set_simulation_window_enabled(true)
		world.set_simulation_window(Vector2i.ZERO,Vector2i(64,64),0,0)
		for row: Array in [[8,16,1,24,1],[56,16,1,24,1],[8,39,49,1,1],[20,38,20,1,partner]]:
			if not world.diagnostic_fill_rect(Vector2i(row[0],row[1]),Vector2i(row[2],row[3]),row[4]): quit(2);return
		if has_mite and not world.diagnostic_fill_rect(Vector2i(19,38),Vector2i(1,1),15): quit(2);return
		for t: int in [0,16,64,128]:
			while int(world.tick_index)<t:
				if not world.simulation_tick(): quit(3);return
			var snap: Dictionary=world.diagnostic_snapshot(Vector2i.ZERO,Vector2i(64,64))
			print("MITE ",partner," ",has_mite," ",t," ",JSON.stringify({"mite":snap.counts[15],"wood":snap.counts[7],"wall":snap.counts[1],"hash":world.get_physical_state_hash()}))
		world=null
	quit(0)

