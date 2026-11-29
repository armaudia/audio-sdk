<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-ZENCASTR-LAUGHTER-DETECTION — Zencastr laughter-detection feasibility

**Disposition: `DEFER` / `incomplete` / `not_qualified`.** This is a bounded,
deterministic feasibility investigation. It verifies the exact source lead,
the task geometry and the accepted Rate profile, probes for the exact event
encoder and its runtime, and records that the deliverable's two specific
requirements — **pinning the exact event encoder** and **measuring laugh false
alarms on speech** — cannot be met from the staged material. No detection
quality is claimed, and no provider, adapter, model or runtime is enabled.

Owner: `agent-SDK-ZENCASTR-LAUGHTER-DETECTION`; independent reviewer:
`reviewer-SDK-ZENCASTR-LAUGHTER-DETECTION`. Base commit
`b76f0788c22a613b60f11d2084f9dc979aaccb04`; branch
`swarm/SDK-ZENCASTR-LAUGHTER-DETECTION`; component
`zencastr-laughter-detection`. Acceptance profile: **Rate** applied to a
**feasibility**-mode task (`rate/feasibility`).

| Field | Record |
| --- | --- |
| Repository and write scope | `audio-sdk`; `docs/task-evidence/zencastr-laughter-detection/` and its own fixtures only |
| Mode and profile | `feasibility`; `rate` / `Rate` (from `plan/INVENTORY.json` `verification_profile`) |
| Outcome | Deferred; exact blocker and reopen condition recorded below |
| Source and plan pins | `cpp-library/pipeline-validation/playback-speed-candidates.md` line 883; `plan/INVENTORY.json` component row; `plan/swarm/VERIFICATION.md` Rate row |
| Exact event encoder | **Not pinned**: only the source-reported phrase "MIT base encoder" exists; no model id, immutable revision, weights digest/byte count or ONNX graph digest |
| Laugh false alarms on speech | **Not measured**: no speech-negative cohort, laughter labels, threshold sweep or frozen scorer exists; no value is reported, not even a zero |
| Rights | Source-reported MIT claim only; no reviewed per-weight terms or commercial/output-use decision |
| Installed v0 | Unchanged: 16 kHz, mono, float32, 160 samples/call; no public API/ABI, provider registry, default, shared CMake or CI change |

## What the source actually says

The pinned candidate note records, for the Zencastr row: "Close-mic
conversational speech, ONNX, MIT base encoder ... single-event model;
window/hop and real-time cost need measuring". The plan note is explicit:
"Pin exact event encoder and measure laugh false alarms on speech." The same
note states there was no local build or benchmark of Zencastr laughter, and
the merged `survey-det-04` evidence map records the row as considered only,
with window/hop, cost and laugh false alarms on speech unmeasured.

These are **source-reported** statements. They are not a runnable source, an
exact asset set, a rights grant, an event encoder identity or a detection
result. The task's `evidence_status` is `considered`, and no adjacent local
execution is promoted into this component's evidence.

## Exact blocker and reopen condition

`BLK-01` / `RG-01`: the exact event encoder identity is absent. Reopen by
supplying the exact encoder id, immutable source revision, weights SHA-256 and
byte count, and ONNX graph digest, together with the exact laughter-head
version.

`BLK-05` / `RG-05`: laugh false alarms on speech are unmeasured. Reopen by
running the pinned encoder offline and producing a frozen-scorer threshold
sweep with false alarms on speech, onset/offset and stratified FN/FP on a
rights-cleared, speaker/session-disjoint speech-negative and laughter-positive
cohort.

Additional open gates cover reviewed encoder/data rights (`RG-02`), a pinned
offline runtime with deterministic settings and load trace (`RG-03`), the
matched cohort (`RG-04`), Rate-profile and paced timing coverage (`RG-06`), an
OFF-by-default opt-in adapter with clean-install proof (`RG-07`), and
independent exact-head release approval (`RG-08`). Every gate remains
`blocked`; DEFER stays in force until all are closed.

## Absence evidence

Eleven direct existence probes were recorded at authoring time (five workspace
candidate paths, six external weight/runtime/cache paths). Every probe was
absent. There was no recursive workspace walk, no download, no network access,
no import of source or runtime, no weight load, no audio read and no model
execution. Absence is recorded as **missing**, never as a negative detection
result. The frozen record is rechecked against the original workspace when that
workspace is still reachable; it is never re-derived from a detached checkout.

## Scope and boundary

- No Zencastr weight, ONNX graph, lockfile, audio, label, scorer or run artifact is present.
- No model/runtime is downloaded, vendored, imported or executed; no real audio is read.
- No laugh false-alarm value, precision/recall, boundary error, listening,
  device-timing, benchmark or release result is reproduced.
- No event-conditioned action is implied: a laughter label is advisory and is
  not permission to mute, delete, time-scale or otherwise alter audio.
- No provider registration, descriptor, default selection, public ABI,
  installed-v0, shared CMake or CI change; board and handoff files are not written.
- All generated files are task-local; no workspace path or model cache is written.

## Files and reproduction

`reference.py` builds the report from frozen, recorded constants using strict
JSON parsing and fail-closed disposition checks. Source pins, boundary pins,
document anchors, linked-row identity and absence probes were derived once from
the bytes present at authoring time; they are rechecked opportunistically when
the original files are reachable, but no external path or git state is required
to regenerate or verify. `SOURCES.sha256` pins only the bytes inside this
package. `run.py` regenerates `report.json`, `report.json.sha256`,
`contract.json` and `SOURCES.sha256` byte-for-byte. `verify.py` recomputes all
artifacts, checks licensing and task-local scope, and repeats regeneration in
three cold-start processes with no workspace or git available.
`test_reference.py` checks exact disposition, adverse rejection and cold-start
repeatability.

```sh
cd docs/task-evidence/zencastr-laughter-detection
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
python3 -m reuse lint
git diff --check
```

Canonical `report.json` SHA-256: `796c549f31f9f697ee85ff5edf0ba38f93549d3973631fe0e632362bd800596d`.

`AUDIOML_WORKSPACE_ROOT` can point to the enclosing `audioml` checkout when
automatic workspace discovery is unavailable. A pin is a SHA-256 over bytes
actually present; it grants no rights and verifies no absent media or weights.
