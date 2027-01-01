extends SceneTree
func _initialize() -> void: run.call_deferred()
func run() -> void:
	var bridge: Variant=ClassDB.instantiate(&"CyberDemoBridge")
	var policy: PackedInt32Array=bridge.default_liquid_policy()
	for arm: Array in [["oak_soil",167,56],["spire_soil",168,56],["oak_wall",167,1],["spire_wall",168,1]]:
		var case: String=arm[0]
		var species: int=arm[1]
		var bed: int=arm[2]
		var world: Variant=ClassDB.instantiate(&"CyberNativeCellWorld")
		if not world.diagnostic_reset({"workers":1,"extent":Vector2i(512,512),"liquid_policy":policy,"wave_flow":false}): quit(1);return
		world.set_simulation_window_enabled(true)
		world.set_simulation_window(Vector2i.ZERO,Vector2i(512,512),0,0)
		for row: Array in [[176,340,160,24,bed],[175,364,162,4,1],[256,339,1,1,species]]:
			if not world.diagnostic_fill_rect(Vector2i(row[0],row[1]),Vector2i(row[2],row[3]),row[4]): quit(2);return
		for t: int in [0,128,256,512,1024]:
			while int(world.tick_index)<t:
				if not world.simulation_tick(): quit(3);return
			var snap: Dictionary=world.diagnostic_snapshot(Vector2i.ZERO,Vector2i(512,512))
			var count: Dictionary={}
			for i in range(snap.counts.size()):
				if snap.counts[i]>0: count[str(i)]=snap.counts[i]
			print("TREE ",case," ",t," ",JSON.stringify({"counts":count,"hash":world.get_physical_state_hash()}))
		world=null
	quit(0)

