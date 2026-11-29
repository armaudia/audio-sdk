<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licenses

This task-evidence package is licensed under Apache-2.0, consistent with the
audio-sdk repository `REUSE.toml` coverage for `docs/**`.

## Included

- Package-authored files in this directory: Apache-2.0 (see SPDX headers and
  sidecars).

## External observations (not vendored)

No external source archive, checkpoint, runtime, dataset, audio or reference
voice is vendored, copied, downloaded or redistributed by this package.

- Upstream MeanVC2 source is observed at
  `research/accent-conversion-20261101/repos/MeanVC2` and is recorded only as
  immutable metadata. It is not copied into this package.
- Prior local one-pair MeanVC2 records and the p360 target reference are
  recorded as narrow source observations. No audio, metric, consent or
  provenance record is reused as SDK evidence.
- The WavLM+ECAPA speaker checkpoint is a manual Google Drive dependency in the
  upstream setup. No digest, license, byte count or redistribution clearance is
  asserted for it.

## Rights gap

Code/weight/runtime/model-card terms, training-data and corpus terms, source
and target speaker consent, target-reference provenance, and output-use terms
are unrecorded. This package therefore makes no model, runtime, voice-quality,
listening, timing, benchmark or release claim.
