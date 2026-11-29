# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic DEFER evidence for SDK-FFMPEG-AFFTDN.

This module is a standard-library evidence builder, not an FFmpeg wrapper,
not a provider, not a runtime, and not a quality evaluation. It records the
exact absence/provenance blocker for the authorized FFmpeg 7.1 build and the
exact PR #90 review findings that remain open. No FFmpeg binary, source,
configure log, download, vendoring, execution, real audio, listening, device
timing, benchmark, or release claim is made.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))

TASK = "SDK-FFMPEG-AFFTDN"
TITLE = "FFmpeg afftdn"
COMPONENT = "ffmpeg-afftdn"
REPOSITORY = "audio-sdk"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
BRANCH = "swarm/SDK-FFMPEG-AFFTDN"
PROFILE = "enhancement"
SCHEMA_ID = "audio-sdk/task-evidence/ffmpeg-afftdn/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/ffmpeg-afftdn/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "processor_exposure"
TASK_PREFIX = "docs/task-evidence/ffmpeg-afftdn"

# REUSE-IgnoreStart
SPDX_COPYRIGHT_LINE = "SPDX-" + "FileCopyrightText: 2026 Tsakanyan Hovhannes"
SPDX_LICENSE_LINE = "SPDX-" + "License-Identifier: " + "Apache-2.0"
# REUSE-IgnoreEnd
LICENSE_TEXT = SPDX_COPYRIGHT_LINE + "\n" + SPDX_LICENSE_LINE + "\n"

EXPECTED_FILES = (
    "LICENSES.md",
    "README.md",
    "SOURCES.sha256",
    "SOURCES.sha256.license",
    "contract.json",
    "contract.json.license",
    "reference.py",
    "report.json",
    "report.json.license",
    "report.json.sha256",
    "report.json.sha256.license",
    "run.py",
    "test_reference.py",
    "verify.py",
)
STATIC_ARTIFACTS = (
    "LICENSES.md",
    "README.md",
    "SOURCES.sha256.license",
    "contract.json.license",
    "reference.py",
    "report.json.license",
    "report.json.sha256.license",
    "run.py",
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
    "processing_mode": "external_ffmpeg_afftdn_boundary_deferred",
    "installed_v0_geometry_preserved": True,
}

BOUNDARY_PINS: Dict[str, str] = {
    "worktree:CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "worktree:REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:LICENSES/Apache-2.0.txt": "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
    "worktree:CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "worktree:.github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
}

HISTORICAL_BINARY = {
    "reported_version": "FFmpeg 7.1",
    "reported_wrapper": "imageio-ffmpeg 0.6.0",
    "reported_code_license": "GPL-2.0-or-later",
    "historical_size_bytes": 49368728,
    "historical_sha256": "6d175a4743ca50256e89a8cdd731100f9cee33bd79aeea46894d209410dc6617",
    "historical_path": "data/envs/ffmpeg/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1",
    "digest_state": "quoted_historical_metadata_not_computed_from_present_bytes",
    "present_in_worktree": False,
    "authorized_exact_build_staged": False,
    "configure_flags_available": False,
}

PR90_REVIEW = {
    "pr_number": 90,
    "pr_url": "https://github.com/armaudia/audio-sdk/pull/90",
    "review_comment_id": 7138212844,
    "review_comment_url": "https://github.com/armaudia/audio-sdk/pull/90#issuecomment-7138212844",
    "reviewed_old_head": "837826b3512768b8a36971be598efef12db0fdcc",
    "merged_head": "05114530e5f506a16db7e52a8c9c1785b79c3a61",
    "merge_commit": "b76f0788c22a613b60f11d2084f9dc979aaccb04",
    "fresh_exact_head_approval": False,
}

EXACT_BLOCKERS: List[Dict[str, Any]] = [
    {
        "id": "BLK-01",
        "title": "authorized_exact_ffmpeg_build_absent",
        "status": "open",
        "gate": "RG-04",
        "statement": (
            "The authorized exact FFmpeg 7.1 build is absent. The historical "
            "size (49,368,728 bytes) and SHA-256 "
            "(6d175a4743ca50256e89a8cdd731100f9cee33bd79aeea46894d209410dc6617) "
            "are quoted metadata only, not computed from bytes present/staged in "
            "this package or worktree. No exact build, version capture, configure "
            "flags, or GPL configuration provenance is staged."
        ),
        "reopen": (
            "Stage an authorized exact FFmpeg build with version, SHA-256 computed "
            "from staged bytes, full configure flags, and GPL configuration/provenance."
        ),
    },
    {
        "id": "BLK-02",
        "title": "pr90_nonfinite_clamping",
        "status": "open",
        "gate": "RG-05",
        "statement": (
            "PR #90 review finding on old head 837826b3512768b8a36971be598efef12db0fdcc: "
            "reference.py can turn a NaN/nonfinite sample into finite +1.0 output; "
            "the synthetic nonfinite control bypasses reconstruction."
        ),
        "reopen": (
            "Reject nonfinite samples before clamping and ensure nonfinite/adverse "
            "controls exercise the full report path with no promotion to a pass."
        ),
    },
    {
        "id": "BLK-03",
        "title": "pr90_misleading_silence_sisdr",
        "status": "open",
        "gate": "RG-05",
        "statement": (
            "PR #90 review finding on old head 837826b3512768b8a36971be598efef12db0fdcc: "
            "scorer.py reports +120 dB SI-SDR for a silent estimate and drops muted "
            "windows, making missing/adverse outputs look qualified."
        ),
        "reopen": (
            "Treat silent/degenerate estimates and muted windows as invalid/non-qualifying "
            "controls with explicit failure reporting through the report path."
        ),
    },
    {
        "id": "BLK-04",
        "title": "pr90_python312_reproducibility",
        "status": "open",
        "gate": "RG-05",
        "statement": (
            "PR #90 review finding on old head 837826b3512768b8a36971be598efef12db0fdcc: "
            "Python 3.12.16 failed byte reproduction despite README claiming 3.11+."
        ),
        "reopen": (
            "Regenerate and verify byte-identical outputs across 3 cold starts under "
            "pinned CPython /Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 "
            "with PYTHONDONTWRITEBYTECODE=1 and PYTHONHASHSEED=0."
        ),
    },
    {
        "id": "BLK-05",
        "title": "pr90_missing_waveform_invocation",
        "status": "open",
        "gate": "RG-05",
        "statement": (
            "PR #90 review finding on old head 837826b3512768b8a36971be598efef12db0fdcc: "
            "the advertised waveform entrypoint only regenerates evidence; the frame "
            "prototype can return cached output for changed input, and gain-one identity "
            "is not exact."
        ),
        "reopen": (
            "Implement the exact external waveform invocation path, make frame processing "
            "input-sensitive with no stale cached output, and prove gain-one/identity "
            "behavior as specified by the boundary."
        ),
    },
]

GATES: List[Dict[str, Any]] = [
    {
        "id": "RG-01",
        "name": "independent_exact_head_review",
        "status": "blocked",
        "reason": "No independent exact-head review approves this corrected package; PR #90 review requested changes on old head only.",
        "reopen": "Obtain independent exact-head review approving the corrected package and any future wrapper/runtime work.",
    },
    {
        "id": "RG-02",
        "name": "hosted_ci_exact_head",
        "status": "blocked",
        "reason": "No hosted CI result is recorded for this exact corrected head.",
        "reopen": "Run hosted CI on the exact head and record pass/fail evidence.",
    },
    {
        "id": "RG-03",
        "name": "rights_cleared_paired_cohort",
        "status": "blocked",
        "reason": "No rights-cleared paired cohort with permitted clean references is staged for afftdn evaluation.",
        "reopen": "Provide rights-cleared paired cohort with permitted clean references and frozen scoring protocol.",
    },
    {
        "id": "RG-04",
        "name": "exact_ffmpeg_build_gpl_provenance",
        "status": "blocked",
        "reason": "Authorized exact FFmpeg build is absent; historical digest is quoted metadata only, not bytes present.",
        "reopen": "Stage exact FFmpeg build with version, SHA-256 from present bytes, full configure flags, and GPL configuration/provenance.",
    },
    {
        "id": "RG-05",
        "name": "pr90_review_findings_addressed",
        "status": "blocked",
        "reason": "PR #90 requested-changes findings remain open: nonfinite clamping, misleading silence SI-SDR, Python 3.12 reproducibility, missing waveform invocation.",
        "reopen": "Address all PR #90 findings with tests and deterministic evidence on a new exact head.",
    },
    {
        "id": "RG-06",
        "name": "real_pinned_tool_parity",
        "status": "blocked",
        "reason": "No real pinned FFmpeg afftdn parity run exists; no numeric parity claim is made.",
        "reopen": "Run real pinned-tool parity against the authorized FFmpeg build and record exact command/output provenance.",
    },
    {
        "id": "RG-07",
        "name": "pinned_target_timing_availability",
        "status": "blocked",
        "reason": "No pinned target device/deadline pacing and availability workload evidence exists.",
        "reopen": "Measure paced target-device timing, availability, and deadline behavior with pinned workload/runtime.",
    },
    {
        "id": "RG-08",
        "name": "provider_intake_s10_release_approval",
        "status": "blocked",
        "reason": "No independent provider intake, S10/protocol clearance, or release approval exists; processor exposure is forbidden.",
        "reopen": "Complete provider intake, S10/protocol clearance, and release approval before any processor exposure.",
    },
]

PIN_RE = re.compile(r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/ffmpeg-afftdn/[^\s]+)$")

BOARD_LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": "implementation",
    "repository": REPOSITORY,
    "component": COMPONENT,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json_bytes(obj: Any) -> bytes:
    return (json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")


def _strict_pairs(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out


def strict_json(path: Path) -> Dict[str, Any]:
    raw = path.read_bytes()
    decoder = json.JSONDecoder(object_pairs_hook=_strict_pairs)
    obj, end = decoder.raw_decode(raw.decode("utf-8"))
    if raw[end:].strip():
        raise ValueError(f"trailing JSON content: {path}")
    _reject_nonfinite(obj, path.name)
    if not isinstance(obj, dict):
        raise ValueError(f"JSON root must be object: {path}")
    return obj


def _reject_nonfinite(value: Any, where: str) -> None:
    if isinstance(value, float):
        if not (value == value and abs(value) != float("inf")):
            raise ValueError(f"non-finite float in {where}")
    elif isinstance(value, dict):
        for k, v in value.items():
            _reject_nonfinite(v, f"{where}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            _reject_nonfinite(v, f"{where}[{i}]")


def worktree_path_from_pin(raw: str) -> Path:
    if raw.startswith("worktree:"):
        return SDK_ROOT / raw.split(":", 1)[1]
    if raw.startswith(TASK_PREFIX + "/"):
        return SDK_ROOT / raw
    raise ValueError(f"unsupported pin path: {raw}")


def parse_pin_lines(text: str) -> List[Tuple[str, str]]:
    pins: List[Tuple[str, str]] = []
    seen: set[str] = set()
    for lineno, line in enumerate(text.splitlines(), start=1):
        m = PIN_RE.match(line)
        if not m:
            raise ValueError(f"invalid SOURCES.sha256 line {lineno}")
        path = m.group("path")
        if path in seen:
            raise ValueError(f"duplicate pin: {path}")
        seen.add(path)
        pins.append((line[:64], path))
    return pins


def package_bytes_for_sources() -> Dict[str, bytes]:
    out: Dict[str, bytes] = {}
    for name in sorted(EXPECTED_FILES):
        if name in {"SOURCES.sha256", "report.json", "report.json.sha256"}:
            continue
        path = HERE / name
        out[f"{TASK_PREFIX}/{name}"] = path.read_bytes()
    return out


def sources_bytes() -> bytes:
    rows: List[Tuple[str, str]] = []
    for raw, digest in sorted(BOUNDARY_PINS.items()):
        rows.append((digest, raw))
    for raw, payload in sorted(package_bytes_for_sources().items()):
        rows.append((sha256(payload), raw))
    rows.sort(key=lambda x: x[1])
    return "".join(f"{digest}  {path}\n" for digest, path in rows).encode("utf-8")


def board_link_projection_sha256() -> str:
    return sha256(canonical_json_bytes([EXPECTED_LINK]))


def contract_obj() -> Dict[str, Any]:
    blockers = [dict(b) for b in EXACT_BLOCKERS]
    gates = [dict(g) for g in GATES]
    return {
        "schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "boundary": {
            "installed_v0_unchanged": True,
            "no_public_api_abi": True,
            "no_provider_registration": True,
            "no_default_change": True,
            "no_shared_cmake_or_ci_change": True,
            "no_board_or_handoff_change": True,
            "no_benchmark_release_or_listening_claim": True,
            "off_by_default": True,
            "task_local_only": True,
        },
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "historical_binary": dict(HISTORICAL_BINARY),
        "pr90_review": dict(PR90_REVIEW),
        "exact_blockers": blockers,
        "gates": gates,
        "remaining_gates": [g["id"] for g in gates],
        "board_link_fields": list(BOARD_LINK_FIELDS),
        "board_links": [dict(EXPECTED_LINK)],
        "board_link_projection_sha256": board_link_projection_sha256(),
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "reopen_condition": (
            "Stage an authorized exact FFmpeg build with version, SHA-256 computed from "
            "staged bytes, full configure flags, and GPL configuration/provenance; address "
            "all PR #90 review findings (nonfinite clamping, misleading silence SI-SDR, "
            "Python 3.12 reproducibility, missing waveform invocation); then obtain "
            "independent exact-head review and hosted CI on a new exact head before any "
            "runtime/parity/quality claim."
        ),
    }


def contract_bytes() -> bytes:
    return canonical_json_bytes(contract_obj())


def build_report() -> Dict[str, Any]:
    contract = contract_obj()
    report = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "repository": REPOSITORY,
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
            "status": "not_qualified",
            "qualifies_candidate": False,
            "missing_result_promoted": False,
        },
        "boundary": contract["boundary"],
        "format": dict(FORMAT),
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "board_link_fields": list(BOARD_LINK_FIELDS),
        "board_links": [dict(EXPECTED_LINK)],
        "board_link_projection_sha256": board_link_projection_sha256(),
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "historical_binary": dict(HISTORICAL_BINARY),
        "pr90_review": dict(PR90_REVIEW),
        "exact_blockers": [dict(b) for b in EXACT_BLOCKERS],
        "gates": [dict(g) for g in GATES],
        "remaining_gates": [g["id"] for g in GATES],
        "acceptance_profile": {
            "profile": PROFILE,
            "applied_as": "defer_evidence_only",
            "paired_cohort": "blocked",
            "si_sdr": "blocked",
            "stoi_style": "blocked",
            "clean_speech_preservation": "blocked",
            "peaks_invalid_outputs": "blocked",
            "unpaired_predictive_proxy": "blocked",
            "alignment_and_state": "blocked",
            "real_runtime_timing": "blocked",
        },
        "negative_claims": {
            "ffmpeg_binary_present": False,
            "ffmpeg_executed": False,
            "download_or_vendoring": False,
            "real_audio_or_listening": False,
            "device_timing": False,
            "quality_or_parity_claim": False,
            "release_claim": False,
            "processor_exposure": False,
        },
        "reopen_condition": contract["reopen_condition"],
    }
    return report


def canonical_report_bytes(report: Mapping[str, Any]) -> bytes:
    return canonical_json_bytes(dict(report))
