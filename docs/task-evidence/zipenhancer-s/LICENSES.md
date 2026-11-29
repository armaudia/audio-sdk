<!-- SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licensing and provenance

This evidence package is licensed under **Apache-2.0**. Python and Markdown
files carry SPDX headers; JSON and digest files use `.license` sidecars. No
license grant for any upstream ZipEnhancer code, model, data or runtime is
added.

## Upstream ZipEnhancer-S material

No ZipEnhancer source checkout, S checkpoint, pretrained weights, runtime,
license text, NOTICE or third-party notice bundle is present in this workspace.
Research records the official project/repository URLs and author-reported
scores, but no immutable revision, reviewed license identity, file digest or
runnable artifact was verified locally. No upstream file is copied here.

## Evidence inputs and boundaries

In-repository boundary files are pinned by SHA-256 in `SOURCES.sha256` and
checked from the same git checkout. External research-side source pins are
recorded provenance from bytes present at generation time; the verifier does
not resolve those workspace paths. The mutable swarm board is never hashed:
only the stable linked-row projection is gated.

## Scope

This package contains only deterministic text, JSON and Python source under
`docs/task-evidence/zipenhancer-s/`. It contains no model, audio, recording,
corpus, binary library, compiled object or vendored upstream artifact.
