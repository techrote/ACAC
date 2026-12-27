# Wide City | Operable Counterflow shutter

The eastern counterflow shaft can start closed, be edited open in paused Workbench, then be crossed by the same Drifter. It no longer needs the pre-opened practice geometry for this workflow. The accepted west return, lower road, map source and ordinary controls are unchanged. This is a Workbench terrain edit, not an in-flight switch or an engine patch.

## Author and replay

- Start from the existing `exchange-counterflow` recipe and pinned Wide City Workbench baseline. Keep `WIDE_COUNTERFLOW_OPEN` unset or set to 0. Use Drifter #5 in the lower Pump approach at (2181, 340) in the disposable practice profile.
- To do it by hand, fly into the lower shaft, stop under the shutter, and pause. In Workbench select Empty and use Filled Rectangle from (2016,245) through (2071,249), inclusive. Wait for the edit receipt before resuming. Fly through the opening into the upper Exchange gallery. No move or re-spawn is needed at the opening.
- For the scripted witness, in the published Counterflow `roundtrip.gd` replace the existing `interlock_open` function (leave `interlock_fly` and the remaining fixture intact) with the fragment below. The bounded capture and per-edit receipt use ordinary Workbench APIs. The script refuses to cut a region that is not the exact full copper shutter; it does not weaken any editor fence.

```gdscript
func shutter_sample(area: Rect2i) -> Dictionary:
	var result := {}
	if not wb.paint_editor.art_context_capture(area,func(r: Dictionary) -> void: result.merge(r)):
		return result
	var deadline := Time.get_ticks_msec()+10000
	while result.is_empty() and Time.get_ticks_msec()<deadline:
		await process_frame
	return result

func interlock_open(area: Rect2i) -> bool:
	for i in range(3):
		await process_frame
	var before:=await shutter_sample(area)
	var old:PackedInt32Array=before.get("materials",PackedInt32Array())
	if before.get("status","")!="completed" or old.size()!=area.get_area() or old.count(53)!=area.get_area():
		print("SHUTTER_BEFORE_REFUSED ",before.get("status","")," ",old.size()," ",old.count(53))
		return false
	var cut:=PackedInt32Array()
	for y in range(area.position.y,area.end.y):
		for x in range(area.position.x,area.end.x):
			cut.append_array(PackedInt32Array([x,y,0]))
	var done:={}
	var listener:=func(token: int, receipt: Dictionary) -> void:
		if token==8301:done.merge(receipt)
	wb.paint_editor.cells_operation_finished.connect(listener)
	var admitted:bool=wb.paint_editor.commit_cells(cut,"Release Counterflow shutter",8301)
	var deadline:=Time.get_ticks_msec()+10000
	while admitted and done.is_empty() and Time.get_ticks_msec()<deadline:
		await process_frame
	wb.paint_editor.cells_operation_finished.disconnect(listener)
	if not admitted or done.get("status","")!="completed" or not await ready():
		print("SHUTTER_EDIT_REFUSED ",JSON.stringify(done))
		return false
	var after:=await shutter_sample(area)
	var now:PackedInt32Array=after.get("materials",PackedInt32Array())
	var passed:bool=after.get("status","")=="completed" and now.size()==area.get_area() and now.count(0)==area.get_area()
	print("LIVE_SHUTTER_RECEIPT ",JSON.stringify({"before_copper":old.count(53),"after_empty":now.count(0),"before_tick":before.get("source",{}).get("tick",-1),"after_tick":after.get("source",{}).get("tick",-1),"edit":done.get("status",""),"passed":passed}))
	return passed
```

## Proof

The shut copper panel stopped the real Drifter at y=253.50 after a 420-tick approach. In the same paused world at tick 421, the native edit receipt replaced all 280 copper cells with Empty, verified before and after. Drifter then reached the upper gallery at (1927.29, 162.89) in 420 ticks and returned to lower Pump at (2174.96, 338.21) in 785 more. Headless and isolated GTX 1650 Super Compatibility runs agreed on every recorded route sample and the cut receipt. The source fixture uses native input injection, not human play. No west loop replay, live map publication or raw captures in the repository.

Rendered evidence digests:

- `closed-interlock.png`: `9733a3a65a0a89a72f9de960f342bdb743fd7cc293a311220c903466d104918a`
- `lower-pump-return.png`: `ea64472f248fdb9f76c9779bdf336c3c5138091cd215787fc2f587d8a495f7e6`
- `upper-exchange-arrival.png`: `09f9ec44501bb9f16fc5a60437183b0e6d1bd8488509ac76eb1c94e072cb0815`
