# Suture ascent: one-way evidence and the westbound return

The 8192 x 512 Suture connector rises from y314 at x5102 to y301 at
x5280. Mounted marker housings are a rear-layer cue only: 196 cells
attached to existing uprights, no new physical opening and no edited
Play bytes. An earlier native uphill comparison ran from x5103: both
arms reached all six checkpoints by tick 164 and matched at 95 common
position/velocity samples. Its concise receipt is included separately.

The new native fixture starts Acrobat #4 at (5284,294) in both variants,
retaining six actor instances, the common authored Play plane and
identical camera/input. It uses the ordinary Workbench action gateway,
not desktop keyboard input or a normal campaign spawn. First, stock held
west with no jump for 2,000 ticks. Its westmost x was 5280.91, with no
grounded crossing even at x5257. The test does not isolate the cause
of the resistance. A separate recovery arm adds a brief normal primary
input at session ticks 8 through 10, without moving any other actor or
editing collision. Neither recovery arm passed x5257. Both stopped
short at x5280.32 westmost, shared all 211 common position/velocity
samples exactly, and reported grounded on every sampled tick 1-420.
This was a jump command, not proof of airborne clearance. The native
still comparisons show the added housings on the ramp, not a new opening.
The paired result and 12 frame hashes are in descent-evidence.json.

Next isolate entry versus ramp interior: try the same controlled heading
from a verified supported start inside the ramp, before considering any
collision changes. Do not label this transition bidirectional.

Rebuild with stage.py OUTPUT STOCK_INPUT (OUTPUT must not exist).
It refuses stale Play, setup or layer bytes before writing. The fixed
stock inputs are listed in stage.py; all three rebuilt outputs matched
the archived candidate byte for byte. In particular, a different room
band with identical Play was refused. Supply both sets of input-layer
files and run descent.gd through the native wide-map Workbench, with
CLASP_WIDE_DATA pointing to those checked inputs, CLASP_RENDER=1 and
CLASP_WIDE_PROOF pointing to a fresh per-arm output folder. Stock uses
CLASP_WIDE_CANDIDATE=0; mounted uses 1. Set CLASP_SUTURE_HOP=1 only for
the recovery pair. Keep CLASP_STATIC, CLASP_SEAM_ENTRANCE and
CLASP_SHOT unset. The verifier reads Stock, StockStepHop and MountedStepHop
outputs, checking grounded marker order and matching samples. Use the
same build, Compatibility renderer, and isolated profile for each arm.

No old captures, raw material data, saves, or live map install are included.
