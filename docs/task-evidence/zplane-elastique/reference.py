# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic, fail-closed DEFER evidence for SDK-ZPLANE-ELASTIQUE.

Standard library only. This package documents the zplane ELASTIQUE vendor
boundary and records why no isolated adapter was prototyped: the official
pages offer negotiated licensing and documentation, not a public runtime, and
no user-supplied licensed SDK/runtime is present in the assigned worktree.

Nothing here downloads, vendors, links, registers, or executes a vendor
artifact. Source-reported vendor and research claims are labeled and are never
promoted to measured results. The board is never hashed or read at runtime;
only a stable, embedded linked-row projection is used.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

TASK = "SDK-ZPLANE-ELASTIQUE"
COMPONENT = "zplane-elastique"
TITLE = "zplane elastique"
REPOSITORY = "audio-sdk"
MODE = "external-adapter"
PROFILE = "rate/external-adapter"
ACCEPTANCE_PROFILE = "rate"
BOUNDARY_PROFILE = "external"
STATUS = "incomplete"
DECISION = "DEFER"
QUALIFICATION_STATUS = "not_qualified"
BRANCH = "swarm/SDK-ZPLANE-ELASTIQUE"
BASE_COMMIT = "b76f0788c22a613b60f11d2084f9dc979aaccb04"
WRITE_SCOPE = "docs/task-evidence/zplane-elastique/ only"
TASK_PREFIX = "docs/task-evidence/zplane-elastique/"
CONTRACT_ID = "audio-sdk/zplane-elastique-blocker/0.1"
REPORT_SCHEMA = "audio-sdk/zplane-elastique-report/0.1"
VENDOR_TERMS_VERIFIED_ON = "2026-11-29"

HERE = Path(__file__).resolve().parent
WORKTREE = HERE.parents[2]

# Stable linked-row fields copied from the task row. Mutable fields such as
# status, owner, claim, review, handoff, blocked_reason and dispatch_priority
# are deliberately excluded. The mutable TASKS.json is never hashed here.
LINKED_ROW = {
    "id": TASK,
    "title": TITLE,
    "repository": REPOSITORY,
    "mode": MODE,
    "component": COMPONENT,
    "depends_on": ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE"],
    "evidence": ["cpp-library/pipeline-validation/playback-speed-candidates.md"],
    "deliverable": (
        "Document the vendor boundary. Prototype an isolated adapter only if "
        "an approved public or user-supplied runtime is available."
    ),
    "acceptance": (
        "Apply the rate acceptance profile; record exact scope, evidence, "
        "failure/control results, and remaining release gates. Verify vendor "
        "terms and clean integration before any distribution; keep "
        "source-reported scores labeled."
    ),
    "write_scope": [
        "SDK provider, tool or evidence directory for zplane-elastique and its own fixtures"
    ],
}

DEPENDENCIES = [
    {
        "id": "SDK-FND-AUDIT",
        "title": "Public provider intake and asset boundary",
        "repository": "audio-sdk",
        "mode": "foundation",
        "depends_on": [],
    },
    {
        "id": "SDK-FND-EVIDENCE",
        "title": "Task-matched conformance and reproducible benchmark evidence",
        "repository": "audio-sdk",
        "mode": "foundation",
        "depends_on": [],
    },
]

BOUNDARY_PIN_PATHS = (
    "CONTRACTS.md",
    "api/include/audio_sdk/provider_v0.h",
    "api/include/audio_sdk/session_v0.h",
    "docs/provider-intake.md",
    "scripts/ci.py",
    "CMakeLists.txt",
    ".github/workflows/ci.yml",
    "REUSE.toml",
)

WORKTREE_PROBES = (
    "third_party/zplane",
    "third_party/zplane-elastique",
    "third_party/ElastiqueSDK",
    "third_party/elastique",
    "deps/zplane",
    "deps/elastique",
    "adapters/zplane-elastique",
    "docs/task-evidence/zplane-elastique/runtime",
    "docs/task-evidence/zplane-elastique/vendor",
    "docs/task-evidence/zplane-elastique/assets",
    "build/check-env/lib/python3.12/site-packages/zplane",
    "build/check-env/lib/python3.12/site-packages/elastique",
    "build/check-env/lib/python3.12/site-packages/elastique3",
)

ENVIRONMENT_PROBES = (
    "ZPLANE_ELASTIQUE_SDK",
    "ZPLANE_ELASTIQUE_LICENSE",
    "ELASTIQUE_SDK_ROOT",
)

NON_CLAIMS = [
    "No ELASTIQUE SDK, source, static library, header, license key, vendor binary, or documentation snapshot is downloaded, vendored, linked, registered, or executed.",
    "No adapter was prototyped and no provider table, descriptor, registry entry, default provider, or public API/ABI was changed.",
    "Installed v0 remains 16 kHz, mono, float32, 160 samples per call; no shared CMake, CI, board, handoff, ruleset, or main-branch change is made.",
    "No real audio, corpus, matched reference, device timing, pacing, listening, benchmark, quality, or release result is produced or claimed.",
    "Vendor and research statements are source-reported context only and are never promoted to measured scores.",
    "No network access is required by run.py, verify.py, or the tests; absent artifacts are not fabricated.",
]

RELEASE_GATES = [
    (
        "RG-01",
        "Rights-cleared exact ELASTIQUE runtime provenance",
        "Supply an exact immutable ELASTIQUE SDK/runtime version, package digest, platform, and license record from an approved user-supplied source or procurement.",
    ),
    (
        "RG-02",
        "Vendor terms and redistribution review",
        "Record reviewed written commercial/server/in-house/academic terms, evaluation limits, attribution, redistribution, export, and patent constraints for the intended use.",
    ),
    (
        "RG-03",
        "Pinned runtime and format boundary",
        "Pin the exact runtime/build and resolve the vendor's 32-384 kHz supported range against installed v0's 16 kHz through a versioned interface only.",
    ),
    (
        "RG-04",
        "Versioned optional adapter boundary",
        "Define and review an optional adapter that leaves installed v0, public API/ABI, provider registry, defaults, shared CMake, and CI unchanged.",
    ),
    (
        "RG-05",
        "Rate-profile deterministic controls",
        "Run 1x and changed-rate source/output mapping, duration, pitch, transient, music/silence, rebuffer, drift, final partial window, and nonfinite/invalid controls on pinned synthetic inputs.",
    ),
    (
        "RG-06",
        "Matched corpus and separately labeled quality evidence",
        "Provide rights-cleared matched cohorts, authorized listening or labeled screens, and keep vendor/source-reported scores separately labeled rather than measured.",
    ),
    (
        "RG-07",
        "Target-device timing and availability",
        "Measure paced target-device playback with buffer fill/flush, deadlines, CPU, memory, underruns, drift, and availability telemetry for the exact runtime.",
    ),
    (
        "RG-08",
        "Independent review and release approval",
        "Obtain exact-head independent review, hosted CI, and explicit release approval; missing or adverse results remain non-qualifying.",
    ),
]

PRIMARY_BLOCKER_SUMMARY = (
    "No approved public or user-supplied zplane ELASTIQUE runtime, SDK package, or license is present. "
    "Official zplane pages describe negotiated licensing models and SDK contents for licensees, offer documentation PDFs rather than a public runtime, "
    "and do not grant redistribution rights for this project. The assigned worktree contains no vendor library, header, license key, or adapter runtime."
)

REOPEN_CONDITION = (
    "Reopen only when an exact immutable, rights-cleared ELASTIQUE SDK/runtime version and written license terms are supplied by the user or obtained under approved procurement; "
    "then define the versioned optional boundary, run the rate and external profile controls with separately labeled source-reported scores, and complete independent exact-head review and hosted CI."
)

BLOCKERS = [
    ("BLK-01", "RG-01/RG-02", PRIMARY_BLOCKER_SUMMARY),
    ("BLK-02", "RG-03", "Vendor documents 32-384 kHz support while installed v0 is fixed at 16 kHz; no reviewed versioned rate boundary exists."),
    ("BLK-03", "RG-05", "No deterministic Rate-profile execution, source/output mapping, pitch/transient, drift, or invalid-input control exists for ELASTIQUE."),
    ("BLK-04", "RG-06", "No rights-cleared matched corpus, authorized listening, or labeled quality screen exists; no vendor score is accepted as measured evidence."),
    ("BLK-05", "RG-07", "No target-device pacing, deadline, CPU/memory, underrun, or availability measurement exists."),
    ("BLK-06", "RG-08", "No exact-head independent review, hosted CI, or explicit release approval exists for an ELASTIQUE adapter."),
]

VENDOR_SOURCES = [
    {
        "id": "VT-01",
        "url": "https://licensing.zplane.de/licensing",
        "title": "zplane Licensing",
        "verified_on": VENDOR_TERMS_VERIFIED_ON,
        "source_reported_statements": [
            "zplane's audio technologies are available for licensing with ready-to-use SDK packages.",
            "Licensing models are Commercial, Server, In-House, and Academic; the In-House and Academic descriptions say not for distribution.",
            "The licensing fee is calculated according to the agreed model and product nature; the page asks interested parties to contact zplane.",
            "SDK packages contain static libraries, C/C++ header files, example source code, and documentation.",
            "All zplane licensing products come with a three-week product evaluation period.",
        ],
    },
    {
        "id": "VT-02",
        "url": "https://licensing.zplane.de/technology/elastique",
        "title": "ELASTIQUE SDK product page",
        "verified_on": VENDOR_TERMS_VERIFIED_ON,
        "source_reported_statements": [
            "ELASTIQUE PRO, ELASTIQUE EFFICIENT, and ELASTIQUE TUNE are described as real-time time-stretching and pitch-shifting engines.",
            "The download section links SDK documentation PDFs, not an executable or source runtime.",
            "The product table lists supported samplerates as 32 kHz to 384 kHz.",
        ],
    },
    {
        "id": "VT-03",
        "url": "https://products.zplane.de/uploads/Documents/zplane_EULA.pdf",
        "title": "Public zplane end-user EULA (context only; not the negotiated SDK agreement)",
        "verified_on": VENDOR_TERMS_VERIFIED_ON,
        "source_reported_statements": [
            "The consumer EULA says users may not distribute copies of the software or documentation and may not sublicense.",
            "This EULA is public context only; the exact SDK agreement for this project is not available here.",
        ],
    },
]

RATE_PROFILE_APPLICATION = [
    ("RP-01", "Source/output mapping at 1x and changed rate", "blocked", "No ELASTIQUE runtime is available to process a source mapping probe."),
    ("RP-02", "Duration, pitch, transient, music, silence, unfamiliar speech", "blocked", "No runtime and no matched or synthetic scored cohort exist."),
    ("RP-03", "Rebuffer, drift, and final partial window", "blocked", "No paced execution or frame-geometry evidence exists."),
    ("RP-04", "Pause/filler decisions tied to source timestamps", "blocked", "No policy or timestamped trace exists for a vendor adapter."),
    ("RP-05", "Buffering, validity, nonfinite and state/reset controls", "blocked", "No versioned adapter boundary or deterministic control run exists."),
]

EXTERNAL_PROFILE_APPLICATION = [
    ("EP-01", "Allowed access and exact candidate data", "documented", "Public vendor pages and the pinned research note only; no vendor data or SDK package is present."),
    ("EP-02", "Separate local runtime, vendor-output scoring, vendor claim", "blocked", "No local runtime and no vendor output exist; vendor claims are labeled source-reported."),
    ("EP-03", "Fallback and disclosure without licensed runtime", "documented", "This DEFER package is the disclosure; there is no automatic fallback or default provider."),
    ("EP-04", "Clean integration and distribution review", "blocked", "No reviewed SDK agreement or versioned adapter integration exists."),
]


class ReferenceError(ValueError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def canonical_bytes(obj: Any) -> bytes:
    return (canonical_json(obj) + "\n").encode("utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _reject_const(value: str) -> Any:
    raise ReferenceError("nonfinite_constant:" + value)


def _reject_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ReferenceError("duplicate_key:" + key)
        result[key] = value
    return result


def _walk_no_float(value: Any) -> None:
    if isinstance(value, float):
        raise ReferenceError("float_not_allowed")
    if isinstance(value, dict):
        for item in value.values():
            _walk_no_float(item)
    elif isinstance(value, list):
        for item in value:
            _walk_no_float(item)


def loads_strict(text: str) -> Any:
    if text.startswith("\ufeff"):
        raise ReferenceError("bom_not_allowed")
    decoder = json.JSONDecoder(parse_constant=_reject_const, object_pairs_hook=_reject_duplicates)
    obj, end = decoder.raw_decode(text)
    if text[end:].strip():
        raise ReferenceError("trailing_data")
    _walk_no_float(obj)
    return obj


def load_strict_json(path: Path) -> Any:
    try:
        return loads_strict(path.read_text(encoding="utf-8"))
    except ReferenceError as exc:
        raise ReferenceError(str(exc) + ":" + path.as_posix()) from exc


def resolve_worktree(rel_path: str) -> Path:
    return (WORKTREE / rel_path).resolve()


def workspace_probes() -> list[dict[str, Any]]:
    return [
        {"path": rel, "root": "worktree", "exists": resolve_worktree(rel).exists()}
        for rel in WORKTREE_PROBES
    ]


def environment_probes() -> list[dict[str, Any]]:
    return [
        {"name": name, "set": bool(os.environ.get(name))}
        for name in ENVIRONMENT_PROBES
    ]


def actual_boundary_pins() -> dict[str, str]:
    return {rel: sha256_file(resolve_worktree(rel)) for rel in BOUNDARY_PIN_PATHS}


def release_gates() -> list[dict[str, Any]]:
    return [
        {"id": gid, "title": title, "status": "blocked", "qualifies": False, "reopen_condition": reopen}
        for gid, title, reopen in RELEASE_GATES
    ]


def blockers() -> list[dict[str, Any]]:
    return [
        {"id": bid, "gate": gate, "status": "open", "qualifies": False, "summary": summary}
        for bid, gate, summary in BLOCKERS
    ]


def linked_row_identity() -> dict[str, Any]:
    return {
        "task": TASK,
        "source": "audio-benchmark-platform/plan/swarm/TASKS.json linked row (stable fields embedded)",
        "stable_fields": list(LINKED_ROW.keys()),
        "projection": dict(LINKED_ROW),
        "projection_sha256": sha256_bytes(canonical_bytes(LINKED_ROW).rstrip(b"\n")),
        "mutable_board_hash_used": False,
        "board_read_at_runtime": False,
    }


def boundary() -> dict[str, Any]:
    return {
        "installed_v0_unchanged": True,
        "installed_v0_format": {
            "sample_rate_hz": 16000,
            "channels": 1,
            "sample_type": "float32",
            "frame_samples": 160,
        },
        "public_api_abi_unchanged": True,
        "public_api_abi_changed": False,
        "no_provider_registration_or_default": True,
        "provider_registered": False,
        "provider_default": False,
        "no_shared_cmake_ci_board_handoff_change": True,
        "no_benchmark_release_listening_claim": True,
        "versioned_interface_only": True,
        "runtime_executed": False,
        "vendor_code_vendored": False,
        "vendor_binary_present": False,
        "adapter_prototype_present": False,
        "files_changed_outside_task_dir": False,
    }


def vendor_terms() -> dict[str, Any]:
    return {
        "verified_on": VENDOR_TERMS_VERIFIED_ON,
        "verification_kind": "public_vendor_pages_read_only",
        "network_required_by_package_verifier": False,
        "sources": VENDOR_SOURCES,
        "licensing_models": ["Commercial", "Server", "In-House", "Academic"],
        "public_runtime_download_available": False,
        "public_source_available": False,
        "redistribution_rights_confirmed": False,
        "exact_sdk_agreement_present": False,
        "license_key_present": False,
        "claims_are_source_reported": True,
        "format_boundary_note": (
            "The vendor product page lists 32 kHz to 384 kHz support; installed v0 is fixed at 16 kHz, "
            "so any future integration needs a versioned rate boundary rather than a v0 behavior change."
        ),
    }


def source_reported_evidence() -> dict[str, Any]:
    return {
        "measured_scores_present": False,
        "vendor_output_scored": False,
        "source_reported_label": "source_reported_not_measured",
        "vendor_claims": [
            "Vendor states ELASTIQUE PRO/EFFICIENT/TUNE run in real time and lists 32-384 kHz support.",
            "Vendor states SDK packages contain static libraries, headers, example source, and documentation for licensees.",
        ],
        "pinned_research": {
            "path": "cpp-library/pipeline-validation/playback-speed-candidates.md",
            "section": "3.7 zplane elastique",
            "finding": "Commercial SDK, terms via licensing, typically NDA and per-product fee; no public source; product claims verified from vendor page on 2026-11-04; pricing and terms not verified.",
            "scope": "source-reported research note, not a local run or measured score",
        },
    }


def prototype_decision() -> dict[str, Any]:
    return {
        "attempted": False,
        "isolated_adapter_files_present": False,
        "registered": False,
        "reason": "No approved public runtime and no user-supplied licensed runtime, SDK package, or terms are available in the assigned worktree.",
        "condition": REOPEN_CONDITION,
    }


def common_fields() -> dict[str, Any]:
    return {
        "schema": CONTRACT_ID,
        "task": TASK,
        "component": COMPONENT,
        "title": TITLE,
        "repository": REPOSITORY,
        "mode": MODE,
        "profile": PROFILE,
        "acceptance_profile": ACCEPTANCE_PROFILE,
        "boundary_profile": BOUNDARY_PROFILE,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "write_scope": WRITE_SCOPE,
        "status": STATUS,
        "decision": DECISION,
        "qualification": {
            "status": QUALIFICATION_STATUS,
            "qualified": False,
            "not_qualified": True,
        },
        "proposal_only": True,
        "incomplete": True,
        "linked_row_identity": linked_row_identity(),
        "dependencies": [dict(row) for row in DEPENDENCIES],
        "boundary": boundary(),
        "vendor_terms": vendor_terms(),
        "source_reported_evidence": source_reported_evidence(),
        "prototype": prototype_decision(),
        "release_gates": release_gates(),
        "blockers": blockers(),
        "primary_blocker": {
            "id": "BLK-01",
            "status": "open",
            "qualifies": False,
            "summary": PRIMARY_BLOCKER_SUMMARY,
        },
        "reopen_condition": REOPEN_CONDITION,
        "non_claims": list(NON_CLAIMS),
    }


def build_contract() -> dict[str, Any]:
    contract = common_fields()
    contract["schema"] = CONTRACT_ID
    contract["absence_probes"] = workspace_probes()
    contract["environment_probes"] = environment_probes()
    contract["boundary_pins"] = actual_boundary_pins()
    contract["rate_profile_application"] = [
        {"id": rid, "item": item, "status": status, "evidence": evidence}
        for rid, item, status, evidence in RATE_PROFILE_APPLICATION
    ]
    contract["external_profile_application"] = [
        {"id": eid, "item": item, "status": status, "evidence": evidence}
        for eid, item, status, evidence in EXTERNAL_PROFILE_APPLICATION
    ]
    return contract


def build_report() -> dict[str, Any]:
    contract = build_contract()
    report = common_fields()
    report["schema"] = REPORT_SCHEMA
    report["absence_summary"] = _absence_summary(contract["absence_probes"], contract["environment_probes"])
    report["boundary_pins"] = contract["boundary_pins"]
    report["rate_profile_application"] = contract["rate_profile_application"]
    report["external_profile_application"] = contract["external_profile_application"]
    report["evidence"] = {
        "runtime_present": False,
        "licensed_source_present": False,
        "vendor_binary_present": False,
        "license_key_present": False,
        "deterministic_rate_result_present": False,
        "real_corpus_present": False,
        "device_timing_present": False,
        "listening_result_present": False,
        "measured_score_present": False,
        "source_reported_material_present": True,
        "qualification_blocks": "All qualification gates are blocked; no partial or synthetic result is promoted.",
    }
    report["qualification"]["reason"] = (
        "No approved public or user-supplied ELASTIQUE runtime or license is present; "
        "vendor terms require negotiated licensing; no rate, external, device, or listening evidence exists."
    )
    return report


def _absence_summary(probes: list[dict[str, Any]], env_probes: list[dict[str, Any]]) -> dict[str, Any]:
    present = [p for p in probes if p["exists"]]
    set_env = [p for p in env_probes if p["set"]]
    return {
        "probe_count": len(probes),
        "present_count": len(present),
        "all_absent": len(present) == 0,
        "present_paths": [p["path"] for p in present],
        "probes": probes,
        "environment_probe_count": len(env_probes),
        "environment_set_count": len(set_env),
        "environment_probes": env_probes,
        "no_supplied_runtime": len(present) == 0 and len(set_env) == 0,
    }


def report_digest(report: dict[str, Any] | None = None) -> str:
    obj = report if report is not None else build_report()
    return sha256_bytes(canonical_bytes(obj))


def sources_manifest() -> str:
    lines: list[str] = []
    for path in sorted(HERE.iterdir(), key=lambda p: p.name):
        if path.is_file() and path.name != "SOURCES.sha256":
            lines.append(f"{sha256_file(path)}  {path.name}")
    for rel, digest in sorted(actual_boundary_pins().items()):
        lines.append(f"{digest}  boundary:{rel}")
    return "\n".join(lines) + "\n"
