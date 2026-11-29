<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-PIPE-OFFLINE — exact DEFER evidence for the offline pipeline profile

Task-local DEFER evidence for `SDK-PIPE-OFFLINE` (`component=pipe-offline`,
`mode=pipeline`, `profile=pipeline`). **Decision: DEFER. Status:
proposal_only_incomplete. Qualification: not_qualified.** Missing, synthetic,
historical, predicted, or partial results never qualify a candidate.

This package records exact dependency-state observations and fail-closed
pipeline prerequisites. It proves that the blocking denoiser dependency is
board-`done` only as an exact DEFER package with uncleared checkpoint rights, no
approved SDK intake, no pinned-runtime staging, and no permitted matched cohort.
It also records an absent decoder/tool, an absent independent loudness meter,
and absent stage/timing/quality evidence. It does **not** implement an offline
pipeline, decode a file, convert audio, run a denoiser, measure loudness or peak,
create candidate audio, or make any quality, listening, timing, benchmark, or
release claim.

## What this package is

- Deterministic standard-library evidence builder (`reference.py`).
- Canonical JSON report/contract, SHA-256 sidecar, and `SOURCES.sha256` pins.
- Exact task and dependency identity projections from stable linked-row fields;
  the mutable full `plan/swarm/TASKS.json` is never hashed, pinned, or required.
- Exact external asset metadata: byte counts and SHA-256 digests recorded from
  bytes present outside the SDK worktree, never vendored or opened here.
- Fourteen scoped absence probes with exact query strings and observed results.
- Fail-closed caller-supplied manifest validation: even a syntactically exact
  offline pipeline manifest is rejected with `GATES_BLOCKED`.
- Synthetic framing/identity, stage-order/policy, invalid-request, invalid-JSON,
  and lifecycle controls. They are controls, not results.
- Clean-checkout verifier with no workspace-layout dependency. It never reads,
  downloads, or executes an asset, model, decoder, loudness tool, or audio file.

## What this package is not

- Not an offline pipeline recipe, decoder, converter, denoiser, loudness meter,
  normalizer, metadata extractor, provider, adapter, runtime, or plugin.
- Not a model download, weight read, ONNX/PyTorch execution, FFmpeg invocation,
  file decode, conversion, normalization, or parity run.
- Not an approved intake, staged runtime, permitted cohort, listening result,
  paired SI-SDR/STOI score, LUFS/true-peak measurement, or timing result.
- Not a public API/ABI, `CONTRACTS.md`, provider registry/default, shared CMake,
  shared CI, shared board, or other task's handoff change.
- Not a benchmark, playback, redistribution, or release qualification.

## Exact task identity

| Field | Value |
| --- | --- |
| Task | `SDK-PIPE-OFFLINE` |
| Title | `Offline cleanup and normalization` |
| Component slug | `pipe-offline` |
| Board component | `null` |
| Repository | `audio-sdk` |
| Mode / profile | `pipeline` / `pipeline` |
| Base commit | `1ef9869c9dde00b753e7860d39802937eae56018` |
| Branch | `swarm/SDK-PIPE-OFFLINE` |
| Reviewer | `reviewer-SDK-PIPE-OFFLINE` |
| Write scope | `docs/task-evidence/pipe-offline/` only |

The authoritative task row and coordinator assignment pin base
`1ef9869c9dde00b753e7860d39802937eae56018`. The generic
`swarm-owner-protocol.md` line citing older
`b76f0788c22a613b60f11d2084f9dc979aaccb04` is a template and is not used here,
consistent with the reopened-package precedent documented in
`plan/swarm/handoffs/SDK-VITS-STREAMING-ADAPTATION.md` and the exact assigned
branch head.

## Installed v0 boundary

Installed v0 remains exactly **16 kHz, mono, float32, 160 samples per call**.
The ordered conceptual stages are only:

1. `decode.explicit_conversion.v0`
2. `denoise.opt_in.v0`
3. `normalize.loudness_peak.v0`
4. `metadata.file_timing.v0`

No stage is registered, enabled by default, selected as a default, exposed
through a public C boundary, or executed. No descriptor, registry, public
API/ABI, `CONTRACTS.md`, CMake, CI, board, or other handoff is changed. Own
handoff only is outside the SDK worktree at the shared platform path.

## Exact dependency-state observation

All four board dependencies are `status=done` with `review_decision=approved`:

| Dependency | Observed role in this package |
| --- | --- |
| `BENCH-FND-CHECK` | Rights-safe evidence templates only; no pipeline stage, decoder, denoiser, or runtime. |
| `SDK-DEEPFILTERNET3-V0-5-6` | Exact board head `5eb23cef8258ec1e6d069bf72f43c3b911d2013f`, but exact report SHA-256 `20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2` is `DEFER` / `proposal_only_incomplete` / `not_qualified`; no intake, runtime, or cohort. |
| `SDK-EBU-R128-FFMPEG-LOUDNORM` | Report SHA-256 `186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d` is proposal-only synthetic; FFmpeg absent/unvendored and independent meter gate blocked. |
| `SDK-FND-NN` | Model-free fail-closed boundary; no admitted neural runtime or weights. |

Board `done` is necessary but not sufficient. No dependency qualifies a pipeline
stage in this package.

## Exact denoiser asset metadata (observation only)

| Asset | Workspace-relative path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Config | `data/checkouts/DeepFilterNet3/config.ini` | 2,067 | `415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290` |
| Checkpoint | `data/checkouts/DeepFilterNet3/checkpoints/model_120.ckpt.best` | 8,714,073 | `23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003` |

These digests were computed from bytes observed outside the SDK worktree. No
byte is vendored, copied, opened by this package or its verifier, downloaded,
loaded, or executed. `realtime-audio-library/docs/rights_clearance_inventory.md:64`
still says **Weights not cleared.**

## Eight blocked release gates

| Gate | Name | Status |
| --- | --- | --- |
| `RG-01` | Denoiser exact assets and rights | `blocked` |
| `RG-02` | Opt-in denoiser intake and runtime | `blocked` |
| `RG-03` | File decode and explicit conversion | `blocked` |
| `RG-04` | Measured loudness and peak normalization | `blocked` |
| `RG-05` | Stage order, control, and stage-removed ablations | `blocked` |
| `RG-06` | Valid interval, clock, and buffer accounting | `blocked` |
| `RG-07` | Separate paired and unpaired quality reports | `blocked` |
| `RG-08` | Pipeline recipe intake and release review | `blocked` |

All measured result fields, candidate metrics, candidate output, stage timing,
end-to-end availability, backpressure, paced-workload results, paired/unpaired
quality scores, and release claims remain null, missing, or false.

## Exact blocker

The blocking dependency `SDK-DEEPFILTERNET3-V0-5-6` is board `done` at exact head
`5eb23cef8258ec1e6d069bf72f43c3b911d2013f`, but its exact evidence report
SHA-256 `20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2`
declares `DEFER` / `proposal_only_incomplete` / `not_qualified`:
`rights_clearance_inventory.md:64` still says **Weights not cleared.** with no
approved intake, pinned runtime, or permitted matched cohort. The exact bytes
are metadata only (`config.ini`, 2,067 bytes, SHA-256
`415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290`;
`checkpoints/model_120.ckpt.best`, 8,714,073 bytes, SHA-256
`23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003`). No
decoder/conversion tool, loudness tool, independent meter, permitted cohort,
stage ablation, timing, or release review exists. All 8 gates remain blocked.

## Reopen condition

Pipeline owner must first resolve the exact `SDK-DEEPFILTERNET3-V0-5-6` DEFER
evidence: record authoritative acquisition, checkpoint use/redistribution terms,
and training-data provenance for `config.ini` (2,067 bytes, SHA-256
`415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290`) and
`checkpoints/model_120.ckpt.best` (8,714,073 bytes, SHA-256
`23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003`) where
`rights_clearance_inventory.md:64` still says **Weights not cleared.**; stage the
pinned DeepFilterNet3 0.5.6 runtime on an approved runner with exact dependency
digests; pin decoder/conversion and loudness/true-peak tool provenance with an
independent meter; freeze permitted paired and unpaired cohorts with separate
reports; then execute the ordered stages with control and stage-removed
ablations, verify length, valid intervals, sample rate, short silence, peaks,
repeatability, and clock/buffer accounting three times byte-identically on the
exact runtime; then complete opt-in OFF-by-default recipe/host intake and
independent exact-head release review. Public benchmark, playback,
redistribution, and release remain separate gates.

## Reproduction

Run from this directory with pinned CPython and
`PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0`:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py` writes only this task directory and requires three internal passes to
agree before writing. `verify.py` is read-only, works from a clean detached
checkout of the PR head, and performs three cold-start canonical regenerations.
Neither script performs network access, download, decoding, model execution, or
audio playback. Logs are recorded in the shared handoff under
`/private/var/folders/hl/n3qd3bjs2ps_hq801c03w2gh0000gn/T/opencode/`.
