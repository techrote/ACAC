extends SceneTree
func _initialize() -> void: run.call_deferred()
func run() -> void:
	var bridge: Variant=ClassDB.instantiate(&"CyberDemoBridge")
	var policy: PackedInt32Array=bridge.default_liquid_policy()
	for arm: Array in [[7,true],[1,true],[7,false]]:
		var partner: int=arm[0]
		var has_fungus: bool=arm[1]
		var world: Variant=ClassDB.instantiate(&"CyberNativeCellWorld")
		if not world.diagnostic_reset({"workers":1,"extent":Vector2i(512,512),"liquid_policy":policy,"wave_flow":false}): quit(1);return
		world.set_simulation_window_enabled(true)
		world.set_simulation_window(Vector2i.ZERO,Vector2i(512,512),0,0)
		for row: Array in [[8,16,1,24,1],[56,16,1,24,1],[8,39,49,1,1],[20,30,20,9,partner]]:
			if not world.diagnostic_fill_rect(Vector2i(row[0]+224,row[1]+224),Vector2i(row[2],row[3]),row[4]): quit(2);return
		if has_fungus and not world.diagnostic_fill_rect(Vector2i(253,258),Vector2i(1,1),18): quit(2);return
		for t: int in [0,16,64,128]:
			while int(world.tick_index)<t:
				if not world.simulation_tick(): quit(3);return
			var snap: Dictionary=world.diagnostic_snapshot(Vector2i.ZERO,Vector2i(512,512))
			print("FUNGUS ",partner," ",has_fungus," ",t," ",JSON.stringify({"fungus":snap.counts[18],"wood":snap.counts[7],"wall":snap.counts[1],"hash":world.get_physical_state_hash()}))
		world=null
	quit(0)

