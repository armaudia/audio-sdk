<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-ZPLANE-ELASTIQUE — zplane ELASTIQUE vendor-boundary DEFER evidence

**Decision: `DEFER`.** Status `incomplete`; qualification `not_qualified`;
proposal-only. No isolated adapter was prototyped because no approved public
runtime and no user-supplied licensed runtime is available.

## Exact scope

- Task: `SDK-ZPLANE-ELASTIQUE`; component slug: `zplane-elastique`.
- Repository: `audio-sdk`; mode: `external-adapter`.
- Profile: `rate/external-adapter` (rate acceptance profile plus external
  vendor-boundary profile).
- Branch: `swarm/SDK-ZPLANE-ELASTIQUE`.
- Base commit: `b76f0788c22a613b60f11d2084f9dc979aaccb04`.
- Write scope: `docs/task-evidence/zplane-elastique/` and its own fixtures only.

Installed v0 is unchanged: 16 kHz, mono, `float32`, 160 samples per call. No
public API/ABI, `CONTRACTS.md`, provider registry, descriptor, default provider,
shared CMake, shared CI, board, handoff, ruleset, or main-branch change is made.
No provider is registered, no runtime is executed, no vendor code or binary is
vendored, and no benchmark, listening, quality, or release claim is made.

## Vendor boundary verification

Official public pages were read on 2026-11-29. Verification is read-only and is
recorded in `contract.json` and `report.json` as source-reported context; the
package verifier does not use the network.

| ID | Source | Source-reported finding |
| --- | --- | --- |
| VT-01 | <https://licensing.zplane.de/licensing> | zplane technologies are licensed with SDK packages. Models are Commercial (distributed product), Server, In-House, and Academic; In-House/Academic are stated as not for distribution. Fees are negotiated by model and product; static libraries, headers, example source, and documentation are supplied to licensees. A three-week evaluation period is stated. |
| VT-02 | <https://licensing.zplane.de/technology/elastique> | ELASTIQUE PRO, EFFICIENT, and TUNE are described as real-time time-stretch/pitch-shift engines. The download section offers SDK documentation PDFs, not a public runtime. Listed sample rates are 32–384 kHz. |
| VT-03 | <https://products.zplane.de/uploads/Documents/zplane_EULA.pdf> | Public consumer EULA says copies and documentation may not be distributed and no sublicense is granted. This is context only, not the negotiated SDK agreement. |

Pinned research `cpp-library/pipeline-validation/playback-speed-candidates.md`
section 3.7 calls this a commercial SDK with terms via licensing, typically NDA
and per-product fee, no public source, and records that pricing and terms were
not verified. All such statements are labeled `source_reported_not_measured`.
No vendor score, vendor output, or measured quality result is present.

The vendor's documented 32–384 kHz range does not match installed v0's 16 kHz.
Any future work must resolve this through a versioned optional interface, not
by changing installed v0 behavior or defaults.

## Runtime absence

Worktree probes cover `third_party/`, `deps/`, `adapters/`, task-local
`runtime/`, `vendor/`, `assets/`, and installed check-env site-packages paths.
Environment probes cover `ZPLANE_ELASTIQUE_SDK`, `ZPLANE_ELASTIQUE_LICENSE`, and
`ELASTIQUE_SDK_ROOT`. All probes are absent/unset in this package. No SDK,
library, header, license key, corpus, or vendor output is present. A set
environment probe or a present path fails verification; no substitution is
allowed.

## Rate and external profile application

The rate acceptance profile is applied as blocked controls, not as results:
source/output mapping at 1× and changed rate; duration, pitch, transients,
music, silence, unfamiliar speech; rebuffer, drift, final partial window;
pause/filler decisions tied to source timestamps; buffering, validity,
nonfinite, and reset controls. The external profile is applied by separating
allowed access (public pages only), local runtime (absent), vendor-output
scoring (absent), vendor claim (source-reported), fallback/disclosure (this
package), and clean distribution review (blocked). See `contract.json` fields
`rate_profile_application` and `external_profile_application`.

## Release gates (all blocked)

| Gate | Status | Reopen condition |
| --- | --- | --- |
| RG-01 | blocked | Supply an exact immutable ELASTIQUE SDK/runtime version, package digest, platform, and license record from an approved source or procurement. |
| RG-02 | blocked | Record reviewed written commercial/server/in-house/academic terms, evaluation limits, attribution, redistribution, export, and patent constraints. |
| RG-03 | blocked | Pin the exact runtime/build and resolve the vendor 32–384 kHz range against installed v0's 16 kHz through a versioned interface only. |
| RG-04 | blocked | Define and review an optional adapter leaving installed v0, API/ABI, registry, defaults, shared CMake, and CI unchanged. |
| RG-05 | blocked | Run 1× and changed-rate mapping, duration, pitch, transient, music/silence, rebuffer, drift, final partial, and invalid/nonfinite controls on pinned inputs. |
| RG-06 | blocked | Provide rights-cleared matched cohorts and authorized listening or labeled screens; keep source-reported scores separately labeled. |
| RG-07 | blocked | Measure paced target-device fill/flush, deadlines, CPU, memory, underruns, drift, and availability for the exact runtime. |
| RG-08 | blocked | Obtain exact-head independent review, hosted CI, and explicit release approval; missing or adverse results remain non-qualifying. |

## Exact blocker and reopen condition

Blocker `BLK-01` (`RG-01/RG-02`, open, non-qualifying):

> No approved public or user-supplied zplane ELASTIQUE runtime, SDK package, or license is present. Official zplane pages describe negotiated licensing models and SDK contents for licensees, offer documentation PDFs rather than a public runtime, and do not grant redistribution rights for this project. The assigned worktree contains no vendor library, header, license key, or adapter runtime.

Reopen condition:

> Reopen only when an exact immutable, rights-cleared ELASTIQUE SDK/runtime version and written license terms are supplied by the user or obtained under approved procurement; then define the versioned optional boundary, run the rate and external profile controls with separately labeled source-reported scores, and complete independent exact-head review and hosted CI.

## Pinned in-checkout boundary files (SHA-256)

| File | SHA-256 |
| --- | --- |
| `CONTRACTS.md` | `f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69` |
| `api/include/audio_sdk/provider_v0.h` | `f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766` |
| `api/include/audio_sdk/session_v0.h` | `a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1` |
| `docs/provider-intake.md` | `e32610ecf0f3f611269ddebd009ff81ca09cc3b92206fe93c9a149b9960463b5` |
| `scripts/ci.py` | `64d229ef4bc1c11b007eb4fd828846c57121467e7e530a0fd45e135507f9bc9f` |
| `CMakeLists.txt` | `af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04` |
| `.github/workflows/ci.yml` | `ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415` |
| `REUSE.toml` | `c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8` |

The mutable board is never hashed or read at runtime. Only stable linked-row
fields (`id`, `title`, `repository`, `mode`, `component`, `depends_on`,
`evidence`, `deliverable`, `acceptance`, `write_scope`) are embedded.

## Reproduction

From the worktree root, with pinned CPython:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  docs/task-evidence/zplane-elastique/run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  -m unittest -v docs/task-evidence/zplane-elastique/test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 \
  docs/task-evidence/zplane-elastique/verify.py
git diff --check
```

`run.py --all` regenerates `contract.json`, `report.json`,
`report.json.sha256`, and `SOURCES.sha256` three times and requires all four
byte streams to be identical. `verify.py` checks canonical bytes, digest,
source manifest, pinned boundary files, policy, absence, scope, and three more
byte-identical regenerations.

## Non-claims

No vendor runtime, source, binary, license key, real audio, corpus, matched
reference, device timing, listening, benchmark, quality, or release result is
claimed. No sibling TSM evidence is inherited. No gate was weakened.
