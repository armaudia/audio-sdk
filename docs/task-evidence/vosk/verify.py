# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Read-only verifier for SDK-VOSK blocker evidence.

This script never writes. It recomputes the canonical artifacts from the
package-local pinned fixtures, proves that committed bytes match those canonical
bytes and the report sidecar, and rejects out-of-scope git changes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import reference  # noqa: E402

# REUSE-IgnoreStart
LICENSE_TEXT = (
    "SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes\n"
    "SPDX-License-Identifier: Apache-2.0\n"
)
# REUSE-IgnoreEnd


def fail(msg: str) -> None:
    print("FAIL: " + msg)
    raise SystemExit(1)


def check_pins() -> None:
    for rel, expected in reference.SOURCE_PINS.items():
        p = reference.resolve_source(rel)
        if not p.is_file():
            fail("missing_source_fixture:" + rel)
        got = reference.sha256_file(p)
        if got != expected:
            fail(f"source_fixture_mismatch:{rel}:{got}")
    for rel, expected in reference.BOUNDARY_PINS.items():
        p = reference.resolve_worktree(rel)
        if not p.is_file():
            fail("missing_boundary_pin:" + rel)
        got = reference.sha256_file(p)
        if got != expected:
            fail(f"boundary_pin_mismatch:{rel}:{got}")


def check_profile() -> None:
    profile = reference.resolve_source(
        "audio-benchmark-platform/plan/swarm/VERIFICATION.md"
    ).read_text(encoding="utf-8")
    for phrase in reference.RATE_PROFILE_PHRASES:
        if phrase not in profile:
            fail("profile_phrase_missing:" + phrase)
    candidates = reference.resolve_source(
        "cpp-library/pipeline-validation/playback-speed-candidates.md"
    ).read_text(encoding="utf-8")
    if "Older acoustic models; check accuracy on fast speech" not in candidates:
        fail("vosk_candidate_quote_missing")


def check_json() -> tuple[dict, dict]:
    contract = reference.load_strict_json(HERE / "contract.json")
    report = reference.load_strict_json(HERE / "report.json")
    if contract != reference.build_contract():
        fail("contract_not_canonical_or_stale")
    if report != reference.build_report():
        fail("report_not_canonical_or_stale")
    if (HERE / "contract.json").read_bytes() != reference.canonical_bytes(contract):
        fail("contract_bytes_not_canonical")
    report_bytes = (HERE / "report.json").read_bytes()
    if report_bytes != reference.canonical_bytes(report):
        fail("report_bytes_not_canonical")
    if contract.get("schema_id") != reference.CONTRACT_SCHEMA_ID:
        fail("contract_schema_id")
    if report.get("schema_id") != reference.REPORT_SCHEMA_ID:
        fail("report_schema_id")
    if "report_sha256" in report:
        fail("self_referential_report_digest_forbidden")
    dc = report.get("digest_contract", {})
    if dc.get("algorithm") != "sha256" or dc.get("sidecar") != "report.json.sha256":
        fail("digest_contract_invalid")
    if dc.get("self_referential_field") is not False:
        fail("digest_contract_self_reference")
    return contract, report


def check_report_digest(report: dict) -> str:
    report_bytes = (HERE / "report.json").read_bytes()
    expected = reference.sha256_bytes(report_bytes)
    if reference.report_digest(report) != expected:
        fail("canonical_digest_not_file_digest")
    sidecar = (HERE / "report.json.sha256").read_bytes()
    if sidecar != (expected + "  report.json\n").encode("ascii"):
        fail("report_sha256_sidecar_mismatch")
    return expected


def check_sources() -> None:
    expected = reference.sources_manifest().encode("ascii")
    got = (HERE / "SOURCES.sha256").read_bytes()
    if got != expected:
        fail("sources_manifest_mismatch")
    for line in got.decode("ascii").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        if name == "SOURCES.sha256":
            fail("sources_manifest_pins_itself")
        kind, _, path = name.partition(":")
        if kind == "fixture":
            p = HERE / "fixtures" / path
        elif kind == "source":
            p = reference.resolve_source(path)
        elif kind == "boundary":
            p = reference.resolve_worktree(path)
        else:
            p = HERE / name
        if not p.is_file():
            fail("sources_missing_file:" + name)
        if reference.sha256_file(p) != digest:
            fail("sources_digest_mismatch:" + name)


def check_policy(contract: dict, report: dict) -> None:
    if contract.get("decision") != "DEFER" or report.get("decision") != "DEFER":
        fail("decision_not_defer")
    if contract.get("status") != "incomplete" or report.get("status") != "incomplete":
        fail("status_not_incomplete")
    cq = contract.get("qualification", {})
    rq = report.get("qualification", {})
    if cq.get("status") != "not_qualified" or rq.get("status") != "not_qualified":
        fail("qualification_not_not_qualified")
    if cq.get("qualified") is not False or rq.get("qualified") is not False:
        fail("qualification_claimed")
    if contract.get("base_commit") != reference.BASE_COMMIT or report.get("base_commit") != reference.BASE_COMMIT:
        fail("base_commit_mismatch")
    if report.get("branch") != "swarm/SDK-VOSK" or report.get("component") != "vosk":
        fail("identity_mismatch")
    gates = report.get("release_gates", [])
    if len(gates) != 8:
        fail("release_gate_count")
    for g in gates:
        if g.get("status") != "blocked" or g.get("qualifies") is not False:
            fail("release_gate_not_blocked:" + str(g.get("id")))
    blockers = report.get("exact_blockers", [])
    if len(blockers) != 6:
        fail("blocker_count")
    for b in blockers:
        if b.get("status") != "open" or b.get("qualifies") is not False:
            fail("blocker_not_open:" + str(b.get("id")))
    probes = report.get("absence_summary", {})
    if probes.get("all_absent") is not True:
        fail("absence_probe_present")
    lri = contract.get("linked_row_identity", {})
    if lri.get("mutable_board_hash_used") is not False:
        fail("mutable_board_hash_used")
    if report.get("profile_requirements", {}).get("all_blocked") is not True:
        fail("rate_profile_not_blocked")
    scope = report.get("scope", {})
    for key in (
        "provider_registration",
        "default_change",
        "public_api_abi_change",
        "contracts_or_registry_change",
        "shared_build_or_ci_change",
        "downloads",
        "real_audio",
        "listening",
        "device_timing",
        "benchmark_or_release_claim",
    ):
        if scope.get(key) is not False:
            fail("scope_boundary_false_required:" + key)


def check_scope() -> None:
    root = reference.WORKTREE
    base = reference.verification_base(root)
    if base is None:
        fail("scope_base_unavailable")
    try:
        changed = reference.scope_changed_paths(root, base)
    except Exception as e:
        fail("scope_diff_failed:" + str(e))
    for path in reference.scope_violations(changed):
        fail("base_out_of_scope_change:" + path)
    try:
        out = subprocess.check_output(
            ["git", "-C", str(root), "status", "--porcelain=v1", "--untracked-files=all"],
            text=True,
        )
    except Exception as e:
        fail("git_status_failed:" + str(e))
    for line in out.splitlines():
        if not line:
            continue
        path = line[3:]
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        if path and not path.startswith(reference.TASK_PREFIX):
            fail("out_of_scope_change:" + path)


def check_licenses() -> None:
    for name in ("README.md", "LICENSES.md", "reference.py", "run.py", "test_reference.py", "verify.py"):
        head = (HERE / name).read_text(encoding="utf-8").splitlines()[:5]
        joined = "\n".join(head)
        if "SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes" not in joined:
            fail("missing_copyright:" + name)
        if "SPDX-License-" + "Identifier: Apache-2.0" not in joined:
            fail("missing_license:" + name)
    for name in (
        "contract.json.license",
        "report.json.license",
        "report.json.sha256.license",
        "SOURCES.sha256.license",
        "fixtures/VERIFICATION.md.license",
        "fixtures/INVENTORY.json.license",
        "fixtures/audio-sdk-plan-README.md.license",
        "fixtures/playback-speed-candidates.md.license",
    ):
        if (HERE / name).read_text(encoding="ascii") != LICENSE_TEXT:
            fail("license_sidecar_mismatch:" + name)


def main() -> int:
    check_pins()
    check_profile()
    contract, report = check_json()
    digest = check_report_digest(report)
    check_sources()
    check_policy(contract, report)
    check_scope()
    check_licenses()
    print(
        "PASS verify.py decision=DEFER status=incomplete qualification=not_qualified "
        f"gates=8 blockers=6 report_sha256={digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
