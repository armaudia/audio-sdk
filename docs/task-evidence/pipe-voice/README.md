<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-PIPE-VOICE — consented offline voice pipeline (DEFER)

Task-local **pipeline/voice** evidence package for `SDK-PIPE-VOICE`
(`component=pipe-voice`, `mode=pipeline`, `profile=voice`). **Decision: DEFER,
before any provider exposure.** Status `proposal_only_incomplete`, evidence
`incomplete`, qualification `not_qualified`. Missing, synthetic or
source-reported-only results never qualify a candidate.

This package verifies the voice-pipeline prerequisites and records the exact
blocker. It is **not** a voice conversion pipeline, not MeanVC2, not Seed-VC
25M, not a TTS engine, and not a normalization or provenance binding. No model
was downloaded, imported, built, loaded or executed; no audio, transcript,
converted sample or text output was produced; no listening, quality,
identity/similarity, naturalness, alignment, first-output/tail, device timing,
benchmark or release claim is made.

## Exact identity

| Field | Value |
| --- | --- |
| Task | `SDK-PIPE-VOICE` |
| Title | `Consented offline voice and accent experiments` |
| Component slug | `pipe-voice` (assigned evidence slug/task-local scope; board row has no `component` field) |
| Repository / mode | `audio-sdk` / `pipeline` |
| Profile / secondary | `voice` / `pipeline` |
| Authoritative base commit | `54ebaf888db0ea21e92df7f8fe964d528bc20b27` |
| Protocol structural-template base | `b76f0788c22a613b60f11d2084f9dc979aaccb04` (template only, not this branch's base) |
| Branch | `swarm/SDK-PIPE-VOICE` |
| Owner / reviewer | `agent-SDK-PIPE-VOICE` / `reviewer-SDK-PIPE-VOICE` |
| Write scope | `docs/task-evidence/pipe-voice/` only |

The authoritative base is the task claim and this worktree `HEAD`; the earlier
template base is recorded separately and is not asserted as this branch's base.

## Verified prerequisite state

All five declared dependencies are board-`done` and review-`approved`:
`BENCH-FND-CHECK`, `SDK-FND-NN`, `SDK-PEAK-LIMITER-REFERENCE`,
`SDK-MEANVC2` and `SDK-SEED-VC-25M`. The two blocking voice dependencies are
now exact task-local DEFER evidence packages, not qualified candidates:

| Dependency | Evidence head | Squash merge | Report SHA-256 | Candidate |
| --- | --- | --- | --- | --- |
| `SDK-MEANVC2` (PR #499) | `8146dc3894a345bfa8b334512c7c8e5694ec3cf0` | `54ebaf888db0ea21e92df7f8fe964d528bc20b27` | `28b6ba69335d2880ccdd66e5388e1808fd3f27e526a776c278a6c74f5002dbab` | `DEFER`/`not_qualified` |
| `SDK-SEED-VC-25M` (PR #498) | `398eaab36064db5be6ab8239bfbe648cf5fe7449` | `f0e034b9b2df1dac8d1d8265200c268eaa3c56bc` | `bb1f31305e6f5ff3d771fd96f2d4743823080d66d48470ab5a9c93f40d5fa7a9` | `DEFER`/`not_qualified` |

Those two report digests were recomputed from the bytes present in this
checkout and are pinned in `SOURCES.sha256`; the head/merge/PR values are exact
source-reported handoff facts embedded as constants. Board status `done` and
review approval apply to the evidence packages only — **no exact asset,
runtime, rights, consent or cohort is promoted by a done dependency**. The
board's mutable full `TASKS.json` is neither read nor hashed by `verify.py`;
only stable linked-row identity `{task_id,title,mode,repository,component}`
and authoring-time observations are embedded.

## Exact blocker

1. **Exact assets and runtime absent.** No SDK-admissible bytes, byte count or
   SHA-256 exists for MeanVC2's `meanvc2_40ms_40ms.safetensors`,
   `meanvc2_120ms_40ms.safetensors`, `wavlm_large.pt`, `wavlm_large_cfg.pt`,
   `wavlm_large_finetune.pth`, `fastu2pp_80ms.pt`, `fastu2pp_160ms.pt` and
   `vocos.pt`, or for Seed-VC 25M v1's `seed-uvit-tat-xlsr-tiny`, `XLS-R`,
   `CAMPPlus` and `HiFT`. No pinned offline runtime, lockfile or loader is
   present. Seed-VC V2 and MeanVC2 neighbor checkpoints are non-substitutes.
2. **Rights, consent and target absent.** No reviewed code/weight/runtime/data
   rights, verified source-speaker/target-voice consent, target-reference
   provenance, output-use terms, frozen consented cohort or language/speaker
   groups exist.
3. **No pipeline result.** No waveform VC, accent conversion, separate text
   synthesis, normalization binding, provenance artifact, transcript,
   identity/converted control, content/identity/naturalness score, alignment,
   first-output/tail, device timing, stage ablation or adverse control exists.
   The peak limiter remains an unregistered developer fixture with no binding
   approval for this recipe.

`reference.py` performs fixed, read-only absence checks and **fails closed** if
a required asset, runtime pin, rights/consent/provenance record or cohort
record unexpectedly appears. It never opens an absent asset byte and invents no
digest or size.

## Fail-closed controls

Exactly 15 VC/accent fields and 9 text fields are admitted. Unknown or missing
fields, wrong target/rate/channels/format/frame, non-object requests, bad
epoch/position, nonzero flags, nonfinite or out-of-range samples, empty/invalid
text, missing consent/target/model/speaker/output-use refs and wrong-API
routing are all rejected. A schema-valid VC request still fails with
`EXACT_ASSETS_ABSENT`; a schema-valid text request fails with
`TEXT_API_NOT_IMPLEMENTED`. The stage ledger stops at the first absent gate,
never invokes a candidate and produces no audio or text. Strict JSON rejects
duplicate keys, NaN/Infinity and trailing data.

## Release gates

`contract.json` and `report.json` carry exactly `RG-01` … `RG-08`, all
`blocked`: dependency DEFER inheritance; exact assets/runtime; rights/consent/
target/output use; fail-closed VC/accent/text/stage policy; frozen Voice cohort
and separate outcomes; alignment/first-output/tail/pipeline timing;
stage-removed and adverse ablations; and opt-in intake/release review. All
eight are in `remaining_gates`.

## Exact reopen condition

Reopen only when both blocking DEFER dependencies are reopened and their exact
conditions are satisfied rather than merely board-done: supply every MeanVC2
and Seed-VC 25M v1 asset listed above with authoritative byte counts, SHA-256
digests and failure-closed offline load; pin both isolated runtimes with
dependency digests; record auditable code/weight/runtime/data rights plus
verified source-speaker/target-voice consent, target-reference provenance and
output-use terms; freeze a rights-cleared Voice cohort with language/speaker
groups; then implement the opt-in OFF-default staged waveform-VC/accent
pipeline with a distinct text-synthesis API, consent/target/model fail-closed
gates, normalization and provenance pins, stage-removed ablations, frozen
identity/converted controls, separated transcript/content, identity/similarity
and naturalness outcomes, alignment, first-output/tail and paced timing,
adverse nonfinite/language-mismatch/missing-target controls, and independent
exact-head release review. Seed-VC V2, MeanVC2 neighbor checkpoints and
synthetic or source-reported-only results are explicit non-substitutes; do not
enable a provider or claim voice quality, listening, timing or release before
those results exist. The machine-readable condition is
`report.json["reopen_condition"]`.

## Installed v0 boundary

16 kHz, mono, float32, 160 samples/call is unchanged. No provider is
registered, enabled by default, selected as default or exposed; no descriptor,
registry setting, public API/ABI, `CONTRACTS.md`, shared CMake/CI workflow,
board or handoff file is modified. No model, weight, binary, audio or consented
record is included.

## Reproduction

From this directory with the pinned interpreter and deterministic environment:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py --all` regenerates each payload three times per artifact and refuses to
write if any pass differs. `verify.py` is read-only: it re-checks all pins,
strict/canonical JSON, sidecar digest, exact dependency state, absence probes,
fail-closed controls, eight blocked gates, licensing, task-local scope and
three cold starts from a clean detached checkout. No network, model, runtime,
audio or device access is used.
