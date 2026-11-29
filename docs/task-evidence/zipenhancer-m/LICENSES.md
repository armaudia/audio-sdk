<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licenses

This task-evidence package is licensed under Apache-2.0, consistent with the
audio-sdk repository `REUSE.toml` coverage for `docs/**`.

## Included

- Package-authored files in this directory: Apache-2.0 (see SPDX headers/sidecars).

## External observations (not vendored)

This package records metadata observations only; no external source, weights,
runtime, dataset, or audio are vendored or redistributed.

- ZipEnhancer paper: Haoxu Wang, Biao Tian, "ZipEnhancer: Dual-Path Down-Up
  Sampling-based Zipformer for Monaural Speech Enhancement", ICASSP 2025,
  arXiv:2501.05183. Observed as citation/provenance metadata only.
- ModelScope model card `iic/speech_zipenhancer_ans_multiloss_16k_base` reports
  "Apache License 2.0" (API-observed metadata). This is not treated as an
  artifact-specific SDK redistribution clearance for the exact ZipEnhancer-M
  checkpoint targeted by this task.

## Rights gap

Exact ZipEnhancer-M checkpoint/runtime rights and redistribution clearance are
**unknown/unrecorded** for SDK packaging. This package therefore makes no model,
runtime, benchmark, or release claim.
