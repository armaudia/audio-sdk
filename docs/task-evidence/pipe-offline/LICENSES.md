<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licenses

This task-evidence package is licensed under Apache-2.0, consistent with the
audio-sdk repository `REUSE.toml` coverage for `docs/**`.

## Included

- Package-authored files in this directory: Apache-2.0 (see SPDX headers and
  `.license` sidecars).

## External observations (not vendored)

This package records metadata observations only. No external source, weight,
checkpoint, runtime, decoder, FFmpeg binary, dataset, audio file, normalization
tool, or derived output is vendored or redistributed.

- DeepFilterNet source code is reported MIT/Apache-2.0 in the rights inventory;
  code terms are not treated as checkpoint clearance.
- `realtime-audio-library/docs/rights_clearance_inventory.md:64` states that
  checkpoint terms remain unresolved in reviewed maintainer records and marks
  the weights **not cleared**.
- `config.ini` (2,067 bytes, SHA-256
  `415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290`) and
  `checkpoints/model_120.ckpt.best` (8,714,073 bytes, SHA-256
  `23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003`) are
  recorded as external byte metadata only.
- The loudness dependency is proposal-only synthetic; no FFmpeg binary, GPL
  component, or external meter is included or invoked.
- DNS2020 is exploratory only and EARS is research-only/not commercial
  acceptance data; neither is included or treated as a permitted cohort.

## Rights gap

Exact checkpoint redistribution/use terms, acquisition attribution, and
training-data provenance are **unrecorded** for SDK packaging. Decoder and
loudness tool provenance, a permitted cohort, an approved intake, and a release
review are also unrecorded. This package therefore makes no pipeline, model,
runtime, quality, timing, benchmark, or release claim.
