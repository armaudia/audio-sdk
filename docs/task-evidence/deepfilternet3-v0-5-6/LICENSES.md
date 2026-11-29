<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licenses

This task-evidence package is licensed under Apache-2.0, consistent with the
audio-sdk repository `REUSE.toml` coverage for `docs/**`.

## Included

- Package-authored files in this directory: Apache-2.0 (see SPDX headers/sidecars).

## External observations (not vendored)

This package records metadata observations only. No external source, weights,
runtime, dataset, audio, or derived model output is vendored or redistributed.

- DeepFilterNet source code is reported MIT/Apache-2.0 in the rights inventory;
  code terms are not treated as checkpoint clearance.
- `realtime-audio-library/docs/rights_clearance_inventory.md:64` states that
  checkpoint terms remain unresolved in reviewed maintainer records and marks
  the weights **not cleared**.
- `adapters/deepfilternet3-python/requirements.lock` is recorded as caller-owned
  metadata (SHA-256
  `7e3135f4211dbb57004f8f93b49be94db3f3b0bf23cbf5b4476ad67a0bc2be95`); no
  wheel, binary, or runtime from that lock is included or executed here.
- Historical DNS2020/EARS observations remain exploratory/research-only and are
  not acceptance or redistribution evidence.

## Rights gap

Exact checkpoint redistribution/use terms, acquisition and private-evaluation
attribution, and training-data provenance are **unrecorded** for SDK packaging.
This package therefore makes no model, runtime, benchmark, or release claim.
