# SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan
# SPDX-License-Identifier: Apache-2.0
"""Clean-checkout verifier for SDK-ZIPENHANCER-S blocker evidence."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import reference  # noqa: E402
import run  # noqa: E402


def fail(message: str) -> None:
    print("FAIL: " + message)
    raise SystemExit(1)


def check_boundary_pins() -> None:
    for rel, expected in reference.BOUNDARY_PINS.items():
        path = reference.WORKTREE / rel
        if not path.is_file():
            fail("missing_boundary_pin:" + rel)
        got = reference.sha256_file(path)
        if got != expected:
            fail(f"boundary_pin_mismatch:{rel}:{got}")


def check_recorded_source_pins() -> None:
    if len(reference.RECORDED_SOURCE_PINS) != 6:
        fail("recorded_source_pin_count")
    for rel, digest in reference.RECORDED_SOURCE_PINS.items():
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            fail("recorded_source_pin_format:" + rel)
        # Provenance only: this verifier never resolves external workspace paths.
        if (reference.HERE / rel).exists():
            fail("external_source_path_inside_package:" + rel)


def check_json() -> tuple[dict, dict]:
    contract = reference.load_strict_json(reference.HERE / "contract.json")
    report = reference.load_strict_json(reference.HERE / "report.json")
    if contract != reference.build_contract():
        fail("contract_not_canonical_or_stale")
    if report != reference.build_report():
        fail("report_not_canonical_or_stale")
    if (reference.HERE / "contract.json").read_bytes() != reference.canonical_bytes(contract):
        fail("contract_bytes_not_canonical")
    if (reference.HERE / "report.json").read_bytes() != reference.canonical_bytes(report):
        fail("report_bytes_not_canonical")
    return contract, report


def check_report_digest(report: dict) -> str:
    digest = reference.report_digest(report)
    sidecar = (reference.HERE / "report.json.sha256").read_text(encoding="utf-8")
    if sidecar != f"{digest}  report.json\n":
        fail("report_sha256_sidecar_mismatch")
    if reference.sha256_file(reference.HERE / "report.json") != digest:
        fail("canonical_report_bytes_sha256_mismatch")
    if "report_sha256" in report:
        fail("self_referential_report_sha256_forbidden")
    if report.get("contract_sha256") != reference.sha256_bytes(
        reference.canonical_bytes(reference.build_contract())
    ):
        fail("contract_digest_in_report_mismatch")
    return digest


def check_sources() -> None:
    expected = reference.sources_manifest()
    got = (reference.HERE / "SOURCES.sha256").read_text(encoding="utf-8")
    if got != expected:
        fail("sources_manifest_mismatch")
    for line in got.splitlines():
        digest, name = line.split("  ", 1)
        path = reference.HERE / name
        if not path.is_file():
            fail("sources_missing_file:" + name)
        if reference.sha256_file(path) != digest:
            fail("sources_digest_mismatch:" + name)


def check_policy(contract: dict, report: dict) -> None:
    if contract.get("task") != reference.TASK or report.get("task") != reference.TASK:
        fail("task_identity_mismatch")
    if contract.get("component") != reference.COMPONENT:
        fail("component_identity_mismatch")
    if contract.get("profile") != reference.PROFILE:
        fail("profile_identity_mismatch")
    if contract.get("base_commit") != reference.BASE_COMMIT:
        fail("base_commit_mismatch")
    if contract.get("branch") != reference.BRANCH:
        fail("branch_mismatch")
    if contract.get("decision") != "DEFER" or report.get("decision") != "DEFER":
        fail("decision_not_defer")
    if contract.get("status") != "incomplete" or report.get("status") != "incomplete":
        fail("status_not_incomplete")
    cq = contract.get("qualification", {})
    rq = report.get("qualification", {})
    if cq.get("status") != "not_qualified" or rq.get("status") != "not_qualified":
        fail("qualification_not_not_qualified")
    if cq.get("qualified") is not False or cq.get("model_execution") is not False:
        fail("qualification_claimed_or_model_execution_claimed")
    if any(cq.get(key) is not False for key in (
        "quality_result", "benchmark_claim", "device_timing_claim", "listening_claim", "release_claim"
    )):
        fail("prohibited_claim_present")

    gates = report.get("release_gates", [])
    if len(gates) != 8:
        fail("release_gate_count")
    for gate in gates:
        if gate.get("status") != "blocked" or gate.get("qualifies") is not False:
            fail("release_gate_not_blocked:" + str(gate.get("id")))
        if not gate.get("reopen_condition"):
            fail("release_gate_missing_reopen:" + str(gate.get("id")))
    if report.get("all_release_gates_blocked") is not True:
        fail("all_gates_not_marked_blocked")

    blockers = report.get("exact_blockers", [])
    if len(blockers) != 6:
        fail("blocker_count")
    for blocker in blockers:
        if blocker.get("status") != "open" or blocker.get("qualifies") is not False:
            fail("blocker_not_open:" + str(blocker.get("id")))
    if report.get("exact_external_blocker") != reference.EXACT_EXTERNAL_BLOCKER:
        fail("exact_blocker_text_mismatch")
    if report.get("reopen_condition") != reference.REOPEN_CONDITION:
        fail("reopen_condition_text_mismatch")

    boundary = report.get("boundary", {})
    for key in (
        "installed_v0_unchanged",
        "no_public_api_abi_change",
        "no_provider_registration_or_default",
        "no_shared_cmake_ci_board_or_handoff_change",
        "no_benchmark_release_or_listening_claim",
        "task_local_only",
    ):
        if boundary.get(key) is not True:
            fail("boundary_field_not_true:" + key)
    for key in (
        "caller_supplied_assets",
        "adapter_present",
        "model_executed",
        "model_downloaded",
        "real_audio_or_corpus_present",
    ):
        if boundary.get(key) is not False:
            fail("boundary_field_not_false:" + key)

    if report.get("enhancement_profile", {}).get("all_blocked") is not True:
        fail("enhancement_profile_not_blocked")
    if len(report.get("required_artifacts", [])) != 8:
        fail("required_artifact_count")
    for artifact in report.get("required_artifacts", []):
        if any(artifact.get(k) is not v for k, v in (
            ("present", False), ("verified", False), ("blocked", True)
        )):
            fail("required_artifact_not_absent:" + str(artifact.get("id")))

    identity = report.get("linked_row_identity", {})
    if identity.get("projection_sha256") != reference.OWN_ROW_SHA256:
        fail("own_row_identity_mismatch")
    if identity.get("linked_rows_sha256") != reference.LINKED_ROWS_SHA256:
        fail("linked_rows_identity_mismatch")
    if identity.get("mutable_board_hash_used") is not False:
        fail("mutable_board_hash_used")

    absence = report.get("absence_summary", {})
    if absence.get("all_in_repo_assets_absent") is not True:
        fail("in_repo_assets_present")
    if absence.get("unexpected_package_files"):
        fail("unexpected_package_files:" + ",".join(absence["unexpected_package_files"]))
    for key in (
        "model_import_attempted",
        "model_load_attempted",
        "audio_read_attempted",
        "download_attempted",
        "runtime_execution_attempted",
    ):
        if absence.get(key) is not False:
            fail("prohibited_probe_attempted:" + key)


def check_scope() -> None:
    proc = subprocess.run(
        ["git", "-C", str(reference.WORKTREE), "status", "--porcelain", "--untracked-files=all"],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        fail("git_status_failed:" + proc.stderr.strip())
    for line in proc.stdout.splitlines():
        path = line[3:] if len(line) > 3 else ""
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        if path and not path.startswith(reference.TASK_PREFIX):
            fail("out_of_scope_change:" + path)


def check_three_regens() -> None:
    before = {name: (reference.HERE / name).read_bytes() for name in reference.generated_files()}
    for _ in range(3):
        run.main(["--all"])
        after = {name: (reference.HERE / name).read_bytes() for name in reference.generated_files()}
        if after != before:
            fail("regen_not_byte_identical")


def main() -> int:
    check_boundary_pins()
    check_recorded_source_pins()
    contract, report = check_json()
    digest = check_report_digest(report)
    check_sources()
    check_policy(contract, report)
    check_scope()
    check_three_regens()
    print(
        "PASS verify.py decision=DEFER status=incomplete qualification=not_qualified "
        f"gates=8 blockers=6 report_sha256={digest} clean_checkout=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
