<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-FFMPEG-AFFTDN — FFmpeg afftdn corrected DEFER evidence

Task-local evidence for `SDK-FFMPEG-AFFTDN` (`component=ffmpeg-afftdn`,
`profile=enhancement`). **Decision: DEFER. Status: proposal_only_incomplete.
Qualification: not_qualified.** Missing results never qualify a candidate.

This package corrects the prior `ffmpeg-afftdn` evidence by recording the exact
absence/provenance blocker for the authorized FFmpeg 7.1 build and preserving
all PR #90 review findings as exact open blockers. It does **not** download,
vendor, stage, or execute FFmpeg; it makes **no** runtime, parity, quality,
listening, timing, benchmark, or release claim.

## What this package is

- Deterministic, stdlib-only DEFER evidence builder (`reference.py`).
- Canonical JSON contract/report + SHA-256 sidecar + `SOURCES.sha256` pins.
- Exact blocker record for absent authorized FFmpeg 7.1 build/provenance.
- Exact blocker record for PR #90 review findings on old head
  `837826b3512768b8a36971be598efef12db0fdcc`.
- 8 blocked release gates with explicit reopen conditions.
- Clean-checkout verifier that does not depend on workspace layout and does not
  hash mutable `plan/swarm/TASKS.json`.

## What this package is not

- Not an FFmpeg binary, source bundle, wrapper, provider, or runtime.
- Not a download, vendoring, execution, parity run, or quality evaluation.
- Not a public API/ABI/CMake/CI/board/handoff/default-provider change.
- Not a processor exposure or qualification claim.

## Exact task identity

| Field | Value |
|---|---|
| Task | `SDK-FFMPEG-AFFTDN` |
| Title | `FFmpeg afftdn` |
| Component | `ffmpeg-afftdn` |
| Repository | `audio-sdk` |
| Mode/profile | `implementation` / `enhancement` |
| Base commit | `0750a68ab82d892fc432e93120fcb9cb65a327ee` |
| Branch | `swarm/SDK-FFMPEG-AFFTDN` |
| Write scope | `docs/task-evidence/ffmpeg-afftdn/` only |

## Boundary (kept)

- Installed v0 unchanged: 16 kHz, mono, float32, 160 samples/call.
- No public API/ABI change, no provider registration/default, no descriptor/
  registry change, no shared CMake/CI/board/handoff change.
- No model/runtime download, vendoring, execution, real audio, listening,
  device timing, benchmark, quality, or release claim.

## Exact absence/provenance proof

| Field | Value |
|---|---|
| Authorized exact FFmpeg 7.1 build staged | `false` |
| Present in worktree/package | `false` |
| Historical size (quoted metadata) | `49,368,728` bytes |
| Historical SHA-256 (quoted metadata) | `6d175a4743ca50256e89a8cdd731100f9cee33bd79aeea46894d209410dc6617` |
| Digest state | `quoted_historical_metadata_not_computed_from_present_bytes` |
| Historical path (reported, absent) | `data/envs/ffmpeg/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1` |
| Configure flags/GPL provenance | unavailable/not staged |

The historical digest is recorded as quoted metadata only. This package did not
compute it from present bytes because no authorized/staged build bytes exist.

## PR #90 review findings preserved as exact blockers

Independent review on old head `837826b3512768b8a36971be598efef12db0fdcc`
([comment 7138212844](https://github.com/armaudia/audio-sdk/pull/90#issuecomment-7138212844))
requested changes. These findings remain open and are recorded as blockers:

1. **Nonfinite clamping (`BLK-02`)**: `reference.py` can turn NaN/nonfinite
   samples into finite +1.0 output; synthetic nonfinite control bypasses
   reconstruction.
2. **Misleading silence SI-SDR (`BLK-03`)**: `scorer.py` reports +120 dB SI-SDR
   for a silent estimate and drops muted windows; missing/adverse outputs can
   look qualified.
3. **Python 3.12 reproducibility (`BLK-04`)**: Python 3.12.16 failed byte
   reproduction despite README claiming 3.11+.
4. **Missing waveform invocation (`BLK-05`)**: advertised waveform entrypoint
   only regenerates evidence; frame prototype can return cached output for
   changed input; gain-one identity is not exact.

## Release gates (all blocked)

| Gate | Status | Reopen condition |
|---|---|---|
| RG-01 Independent exact-head review | blocked | Obtain independent exact-head review approving corrected package/future work. |
| RG-02 Hosted CI on exact head | blocked | Run hosted CI on exact head and record pass/fail evidence. |
| RG-03 Rights-cleared paired cohort | blocked | Provide rights-cleared paired cohort with permitted clean references and frozen scoring protocol. |
| RG-04 Exact FFmpeg build/GPL provenance | blocked | Stage exact FFmpeg build with version, SHA-256 from present bytes, full configure flags, GPL configuration/provenance. |
| RG-05 PR #90 review findings addressed | blocked | Address all PR #90 findings with tests and deterministic evidence on a new exact head. |
| RG-06 Real pinned-tool parity | blocked | Run real pinned-tool parity against authorized FFmpeg build and record exact command/output provenance. |
| RG-07 Pinned target timing/availability | blocked | Measure paced target-device timing, availability, deadline behavior with pinned workload/runtime. |
| RG-08 Provider intake/S10/release approval | blocked | Complete provider intake, S10/protocol clearance, and release approval before any processor exposure. |

## Reopen condition

Stage an authorized exact FFmpeg build with version, SHA-256 computed from
staged bytes, full configure flags, and GPL configuration/provenance; address
all PR #90 review findings (nonfinite clamping, misleading silence SI-SDR,
Python 3.12 reproducibility, missing waveform invocation); then obtain
independent exact-head review and hosted CI on a new exact head before any
runtime/parity/quality claim.

## Reproduction

Run from this directory with pinned interpreter:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py` and `verify.py` perform no network/download/FFmpeg execution. Only this
task directory is written by `run.py`.
