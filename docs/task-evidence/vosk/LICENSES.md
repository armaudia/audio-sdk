<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licensing boundary for SDK-VOSK

This task-local evidence package is authored under Apache-2.0. It contains no
Vosk or Kaldi source, model weight, `libvosk` binary, wheel, audio, transcript,
corpus, model card, license text, notice or third-party artifact.

## Task-local files

All files under `docs/task-evidence/vosk/` are Apache-2.0. JSON sidecars carry
`SPDX-FileCopyrightText` and `SPDX-License-Identifier` metadata.

## Byte-exact documentation fixtures

`fixtures/` contains byte-exact, read-only copies of four documentation inputs
used at preparation time. They are task-local provenance snapshots only, not
assets, models, audio, runtime code or qualification evidence:

- `fixtures/VERIFICATION.md` — snapshot of
  `audio-benchmark-platform/plan/swarm/VERIFICATION.md` (Rate profile).
- `fixtures/INVENTORY.json` — snapshot of
  `audio-benchmark-platform/plan/INVENTORY.json` (component identity).
- `fixtures/audio-sdk-plan-README.md` — snapshot of
  `audio-benchmark-platform/plan/audio-sdk/README.md`.
- `fixtures/playback-speed-candidates.md` — snapshot of
  `cpp-library/pipeline-validation/playback-speed-candidates.md`.

Each snapshot has the same SHA-256 as its source path at the recorded base and
is re-verified by `verify.py` from inside the package; no parent-workspace path
is required in a clean detached checkout.

## Boundary pins

`CONTRACTS.md`, `api/include/audio_sdk/provider_v0.h`,
`api/include/audio_sdk/session_v0.h`, `docs/provider-intake.md` and the sibling
Vosk boundary report are pinned by SHA-256 from the SDK checkout itself. They
are read only; none is copied into this package or modified. Presence and a
digest pin are not an admission, license grant, output-use decision or
qualification.
