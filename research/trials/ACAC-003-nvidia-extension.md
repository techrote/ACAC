# ACAC-003 extension · NVIDIA Qwen and DeepSeek admission

19 December 2026. This is a **single-fixture pilot** using the same canonical 256² Terra base, crop, local-coordinate rectangle grammar, 768-token cap and five-turn maximum as the local context comparison. It is not an independent holdout or a provider ranking.

| Requested model and arm | Observations | Disposition |
|---|---|---|
| NVIDIA Qwen4-35B-A3B, crop only | 3 completed calls. Turn 1 geometry refused; turn 2 parse refused; turn 3 changed 84 attached cells, zero outside, and a six-cell prong gap. Native application matched predicted pixels. | Verified after replay of the identical captured reply. |
| NVIDIA Qwen4-35B-A3B, crop plus JSON | 5 calls: 1 truncated, 1 geometry refusal, 3 parse refusals. | No accepted edit in this pilot. |
| NVIDIA DeepSeek V4.1 Flash | Synthetic request HTTP 410; not in the current key's NVIDIA model catalogue. [Official NVIDIA page marks hosted endpoint deprecated](https://build.nvidia.com/deepseek-ai/deepseek-v4.1-flash). | Provider unavailable, **not** a model/geometry trial. No fallback billed or launched. |

The first crop-only run failed at reopen because the fixture reused a slash-bearing provider model ID as a Workbench save label. Workbench only accepts alphanumeric characters, dash and underscore. Using a legal scratch label and replaying the already captured responses offline reopened the exact same edited plane. No reroll or geometry repair. Canonical base SHA-256: `4beaa4994b4495a2c3596242e53e95910bf41ec1834f3264748b0b750ba32308`; accepted edited material-plane SHA-256: `a8d2ea85020d2c342cdb453c0068c1a3b5c7c1c53ebac2d642bbe87ff848d4e0`. Main user canvas not touched. Public artifacts here are aggregates only.

The initial cloud arms ran crop then crop+JSON. This single order and single fixture do not establish a context effect. The local pair had infrastructure issues in the batch and is not a fair completed comparator. Keep save/reopen distinct from edit geometry, and log admission failures independently.
