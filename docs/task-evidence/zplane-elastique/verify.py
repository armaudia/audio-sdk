# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Read-only verifier for SDK-ZPLANE-ELASTIQUE DEFER evidence.

Self-contained: reads only this package and the pinned source files inside the
same checkout. It never reads the mutable board, never uses the network, and
never depends on the surrounding workspace directory layout.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import reference  # noqa: E402
import run  # noqa: E402


def fail(message: str) -> None:
    print("FAIL: " + message)
    raise SystemExit(1)


def check_boundary_pins() -> None:
    actual = reference.actual_boundary_pins()
    for rel, expected in actual.items():
        path = reference.resolve_worktree(rel)
        if not path.is_file():
            fail("missing_boundary_pin:" + rel)
        if expected != reference.sha256_file(path):
            fail("boundary_pin_mismatch:" + rel)


def check_json() -> tuple[dict, dict]:
    contract = reference.load_strict_json(HERE / "contract.json")
    report = reference.load_strict_json(HERE / "report.json")
    expected_contract = reference.build_contract()
    expected_report = reference.build_report()
    if contract != expected_contract:
        fail("contract_not_canonical_or_stale")
    if report != expected_report:
        fail("report_not_canonical_or_stale")
    if (HERE / "contract.json").read_bytes() != reference.canonical_bytes(contract):
        fail("contract_bytes_not_canonical")
    if (HERE / "report.json").read_bytes() != reference.canonical_bytes(report):
        fail("report_bytes_not_canonical")
    return contract, report


def check_report_digest(report: dict) -> str:
    expected = reference.report_digest(report)
    sidecar = (HERE / "report.json.sha256").read_text(encoding="utf-8").strip()
    if sidecar != expected + "  report.json":
        fail("report_sha256_mismatch")
    return expected


def check_sources() -> None:
    expected = reference.sources_manifest()
    got = (HERE / "SOURCES.sha256").read_text(encoding="utf-8")
    if got != expected:
        fail("sources_manifest_mismatch")
    actual_boundary = reference.actual_boundary_pins()
    for line in got.splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        if name.startswith("boundary:"):
            rel = name.split(":", 1)[1]
            if actual_boundary.get(rel) != digest:
                fail("sources_boundary_mismatch:" + rel)
            continue
        path = HERE / name
        if not path.is_file():
            fail("sources_missing_file:" + name)
        if reference.sha256_file(path) != digest:
            fail("sources_digest_mismatch:" + name)


def check_policy(contract: dict, report: dict) -> None:
    if contract.get("task") != reference.TASK or report.get("task") != reference.TASK:
        fail("task_id_mismatch")
    if contract.get("component") != reference.COMPONENT or report.get("component") != reference.COMPONENT:
        fail("component_mismatch")
    if contract.get("branch") != reference.BRANCH or report.get("branch") != reference.BRANCH:
        fail("branch_mismatch")
    if contract.get("base_commit") != reference.BASE_COMMIT or report.get("base_commit") != reference.BASE_COMMIT:
        fail("base_commit_mismatch")
    if contract.get("profile") != reference.PROFILE or report.get("profile") != reference.PROFILE:
        fail("profile_mismatch")
    if contract.get("decision") != "DEFER" or report.get("decision") != "DEFER":
        fail("decision_not_defer")
    if contract.get("status") != "incomplete" or report.get("status") != "incomplete":
        fail("status_not_incomplete")
    for obj_name, obj in (("contract", contract), ("report", report)):
        qualification = obj.get("qualification", {})
        if qualification.get("status") != "not_qualified":
            fail(obj_name + "_qualification_not_not_qualified")
        if qualification.get("qualified") is not False or qualification.get("not_qualified") is not True:
            fail(obj_name + "_qualification_claim")
        if obj.get("proposal_only") is not True or obj.get("incomplete") is not True:
            fail(obj_name + "_proposal_flag_missing")

    gates = report.get("release_gates", [])
    if len(gates) != 8:
        fail("release_gate_count")
    if gates != contract.get("release_gates"):
        fail("release_gate_mismatch")
    for gate in gates:
        if gate.get("status") != "blocked" or gate.get("qualifies") is not False:
            fail("release_gate_not_blocked:" + str(gate.get("id")))
        if not gate.get("reopen_condition"):
            fail("release_gate_missing_reopen:" + str(gate.get("id")))

    boundary = contract.get("boundary", {})
    required_boundary = {
        "installed_v0_unchanged": True,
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
    for key, value in required_boundary.items():
        if boundary.get(key) is not value:
            fail("boundary_field_mismatch:" + key)

    if contract.get("prototype", {}).get("attempted") is not False:
        fail("prototype_attempted")
    if contract.get("prototype", {}).get("isolated_adapter_files_present") is not False:
        fail("prototype_files_present")
    if contract.get("vendor_terms", {}).get("claims_are_source_reported") is not True:
        fail("vendor_terms_not_labeled")
    if contract.get("vendor_terms", {}).get("exact_sdk_agreement_present") is not False:
        fail("sdk_agreement_claimed")
    if contract.get("vendor_terms", {}).get("public_runtime_download_available") is not False:
        fail("public_runtime_claimed")
    source_reported = contract.get("source_reported_evidence", {})
    if source_reported.get("measured_scores_present") is not False:
        fail("measured_score_claimed")
    if source_reported.get("vendor_output_scored") is not False:
        fail("vendor_output_scored_claimed")
    if report.get("evidence", {}).get("measured_score_present") is not False:
        fail("report_measured_score_claimed")

    identity = contract.get("linked_row_identity", {})
    if identity.get("mutable_board_hash_used") is not False or identity.get("board_read_at_runtime") is not False:
        fail("mutable_board_dependency")
    projection = identity.get("projection", {})
    for forbidden in ("status", "owner", "claim", "review", "handoff", "blocked_reason", "dispatch_priority"):
        if forbidden in projection:
            fail("unstable_board_field:" + forbidden)
    if identity.get("projection_sha256") != reference.sha256_bytes(reference.canonical_bytes(projection).rstrip(b"\n")):
        fail("linked_row_projection_digest")

    absence = report.get("absence_summary", {})
    if absence.get("all_absent") is not True or absence.get("present_count") != 0:
        fail("absence_probe_present")
    if absence.get("no_supplied_runtime") is not True:
        fail("supplied_runtime_detected")
    if len(report.get("release_gates", [])) != 8:
        fail("report_gate_count")
    if contract.get("primary_blocker", {}).get("summary") != reference.PRIMARY_BLOCKER_SUMMARY:
        fail("primary_blocker_mismatch")
    if contract.get("reopen_condition") != reference.REOPEN_CONDITION:
        fail("reopen_condition_mismatch")


def check_scope() -> None:
    root = reference.WORKTREE
    try:
        out = subprocess.check_output(["git", "-C", str(root), "status", "--porcelain"], text=True)
    except Exception as exc:
        fail("git_status_failed:" + str(exc))
    for line in out.splitlines():
        path = line[3:] if len(line) > 3 else ""
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        if not path:
            continue
        if not path.startswith(reference.TASK_PREFIX):
            fail("out_of_scope_change:" + path)


def check_three_regens() -> None:
    before = tuple((HERE / name).read_bytes() for name in run.TARGETS)
    for _ in range(3):
        code = run.main(["all"])
        if code != 0:
            fail("regen_failed")
        after = tuple((HERE / name).read_bytes() for name in run.TARGETS)
        if after != before:
            fail("regen_not_byte_identical")


def main() -> int:
    check_boundary_pins()
    contract, report = check_json()
    digest = check_report_digest(report)
    check_sources()
    check_policy(contract, report)
    check_scope()
    check_three_regens()
    print(
        "PASS verify.py decision=DEFER status=incomplete qualification=not_qualified "
        f"gates=8 blocked=8 runtime=absent report_sha256={digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
