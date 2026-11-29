# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic task-local DEFER evidence for SDK-SEED-VC-25M.

This package is NOT Seed-VC 25M. It does not implement, simulate, download,
load, or execute Seed-VC, seed-uvit-tat-xlsr-tiny, XLS-R, CAMPPlus, HiFT, or
any V2 path. The exact v1 assets named by this task are absent/removed; the
only nearby in-worktree Seed-VC V2 package records present_locally:false and
ASSET_ABSENT. No runtime pin, verified consent/provenance, or streaming-
latency result exists. No result qualifies the candidate.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

SAMPLE_RATE_HZ = 16000
CHANNELS = 1
SAMPLE_FORMAT = "float32"
FRAME_SAMPLES = 160

SCHEMA_ID = "audio-sdk/seed-vc-25m-reference-report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/seed-vc-25m-contract/0.1"
TASK = "SDK-SEED-VC-25M"
COMPONENT = "seed-vc-25m"
TITLE = "Seed-VC 25M"
BRANCH = "swarm/SDK-SEED-VC-25M"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
TASK_PREFIX = "docs/task-evidence/seed-vc-25m/"
PROFILE = "voice"

HERE = Path(__file__).resolve().parent
SDK_ROOT = HERE.parents[2]

# No workspace/audioml research bytes are read or pinned; they are absent from
# a clean detached checkout. Provenance is recorded as declarative locators only.
SOURCE_PINS: Dict[str, str] = {}

BOUNDARY_PINS = {
    ".github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
    "CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "README.md": "b965bab19a48a82d9c5a67da88b781fa3215f3be4e298607d643445446127a61",
    "REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "scripts/ci.py": "64d229ef4bc1c11b007eb4fd828846c57121467e7e530a0fd45e135507f9bc9f",
    "docs/task-evidence/seed-vc-v2-accent-aware-path/contract.json": "8c3ec2674373d03d1b60579014a36f90380fe7b0e23710b47d0506045d0b399d",
    "docs/task-evidence/seed-vc-v2-accent-aware-path/report.json": "1d205d5dc148623e411ca7550bac1d73e95ffd4b7a104dea454707144d770090",
}

EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": "implementation",
    "repository": "audio-sdk",
    "component": COMPONENT,
}
LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)

# Exact v1 assets required by this task; all absent/removed.
V1_REQUIRED_ASSETS = [
    {
        "id": "seed_uvit_tat_xlsr_tiny",
        "name": "seed-uvit-tat-xlsr-tiny",
        "role": "exact_v1_seed_vc_25m_checkpoint",
        "present": False,
        "status": "absent_removed",
        "sha256": None,
        "byte_count": None,
    },
    {
        "id": "xls_r",
        "name": "XLS-R",
        "role": "exact_v1_content_encoder_dependency",
        "present": False,
        "status": "absent_removed",
        "sha256": None,
        "byte_count": None,
    },
    {
        "id": "campplus",
        "name": "CAMPPlus",
        "role": "exact_v1_speaker/style_dependency",
        "present": False,
        "status": "absent_removed",
        "sha256": None,
        "byte_count": None,
    },
    {
        "id": "hift",
        "name": "HiFT",
        "role": "exact_v1_vocoder_dependency",
        "present": False,
        "status": "absent_removed",
        "sha256": None,
        "byte_count": None,
    },
]

REOPEN_CONDITION = (
    "Reopen only when the exact Seed-VC 25M v1 asset set "
    "(seed-uvit-tat-xlsr-tiny checkpoint, XLS-R content encoder, CAMPPlus "
    "speaker/style dependency, HiFT vocoder) is restored with immutable "
    "per-file SHA-256 and byte counts; a reviewed GPL/weight/license and "
    "verified source-speaker/target-voice consent/provenance/output-use scope "
    "is recorded; an exact hash-pinned offline runtime is reproduced; a "
    "rights-cleared Voice-profile cohort with separated content/identity/"
    "naturalness, alignment, first-output/tail, and streaming-latency/device "
    "measurements is completed; and independent exact-head review approves an "
    "opt-in caller-supplied-asset intake with default OFF. Seed-VC V2 or any "
    "other non-v1 path is an explicit non-substitute and cannot satisfy this "
    "reopen condition."
)

GATES = [
    {
        "id": "RG-01",
        "gate": "exact_v1_asset_identity_and_presence",
        "status": "blocked",
        "reason": "Exact v1 assets are absent/removed: seed-uvit-tat-xlsr-tiny, XLS-R, CAMPPlus, HiFT. No SHA-256, byte count, revision, or local file exists in this package or fixed probe paths.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-02",
        "gate": "license_rights_consent_provenance",
        "status": "blocked",
        "reason": "No verified consent/provenance, source-speaker/target-voice rights, reference availability, output-use scope, or reviewed v1 weight/model terms are recorded.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-03",
        "gate": "exact_runtime_pin_and_offline_reproducibility",
        "status": "blocked",
        "reason": "No hash-pinned runtime, lockfile, wheel digest, offline loader, or exact v1 execution environment is present.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-04",
        "gate": "v1_geometry_alignment_and_drain",
        "status": "blocked",
        "reason": "No v1 model was loaded, so 16 kHz v0 framing, v1 geometry, chunk/alignment/state/reset/finite drain, and mode ownership were not exercised.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-05",
        "gate": "rights_qualified_cohort_content_identity_naturalness",
        "status": "blocked",
        "reason": "No permitted rights-cleared cohort, manual transcripts, language/speaker groups, target conditions, or separated content/identity/naturalness outcomes exist.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-06",
        "gate": "adverse_nonfinite_and_content_preservation",
        "status": "blocked",
        "reason": "No candidate output exists; silence, peaks, clipping, nonfinite, unfamiliar speech, language mismatch, and content-preservation controls were not run.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-07",
        "gate": "streaming_latency_timing_callback_resources",
        "status": "blocked",
        "reason": "No streaming-latency result, first-output/tail timing, paced device timing, callback suitability, memory, or resource measurement exists.",
        "reopen": REOPEN_CONDITION,
    },
    {
        "id": "RG-08",
        "gate": "provider_intake_public_surface_review_release",
        "status": "blocked",
        "reason": "No caller-supplied-asset adapter, provider intake, descriptor/registry/default change review, independent exact-head review, or release approval exists.",
        "reopen": REOPEN_CONDITION,
    },
]

INVARIANTS = [
    "Installed v0 stays 16 kHz, mono, float32, 160 samples per frame.",
    "Only docs/task-evidence/seed-vc-25m/ is touched by this task package.",
    "This package is evidence only; it is not Seed-VC 25M, XLS-R, CAMPPlus, HiFT, or V2.",
    "No model/runtime/download/execution, no real audio, no listening, no device timing.",
    "All harness stimuli are analytic/synthetic and deterministic; no candidate output exists.",
    "Missing, invalid, nonfinite, out-of-range, or V2-substitute requests fail closed.",
    "Only stable linked-row identity enters canonical bytes or gates; mutable TASKS.json never read/hashed.",
    "No audioml workspace root, research dir, host cache, or external source path is read.",
    "No missing, blocked, synthetic, or V2 result qualifies the candidate.",
]

NON_CLAIMS = [
    "No seed-uvit-tat-xlsr-tiny, XLS-R, CAMPPlus, HiFT, or Seed-VC runtime is present, loaded, or executed.",
    "No Seed-VC V2 asset, conversion, or timing is used as a v1 substitute or qualification.",
    "No consent, provenance, reference availability, or output-use rights are verified.",
    "No quality, similarity, naturalness, intelligibility, listening, benchmark, or release claim is made.",
    "No streaming-latency, first-output/tail, device, callback, CPU, memory, or paced timing claim is made.",
    "No installed v0, public API, C ABI, descriptor, registry, default, shared CMake, CI, board, or handoff change is made.",
    "No provider is registered, enabled by default, or exposed.",
]

BLOCKER = {
    "status": "blocked_exact_v1_assets_absent_removed",
    "decision": "DEFER",
    "exact_v1_assets": V1_REQUIRED_ASSETS,
    "v2_substitution": {
        "allowed": False,
        "status": "forbidden_non_substitute",
        "reason": "Seed-VC V2 accent-aware path is a different component/path; its package records present_locally:false and ASSET_ABSENT. V2 cannot satisfy Seed-VC 25M v1 asset, consent/provenance, runtime, or latency gates.",
    },
    "runtime_pin": {"status": "absent_unpinned", "sha256": None, "lockfile": None},
    "consent_provenance": {"status": "unverified_absent", "verified": False},
    "streaming_latency": {"status": "unmeasured_absent", "measured": False},
    "no_download_or_execution": True,
    "reopen_condition": REOPEN_CONDITION,
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def canonical_text(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False) + "\n"


class StrictJSONError(ValueError):
    pass


_NONFINITE_TOKEN = re.compile(r'(?<![A-Za-z0-9_])(?:NaN|Infinity|-Infinity)(?![A-Za-z0-9_])')


def _scan_nonfinite_tokens(text: str) -> None:
    # Detect NaN/Infinity tokens outside JSON strings.
    in_str = False
    esc = False
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
            continue
        if ch in "N-I":
            m = _NONFINITE_TOKEN.match(text, i)
            if m:
                raise StrictJSONError(f"nonfinite constant {m.group(0)!r}")


def strict_json_loads(text: str) -> Any:
    _scan_nonfinite_tokens(text)

    def pairs_hook(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        obj: Dict[str, Any] = {}
        for k, v in pairs:
            if k in obj:
                raise StrictJSONError(f"duplicate key {k!r}")
            obj[k] = v
        return obj

    try:
        obj = json.loads(text, object_pairs_hook=pairs_hook)
    except StrictJSONError:
        raise
    except Exception as e:
        raise StrictJSONError(str(e)) from e
    assert_finite(obj)
    return obj


def assert_finite(obj: Any, path: str = "$") -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise StrictJSONError(f"nonfinite at {path}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            assert_finite(v, path + "." + str(k))
    elif isinstance(obj, list):
        for idx, v in enumerate(obj):
            assert_finite(v, f"{path}[{idx}]")


def load_json_strict(path: Path) -> Any:
    obj = strict_json_loads(path.read_text(encoding="utf-8"))
    assert_finite(obj)
    return obj


def board_link_projection() -> Tuple[List[Dict[str, Any]], str]:
    links = [{k: EXPECTED_LINK[k] for k in LINK_FIELDS}]
    digest = sha256_bytes(canonical_bytes(links))
    return links, digest


def boundary() -> Dict[str, Any]:
    return {
        "installed_v0_unchanged": True,
        "public_api_abi_changed": False,
        "provider_registered": False,
        "descriptor_registration": False,
        "enabled_by_default": False,
        "shared_cmake_changed": False,
        "ci_changed": False,
        "board_or_handoff_changed": False,
        "real_corpus_or_weights": False,
        "benchmark_claim": False,
        "release_claim": False,
        "listening_claim": False,
        "timing_claim": False,
        "no_workspace_layout_dependency": True,
        "format": {
            "sample_rate_hz": SAMPLE_RATE_HZ,
            "channels": CHANNELS,
            "sample_format": SAMPLE_FORMAT,
            "frame_samples": FRAME_SAMPLES,
        },
    }


def check_boundary_pins() -> Dict[str, str]:
    out = {}
    for rel, expected in BOUNDARY_PINS.items():
        p = SDK_ROOT / rel
        if not p.is_file():
            raise FileNotFoundError(f"missing boundary pin target: {rel}")
        got = sha256_file(p)
        if got != expected:
            raise ValueError(f"boundary pin mismatch: {rel}: {got}")
        out[rel] = got
    return out


def evidence_locator() -> Dict[str, Any]:
    # Declarative only: these workspace-located evidence paths are named by task
    # metadata but are not read, not hashed, and not required in a detached checkout.
    return {
        "status": "declarative_not_pinned",
        "paths": [
            "research/voice-enhancement-20261101/candidate_matrix.csv",
            "research/voice-conversion-eval-20261101/README.md",
            "research/accent-conversion-20261101/README.md",
        ],
        "note": "Task metadata names these evidence locators; this package does not read or hash them because they are outside the SDK worktree and absent from detached checkouts.",
    }


def v2_neighbor_observation() -> Dict[str, Any]:
    p = SDK_ROOT / "docs/task-evidence/seed-vc-v2-accent-aware-path/report.json"
    obs: Dict[str, Any] = {
        "path": "docs/task-evidence/seed-vc-v2-accent-aware-path/report.json",
        "present": p.is_file(),
        "qualifies_v1": False,
        "substitution_allowed": False,
    }
    if not p.is_file():
        obs["status"] = "absent"
        return obs
    try:
        report = load_json_strict(p)
    except Exception as e:
        obs["status"] = "unreadable"
        obs["error"] = str(e)
        return obs
    ledger = report.get("asset_ledger", {})
    obs["status"] = "present_non_substitute"
    obs["task_id"] = report.get("task_id")
    obs["decision"] = report.get("decision")
    obs["asset_ledger_status"] = ledger.get("status")
    obs["present_locally"] = any(a.get("present_locally") for a in ledger.get("required_assets", []))
    obs["downloaded"] = ledger.get("downloaded")
    obs["executed"] = ledger.get("executed")
    adverse = report.get("adverse", {})
    caller = adverse.get("caller_manifest", {})
    cases = {c.get("id"): c.get("observed") for c in caller.get("cases", [])}
    obs["caller_manifest_absent_case"] = cases.get("absent_cfm")
    return obs


def fixed_probe_paths() -> List[Dict[str, Any]]:
    # Fixed paths only. No network, no recursive search, no model execution.
    probes = [
        "docs/task-evidence/seed-vc-25m/assets/seed-uvit-tat-xlsr-tiny",
        "docs/task-evidence/seed-vc-25m/assets/xls-r",
        "docs/task-evidence/seed-vc-25m/assets/campplus",
        "docs/task-evidence/seed-vc-25m/assets/hift",
        "data/models/seed-vc-25m/seed-uvit-tat-xlsr-tiny.pth",
        "data/models/seed-vc-25m/xls-r",
        "data/models/seed-vc-25m/campplus",
        "data/models/seed-vc-25m/hift",
    ]
    out = []
    for rel in probes:
        p = SDK_ROOT / rel
        out.append({"path": rel, "present": p.exists(), "status": "present" if p.exists() else "absent"})
    return out


def synthetic_invalid_requests() -> List[Dict[str, Any]]:
    # Deterministic, synthetic, no audio/model. All must fail closed.
    return [
        {"id": "missing_field", "request": {"task": TASK}, "expected_error": "INVALID_REQUEST"},
        {"id": "wrong_sample_rate", "request": {"task": TASK, "sample_rate_hz": 22050, "channels": 1, "sample_format": "float32", "frame_samples": 160, "samples": [0.0]*160}, "expected_error": "INVALID_FORMAT"},
        {"id": "wrong_channels", "request": {"task": TASK, "sample_rate_hz": 16000, "channels": 2, "sample_format": "float32", "frame_samples": 160, "samples": [0.0]*160}, "expected_error": "INVALID_FORMAT"},
        {"id": "wrong_frame", "request": {"task": TASK, "sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 320, "samples": [0.0]*320}, "expected_error": "INVALID_FORMAT"},
        {"id": "nonfinite_nan", "request": {"task": TASK, "sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 160, "samples": [float("nan")]*160}, "expected_error": "NONFINITE_INPUT"},
        {"id": "nonfinite_inf", "request": {"task": TASK, "sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 160, "samples": [float("inf")]*160}, "expected_error": "NONFINITE_INPUT"},
        {"id": "out_of_range", "request": {"task": TASK, "sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 160, "samples": [2.0]*160}, "expected_error": "OUT_OF_RANGE"},
        {"id": "v2_substitute", "request": {"task": TASK, "candidate_path": "seed-vc-v2-accent-aware-path", "substitute": "v2"}, "expected_error": "V2_SUBSTITUTION_FORBIDDEN"},
    ]


def validate_request(req: Dict[str, Any]) -> Dict[str, Any]:
    # Pure validation only; never loads assets or runs model.
    if req.get("substitute") == "v2" or "v2" in str(req.get("candidate_path", "")):
        return {"accepted": False, "error": "V2_SUBSTITUTION_FORBIDDEN"}
    required = ["task", "sample_rate_hz", "channels", "sample_format", "frame_samples", "samples"]
    for k in required:
        if k not in req:
            return {"accepted": False, "error": "INVALID_REQUEST", "missing": k}
    if req.get("sample_rate_hz") != SAMPLE_RATE_HZ or req.get("channels") != CHANNELS or req.get("sample_format") != SAMPLE_FORMAT or req.get("frame_samples") != FRAME_SAMPLES:
        return {"accepted": False, "error": "INVALID_FORMAT"}
    samples = req.get("samples")
    if not isinstance(samples, list) or len(samples) != FRAME_SAMPLES:
        return {"accepted": False, "error": "INVALID_FORMAT"}
    for s in samples:
        if not isinstance(s, (int, float)) or isinstance(s, bool):
            return {"accepted": False, "error": "INVALID_SAMPLE"}
        if not math.isfinite(float(s)):
            return {"accepted": False, "error": "NONFINITE_INPUT"}
        if abs(float(s)) > 1.0:
            return {"accepted": False, "error": "OUT_OF_RANGE"}
    # Even valid format fails closed: exact v1 assets/runtime/rights absent.
    return {"accepted": False, "error": "EXACT_V1_ASSETS_ABSENT"}


def adverse_results() -> Dict[str, Any]:
    cases = []
    for c in synthetic_invalid_requests():
        got = validate_request(c["request"])
        cases.append({
            "id": c["id"],
            "expected_error": c["expected_error"],
            "observed_error": got.get("error"),
            "accepted": got.get("accepted", False),
            "pass": (not got.get("accepted", False)) and got.get("error") == c["expected_error"],
        })
    # Add valid-format case that must still fail closed.
    valid = {"task": TASK, "sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 160, "samples": [0.0]*160}
    got = validate_request(valid)
    cases.append({
        "id": "valid_format_but_assets_absent",
        "expected_error": "EXACT_V1_ASSETS_ABSENT",
        "observed_error": got.get("error"),
        "accepted": got.get("accepted", False),
        "pass": (not got.get("accepted", False)) and got.get("error") == "EXACT_V1_ASSETS_ABSENT",
    })
    return {
        "all_pass": all(c["pass"] for c in cases),
        "cases": cases,
    }


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    boundary_pins = check_boundary_pins()
    v2 = v2_neighbor_observation()
    probes = fixed_probe_paths()
    adverse = adverse_results()
    all_gates_blocked = all(g["status"] == "blocked" for g in GATES)
    report = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "component": COMPONENT,
        "title": TITLE,
        "profile": PROFILE,
        "branch": BRANCH,
        "base_commit": BASE_COMMIT,
        "decision": "DEFER",
        "status": "proposal_only_not_qualified",
        "qualification_status": "not_qualified",
        "qualification": {
            "status": "not_qualified",
            "readiness": "incomplete",
            "candidate_qualified": False,
            "upstream_parity": False,
            "proposal_only": True,
            "all_required_results_present": False,
        },
        "boundary": boundary(),
        "boundary_pins": boundary_pins,
        "board_links": links,
        "board_link_fields": list(LINK_FIELDS),
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "evidence_locators": evidence_locator(),
        "exact_v1_assets": V1_REQUIRED_ASSETS,
        "v2_neighbor_observation": v2,
        "fixed_probe_paths": probes,
        "blocker": BLOCKER,
        "release_gates": GATES,
        "all_release_gates_blocked": all_gates_blocked,
        "adverse": adverse,
        "invariants": INVARIANTS,
        "non_claims": NON_CLAIMS,
        "no_missing_result_qualifies_candidate": True,
        "no_v2_substitution": True,
        "reopen_condition": REOPEN_CONDITION,
        "source_pins": dict(SOURCE_PINS),
    }
    assert_finite(report)
    return report


def build_contract(report: Dict[str, Any], artifact_pins: Dict[str, str], report_payload: bytes, sidecar_payload: bytes, sources_payload: bytes) -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    contract = {
        "schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "component": COMPONENT,
        "title": TITLE,
        "profile": PROFILE,
        "branch": BRANCH,
        "base_commit": BASE_COMMIT,
        "decision": "DEFER",
        "status": "proposal_only_not_qualified",
        "qualification": {
            "status": "not_qualified",
            "readiness": "incomplete",
            "candidate_qualified": False,
            "upstream_parity": False,
            "proposal_only": True,
            "all_required_results_present": False,
        },
        "boundary": boundary(),
        "boundary_pins": dict(report["boundary_pins"]),
        "board_links": links,
        "board_link_fields": list(LINK_FIELDS),
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "exact_v1_assets": V1_REQUIRED_ASSETS,
        "v2_substitution_forbidden": True,
        "v2_neighbor_observation": report["v2_neighbor_observation"],
        "release_gates": GATES,
        "reopen_condition": REOPEN_CONDITION,
        "blocker": BLOCKER,
        "source_pins": dict(SOURCE_PINS),
        "artifact_pins": artifact_pins,
        "canonical_report": {
            "canonical_digest": sha256_bytes(report_payload),
            "file_sha256": sha256_bytes(report_payload),
            "format": "canonical JSON: sort_keys=True, compact separators, allow_nan=False, one trailing newline",
            "sidecar_sha256": sha256_bytes(sidecar_payload),
        },
        "sources_sha256": sha256_bytes(sources_payload),
    }
    assert_finite(contract)
    return contract


def report_bytes() -> bytes:
    return canonical_text(build_report()).encode("utf-8")


def render_report() -> str:
    return canonical_text(build_report())
