<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-ZIPENHANCER-M — ZipEnhancer-M feasibility (DEFER)

Task-local feasibility evidence for `SDK-ZIPENHANCER-M` (`component=zipenhancer-m`,
`profile=enhancement`). **Decision: DEFER. Status: proposal_only_incomplete.
Qualification: not_qualified.** Missing results never qualify a candidate.

This package records exact task identity, installed v0 boundary constraints,
external source observations, deterministic fail-closed admission controls, and
exact blockers/reopen conditions. It does **not** include or execute ZipEnhancer
weights/runtime, does **not** produce candidate audio, and makes **no** quality,
listening, timing, benchmark, or release claim.

## What this package is

- Deterministic, stdlib-only evidence builder (`reference.py`).
- Canonical JSON report/contract + SHA-256 sidecar + SOURCES pins.
- Fail-closed admission/rejection checks for invalid requests/JSON/lifecycle.
- Identity harness control only (bit-exact synthetic framing; not denoising).
- Clean-checkout verifier that does not depend on workspace layout and does not
  hash mutable `plan/swarm/TASKS.json`.

## What this package is not

- Not a ZipEnhancer implementation, wrapper, provider, or runtime.
- Not a model download, weight read, ONNX/PyTorch execution, or parity run.
- Not a paired SI-SDR/STOI, clean-speech, listening, timing, or release result.
- Not a public API/ABI/CMake/CI/board/handoff/default-provider change.

## Exact task identity

| Field | Value |
|---|---|
| Task | `SDK-ZIPENHANCER-M` |
| Title | `ZipEnhancer-M` |
| Component | `zipenhancer-m` |
| Repository | `audio-sdk` |
| Mode/profile | `feasibility` / `enhancement` |
| Base commit | `b76f0788c22a613b60f11d2084f9dc979aaccb04` |
| Branch | `swarm/SDK-ZIPENHANCER-M` |
| Write scope | `docs/task-evidence/zipenhancer-m/` only |

## Boundary (kept)

- Installed v0 unchanged: 16 kHz, mono, float32, 160 samples/call.
- No public API/ABI change, no provider registration/default, no descriptor/
  registry change, no shared CMake/CI/board/handoff change.
- No model/runtime download, vendoring, execution, real audio, listening,
  device timing, benchmark, quality, or release claim.

## External observations (metadata only, not verified as package bytes)

| Observation | Value | Status |
|---|---|---|
| Inventory row | `zipenhancer-m` maps to `SDK-ZIPENHANCER-M`, enhancement, census cites ZipEnhancer-S/M | recorded |
| Paper | arXiv:2501.05183 / ICASSP 2025, ZipEnhancer S/M ablations; reported PESQ DNS2020 3.69, VCTK+DEMAND 3.63 | source-reported, not reproduced |
| ModelScope base model | `iic/speech_zipenhancer_ans_multiloss_16k_base`, API reports Apache-2.0, onnx 9,805,700 B sha256 `93f5b756...`, pytorch 8,424,575 B sha256 `b1889691...`, config downsampling `[1,2,2,1]`, encoder_dim 64 | observed via API, not downloaded/verified in package |

The observed ModelScope artifact/config appears S-like; it does **not** establish
an exact, admissible ZipEnhancer-M checkpoint for this task.

## Exact blockers

1. **Exact ZipEnhancer-M checkpoint identity missing.** No authoritative M-specific
   checkpoint bytes/SHA-256 are pinned/admitted in worktree. Public base model is
   S-like and cannot be substituted for M.
2. **Rights/redistribution not cleared.** No auditable SDK rights bundle for exact
   M weights/runtime/derived artifacts; model-card license metadata is insufficient.
3. **SDK-consumable runtime absent.** No pinned, reproducible runtime admitted in
   worktree; external ModelScope/PyTorch/ONNXRuntime stack not executed.
4. **Evidence absent.** No exact parity oracle, rights-cleared paired cohort,
   independent listening/screen, or target timing/memory/deadline evidence.

## Reopen condition

Provide exact ZipEnhancer-M source/checkpoint identity with authoritative byte
digests; record rights/redistribution for exact weights/runtime; provide pinned
SDK-consumable runtime; regenerate exact parity outputs (3x byte-identical); run
rights-cleared paired enhancement evaluation and independent listening/screen;
measure target timing/memory/deadline; then complete opt-in provider intake and
independent release review.

## Reproduction

Run from this directory with pinned interpreter and `PYTHONDONTWRITEBYTECODE=1`:

```sh
PYTHONDONTWRITEBYTECODE=1 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py` and `verify.py` perform no network/download/model execution. Only this
task directory is written by `run.py`.
