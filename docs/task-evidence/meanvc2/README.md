<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-MEANVC2 — MeanVC2 exact-asset DEFER evidence

Task-local, **proposal-only**, **incomplete** and **not qualified** evidence for
`SDK-MEANVC2` (`component=meanvc2`, `profile=voice`, `mode=implementation`).
Decision: **DEFER**, recorded before any processor exposure. Missing results
never qualify a candidate.

This package proves the exact task-local blocker: the named MeanVC2 assets,
runtime pin, rights record and verified consent/provenance are absent. It does
not implement, wrap, approximate, download, import, build, load or execute
MeanVC2, any checkpoint, WavLM, ECAPA, Fast-U2++, Vocos, PyTorch or an
inference path. It decodes no audio, converts no voice, and produces no
voice-quality, listening, identity, naturalness, alignment, first-output/tail,
device-timing, benchmark or release result.

Only `docs/task-evidence/meanvc2/` is written. No provider, descriptor,
registry, default, public API/ABI, shared CMake, CI workflow, board or handoff
is changed. Installed v0 remains 16 kHz, mono, float32, 160 samples per call.

## Exact task identity

| Field | Value |
| --- | --- |
| Task | `SDK-MEANVC2` |
| Title | `MeanVC2` |
| Component | `meanvc2` |
| Repository | `audio-sdk` |
| Mode / profile | `implementation` / `voice` |
| Base commit | `0750a68ab82d892fc432e93120fcb9cb65a327ee` |
| Branch | `swarm/SDK-MEANVC2` |
| Write scope | `docs/task-evidence/meanvc2/` only |

The protocol's generic template base (`b76f0788c22a613b60f11d2084f9dc979aaccb04`)
is a structural reference only. The board task row, assigned claim and actual
worktree `HEAD` all use the exact base above, so every generated artifact uses
`0750a68ab82d892fc432e93120fcb9cb65a327ee`.

## Exact blocker

Exact MeanVC2 assets are absent: meanvc2_40ms_40ms.safetensors, meanvc2_120ms_40ms.safetensors, the WavLM+ECAPA speaker checkpoint, and the WavLM config checkpoint have no SDK-admissible bytes, byte counts or SHA-256 digests. No pinned MeanVC2 runtime, lockfile, wheel hash set or offline load path is present; no model, encoder, vocoder or dependency stack was downloaded, imported or executed. No reviewed code/weight/runtime/model-card, training-data or corpus rights record is present; the WavLM+ECAPA manual Google Drive dependency has no immutable rights bundle. No verified source/target consent, target-reference provenance, output-use record or frozen rights-cleared Voice cohort is present; prior one-pair results are not reused.

## Reopen condition

Supply every exact MeanVC2 asset (meanvc2_40ms_40ms.safetensors, meanvc2_120ms_40ms.safetensors, wavlm_large_finetune.pth, wavlm_large_cfg.pt, the ASR encoders and vocos.pt) with authoritative byte counts, SHA-256 digests and failure-closed offline load; pin the isolated CPU runtime with dependency digests; record auditable code/weight/runtime/data rights plus verified source/target consent, target-reference provenance and output-use terms; then complete a frozen rights-cleared Voice cohort with separate content, identity/similarity, naturalness, listening, alignment and timing evidence, opt-in provider intake with OFF default, and independent exact-head release review.

## What the evidence records

1. **Stable task identity.** The task/component/branch/base/profile/mode are
   fixed in `contract.json` and `report.json`. Only the stable linked-row
   identity `{task_id,title,mode,repository,component}` enters canonical bytes.
   The mutable full `plan/swarm/TASKS.json` is never hashed or pinned.
2. **Exact external observations.** The inventory row, voice-conversion README
   line 15, breadth-audit line 14, accent-conversion README line 160, upstream
   setup paths and runtime config paths are recorded as read-only metadata.
   Prior one-pair results are explicitly not reused, pooled or promoted.
3. **Exact asset absence.** Eight required upstream asset paths are checked in
   five SDK-worktree caller-supply roots, by basename and by full path. All are
   absent; no digest or byte count is invented. `reference.py` fails closed if
   any required asset later appears. No byte is opened as model data.
4. **Runtime, rights and consent absence.** Five runtime-pin paths and twelve
   rights/consent/provenance paths are checked; all are absent. `reference.py`
   fails closed if any such record later appears.
5. **Fail-closed task-local admission.** Exactly ten request fields are
   required. Unknown/missing fields, wrong candidate/rate/channels/frame,
   wrong sample count, booleans, strings, nulls, nonfinite and out-of-range
   samples, invalid epoch/position/lifecycle/mode/target and non-object
   requests are all rejected. A schema-valid request still raises
   `WEIGHTS_RUNTIME_ABSENT` before any candidate call. Seven invalid JSON
   cases and eight reset controls are deterministic; reset owns no state.
6. **Voice profile application.** Permitted input/target scope, language and
   speaker groups, text/semantic content, identity/similarity, naturalness,
   alignment, first-output/tail, exact target condition, and
   consent/reference/output-use are all recorded as separate blocked rows.
   Documented 4+4 and 12+4 chunk values are not measured timing.
7. **Boundary preservation.** Worktree pins cover `CONTRACTS.md`, SDK README,
   `scripts/ci.py`, `REUSE.toml`, Apache license text, `CMakeLists.txt`, CI
   workflow and both public v0 headers. Scope verification compares committed
   and uncommitted changes against the merge-base with `origin/main`/`main`
   (falling back to `HEAD^`) and fails for any path outside this task prefix.
8. **Determinism.** `run.py` regenerates each payload three times per pass and
   refuses to write if passes differ. `verify.py` runs three independent cold
   starts with pinned CPython, `PYTHONDONTWRITEBYTECODE=1` and
   `PYTHONHASHSEED=0`, then checks canonical bytes and the report sidecar.

## Voice profile rows

Every Voice requirement is blocked: no source/target pair or rights record; no
frozen cohort or groups; no manual transcript or content metric; no similarity
score or independent encoder; no naturalness rating or blinded listening; no
measured alignment; no first-output/tail record; no documented target voice; no
consent, reference availability or output-use record.

## Release gates

All eight gates are `blocked` in `contract.json` and `report.json`:

| Gate | Name | Status |
| --- | --- | --- |
| `RG-01` | exact source and config identity | blocked |
| `RG-02` | exact assets | blocked |
| `RG-03` | pinned runtime and offline load | blocked |
| `RG-04` | code/weight/runtime rights | blocked |
| `RG-05` | consent, reference provenance and output use | blocked |
| `RG-06` | frozen Voice cohort and separate outcomes | blocked |
| `RG-07` | alignment, first-output/tail, timing and resources | blocked |
| `RG-08` | provider intake and release review | blocked |

## Pinned inputs

`SOURCES.sha256` pins the nine worktree boundary files and every task-local
artifact except its own bytes. No `source:` workspace path, mutable board file
or model asset is pinned. `verify.py` recomputes every digest and rejects a
pin path outside the worktree or task prefix.

## Files

| Path | Purpose |
| --- | --- |
| `README.md` | This file: scope, blocker, gates and reproduction. |
| `LICENSES.md` | Rights boundary; no vendored source, weight, audio or runtime. |
| `contract.json` | Machine-readable exact identity, gates, blockers and boundary. |
| `reference.py` | Stdlib-only deterministic builder and fail-closed validators. |
| `run.py` | Byte-identical regeneration of generated artifacts. |
| `report.json` | Canonical DEFER report with adverse controls and absence evidence. |
| `report.json.sha256` | Digest of canonical `report.json` bytes. |
| `SOURCES.sha256` | Deterministic worktree/task-local pin manifest. |
| `test_reference.py` | Deterministic unittest checks; no skips, network or model. |
| `verify.py` | Read-only verifier for clean detached checkout. |
| `*.license` | REUSE sidecars for generated JSON/digest artifacts. |

## Reproduce

From this directory with the pinned interpreter:

```sh
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py` writes only the four generated artifacts in this directory. `verify.py`
is read-only with respect to package evidence. No command downloads, installs,
imports or executes a model or vendor runtime.
