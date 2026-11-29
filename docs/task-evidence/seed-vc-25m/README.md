<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-SEED-VC-25M — Seed-VC 25M v1 DEFER evidence

**Status: `proposal_only_not_qualified`; readiness `incomplete`; decision `DEFER`; qualification `not_qualified`.** This directory is bounded, deterministic, task-local evidence for the Seed-VC 25M row. It is **not** Seed-VC 25M, not XLS-R, not CAMPPlus, not HiFT, and not a Seed-VC V2 substitute. No model, runtime, real audio, listening result, streaming-latency measurement, benchmark, or release claim is included. **No missing, blocked, synthetic, or V2 result qualifies the candidate.**

## Exact blocker

| Item | Status |
| --- | --- |
| seed-uvit-tat-xlsr-tiny | **Absent/removed**: exact v1 Seed-VC 25M checkpoint not present; no SHA-256, byte count, revision. |
| XLS-R | **Absent/removed**: exact v1 content-encoder dependency not present; no SHA-256, byte count. |
| CAMPPlus | **Absent/removed**: exact v1 speaker/style dependency not present; no SHA-256, byte count. |
| HiFT | **Absent/removed**: exact v1 vocoder dependency not present; no SHA-256, byte count. |
| Runtime pin | **Absent/unpinned**: no hash-pinned offline runtime, lockfile, wheel digest, or loader. |
| Consent/provenance | **Unverified/absent**: no verified source-speaker/target-voice consent, reference availability, output-use scope, or reviewed weight terms. |
| Streaming latency | **Unmeasured/absent**: no first-output/tail, paced device timing, callback suitability, or resource measurement. |
| Seed-VC V2 neighbor | **Non-substitute**: `docs/task-evidence/seed-vc-v2-accent-aware-path/report.json` records `present_locally:false`, `ASSET_ABSENT`, and a different component/path. V2 cannot satisfy v1 gates. |

## Voice-profile blocker summary

Voice profile requires frozen permitted input/target references, task/language/speaker groups, separated text/semantic preservation, identity/similarity, and naturalness outcomes, alignment, first-output/tail timing, and independent consent/reference/output-use gates. All are blocked because exact v1 assets, runtime, rights/provenance, cohort, and measurements are absent.

## Release gates (all blocked)

| ID | Gate | Status |
| --- | --- | --- |
| RG-01 | exact_v1_asset_identity_and_presence | blocked |
| RG-02 | license_rights_consent_provenance | blocked |
| RG-03 | exact_runtime_pin_and_offline_reproducibility | blocked |
| RG-04 | v1_geometry_alignment_and_drain | blocked |
| RG-05 | rights_qualified_cohort_content_identity_naturalness | blocked |
| RG-06 | adverse_nonfinite_and_content_preservation | blocked |
| RG-07 | streaming_latency_timing_callback_resources | blocked |
| RG-08 | provider_intake_public_surface_review_release | blocked |

## Exact reopen condition

Reopen only when the exact Seed-VC 25M v1 asset set (seed-uvit-tat-xlsr-tiny checkpoint, XLS-R content encoder, CAMPPlus speaker/style dependency, HiFT vocoder) is restored with immutable per-file SHA-256 and byte counts; a reviewed GPL/weight/license and verified source-speaker/target-voice consent/provenance/output-use scope is recorded; an exact hash-pinned offline runtime is reproduced; a rights-cleared Voice-profile cohort with separated content/identity/naturalness, alignment, first-output/tail, and streaming-latency/device measurements is completed; and independent exact-head review approves an opt-in caller-supplied-asset intake with default OFF. **Seed-VC V2 or any other non-v1 path is an explicit non-substitute and cannot satisfy this reopen condition.**

## Scope / boundaries

- Work confined to `docs/task-evidence/seed-vc-25m/`. Shared CMake, `CONTRACTS.md`, public headers, descriptor registry/defaults, installed v0 behavior, board/handoff, CI, rulesets, and `main` untouched.
- Installed v0 remains 16 kHz, mono, float32, 160 samples/frame. No provider installed/registered/enabled/default.
- No C provider, installed target, or public API/ABI change.
- No request processed as Seed-VC 25M; valid-format requests fail closed with `EXACT_V1_ASSETS_ABSENT`. V2-substitute requests fail closed with `V2_SUBSTITUTION_FORBIDDEN`.
- Board linkage uses embedded stable row identity only (`task_id,title,mode,repository,component`). Mutable board fields never enter canonical bytes/gates. The mutable full `plan/swarm/TASKS.json` is never read or hashed.
- No listening, device-timing, benchmark, quality, or release claim.

## Deterministic reproduction

Task `SDK-SEED-VC-25M`, component `seed-vc-25m`, branch `swarm/SDK-SEED-VC-25M`, base `0750a68ab82d892fc432e93120fcb9cb65a327ee`. From a clean detached checkout of the PR head (or from the package directory):

```sh
PY=/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12
cd docs/task-evidence/seed-vc-25m
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 "$PY" run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 "$PY" -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 "$PY" verify.py
```

`run.py --all` regenerates `report.json`, `report.json.sha256`, `SOURCES.sha256`, and `contract.json`; it must be byte-identical on three cold starts. `verify.py` is read-only: it checks strict JSON/canonical bytes/exact pins/blocker semantics/embedded stable linked-row identity/licensing/prohibited artifacts, fails closed if workspace-layout patterns reappear, enforces task-local newest-merge-base branch-diff scope, and runs three read-only cold-start regenerations.
