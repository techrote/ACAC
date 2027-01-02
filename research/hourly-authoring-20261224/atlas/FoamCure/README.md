# Foam Cure: dry expansion and shallow-water contact

Three 512 x 512 Workbench fixtures share the same Metal tray
(material ID 28). DryFoam and WetFoam start with three equally spaced
one-cell Reactive Foam (163) dots; WetFoam has an eight-cell-deep Water
bed immediately below them. WetBlank has the same Water but no foam.

| Tick | Dry Foam / Aerogel | Wet Foam / Aerogel |
| --- | ---: | ---: |
| 0 | 3 / 0 | 3 / 0 |
| 8 | 22 / 0 | 23 / 0 |
| 24 | 8 / 120 | 8 / 94 |
| 48 | 8 / 120 | 4 / 98 |
| 96 | 0 / 128 | 0 / 102 |
| 160 | 0 / 128 | 0 / 102 |

Both expand and turn into Aerogel (137). The wet setup yields fewer
settled Aerogel cells and has less uncured foam at tick 48. The
samples do not establish the exact tick of complete cure or isolate
the effect of contact from the smaller available expansion space.
The native stills show three pale clusters above the tray floor in the dry arm and perched along the blue waterline in the wet arm. The blank made neither material. Both wet trays kept 544 occupied
Water cells at all sample ticks; this is not a water mass or
real-world reaction measurement.

Generate with make.py. Run Suite.gd in an isolated native Workbench
(validated build 047a8d743f8f), setting LIVING_ATLAS_ROOT to the fixture
directory. Leave LIVING_ATLAS_SELECT empty to load all three. Use
LIVING_ATLAS_FRAMES pointing to Render for the graphical run only.
verify.py checks identical headless / GTX 1650 SUPER Compatibility
crop samples, full authored-plane round trip and reset, and eighteen
1440 x 900 capture digests. No renderer or engine change.

