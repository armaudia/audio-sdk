<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-VITS-STREAMING-ADAPTATION — task-local Voice-profile blocker

> Decision: **DEFER** before `opt_in_adapter_exposure`. Status: `incomplete`.
> Qualification: **not_qualified**. No missing result qualifies the candidate.
> Profile: **Voice** (`plan/swarm/VERIFICATION.md`). Proposal-only,
> task-local, deterministic and fail-closed.

| Field | Value |
| --- | --- |
| Task | `SDK-VITS-STREAMING-ADAPTATION` |
| Component | `vits-streaming-adaptation` |
| Branch | `swarm/SDK-VITS-STREAMING-ADAPTATION` |
| Base commit | `0750a68ab82d892fc432e93120fcb9cb65a327ee` |
| Owner / reviewer | `agent-VITS-REDO` / `reviewer-VITS-STREAMING-ADAPTATION` |
| Scope | `docs/task-evidence/vits-streaming-adaptation/` only |

## Why DEFER

The pinned inventory row marks `vits-streaming-adaptation` as `considered`
with the Voice profile. The linked accent-conversion record for
`YourTTS / VITS streaming adaptations` says **Not run** and states that no
official sub-100 ms streaming audio-to-audio accent conversion checkpoint was
identified. Those are source-reported observations, not reproduced results.

Fresh fixed-path probes in this worktree find no exact source checkout,
checkpoint/asset, hash-pinned runtime or rights bundle for this task. No exact
parity vector, consented voice cohort, separated voice outcomes or streaming
boundary/timing evidence exists. Therefore no exact SDK reference can be
produced, no opt-in adapter is added, and no release claim is made.

## Exact source observations

Digests below were computed from workspace bytes actually present during this
redo and are transcribed metadata only. The clean-checkout verifier does not
read the workspace, and the mutable full `plan/swarm/TASKS.json` is never
hashed; only its stable linked-row projection is recorded.

| Observation | Recorded value | Status |
| --- | --- | --- |
| Stable board row | `task_id=SDK-VITS-STREAMING-ADAPTATION`, `title=VITS streaming adaptation`, `mode=feasibility`, `repository=audio-sdk`, `component=vits-streaming-adaptation`; projection SHA-256 `a5a5b89617baa61dcef047136d7303176d60e66f125c69c6a96f29a72335c47c` | stable linked-row identity; mutable fields excluded |
| Inventory row | `plan/INVENTORY.json#vits-streaming-adaptation`; `evidence_status=considered`, `disposition=sdk-model`, profile `voice`; workspace SHA-256 `46d09945deb235cdd948eb48f827aa15fc24ddc8c902668810f7718fc00f889c` | recorded, not reproduced |
| Accent-conversion record | `research/accent-conversion-20261101/README.md` line 166: YourTTS/VITS streaming adaptations **Not run**; no official sub-100 ms streaming audio-to-audio accent conversion checkpoint identified; workspace SHA-256 `c266b6486939b6af0a244358f8273325a23d9ec0733b9ed16686f8e6d25a3a9c` | source-reported, not reproduced |
| Voice profile | `plan/swarm/VERIFICATION.md`: freeze permitted input/target references and groups; separate content/identity/naturalness; record alignment/timing; consent, reference availability and output use as independent gates; workspace SHA-256 `3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910` | recorded acceptance profile |

## Task geometry and boundary

- Installed v0 is unchanged: 16 kHz, mono, `f32`, 160 samples per call.
- Candidate native rate/hop, buffering delay, chunk size, lookahead,
  first-output and tail timing are all `null` in the report because no exact
  source or runtime is admitted. A `streaming` label is not a measured delay.
- No provider, descriptor, adapter, registry, default, shared CMake, CI,
  board or handoff change. No SDK callback is invoked. No public API/ABI change.
- No model, weights, corpus or runtime is downloaded, vendored or executed.
  No audio file is read or written. No listening, device timing, benchmark,
  quality or release result is claimed.

## Eight blocked release gates

| Gate | Name | Status |
| --- | --- | --- |
| RG-01 | exact_source_and_asset_identity | blocked |
| RG-02 | runtime_admission | blocked |
| RG-03 | artifact_rights | blocked |
| RG-04 | exact_reference_parity | blocked |
| RG-05 | voice_cohort_and_scoring | blocked |
| RG-06 | streaming_boundary_and_state | blocked |
| RG-07 | opt_in_provider_intake | blocked |
| RG-08 | public_default_and_release | blocked |

The Voice-profile requirements VP-01 through VP-08 are also all blocked with
`candidate_scored=false`.

## Exact blockers

1. No exact VITS streaming adaptation source checkout, immutable revision,
   build recipe or artifact manifest is staged in the SDK worktree.
2. No exact licensed checkpoint/asset with byte count, SHA-256 and declared
   SDK geometry is present; the fixed-path probe finds none.
3. No isolated hash-pinned SDK-consumable runtime or exact execution recipe is
   present, and no vendor runtime was invoked.
4. No auditable source/weight/runtime/output/voice-use rights record is present.
5. No approved exact-runtime parity vector, consented held-out voice cohort or
   separated content/identity/naturalness/timing evidence is present.

## Reopen condition

Stage and pin exact source revision/build recipe/artifact manifest and exact
assets with byte counts and SHA-256; provide an isolated hash-pinned
SDK-consumable runtime and exact execution recipe; clear
source/weight/runtime/output/voice-use rights in an auditable bundle;
regenerate approved exact-runtime parity outputs three times byte-identically
on frozen permitted input; freeze a consented rights-cleared voice cohort and
separate text/semantic content, identity/similarity, naturalness and
alignment/first-output/tail evidence; verify streaming chunk/lookahead, reset
and sample mapping at the installed v0 boundary; then complete opt-in provider
intake, explicit default decision and independent exact-head release review.

## Package contents

- `reference.py` — deterministic evidence builder, fixed-path probes,
  synthetic geometry/asset/admission controls and canonical report model.
- `run.py` — writes `contract.json`, `report.json`, `report.json.sha256` and
  `SOURCES.sha256` with three-pass byte-identity checks.
- `report.json` / `report.json.sha256` — canonical evidence and its exact
  SHA-256 sidecar.
- `contract.json` — task contract, boundary, eight gates, blockers and reopen.
- `SOURCES.sha256` — worktree-relative SHA-256 pins for boundary files and all
  package files; safe for a clean detached checkout.
- `test_reference.py` — unittest acceptance checks and scope regressions.
- `verify.py` — read-only fail-closed verifier with canonical bytes, pins,
  stable board identity, cold-start reproduction, licensing and scope checks.
- `*.license` — SPDX sidecars for generated artifacts.

## Reproduction

Use pinned CPython 3.12.16 with `PYTHONDONTWRITEBYTECODE=1` and
`PYTHONHASHSEED=0`. From this directory:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py --all` and the verifier use no network, model, audio, download or
device clock. Only this task directory is written by `run.py`.
