# Nemogen hourly profile study and bounded internal-joint follow-up (30 Dec 2026)

## Finished 01:24 batch

All 64 attempted (32 per lane), 51 HTTP stop-completions, 37 strict operation-sanity passes, zero uncertain. 13 HTTP429, intermittent and recovered under existing 90/180-second cooldown; no evidence of a fixed 1,000/24h reset rule. Both lanes closed normally around 01:48. 52,280 reported tokens. Actual native restored 37/37 strict responses without additional hold, then all 37 raw and host-composited cases were inspected in 13 exact 512-square source-matched Classic Workbench captures. These are reviewer suggestions, not owner-approved Asset Shelf items.

Visual decisions: 15 candidate picks, 20 parts-only, 2 visual holds. None satisfied the stricter exact joined-metal-floor profile. Do not conflate a visually useful panel with a playable connector.

| Lane / arm | Attempts | stop | strict + native | 429 | visual picks | parts | holds | exact profile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| panels-nested-anchors/baseline | 16 | 12 | 9 | 4 | 7 | 2 | 0 | 0 |
| panels-nested-anchors/profile | 16 | 13 | 8 | 3 | 6 | 2 | 0 | 0 |
| retrofits-nested-anchors/baseline | 16 | 14 | 9 | 2 | 0 | 9 | 0 | 0 |
| retrofits-nested-anchors/profile | 16 | 12 | 11 | 4 | 2 | 7 | 2 | 0 |


Initial approximate CPU diagnostic suggested two panel profile successes (P-02/P-16; neither baseline). Actual material-plane readback confirms 70/70 air and 30/30 solid metal at both treatment ledges, **but zero joined metal rows immediately inward**. Visually both ledges are disconnected from the main metal assembly; an occupied nonmetal neighboring cell is not equivalent to structural attachment. Native exact criterion requires at least one adjoining metal row and no out-of-host authored cells. This improves the scoring test, not a retrospective reclassification of native visuals. P-06/P-12 instead have joined metal but no clear opening.

Most important defect: the previous retrofit treatment asked for y=h-14..h-12 to be authored metal, while the host owns y=h-14..h-11, and its allow rectangle ends at y=h-15. The entire requested 30-cell floor is outside the model's allowed authoring region. A conforming retrofit cannot satisfy that cue. Profiles R-02/03/10/14/01 painted 30 host-owned cells; the explicit host overlay removes them. An attractive seated render is not evidence of model compliance. No retrofit profile successes should be interpreted as model inability until the geometry contract is corrected.

Visual highlights: P-02 treatment's layered shutter, P-12 baseline's broad grille, P-11 baseline's compartment case, P-16 treatment's distinct three recesses, and P-16 baseline's layered mechanical inset are reusable wall art despite failed join geometry. R-16 treatment and R-12 treatment read as separate floating fragments even after host composition; they are visual holds. The smallest narrow retrofits frequently read as repetitive vents rather than distinct machinery.

## Next 05:24 matched experiment

Both arms now put the internal opening (10x7) and three-row metal ledge wholly *inside* the authored rectangle. Actual outer host deck remains immutable. Straight versus staggered changes internal ledge height by 4 px across balanced pair groups; never compare unlike heights within a pair. Baseline uses a corrected coordinate cue; treatment adds exactly two literal nested rectangle operations (Steel Plate 62 floor and Empty 0 opening) with an explicit order and body-join requirement. Every pair shares brief, seed, dimensions 96x64 or 128x96, host mask, geometry, guide and small palette. Alternate arm order. Retains ordinary existing provider contract/model, 2 serial lanes of 128 jobs, 20-second pause and cooldown, no repeats.

This checks literal operation references after fixing a contradictory host ownership request. It does not yet prove native joining; independently evaluate exact raw material plane, no host encroachment, inward solid attachment, fit and aesthetic, then matched pair changes and 429 missingness. For future true paired-room work, require actual two-sided host-connected deeper clear continuation instead of a painted edge.

See receipt-ledger.json (sanitized per-ID hashes/status/actual render metrics) and next-experiment.json (exact first matched prompt pairs and plan identities). Private provider responses and native captures are not published.
