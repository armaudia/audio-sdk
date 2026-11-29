<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licensing boundary — SDK-ZENCASTR-LAUGHTER-DETECTION

This package contains task-local evidence code and machine-readable records
only. No Zencastr model weight, ONNX graph, runtime binary, audio, annotation
or label file is vendored.

| Item | License / status | Notes |
| --- | --- | --- |
| This evidence package (`docs/task-evidence/zencastr-laughter-detection/**`) | Apache-2.0 | SPDX headers/sidecars present; covered by repository `REUSE.toml` `docs/**` rule. |
| Zencastr laughter-detection "MIT base encoder" claim | Source-reported only | Recorded from `cpp-library/pipeline-validation/playback-speed-candidates.md` line 883. No exact encoder identity, revision, weight bytes or per-weight terms bundle is staged; not a rights basis. |
| Zencastr laughter head / ONNX graph | Not present | No bytes, digest or revision exists; no error-tolerant copy imported. |
| Candidate runtime / lockfile | Not present | No runtime, environment or dependency bytes vendored; no download performed. |
| Speech/laughter cohort and annotations | Not present | No audio or label data acquired; research acquisition remains outside the SDK artifact. |
| Laughter-advisory control policy | N/A (concept only) | No code, model or runtime imported, built or executed. |

No third-party license text is vendored because no third-party bytes are
included. The source note's MIT phrase is documentation about a candidate,
not a grant, and is not promoted to exact-asset or rights evidence here.
