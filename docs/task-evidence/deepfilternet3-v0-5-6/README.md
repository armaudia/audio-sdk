<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-DEEPFILTERNET3-V0-5-6 — exact DEFER evidence

Task-local DEFER evidence for `SDK-DEEPFILTERNET3-V0-5-6`
(`component=deepfilternet3-v0-5-6`, `mode=implementation`, `profile=enhancement`).
**Decision: DEFER. Status: proposal_only_incomplete. Qualification:
not_qualified.** Missing or historical results never qualify a candidate.

This package proves exact external asset metadata, uncleared rights, absent
approved intake, absent pinned-runtime staging, and absent permitted matched
cohort. It does **not** include or execute DeepFilterNet3 weights/runtime, does
**not** produce candidate audio, and makes **no** quality, listening, timing,
benchmark, or release claim.

## What this package is

- Deterministic, stdlib-only evidence builder (`reference.py`).
- Canonical JSON report/contract + SHA-256 sidecar + `SOURCES.sha256` pins.
- Exact asset observations: byte counts and SHA-256 digests computed from bytes
  present outside the SDK worktree, recorded as metadata only.
- Twelve scoped absence probes with exact query strings and observed results.
- Fail-closed caller-supplied asset manifest validation; a syntactically exact
  manifest is still rejected because all release gates remain blocked.
- Synthetic identity/framing, invalid-request, invalid-JSON and lifecycle controls.
- Clean-checkout verifier with no workspace-layout dependency; mutable full
  `plan/swarm/TASKS.json` is never hashed or pinned.

## What this package is not

- Not a DeepFilterNet3 implementation, adapter, wrapper, runtime, or provider.
- Not a model download, weight read, ONNX/PyTorch execution, or parity run.
- Not an approved intake, staged runtime, permitted cohort, or listening result.
- Not a paired SI-SDR/STOI, target timing, benchmark, or release result.
- Not a public API/ABI, CONTRACTS, provider registry/default, shared CMake/CI,
  shared board, or other task's handoff change.

## Exact task identity

| Field | Value |
| --- | --- |
| Task | `SDK-DEEPFILTERNET3-V0-5-6` |
| Title | `DeepFilterNet3 v0.5.6` |
| Component | `deepfilternet3-v0-5-6` |
| Repository | `audio-sdk` |
| Mode / profile | `implementation` / `enhancement` |
| Reopened claim base | `0750a68ab82d892fc432e93120fcb9cb65a327ee` |
| Branch | `swarm/SDK-DEEPFILTERNET3-V0-5-6` |
| Write scope | `docs/task-evidence/deepfilternet3-v0-5-6/` only |

The authoritative task row and 2026-11-29 reopen history pin base
`0750a68ab82d892fc432e93120fcb9cb65a327ee`; the generic protocol template line
citing older `b76f0788c22a613b60f11d2084f9dc979aaccb04` is not used for this
reopened task.

## Exact assets observed outside the SDK worktree

| Asset | Path (workspace-relative) | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Config | `data/checkouts/DeepFilterNet3/config.ini` | 2,067 | `415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290` |
| Checkpoint | `data/checkouts/DeepFilterNet3/checkpoints/model_120.ckpt.best` | 8,714,073 | `23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003` |

These digests were computed from bytes actually present. No byte is vendored,
copied, opened by the verifier, downloaded, loaded, or executed here.

## Exact blockers

1. **Exact bytes exist but rights remain uncleared.**
   `realtime-audio-library/docs/rights_clearance_inventory.md:64` still says
   repository scopes MIT/Apache-2.0 to code, checkpoint terms are unresolved in
   reviewed maintainer records, and **Weights not cleared**.
2. **No approved intake.** No `docs/provider-intake/<provider_id>.json`, no
   built-in descriptor, no tracked DeepFilterNet code outside task-local evidence,
   and the handoff records no commit/PR/merge and no approved SDK intake.
3. **No pinned-runtime staging.** `requirements.lock` (SHA-256
   `7e3135f4211dbb57004f8f93b49be94db3f3b0bf23cbf5b4476ad67a0bc2be95`) is
   caller-owned metadata outside the SDK worktree; no runtime is staged on an
   approved runner, and no runtime was executed.
4. **No permitted matched cohort.** DNS2020 use is exploratory only, EARS is
   research-only/not commercial acceptance data, and the candidate row says
   weight terms are unresolved and scores are predicted, not human ratings.
5. **No release evidence.** No exact parity oracle, target timing/memory/deadline,
   independent listening, opt-in intake, or independent release review exists.
   All 8 gates (`RG-01`–`RG-08`) are blocked.

## Reopen condition

Model intake owner must record authoritative rights and attribution for
acquisition and private evaluation of `config.ini` (2,067 bytes, SHA-256
`415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290`) and
`checkpoints/model_120.ckpt.best` (8,714,073 bytes, SHA-256
`23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003`), including
checkpoint redistribution/use terms and training-data provenance; stage them on
an approved runner with the pinned DeepFilterNet3 0.5.6 runtime bound to exact
dependency digests; supply a permitted matched reference cohort and controls;
regenerate exact parity outputs three times byte-identically; then complete
opt-in provider intake (OFF by default) and independent exact-head release
review. Public playback, redistribution and release are separate.

## Reproduction

Run from this directory with pinned CPython and
`PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0`:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py` and `verify.py` perform no network, download, model, or runtime
execution. Only this task directory is written by `run.py`.
