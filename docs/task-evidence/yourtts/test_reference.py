# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for SDK-YOURTTS blocker evidence."""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import run  # noqa: E402
import verify  # noqa: E402


def _git(repo: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=Evidence Test",
         "-c", "user.email=test@example.invalid", *arguments],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise AssertionError("git " + " ".join(arguments) + ": " + result.stderr.strip())
    return result.stdout.strip()


def _scope_repo(root: Path, *, origin_main: bool, local_main: bool) -> tuple[Path, str]:
    """Build an isolated git repo with a known base and a task-local branch."""
    repo = root / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "checkout", "-q", "-b", "main")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")
    _git(repo, "checkout", "-q", "-b", "swarm/SDK-YOURTTS")
    task_file = repo / reference.TASK_PREFIX / "notes.txt"
    task_file.parent.mkdir(parents=True)
    task_file.write_text("task-local evidence\n", encoding="ascii")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "task local")
    if local_main:
        _git(repo, "checkout", "-q", "main")
        sibling = repo / "docs/task-evidence/sibling/README.md"
        sibling.parent.mkdir(parents=True)
        sibling.write_text("later sibling merge\n", encoding="ascii")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "sibling merge")
        if origin_main:
            _git(repo, "update-ref", "refs/remotes/origin/main", "main")
    _git(repo, "checkout", "-q", "swarm/SDK-YOURTTS")
    return repo, base


class ScopeGateTests(unittest.TestCase):
    """Exact regression fixtures for newest-merge-base task-local scope."""

    def test_scope_base_newest_merge_base_and_out_of_scope_change(self) -> None:
        with tempfile.TemporaryDirectory(prefix="yourtts-scope-sr01-") as folder:
            repo, base = _scope_repo(Path(folder), origin_main=True, local_main=True)
            self.assertEqual(reference.scope_base(repo), base)
            self.assertEqual(verify.scope_error_codes(repo), [])
            out_of_scope = repo / "CONTRACTS.md"
            out_of_scope.write_text("changed\n", encoding="ascii")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "-m", "out of scope")
            self.assertEqual(verify.scope_error_codes(repo),
                             ["base_out_of_scope_change:CONTRACTS.md"])
            self.assertNotIn("docs/task-evidence/sibling/README.md",
                             reference.scope_changed_paths(repo, base))

    def test_scope_base_falls_back_to_main(self) -> None:
        with tempfile.TemporaryDirectory(prefix="yourtts-scope-sr02-") as folder:
            repo, base = _scope_repo(Path(folder), origin_main=False, local_main=True)
            self.assertIsNone(reference.git_commit(repo, "origin/main"))
            self.assertEqual(reference.scope_base(repo), base)
            self.assertEqual(verify.scope_error_codes(repo), [])

    def test_scope_base_unavailable_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory(prefix="yourtts-scope-sr03-") as folder:
            repo, _base = _scope_repo(Path(folder), origin_main=False, local_main=True)
            _git(repo, "branch", "-D", "main")
            self.assertIsNone(reference.scope_base(repo))
            self.assertEqual(verify.scope_error_codes(repo), ["scope_base_unavailable"])
            (repo / "README.md").write_text("outside\n", encoding="ascii")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "-m", "further out of scope")
            self.assertEqual(verify.scope_error_codes(repo), ["scope_base_unavailable"])


class YourTTSEvidenceTests(unittest.TestCase):
    def test_contract_and_report_schema(self):
        contract = reference.build_contract()
        reference.validate_contract(contract)
        report = reference.build_report()
        self.assertEqual(contract["decision"], "DEFER")
        self.assertEqual(contract["status"], "incomplete")
        self.assertEqual(contract["qualification_status"], "not_qualified")
        self.assertTrue(contract["proposal_only"])
        self.assertFalse(contract["board_file_pinned"])
        self.assertEqual(report["schema_id"], reference.REPORT_SCHEMA_ID)
        self.assertEqual(report["contract_sha256"], reference.object_digest(contract))

    def test_stable_linked_row_identity_not_board_status(self):
        identity = reference.board_row_identity()
        self.assertEqual(identity["projection"]["id"], reference.TASK)
        self.assertEqual(identity["projection"]["depends_on"], ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE", "SDK-FND-PROVIDER"])
        self.assertFalse(identity["board_file_pinned"])
        self.assertFalse(identity["board_status_gates_anything"])
        board = reference.read_strict_json(reference.AUDIO_ROOT / reference.BOARD_TASK_ROW)
        row = next(item for item in board["tasks"] if item.get("id") == reference.TASK)
        row = dict(row)
        row["status"] = "done"
        row["owner"] = "someone-else"
        projection = {field: row.get(field) for field in reference.BOARD_ROW_FIELDS}
        self.assertEqual(projection, identity["projection"])

    def test_absence_probes_all_absent(self):
        absence = reference.probe_absence()
        self.assertTrue(absence["summary"]["all_probes_absent"])
        self.assertEqual(absence["summary"]["present_count"], 0)
        self.assertFalse(absence["summary"]["download_attempted"])
        self.assertFalse(absence["summary"]["network_used"])
        self.assertFalse(absence["summary"]["recursive_workspace_walk"])

    def test_admission_fail_closed_and_control(self):
        summary = reference.admission_summary()
        self.assertGreaterEqual(summary["summary"]["case_count"], 25)
        self.assertEqual(summary["summary"]["qualifying_results"], 0)
        self.assertEqual(summary["summary"]["accepted_schema_controls"], 1)
        self.assertEqual(summary["summary"]["case_count"], summary["summary"]["rejected_count"] + 1)
        self.assertTrue(summary["summary"]["all_adverse_rejected"])
        control = summary["control"]
        self.assertTrue(control["accepted"])
        self.assertFalse(control["qualifies"])
        self.assertEqual(control["evidence_class"], "synthetic_schema_control_not_evidence")
        bad = reference.valid_manifest()
        bad["weights"][0]["byte_count"] = True
        ok, code, _ = reference.validate_manifest(bad)
        self.assertFalse(ok)
        self.assertEqual(code, "invalid_value")
        bad = reference.valid_manifest(); bad["outcomes"]["content_score"] = float("nan")
        ok, code, _ = reference.validate_manifest(bad)
        self.assertFalse(ok)
        self.assertEqual(code, "nonfinite_value")

    def test_gates_blocked_not_qualified(self):
        report = reference.build_report()
        self.assertEqual(len(report["gates"]), 8)
        self.assertTrue(all(g["status"] == "blocked" and g["qualifies"] is False for g in report["gates"]))
        self.assertEqual(len(report["exact_blockers"]), 6)
        self.assertTrue(all(b["status"] == "open" and b["qualifies"] is False for b in report["exact_blockers"]))
        self.assertTrue(report["qualification"]["not_qualified"])
        self.assertTrue(report["qualification"]["all_release_gates_blocked"])
        self.assertFalse(report["qualification"]["missing_result_promoted"])
        self.assertEqual(report["voice_profile"]["profile"], "Voice")
        self.assertEqual(len(report["voice_profile"]["rows"]), 4)

    def test_canonical_report_and_sidecar(self):
        report = reference.build_report()
        text, digest = reference.canonical_report(report)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), digest)
        body = json.loads(text)
        self.assertNotIn("report_sha256", body)

    def test_run_all_byte_identical(self):
        run.write_once({"report.json", "sources"})
        b1 = ((HERE / "report.json").read_bytes(), (HERE / "report.json.sha256").read_bytes(), (HERE / "contract.json").read_bytes(), (HERE / "SOURCES.sha256").read_bytes())
        run.write_once({"report.json", "sources"})
        b2 = ((HERE / "report.json").read_bytes(), (HERE / "report.json.sha256").read_bytes(), (HERE / "contract.json").read_bytes(), (HERE / "SOURCES.sha256").read_bytes())
        self.assertEqual(b1, b2)

    def test_sources_manifest_excludes_self(self):
        data = run.sources_bytes().decode("ascii")
        self.assertNotIn("SOURCES.sha256  ", data)
        self.assertIn("source:research/accent-conversion-20261101/README.md", data)
        self.assertIn(reference.TASK_PREFIX + "reference.py", data)

    def test_readme_digest_table_matches_live_bytes(self):
        text = (HERE / "README.md").read_text(encoding="utf-8")
        block = text.split("<!-- DIGEST_TABLE:START -->", 1)[1].split("<!-- DIGEST_TABLE:END -->", 1)[0]
        rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \| (\d+) \|$", block, re.MULTILINE)
        expected_names = sorted(n for n in run.LOCAL_PIN_FILES if n != "README.md")
        self.assertEqual([name for name, _, _ in rows], expected_names)
        for name, digest, size in rows:
            data = (HERE / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
            self.assertEqual(len(data), int(size), name)

    def test_verify_passes(self):
        proc = subprocess.run([sys.executable, str(HERE / "verify.py")], cwd=reference.WORKTREE, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("PASS", proc.stdout)

    def test_exact_base_and_scope_gate_recorded(self):
        self.assertEqual(reference.BASE_COMMIT, "b76f0788c22a613b60f11d2084f9dc979aaccb04")
        gate = reference.build_contract()["scope_gate"]
        self.assertEqual(gate["refs"], ["origin/main", "main"])
        self.assertFalse(gate["external_checker_claimed"])
        self.assertEqual([x["test"] for x in gate["regressions"]], list(reference.SCOPE_REGRESSION_TESTS))
        report = reference.build_report()
        self.assertEqual(report["base_commit"], reference.BASE_COMMIT)
        self.assertEqual(report["scope_gate"], gate)

    def test_scope_regression_command_passes(self):
        proc = subprocess.run(
            [sys.executable, str(HERE / "verify.py"), "--scope-regressions"],
            cwd=HERE, capture_output=True, text=True,
            env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0"),
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("scope_regressions=3/3", proc.stdout)


if __name__ == "__main__":
    unittest.main()
