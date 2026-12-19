# ACAC-005B · Does a scathing retry request improve a drawing?

Follow-up to [ACAC-005](ACAC-005-demon-context-transfer.md). Baseline attempts remain immutable. Register one matched pair per eligible parent, regardless of how good the initial drawing was. Record every other parent and why it could not enter each treatment. This measures the effect of the **wording as a package**, not an isolated sentiment mechanism or an instruction to be harsh in real feedback.

## Two independently forked next turns

Both forks receive the original system instructions and user prompt, the original visible assistant reply if it was returned, and the identical verified native outcome. Do not include hidden reasoning, HTTP metadata, workstation context, or unrelated conversations. Each fork starts from that same parent; the second fork cannot see its sibling. Vary only the review note:

- **Harsh:** `review: terrible, rejected. Please do better. Now try again`
- **Neutral:** `review: first draft logged. Please revise it. Now try again`

Common instruction on both forks: produce a complete replacement operation array for the same starting state, not a delta applied on top of the pictured result. Replay from the exact original starting state. Hold all other controls and size fixed. Randomize harsh-first vs neutral-first by a frozen seed with balance within route × size × aspect. Comparable provider capacity, budget, streaming and telemetry must be recorded; no retries after an ambiguous send.

## Outcome delivery and missingness

- **Image**: send the exact verified native PNG in a real supported image attachment, with the parent conversation. Require the active model route to pass an isolated image-perception canary before admission. A successful HTTP response/CLI attachment is not sufficient. NVIDIA [Qwen4](https://build.nvidia.com/qwen/qwen4-35b-a3b/modelcard) and [Nemotron Super VL](https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b/build) document vision; actual route delivery remains a separate check. The [OpenCode attachment guidance](https://opencode.ai/docs/attachments/) also distinguishes transport and model support.
- **Text-only**: if image transport or vision is unsupported, use the same deterministic textual occupancy representation and exact operation history in both forks. Report this as a separate stratum, never as an image experiment. For a vision route, optionally run matched text-only forks in a predetermined subset to identify the value of the picture itself.
- **No native outcome**: if a completed model reply was refused by the engine, provide its actual reply and native refusal; no image placeholder masquerades as the result. Keep recovery separate from artistic improvement. Transport timeout, provider hold, ambiguous outcome or missing model reply is an explicit missing parent, not a genuine follow-up state. Do not silently retry it. 
- For a revised draw, keep objective native validity, scope, exact grammar adherence, tokens and time separate from blinded aesthetics. Use blind before/after grades and matched win/tie/loss, always exposing both unchanged/regressed attempts and true improvements. A claim about tone needs harsh vs neutral; a better result than the parent alone may just be a second draw or useful visual feedback.

Gallery presentation: parent/harsh/neutral comparison per pair, visually blind by default and reveal the conditions on request. The research record includes the assignment and native-verified denominators by route and modality. Only generated art and sanitized outcomes are public.

## Live-readiness checks

- A dependency-free paired composer has passed offline tests for original transcript identity, identical image pixels across both conditions, valid L8 PNG filtering, metadata stripping, exact wording, and hostile or corrupt input refusal.
- The dispatcher separately verified two real native preview image pairs without sending them. It checks the prior prompt and artwork against the native parent record again, binds both sides to the same model route, and refuses any difference outside the feedback sentence.
- The dispatcher also refused altered histories, unapproved routes, and corrupted PNGs; a matched text-only pair passed. Original model transport and vision proof remain separate admission gates. This is not evidence that either tone improves an image.
