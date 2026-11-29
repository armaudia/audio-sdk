# SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan
# SPDX-License-Identifier: Apache-2.0
"""Deterministic, stdlib-only feasibility blocker evidence for SDK-ZIPENHANCER-S.

This package is a fail-closed investigation handoff. It verifies that the exact
ZipEnhancer-S source revision, checkpoint bytes, offline runtime, rights bundle,
16 kHz mono task geometry and paired clean-reference cohort are not present in
the supplied checkout. It does not download, execute, load, bundle or admit any
model/runtime asset, and it makes no quality, listening, device-timing,
benchmark or release claim.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable

TASK = "SDK-ZIPENHANCER-S"
COMPONENT = "zipenhancer-s"
TITLE = "ZipEnhancer-S"
PROFILE = "enhancement"
MODE = "feasibility"
CONTRACT_ID = "audio-sdk/zipenhancer-s-feasibility/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence-contract/0.2"
REPORT_SCHEMA_ID = "audio-sdk/task-evidence-report/0.3"
DECISION = "DEFER"
STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
BASE_COMMIT = "b76f0788c22a613b60f11d2084f9dc979aaccb04"
BRANCH = "swarm/SDK-ZIPENHANCER-S"
TASK_PREFIX = "docs/task-evidence/zipenhancer-s/"

HERE = Path(__file__).resolve().parent
WORKTREE = HERE.parents[2]

# Stable linked-row projection from the authoritative swarm board. Only these
# immutable identity fields are hashed; the mutable full TASKS.json is never
# hashed or required by the verifier.
LINKED_ROWS = [
    {
        "id": "SDK-ZIPENHANCER-S",
        "title": "ZipEnhancer-S",
        "repository": "audio-sdk",
        "mode": "feasibility",
        "component": "zipenhancer-s",
        "depends_on": ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE", "SDK-FND-PROVIDER"],
        "evidence": ["research/noise_suppression_candidate_census.md"],
        "write_scope": [
            "SDK provider, tool or evidence directory for zipenhancer-s and its own fixtures"
        ],
    },
    {
        "id": "SDK-FND-AUDIT",
        "title": "Public provider intake and asset boundary",
        "repository": "audio-sdk",
        "mode": "foundation",
        "depends_on": [],
        "evidence": [
            "audio-benchmark-platform/audio-sdk/CONTRACTS.md",
            "audio-benchmark-platform/audio-pro/inventory/rights-register.json",
        ],
        "write_scope": ["docs/extension intake and scoped asset policy"],
    },
    {
        "id": "SDK-FND-EVIDENCE",
        "title": "Task-matched conformance and reproducible benchmark evidence",
        "repository": "audio-sdk",
        "mode": "foundation",
        "depends_on": [],
        "evidence": [
            "audio-benchmark-platform/audio-sdk/CONTRACTS.md",
            "audio-benchmark-platform/audio-bench/EVIDENCE_SPEC.md",
            "audio-benchmark-platform/audio-bench/docs/CORPUS.md",
        ],
        "write_scope": ["SDK fixtures and documented benchmark bridge"],
    },
    {
        "id": "SDK-FND-PROVIDER",
        "title": "Provider integration boundaries and build fragments",
        "repository": "audio-sdk",
        "mode": "foundation",
        "depends_on": ["SDK-FND-AUDIT", "SDK-FND-TIMING"],
        "evidence": [
            "audio-benchmark-platform/audio-sdk/CONTRACTS.md",
            "audio-benchmark-platform/audio-sdk/docs/provider-v0.md",
        ],
        "write_scope": [
            "public descriptor registration, descriptor tooling, shared build and conformance registration"
        ],
    },
]

OWN_ROW_SHA256 = "2866bd83461d7035376ff554df4aa9f8fdf9b05d6d0f96d8bf19b9082659e59b"
LINKED_ROWS_SHA256 = "cfc9e47a4b241e56a6614c5c905ef5a2e4ad86521d37fe744f16aaea69a37f6a"

# Research-side source references. Digests were computed from the bytes present
# in the source workspace at generation time. They are provenance records only;
# the clean-checkout verifier never resolves or depends on these external paths.
RECORDED_SOURCE_PINS = {
    "audio-benchmark-platform/plan/swarm/VERIFICATION.md": "3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910",
    "audio-benchmark-platform/plan/INVENTORY.json": "46d09945deb235cdd948eb48f827aa15fc24ddc8c902668810f7718fc00f889c",
    "audio-benchmark-platform/plan/audio-sdk/README.md": "f72d6b50a61e7ff469cda0480e8f5ffa93edbfe747a45624db5faad54847be06",
    "research/noise_suppression_candidate_census.md": "525d1f0e1984539e973d01f3b416fb9a7f8eb747c6f49a7366246b2c2e91e82a",
    "research/evidence/pilot-discovery-20261027/source.txt": "3591d17581fb9c9168f10d3816f42a9c6178d6168ea386de6eafc6280c18c590",
    "reports/c21d01c37c0c50203f72a5a9bf1aee6f4fed1a5bc4d2682960f58b26dda922c7/candidate_accounting.csv": "7261b99e06460b612dcbebeec3859de60a7040a18444fc19a637ebddc4a58e3c",
}

# In-repository boundary files are verified from bytes in the same checkout.
BOUNDARY_PINS = {
    "CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    ".github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
    "REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "docs/provider-intake.md": "e32610ecf0f3f611269ddebd009ff81ca09cc3b92206fe93c9a149b9960463b5",
}

ENHANCEMENT_PROFILE_PHRASES = [
    "Run identity/noisy control and an established task-matched baseline.",
    "Score paired SI-SDR and STOI where permitted clean references exist.",
    "Measure clean-speech preservation, peaks and invalid outputs.",
    "Report alignment, state, memory and measured content/availability timing for the exact runtime.",
]

RELEASE_GATES = [
    {
        "id": "RG-01",
        "status": "blocked",
        "gate": "exact_source_checkpoint_runtime_and_geometry",
        "qualifies": False,
        "detail": (
            "No immutable ZipEnhancer-S source revision, exact S-model checkpoint bytes/digest, "
            "model/config-to-score mapping, pinned offline runtime/dependency lock, or verified "
            "16 kHz/mono/160-sample geometry and SDK delay/state/drain bridge is present."
        ),
        "reopen_condition": (
            "Stage the exact upstream ZipEnhancer-S source revision, the exact S checkpoint bytes "
            "and SHA-256 with its config-to-reported-score mapping, a pinned offline runtime and "
            "lock, and verified task geometry/SDK bridge evidence."
        ),
    },
    {
        "id": "RG-02",
        "status": "blocked",
        "gate": "license_notice_rights_and_permissions",
        "qualifies": False,
        "detail": (
            "No reviewed code/model license, NOTICE, third-party dependency terms, data-use terms, "
            "redistribution decision or output-use permission is staged for ZipEnhancer-S."
        ),
        "reopen_condition": (
            "Provide a reviewed license/NOTICE/third-party/data-use bundle and an explicit "
            "acquisition, redistribution and output-use permission decision for the exact artifacts."
        ),
    },
    {
        "id": "RG-03",
        "status": "blocked",
        "gate": "offline_runtime_and_deterministic_load",
        "qualifies": False,
        "detail": (
            "No offline-installable runtime, locked dependency set, deterministic load proof or "
            "cold-start byte-identical reference output exists for ZipEnhancer-S."
        ),
        "reopen_condition": (
            "Provide a locked offline runtime with per-artifact digests, deterministic load/run "
            "evidence and three cold-start byte-identical outputs on the pinned interpreter."
        ),
    },
    {
        "id": "RG-04",
        "status": "blocked",
        "gate": "installed_v0_and_opt_in_boundary",
        "qualifies": False,
        "detail": (
            "No separately reviewed opt-in adapter boundary exists; installed v0, public API/ABI, "
            "provider registry/defaults, shared CMake/CI, board and handoffs remain unchanged."
        ),
        "reopen_condition": (
            "Implement and independently review a caller-supplied-asset adapter that is OFF by "
            "default, unregistered, not a default provider and leaves installed v0/shared build/CI "
            "untouched."
        ),
    },
    {
        "id": "RG-05",
        "status": "blocked",
        "gate": "deterministic_enhancement_controls",
        "qualifies": False,
        "detail": (
            "No admitted runtime produced identity/noisy controls, finite/invalid/nonfinite rejection, "
            "exact source-interval validity or deterministic conformance outputs."
        ),
        "reopen_condition": (
            "Run Enhancement-profile deterministic controls with identity/noisy inputs, strict "
            "invalid/nonfinite/missing/adverse rejection and exact valid-interval accounting."
        ),
    },
    {
        "id": "RG-06",
        "status": "blocked",
        "gate": "matched_clean_reference_cohort_and_comparisons",
        "qualifies": False,
        "detail": (
            "No rights-cleared paired clean-reference cohort, identity/noisy control, established "
            "task-matched baseline, SI-SDR/STOI scores, preservation/peak/invalid-output results or "
            "authorized predictive/listening evidence exists."
        ),
        "reopen_condition": (
            "Freeze a rights-cleared paired cohort with clean references, run identity/noisy and "
            "established baseline controls, and report SI-SDR, STOI, preservation, peaks, invalid "
            "outputs and separately labeled predictive or authorized listening evidence."
        ),
    },
    {
        "id": "RG-07",
        "status": "blocked",
        "gate": "target_timing_memory_and_callback_support",
        "qualifies": False,
        "detail": (
            "No paced target-host CPU/memory, deadline/availability, alignment, state/reset/drain "
            "or callback-safety measurement exists for the exact runtime."
        ),
        "reopen_condition": (
            "Measure paced CPU/memory, content and availability timing, alignment, reset/drain "
            "state, queue behavior and callback suitability on the pinned target/runtime."
        ),
    },
    {
        "id": "RG-08",
        "status": "blocked",
        "gate": "independent_review_ci_and_release_approval",
        "qualifies": False,
        "detail": (
            "No exact-head independent review, hosted CI result or explicit release approval exists; "
            "absent or adverse results cannot be promoted."
        ),
        "reopen_condition": (
            "Obtain exact-head independent approval, green hosted CI and explicit release approval "
            "before any qualification or release claim."
        ),
    },
]

EXACT_EXTERNAL_BLOCKER = (
    "No exact ZipEnhancer-S source revision, S checkpoint bytes and SHA-256, offline runtime with "
    "locked dependencies, reviewed license/NOTICE/rights bundle, verified 16 kHz mono task geometry "
    "and SDK bridge, or rights-cleared paired clean-reference cohort with identity/noisy/baseline "
    "controls is present in this checkout. Research records upstream URLs and author-reported "
    "scores only; no runnable artifact was executed or qualified here."
)

REOPEN_CONDITION = (
    "A caller must supply the exact ZipEnhancer-S source revision and reviewed license/NOTICE/"
    "third-party/data-use bundle; exact S checkpoint bytes, SHA-256 and config-to-score mapping; "
    "a pinned offline runtime and dependency lock with deterministic load and three cold-start "
    "byte-identical outputs; verified 16 kHz mono/160-sample geometry, delay/state/drain and SDK "
    "bridge; a rights-cleared paired clean-reference cohort with identity/noisy/task-matched "
    "baseline controls, SI-SDR/STOI, preservation, peak and invalid-output results; paced target "
    "timing/memory/callback evidence; and an OFF-by-default, unregistered adapter with exact-head "
    "independent review, green hosted CI and explicit release approval. All eight release gates "
    "must clear before this task reopens."
)

BOUNDARY = {
    "installed_v0_unchanged": True,
    "no_public_api_abi_change": True,
    "no_provider_registration_or_default": True,
    "no_shared_cmake_ci_board_or_handoff_change": True,
    "no_benchmark_release_or_listening_claim": True,
    "task_local_only": True,
    "caller_supplied_assets": False,
    "adapter_present": False,
    "model_executed": False,
    "model_downloaded": False,
    "real_audio_or_corpus_present": False,
}

REQUIRED_ARTIFACTS = [
    {"id": "A01", "artifact": "immutable ZipEnhancer-S source revision + license/NOTICE/provenance", "present": False, "verified": False, "blocked": True},
    {"id": "A02", "artifact": "exact S checkpoint bytes, SHA-256 and config-to-score mapping", "present": False, "verified": False, "blocked": True},
    {"id": "A03", "artifact": "pinned offline runtime, dependency lock and deterministic load", "present": False, "verified": False, "blocked": True},
    {"id": "A04", "artifact": "verified 16 kHz mono/160-sample geometry, delay/state/drain and SDK bridge", "present": False, "verified": False, "blocked": True},
    {"id": "A05", "artifact": "rights-cleared paired clean-reference cohort and task-matched baseline", "present": False, "verified": False, "blocked": True},
    {"id": "A06", "artifact": "SI-SDR/STOI, preservation, peaks, invalid outputs and labeled screens", "present": False, "verified": False, "blocked": True},
    {"id": "A07", "artifact": "paced target timing, memory and callback suitability", "present": False, "verified": False, "blocked": True},
    {"id": "A08", "artifact": "OFF-by-default adapter, exact-head review, hosted CI and release approval", "present": False, "verified": False, "blocked": True},
]

EXACT_BLOCKERS = [
    {"id": "BLK-01", "severity": "blocking", "status": "open", "gate": "RG-01", "summary": "Exact ZipEnhancer-S source/checkpoint/runtime/geometry pins are absent.", "qualifies": False},
    {"id": "BLK-02", "severity": "blocking", "status": "open", "gate": "RG-02", "summary": "No reviewed license/NOTICE/rights or output-use permission bundle is present.", "qualifies": False},
    {"id": "BLK-03", "severity": "blocking", "status": "open", "gate": "RG-03", "summary": "No offline locked runtime or deterministic load evidence is present.", "qualifies": False},
    {"id": "BLK-04", "severity": "blocking", "status": "open", "gate": "RG-04", "summary": "No reviewed opt-in adapter boundary; installed v0/default/ABI/registry/shared build must stay unchanged.", "qualifies": False},
    {"id": "BLK-05", "severity": "blocking", "status": "open", "gate": "RG-06", "summary": "No rights-cleared paired clean-reference cohort with identity/noisy/baseline controls is present.", "qualifies": False},
    {"id": "BLK-06", "severity": "blocking", "status": "open", "gate": "RG-07", "summary": "No paced target timing/memory/callback/state evidence is present.", "qualifies": False},
]

NON_CLAIMS = [
    "No ZipEnhancer source, S checkpoint, runtime, wheel or asset was downloaded, executed, loaded, bundled or admitted.",
    "No author-reported PESQ/STOI value, sibling-package result or source-reported score is adopted as a local quality result.",
    "No provider was registered; no default, public API/ABI, descriptor, registry, shared CMake, CI, board or handoff was changed.",
    "No real audio, corpus, listening, device timing, benchmark or release claim was made.",
    "No absent artifact was fabricated, substituted or promoted; missing/adverse results remain non-qualifying.",
]

ALLOWED_FILES = [
    "LICENSES.md",
    "LICENSES.md.license",
    "README.md",
    "README.md.license",
    "SOURCES.sha256",
    "SOURCES.sha256.license",
    "contract.json",
    "contract.json.license",
    "reference.py",
    "reference.py.license",
    "report.json",
    "report.json.license",
    "report.json.sha256",
    "report.json.sha256.license",
    "run.py",
    "run.py.license",
    "test_reference.py",
    "test_reference.py.license",
    "verify.py",
    "verify.py.license",
]


class ReferenceError(ValueError):
    pass


def canonical_bytes(obj: Any) -> bytes:
    return (
        json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
        + "\n"
    ).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_strict_json(path: Path) -> Any:
    def object_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key, value in pairs:
            if key in out:
                raise ReferenceError("duplicate_key:" + key)
            out[key] = value
        return out

    def reject_float(_text: str) -> Any:
        raise ReferenceError("float_forbidden")

    def reject_constant(_text: str) -> Any:
        raise ReferenceError("nonfinite_constant")

    obj = json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=object_pairs,
        parse_float=reject_float,
        parse_int=int,
        parse_constant=reject_constant,
    )
    _no_floats(obj)
    return obj


def _no_floats(obj: Any) -> None:
    if isinstance(obj, float):
        raise ReferenceError("float_forbidden")
    if isinstance(obj, dict):
        for key, value in obj.items():
            if not isinstance(key, str):
                raise ReferenceError("non_string_key")
            _no_floats(value)
    elif isinstance(obj, list):
        for value in obj:
            _no_floats(value)


def stable_row_projection() -> dict[str, Any]:
    row = next(r for r in LINKED_ROWS if r["id"] == TASK)
    keys = ("id", "title", "repository", "mode", "component", "depends_on", "evidence", "write_scope")
    return {key: row[key] for key in keys if key in row}


def linked_row_identity() -> dict[str, Any]:
    own = stable_row_projection()
    own_digest = sha256_bytes(canonical_bytes(own))
    all_digest = sha256_bytes(canonical_bytes(LINKED_ROWS))
    if own_digest != OWN_ROW_SHA256 or all_digest != LINKED_ROWS_SHA256:
        raise ReferenceError("linked_row_identity_mismatch")
    return {
        "projection": own,
        "projection_sha256": own_digest,
        "linked_rows": LINKED_ROWS,
        "linked_rows_sha256": all_digest,
        "gating": "stable_identity_only",
        "mutable_board_hash_used": False,
        "mutable_board_path": "audio-benchmark-platform/plan/swarm/TASKS.json",
    }


def probe_absence() -> dict[str, Any]:
    tokens = ("zipenhancer", "zip_enhancer", "zip-enhancer")
    roots = (
        "third_party",
        "adapters",
        "models",
        "assets",
        "runtime",
        "weights",
        "data/checkouts",
        "data/models",
        "data/audio",
    )
    found: list[str] = []
    for rel in roots:
        root = WORKTREE / rel
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if any(token in path.name.lower() for token in tokens):
                found.append(path.relative_to(WORKTREE).as_posix())
    actual_files = sorted(p.name for p in HERE.iterdir() if p.is_file())
    unexpected = sorted(set(actual_files) - set(ALLOWED_FILES))
    return {
        "probe_tokens": list(tokens),
        "in_repo_roots": list(roots),
        "in_repo_matches": sorted(set(found)),
        "all_in_repo_assets_absent": not found,
        "package_file_names": sorted(ALLOWED_FILES),
        "unexpected_package_files": unexpected,
        "model_import_attempted": False,
        "model_load_attempted": False,
        "audio_read_attempted": False,
        "download_attempted": False,
        "runtime_execution_attempted": False,
    }


def build_contract() -> dict[str, Any]:
    return {
        "schema_id": CONTRACT_SCHEMA_ID,
        "contract_id": CONTRACT_ID,
        "task": TASK,
        "component": COMPONENT,
        "title": TITLE,
        "mode": MODE,
        "profile": PROFILE,
        "decision": DECISION,
        "status": STATUS,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "task_prefix": TASK_PREFIX,
        "qualification": {
            "status": QUALIFICATION_STATUS,
            "qualified": False,
            "not_qualified": True,
            "proposal_only": True,
            "readiness": "incomplete",
            "model_execution": False,
            "quality_result": False,
            "benchmark_claim": False,
            "device_timing_claim": False,
            "listening_claim": False,
            "release_claim": False,
        },
        "boundary": BOUNDARY,
        "linked_row_identity": linked_row_identity(),
        "recorded_source_pins": RECORDED_SOURCE_PINS,
        "recorded_source_pin_policy": (
            "provenance_only; digests computed from bytes present at generation time; the "
            "clean-checkout verifier does not resolve these external workspace paths"
        ),
        "boundary_pins": BOUNDARY_PINS,
        "enhancement_profile": {
            "name": "Enhancement",
            "required_phrases": ENHANCEMENT_PROFILE_PHRASES,
            "all_blocked": True,
            "note": (
                "No admitted ZipEnhancer-S runtime/model/cohort exists here, so all paired, "
                "preservation, invalid-output and timing requirements are blocked."
            ),
        },
        "required_artifacts": REQUIRED_ARTIFACTS,
        "exact_blockers": EXACT_BLOCKERS,
        "exact_external_blocker": EXACT_EXTERNAL_BLOCKER,
        "reopen_condition": REOPEN_CONDITION,
        "release_gates": RELEASE_GATES,
        "non_claims": NON_CLAIMS,
    }


def report_digest(report: dict[str, Any]) -> str:
    body = {key: value for key, value in report.items() if key != "report_sha256"}
    return sha256_bytes(canonical_bytes(body))


def build_report() -> dict[str, Any]:
    contract = build_contract()
    report = dict(contract)
    report["contract_sha256"] = sha256_bytes(canonical_bytes(contract))
    report["component_id"] = COMPONENT
    report["absence_summary"] = probe_absence()
    report["all_release_gates_blocked"] = all(
        gate["status"] == "blocked" and gate["qualifies"] is False for gate in RELEASE_GATES
    )
    report["commands"] = [
        "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 docs/task-evidence/zipenhancer-s/run.py --all",
        "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 -m unittest -v docs/task-evidence/zipenhancer-s/test_reference.py",
        "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3 docs/task-evidence/zipenhancer-s/verify.py",
    ]
    report["report_sha256"] = report_digest(report)
    return report


def sources_manifest() -> str:
    names = sorted(
        p.name
        for p in HERE.iterdir()
        if p.is_file() and p.name != "SOURCES.sha256" and p.name in ALLOWED_FILES
    )
    if names != sorted(set(ALLOWED_FILES) - {"SOURCES.sha256"}):
        raise ReferenceError("package_file_set_mismatch")
    rows = [(name, sha256_file(HERE / name)) for name in names]
    return "".join(f"{digest}  {name}\n" for name, digest in rows)


def generated_files() -> Iterable[str]:
    return ("contract.json", "report.json", "report.json.sha256", "SOURCES.sha256")
