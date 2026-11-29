<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licenses

This task-evidence package is licensed under Apache-2.0, consistent with the
audio-sdk repository `REUSE.toml` coverage for `docs/**`.

## Included

- Package-authored files in this directory: Apache-2.0 (see SPDX headers/sidecars).

## External observations (not vendored)

This package records provenance/absence observations only; no FFmpeg binary,
source, configure log, weights, runtime, dataset, or audio are vendored,
downloaded, redistributed, or executed.

- FFmpeg `afftdn` filter documentation and FFmpeg project licensing model are
  referenced as provenance context only.
- Historical imageio-ffmpeg 7.1 macOS arm64 binary metadata previously quoted in
  task evidence is recorded as absent/unverified here: size 49,368,728 bytes,
  SHA-256 `6d175a4743ca50256e89a8cdd731100f9cee33bd79aeea46894d209410dc6617`.
  The digest is historical metadata only; it was not computed from bytes present
  in this worktree/package.

## Rights/provenance gap

An exact authorized FFmpeg 7.1 build with version, SHA-256, and full
configure/GPL provenance is **absent**. No FFmpeg binary is staged, no GPL
review is completed, and no runtime parity/quality claim is made.
