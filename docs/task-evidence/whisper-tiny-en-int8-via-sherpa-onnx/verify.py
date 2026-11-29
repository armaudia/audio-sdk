# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Strict verifier for whisper-tiny-en-int8-via-sherpa-onnx evidence package.

Checks: pins and canonical SOURCES.sha256, canonical contract/report bytes,
board stable-identity independence, contract/report schema, blockers/gates,
admission fail-closed, scope enforcement (branch diff vs newest merge-base of
origin/main or main; fail closed with scope_base_unavailable), working-tree
scope, reproducibility (3 cold starts with no external workspace), licensing
sidecars, and no forbidden artifacts.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("PYTHONHASHSEED", "0")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import run  # noqa: E402


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def check_pins() -> int:
    committed = (HERE / "SOURCES.sha256").read_bytes()
    if committed != run.build_sources():
        fail("sources_manifest_mismatch")
    pins = reference.pin_manifest()
    checked = 0
    for key, value in pins.items():
        if value["sha256"] == "MISSING":
            if value["root"] == "worktree":
                fail(f"boundary_pin_missing:{key}")
            # External source roots are provenance-only and may be absent in a
            # clean detached checkout; SOURCES.sha256 carries the frozen digest.
            continue
        if value["sha256"] != value["expected"]:
            fail(f"pin_mismatch:{key}:{value['sha256']}!={value['expected']}")
        checked += 1
    return checked


def check_readme() -> None:
    text = (HERE / "README.md").read_text(encoding="utf-8")
    tokens = [
        "DEFER", "incomplete", "not_qualified", reference.TASK_ID, "Evidence",
        "scope_base_unavailable", "base_out_of_scope_change", "board_mutable_status_excluded",
        "--all",
    ]
    for token in tokens:
        if token not in text:
            fail(f"readme_missing_token:{token}")


def check_contract_report() -> dict:
    contract_bytes = (HERE / "contract.json").read_bytes()
    report_bytes = (HERE / "report.json").read_bytes()
    contract = json.loads(contract_bytes.decode("utf-8"))
    report = json.loads(report_bytes.decode("utf-8"))
    if contract_bytes != reference.canonical_bytes(contract):
        fail("contract_not_canonical")
    if report_bytes != reference.canonical_bytes(report):
        fail("report_not_canonical")
    for k in ["task_id", "decision", "status", "qualification_status", "proposal_only", "base_commit", "branch"]:
        if contract.get(k) != report.get(k):
            fail(f"contract_report_mismatch:{k}")
    if contract["base_commit"] != "b76f0788c22a613b60f11d2084f9dc979aaccb04":
        fail("base_commit_mismatch")
    if report["decision"] != "DEFER" or report["status"] != "incomplete" or report["qualification_status"] != "not_qualified":
        fail("decision_status_mismatch")
    if not report.get("proposal_only"):
        fail("proposal_only_required")
    if len(report.get("release_gates", [])) != 8:
        fail("release_gate_count")
    if any(g.get("status") != "blocked" for g in report["release_gates"]):
        fail("release_gate_not_blocked")
    if len(report.get("blockers", [])) != 6:
        fail("blocker_count")
    if any(b.get("status") != "open" for b in report["blockers"]):
        fail("blocker_not_open")
    if report.get("summary", {}).get("qualifying_result_count", 1) != 0:
        fail("qualifying_result_present")
    if report["summary"].get("board_mutable_status_excluded") is not True:
        fail("board_exclusion_not_declared")
    claims = report.get("claims", {})
    for k, v in claims.items():
        if v is not False:
            fail(f"claim_not_false:{k}")
    return report


def check_board_independence(report: dict) -> str:
    serialized = reference.canonical_bytes(report).decode("utf-8")
    for forbidden in ["mutable_status_observed", '"head":', "merge_base", "working_tree_violations", "observed_sha256"]:
        if forbidden in serialized:
            fail(f"volatile_field_in_report:{forbidden}")
    if report["board_identity"]["stable_projection_sha256"] != reference.board_identity()["stable_projection_sha256"]:
        fail("board_identity_mismatch")
    path_text = os.environ.get("EVIDENCE_BOARD_PATH")
    if not path_text:
        return "skipped(no board path supplied)"
    probe = reference.board_identity_probe(Path(path_text).resolve())
    if probe["status"] != "stable_identity_match":
        fail(f"board_identity_probe:{probe['status']}")
    return probe["status"]


def check_admission() -> None:
    cases = reference.admission_cases()
    by_id = {c["case_id"]: c for c in cases}
    if by_id["valid-shape-control"]["status"] != "accepted_for_schema_only":
        fail("admission_control_not_schema_only")
    for cid, c in by_id.items():
        if c["qualifies"] or c["counts_as_qualification"]:
            fail(f"admission_qualifies:{cid}")
        if cid != "valid-shape-control" and c["status"] != "rejected":
            fail(f"admission_not_rejected:{cid}")
    ctrl = reference.synthetic_scorer_control()
    if not ctrl.get("synthetic") or ctrl.get("qualifies"):
        fail("synthetic_control_invalid")


def check_scope() -> None:
    diff = reference.branch_diff_paths(reference.WORKTREE)
    if diff["status"] != "ok":
        fail("scope_base_unavailable")
    violations = diff.get("violations", [])
    if violations:
        fail("base_out_of_scope_change:" + ",".join(violations))
    wt = reference.working_tree_violations(reference.WORKTREE)
    if wt:
        fail("working_tree_out_of_scope:" + ",".join(wt))


def check_forbidden() -> None:
    for p in HERE.rglob("*"):
        if p.is_dir():
            continue
        if p.suffix.lower() in reference.FORBIDDEN_SUFFIXES:
            fail(f"forbidden_artifact:{p.relative_to(HERE)}")
        rel = p.relative_to(reference.WORKTREE).as_posix()
        if not rel.startswith(reference.TASK_PREFIX):
            fail(f"task_file_outside_prefix:{rel}")


def check_licensing() -> None:
    for name in ["LICENSES.md", "README.md", "reference.py", "run.py", "test_reference.py", "verify.py"]:
        text = (HERE / name).read_text(encoding="utf-8")
        if "SPDX-" "License-Identifier: Apache-2.0" not in text:
            fail(f"missing_spdx:{name}")
    for name in ["contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license"]:
        text = (HERE / name).read_text(encoding="utf-8")
        if "SPDX-" "License-Identifier: Apache-2.0" not in text:
            fail(f"missing_sidecar_spdx:{name}")


def check_report_sidecar() -> str:
    report_bytes = (HERE / "report.json").read_bytes()
    digest = hashlib.sha256(report_bytes).hexdigest()
    sidecar = (HERE / "report.json.sha256").read_text(encoding="utf-8").strip()
    if sidecar != f"{digest}  report.json":
        fail("report_sidecar_mismatch")
    return digest


def cold_start_regen(committed_digest: str) -> None:
    """Three isolated regenerations with no external workspace inputs."""
    hashes: list[str] = []
    with tempfile.TemporaryDirectory(prefix="whisper-int8-sherpa-verify-") as td:
        root = Path(td)
        # Deliberately point SOURCE_ROOT at an empty directory: canonical bytes
        # must not depend on any external workspace layout or mutable board.
        empty_source = root / "no-workspace"
        empty_source.mkdir()
        for i in range(3):
            tmp = root / f"cold-{i}" / "pkg"
            shutil.copytree(HERE, tmp)
            env = os.environ.copy()
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            env["PYTHONHASHSEED"] = "0"
            env["SDK_ROOT"] = str(reference.WORKTREE)
            env["SOURCE_ROOT"] = str(empty_source)
            for volatile in ("EVIDENCE_HEAD", "EVIDENCE_BRANCH", "EVIDENCE_BOARD_PATH"):
                env.pop(volatile, None)
            proc = subprocess.run(
                [sys.executable, "run.py", "--all"],
                cwd=tmp,
                env=env,
                text=True,
                capture_output=True,
            )
            if proc.returncode != 0:
                fail(f"regen_failed:{i}:{proc.stdout}{proc.stderr}")
            if "byte_identical=true" not in proc.stdout:
                fail(f"regen_not_byte_identical:{i}:{proc.stdout.strip()}")
            hashes.append(sha256_file(tmp / "report.json"))
    if len(set(hashes)) != 1:
        fail(f"regen_nondeterministic:{hashes}")
    if hashes[0] != committed_digest:
        fail(f"regen_mismatch_committed:{hashes[0]}!={committed_digest}")


def main() -> int:
    pins_checked = check_pins()
    check_readme()
    report = check_contract_report()
    board_probe = check_board_independence(report)
    check_admission()
    check_scope()
    check_forbidden()
    check_licensing()
    committed_digest = check_report_sidecar()
    cold_start_regen(committed_digest)
    print(
        "PASS "
        f"task={reference.TASK_ID} decision={report['decision']} "
        f"status={report['status']} qualification={report['qualification_status']} "
        f"pins_checked={pins_checked} cold_starts=3/3 board_probe={board_probe} "
        f"report_sha256={committed_digest}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception as e:
        fail(f"exception:{type(e).__name__}:{e}")
