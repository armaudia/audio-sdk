# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Tests for whisper-tiny-en-int8-via-sherpa-onnx task evidence."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import run as run_module  # noqa: E402


def test_contract_shape():
    c = reference.build_contract()
    assert c["task_id"] == reference.TASK_ID
    assert c["component"] == reference.COMPONENT
    assert c["branch"] == reference.BRANCH
    assert c["base_commit"] == "b76f0788c22a613b60f11d2084f9dc979aaccb04"
    assert c["decision"] == "DEFER"
    assert c["status"] == "incomplete"
    assert c["qualification_status"] == "not_qualified"
    assert c["proposal_only"] is True
    assert len(c["blockers"]) == 6
    assert len(c["release_gates"]) == 8


def test_report_gates_blocked():
    r = reference.build_report()
    assert all(g["status"] == "blocked" for g in r["release_gates"])
    assert all(b["status"] == "open" for b in r["blockers"])
    assert r["summary"]["qualifying_result_count"] == 0
    assert r["claims"]["provider_or_adapter_registered"] is False
    assert r["summary"]["board_mutable_status_excluded"] is True


def test_admission_fail_closed():
    cases = reference.admission_cases()
    statuses = {c["case_id"]: c["status"] for c in cases}
    assert statuses["valid-shape-control"] == "accepted_for_schema_only"
    assert statuses["missing-model-digest"] == "rejected"
    assert statuses["unreviewed-license"] == "rejected"
    assert statuses["rights-unreviewed"] == "rejected"
    assert statuses["missing-invalid-control"] == "rejected"
    assert statuses["bad-digest-shape"] == "rejected"
    for c in cases:
        assert c["qualifies"] is False
        assert c["counts_as_qualification"] is False


def test_synthetic_control_not_qualifying():
    c = reference.synthetic_scorer_control()
    assert c["synthetic"] is True
    assert c["qualifies"] is False
    assert abs(c["wer"] - 0.25) < 1e-9


def test_scope_base_resolution():
    base = reference.resolve_scope_base(reference.WORKTREE)
    assert base["status"] == "ok"
    assert base["merge_base"]
    assert base["base_ref"] in ("origin/main", "main")


def test_branch_diff_scope_enforcement():
    diff = reference.branch_diff_paths(reference.WORKTREE)
    if diff["status"] == "scope_base_unavailable":
        assert "scope_base_unavailable" in diff["violations"]
    else:
        assert isinstance(diff["paths"], list)
        assert isinstance(diff["violations"], list)


def test_working_tree_scope():
    v = reference.working_tree_violations(reference.WORKTREE)
    assert isinstance(v, list)


def test_pin_manifest_has_expected_entries():
    pins = reference.pin_manifest()
    assert any(k.startswith("source:") for k in pins)
    assert any(k.startswith("worktree:") for k in pins)
    for k, v in pins.items():
        assert len(v["expected"]) == 64


def test_readme_digest_validation():
    text = (HERE / "README.md").read_text(encoding="utf-8")
    for token in ("DEFER", "incomplete", "not_qualified", reference.TASK_ID, "board_mutable_status_excluded", "--all"):
        assert token in text


def test_report_json_roundtrip():
    r = reference.build_report()
    b = reference.canonical_bytes(r)
    r2 = json.loads(b.decode("utf-8"))
    assert r2 == r


def test_report_is_canonical_and_stable():
    first = reference.canonical_bytes(reference.build_report())
    second = reference.canonical_bytes(reference.build_report())
    assert first == second
    assert first.endswith(b"\n")
    assert b'"head":' not in first
    assert b"mutable_status_observed" not in first
    assert b"observed_sha256" not in first


def test_mutable_board_status_does_not_change_report():
    """Changing board status in an external file cannot affect canonical bytes."""
    baseline = reference.canonical_bytes(reference.build_report())
    with tempfile.TemporaryDirectory(prefix="whisper-int8-board-") as td:
        board = Path(td) / "TASKS.json"
        payload = {
            "tasks": [
                dict(reference.BOARD_STABLE_PROJECTION, status="review"),
                {"id": "unrelated-task", "status": "done"},
            ]
        }
        board.write_text(json.dumps(payload, sort_keys=True), encoding="utf-8")
        os.environ["EVIDENCE_BOARD_PATH"] = str(board)
        try:
            probe = reference.board_identity_probe(board)
            assert probe["status"] == "stable_identity_match"
            assert "review" not in reference.canonical_bytes(probe).decode("utf-8")
            assert reference.canonical_bytes(reference.build_report()) == baseline
        finally:
            os.environ.pop("EVIDENCE_BOARD_PATH", None)


def test_board_probe_rejects_changed_stable_identity():
    with tempfile.TemporaryDirectory(prefix="whisper-int8-board-") as td:
        board = Path(td) / "TASKS.json"
        changed = dict(reference.BOARD_STABLE_PROJECTION)
        changed["title"] = "different title"
        board.write_text(json.dumps({"tasks": [changed]}, sort_keys=True), encoding="utf-8")
        assert reference.board_identity_probe(board)["status"] == "stable_identity_mismatch"


def test_run_all_supported():
    proc = subprocess.run(
        [sys.executable, "run.py", "--all", "--help"],
        cwd=HERE,
        env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0"),
        text=True,
        capture_output=True,
    )
    assert proc.returncode == 0
    assert "--all" in proc.stdout


def test_sources_manifest_is_canonical():
    assert (HERE / "SOURCES.sha256").read_bytes() == run_module.build_sources()


def run_all() -> int:
    tests = [v for k, v in globals().items() if k.startswith("test_") and callable(v)]
    failures = 0
    for t in tests:
        try:
            t()
            print(f"PASS {t.__name__}")
        except Exception as e:
            failures += 1
            print(f"FAIL {t.__name__}: {e}")
    print(f"{len(tests)-failures}/{len(tests)} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(run_all())
