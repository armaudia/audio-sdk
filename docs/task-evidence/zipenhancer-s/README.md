<!-- SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-ZIPENHANCER-S — ZipEnhancer-S feasibility blocker evidence

## Decision

`DEFER` · `status=incomplete` · `qualification=not_qualified` · proposal-only
investigation handoff. No model execution, quality score, benchmark result,
listening result, device-timing result or release claim is made.

This package is the task-local record for `SDK-ZIPENHANCER-S` at base commit
`b76f0788c22a613b60f11d2084f9dc979aaccb04` on branch
`swarm/SDK-ZIPENHANCER-S`. It verifies the Enhancement-profile prerequisites
and records an exact external blocker with a reopen condition.

## Verified scope

- Inventory: `zipenhancer-s`, `disposition=sdk-model`,
  `verification_profile=enhancement`; census line 59 describes a dual-path
  Zipformer single-channel denoiser and author-reported offline PESQ values.
- The research-side source references and URLs are provenance only. No exact
  upstream revision, S checkpoint bytes/digest, license/NOTICE bundle, runtime
  or paired clean-reference cohort is staged in this checkout.
- In-repository boundary pins (`CONTRACTS.md`, v0 headers, shared CMake, hosted
  CI workflow, REUSE config and provider intake doc) are hashed from the same
  checkout and checked by `verify.py`.
- The swarm board is never hashed. Only the stable linked-row projection for
  `SDK-ZIPENHANCER-S` and its three dependency rows is gated.

## Exact external blocker

No exact ZipEnhancer-S source revision, S checkpoint bytes and SHA-256, offline
runtime with locked dependencies, reviewed license/NOTICE/rights bundle,
verified 16 kHz mono task geometry and SDK bridge, or rights-cleared paired
clean-reference cohort with identity/noisy/baseline controls is present in this
checkout. Research records upstream URLs and author-reported scores only; no
runnable artifact was executed or qualified here.

## Reopen condition

A caller must supply the exact ZipEnhancer-S source revision and reviewed
license/NOTICE/third-party/data-use bundle; exact S checkpoint bytes, SHA-256
and config-to-score mapping; a pinned offline runtime and dependency lock with
deterministic load and three cold-start byte-identical outputs; verified
16 kHz mono/160-sample geometry, delay/state/drain and SDK bridge; a
rights-cleared paired clean-reference cohort with identity/noisy/task-matched
baseline controls, SI-SDR/STOI, preservation, peak and invalid-output results;
paced target timing/memory/callback evidence; and an OFF-by-default,
unregistered adapter with exact-head independent review, green hosted CI and
explicit release approval. All eight release gates must clear before this task
reopens.

## Release gates

All eight gates are `blocked` and `qualifies=false`:

1. RG-01 exact source/checkpoint/runtime/geometry pins.
2. RG-02 license/NOTICE/rights and permissions review.
3. RG-03 offline runtime and deterministic load.
4. RG-04 installed v0 preservation and opt-in boundary.
5. RG-05 deterministic identity/noisy and rejection controls.
6. RG-06 matched clean-reference cohort and comparisons.
7. RG-07 target timing, memory and callback support.
8. RG-08 independent review, hosted CI and release approval.

## Boundary

Installed v0 is unchanged. No public API/ABI change, no provider registration
or default change, no shared CMake/CI/board/handoff change, and no
benchmark/release/listening claim. No model, audio, binary, vendored upstream
source or runtime is included in this package.

## Clean-checkout verification

`verify.py` resolves only files inside this package and in the same SDK git
checkout. External workspace source pins are recorded provenance and are not
read. It reproduces all generated artifacts three times and requires byte
identity. `report.json.sha256` is the SHA-256 of the exact canonical
`report.json` bytes; no self-referential digest field is stored in the report.
`SOURCES.sha256` lists every package file other than itself.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  docs/task-evidence/zipenhancer-s/run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  -m unittest -v docs/task-evidence/zipenhancer-s/test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  docs/task-evidence/zipenhancer-s/verify.py
```
