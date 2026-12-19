# Provider shortlist and local bridge

19 Dec 2026, DevRig. Availability and synthetic admissions are not canvas skill results.

| Role | Route | Verified |
|---|---|---|
| Rework baseline | NVIDIA Qwen4-35B-A3B | Existing ACAC-003 crop-only native and save/reopen pass; no accepted crop-plus-JSON edit |
| Vision challenger | NVIDIA Nemotron 3.5 Super VL | In catalog and passed exact integer-array smoke. Native image input documented; not tested on our art. |
| Speed/control candidate | NVIDIA Nemotron 3.5 Lightning | In catalog and passed the same text JSON smoke. No art or speed ranking established. |
| Second vision candidate | NVIDIA MiniMax M3.1 Flash | Present in catalog; image-input request format documented; not live-tested here. |
| Not admitted | NVIDIA Nemotron 3.5 Decision 120B | Not listed for the tested key. Do not conflate it with Decision 8B. |
| Original-composition challenger | OpenCode MiMo V2.6 Flash Free | Routed via bridge; exact synthetic reply, no canvas result. |
| Rework challengers | OpenCode Nemotron Super VL Free and DeepSeek V4.1 Flash 1214 Free | Routed via bridge, exact synthetic replies. DeepSeek free OpenCode is distinct from retired NVIDIA-hosted Flash. |
| Archive analysis | OpenCode SubQ Savant Free | Candidate for cross-output synthesis; not ranked as a canvas author. |

The native Workbench client can select an OpenAI-shaped local bridge model per request. Loopback only; text messages, no streaming or tools; one request in flight and a fresh standalone OpenCode CLI session per call. Ten explicit free route IDs advertised; an unlisted paid ID was rejected before dispatch. No automatic switching or paid credentials. Caller sampling settings are not passed through the standalone CLI; the requested output limit is an admission check on a completed response, **not** a hard provider budget. A text-crop comparison can use this bridge; screenshot-input arms need a separate, approved vision-capable route. Record both provider and model ID, not just the model family.

Benchmark order: freeze one subject and two held-out edits, same native controls and base; compare identical text context before toggling an image modality. Report provider admission, output formatting, native scope and save/reopen separately. Judge art blind among accepted outputs. Do not use a synthetic exact-array or token response as evidence of drawing quality.

Primary references: [OpenCode Free model directory](https://opencode.ai/docs/console/models), [NVIDIA Super VL](https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b), [NVIDIA Lightning](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b), [NVIDIA MiniMax](https://build.nvidia.com/minimaxai/minimax-m3.1-flash), [Xiaomi MiMo Flash](https://mimo.mi.com/models/en-US/mimo-v2.6-flash).
