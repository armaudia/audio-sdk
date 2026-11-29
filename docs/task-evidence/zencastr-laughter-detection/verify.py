# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Read-only verifier for the Zencastr laughter-detection feasibility package.

Checks source/boundary pins, absence probes, canonical report bytes and digest,
eight blocked gates, explicit scope/boundary, licensing, task-local git scope
and three fresh byte-identical regenerations. Writes only to a temp directory.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import run  # noqa: E402

WORKSPACE = reference.try_find_workspace()
SDK_ROOT = reference.WORKTREE
CONTRACT = HERE / "contract.json"
REPORT = HERE / "report.json"
SIDECAR = HERE / "report.json.sha256"
PINS = HERE / "SOURCES.sha256"
SOURCE_LINE = re.compile(r"^([0-9a-f]{64})  (local|source|worktree):(.+)$")

# REUSE-IgnoreStart
SPDX_LICENSE = "SPDX-License-Identifier: Apache-2.0"
SPDX_COPYRIGHT = "SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes"
# REUSE-IgnoreEnd

SIDECARS = (
    "SOURCES.sha256.license",
    "contract.json.license",
    "report.json.license",
    "report.json.sha256.license",
)
FORBIDDEN_SUFFIXES = {
    ".a", ".bin", ".dll", ".dylib", ".exe", ".flac", ".joblib", ".lib",
    ".m4a", ".model", ".mp3", ".mp4", ".npz", ".o", ".onnx", ".opus",
    ".pt", ".pth", ".pyc", ".safetensors", ".so", ".wav", ".weights",
    ".zip", ".wasm", ".TextGrid",
}


def _check(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def check_profile_source(errors: list[str]) -> None:
    """Check recorded profile identity; recheck the source row when reachable."""
    _check(errors, reference.PROFILE == "rate", "profile_constant_mismatch")
    _check(errors, reference.PROFILE_LABEL == "Rate", "profile_label_mismatch")
    _check(errors, reference.MODE == "feasibility", "mode_mismatch")
    if WORKSPACE is None:
        return
    path = WORKSPACE / "audio-benchmark-platform/plan/swarm/VERIFICATION.md"
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith("| Rate |")]
    _check(errors, len(rows) == 1, "rate_profile_row_not_unique")
    if rows:
        for phrase in ("Measure source/output mapping, duration",
                       "pitch, transient audibility", "playback buffering",
                       "1×, rate changes", "music, silence", "rebuffer, drift",
                       "final partial window", "source timestamps",
                       "speech preservation"):
            _check(errors, phrase in rows[0], "profile_phrase_missing:" + phrase)


def check_pins(errors: list[str]) -> int:
    """Verify all reachable pins; absence of an external workspace is not a failure."""
    checked = 0
    for pins, root, label in (
            (reference.BOUNDARY_PINS, SDK_ROOT, "worktree"),
            *(((reference.SOURCE_PINS, WORKSPACE, "source"),) if WORKSPACE else ())):
        for relative, expected in sorted(pins.items()):
            path = root / relative
            if not path.is_file():
                continue
            actual = reference.sha256_file(path)
            _check(errors, actual == expected, label + "_pin_mismatch:" + relative)
            checked += 1
    if WORKSPACE is not None:
        for relative, needles in reference.DOC_ANCHORS.items():
            path = WORKSPACE / relative
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                for needle in needles:
                    _check(errors, needle in text, "source_anchor_missing:" + relative)
    for relative, needles in reference.WORKTREE_ANCHORS.items():
        path = SDK_ROOT / relative
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            for needle in needles:
                _check(errors, needle in text, "worktree_anchor_missing:" + relative)
    return checked


def check_absence(errors: list[str]) -> dict[str, Any]:
    """Check the frozen absence record, with an optional live recheck."""
    probes, external, summary = reference.recorded_absence()
    _check(errors, summary["all_probes_absent"] is True, "absence_probes_not_all_absent")
    _check(errors, summary["present_count"] == 0, "an_absence_probe_is_present")
    _check(errors, summary["recursive_workspace_walk"] is False, "recursive_walk_claimed")
    _check(errors, summary["model_executed"] is False, "model_execution_claimed")
    _check(errors, summary["audio_read"] is False, "audio_read_claimed")
    if WORKSPACE is not None:
        live = reference.absence_probes(WORKSPACE)
        _check(errors, live == probes, "recorded_workspace_probes_stale")
    return summary


def check_contract(errors: list[str]) -> None:
    if not CONTRACT.is_file():
        errors.append("contract_missing")
        return
    try:
        contract = reference.read_strict_json(CONTRACT)
        reference.validate_contract(contract)
    except reference.ReadinessError as exc:
        errors.append("contract_check:" + str(exc))
        return
    _check(errors, CONTRACT.read_bytes() == reference.canonical_bytes(contract),
           "contract_bytes_not_canonical")
    _check(errors, contract["task"] == reference.TASK, "contract_task_mismatch")
    _check(errors, contract["base_commit"] == reference.BASE_COMMIT, "contract_base_mismatch")
    _check(errors, contract["branch"] == reference.BRANCH, "contract_branch_mismatch")
    _check(errors, contract["mode"] == reference.MODE, "contract_mode_mismatch")
    _check(errors, contract["profile"] == reference.PROFILE, "contract_profile_mismatch")
    _check(errors, contract["decision"] == "DEFER", "contract_decision_mismatch")
    _check(errors, len(contract["release_gates"]) == 8, "contract_gate_count")
    _check(errors, all(g["blocked"] is True and g["qualifies"] is False
                       for g in contract["release_gates"]), "contract_gate_not_blocked")
    _check(errors, contract["public_v0_geometry"]["changed"] is False,
           "contract_v0_geometry_changed")
    _check(errors, all(value is True for value in contract["boundary"].values()),
           "contract_boundary_not_closed")


def check_report(errors: list[str]) -> str:
    if not REPORT.is_file() or not SIDECAR.is_file():
        errors.append("report_artifacts_missing")
        return "unavailable"
    raw = REPORT.read_bytes()
    try:
        report = reference.read_strict_json(REPORT)
        reference.validate_report(report)
    except reference.ReadinessError as exc:
        errors.append("report_check:" + str(exc))
        return "unavailable"
    _check(errors, raw == reference.canonical_bytes(report), "report_bytes_not_canonical")
    _check(errors, report["task"] == reference.TASK, "report_task_mismatch")
    _check(errors, report["component"] == reference.COMPONENT_ID, "report_component_mismatch")
    _check(errors, report["base_commit"] == reference.BASE_COMMIT, "report_base_mismatch")
    _check(errors, report["branch"] == reference.BRANCH, "report_branch_mismatch")
    _check(errors, report["decision"] == "DEFER", "report_decision_not_defer")
    _check(errors, report["status"] == "incomplete", "report_status_not_incomplete")
    _check(errors, report["qualification_status"] == "not_qualified", "report_not_qualified")
    _check(errors, report["qualification"]["detection_quality_claim"] is False,
           "detection_quality_claimed")
    _check(errors, report["qualification"]["laugh_false_alarms_on_speech_measured"] is False,
           "false_alarms_claimed_measured")
    gates = report["gates"]
    _check(errors, len(gates) == 8, "report_gate_count")
    _check(errors, [g["id"] for g in gates] == ["RG-%02d" % k for k in range(1, 9)],
           "report_gate_ids_changed")
    _check(errors, all(g["status"] == "blocked" and g["blocked"] is True
                       and g["qualifies"] is False and g["reopen_condition"]
                       for g in gates), "report_gate_not_blocked")
    blockers = report["exact_blockers"]
    _check(errors, len(blockers) == 7, "report_blocker_count")
    _check(errors, all(b["status"] == "open" and b["qualifies"] is False
                       and b["required_action"] for b in blockers),
           "report_blocker_not_open")
    _check(errors, all(row["status"] == "blocked" and row["value"] is None
                       for row in report["quality_outcomes"] + report["rate_profile"]
                       + report["timing"]), "blocked_result_carries_value")
    encoder = report["exact_models"]["event_encoder"]
    _check(errors, encoder["present"] is False and encoder["executed"] is False,
           "exact_encoder_claimed_present")
    _check(errors, encoder["weights_sha256"] is None
           and encoder["onnx_graph_sha256"] is None
           and encoder["source_revision"] is None,
           "exact_encoder_identity_claimed")
    outcomes = {row["id"]: row["outcome"] for row in report["quality_outcomes"]}
    _check(errors, outcomes.get("QUAL-01") == "laugh_false_alarms_on_speech",
           "laugh_false_alarm_row_missing")
    _check(errors, all(row["status"] == "blocked" and row["qualifies"] is False
                       for row in report["quality_outcomes"]), "quality_row_shape")
    _check(errors, report["linked_row_identity"]["linked_rows_sha256"]
           == reference.LINKED_ROW_IDENTITY["linked_rows_sha256"],
           "linked_row_projection_mismatch")
    if WORKSPACE is not None:
        board = WORKSPACE / reference.BOARD_TASK_ROW
        if board.is_file():
            live = reference.board_row_projection(board)
            _check(errors, live["linked_rows"]
                   == report["linked_row_identity"]["linked_rows"],
                   "recorded_linked_rows_stale")
    _check(errors, report["boundary"] == reference.build_contract()["boundary"],
           "report_boundary_mismatch")
    _check(errors, report["scope"] == reference.build_contract()["scope"],
           "report_scope_mismatch")
    digest = reference.sha256_bytes(raw)
    expected_sidecar = (digest + "  report.json\n").encode("ascii")
    _check(errors, SIDECAR.read_bytes() == expected_sidecar, "report_sha256_sidecar_mismatch")
    return digest


def check_sources(errors: list[str]) -> None:
    if not PINS.is_file():
        errors.append("sources_manifest_missing")
        return
    raw = PINS.read_bytes()
    _check(errors, raw == run.sources_bytes(), "sources_manifest_not_byte_identical")
    parsed: list[tuple[str, str]] = []
    for line in raw.decode("ascii").splitlines():
        match = SOURCE_LINE.match(line)
        _check(errors, match is not None, "malformed_sources_line:" + line)
        if match is None:
            continue
        digest, kind, path = match.groups()
        _check(errors, ".." not in Path(path).parts, "traversing_sources_path:" + path)
        parsed.append((kind + ":" + path, digest))
    labels = [label for label, _ in parsed]
    _check(errors, labels == sorted(labels), "sources_not_sorted")
    _check(errors, len(labels) == len(set(labels)), "sources_duplicate_labels")
    _check(errors, "local:SOURCES.sha256" not in labels, "sources_pins_itself")
    expected = {"local:" + name for name in run.LOCAL_FILES}
    _check(errors, set(labels) == expected, "sources_coverage_mismatch")
    for label, digest in parsed:
        kind, path = label.split(":", 1)
        _check(errors, kind == "local", "nonlocal_sources_pin:" + label)
        _check(errors, reference.sha256_file(HERE / path) == digest,
               "sources_digest_mismatch:" + label)


def check_licensing(errors: list[str]) -> None:
    for name in ("README.md", "LICENSES.md", "reference.py", "run.py",
                 "test_reference.py", "verify.py"):
        path = HERE / name
        if not path.is_file():
            errors.append("license_source_missing:" + name)
            continue
        head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:5])
        _check(errors, SPDX_COPYRIGHT in head, "missing_copyright:" + name)
        _check(errors, SPDX_LICENSE in head, "missing_license:" + name)
    for name in SIDECARS:
        path = HERE / name
        if not path.is_file() or path.read_text(encoding="utf-8") != reference.LICENSE_TEXT:
            errors.append("bad_sidecar:" + name)
    for path in HERE.iterdir():
        if path.is_file() and path.suffix in FORBIDDEN_SUFFIXES:
            errors.append("forbidden_asset:" + path.name)


def check_scope(errors: list[str]) -> list[str]:
    changed: list[str] = []
    if (SDK_ROOT / ".git").exists():
        process = subprocess.run(
            ["git", "-C", str(SDK_ROOT), "status", "--porcelain=v1",
             "--untracked-files=all", "-z"],
            capture_output=True, text=True, check=False,
        )
        _check(errors, process.returncode == 0,
               "git_status_failed:" + process.stderr.strip())
        for entry in process.stdout.split("\0"):
            if not entry:
                continue
            path = entry[3:]
            changed.append(path)
            _check(errors, path.startswith(reference.TASK_PREFIX),
                   "out_of_scope_change:" + path)
    allowed = set(run.LOCAL_FILES) | {
        "report.json", "contract.json", "SOURCES.sha256",
    }
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.name not in allowed:
            errors.append("unpinned_task_file:" + path.name)
    return changed


def _prepare_scratch(root: Path, index: int) -> Path:
    """Copy only this package into a directory with no workspace or git at all."""
    scratch = root / ("cold-%d" % index)
    sdk = scratch / "audioml/worktrees/audio-sdk/SDK-ZENCASTR-LAUGHTER-DETECTION"
    target = sdk / reference.TASK_PREFIX.rstrip("/")
    target.mkdir(parents=True)
    for path in sorted(HERE.iterdir()):
        if path.is_file():
            shutil.copyfile(path, target / path.name)
    return target


def check_cold_start(errors: list[str]) -> list[str]:
    committed = tuple(
        (HERE / name).read_bytes()
        for name in ("contract.json", "report.json", "report.json.sha256", "SOURCES.sha256")
    )
    _check(errors, all(committed), "committed_artifacts_missing")
    digests: list[str] = []
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
    with tempfile.TemporaryDirectory(prefix="sdk-zencastr-cold-") as temporary:
        root = Path(temporary)
        for index in range(1, 4):
            target = _prepare_scratch(root, index)
            process = subprocess.run(
                [sys.executable, "run.py", "all"], cwd=target,
                capture_output=True, text=True, env=env,
            )
            _check(errors, process.returncode == 0,
                   "cold_start_%d_failed:%s" % (index, process.stderr.strip()))
            generated = tuple(
                (target / name).read_bytes()
                for name in ("contract.json", "report.json", "report.json.sha256", "SOURCES.sha256")
            )
            _check(errors, generated == committed,
                   "cold_start_%d_bytes_differ" % index)
            digests.append(hashlib.sha256(generated[1]).hexdigest())
    _check(errors, len(digests) == 3 and len(set(digests)) == 1,
           "cold_start_not_byte_identical")
    return digests


def main() -> int:
    errors: list[str] = []
    check_profile_source(errors)
    pins = check_pins(errors)
    summary = check_absence(errors)
    check_contract(errors)
    digest = check_report(errors)
    check_sources(errors)
    check_licensing(errors)
    changed = check_scope(errors)
    digests = check_cold_start(errors)
    if errors:
        for error in errors:
            print("FAIL: " + error)
        print("FAIL pins=%d probes=%d cold_starts=%d changed=%d "
              "failures=%d report_sha256=%s" %
              (pins, summary["probe_count"], len(digests), len(changed),
               len(errors), digest))
        return 1
    print("PASS profile=rate/feasibility pins=%d probes=%d all_absent=true" %
          (pins, summary["probe_count"]))
    print("PASS gates=8/8-blocked blockers=7/7-open decision=DEFER status=incomplete")
    print("PASS no_exact_encoder=no_laugh_false_alarm_value=no_detection_quality_claim")
    print("PASS cold_starts=3/3-byte-identical scope=task-local-only changed=%d" % len(changed))
    print("PASS report_sha256=" + digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
