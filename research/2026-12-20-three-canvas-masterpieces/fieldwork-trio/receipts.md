# Reproduction metadata and retained evidence

## Pinned runtime

CyberSand Windows evaluator source `c641a3b065cbe77e03f87c68db23adf7edd1cb1c`, tree `06db879aba604168550adb75ee7daf3fc7492db3`; Godot 4.7 stable / Rapier2D 0.35.2. Console executable SHA-256 `d8055fb8c7e7f5010d7439ec69be051554055daea55a265f8647bd7301c34161c`. Three playable asset saves use 1024×1024 live material planes and the native Workbench save format. Actor input came from ordinary control commands replayed against the same saved state, not injected pose/state: native W/neutral tape for Tidelock, ordinary keyboard events for Nightglass, and W/S/neutral native tape for Verdigris. No API-generation sampling, model token caps or billing apply to these material authorship runs.

## Exact input and delivery identities

All three GEN starts checked attested preview against all 1,048,576 live material Cells. GEN identity below is the untouched material-plane digest. Delivered identity is the original playable setup file's SHA-256, not a resave's byte hash. Camera values are x/y/width/height in cells. Native and Rapier counts can differ by one owner step and are not necessarily an elapsed-wall-time measurement.

| Map | Seed / GEN | Untouched material SHA-256 | Delivered save SHA-256 | Actor / camera |
| --- | --- | --- | --- | --- |
| Tidelock Archive | 202612267 / Metabolist Spine | `a19b6573e070d0d869f14933c26c8184c821416f74b1eb1d6ee610e4a78c38c1` | `cf6c0a8d6512dc12ddb5f71f69bd51664c88de98ff714f0ff2e60d6081c1e81d` | Rescue Runner / 220,183,646,409 |
| Nightglass Spire | 20261220172 / Suspended Arcology | `8d4c58a2923f4f847660509fbd8261820fad1e942b9010c0ee9f2fcc2a3a1b79` | `890e822b3b2c941e444da8006f1ce80099f08144bcf272d9dd072b7891160607` | Afterimage / 290,204,640,360 |
| Verdigris Funicular | 202612242 / Triptych Arcade | `7b18cf3d7488b79c9dae927b81cf14ef15d72294d1461ba29ab155338584366a` | `b547259c59f24d4d8f7a1f8f9465971528f75abb3ad038e489c7790778b8e068` | Trials Rat / 124,315,801,497 |

Windows play pack SHA-256 `25792421d1a9b29e61a07b372338db442b91b22011d5b85ce3d408077bc52275`. All 18 files checked after packaging. Play pack is delivered privately; only sanitized stage images and reports are public. Local per-map journals carry exact timestamps and unsuccessful runs. The public archive does not include player profiles or raw logs, and it supplies evidence references rather than public access to the play pack.
