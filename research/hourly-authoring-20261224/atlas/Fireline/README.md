# Fireline: a working oil path and three controls

An operable, unlabelled Workbench comparison of the same four narrow bays. From left to right:
1. **Open and lit.** Fire at the small left inlet, oil in the raceway, then a downstream wood witness. Wicker sits above the fuel.
2. **Firebreak.** A metal wall interrupts the oil as well as the open path. The left side still burns; the far side does not light in 192 turns.
3. **Water charge.** Water falls onto the lit raceway. There is less fire overall, but the far end still lights. A small dose is not a reliable shutoff.
4. **No starter.** Oil moves but never lights in the measured window. Paint Fire at the inlet in a disposable copy to explore how a missing input changes the chain.

On the verified run, the open bay's far end contained 19 Fire cells at turn 96 and 43 at 192. The divided and unlit far ends both stayed at zero at every measured turn. The wet far end reached 21 and 58, even as total visible Fire fell from the open bay's 204 to 130 at turn 192. These are sampled cells, not flame temperature or exact fuel mass. The right-hand wood and the Wicker stayed in place in each bay; **do not use Wicker as a fuse or promise that a picture of flame means the stock burns through**. A useful authored puzzle here is using a proper oil cutoff to protect a route, not assuming every nearby flammable-looking material lights. Next compare a continuous cutoff against a few different water delivery positions or rates in a separate copy.

## Replay and edit

Run `python make.py <scratch>` in a new writable folder. Run `Suite.gd` with the pinned Windows Workbench (source `047a8d743f8f`; select Compatibility to reproduce these captures). Set `LIVING_ATLAS_ROOT=<scratch>` and, on a separate graphical run, `LIVING_ATLAS_FRAMES=<scratch>/Render` (create that folder and write `native-render.log` there). `python verify.py <scratch>` confirms matches and hashes. The suite writes a named **OilRacewayGrid** start in the isolated profile. Open that start, use Step for the short comparison and reload to reset. In a copy, the left inlet for bay four spans x392–409 near y274–281. Use the normal Paint panel to add a starter or edit the gap. Five real captures were verified; no PNGs or raw saved planes are committed.
