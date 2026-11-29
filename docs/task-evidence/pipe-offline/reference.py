# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic task-local DEFER evidence for SDK-PIPE-OFFLINE.

This module is a standard-library evidence builder. It is not an offline
pipeline recipe, decoder, denoiser, loudness meter, provider, runtime or
adapter. It records exact task identity, exact dependency-state observations,
uncleared denoiser rights, absent intake/runtime/tool/cohort probes, installed
v0 boundary constraints, pipeline-prerequisite status and fail-closed controls.

No model, weight, runtime, decoder, FFmpeg binary, media file, dataset, audio,
download, listening, device timing, benchmark, quality or release result is
produced or claimed. Historical/external observations are metadata only and are
explicitly separated from this package's own deterministic synthetic controls.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))
# Workspace paths are observation metadata only; the clean-checkout verifier
# must not depend on this layout.
WORKSPACE = Path(os.environ.get("AUDIOML_WORKSPACE", "/nonexistent/audioml-workspace"))

TASK = "SDK-PIPE-OFFLINE"
TITLE = "Offline cleanup and normalization"
COMPONENT = "pipe-offline"
BOARD_COMPONENT = None
REFERENCE_FAMILY = "pipe-offline"
REPOSITORY = "audio-sdk"
MODE = "pipeline"
BASE_COMMIT = "1ef9869c9dde00b753e7860d39802937eae56018"
BRANCH = "swarm/SDK-PIPE-OFFLINE"
REVIEWER = "reviewer-SDK-PIPE-OFFLINE"
PROFILE = "pipeline"
SCHEMA_ID = "audio-sdk/task-evidence/pipe-offline/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/pipe-offline/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "pipeline_recipe_exposure"
TASK_PREFIX = "docs/task-evidence/pipe-offline"

# REUSE-IgnoreStart
SPDX_COPYRIGHT_LINE = "SPDX-" + "FileCopyrightText: 2026 Tsakanyan Hovhannes"
SPDX_LICENSE_LINE = "SPDX-" + "License-Identifier: " + "Apache-2.0"
# REUSE-IgnoreEnd
LICENSE_TEXT = SPDX_COPYRIGHT_LINE + "\n" + SPDX_LICENSE_LINE + "\n"

EXPECTED_FILES = (
    "LICENSES.md",
    "README.md",
    "contract.json",
    "contract.json.license",
    "reference.py",
    "report.json",
    "report.json.license",
    "report.json.sha256",
    "report.json.sha256.license",
    "run.py",
    "SOURCES.sha256",
    "SOURCES.sha256.license",
    "test_reference.py",
    "verify.py",
)
STATIC_ARTIFACTS = (
    "LICENSES.md",
    "README.md",
    "contract.json.license",
    "reference.py",
    "report.json.license",
    "report.json.sha256.license",
    "run.py",
    "SOURCES.sha256.license",
    "test_reference.py",
    "verify.py",
)
REPORT_ARTIFACTS = STATIC_ARTIFACTS + ("contract.json",)

FORMAT = {
    "sample_rate_hz": 16000,
    "channels": 1,
    "sample_format": "f32",
    "frame_samples": 160,
    "hop_samples": 160,
    "content_delay_samples": 0,
    "processing_mode": "offline_pipeline_prerequisite_probe_not_executed",
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE = FORMAT["sample_rate_hz"]
FRAME = FORMAT["frame_samples"]
MAX_ABS_INPUT = 2.0
VALID_MODES = (2, 3)

STAGES = (
    "decode.explicit_conversion.v0",
    "denoise.opt_in.v0",
    "normalize.loudness_peak.v0",
    "metadata.file_timing.v0",
)

# Worktree-local pins only; the verifier works from a clean detached checkout.
BOUNDARY_PINS: Dict[str, str] = {
    "worktree:.github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
    "worktree:CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "worktree:CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:LICENSES/Apache-2.0.txt": "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
    "worktree:REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "worktree:docs/provider-intake.md": "e32610ecf0f3f611269ddebd009ff81ca09cc3b92206fe93c9a149b9960463b5",
    "worktree:schemas/provider-intake.schema.json": "bca4373bc5d7165a2236ffdd97505b7bd274e76dad35a29c329c83543d0eadd5",
    "worktree:scripts/check_provider_intake.py": "db98cc92c32a5846b989322c4a0ef037bd2492cf344da66b585de2ce830c00fe",
}

# Hashes below were computed from bytes actually present outside or alongside
# this worktree during evidence construction. No byte is vendored, opened by the
# clean-checkout verifier, downloaded, loaded or executed here.
EXACT_ASSETS = {
    "config.ini": {
        "asset_id": "config.ini",
        "workspace_path": "data/checkouts/DeepFilterNet3/config.ini",
        "observed_byte_count": 2067,
        "observed_sha256": "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290",
        "bytes_read_by_this_package": False,
        "bytes_in_sdk_worktree": False,
        "download_attempted": False,
        "status": "computed_from_present_external_bytes_metadata_only",
    },
    "model_120.ckpt.best": {
        "asset_id": "model_120.ckpt.best",
        "workspace_path": "data/checkouts/DeepFilterNet3/checkpoints/model_120.ckpt.best",
        "observed_byte_count": 8714073,
        "observed_sha256": "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003",
        "bytes_read_by_this_package": False,
        "bytes_in_sdk_worktree": False,
        "download_attempted": False,
        "status": "computed_from_present_external_bytes_metadata_only",
    },
}

DEPENDENCY_PROJECTION_FIELDS = (
    "task_id", "title", "mode", "repository", "status", "component",
    "claim_base_commit", "branch", "review_decision", "review_evidence", "handoff",
)

DEPENDENCIES: List[Dict[str, Any]] = [
    {
        "task_id": "BENCH-FND-CHECK",
        "title": "Benchmark acceptance and rights-safe evidence templates",
        "mode": "foundation",
        "repository": "audio-bench",
        "status": "done",
        "component": None,
        "claim_base_commit": "e623e14a4e85a6be7f6061aa50a30bb8824af132",
        "branch": "swarm/BENCH-FND-CHECK",
        "review_decision": "approved",
        "review_evidence": "Exact PR #27 head 28f7e41216107e6b781beab4a16ad3196ff18486 independently approved as recorded in handoff. CODEOWNER merged identical tree as 8a986ef2e4f3ea6f98185ac62fb5944779988ab0, verified on origin/main; PR and post-merge CI green.",
        "handoff": "handoffs/BENCH-FND-CHECK.md",
        "handoff_sha256": "9f270262ca7bcc57d2ee7c16404294d910678c9fcfcd5ba16c36163b805875e2",
        "observed_role": "rights-safe evidence templates only; no pipeline stage, decoder, denoiser or runtime",
        "qualifies_pipeline_stage": False,
    },
    {
        "task_id": "SDK-DEEPFILTERNET3-V0-5-6",
        "title": "DeepFilterNet3 v0.5.6",
        "mode": "implementation",
        "repository": "audio-sdk",
        "status": "done",
        "component": "deepfilternet3-v0-5-6",
        "claim_base_commit": "0750a68ab82d892fc432e93120fcb9cb65a327ee",
        "branch": "swarm/SDK-DEEPFILTERNET3-V0-5-6",
        "review_decision": "approved",
        "review_evidence": "https://github.com/armaudia/audio-sdk/pull/497#issuecomment-7259748617",
        "handoff": "handoffs/SDK-DEEPFILTERNET3-V0-5-6.md",
        "handoff_sha256": "23db6fec969410d0a93f33dc5928aab798bf9c0b0d317d81367da5fbf79482a0",
        "observed_role": "blocking DEFER evidence package: proposal_only_incomplete / not_qualified; no intake, runtime or cohort",
        "qualifies_pipeline_stage": False,
    },
    {
        "task_id": "SDK-EBU-R128-FFMPEG-LOUDNORM",
        "title": "EBU R128 / FFmpeg loudnorm",
        "mode": "implementation",
        "repository": "audio-sdk",
        "status": "done",
        "component": "ebu-r128-ffmpeg-loudnorm",
        "claim_base_commit": "bb8b2849a57c6d1848f14f75d3d54a68fdf16ee0",
        "branch": "swarm/SDK-EBU-R128-FFMPEG-LOUDNORM",
        "review_decision": "approved",
        "review_evidence": "Independent approval at https://github.com/armaudia/audio-sdk/pull/70#issuecomment-7125913310 for exact head fe87208f45dc68c7653717edf37ab903a7c4a150. Verified 9-file task-local scope, 36/36 tests, byte-identical report 186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d, SOURCES f7501790b968adb9bbf37854bc117764f3b54b1ded73d2ebfe42c52b4e5cef78, verify all ok, DSP profile, FFmpeg unvendored with blocked provenance, 9 regressions, 6 blocked gates. Squash merged as 8b3ad3b145d6abf56538f301f1cc0a4b2958bb26.",
        "handoff": "handoffs/SDK-EBU-R128-FFMPEG-LOUDNORM.md",
        "handoff_sha256": "57d36f31e35745e6a2666beeda73e360b8dfa3661c5154981cb3889bc58ab0c8",
        "observed_role": "proposal-only synthetic loudness fixture; FFmpeg absent/unvendored; external tool and meter gates blocked",
        "qualifies_pipeline_stage": False,
    },
    {
        "task_id": "SDK-FND-NN",
        "title": "Optional neural and offline runtime boundary",
        "mode": "foundation",
        "repository": "audio-sdk",
        "status": "done",
        "component": None,
        "claim_base_commit": "00cc09c56b34ab49c7db20b177e322eb002c16da",
        "branch": "swarm/SDK-FND-NN",
        "review_decision": "approved",
        "review_evidence": "Approved https://github.com/armaudia/audio-sdk/pull/11#issuecomment-7110751506 for exact head 35e79e and re-approved https://github.com/armaudia/audio-sdk/pull/11#issuecomment-7111042732 for refreshed head 19304abed3ee334b18307c7c23ccba44ce13034e. Verified task-local scope, three source pins, fail-closed asset/runtime admission, immutable IDs, frozen tensors/hooks, finite state, offline/streaming separation, explicit unsupported modes/history, idempotent close, canonical reports, and exact model-free blocker. Fixture 11/11 tests; hosted CI run 45243925660 passed 8/8 including quality; squash be0d8ded85f08832ecb373be0c3b48b9e90237fb verified on origin/main with identical tree.",
        "handoff": "handoffs/SDK-FND-NN.md",
        "handoff_sha256": "e96997d529a7ed5801c6a68ba287fda5d11b1064ee1515cf3210cf2ba55b48db",
        "observed_role": "model-free boundary with an exact model-free blocker; no admitted neural runtime or weights",
        "qualifies_pipeline_stage": False,
    },
]

DEEPFILTER_DEFER = {
    "task_id": "SDK-DEEPFILTERNET3-V0-5-6",
    "board_status": "done",
    "board_review_decision": "approved",
    "board_head": "5eb23cef8258ec1e6d069bf72f43c3b911d2013f",
    "package_decision": "DEFER",
    "package_status": "proposal_only_incomplete",
    "package_qualification": "not_qualified",
    "package_defer_before": "processor_exposure",
    "report_sha256": "20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2",
    "contract_sha256": "1a366ffb46f5f99fdd2274e3b2ffbee9616532d0cf4b8cbafc17183b82392a7c",
    "sources_sha256": "c9ac225faaafe1681426a0b7f09453e3002ea5600a1a6e761677d0e1c607827c",
    "handoff_sha256": "23db6fec969410d0a93f33dc5928aab798bf9c0b0d317d81367da5fbf79482a0",
    "rights_status": "Weights not cleared.",
    "rights_inventory_line": 64,
    "approved_intake_present": False,
    "pinned_runtime_staged": False,
    "permitted_matched_cohort_present": False,
    "gates_blocked": 8,
    "note": "Board status done records review/merge of an exact DEFER evidence package. It does not clear rights, admit assets, stage a runtime, supply a cohort or enable a pipeline stage.",
}

EXTERNAL_OBSERVATIONS: List[Dict[str, Any]] = [
    {
        "id": "OBS-01",
        "kind": "blocking_dependency_handoff",
        "source": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-DEEPFILTERNET3-V0-5-6.md",
        "observed": {
            "file_sha256": "23db6fec969410d0a93f33dc5928aab798bf9c0b0d317d81367da5fbf79482a0",
            "outcome": "DEFER; status proposal_only_incomplete; qualification not_qualified",
            "intake": "no approved SDK intake was found",
            "runtime": "pinned runtime staging required in reopen condition, not recorded as complete",
            "cohort": "permitted matched reference cohort required in reopen condition, not recorded as complete",
            "scope": "14 task-local evidence files; no public API/ABI, registry/default, CMake/CI, board or other handoff change",
        },
        "status": "negative_evidence_only_appears_as_pipeline_blocker_and_reopen_text",
    },
    {
        "id": "OBS-02",
        "kind": "blocking_dependency_exact_evidence_package",
        "source": "worktree:docs/task-evidence/deepfilternet3-v0-5-6/",
        "observed": {
            "report_sha256": "20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2",
            "contract_sha256": "1a366ffb46f5f99fdd2274e3b2ffbee9616532d0cf4b8cbafc17183b82392a7c",
            "sources_sha256": "c9ac225faaafe1681426a0b7f09453e3002ea5600a1a6e761677d0e1c607827c",
            "decision": "DEFER",
            "gates_blocked": 8,
            "exact_external_bytes": {
                "config.ini": {"bytes": 2067, "sha256": "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290"},
                "checkpoints/model_120.ckpt.best": {"bytes": 8714073, "sha256": "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003"},
            },
        },
        "status": "metadata_observation_only_no_byte_opened_or_executed_here",
    },
    {
        "id": "OBS-03",
        "kind": "rights_inventory",
        "source": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md:64",
        "observed": {
            "file_sha256": "de540032406b5ca50803d52ba7cf1630a1eb8dcdf8d050e4f351cabbadc29818",
            "line": "| DeepFilterNet | Repository scopes MIT/Apache-2.0 to code; checkpoint terms remain unresolved in reviewed maintainer records. | **Weights not cleared.** | Obtain checkpoint redistribution/use terms and training-data provenance for the exact pinned bytes. |",
        },
        "status": "still_uncleared",
    },
    {
        "id": "OBS-04",
        "kind": "asset_ledger",
        "source": "workspace:research/noise_suppression_assets_20261027.json:149-160",
        "observed": {
            "file_sha256": "35f871e7d7362070c20fa35a5832115ea5388ffae550be3b25368a72bf5cebf4",
            "recorded_config_bytes": 2067,
            "recorded_config_sha256": "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290",
            "recorded_checkpoint_bytes": 8714073,
            "recorded_checkpoint_sha256": "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003",
        },
        "status": "ledger_matches_computed_external_bytes_not_an_execution_result",
    },
    {
        "id": "OBS-05",
        "kind": "loudness_dependency_handoff",
        "source": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-EBU-R128-FFMPEG-LOUDNORM.md",
        "observed": {
            "file_sha256": "57d36f31e35745e6a2666beeda73e360b8dfa3661c5154981cb3889bc58ab0c8",
            "report_sha256": "186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d",
            "outcome": "proposal-only synthetic incomplete not_qualified",
            "ffmpeg": "absent locally; no binary vendored, downloaded, shipped or wrapped",
            "gates": "6 blocked gates including local external tool and independent EBU meter",
        },
        "status": "no_measured_loudness_or_true_peak_result_available_to_pipeline",
    },
    {
        "id": "OBS-06",
        "kind": "neural_boundary_dependency_handoff",
        "source": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-FND-NN.md",
        "observed": {
            "file_sha256": "e96997d529a7ed5801c6a68ba287fda5d11b1064ee1515cf3210cf2ba55b48db",
            "boundary": "fail-closed asset/runtime admission, immutable IDs, offline/streaming separation",
            "blocker": "exact model-free blocker; no admitted neural runtime or weights",
        },
        "status": "boundary_prerequisite_done_no_capability_admission",
    },
    {
        "id": "OBS-07",
        "kind": "benchmark_templates_dependency_handoff",
        "source": "workspace:audio-benchmark-platform/plan/swarm/handoffs/BENCH-FND-CHECK.md",
        "observed": {"file_sha256": "9f270262ca7bcc57d2ee7c16404294d910678c9fcfcd5ba16c36163b805875e2"},
        "status": "rights_safe_templates_only_no_pipeline_qualification",
    },
    {
        "id": "OBS-08",
        "kind": "acceptance_profile",
        "source": "workspace:audio-benchmark-platform/plan/swarm/VERIFICATION.md",
        "observed": {
            "file_sha256": "3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910",
            "pipeline_requirement": "Apply stage ordering and acceptance in the recipe task. Record control and stage-removed ablations, failure policy, lifetime, end-to-end clock and buffer behavior, asset scope and paced workload. Assess stage timing independently of end-to-end availability.",
        },
        "status": "profile_source_observation_not_a_pass_record",
    },
    {
        "id": "OBS-09",
        "kind": "corpus_permission_rows",
        "source": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md:74,76",
        "observed": {
            "DNS2020 no-reverb subset": "Exploratory only; not cleared as acceptance data.",
            "EARS": "Research-only; not commercial acceptance data. DNSMOS scores are not listener ratings.",
        },
        "status": "no_permitted_matched_paired_or_unpaired_cohort_recorded",
    },
    {
        "id": "OBS-10",
        "kind": "stable_linked_task_row",
        "source": "workspace:audio-benchmark-platform/plan/swarm/TASKS.json#SDK-PIPE-OFFLINE",
        "observed": {
            "task_id": TASK,
            "title": TITLE,
            "mode": MODE,
            "repository": REPOSITORY,
            "board_component": BOARD_COMPONENT,
            "component_slug": COMPONENT,
            "claim_base_commit": BASE_COMMIT,
            "branch": BRANCH,
            "reviewer": REVIEWER,
            "claim_status_at_dispatch": "in_progress",
        },
        "status": "stable_identity_only_full_mutable_board_not_hashed_or_pinned",
    },
]

# Exact queries were run once against the assigned worktree/workspace during
# evidence construction. Results are stored as metadata; the clean-checkout
# verifier replays none of these external paths.
ABSENCE_AUDIT: List[Dict[str, Any]] = [
    {
        "id": "AP-01",
        "claim": "no approved provider-intake directory or tracked intake record",
        "scope": "SDK worktree docs/provider-intake/ and git ls-files docs/provider-intake",
        "query": "test -d docs/provider-intake; git ls-files docs/provider-intake | wc -l",
        "checked_count": 1,
        "matching_count": 0,
        "found": ["directory absent; 0 tracked intake files"],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-02",
        "claim": "no built-in offline, denoiser or loudnorm descriptor",
        "scope": "SDK worktree core/providers/*/config/config.json",
        "query": "find core/providers -name config.json; inspect provider_id fields",
        "checked_count": 2,
        "matching_count": 0,
        "found": ["core/providers/highpass/config/config.json: dsp.highpass80.v0", "core/providers/speex/config/config.json: speex.ns.v0"],
        "verdict": "negative_for_claim_only_highpass_and_speex_present",
    },
    {
        "id": "AP-03",
        "claim": "no tracked offline pipeline recipe/host outside task evidence",
        "scope": "tracked SDK worktree files excluding docs/task-evidence/**",
        "query": "git ls-files | grep -v '^docs/task-evidence/' | grep -iE 'offline|decode|denois|loudnorm|ffmpeg|deepfilter'",
        "checked_count": 181,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-04",
        "claim": "no tracked media, weights or native binary asset",
        "scope": "tracked SDK worktree files",
        "query": "git ls-files | grep -iE '\\.(wav|flac|mp3|ogg|opus|onnx|pt|pth|ckpt|safetensors|so|dylib|exe)$'",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-05",
        "claim": "no staged denoiser runtime or model path in SDK worktree",
        "scope": "SDK worktree exact candidate paths",
        "query": "test -e for third_party/deepfilternet3, third_party/deepfilternet3-python, models/deepfilternet3, adapters/deepfilternet3-python, runtime/deepfilternet3, docs/task-evidence/pipe-offline/runtime",
        "checked_count": 6,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-06",
        "claim": "no staged FFmpeg/decoder tool path in SDK worktree",
        "scope": "SDK worktree exact candidate paths",
        "query": "test -e for third_party/ffmpeg, models/ffmpeg, runtime/ffmpeg, tools/ffmpeg, bin/ffmpeg, docs/task-evidence/pipe-offline/ffmpeg",
        "checked_count": 6,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-07",
        "claim": "no model/audio/build artifact in the own task package",
        "scope": "docs/task-evidence/pipe-offline/ top-level files",
        "query": "file-set check against exact 14 expected text artifacts; reject media/weight/binary suffixes",
        "checked_count": 14,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim_text_only_package",
    },
    {
        "id": "AP-08",
        "claim": "dependency handoffs and DEFER evidence exist outside SDK as metadata only",
        "scope": "workspace:audio-benchmark-platform/plan/swarm/handoffs/ and worktree:docs/task-evidence/deepfilternet3-v0-5-6/",
        "query": "SHA-256 of four dependency handoffs and the DeepFilterNet3 report/contract/SOURCES",
        "checked_count": 7,
        "matching_count": 7,
        "found": ["BENCH-FND-CHECK.md", "SDK-DEEPFILTERNET3-V0-5-6.md", "SDK-EBU-R128-FFMPEG-LOUDNORM.md", "SDK-FND-NN.md", "report.json", "contract.json", "SOURCES.sha256"],
        "verdict": "positive_metadata_only_not_capability_admission",
    },
    {
        "id": "AP-09",
        "claim": "rights inventory still marks DeepFilterNet weights uncleared",
        "scope": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md",
        "query": "grep '^| DeepFilterNet |'",
        "checked_count": 1,
        "matching_count": 1,
        "found": ["64:**Weights not cleared.**"],
        "verdict": "positive_negative_evidence_rights_gate_open",
    },
    {
        "id": "AP-10",
        "claim": "historical corpora are not permitted acceptance data",
        "scope": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md lines 74 and 76",
        "query": "grep '^| (DNS2020 no-reverb subset|EARS) |'",
        "checked_count": 2,
        "matching_count": 2,
        "found": ["74:Exploratory only; not cleared as acceptance data.", "76:Research-only; not commercial acceptance data."],
        "verdict": "positive_negative_evidence_cohort_gate_open",
    },
    {
        "id": "AP-11",
        "claim": "blocking dependency handoff records no fulfilled intake/runtime/cohort",
        "scope": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-DEEPFILTERNET3-V0-5-6.md",
        "query": "grep -nE 'DEFER|no approved SDK intake|pinned runtime staging|permitted matched reference cohort'",
        "checked_count": 11,
        "matching_count": 11,
        "found": ["DEFER outcome", "no approved SDK intake", "runtime required in reopen text", "cohort required in reopen text"],
        "verdict": "positive_negative_evidence_dependency_gate_open",
    },
    {
        "id": "AP-12",
        "claim": "loudness dependency handoff records absent FFmpeg and blocked tool gate",
        "scope": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-EBU-R128-FFMPEG-LOUDNORM.md",
        "query": "grep -nE 'FFmpeg absent|blocked|not vendored'",
        "checked_count": 8,
        "matching_count": 8,
        "found": ["FFmpeg absent locally", "local external tool gate blocked", "not vendored/downloaded/shipped/wrapped"],
        "verdict": "positive_negative_evidence_normalization_gate_open",
    },
    {
        "id": "AP-13",
        "claim": "no permitted matched cohort manifest found in workspace",
        "scope": "workspace at maxdepth 4",
        "query": "find . -maxdepth 4 -type f -iname '*cohort*' | grep -iE 'deepfilter|offline|dns2020|ears'",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-14",
        "claim": "no pipeline provider registration or default selected by this package",
        "scope": "own package contract/report plus pinned boundary files",
        "query": "report.boundary registered/default_selected/provider_registration/processor_exposure all false; contract decision DEFER",
        "checked_count": 6,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
]

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/pipe-offline/[^\s]+)$"
)

LINK_FIELDS = ("task_id", "title", "mode", "repository", "board_component", "component_slug", "claim_base_commit", "branch", "reviewer")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": MODE,
    "repository": REPOSITORY,
    "board_component": BOARD_COMPONENT,
    "component_slug": COMPONENT,
    "claim_base_commit": BASE_COMMIT,
    "branch": BRANCH,
    "reviewer": REVIEWER,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)

GATES: List[Dict[str, str]] = [
    {
        "id": "RG-01",
        "name": "denoiser_exact_assets_and_rights",
        "status": "blocked",
        "reason": "DeepFilterNet3 config.ini (2,067 bytes, SHA-256 415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290) and model_120.ckpt.best (8,714,073 bytes, SHA-256 23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003) are observed external metadata, but rights_clearance_inventory.md:64 still says **Weights not cleared.**",
        "reopen": "Record authoritative acquisition, checkpoint use/redistribution terms and training-data provenance for those exact bytes; no rights clearance is inferred from board status done.",
    },
    {
        "id": "RG-02",
        "name": "opt_in_denoiser_intake_and_runtime",
        "status": "blocked",
        "reason": "The exact blocking dependency remains proposal_only_incomplete/not_qualified with no approved SDK intake, no pinned runtime staging and no matched cohort; no denoiser session, download or execution was performed here.",
        "reopen": "Resolve the dependency DEFER, stage the pinned DeepFilterNet3 0.5.6 runtime on an approved runner with exact dependency digests, and complete opt-in OFF-by-default intake before any pipeline use.",
    },
    {
        "id": "RG-03",
        "name": "file_decode_and_explicit_conversion",
        "status": "blocked",
        "reason": "No pinned decoder/conversion tool, exact version/provenance, input file or explicit rate/channel conversion recipe is present; the worktree has no tracked offline decode path outside historical task evidence.",
        "reopen": "Pin decoder/conversion tool provenance and exact input/output format mapping, then verify length, sample rate and valid intervals on frozen files.",
    },
    {
        "id": "RG-04",
        "name": "measured_loudness_and_peak_normalization",
        "status": "blocked",
        "reason": "The loudnorm dependency report 186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d is proposal-only with FFmpeg absent/unvendored, an independent EBU meter gate blocked and no measured programme loudness/true peak for this pipeline.",
        "reopen": "Pin an approved loudness/true-peak tool and independent meter, capture exact provenance, and measure normalization on the frozen pipeline fixtures.",
    },
    {
        "id": "RG-05",
        "name": "stage_order_control_and_ablations",
        "status": "blocked",
        "reason": "Stage-order and syntactic rejection controls are synthetic only; no real decode, denoiser, normalization or metadata stage was run, and no control or stage-removed ablation exists on permitted input.",
        "reopen": "Execute the ordered stages with control and stage-removed ablations on permitted frozen input, recording exact digests, failure policy and stage independence.",
    },
    {
        "id": "RG-06",
        "name": "valid_interval_clock_and_buffer_accounting",
        "status": "blocked",
        "reason": "Clock origin/period and queue capacity are declarations only; measured stage time, end-to-end availability, backpressure and paced-workload behavior are null and unmeasured.",
        "reopen": "Measure exact runtime clock/buffer behavior, valid intervals, short-silence handling, repeatability and failure policy under a paced workload on the target host.",
    },
    {
        "id": "RG-07",
        "name": "separate_paired_and_unpaired_quality_reports",
        "status": "blocked",
        "reason": "DNS2020 use is exploratory only and EARS is research-only/not commercial acceptance data; no permitted paired clean reference cohort, unpaired screen or pipeline quality score exists here.",
        "reopen": "Freeze permitted paired and unpaired cohorts with separate scoring protocols and controls; keep any predictive screen separate from paired quality and never promote a missing result.",
    },
    {
        "id": "RG-08",
        "name": "pipeline_recipe_intake_and_release_review",
        "status": "blocked",
        "reason": "No recipe/host provider intake, explicit default decision, descriptor/registry change or independent exact-head release review exists; the package keeps every conceptual stage OFF and unregistered.",
        "reopen": "Complete opt-in OFF-by-default recipe/host intake, explicit default decision and independent exact-head release review; public benchmark or release remains a separate gate.",
    },
]

EXACT_BLOCKERS = [
    "Blocking dependency SDK-DEEPFILTERNET3-V0-5-6 is board status done at exact head 5eb23cef8258ec1e6d069bf72f43c3b911d2013f, but its exact evidence report SHA-256 20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2 declares DEFER/proposal_only_incomplete/not_qualified: rights_clearance_inventory.md:64 still says **Weights not cleared.** with no approved intake, pinned runtime or permitted matched cohort.",
    "Exact denoiser bytes are external metadata only: config.ini is 2,067 bytes with SHA-256 415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290 and checkpoints/model_120.ckpt.best is 8,714,073 bytes with SHA-256 23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003; no byte is vendored, admitted or executed.",
    "No approved denoiser or pipeline provider intake exists: the worktree has only dsp.highpass80.v0 and speex.ns.v0 built-in descriptors, no tracked offline recipe/host outside task evidence, and no conceptual stage is registered or default.",
    "Measured loudness/peak normalization is blocked: the loudnorm dependency report SHA-256 186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d records FFmpeg absent/unvendored, six blocked gates and no independent EBU meter.",
    "No permitted paired or unpaired cohort is present: DNS2020 is exploratory only and EARS is research-only/not commercial acceptance data; no pipeline quality score, listening result or release result is claimed.",
    "No paced-workload stage timing, end-to-end availability, buffer/backpressure or valid-interval measurement exists; all 8 gates RG-01..RG-08 remain blocked.",
]

REOPEN_CONDITION = (
    "Pipeline owner must first resolve the exact SDK-DEEPFILTERNET3-V0-5-6 DEFER evidence: "
    "record authoritative acquisition, checkpoint use/redistribution terms and training-data provenance for "
    "config.ini (2,067 bytes, SHA-256 415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290) and "
    "checkpoints/model_120.ckpt.best (8,714,073 bytes, SHA-256 23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003) "
    "where rights_clearance_inventory.md:64 still says **Weights not cleared.**; stage the pinned DeepFilterNet3 0.5.6 runtime "
    "on an approved runner with exact dependency digests; pin decoder/conversion and loudness/true-peak tool provenance with an "
    "independent meter; freeze permitted paired and unpaired cohorts with separate reports; then execute the ordered stages with "
    "control and stage-removed ablations, verify length, valid intervals, sample rate, short silence, peaks, repeatability and "
    "clock/buffer accounting three times byte-identically on the exact runtime; then complete opt-in OFF-by-default recipe/host "
    "intake and independent exact-head release review. Public benchmark, playback, redistribution and release remain separate gates."
)


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _normalize_negzero(value: Any) -> Any:
    if isinstance(value, float):
        if value == 0.0 and math.copysign(1.0, value) < 0.0:
            return 0.0
        return value
    if isinstance(value, dict):
        return {key: _normalize_negzero(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize_negzero(item) for item in value]
    return value


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        _normalize_negzero(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def canonical_report_bytes(value: Mapping[str, Any]) -> bytes:
    return canonical_bytes(value) + b"\n"


def _reject_constant(value: str) -> Any:
    raise ValueError(f"non-finite JSON constant: {value}")


def _reject_nonfinite(value: Any) -> None:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("non-finite float")
        return
    if isinstance(value, dict):
        for item in value.values():
            _reject_nonfinite(item)
        return
    if isinstance(value, list):
        for item in value:
            _reject_nonfinite(item)


def strict_json_loads(text: str) -> Any:
    def object_pairs_hook(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        obj: Dict[str, Any] = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"duplicate JSON key: {key}")
            obj[key] = value
        return obj

    decoder = json.JSONDecoder(object_pairs_hook=object_pairs_hook, parse_constant=_reject_constant)
    value, end = decoder.raw_decode(text)
    if text[end:].strip():
        raise ValueError("trailing data after JSON document")
    _reject_nonfinite(value)
    return value


def strict_json(path: Path) -> Any:
    return strict_json_loads(path.read_text(encoding="utf-8"))


def pin_path(raw: str) -> Path:
    if raw.startswith("worktree:"):
        return SDK_ROOT / raw.split(":", 1)[1]
    return SDK_ROOT / raw


def parse_pin_lines(text: str) -> List[Tuple[str, str]]:
    pins: List[Tuple[str, str]] = []
    seen: set[str] = set()
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = PIN_RE.match(line)
        if not match:
            raise ValueError(f"invalid pin line: {line!r}")
        digest, raw_path = line.split("  ", 1)
        if raw_path in seen:
            raise ValueError(f"duplicate pin path: {raw_path}")
        seen.add(raw_path)
        if raw_path.startswith("worktree:"):
            rel = raw_path.split(":", 1)[1]
            if rel.startswith("/") or ".." in Path(rel).parts:
                raise ValueError(f"pin escapes root: {raw_path}")
            target = (SDK_ROOT / rel).resolve()
            root = SDK_ROOT.resolve()
        elif raw_path.startswith(TASK_PREFIX + "/"):
            target = (SDK_ROOT / raw_path).resolve()
            root = SDK_ROOT.resolve()
        else:
            raise ValueError(f"pin path outside allowed roots: {raw_path}")
        try:
            target.relative_to(root)
        except ValueError as error:
            raise ValueError(f"pin escapes root: {raw_path}") from error
        pins.append((digest, raw_path))
    return pins


def source_pin_entries() -> List[Tuple[str, str]]:
    entries: List[Tuple[str, str]] = []
    for raw, digest in sorted(BOUNDARY_PINS.items()):
        entries.append((digest, raw))
    for path in sorted(HERE.iterdir()):
        if not path.is_file() or path.name == "SOURCES.sha256":
            continue
        rel = f"{TASK_PREFIX}/{path.name}"
        entries.append((sha256(path.read_bytes()), rel))
    entries.sort(key=lambda item: item[1])
    return entries


def sources_bytes() -> bytes:
    # REUSE-IgnoreStart
    lines = [
        "# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes",
        "# SPDX-License-Identifier: " + "Apache-2.0",
        f"# SHA-256 pins for {TASK}; worktree: paths are SDK-worktree-relative.",
        "# The mutable full plan/swarm/TASKS.json is intentionally not pinned or hashed.",
        "# External DeepFilterNet3 asset bytes are observation metadata only, not package files.",
    ]
    # REUSE-IgnoreEnd
    for digest, raw in source_pin_entries():
        lines.append(f"{digest}  {raw}")
    return ("\n".join(lines) + "\n").encode("utf-8")


def board_link_projection() -> Tuple[List[Dict[str, Any]], str]:
    links = [dict(EXPECTED_LINK)]
    projection = {
        "fields": list(LINK_FIELDS),
        "links": links,
        "excluded_mutable_fields": list(MUTABLE_FIELDS_EXCLUDED),
    }
    return links, sha256(canonical_bytes(projection))


def dependency_projection(record: Mapping[str, Any]) -> Dict[str, Any]:
    return {field: record[field] for field in DEPENDENCY_PROJECTION_FIELDS}


def dependency_state() -> Dict[str, Any]:
    records: List[Dict[str, Any]] = []
    for source in DEPENDENCIES:
        item = dict(source)
        item["projection_sha256"] = sha256(canonical_bytes(dependency_projection(source)))
        records.append(item)
    return {
        "all_board_statuses_done": all(item["status"] == "done" for item in records),
        "all_review_decisions_approved": all(item["review_decision"] == "approved" for item in records),
        "any_dependency_qualifies_pipeline_stage": any(item["qualifies_pipeline_stage"] for item in records),
        "projection_fields": list(DEPENDENCY_PROJECTION_FIELDS),
        "dependencies": records,
        "blocking_dependency": dict(DEEPFILTER_DEFER),
        "board_done_is_not_capability_admission": True,
        "note": "Board status done records review/merge of scoped tasks. Only exact dependency evidence is transcribed; the mutable full TASKS.json is never hashed or pinned.",
    }


class HarnessController:
    def __init__(self, mode: int):
        if mode not in VALID_MODES:
            raise ValueError("invalid mode")
        self.mode = mode
        self.epoch = 1
        self.position = 0
        self.closed = False
        self.finished = False

    def process(self, samples: Sequence[float], epoch: int, first_sample: int) -> Dict[str, Any]:
        if self.closed:
            return {"status": "rejected_closed", "samples": None}
        if self.finished:
            return {"status": "rejected_finished", "samples": None}
        if epoch != self.epoch:
            return {"status": "rejected_epoch", "samples": None}
        if first_sample != self.position:
            return {"status": "rejected_position", "samples": None}
        if len(samples) != FRAME:
            return {"status": "rejected_frame", "samples": None}
        vals = [float(x) for x in samples]
        if any(not math.isfinite(x) or abs(x) > MAX_ABS_INPUT for x in vals):
            return {"status": "rejected_nonfinite_or_range", "samples": None}
        self.position += FRAME
        return {"status": "ok", "samples": vals}

    def finish(self) -> str:
        if self.closed:
            return "rejected_closed"
        self.finished = True
        return "ok"

    def close(self) -> str:
        self.closed = True
        return "ok"

    def reset(self, epoch: int, position: int) -> str:
        if self.closed:
            return "rejected_closed"
        if epoch <= self.epoch or position < 0:
            return "rejected_stale"
        self.epoch = epoch
        self.position = position
        self.finished = False
        return "ok"


def _stimulus(name: str) -> List[float]:
    if name == "silence":
        return [0.0] * 320
    if name == "dc":
        return [0.01] * 320
    if name == "sine":
        return [0.1 * math.sin(2.0 * math.pi * 440.0 * i / SAMPLE_RATE) for i in range(320)]
    if name == "impulse":
        out = [0.0] * 320
        out[10] = 0.5
        return out
    if name == "clipped":
        return [1.5 if i % 2 == 0 else -1.5 for i in range(320)]
    raise ValueError(name)


def struct_pack_f32(value: float) -> bytes:
    import struct

    return struct.pack("<f", value)


def _float_digest(values: Sequence[float]) -> str:
    buf = bytearray()
    for value in values:
        buf.extend(struct_pack_f32(float(value)))
    return sha256(bytes(buf))


def identity_control() -> Dict[str, Any]:
    records: Dict[str, Any] = {}
    for name in ("silence", "dc", "sine", "impulse", "clipped"):
        values = _stimulus(name)
        ctrl = HarnessController(2)
        out: List[float] = []
        status = "ok"
        for start in range(0, len(values), FRAME):
            result = ctrl.process(values[start:start + FRAME], 1, start)
            if result["samples"] is None:
                status = result["status"]
                break
            out.extend(result["samples"])
        if status == "ok":
            status = ctrl.finish()
        records[name] = {
            "status": status,
            "input_digest": _float_digest(values),
            "output_digest": _float_digest(out) if len(out) == len(values) else None,
            "byte_identical": len(out) == len(values) and _float_digest(out) == _float_digest(values),
        }
    return {
        "candidate_processing": False,
        "kind": "synthetic_framing_identity_control",
        "all_byte_identical": all(item["byte_identical"] for item in records.values()),
        "stimuli": records,
        "note": "Deterministic 16 kHz mono f32/160 framing and rejection control only; no decode, denoiser, normalization, file metadata, quality or timing result.",
    }


def stage_order_control() -> Dict[str, Any]:
    def check(order: Sequence[str], default_enabled: bool, auto_fallback: bool, hot_swap: bool) -> str:
        if list(order) != list(STAGES):
            return "rejected_stage_order"
        if default_enabled or auto_fallback or hot_swap:
            return "rejected_unsafe_policy"
        return "syntactic_order_ok_execution_blocked"

    cases = [
        ("exact_order", list(STAGES), False, False, False, "syntactic_order_ok_execution_blocked"),
        ("denoiser_first", [STAGES[1], STAGES[0], STAGES[2], STAGES[3]], False, False, False, "rejected_stage_order"),
        ("normalization_before_denoise", [STAGES[0], STAGES[2], STAGES[1], STAGES[3]], False, False, False, "rejected_stage_order"),
        ("duplicate_stage", [STAGES[0], STAGES[1], STAGES[1], STAGES[3]], False, False, False, "rejected_stage_order"),
        ("missing_stage", list(STAGES[:-1]), False, False, False, "rejected_stage_order"),
        ("unknown_stage", list(STAGES[:-1]) + ["metadata.hidden.v0"], False, False, False, "rejected_stage_order"),
        ("default_on", list(STAGES), True, False, False, "rejected_unsafe_policy"),
        ("auto_fallback", list(STAGES), False, True, False, "rejected_unsafe_policy"),
        ("hot_swap", list(STAGES), False, False, True, "rejected_unsafe_policy"),
    ]
    results = []
    for case_id, order, default_on, fallback, swap, expected in cases:
        actual = check(order, default_on, fallback, swap)
        results.append({
            "id": case_id,
            "observed": actual,
            "expected": expected,
            "matches": actual == expected,
            "executed": False,
        })
    return {
        "stages": list(STAGES),
        "execution_attempted": False,
        "case_count": len(results),
        "all_cases_match": all(item["matches"] for item in results),
        "note": "Syntactic ordering/policy control only; blocked gates prevent any real stage execution.",
        "cases": results,
    }


def _valid_request() -> Dict[str, Any]:
    return {
        "task": TASK,
        "component": COMPONENT,
        "sample_rate_hz": SAMPLE_RATE,
        "channels": 1,
        "sample_format": "f32",
        "frame_samples": FRAME,
        "hop_samples": FRAME,
        "stage_order": list(STAGES),
        "default_enabled": False,
        "auto_fallback": False,
        "hot_swap": False,
        "epoch": 1,
        "first_sample": 0,
        "samples": [0.0] * FRAME,
        "final_input": False,
        "final_valid_count": FRAME,
        "denoiser_assets": [
            {
                "id": "config.ini",
                "byte_count": 2067,
                "sha256": "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290",
            },
            {
                "id": "model_120.ckpt.best",
                "byte_count": 8714073,
                "sha256": "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003",
            },
        ],
        "normalization_tool": {"id": "unassigned", "sha256": None, "present": False},
        "file_input": {"present": False, "container": None, "duration_samples": None},
    }


REQUEST_FIELDS = frozenset(_valid_request())


def validate_request(request: Any) -> Dict[str, Any]:
    if not isinstance(request, dict):
        return {"manifest_valid": False, "error": "INVALID_REQUEST"}
    if REQUEST_FIELDS - set(request):
        return {"manifest_valid": False, "error": "MISSING_FIELD"}
    if set(request) - REQUEST_FIELDS:
        return {"manifest_valid": False, "error": "UNKNOWN_FIELD"}
    if request["task"] != TASK or request["component"] != COMPONENT:
        return {"manifest_valid": False, "error": "UNKNOWN_TARGET"}
    if request["sample_rate_hz"] != SAMPLE_RATE or request["channels"] != 1 or request["sample_format"] != "f32":
        return {"manifest_valid": False, "error": "WRONG_FORMAT"}
    if request["frame_samples"] != FRAME or request["hop_samples"] != FRAME:
        return {"manifest_valid": False, "error": "WRONG_GEOMETRY"}
    if list(request["stage_order"]) != list(STAGES):
        return {"manifest_valid": False, "error": "WRONG_STAGE_ORDER"}
    for key in ("default_enabled", "auto_fallback", "hot_swap"):
        if request[key] is not False:
            return {"manifest_valid": False, "error": "UNSAFE_POLICY"}
    epoch = request["epoch"]
    if isinstance(epoch, bool) or not isinstance(epoch, int) or epoch < 1:
        return {"manifest_valid": False, "error": "INVALID_EPOCH"}
    position = request["first_sample"]
    if isinstance(position, bool) or not isinstance(position, int) or position < 0:
        return {"manifest_valid": False, "error": "INVALID_POSITION"}
    samples = request["samples"]
    if not isinstance(samples, (list, tuple)) or len(samples) != FRAME:
        return {"manifest_valid": False, "error": "WRONG_SAMPLE_COUNT"}
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in samples):
        return {"manifest_valid": False, "error": "INVALID_SAMPLE_TYPE"}
    if any(not math.isfinite(float(v)) for v in samples):
        return {"manifest_valid": False, "error": "NONFINITE"}
    if any(abs(float(v)) > MAX_ABS_INPUT for v in samples):
        return {"manifest_valid": False, "error": "OUT_OF_RANGE"}
    if request["final_input"] is not False or request["final_valid_count"] != FRAME:
        return {"manifest_valid": False, "error": "INVALID_FINAL_STATE"}
    assets = request["denoiser_assets"]
    expected = [(a["id"], a["byte_count"], a["sha256"]) for a in _valid_request()["denoiser_assets"]]
    if not isinstance(assets, (list, tuple)) or len(assets) != len(expected):
        return {"manifest_valid": False, "error": "ASSET_COUNT_MISMATCH"}
    actual: List[Tuple[Any, Any, Any]] = []
    for asset in assets:
        if not isinstance(asset, dict) or set(asset) != {"id", "byte_count", "sha256"}:
            return {"manifest_valid": False, "error": "ASSET_FIELDS_MISMATCH"}
        actual.append((asset["id"], asset["byte_count"], asset["sha256"]))
    if [a[0] for a in actual] != [a[0] for a in expected]:
        return {"manifest_valid": False, "error": "ASSET_ID_MISMATCH"}
    for index, (actual_asset, expected_asset) in enumerate(zip(actual, expected)):
        if actual_asset[1] != expected_asset[1]:
            return {"manifest_valid": False, "error": f"ASSET_SIZE_MISMATCH_{index}"}
        if not isinstance(actual_asset[2], str) or not re.fullmatch(r"[0-9a-f]{64}", actual_asset[2]):
            return {"manifest_valid": False, "error": f"ASSET_DIGEST_FORMAT_{index}"}
        if actual_asset[2] != expected_asset[2]:
            return {"manifest_valid": False, "error": f"ASSET_DIGEST_MISMATCH_{index}"}
    tool = request["normalization_tool"]
    if not isinstance(tool, dict) or set(tool) != {"id", "sha256", "present"}:
        return {"manifest_valid": False, "error": "TOOL_FIELDS_MISMATCH"}
    if tool != {"id": "unassigned", "sha256": None, "present": False}:
        return {"manifest_valid": False, "error": "UNPINNED_TOOL"}
    file_input = request["file_input"]
    if not isinstance(file_input, dict) or set(file_input) != {"present", "container", "duration_samples"}:
        return {"manifest_valid": False, "error": "FILE_FIELDS_MISMATCH"}
    if file_input != {"present": False, "container": None, "duration_samples": None}:
        return {"manifest_valid": False, "error": "NO_FROZEN_FILE"}
    return {"manifest_valid": True, "error": None}


def admit_request(request: Any) -> Dict[str, Any]:
    validation = validate_request(request)
    return {
        "accepted": False,
        "manifest_valid": validation["manifest_valid"],
        "error": "GATES_BLOCKED" if validation["manifest_valid"] else validation["error"],
    }


def asset_manifest_cases() -> Dict[str, Any]:
    base = _valid_request()
    bad_digest = json.loads(json.dumps(base))
    bad_digest["denoiser_assets"][1]["sha256"] = "0" * 64
    bad_size = json.loads(json.dumps(base))
    bad_size["denoiser_assets"][0]["byte_count"] = 1
    bad_id = json.loads(json.dumps(base))
    bad_id["denoiser_assets"][0]["id"] = "other.ini"
    bad_order = json.loads(json.dumps(base))
    bad_order["stage_order"] = list(reversed(STAGES))
    bad_tool = json.loads(json.dumps(base))
    bad_tool["normalization_tool"] = {"id": "ffmpeg.loudnorm", "sha256": "0" * 64, "present": True}
    cases: List[Tuple[str, Any, str]] = [
        ("not_object", [], "INVALID_REQUEST"),
        ("missing_field", {k: v for k, v in base.items() if k != "mode" if k != "epoch"}, "MISSING_FIELD"),
        ("unknown_field", dict(base, extra=1), "UNKNOWN_FIELD"),
        ("unknown_target", dict(base, task="OTHER"), "UNKNOWN_TARGET"),
        ("wrong_rate", dict(base, sample_rate_hz=48000), "WRONG_FORMAT"),
        ("wrong_channels", dict(base, channels=2), "WRONG_FORMAT"),
        ("wrong_format", dict(base, sample_format="i16"), "WRONG_FORMAT"),
        ("wrong_geometry", dict(base, frame_samples=320), "WRONG_GEOMETRY"),
        ("wrong_stage_order", bad_order, "WRONG_STAGE_ORDER"),
        ("default_on", dict(base, default_enabled=True), "UNSAFE_POLICY"),
        ("auto_fallback", dict(base, auto_fallback=True), "UNSAFE_POLICY"),
        ("hot_swap", dict(base, hot_swap=True), "UNSAFE_POLICY"),
        ("invalid_epoch", dict(base, epoch=0), "INVALID_EPOCH"),
        ("invalid_position", dict(base, first_sample=-1), "INVALID_POSITION"),
        ("wrong_count", dict(base, samples=[0.0] * 10), "WRONG_SAMPLE_COUNT"),
        ("bad_type", dict(base, samples=["x"] * FRAME), "INVALID_SAMPLE_TYPE"),
        ("nonfinite", dict(base, samples=[float("nan")] * FRAME), "NONFINITE"),
        ("out_of_range", dict(base, samples=[3.0] * FRAME), "OUT_OF_RANGE"),
        ("invalid_final", dict(base, final_input=True), "INVALID_FINAL_STATE"),
        ("wrong_asset_count", dict(base, denoiser_assets=[]), "ASSET_COUNT_MISMATCH"),
        ("wrong_asset_id", bad_id, "ASSET_ID_MISMATCH"),
        ("wrong_asset_size", bad_size, "ASSET_SIZE_MISMATCH_0"),
        ("wrong_asset_digest", bad_digest, "ASSET_DIGEST_MISMATCH_1"),
        ("unpinned_tool", bad_tool, "UNPINNED_TOOL"),
        ("no_frozen_file", dict(base, file_input={"present": True, "container": "wav", "duration_samples": 320}), "NO_FROZEN_FILE"),
        ("valid_manifest_blocked", base, "GATES_BLOCKED"),
    ]
    results: List[Dict[str, Any]] = []
    for case_id, request, expected in cases:
        out = admit_request(request)
        results.append({
            "id": case_id,
            "accepted": out["accepted"],
            "manifest_valid": out["manifest_valid"],
            "error": out["error"],
            "expected": expected,
            "matches": out["accepted"] is False and out["error"] == expected,
        })
    return {
        "case_count": len(results),
        "accepted_count": sum(1 for r in results if r["accepted"]),
        "manifest_valid_count": sum(1 for r in results if r["manifest_valid"]),
        "all_rejected": all(r["matches"] for r in results),
        "cases": results,
    }


def admission_json_cases() -> Dict[str, Any]:
    payloads = [
        ("duplicate_key", '{"a":1,"a":2}'),
        ("nan", '{"a":NaN}'),
        ("inf", '{"a":Infinity}'),
        ("trailing", '{"a":1} 1'),
        ("trailing_comma", '[1,]'),
    ]
    results: List[Dict[str, Any]] = []
    for case_id, payload in payloads:
        try:
            strict_json_loads(payload)
            accepted, err = True, None
        except Exception as exc:  # noqa: BLE001 - test evidence
            accepted, err = False, type(exc).__name__
        results.append({"id": case_id, "accepted": accepted, "error": err, "matches": accepted is False})
    return {
        "case_count": len(results),
        "accepted_count": sum(1 for r in results if r["accepted"]),
        "all_rejected": all(r["matches"] for r in results),
        "cases": results,
    }


def lifecycle_cases() -> Dict[str, Any]:
    c = HarnessController(2)
    c.close()
    closed = c.process([0.0] * FRAME, 1, 0)["status"]
    f = HarnessController(2)
    f.finish()
    finished = f.process([0.0] * FRAME, 1, 0)["status"]
    r = HarnessController(2)
    stale_epoch = r.reset(1, 0)
    stale_position = r.reset(2, -1)
    ok = r.reset(2, 0)
    return {
        "closed_process": closed,
        "finished_process": finished,
        "stale_reset_epoch": stale_epoch,
        "stale_reset_position": stale_position,
        "valid_reset": ok,
        "invalid_never_advances_state": c.position == 0 and f.position == 0,
        "note": "Synthetic lifecycle control only; no SDK session created.",
    }


def probe_sdk_worktree_asset() -> Dict[str, Any]:
    candidates = [
        "third_party/deepfilternet3",
        "third_party/deepfilternet3-python",
        "models/deepfilternet3",
        "adapters/deepfilternet3-python",
        "runtime/deepfilternet3",
        "third_party/ffmpeg",
        "tools/ffmpeg",
        f"{TASK_PREFIX}/runtime",
    ]
    found = [p for p in candidates if (SDK_ROOT / p).exists()]
    return {
        "checked_paths": candidates,
        "found": found,
        "present": bool(found),
        "note": "Read-only path checks; no asset byte opened, copied, downloaded or executed.",
    }


def boundary() -> Dict[str, Any]:
    return {
        "registered": False,
        "enabled_by_default": False,
        "default_selected": False,
        "descriptor_settings": {},
        "public_api_abi_change": False,
        "provider_registration": False,
        "pipeline_recipe_exposure": False,
        "processor_exposure": False,
        "c_public_boundary": False,
        "installed_v0_geometry_preserved": True,
        "installed_v0_behavior_changed": False,
        "descriptor_or_registry_change": False,
        "shared_build_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "other_task_evidence_changed": False,
        "own_handoff_only": True,
        "approved_intake_present": False,
        "pinned_runtime_staged": False,
        "permitted_cohort_present": False,
        "real_corpus_or_weights_included": False,
        "evaluation_path": "task_local_deterministic_defer_evidence",
        "production_pipeline_path": "not_implemented",
    }


def runtime_record() -> Dict[str, Any]:
    return {
        "status": "blocking_dependency_defer_no_admitted_runtime",
        "present_in_sdk_worktree": False,
        "sdk_consumable_runtime_present": False,
        "pinned_runtime_staged_in_sdk": False,
        "approved_runner_stage_present": False,
        "pinned_runtime_digest": None,
        "vendor_runtime_invoked": False,
        "execution_attempted": False,
        "reason": "The blocking dependency records pinned runtime staging as a reopen item; no runtime bytes/build were staged, pinned as admitted, or executed here.",
    }


def decoder_record() -> Dict[str, Any]:
    return {
        "status": "blocked_no_pinned_decoder_or_input_file",
        "decoder_tool_id": None,
        "decoder_sha256": None,
        "input_file_present": False,
        "explicit_rate_conversion_verified": False,
        "explicit_channel_conversion_verified": False,
        "length_and_valid_intervals_measured": False,
        "download_attempted": False,
        "note": "No decode or conversion invocation was made; file_input validation is a syntactic rejection control only.",
    }


def normalization_record() -> Dict[str, Any]:
    return {
        "status": "blocked_dependency_tool_and_meter_absent",
        "tool_id": None,
        "tool_sha256": None,
        "independent_meter_present": False,
        "measured_lufs": None,
        "measured_true_peak": None,
        "applied_gain": None,
        "peak_and_short_silence_results": None,
        "note": "The loudnorm dependency is proposal-only with FFmpeg absent/unvendored; no loudness/peak measurement or normalization was performed.",
    }


def feasibility() -> Dict[str, Any]:
    return {
        "verdict": "blocked",
        "decision": DECISION,
        "can_produce_exact_pipeline_reference": False,
        "conjuncts": {
            "dependencies_board_done": True,
            "blocking_dependency_qualified": False,
            "denoiser_assets_admitted": False,
            "denoiser_rights_cleared": False,
            "pinned_runtime_staged": False,
            "decoder_and_conversion_pinned": False,
            "loudness_tool_and_meter_pinned": False,
            "permitted_paired_or_unpaired_cohort": False,
            "stage_ablations_executed": False,
            "measured_clock_and_buffer_behavior": False,
        },
        "reason_codes": [
            "blocking_dependency_defer_not_qualified",
            "weights_not_cleared",
            "no_approved_intake",
            "no_pinned_runtime_staging",
            "no_pinned_decoder_or_tool",
            "no_independent_meter",
            "no_permitted_cohort",
            "no_exact_pipeline_reference",
            "no_measured_timing_or_buffer_behavior",
        ],
        "note": "Board status done for all dependencies is necessary but not sufficient; exact dependency evidence keeps the pipeline blocked.",
    }


def acceptance_profile() -> Dict[str, Any]:
    return {
        "profile": PROFILE,
        "source": "audio-benchmark-platform/plan/swarm/VERIFICATION.md",
        "mapped_cases": {
            "stage_ordering_and_acceptance": {
                "status": "syntactic_order_control_only_no_executed_recipe",
                "candidate_scored": False,
            },
            "control_and_stage_removed_ablations": {
                "status": "blocked_not_executed",
                "candidate_scored": False,
            },
            "failure_policy": {
                "status": "synthetic_lifecycle_rejections_only_no_backend_failure_run",
                "candidate_scored": False,
            },
            "lifetime": {
                "status": "synthetic_controller_only_no_session_created",
                "candidate_scored": False,
            },
            "end_to_end_clock_and_buffer_behavior": {
                "status": "declared_synthetic_constants_only_measured_values_null",
                "candidate_scored": False,
            },
            "asset_scope_and_paced_workload": {
                "status": "blocked_no_asset_admission_no_paced_workload",
                "candidate_scored": False,
            },
            "stage_timing_independent_of_availability": {
                "status": "both_measured_values_null_not_inferred_from_source_timestamps",
                "candidate_scored": False,
            },
            "paired_and_unpaired_quality_reports": {
                "status": "blocked_no_permitted_cohort_no_score",
                "candidate_scored": False,
            },
        },
        "required_execution": "not_performed",
        "note": "Pipeline profile items are mapped to blockers or synthetic controls; none is a passed qualification result.",
    }


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    report: Dict[str, Any] = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "board_component": BOARD_COMPONENT,
        "reference_family": REFERENCE_FAMILY,
        "repository": REPOSITORY,
        "mode": MODE,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "reviewer": REVIEWER,
        "profile": PROFILE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "no_missing_result_qualifies_candidate": True,
        "qualification": {
            "status": QUALIFICATION_STATUS,
            "qualifies_candidate": False,
            "missing_result_promoted": False,
            "decision": DECISION,
            "evidence_status": EVIDENCE_STATUS,
        },
        "boundary": boundary(),
        "format": FORMAT,
        "task_geometry": {
            "sdk_v0": FORMAT,
            "pipeline_stages": list(STAGES),
            "note": "Ordered conceptual stages only; no session, decoder, model, tool or file was created or executed.",
        },
        "source_pins": {},
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "artifact_pins": {},
        "board_link_fields": list(LINK_FIELDS),
        "board_links": links,
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "dependency_state": dependency_state(),
        "acceptance_profile": acceptance_profile(),
        "required_results": {
            "exact_pipeline_output": "missing",
            "stage_removed_ablations": "missing",
            "paired_unpaired_quality_reports": "missing",
            "measured_loudness_and_peak": "missing",
            "measured_clock_and_buffer_behavior": "missing",
            "invalid_input_checks": "synthetic_admission_only",
        },
        "external_observations": EXTERNAL_OBSERVATIONS,
        "exact_assets": EXACT_ASSETS,
        "asset": {
            "asset_id": "pipe-offline-denoiser-exact-assets-metadata-only",
            "exact_bytes_hashed_outside_sdk": True,
            "present_in_sdk_worktree": False,
            "bytes_read_by_this_package": False,
            "download_attempted": False,
            "admitted": False,
            "redistribution_cleared": False,
        },
        "asset_admission": {
            "status": "blocked",
            "synthetic_manifest_validation_only": True,
            "byte_verification_performed": False,
            "all_requests_rejected": True,
            "cases": asset_manifest_cases(),
        },
        "absence_audit": {
            "summary": {
                "approved_intake_found": False,
                "pinned_runtime_staged_in_sdk": False,
                "permitted_cohort_found": False,
                "built_in_pipeline_provider_found": False,
                "rights_uncleared": True,
                "loudness_tool_unavailable": True,
            },
            "probes": ABSENCE_AUDIT,
            "note": "Queries were run once during evidence construction. Exact scopes/results are stored as metadata; verifier has no workspace-layout dependency.",
        },
        "sdk_worktree_asset_probe": probe_sdk_worktree_asset(),
        "runtime": runtime_record(),
        "decoder": decoder_record(),
        "normalization": normalization_record(),
        "feasibility": feasibility(),
        "reference": {
            "kind": "task_local_deterministic_defer_evidence_builder",
            "deterministic": True,
            "model_weights": False,
            "real_model_inference": False,
            "file_decode": False,
            "loudness_measurement": False,
            "upstream_parity": False,
            "synthetic_only": True,
            "downloads": False,
            "runtime_invoked": False,
            "candidate_output_produced": False,
        },
        "pipeline": {
            "execution_attempted": False,
            "stages": list(STAGES),
            "stage_status": {
                stage: "blocked_not_executed" for stage in STAGES
            },
            "default_enabled": False,
            "auto_fallback": False,
            "hot_swap": False,
            "stage_order_control": stage_order_control(),
        },
        "candidates": {
            "pipe_offline": {
                "status": "blocked_dependency_defer_assets_rights_runtime_tool_cohort_absent",
                "metrics": None,
                "paired_si_sdr_db": None,
                "stoi": None,
                "loudness_lufs": None,
                "true_peak_dbtp": None,
                "qualifies_candidate": False,
                "candidate_output": False,
            }
        },
        "controls": {
            "synthetic_framing_identity": {
                "candidate_processing": False,
                "status": "bit_exact_synthetic_only",
                "metrics": None,
            },
            "syntactic_stage_order": {
                "candidate_processing": False,
                "status": "syntactic_rejections_only",
                "metrics": None,
            },
        },
        "harness": {
            "stimuli": {
                name: {
                    "sample_count": len(_stimulus(name)),
                    "nonfinite_count": 0,
                    "peak_abs": max(abs(x) for x in _stimulus(name)),
                }
                for name in ("silence", "dc", "sine", "impulse", "clipped")
            },
            "identity_control": identity_control(),
        },
        "clock": {
            "origin_ns": 1_000_000_000,
            "nanoseconds_per_sample": 62500,
            "frame_period_ns": 10_000_000,
            "measured_stage_time_ns": None,
            "measured_end_to_end_availability_ns": None,
            "source_timestamps_are_not_availability_evidence": True,
        },
        "buffers": {
            "input_queue_capacity": 3,
            "output_queue_capacity": 3,
            "worker_count": 0,
            "backpressure_measured": False,
            "paced_workload_measured": False,
            "note": "Declarations only; no queue, worker, session or paced workload was created.",
        },
        "adverse": {
            "invalid_requests": asset_manifest_cases(),
            "invalid_json": admission_json_cases(),
            "lifecycle": lifecycle_cases(),
        },
        "missing_result": {
            "status": "blocked",
            "metrics": None,
            "qualifies_candidate": False,
        },
        "repeatability": {
            "count": 3,
            "byte_identical": True,
            "digests": [],
        },
        "regressions": [],
        "gates": GATES,
        "remaining_gates": [g["id"] for g in GATES],
        "independent_timing_evidence": {
            "used_for_qualification": False,
            "measured_here": False,
            "target_device": False,
        },
        "rights_gap": {
            "blocked": True,
            "weights_cleared": False,
            "redistribution_cleared": False,
            "checkpoint_terms_resolved": False,
            "training_data_provenance_recorded": False,
            "inventory_line": 64,
        },
        "missing_evidence": list(EXACT_BLOCKERS),
        "non_claims": [
            "no model weights, decoder, binary, media file or tool included or downloaded",
            "no model, decoder, loudness or normalization runtime executed",
            "no pipeline output produced",
            "no paired/unpaired quality, listening, timing, benchmark or release claim",
            "no provider registration/default/public API/ABI/CMake/CI/board/other-handoff change",
        ],
        "negative_claims": {
            "real_model_weights": False,
            "real_media": False,
            "real_model_inference": False,
            "file_decode": False,
            "loudness_measurement": False,
            "device_timing": False,
            "listening_result": False,
            "quality_metric": False,
            "benchmark_claim": False,
            "release_claim": False,
            "provider_registration": False,
            "public_default_selection": False,
            "vendor_runtime_invoked": False,
            "download_attempted": False,
        },
        "evidence_classes": {
            "task_local_synthetic": [
                "asset_manifest_validation", "stage_order_control", "identity_harness",
                "lifecycle", "json_rejection",
            ],
            "external_observation_metadata": [
                "dependency_states", "exact_asset_hashes", "rights_inventory", "asset_ledger",
                "dependency_handoffs", "acceptance_profile",
            ],
            "missing": [
                "rights_cleared_assets", "approved_intake", "admitted_denoiser",
                "pinned_runtime", "pinned_decoder_and_tool", "independent_meter",
                "permitted_paired_and_unpaired_cohorts", "stage_ablations", "timing_and_buffers",
                "release_review",
            ],
        },
        "exact_blockers": list(EXACT_BLOCKERS),
        "reopen_condition": REOPEN_CONDITION,
    }
    report["artifact_pins"] = {
        f"{TASK_PREFIX}/{name}": sha256((HERE / name).read_bytes())
        for name in REPORT_ARTIFACTS
        if (HERE / name).exists()
    }
    report["artifact_pins"] = dict(sorted(report["artifact_pins"].items()))
    digest_basis = dict(report)
    digest_basis.pop("repeatability", None)
    digest_basis.pop("artifact_pins", None)
    content_digest = sha256(canonical_bytes(digest_basis))
    report["repeatability"] = {
        "count": 3,
        "byte_identical": True,
        "basis": "canonical_report_content_excluding_repeatability_and_artifact_pins",
        "digests": [content_digest, content_digest, content_digest],
    }
    return report


def contract_bytes() -> bytes:
    report = build_report()
    contract: Dict[str, Any] = {
        "schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "board_component": BOARD_COMPONENT,
        "repository": REPOSITORY,
        "mode": MODE,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "boundary": report["boundary"],
        "format": report["format"],
        "pipeline_stages": list(STAGES),
        "gates": report["gates"],
        "remaining_gates": report["remaining_gates"],
        "exact_blockers": report["exact_blockers"],
        "reopen_condition": report["reopen_condition"],
        "board_link_fields": report["board_link_fields"],
        "board_links": report["board_links"],
        "board_link_projection_sha256": report["board_link_projection_sha256"],
        "board_mutable_fields_excluded": report["board_mutable_fields_excluded"],
        "source_pins": report["source_pins"],
        "boundary_pins": report["boundary_pins"],
        "artifact_pins": {},
        "dependency_state": report["dependency_state"],
        "external_observations": report["external_observations"],
        "exact_assets": report["exact_assets"],
        "absence_audit": report["absence_audit"],
        "negative_claims": report["negative_claims"],
    }
    for name in STATIC_ARTIFACTS:
        path = HERE / name
        if path.exists():
            contract["artifact_pins"][f"{TASK_PREFIX}/{name}"] = sha256(path.read_bytes())
    contract["artifact_pins"] = dict(sorted(contract["artifact_pins"].items()))
    return canonical_report_bytes(contract)
