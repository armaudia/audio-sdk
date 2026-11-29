# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for SDK-WAVLM-LARGE-IN-TOKAN blocker evidence."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import reference


def _git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True)
    return r.stdout.strip()


def _commit(repo: Path, rel: str, content: str, msg: str) -> str:
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    _git(repo, "add", rel)
    _git(repo, "commit", "-q", "-m", msg)
    return _git(repo, "rev-parse", "HEAD")


class TestReference(unittest.TestCase):
    def test_decision_qualification_gates(self) -> None:
        report = reference.build_report()
        self.assertEqual(report["decision"], "DEFER")
        self.assertEqual(report["evidence_status"], "incomplete")
        self.assertEqual(report["qualification_status"], "not_qualified")
        self.assertEqual(report["base_commit"], reference.BASE_COMMIT)
        self.assertEqual(report["branch"], reference.BRANCH)
        self.assertEqual(report["profile"], "voice")
        self.assertEqual(len(report["gates"]), 8)
        self.assertTrue(all(g["status"] == "blocked" and g["qualifies"] is False for g in report["gates"]))
        self.assertEqual(len(report["exact_blockers"]), 8)
        self.assertFalse(report["source_reported"]["qualifies"])
        self.assertTrue(report["upstream_blocker"])
        self.assertTrue(report["reopen_condition"])

    def test_boundary_scope_no_claims(self) -> None:
        report = reference.build_report()
        for k, v in report["boundary"].items():
            if k == "format":
                continue
            self.assertFalse(v, k)
        self.assertTrue(report["scope"]["synthetic_only"])
        self.assertTrue(report["scope"]["task_local_only"])
        for k, v in report["scope"].items():
            if k in {"synthetic_only", "task_local_only"}:
                continue
            self.assertFalse(v, k)
        self.assertFalse(report["evidence_classes"]["real_model_output"])

    def test_absence_summary_has_no_environment_probe(self) -> None:
        report = reference.build_report()
        absence = report["absence_summary"]
        self.assertTrue(absence["all_absent"])
        self.assertIn("no filesystem", absence["basis"])
        for probe in absence["probes"]:
            self.assertFalse(probe["evaluated"])
            self.assertNotIn("resolved", probe)

    def test_source_context_states_no_digests(self) -> None:
        ctx = reference.source_context()
        self.assertFalse(ctx["bytes_probed"])
        self.assertFalse(ctx["digests_stated"])
        self.assertEqual(len(ctx["referenced_paths"]), 7)
        for row in ctx["referenced_paths"]:
            self.assertIsNone(row["digest"])

    def test_strict_json_rejects_bad_inputs(self) -> None:
        with self.assertRaises(Exception):
            reference.strict_loads('{"a":1,"a":2}')
        with self.assertRaises(Exception):
            reference.strict_loads('{"a":NaN}')
        with self.assertRaises(Exception):
            reference.strict_loads('[1.5]')

    def test_canonical_bytes_stable_and_path_free(self) -> None:
        a = reference.report_bytes()
        b = reference.report_bytes()
        self.assertEqual(a, b)
        self.assertTrue(a.endswith(b"\n"))
        text = a.decode("utf-8")
        self.assertNotIn("/Users/", text)
        self.assertNotIn("/private/var/", text)
        self.assertNotIn(str(reference.SDK_ROOT), text)
        self.assertNotIn("c879e7ecbb2ced842e051b70dd9a90420656a3b3c0565790beca4496429297ec", text)

    def test_sources_manifest_has_only_checkout_keys(self) -> None:
        payload = reference.sources_bytes(reference.report_bytes(), reference.sidecar_bytes(reference.report_bytes()))
        text = payload.decode("utf-8")
        self.assertNotIn("  source:", text)
        keys = [line.split("  ", 1)[1] for line in text.splitlines() if line and not line.startswith("#")]
        self.assertTrue(all(not k.startswith("/") for k in keys))
        expected = set(reference.BOUNDARY_PINS) | {reference.TASK_PREFIX + n for n in reference.LOCAL_PIN_PATHS}
        self.assertEqual(set(keys), expected)

    def test_board_link_stable_identity_only(self) -> None:
        link = reference.board_link()
        self.assertFalse(link["full_tasks_json_hashed"])
        self.assertEqual(link["stable_row"]["id"], reference.TASK_ID)
        self.assertEqual(link["stable_sha256"], reference.sha256_bytes(reference.canonical_bytes(reference.BOARD_STABLE_ROW).rstrip(b"\n")))

    def test_manifest_validation_never_probes_filesystem(self) -> None:
        with mock.patch.object(Path, "exists", side_effect=AssertionError("filesystem probe")):
            with self.assertRaises(reference.ReferenceError) as ctx:
                reference.validate_caller_manifest(reference.valid_manifest())
        self.assertIn("manifest:assets_absent_or_unpinned_runtime", str(ctx.exception))


class TestScopeRegression(unittest.TestCase):
    def _init_repo(self) -> Path:
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        repo = Path(td.name)
        _git(repo, "init", "-q")
        _git(repo, "config", "user.email", "test@example.com")
        _git(repo, "config", "user.name", "Test")
        _commit(repo, "README.md", "base\n", "base")
        return repo

    def test_default_scope_base_is_pinned_commit(self) -> None:
        self.assertEqual(reference.scope_base(reference.SDK_ROOT), reference.BASE_COMMIT)

    def test_pinned_base_scope_and_out_of_scope_failure(self) -> None:
        repo = self._init_repo()
        base = _git(repo, "rev-parse", "HEAD")
        _git(repo, "checkout", "-q", "-b", "feature")
        _commit(repo, "docs/task-evidence/wavlm-large-in-tokan/x.txt", "x\n", "feat")
        self.assertEqual(reference.scope_base(repo, base), base)
        self.assertEqual(reference.scope_changed_paths(repo, base), ["docs/task-evidence/wavlm-large-in-tokan/x.txt"])
        _commit(repo, "README.md", "bad\n", "oos")
        changed = reference.scope_changed_paths(repo, base)
        self.assertIn("README.md", reference.scope_violations(changed))

    def test_missing_and_non_ancestor_base_fail_closed(self) -> None:
        repo = self._init_repo()
        base = _git(repo, "rev-parse", "HEAD")
        self.assertIsNone(reference.scope_base(repo, "refs/remotes/origin/missing"))
        _git(repo, "checkout", "-q", "--orphan", "orphan")
        _commit(repo, "orphan.txt", "o\n", "orphan")
        self.assertIsNone(reference.scope_base(repo, base))


if __name__ == "__main__":
    unittest.main()
