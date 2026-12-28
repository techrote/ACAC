# Drop Quench

Two editable 512 × 512 Workbench boards compare Cork (91) and Paper Screen (94)
mounted beside the same lower oil tray. The sequence is: light the tray, leave
the reservoir isolated for 32 ticks, then open its gate and see whether the
discharged water preserves the tray. The controls tell apart the water, the
physical opening, and the presence of flame.

From left to right: sealed reservoir and lit tray; opened reservoir and lit
tray; opened dry reservoir and lit tray; opened reservoir and unlit tray.
All four start with 648 Oil cells and 180 cells of the selected stock. The gates are ordinary removable Metal built into the board. At tick 32 remove the middle of the last three: inclusive y=242..245
and x=172..210, 294..332, 416..454. The first gate stays intact. The edit
receipt confirms 468 cells removed at the same paused tick. Play or step to
watch the result. Load the original start to reset.

| Tick 144, both stock versions | Sealed / lit | Open wet / lit | Open dry / lit | Open wet / unlit |
| --- | ---: | ---: | ---: | ---: |
| Water below the reservoir | 0 | 1535 | 0 | 1698 |
| Fire | 380 | 13 | 370 | 0 |
| Steam | 0 | 390 | 0 | 0 |
| Oil remaining | 129 | 648 | 97 | 648 |

At tick 256 the open wet lit bay still had 648 Oil cells, versus 9 sealed and
7 open dry. It still had 14 Fire cells, so this is fuel preservation and
suppression, not full extinguishment. Cork and Paper Screen both retained
all 180 cells in every bay. Neither was placed in direct contact with the
source flame. This verifies each placement on these exact starts, not
material-specific resistance, fuel mass, or real-world behavior.

Rebuild with 'python make.py' in a writable copy and run Suite.gd against
the pinned Workbench at 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 with
LIVING_ATLAS_ROOT set to that copy. Set LIVING_ATLAS_FRAMES to a scratch
folder for the graphical run. 'python verify.py' compares both complete
material resets and headless/graphical counts. No raw boards, private
captures or device saves belong in Git.
