<!--
SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
SPDX-License-Identifier: Apache-2.0
-->

# SDK-YOURTTS — YourTTS blocker evidence

> Decision: **DEFER**. Status: **incomplete**. Qualification: **not_qualified**.  
> Profile: **Voice**. Proposal-only, task-local, deterministic, fail-closed.
>
> Base commit: `b76f0788c22a613b60f11d2084f9dc979aaccb04`; branch: `swarm/SDK-YOURTTS`.

## Why DEFER

YourTTS is a voice/speech-to-speech conversion feasibility row. This package
records blocker evidence only: no exact reviewed YourTTS source revision,
checkpoint/weights, pinned offline runtime, rights/terms review, rights-cleared
voice cohort with consent/reference/output-use records, or approved matched
reference/protocol is present in this workspace. Missing evidence never
qualifies.

Pinned context (not matched evidence): inventory marks YourTTS as
`unavailable/blocked`; candidate matrix row 46 reports no local checkpoint,
source checkout, or speech-conversion adapter; accent-conversion research marks
YourTTS/VITS streaming adaptations as not run and generic speech synthesis/voice
cloning rather than an official sub-100 ms streaming audio-to-audio accent
conversion checkpoint.

## Scope / non-claims

- No model/source/weights/runtime/audio/corpus downloaded, loaded, executed,
  vendored, or redistributed.
- No listening, device timing, benchmark, quality, identity, naturalness,
  latency, or release claim.
- No provider registration, descriptor/registry/default, installed v0/ABI,
  shared build, CI, board, or handoff change.
- Task-local only: `docs/task-evidence/yourtts/`.

## Voice profile (all blocked)

| ID | Requirement | Status |
| --- | --- | --- |
| VP-01 | Freeze permitted input and target references, task and language/speaker groups. | blocked |
| VP-02 | Preserve text and semantic content, identity/similarity and naturalness as separate outcomes. | blocked |
| VP-03 | Record alignment, first-output/tail timing and the exact target condition. | blocked |
| VP-04 | Consent, reference availability and output use are independent gates. | blocked |

## Release gates (8 blocked)

| Gate | Title | Status |
| --- | --- | --- |
| RG-01 | Source revision and license provenance | blocked |
| RG-02 | Checkpoint identity and geometry | blocked |
| RG-03 | Rights and output terms | blocked |
| RG-04 | Pinned runtime and deterministic load | blocked |
| RG-05 | Consent, reference availability and output use | blocked |
| RG-06 | Frozen voice cohort and separated outcomes | blocked |
| RG-07 | Alignment and timing evidence | blocked |
| RG-08 | Independent review and release boundary | blocked |

## Exact blockers (6 open)

| Blocker | Status | Summary |
| --- | --- | --- |
| BLK-01 | open | No exact reviewed YourTTS source/revision/LICENSE/NOTICE/archive digest. |
| BLK-02 | open | No exact checkpoint/weights with filename, byte count, SHA-256, format, geometry. |
| BLK-03 | open | No pinned offline deterministic runtime/install digest/host profile. |
| BLK-04 | open | No reviewed source/weight/model-card/output/voice-use terms. |
| BLK-05 | open | No rights-cleared frozen voice cohort, target refs, consent, or groups. |
| BLK-06 | open | No approved reference/protocol or separated content/identity/naturalness/timing evidence. |

## Reproduce

Pinned Python: **3.12.16**. Environment: `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0`.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 -m unittest -q docs.task-evidence.yourtts.test_reference
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 docs/task-evidence/yourtts/run.py all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 docs/task-evidence/yourtts/verify.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 docs/task-evidence/yourtts/verify.py --scope-regressions
```

`run.py all` performs 3 cold-start byte-identical regenerations and writes only
task-local files. `verify.py` is read-only (temp dir for cold-start checks) and
enforces newest-merge-base branch-diff scope (`origin/main`→`main`, fail closed
`scope_base_unavailable`) and `base_out_of_scope_change`.

## Exact scope-regression fixtures

The three regressions are named tests with self-contained temporary git
repositories, not an external board checker. `plan/swarm/check.py` lives in a
different repository and is **not** a claimed or required check here.

| ID | Test | Fixture | Expected diagnostic |
| --- | --- | --- | --- |
| SR-01 | `test_scope_base_newest_merge_base_and_out_of_scope_change` | `origin/main` at base plus a newer sibling merge on local `main`; commit outside the task prefix | `base_out_of_scope_change:CONTRACTS.md`; sibling merge excluded from diff |
| SR-02 | `test_scope_base_falls_back_to_main` | no `origin/main`, local `main` at base | base resolves to base; no violations |
| SR-03 | `test_scope_base_unavailable_fails_closed` | neither ref present; outside-scope commit staged | `scope_base_unavailable` (stable even after further out-of-scope commits) |

Stable command from a clean detached checkout (no board, source root or fixed
workspace layout):

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 docs/task-evidence/yourtts/verify.py --scope-regressions
```

## Pinned digests

The table below covers every task-local pinned file except `README.md` itself
(a file cannot contain its own final digest). `SOURCES.sha256` pins `README.md`
separately. The table is checked against live bytes by the unit tests.

<!-- DIGEST_TABLE:START -->
| Path | SHA-256 | Bytes |
| --- | --- | ---: |
| `LICENSES.md` | `039aaad7b4a9ef4097256440b178aa104abf72d40399b5455b2185e1c919e45e` | 501 |
| `SOURCES.sha256.license` | `0cee6dbd32d491e605ec18007dec80715aeff3e7a7d90e36361b0261cb42bf47` | 85 |
| `contract.json` | `e410caf7840518efad095df8cb27eaf97b8fe4554751079630411da5dfb00baa` | 25848 |
| `contract.json.license` | `0cee6dbd32d491e605ec18007dec80715aeff3e7a7d90e36361b0261cb42bf47` | 85 |
| `reference.py` | `355973ea9c234b2a166c491770c9aa08d94a60754cb795fd1be98885cf23b6fb` | 49614 |
| `report.json` | `75f1bf1dc398ff2f24b1c45e2b2eedfff145c6576963c586ba99cdd6e5a18884` | 26237 |
| `report.json.license` | `0cee6dbd32d491e605ec18007dec80715aeff3e7a7d90e36361b0261cb42bf47` | 85 |
| `report.json.sha256` | `d43736fa0739592eaf0c3550336b83fb4f267ae06461fd41fe556a1e75ca1a7b` | 78 |
| `report.json.sha256.license` | `0cee6dbd32d491e605ec18007dec80715aeff3e7a7d90e36361b0261cb42bf47` | 85 |
| `run.py` | `a6b6c377bfca84762b38a95ecbb536e082d6e10925061e7b6a116b912e9f442b` | 4643 |
| `test_reference.py` | `ffdafaef31a92acd1afe13d439310bf37ed920b25daa154b1ac789543fa2941f` | 11342 |
| `verify.py` | `c48a54bab397af6e900d306e0d2598c8f73344432bcb9b5f1277e277f1116cca` | 15502 |
<!-- DIGEST_TABLE:END -->
