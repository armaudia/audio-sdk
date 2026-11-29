<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-WAVLM-LARGE-IN-TOKAN — WavLM-Large in TokAN (research-control, DEFER)

Task-local, proposal-only, `incomplete`, `not_qualified` evidence for
**WavLM-Large in TokAN** (`component_id=wavlm-large-in-tokan`, `voice` profile,
`research-control`). Base commit: `b76f0788c22a613b60f11d2084f9dc979aaccb04`;
branch: `swarm/SDK-WAVLM-LARGE-IN-TOKAN`. Decision: **DEFER**. No missing,
blocked, invalid, or synthetic result qualifies.

## Environment-independent canonical evidence

Canonical `report.json`, `report.json.sha256`, `SOURCES.sha256`, and
`contract.json` are environment-independent: they are derived only from
constants in `reference.py` and immutable files inside this exact SDK checkout.
There is **no workspace probe**, no home
or cache resolution, no network access, no mutable board read, and no external
absolute path in canonical bytes. The referenced research README is outside the
SDK worktree, so no revision, digest, metric, or rights value from it is
restated, and no digests stated here are source digests. `SOURCES.sha256` pins
only SDK checkout files. The pinned CPython is
`/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12` with
`PYTHONDONTWRITEBYTECODE=1` and `PYTHONHASHSEED=0`; three byte-identical
cold-start regenerations from a clean detached checkout are recorded in the
task handoff.

## Exact scope

This package records the research-control comparison boundary: WavLM-Large as
used inside TokAN may be retained/reproduced only as an optional SDK
developer/evidence adapter after all gates clear. It does **not** expose a
processor, register a provider, change defaults, public API/ABI, CONTRACTS,
registry, shared build, or CI. No model/source/checkpoint/runtime/audio is
downloaded, vendored, loaded, imported, or executed. No listening, device
timing, benchmark, or release claim is made.

## Declared source context (no digests, no filesystem probe)

These paths are declared context only. No bytes are read or hashed for them,
and no value from them is treated as evidence.

<!-- source-paths: start -->
| Referenced path (no digest stated) |
| --- |
| `research/accent-conversion-20261101/README.md` |
| `research/accent-conversion-20261101/repos/TokAN/README.md` |
| `research/accent-conversion-20261101/repos/TokAN/infer_wav.py` |
| `research/accent-conversion-20261101/repos/TokAN/configs/tokan.model-only.yaml` |
| `research/accent-conversion-20261101/repos/TokAN/requirements.txt` |
| `research/accent-conversion-20261101/repos/TokAN/tokan/model/ssl_wrapper/wavlm_extractor.py` |
| `research/accent-conversion-20261101/repos/TokAN/tokan/model/ssl_quant/vq_joint.py` |
<!-- source-paths: end -->

## Exact blockers / release gates

| Gate | Status | Qualifies | Reopen condition |
|---|---:|:---:|---|
| RG-01 Exact source/license provenance | blocked | no | Pin immutable TokAN source/license artifacts and reviewed redistribution/product-use clearance. |
| RG-02 Exact WavLM-Large checkpoint identity | blocked | no | Stage exact WavLM-Large assets with byte counts, SHA-256, revision, reviewed terms. |
| RG-03 Pinned runtime and offline reproduction | blocked | no | Provide locked offline deterministic runtime/reproduction logs for the exact encoder path. |
| RG-04 Rights-cleared Voice cohort and labels | blocked | no | Stage reviewed cohort manifest with consent, reference availability, output use, task labels. |
| RG-05 Isolated encoder latency and feature parity | blocked | no | Measure encoder-only latency/memory and parity against pinned TokAN feature contract. |
| RG-06 Voice profile controls and preservation | blocked | no | Run frozen Voice-profile evaluation with controls and separate outcome reporting. |
| RG-07 Target-device timing and availability | blocked | no | Collect paced on-target timing/resources with explicit clock domain and deadline budget. |
| RG-08 Opt-in SDK intake and release | blocked | no | Pass separate opt-in intake with exact-head independent review; keep default OFF. |

Exact upstream blocker: exact TokAN license/NOTICE and WavLM-Large
checkpoint/config/preprocessor bytes are not staged; no pinned offline encoder
runtime, rights-cleared Voice cohort, isolated encoder latency/feature-parity
result, Voice-profile control result, target-device timing result, or opt-in
SDK intake exists. No source-reported full-pipeline result qualifies this task.

Exact reopen condition: reopen only after immutable TokAN license/NOTICE and
WavLM-Large checkpoint/config/preprocessor artifacts with reviewed terms are
staged, an offline encoder-only latency/feature-parity reproduction and a
rights-cleared Voice-profile/target-timing record exist, opt-in SDK intake
passes exact-head independent review, and the canonical package regenerates
byte-identically from a clean detached checkout with no environment-local paths
or mutable external state in hashes.

## Voice profile (blocked)

Required items are frozen input/reference cohort; content/semantic preservation;
identity/similarity/naturalness as separate outcomes; alignment/first-output/tail
timing; consent/reference availability/output use; and isolated WavLM-Large
encoder latency/feature parity. All are blocked/not satisfied.

## Stable board identity

Only stable row fields (`id`, `title`, `repository`, `mode`, `depends_on`,
`component`) are hashed/gated. Mutable TASKS.json fields are excluded and the
full mutable board file is never pinned or read.

## Boundary pins (SHA-256)

<!-- digest-table: boundary -->
| Key | SHA-256 |
| --- | --- |
| `.github/workflows/ci.yml` | `ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415` |
| `CMakeLists.txt` | `af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04` |
| `CONTRACTS.md` | `f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69` |
| `README.md` | `b965bab19a48a82d9c5a67da88b781fa3215f3be4e298607d643445446127a61` |
| `REUSE.toml` | `c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8` |
| `api/include/audio_sdk/provider_v0.h` | `f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766` |
| `api/include/audio_sdk/session_v0.h` | `a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1` |
| `scripts/ci.py` | `64d229ef4bc1c11b007eb4fd828846c57121467e7e530a0fd45e135507f9bc9f` |
<!-- digest-table: end -->

## Scope gate

`verify.py` resolves the **pinned base** `b76f0788c22a613b60f11d2084f9dc979aaccb04`
from the checkout itself; no mutable `origin/main`, `main`, board file, or host
path is consulted. If the pinned base is missing or is not an ancestor of
`HEAD`, verification emits `scope_base_unavailable`. Any committed difference
from that base outside `docs/task-evidence/wavlm-large-in-tokan/` emits
`base_out_of_scope_change` and fails closed. Regression tests cover pinned-base
selection, out-of-scope changes, missing bases, and non-ancestor bases.

## Reproduce

```sh
cd docs/task-evidence/wavlm-large-in-tokan
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --check
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
cd ../../..
python3 -m reuse lint
git diff --check
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 scripts/ci.py
```

Canonical JSON: sorted keys, compact separators, `allow_nan=False`, one trailing
LF. `report.json.sha256` is `sha256  report.json`. `SOURCES.sha256` pins only
SDK-worktree bytes; no source, workspace, cache, home, network, or mutable board
bytes are pinned.

## Licensing / non-claims

No upstream TokAN/WavLM weights, audio, or runtime bytes are redistributed.
TokAN rights remain unreviewed and blocked. This package is Apache-2.0 via SPDX
headers/sidecars.
