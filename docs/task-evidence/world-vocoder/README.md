<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-WORLD-VOCODER — WORLD vocoder feasibility blocker package

**Base: `b76f0788c22a613b60f11d2084f9dc979aaccb04`; branch
`swarm/SDK-WORLD-VOCODER`. Status: `proposal_only_incomplete`; evidence
`incomplete`; decision `DEFER`; qualification `not_qualified`; eight release
gates blocked by five exact open blockers.** This directory is
task-local feasibility evidence for `SDK-WORLD-VOCODER` (`component=world-vocoder`,
`mode=feasibility`, Voice profile). It is **not** a WORLD vocoder implementation
and **not** a qualification result. No WORLD source import, build, execution,
weight, runtime, feature input, audio, corpus, listening, device timing,
benchmark, or release claim is present. **No result here qualifies WORLD vocoder.**

## Proceed / defer decision

**DEFER.** Exact WORLD source revision/license/notice provenance, pinned
deterministic build/runtime, reviewed terms/output use, and a rights-cleared
Voice-profile cohort with controls are absent. Before any adapter/provider
exposure, this row needs a separate versioned intake with reviewed rights,
deterministic offline runtime, Voice-profile measurements, and an explicit
OFF-by-default/opt-in boundary. A readiness conclusion with an exact external
blocker is not a qualification or release pass.

## Scope

- Task-local only: `docs/task-evidence/world-vocoder/`.
- Stable linked-row identity gating only; the mutable board file is not hashed.
- Deterministic stdlib-only regeneration, strict JSON, exact pins, 3x
  byte-identical cold-start regen, and adverse/missing/invalid/nonfinite
  rejection coverage.
- Workspace-independent verifier: no audio-root discovery, no workspace file
  reads, no board read. The exact Voice-profile row is kept in
  `voice_profile_source.md`; the five external source digests were computed once
  from the byte-exact files present at the pinned base and are stored as
  immutable constants (`source_pin_provenance` in `contract.json`/`report.json`).
- Exact, reproducible gate/blocker evidence: `gate_blocker_evidence` in both
  contract and report is derived from the blocked artifacts and blocked
  Voice/quality/timing rows through each blocker's `evidence_ids`; `verify.py`
  recomputes it and checks every gate's `blocked_by` links and every item's
  status. No result is promoted to passing by a missing artifact.
- No provider registration, installed-v0/ABI/registry/default/shared-build/CI
  change, real corpus/weights/runtime, listening, device timing, benchmark, or
  release claim.

## Boundary

Installed public v0 geometry remains unchanged and unexercised by this package:
16 kHz, mono, float32, 160-sample frames. No SDK callback is invoked, no model
I/O is claimed, and no provider is registered or default-enabled.

## Reproduction

Pinned interpreter: Python 3.12.16. Environment:

```sh
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
```

Commands:

```sh
python3.12 run.py --all
python3.12 -m unittest -v test_reference.py
python3.12 verify.py
```

`run.py --all` (or `all`) regenerates `contract.json`, `report.json`,
`report.json.sha256` and `README.md` three times from the pinned interpreter and
fails unless every pass is byte-identical; `SOURCES.sha256` is regenerated from
the resulting bytes. The verifier works from a clean detached checkout of the
PR head with no workspace layout: it checks the eight SDK boundary pins, the
local Voice fixture digest, and the derived gate/blocker evidence, then
recomputes the canonical report digest. Cold-start regeneration repeats 3x and
must be byte-identical. Network and runtime are not required.

## Canonical digests

- `contract.json` SHA-256: `5c2d02c70f22ae0dc85cf5e072c2c656d8bad5e2f6226d7a8045c450e4e386ec`
- `report.json` SHA-256: `1167a3b5a02029cac4de6fbbd90029edf2076d5fd5c7f400553b2912a933ab18`
- `report.json.sha256` SHA-256: `82da3a34669cff04dc8465a706700ab6311b798ed02a7d0d9cfced36a56883c4`
- `SOURCES.sha256`: generated pin manifest; it cannot pin its own bytes and is
  therefore not self-digested here. Its exact bytes are reproduced by
  `run.py --all` and checked by `verify.py`.
