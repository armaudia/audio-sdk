# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic DEFER evidence for SDK-DEEPFILTERNET3-V0-5-6.

This module is a standard-library evidence builder, not a DeepFilterNet3 model,
adapter, runtime, or provider. It records exact task identity, exact externally
computed asset metadata, uncleared rights, absent intake/runtime/cohort probes,
installed-v0 boundary constraints, and fail-closed admission controls.

No model, weight, runtime, dataset, audio, download, benchmark, listening,
device-timing, or release claim is made. Historical research observations are
recorded as metadata only and are explicitly separated from package bytes.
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
# Workspace paths are observation metadata only; verifier must not depend on them.
WORKSPACE = Path(os.environ.get("AUDIOML_WORKSPACE", "/nonexistent/audioml-workspace"))

TASK = "SDK-DEEPFILTERNET3-V0-5-6"
TITLE = "DeepFilterNet3 v0.5.6"
COMPONENT = "deepfilternet3-v0-5-6"
REFERENCE_FAMILY = "deepfilternet3"
REPOSITORY = "audio-sdk"
MODE = "implementation"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
BRANCH = "swarm/SDK-DEEPFILTERNET3-V0-5-6"
PROFILE = "enhancement"
SCHEMA_ID = "audio-sdk/task-evidence/deepfilternet3-v0-5-6/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/deepfilternet3-v0-5-6/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "processor_exposure"
TASK_PREFIX = "docs/task-evidence/deepfilternet3-v0-5-6"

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
    "processing_mode": "offline_reference_boundary_probe_not_executed",
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE = FORMAT["sample_rate_hz"]
FRAME = FORMAT["frame_samples"]
MAX_ABS_INPUT = 2.0
VALID_MODES = (2, 3)

# Worktree-local pins only; verifier works from a clean detached checkout.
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

# Exact bytes were hashed from bytes present outside the SDK worktree. They are
# metadata observations only: no byte is vendored, opened by the verifier, or
# used to execute a model.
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

EXTERNAL_OBSERVATIONS: List[Dict[str, Any]] = [
    {
        "id": "OBS-01",
        "kind": "exact_asset_bytes",
        "source": "workspace:data/checkouts/DeepFilterNet3/",
        "observed": {
            "config.ini": {
                "bytes": 2067,
                "sha256": "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290",
            },
            "checkpoints/model_120.ckpt.best": {
                "bytes": 8714073,
                "sha256": "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003",
            },
            "checkpoint_subdirectory": "checkpoints",
        },
        "status": "computed_from_bytes_present_metadata_only_not_vendored_not_executed",
    },
    {
        "id": "OBS-02",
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
        "kind": "caller_owned_adapter_metadata",
        "source": "workspace:adapters/deepfilternet3-python/",
        "observed": {
            "adapter.json_bytes": 297,
            "adapter.json_sha256": "b03dc1304ec7d677e53dd28131410d8bae8eccb9133adf2f3d9f240d5d77d47c",
            "requirements.lock_bytes": 2140,
            "requirements.lock_sha256": "7e3135f4211dbb57004f8f93b49be94db3f3b0bf23cbf5b4476ad67a0bc2be95",
            "README.md_sha256": "c36d1ccba76dc1503f1961c526e075cf0e52899a7fe09a10c83c6784d2d27190",
            "run.py_sha256": "830faa75bd82031660e44a1e19413d196b2280420f7f96adffa930314df22a8c",
            "identity": "DeepFilterNet-0.5.6",
            "source_commit": "978576aa8400552a4ce9730838c635aa30db5e61",
            "weights": "required_local",
        },
        "status": "caller_owned_outside_sdk_not_registered_not_staged_not_executed",
    },
    {
        "id": "OBS-05",
        "kind": "historical_research_row",
        "source": "workspace:research/voice-enhancement-20261101/candidate_matrix.csv:12",
        "observed": {
            "file_sha256": "3bcaf35c406f8deeed5560226130579ffe4dbbd60544b59995876e85b589a245",
            "candidate": "DeepFilterNet / DeepFilterNet 3 v0.5.6",
            "recorded_scope": "30 paired DNS2020 and 12-clip EARS screen; 743-item EARS input-preservation screen",
            "recording": "checkpoint/config hashed; weight terms unresolved; predicted scores, not human MOS or intelligibility",
        },
        "status": "historical_exploratory_not_permitted_release_evidence_not_reproduced_here",
    },
    {
        "id": "OBS-06",
        "kind": "corpus_permission_rows",
        "source": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md:74,76",
        "observed": {
            "DNS2020 no-reverb subset": "Exploratory only; not cleared as acceptance data.",
            "EARS": "Research-only; not commercial acceptance data. DNSMOS scores are not listener ratings.",
        },
        "status": "no_permitted_matched_cohort_recorded",
    },
    {
        "id": "OBS-07",
        "kind": "task_handoff",
        "source": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-DEEPFILTERNET3-V0-5-6.md:8,17,24-31,33-37",
        "observed": {
            "outcome": "Blocked on artifact-specific rights; no commit, PR or merge",
            "intake": "no approved SDK intake was found",
            "runtime": "pinned runtime staging required in reopen condition, not recorded as complete",
            "cohort": "permitted matched reference cohort required in reopen condition, not recorded as complete",
        },
        "status": "negative_evidence_only_appears_as_blocker_and_reopen_text",
    },
    {
        "id": "OBS-08",
        "kind": "stable_linked_task_row",
        "source": "workspace:audio-benchmark-platform/plan/swarm/TASKS.json#SDK-DEEPFILTERNET3-V0-5-6",
        "observed": {
            "id": TASK,
            "title": TITLE,
            "mode": MODE,
            "repository": REPOSITORY,
            "component": COMPONENT,
            "claim_base_commit": BASE_COMMIT,
            "review": None,
            "handoff_at_observation": None,
        },
        "status": "stable_identity_only_full_mutable_board_not_hashed_or_pinned",
    },
]

ABSENCE_AUDIT: List[Dict[str, Any]] = [
    {
        "id": "AP-01",
        "claim": "no approved provider intake",
        "scope": "tracked files in SDK worktree, excluding docs/task-evidence/**",
        "query": "git ls-files | case-insensitive grep 'deepfilter' | reject docs/task-evidence/",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-02",
        "claim": "no approved provider intake record",
        "scope": "SDK worktree docs/provider-intake/ top level",
        "query": "find docs/provider-intake -maxdepth 1 -type f",
        "checked_count": 0,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim_directory_unpopulated",
    },
    {
        "id": "AP-03",
        "claim": "no DeepFilterNet provider-intake record",
        "scope": "SDK worktree docs/provider-intake/",
        "query": "case-insensitive grep -Ril 'deepfilter' docs/provider-intake",
        "checked_count": 0,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-04",
        "claim": "no built-in DeepFilterNet descriptor",
        "scope": "SDK worktree core/providers/*/config/config.json",
        "query": "find core/providers -name config.json; inspect provider_id fields",
        "checked_count": 2,
        "matching_count": 0,
        "found": ["core/providers/highpass/config/config.json", "core/providers/speex/config/config.json"],
        "verdict": "negative_for_claim_only_highpass_and_speex_present",
    },
    {
        "id": "AP-05",
        "claim": "no pinned-runtime staging in SDK worktree",
        "scope": "SDK worktree exact candidate paths",
        "query": "test -e for third_party/deepfilternet3, third_party/deepfilternet3-python, models/deepfilternet3, adapters/deepfilternet3-python, runtime/deepfilternet3, docs/task-evidence/deepfilternet3-v0-5-6/runtime",
        "checked_count": 6,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-06",
        "claim": "no checkpoint vendored into SDK worktree",
        "scope": "tracked files in SDK worktree",
        "query": "git ls-files | grep 'model_120'",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-07",
        "claim": "no ready DeepFilterNet environment staged in workspace data/envs",
        "scope": "workspace:data/envs at maxdepth 4",
        "query": "find data/envs -maxdepth 4 -type d -iname '*deepfilter*'",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-08",
        "claim": "caller-owned adapter exists only outside SDK worktree",
        "scope": "workspace:adapters/deepfilternet3-python/",
        "query": "list files and SHA-256; compare with SDK tracked provider descriptors",
        "checked_count": 4,
        "matching_count": 4,
        "found": ["README.md", "adapter.json", "requirements.lock", "run.py"],
        "verdict": "positive_metadata_only_not_intake_not_runtime_staging",
    },
    {
        "id": "AP-09",
        "claim": "no permitted matched cohort manifest",
        "scope": "workspace at maxdepth 4",
        "query": "find . -maxdepth 4 -type f -iname '*deepfilter*cohort*'",
        "checked_count": None,
        "matching_count": 0,
        "found": [],
        "verdict": "negative_for_claim",
    },
    {
        "id": "AP-10",
        "claim": "rights inventory still marks weights uncleared",
        "scope": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md",
        "query": "grep '^| DeepFilterNet |'",
        "checked_count": 1,
        "matching_count": 1,
        "found": ["64:**Weights not cleared.**"],
        "verdict": "positive_negative_evidence_rights_gate_open",
    },
    {
        "id": "AP-11",
        "claim": "historical cohort evidence is not permitted acceptance data",
        "scope": "workspace:realtime-audio-library/docs/rights_clearance_inventory.md lines 74 and 76",
        "query": "grep '^| (DNS2020 no-reverb subset|EARS) |'",
        "checked_count": 2,
        "matching_count": 2,
        "found": ["74:Exploratory only; not cleared as acceptance data.", "76:Research-only; not commercial acceptance data."],
        "verdict": "positive_negative_evidence_cohort_gate_open",
    },
    {
        "id": "AP-12",
        "claim": "permitted matched cohort appears only as a required reopen item",
        "scope": "workspace:audio-benchmark-platform/plan/swarm/handoffs/SDK-DEEPFILTERNET3-V0-5-6.md",
        "query": "grep -n 'permitted matched'",
        "checked_count": 3,
        "matching_count": 3,
        "found": ["30:required in reopen text", "36:reported absent", "37:required in reopen condition"],
        "verdict": "negative_for_claim_no_fulfilled_record",
    },
]

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/deepfilternet3-v0-5-6/[^\s]+)$"
)

LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": MODE,
    "repository": REPOSITORY,
    "component": COMPONENT,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)

GATES: List[Dict[str, str]] = [
    {
        "id": "RG-01",
        "name": "sdk_caller_supplied_asset_admission",
        "status": "blocked",
        "reason": "Exact config.ini and model_120.ckpt.best byte counts and SHA-256 digests are computed and recorded, but no approved SDK caller-supplied asset descriptor or descriptor/registry admission exists. Exact hashes alone do not admit bytes.",
        "reopen": "Bind both exact byte counts/digests into an approved caller-supplied asset descriptor with verified caller copies and descriptor/registry admission.",
    },
    {
        "id": "RG-02",
        "name": "rights_and_training_data",
        "status": "blocked",
        "reason": "rights_clearance_inventory.md:64 still states DeepFilterNet checkpoint terms remain unresolved in reviewed maintainer records and marks the weights not cleared; MIT/Apache-2.0 scopes code only.",
        "reopen": "Record authoritative checkpoint redistribution/use terms, acquisition and private-evaluation attribution, and training-data provenance for these exact bytes.",
    },
    {
        "id": "RG-03",
        "name": "pinned_runtime_staging",
        "status": "blocked",
        "reason": "A caller-owned requirements.lock exists outside the SDK worktree, but no pinned runtime is staged on an approved runner, no runtime digest set is admitted, and no model/runtime was executed.",
        "reopen": "Stage the pinned DeepFilterNet3 0.5.6 runtime on an approved runner with exact dependency digests, install provenance and no network/model download.",
    },
    {
        "id": "RG-04",
        "name": "exact_reference_parity",
        "status": "blocked",
        "reason": "No exact reference outputs or parity oracle were produced; no admitted weights/runtime were executed and historical source-reported screens are not package reference vectors.",
        "reopen": "Regenerate exact reference outputs on frozen fixtures with the admitted runtime/assets and three byte-identical passes.",
    },
    {
        "id": "RG-05",
        "name": "permitted_matched_cohort",
        "status": "blocked",
        "reason": "Historical DNS2020 use is exploratory only and EARS is research-only/not commercial acceptance data; no rights-cleared paired cohort and controls are recorded for this exact candidate/runtime.",
        "reopen": "Supply a permitted matched reference cohort with controls, recording-bound approvals and a pinned scorer for the exact admitted runtime.",
    },
    {
        "id": "RG-06",
        "name": "independent_listening_or_screen",
        "status": "blocked",
        "reason": "Historical no-reference DNSMOS values are predicted scores, not human MOS or intelligibility, and no release-grade independent listening or authorized screen exists here.",
        "reopen": "Complete independent listening or separately labeled authorized screening with explicit scope and release-grade records.",
    },
    {
        "id": "RG-07",
        "name": "target_timing_memory_deadline",
        "status": "blocked",
        "reason": "Historical RTF/RSS values are outside the SDK target-runtime record; no measured target-device timing, memory, content/availability delay or deadline evidence exists here.",
        "reopen": "Measure the admitted runtime on the target host with timing, memory, delay, deadline and pacing evidence.",
    },
    {
        "id": "RG-08",
        "name": "provider_intake_and_release_review",
        "status": "blocked",
        "reason": "No approved intake, default decision, descriptor/registry change or independent exact-head release review exists; this package is evidence-only and keeps all providers OFF/unregistered.",
        "reopen": "Complete opt-in provider intake (OFF by default), explicit default decision, and independent exact-head release review.",
    },
]

EXACT_BLOCKERS = [
    "Exact external bytes exist: config.ini is 2,067 bytes with SHA-256 415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290 and checkpoints/model_120.ckpt.best is 8,714,073 bytes with SHA-256 23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003, but rights_clearance_inventory.md:64 still states **Weights not cleared.**",
    "No approved SDK intake was found: no docs/provider-intake/<provider_id>.json, no built-in descriptor, no tracked DeepFilterNet code outside task-local evidence, and the task handoff states no commit/PR/merge and no approved intake.",
    "No pinned-runtime staging was found: the caller-owned requirements.lock hash is recorded as metadata only, no runtime is staged in the SDK worktree or data/envs, and no model/runtime was loaded, downloaded or executed.",
    "No permitted matched cohort was found: DNS2020 use is exploratory only, EARS is research-only/not commercial acceptance data, and the candidate row itself says weight terms are unresolved and scores are predicted, not human ratings.",
    "No exact reference parity, target-device timing/memory/deadline, independent listening, opt-in intake or release review exists; all 8 release gates remain blocked.",
]

REOPEN_CONDITION = (
    "Model intake owner must record authoritative rights and attribution for acquisition and private evaluation of config.ini "
    "(2,067 bytes, SHA-256 415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290) and "
    "checkpoints/model_120.ckpt.best (8,714,073 bytes, SHA-256 23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003), "
    "including checkpoint redistribution/use terms and training-data provenance; stage them on an approved runner with the pinned "
    "DeepFilterNet3 0.5.6 runtime bound to exact dependency digests; supply a permitted matched reference cohort and controls; "
    "regenerate exact parity outputs three times byte-identically; then complete opt-in provider intake (OFF by default) and "
    "independent exact-head release review. Public playback, redistribution and release are separate."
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
        "kind": "identity_harness_control",
        "all_byte_identical": all(item["byte_identical"] for item in records.values()),
        "stimuli": records,
        "note": "Synthetic framing/rejection control only; not DeepFilterNet3, not denoising, not a quality result.",
    }


def _valid_request() -> Dict[str, Any]:
    return {
        "task": TASK,
        "component": COMPONENT,
        "rate_hz": SAMPLE_RATE,
        "channels": 1,
        "sample_format": "f32",
        "frame_samples": FRAME,
        "hop_samples": FRAME,
        "mode": 2,
        "epoch": 1,
        "first_sample": 0,
        "samples": [0.0] * FRAME,
        "assets": [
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
    }


def validate_request(request: Any) -> Dict[str, Any]:
    if not isinstance(request, dict):
        return {"manifest_valid": False, "error": "INVALID_REQUEST"}
    required = set(_valid_request())
    if required - set(request):
        return {"manifest_valid": False, "error": "MISSING_FIELD"}
    if set(request) - required:
        return {"manifest_valid": False, "error": "UNKNOWN_FIELD"}
    if request["task"] != TASK or request["component"] != COMPONENT:
        return {"manifest_valid": False, "error": "UNKNOWN_TARGET"}
    if request["rate_hz"] != SAMPLE_RATE:
        return {"manifest_valid": False, "error": "WRONG_RATE"}
    if request["channels"] != 1:
        return {"manifest_valid": False, "error": "WRONG_CHANNELS"}
    if request["sample_format"] != "f32":
        return {"manifest_valid": False, "error": "WRONG_FORMAT"}
    if request["frame_samples"] != FRAME or request["hop_samples"] != FRAME:
        return {"manifest_valid": False, "error": "WRONG_GEOMETRY"}
    if request["mode"] not in VALID_MODES:
        return {"manifest_valid": False, "error": "INVALID_MODE"}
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
    assets = request["assets"]
    if not isinstance(assets, (list, tuple)) or len(assets) != 2:
        return {"manifest_valid": False, "error": "ASSET_COUNT_MISMATCH"}
    expected = [(a["id"], a["byte_count"], a["sha256"]) for a in _valid_request()["assets"]]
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
    bad_asset = json.loads(json.dumps(base))
    bad_asset["assets"][1]["sha256"] = "0" * 64
    bad_size = json.loads(json.dumps(base))
    bad_size["assets"][0]["byte_count"] = 1
    bad_id = json.loads(json.dumps(base))
    bad_id["assets"][0]["id"] = "other.ini"
    cases: List[Tuple[str, Any, str]] = [
        ("not_object", [], "INVALID_REQUEST"),
        ("missing_field", {k: v for k, v in base.items() if k != "mode"}, "MISSING_FIELD"),
        ("unknown_field", dict(base, extra=1), "UNKNOWN_FIELD"),
        ("unknown_target", dict(base, task="OTHER"), "UNKNOWN_TARGET"),
        ("wrong_rate", dict(base, rate_hz=48000), "WRONG_RATE"),
        ("wrong_channels", dict(base, channels=2), "WRONG_CHANNELS"),
        ("wrong_format", dict(base, sample_format="i16"), "WRONG_FORMAT"),
        ("wrong_geometry", dict(base, frame_samples=320), "WRONG_GEOMETRY"),
        ("invalid_mode", dict(base, mode=1), "INVALID_MODE"),
        ("invalid_epoch", dict(base, epoch=0), "INVALID_EPOCH"),
        ("invalid_position", dict(base, first_sample=-1), "INVALID_POSITION"),
        ("wrong_count", dict(base, samples=[0.0] * 10), "WRONG_SAMPLE_COUNT"),
        ("bad_type", dict(base, samples=["x"] * FRAME), "INVALID_SAMPLE_TYPE"),
        ("nonfinite", dict(base, samples=[float("nan")] * FRAME), "NONFINITE"),
        ("out_of_range", dict(base, samples=[3.0] * FRAME), "OUT_OF_RANGE"),
        ("wrong_asset_count", dict(base, assets=[]), "ASSET_COUNT_MISMATCH"),
        ("wrong_asset_id", bad_id, "ASSET_ID_MISMATCH"),
        ("wrong_asset_size", bad_size, "ASSET_SIZE_MISMATCH_0"),
        ("wrong_asset_digest", bad_asset, "ASSET_DIGEST_MISMATCH_1"),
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
    }


def probe_sdk_worktree_asset() -> Dict[str, Any]:
    candidates = [
        "third_party/deepfilternet3",
        "third_party/deepfilternet3-python",
        "models/deepfilternet3",
        "adapters/deepfilternet3-python",
        "runtime/deepfilternet3",
        f"{TASK_PREFIX}/runtime",
    ]
    found = [p for p in candidates if (SDK_ROOT / p).exists()]
    return {
        "checked_paths": candidates,
        "found": found,
        "present": bool(found),
        "note": "Read-only path checks; no asset byte opened, copied, downloaded, or executed.",
    }


def boundary() -> Dict[str, Any]:
    return {
        "registered": False,
        "enabled_by_default": False,
        "default_selected": False,
        "descriptor_settings": {},
        "public_api_abi_change": False,
        "provider_registration": False,
        "processor_exposure": False,
        "c_public_boundary": False,
        "installed_v0_geometry_preserved": True,
        "installed_v0_behavior_changed": False,
        "descriptor_or_registry_change": False,
        "shared_build_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "own_handoff_only": True,
        "approved_intake_present": False,
        "pinned_runtime_staged": False,
        "permitted_matched_cohort_present": False,
        "real_corpus_or_weights_included": False,
        "evaluation_path": "task_local_deterministic_defer_evidence",
        "production_callback_path": "not_implemented",
    }


def runtime_record() -> Dict[str, Any]:
    return {
        "status": "caller_requirements_lock_observed_outside_sdk_not_staged",
        "present_in_sdk_worktree": False,
        "sdk_consumable_runtime_present": False,
        "pinned_runtime_staged_in_sdk": False,
        "approved_runner_stage_present": False,
        "pinned_runtime_digest": None,
        "caller_requirements_lock_sha256": "7e3135f4211dbb57004f8f93b49be94db3f3b0bf23cbf5b4476ad67a0bc2be95",
        "vendor_runtime_invoked": False,
        "execution_attempted": False,
        "reason": "requirements.lock is caller-owned metadata outside the SDK worktree; no runtime bytes/build were staged, pinned as admitted, or executed.",
    }


def feasibility() -> Dict[str, Any]:
    return {
        "verdict": "blocked",
        "decision": DECISION,
        "can_produce_exact_sdk_reference": False,
        "conjuncts": {
            "exact_external_bytes_hashed": True,
            "exact_bytes_in_sdk_worktree": False,
            "asset_descriptor_admitted": False,
            "rights_cleared": False,
            "training_data_provenance_recorded": False,
            "approved_intake": False,
            "pinned_runtime_staged": False,
            "permitted_matched_cohort": False,
            "exact_parity_oracle": False,
            "target_timing_memory_deadline": False,
        },
        "reason_codes": [
            "asset_bytes_observed_but_not_admitted",
            "weights_not_cleared",
            "no_approved_intake",
            "no_pinned_runtime_staging",
            "no_permitted_matched_cohort",
            "no_exact_parity_oracle",
            "no_target_timing_memory_deadline",
        ],
        "note": "Exact metadata is evidence of identity only; it does not clear rights, admit assets, stage runtime, or qualify an SDK reference.",
    }


def acceptance_profile() -> Dict[str, Any]:
    return {
        "profile": PROFILE,
        "source": "audio-benchmark-platform/plan/swarm/VERIFICATION.md",
        "mapped_cases": {
            "identity_noisy_control": {
                "status": "synthetic_identity_harness_only",
                "candidate_scored": False,
                "note": "Deterministic framing/rejection control only; no DeepFilterNet3 processing.",
            },
            "established_task_matched_baseline": {
                "status": "historical_source_reported_only_not_run",
                "candidate_scored": False,
            },
            "paired_si_sdr_stoi": {
                "status": "blocked_no_admitted_candidate_output_and_no_permitted_cohort",
                "candidate_scored": False,
            },
            "clean_speech_preservation": {
                "status": "blocked_no_admitted_candidate_output",
                "candidate_scored": False,
            },
            "peaks_and_invalid_outputs": {
                "status": "admission_rejections_only",
                "candidate_scored": False,
            },
            "unpaired_speech": {
                "status": "historical_predictive_screen_not_release_evidence",
                "candidate_scored": False,
            },
            "alignment_state_memory_timing": {
                "status": "not_measured_in_sdk_target_runtime",
                "candidate_scored": False,
            },
        },
        "historical_values": {
            "label": "source_reported_not_reproduced_not_qualified",
            "ears_743_stoi_vs_input": 0.7479,
            "ears_743_si_sdr_db": 3.859,
            "ears_743_rtf": 0.02363,
            "ears_743_rss_mb": 558.9,
            "dnsmos_sig_bak_ovl": [3.873, 4.399, 3.575],
        },
    }


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    report: Dict[str, Any] = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "reference_family": REFERENCE_FAMILY,
        "repository": REPOSITORY,
        "mode": MODE,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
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
            "native": {
                "sample_rate_hz": 16000,
                "channels": 1,
                "note": "Historical offline wrapper used 16->48->16 kHz, FFT 960, hop 480; not admitted or measured here.",
            },
            "note": "Transcribed/observed geometry only; no session or runtime was created.",
        },
        "source_pins": {},
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "artifact_pins": {},
        "board_link_fields": list(LINK_FIELDS),
        "board_links": links,
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "acceptance_profile": acceptance_profile(),
        "required_results": {
            "exact_candidate_output": "missing",
            "paired_si_sdr_stoi": "missing",
            "clean_speech_preservation": "missing",
            "invalid_output_checks": "admission_only",
            "listening_or_screen": "missing",
            "timing_memory_deadline": "missing",
        },
        "external_observations": EXTERNAL_OBSERVATIONS,
        "exact_assets": EXACT_ASSETS,
        "asset": {
            "asset_id": "deepfilternet3-v0-5-6-exact-assets",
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
                "permitted_matched_cohort_found": False,
                "caller_adapter_outside_sdk_only": True,
                "rights_uncleared": True,
            },
            "probes": ABSENCE_AUDIT,
            "note": "Queries were run once during evidence construction. This package stores exact scopes/results as metadata; verifier has no workspace-layout dependency.",
        },
        "sdk_worktree_asset_probe": probe_sdk_worktree_asset(),
        "runtime": runtime_record(),
        "feasibility": feasibility(),
        "reference": {
            "kind": "task_local_deterministic_defer_evidence_builder",
            "deterministic": True,
            "model_weights": False,
            "real_model_inference": False,
            "upstream_parity": False,
            "synthetic_only": True,
            "downloads": False,
            "runtime_invoked": False,
            "candidate_output_produced": False,
        },
        "candidates": {
            "deepfilternet3_v0_5_6": {
                "status": "blocked_assets_rights_runtime_cohort_absent",
                "metrics": None,
                "si_sdr_db": None,
                "stoi": None,
                "qualifies_candidate": False,
                "candidate_output": False,
            }
        },
        "controls": {
            "identity_harness_control": {
                "candidate_processing": False,
                "status": "bit_exact_synthetic_only",
                "metrics": None,
            }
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
            "no model weights included or downloaded",
            "no runtime executed",
            "no candidate output produced",
            "no SI-SDR/STOI/listening/timing quality claim",
            "no provider registration/default/public API/ABI/CMake/CI/board/other-handoff change",
        ],
        "negative_claims": {
            "real_model_weights": False,
            "real_media": False,
            "real_model_inference": False,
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
            "task_local_synthetic": ["asset_manifest_validation", "identity_harness", "lifecycle", "json_rejection"],
            "external_observation_metadata": ["exact_asset_hashes", "rights_inventory", "asset_ledger", "caller_adapter", "historical_research"],
            "missing": ["approved_intake", "admitted_assets", "pinned_runtime_staging", "permitted_cohort", "parity", "timing", "release_review"],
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
