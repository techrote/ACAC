# Glass Isolation Wing — selective recovery and independent cooling

This extends the exact Glass Recovery Wing in the 8192 x 512 Wide City map. Prior stages made 68 molten Glass cells from a native Quartz bath and poured almost all into a lower refractory mould, but the hot material remained mixed with Lava. Previous quenching in that common mould made only 22 solid Glass, leaving 46 hot.

## Actual material separation

The pinned archive's native captured mixed mould at the end of pouring showed MoltenGlass at the left edge on rows 425-426, with Lava immediately below on rows 427-428. The source candidate's stock descriptor densities for MoltenGlass and Lava are 2500 and 2600; both are yielding, viscous liquid classes. This is the in-game basis for an elevated local skim, not a general physical or real chemistry claim. The small, one-time fifth ordinary equipment valve opens a two-row side outlet just above the bottom layer. A separate refractory collector sits to the left. Hold the valve open for 704 nominal simulation ticks, then close it before hot Lava follows the viscous melt. Ordinary Workbench device closure moves eligible whole cells to free space; it is not instant through a crowded gate. Here eight gate cells had opened, four closed by the first 16-tick sample, with three displaced and four waiting. The eventual native receipt reported all eight closed, seven displaced, zero waiting and zero trimmed Water. Whole material occupancy remained conserved. This does not assert preservation of the moved cells' exact thermal auxiliary state.

An exploratory copy **without** the independent cold reservoir proves why closure matters: continuous open gives 25 hot/zero Lava in the skimmer at t2752, but 49 hot and six Lava there at t3520, then 50 hot and 28 Lava at t4288 (11 actual pocket Lava). A held gate admits no product. A closed pulse gives 25 hot and zero Lava in the separate pocket through t4304, with no solid Glass in that run. Selective timing is required; this is not a perfectly discriminating material filter.

## Independent quench and operator steps

The final map adds a sixth finite colder reservoir (312 occupied Water at start) above the new pocket, leaving old Water valve 3 closed. A distinct cold gate opens only after the fifth gate has actually sealed and the pocket is free of Lava. No new Quartz, Lava, Glass, MoltenGlass or Solution is painted. Only the normal authored start and stock valves are used.

1. Start the named editable map. Keep valves 1 and 3 closed. Run 896 nominal simulated ticks (~15 simulated seconds).
2. Select valve 2 and toggle to admit Lava. Wait 896 nominal ticks; 68 actual hot Glass cells in the bath.
3. Select valve 4 and toggle to pour down to the original lower mould. Wait 256 ticks; 67/68 molten in mould.
4. Open valve 5 for 704 ticks, then close it. Confirm equipment receipt says closed (all eight sites); wait another 784 nominal ticks through the initial crowded closure and isolated settling.
5. Open valve 6. The left pocket now quenches independently of the adjacent hot mould. Continue up to 896 ticks for the final sample. Reset restores the initial authored set-up and all closed gates.

| Nominal stage | Headless skimmer hot / solid | Actual Classic skimmer hot / solid | Cold-held headless hot / solid |
|---|---:|---:|---:|
| t2752 before closing | 27 / 0 | 25 / 0 | 24 / 0 |
| t3536 after sealed settle | 26 / 1 | 25 / 0 | 24 / 0 |
| t3600 (64 ticks after independent Water) | 1 / 26 | 0 / 25 | 24 / 0 |
| t4432 final | 0 / 27 | 0 / 25 | 24 / 0 |

All recovered solid Glass is inside the separated actual pocket, not the channel. Across every sampled stage and all three same-map arms, zero Lava appears in the skimmer or pocket; all 468 Lava remain in the original connected bath/mould region, untouched by the separate quench. All 3,472 combined occupied Solution+Quartz+MoltenGlass+Glass retained, including the left 1,712 stock and old 48 receiver. At least 20 of the total 68 formed hot Glass cells must derive from upstream-grown Quartz beyond the original 48 seed, but individual recovered provenance cannot be inferred from that bound. 3,933 chemical Glass, full 674-cell city floor and prior 44 gate cells remain, six actors retained. The real native Water/Steam occupancy counts are not conserved mass measurements. The two actual positive runs differ modestly in sampled actual tick phase and skimmer yield (27 vs 25) after t2048; start/preheat and through t1792 native region hashes agree. Cold-held control is same exact geometry/start with modestly different actual sampled tick phase. The independent causal conclusion holds across all three: complete solidification of the separated charge with its Water feed, no solid Glass in the cold-held arm. This is pure *Lava exclusion for the measured charge*, not material purity (Solution remains), complete recovery of all 68 or a generalized automatic casting plant.

## Rebuild

Reconstruct from exact Glass Recovery Wing Play using apply-delta.py and bounded delta (980 touched cells), then append the two valves per equipment-delta.json. native-suite.gd is the actual pinned Workbench staged operator witness, not engine modification. Set SUTURE_NOCOLD=1 for matched cold-held witness. The separate exploratory proof described above used the same skimmer geometry before adding independent cold feed; its exact Play hash and stage summaries are recorded. verify-receipts.py confirms the delivered sanitized evidence. Editable named save and native Classic screenshots are delivered privately. The source archive remains the older pinned build, not current-main/Vulkan validation; no claimed human play or actor traversal, no new solver, shader, or automatic sequencing. The right feed remains available for manual experimentation.

