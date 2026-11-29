<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# SDK-PIPE-RECEIVE — packet loss recovery and receive conditioning (DEFER)

Task-local **pipeline/restoration** evidence package for `SDK-PIPE-RECEIVE`
(`component=pipe-receive`, `mode=pipeline`). **Decision: DEFER. Status:
proposal_only_incomplete. Qualification: not_qualified.** Missing results never
qualify a candidate. This package records exact blockers; it is not a receive
pipeline, an Opus wrapper or a limiter binding.

## Exact identity

| Field | Value |
| --- | --- |
| Task | `SDK-PIPE-RECEIVE` |
| Title | `Packet loss recovery and receive conditioning` |
| Component | `pipe-receive` |
| Repository | `audio-sdk` |
| Mode / profiles | `pipeline` / `pipeline` + `restoration` |
| Authoritative base commit | `0750a68ab82d892fc432e93120fcb9cb65a327ee` |
| Protocol structural-template base | `b76f0788c22a613b60f11d2084f9dc979aaccb04` (template only, not this task's base) |
| Branch | `swarm/SDK-PIPE-RECEIVE` |
| Owner / reviewer | `agent-SDK-PIPE-RECEIVE` / `reviewer-SDK-PIPE-RECEIVE` |
| Write scope | `docs/task-evidence/pipe-receive/` only |

The authoritative base is the task claim in `plan/swarm/TASKS.json` and the worktree
`HEAD`. The earlier `b76f0788…` value is preserved as the protocol's structural
template base and is recorded separately; it is not asserted as this branch's base.

## What this package is

- Deterministic, stdlib-only evidence builder (`reference.py`).
- Canonical `contract.json` / `report.json`, SHA-256 sidecar and checkout-relative
  `SOURCES.sha256` pins.
- Fail-closed packet-metadata, erasure, lifecycle and strict-JSON controls.
- Exact blocker probes for the Opus runtime, packet/erasure corpus and limiter
  fixture, with eight blocked release gates and one exact reopen condition.
- Clean-checkout verifier; it never reads or hashes the mutable full `TASKS.json`.

## What this package is not

- Not an Opus 1.4 runtime, codec packet, decoder, PLC result or substitute build.
- Not a decoded, concealed, jitter-buffered or limiter-processed audio output.
- Not a peak-limiter binding, SDK provider, descriptor or registry entry.
- Not a quality, listening, STOI/SI-SDR, paced-timing, benchmark or release claim.
- Not a public API/ABI, `CONTRACTS.md`, shared CMake/CI, board or other-handoff change.

## Installed v0 boundary

16 kHz, mono, float32, 160 samples/call is unchanged. No provider is registered,
enabled by default or selected as default; no descriptor settings, public C
boundary, shared build/CI, board or handoff file is modified. No real corpus,
weight, model, license-cleared media or binary is included.

## Exact blocker evidence

1. **Opus runtime and notice absent.** The provenance audit pins a rights-cleared
   arm64 `libopus 1.4` dylib at
   `data/envs/clearvoice/lib/python3.11/site-packages/cv2/.dylibs/libopus.0.dylib`
   with SHA-256 `cf8bc423c712e34df70adb5f61aa8edcc976cfe0cefa50b7ada06c0975600eb3`
   and a bundled notice
   (`data/envs/clearvoice/lib/python3.11/site-packages/cv2/LICENSE-3RD-PARTY.txt`,
   SHA-256 `4fc3c113d53e95da0f3c433655a67067b7310e53af31eb6d280e94cc6927a363`,
   libopus lines 1544–1586). Those two required digests are **source-reported**;
   the bytes are absent and were not recomputed. The only local libopus dylib
   found is at the PyAV path recorded in `report.json["opus_runtime"]["local_dylib_probe"]`;
   its bytes hash to `dca12b81b778f51dc5cecbc789fffaac472de09b102a164d5348b360b238a202`,
   which does **not** match. It was not loaded, invoked, copied or substituted.
2. **Packet/erasure corpus absent.** The only available erasure fixture is a
   synthetic decoder-PLC-style surrogate: 250 frames, erased frames
   `[18, 39, 40, 44, 66, 69, 70, 98, 99, 150, 151, 152, 153, 228, 229, 238, 239]`,
   17 erased frames / 2,720 concealed samples with validity flag 4 and
   `valid_count=0`, and 37,280 valid content samples. No Opus packet was encoded,
   decoded or concealed. The `elastic-pcm-packets` contract is a proposal fixture,
   not a pipeline codec path. No frozen timestamped packet stream, source-clock
   validation, integrated unsupported-packet rejection, burst/reset result or
   stage ablation exists.
3. **Limiter fixture 17/18 and no binding approval.** The task-local limiter fixture
   was rerun with pinned Python 3.12.16: 17 passed, 1 failed
   (`test_report_is_canonical_and_repeatable`). Committed and regenerated canonical
   reports have identical length (25,591 bytes) and differ in exactly 3 bytes at
   first offset 19,853:
   `envelope_correlation_degraded_anchor` `0.8490950052594354` → `0.8490950052594355`
   and `envelope_correlation_reference` `0.9984997708878866` → `0.9984997708878858`.
   The difference is recorded, not rounded away. The limiter has no approved
   binding for this host recipe and remains unregistered.

## Fail-closed controls

Packet shape validation rejects missing/unknown fields, wrong target/rate/format/
frame geometry, bad epoch/position/clock mapping, unsupported flags, unsupported
or corrupt/late packets, erasures carrying payload and oversized payload refs.
A `PacketStream` ledger rejects stale epochs, duplicates, future packets, a fifth
consecutive erasure and calls after close without advancing state. Accepted packets
and declared erasures produce **no audio and no concealment output**. Strict JSON
rejects duplicate keys, NaN/Infinity and trailing data. The clock/slot control uses
exact integer source intervals; it produces no audio or quality evidence.

## Release gates

`contract.json` and `report.json` carry exactly `RG-01` … `RG-08`, all `blocked`:
exact Opus runtime/notice; exact decoder reproduction; frozen packet/erasure
corpus; illegal-packet rejection and clock checks; burst/reset and concealment
validity; limiter binding approval; limiter canonical reproduction; and
end-to-end comparison/timing/release review. All eight remain in `remaining_gates`.

## Reopen condition

Stage the rights-cleared exact Opus 1.4 dylib whose bytes hash to
`cf8bc423c712e34df70adb5f61aa8edcc976cfe0cefa50b7ada06c0975600eb3` with the
preserved notice hashing to
`4fc3c113d53e95da0f3c433655a67067b7310e53af31eb6d280e94cc6927a363` and independent
rights review; approve the limiter binding for the host recipe and resolve or
explicitly adjudicate the 17/18 canonical envelope-correlation reproduction failure
to 18/18 byte-identical output; then freeze the timestamped packet stream and
erasure masks and run identical-packet no-loss, silence, repeat, Opus and
stage-removed ablations with burst/reset, rejection, validity, source-clock, drain,
quality and measured paced-clock/buffer evidence under independent release review.
**Do not substitute a different Opus build and do not claim receive quality or
timing before those results exist.** The machine-readable exact condition is
`report.json["reopen_condition"]`.

## Reproduction

From this directory with the pinned interpreter and deterministic environment:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 -m unittest -v test_reference.py
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 run.py --all
PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 verify.py
```

`run.py --all` regenerates canonical bytes three times per artifact and refuses to
write if any pass differs. `verify.py` performs three cold-start report
regenerations and checks the committed sidecar, all pins, strict JSON, exact
blocker values, 8 blocked gates, licensing and task-local write scope. No network,
download, codec, audio or device access is used.
