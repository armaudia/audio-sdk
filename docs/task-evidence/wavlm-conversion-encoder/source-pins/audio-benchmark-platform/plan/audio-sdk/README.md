# audio-sdk implementation plan

Extend the SDK with public reference providers, analysis adapters, and reusable
audio I/O contracts. Keep the installed v0 path compatible at 16 kHz mono,
float32 and 160 samples per frame. The current built-ins are SpeexDSP noise
suppression and the 80 Hz high-pass filter. Reuse both in new fixtures and
compositions. Add independent, versioned contracts for new formats, streams with
more than one input, packet I/O and variable-length processing.

[Current contract](../../audio-sdk/CONTRACTS.md) ·
[Provider guide](../../audio-sdk/docs/provider-v0.md) ·
[Acceptance matrix](../../audio-sdk/docs/acceptance-matrix.md)

## Delivery sequence

| Order | Tasks | Exit |
| --- | --- | --- |
| 1 | `SDK-FND-AUDIT`, `SDK-FND-TIMING`, `SDK-FND-EVIDENCE` | Define intake and measurement. Verify the installed v0 lifecycle with independent timing fixtures. |
| 2 | `SDK-FND-PROVIDER` | Set directory/build and registration boundaries. Prove an external installed provider and clean optional-runtime builds. |
| 3 | `SDK-FND-ANALYSIS`, `SDK-FND-DUPLEX`, `SDK-FND-ELASTIC`, `SDK-FND-NN` | Review independent versioned contracts for events, render/channel clocks, elastic PCM/packets and optional models. Owners can work in parallel. |
| 4 | `SDK-FND-GRAPH`, then `SDK-FND-ENGINE` | First verify an ordered audio path with analysis taps. Then verify the proposed S11 engine ABI and independent fixture before a private implementation binds it. |
| 5 | Component and pipeline IDs in the board | Integrate available lanes when their own dependencies are accepted. Use purpose-built reference, device and workload evidence before advertising support. |

Dispatch uses dependency readiness. An analysis provider, offline prototype or
evidence adapter can move before the whole SDK sequence finishes. Close the
relevant foundation tasks before merging a component that changes a shared
public boundary.

[Task board](../swarm/TASKS.json) · [Dispatch guide](../swarm/README.md)

## Component tracks

| Track | First reference work | Expansion in the inventory |
| --- | --- | --- |
| Capture and enhancement | Verify installed Speex NS and high-pass. Add a peak control, RNNoise v0.2 and a pinned FastEnhancer reference once the relevant geometry and assets pass. | Classical filters, alternate streaming runtimes and whole-utterance denoisers. Keep offline references separate from frame-causal processing. |
| Analysis and annotation | Fixed/adaptive energy, WebRTC VAD and a continuous pinned Silero reference. | Detection events, timestamps, rate/disfluency, overlaps, diarization, speaker analysis and ASR adapters. Keep annotations advisory on the audio path. |
| Echo, rooms and spatial | Paired Speex MDF and WebRTC AEC3, then room-aware WPE and fixed spatial controls. | Reference models, multichannel render/capture, dereverberation and target-speaker extraction. Make geometry and delay explicit. |
| Playback and restoration | Deterministic packet-loss controls and Opus 1.4 decoder PLC. Add a buffered 1× control and a pinned pitch-preserving reference. | TSM algorithms and actuators, level and feedback processing, declipping, bandwidth extension, codec enhancement and other rate/packet variants. |
| Voice and synthesis | Reproduce a consented offline waveform VC case with exact input and assets. Add an independent speech-from-text control. | Accent, vocoder, speech representations and expressive prosody work through separate typed cases and evidence. |
| Tools and baselines | Make locked fixtures, descriptors, scoring, runtimes and pinned host adapters reproducible. | Access-controlled external integrations and comparison-only oracles, with provenance visible in outputs. |

Use the [inventory](../INVENTORY.md) for the complete list and the
[structured records](../INVENTORY.json) for findings, paths and exact observations.
Closed or unavailable candidates begin with feasibility or outside-runtime
intake. A reviewed deferral records the exact condition for reopening. Test
a negative result as a control when it answers a product question, such as
a nonfinite AEC path, harmful denoising settings, or content-sensitive gating.

## Build and integration

Start from the current SDK revision noted on the task claim. A component owner
adds a task-local provider, tool or fixture and hands any shared registry/build
edits to the corresponding foundation owner. Optional model loading owns a
verified immutable copy during the session. Freeze provider/config IDs, reset
behavior, content delay, availability, finite drain, and accepted/produced/
discarded interval counts. Measure callback suitability independently of compute
speed. Prove installability with media and weights absent.

Run the repository's quick build and full installed checks from the SDK root.
Use fresh output directories for full CI runs.

```sh
cmake -S . -B build/all -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_LIBDIR=lib
cmake --build build/all --parallel 2
ctest --test-dir build/all --output-on-failure --timeout 60

python3.12 -m venv build/check-env
build/check-env/bin/python -m pip install --require-hashes -r requirements-build.txt
build/check-env/bin/python scripts/ci.py --output build/ci
```

Apply the task’s [verification profile](../swarm/VERIFICATION.md) and follow the
[SDK release policy](../../audio-sdk/RELEASING.md) for support and publication.

## Pipelines

The [separate pipeline plan](PIPELINES.md) covers seven recipes with chain order,
required component tasks, comparison runs and failure behavior. A processor's
individual score is one input to the chain evaluation. Each chain needs its own
end-to-end output, timing, and component ablation evidence.
