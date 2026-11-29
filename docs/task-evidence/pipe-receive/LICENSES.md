<!-- SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Licensing for `docs/task-evidence/pipe-receive/`

All files in this directory are authored task-local evidence under Apache-2.0
(LICENSE sidecars are provided for the generated JSON/SHA-256 files). No upstream
code, binary, codec runtime, notice file, audio, corpus or model is copied,
vendored, downloaded or redistributed here.

| Item | Status |
| --- | --- |
| Opus 1.4 dylib `cf8bc423…` | Required by source-reported provenance; bytes absent; not included, loaded or substituted |
| OpenCV third-party notice `4fc3c113…` | Required by source-reported provenance; bytes absent; not included |
| PyAV-bundled local dylib `dca12b81…` | Observed outside the SDK checkout; hash recorded only; not copied or used |
| Peak-limiter task-local fixture | Already merged developer-only evidence in `docs/task-evidence/peak-limiter-reference/`; pinned by digest; no binding approved here |
| Elastic PCM packets proposal | Already merged proposal fixture; pinned by digest; no codec path admitted |

No redistribution, publication, product-use or patent determination is made by
this package. Rights must be reviewed when the exact runtime and notice are staged.
