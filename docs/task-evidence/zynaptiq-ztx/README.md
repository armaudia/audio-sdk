<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-ZYNAPTIQ-ZTX — task-local rate/external-adapter evidence

| Field | Value |
| --- | --- |
| Task | `SDK-ZYNAPTIQ-ZTX` |
| Owner | `agent-SDK-ZYNAPTIQ-ZTX` |
| Reviewer | `reviewer-ZYNAPTIQ-ZTX` |
| Component slug | `zynaptiq-ztx` |
| Repository | `audio-sdk` |
| Branch | `swarm/SDK-ZYNAPTIQ-ZTX` |
| Base commit | `b76f0788c22a613b60f11d2084f9dc979aaccb04` |
| Mode / profile | `external-adapter`; rate acceptance profile |
| Status | `proposal_only_incomplete`, `incomplete`, `not_qualified` |
| Decision | `DEFER` before `opt_in_adapter_exposure` |
| Deferred after | `vendor_artifact_and_rights_intake` |
| Report schema | `audio-sdk/zynaptiq-ztx-rate-report/0.1` |
| Contract schema | `audio-sdk/task-evidence-contract/0.1` |

This directory is the complete task-local evidence package. It documents the
vendor boundary for **Zynaptiq ZTX** and proves that no candidate runtime is
available here. It contains an original deterministic stdlib-only synthetic
probe for exercising the SDK rate acceptance mechanics. The probe is **not**
Zynaptiq ZTX, not a vendor binary, not a vendor header, not an evaluation kit,
not a licensed runtime, not a processor and not a candidate rate result. No
vendor artifact, license, signed SLA, evaluation kit, audio, corpus, model,
device clock or listening result is present, copied, downloaded, loaded,
imported or executed.

## Vendor terms: source-reported only

The vendor pages were read directly on 2026-11-29:

- <https://www.zynaptiq.com/ztx/>
- <https://www.zynaptiq.com/ztx/ztx-versions/>
- <https://www.zynaptiq.com/ztx/license-or-evaluate-ztx/>

They were cross-checked against the pinned research record
`cpp-library/pipeline-validation/playback-speed-candidates.md` (sections
3.13–3.14, read 2026-11-04) and `plan/INVENTORY.json` id `zynaptiq-ztx`.
Every statement below is explicitly **source-reported**; none is a locally
verified term, measured score, or reproduced vendor output.

| Topic | Source-reported statement | Local status |
| --- | --- | --- |
| Product form | Cross-platform high-quality time stretching, pitch shifting, formant shifting and pitch correction as a C/C++ object library and SDK; ZTX Core, FX and Retune APIs are described. | No source, header, binary or SDK is staged. |
| Dynamic rate | ZTX PRO is described as allowing dynamic stretch/pitch parameter changes. ZTX STUDIO (max 2 channels, 8–96 kHz) and ZTX LE (one channel, 44.1/48 kHz) do **not** support dynamic changes. PRO is the only tier that can match the rate profile. | No tier is locally verified; no dynamic-rate claim is made. |
| LE terms | ZTX LE is described as free-to-use only after downloading, signing and emailing a per-product SLA; one SLA is required per product. | No signed SLA or LE SDK access exists here. |
| STUDIO/PRO terms | Pricing and licensing models require a quote request. Evaluation access for STUDIO/PRO requires a web form request for an evaluation kit with examples and documentation. | No quote, evaluation grant, archive, price sheet or license text exists here. |
| Public source | The pinned research record states "No public source". | No public source was downloaded, copied or vendored. |
| Scores | The checked pages make qualitative quality/CPU claims but publish no numeric benchmark, score or reference audio used by this task. | `source_reported_scores` is labeled `source_reported_only`; `numeric_scores_present=false`, `locally_measured=false`, `candidate_scores=[]`. No source-reported score is pooled or restated as a local result. |

The pinned research record also notes that, as of 2026-11-04, no evaluation
kit, pricing or local run was available. Fixed-path absence probes recorded on
2026-11-29 (workspace, SDK worktree and home locations for a ZTX SDK, runtime,
archive, SLA or user-supplied licensed artifact) are all absent; the exact
probe list is in `report.json` under `absence_summary`. These are
fixed-path observations only: no network download, recursive walk or candidate
execution was performed.

## Exact boundary

The installed v0 contract is unchanged: **16 kHz, mono, float32, 160
samples per call**. The package makes no public API/ABI change, no
`CONTRACTS.md` change, no provider registration or default change, no shared
CMake change, no CI change, no board/handoff change, and no change outside
`docs/task-evidence/zynaptiq-ztx/`. No adapter is exposed. New providers would
be OFF, unregistered and non-default. There is no benchmark entry, release
claim, listening claim, device-timing claim or vendor-quality claim. The
mutable full `plan/swarm/TASKS.json` is never hashed; only the stable linked-row
identity (`id`, `title`, `repository`, `mode`, `component`, `depends_on`) is
pinned, with SHA-256
`9cf9e4a00a0a96ef33bc4b20cc038df2be5efb29a644141b0969b025383cb3ec`.

`LICENSES.md` records the authorship and licensing boundary. No Zynaptiq
license text, notice, SLA, SDK terms or product-use grant is copied into this
package.

## Acceptance profile and failure controls

The rate profile is applied with every required item marked `synthetic_only`.
The deterministic surrogate runs 6 synthetic stimuli across 17 rate-coverage
probes plus 1x exact passthrough, rate rebase/drift, a 12485-sample final
partial window, and source-timestamped speech-preservation labels. All measured
numbers are explicitly labeled as surrogate measurements on synthetic clips.
No candidate result, release gate or qualification is promoted.

Failure controls include strict duplicate-key/nonfinite/BOM JSON rejection,
shape-only caller-declared archive handling (never loaded or executed),
adverse cases that are rejected or have metrics withheld with measured
unchanged state digests, and fail-closed rejection before processing when a
caller artifact is absent. All 8 exact blockers (`EB-01`–`EB-08`) and all 8
release gates (`RG-01`–`RG-08`) have exact `blocked` status. `RG-01` covers
immutable vendor/tier/version identity and license references; `RG-08` covers
opt-in provider intake, descriptor/registry review, independent exact-head
review and default/release approval.

## Decision, exact blocker and reopen condition

Decision: `DEFER` before `opt_in_adapter_exposure`; status
`proposal_only_incomplete`, `incomplete`, `not_qualified`.

Exact blocker: no approved public or user-supplied Zynaptiq ZTX runtime,
evaluation kit, signed license/SLA, exact callable API geometry, rights review,
candidate numeric output, held-out cohort, listening result or device-timing
evidence exists. ZTX is source-reported commercial closed-source SDK; PRO is
the only source-reported tier supporting dynamic rate changes; evaluation
access is by request form and STUDIO/PRO pricing is quote-only. The synthetic
probe cannot qualify the candidate.

Reopen condition (verbatim from `report.json`):

> Obtain an approved Zynaptiq ZTX PRO evaluation kit or commercial license (or
> a user-supplied licensed runtime with reviewed rights), with immutable
> vendor/tier/version/platform identity, archive SHA-256 and executed
> license/SLA; admit the runtime only in an isolated, hash-pinned artifact tree;
> clear license, SLA, redistribution, product-use, derivative-output,
> attribution and patent terms; map exact rate/channel/block/dynamic-rate/
> content-delay geometry into the installed 16 kHz mono float32 160-sample
> boundary with parity; qualify on rights-cleared unfamiliar speech and music
> with authorized listening; measure target-device pacing and resources; and
> complete opt-in provider intake and independent exact-head review. Until
> every condition is closed the candidate stays DEFER, incomplete and not
> qualified.

## Reproduction

Run from this directory with the pinned interpreter:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --check
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
git -C "$(git rev-parse --show-toplevel)" diff --check
```

`run.py --all` regenerates `report.json`, `report.json.sha256`, `contract.json`
and `SOURCES.sha256`; 3x cold-start rounds must be byte-identical before
anything is written. `report.json.sha256` is the SHA-256 of the canonical
`report.json` bytes. `verify.py` is read-only and fails closed on stale digests,
promoted results, license gaps, mutable-board hashes, out-of-scope worktree
changes and whitespace damage. Source pins outside the SDK repository are
optional in a detached checkout: their absence is disclosed by the verifier as
`external_pins_unavailable`, never claimed as verified.

## Recorded check evidence

Checks were run with the pinned CPython at the exact head recorded in the
handoff. Evidence and exact outcomes are kept in the handoff at
`plan/swarm/handoffs/SDK-ZYNAPTIQ-ZTX.md`. `SOURCES.sha256` pins the local
source and boundary files present in the implementation workspace; the
verifier recomputes them when present and discloses them as unavailable in a
clean detached checkout.

## SHA-256 pins

Source paths are workspace-relative; `sdk:` paths are SDK-worktree-relative.
These are digests of files actually read. No mutable task board is pinned.

| Source path | SHA-256 |
| --- | --- |
| `source:cpp-library/pipeline-validation/playback-speed-candidates.md` | `661a471ad50e3335b18fdb6d8664f6fda0534ad37196fb9e3f58ff61c58f34b3` |
| `source:REALTIME_COMPONENT_CANDIDATES.md` | `294ee2fbf04ff00e438cded6365312f575be0f0162854fdf46972f670c688f5d` |
| `source:audio-benchmark-platform/plan/INVENTORY.json` | `46d09945deb235cdd948eb48f827aa15fc24ddc8c902668810f7718fc00f889c` |
| `source:audio-benchmark-platform/plan/INVENTORY.md` | `5154a8205516f145a719efc6f1598811f29c9df674b696ba25b78afa7af66130` |
| `source:audio-benchmark-platform/plan/swarm/VERIFICATION.md` | `3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910` |
| `source:audio-benchmark-platform/plan/audio-sdk/README.md` | `f72d6b50a61e7ff469cda0480e8f5ffa93edbfe747a45624db5faad54847be06` |
| `source:audio-benchmark-platform/audio-sdk/CONTRACTS.md` | `f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69` |
| `source:audio-benchmark-platform/audio-sdk/README.md` | `4f6171cb0184ebab76385cbfc1307040ab301f7337a39ca0829bf4827db73c35` |

| SDK boundary path | SHA-256 |
| --- | --- |
| `sdk:CMakeLists.txt` | `af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04` |
| `sdk:CONTRACTS.md` | `f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69` |
| `sdk:REUSE.toml` | `c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8` |
| `sdk:api/include/audio_sdk/provider_v0.h` | `f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766` |
| `sdk:api/include/audio_sdk/session_v0.h` | `a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1` |
| `sdk:scripts/ci.py` | `64d229ef4bc1c11b007eb4fd828846c57121467e7e530a0fd45e135507f9bc9f` |
