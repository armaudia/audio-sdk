# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Acceptance tests for task-local VITS streaming adaptation feasibility evidence."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import verify  # noqa: E402


class CanonicalTests(unittest.TestCase):
    def test_report_is_deterministic(self) -> None:
        self.assertEqual(reference.canonical_bytes(reference.build_report()), reference.canonical_bytes(reference.build_report()))

    def test_strict_json_rejections(self) -> None:
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":1} 1'):
            with self.assertRaises(Exception):
                reference.strict_json_loads(payload)

    def test_pin_rejections(self) -> None:
        for payload in ("bad", "0" * 64 + "  ../escape", "0" * 64 + "  source:workspace/file"):
            with self.assertRaises(ValueError):
                reference.parse_pin_lines(payload)

    def test_pin_manifest_is_generated(self) -> None:
        if (HERE / "SOURCES.sha256").is_file():
            self.assertEqual((HERE / "SOURCES.sha256").read_bytes(), reference.sources_bytes())

    def test_contract_is_generated(self) -> None:
        if (HERE / "contract.json").is_file():
            self.assertEqual((HERE / "contract.json").read_bytes(), reference.contract_bytes())


class FeasibilityTests(unittest.TestCase):
    def test_decision_and_qualification_are_defer(self) -> None:
        report = reference.build_report()
        self.assertEqual(report["decision"], "DEFER")
        self.assertEqual(report["evidence_status"], "incomplete")
        self.assertEqual(report["qualification_status"], "not_qualified")
        self.assertFalse(report["qualification"]["qualifies_candidate"])
        self.assertTrue(report["no_missing_result_qualifies_candidate"])

    def test_exact_identity(self) -> None:
        report = reference.build_report()
        self.assertEqual(report["task"], "SDK-VITS-STREAMING-ADAPTATION")
        self.assertEqual(report["component"], "vits-streaming-adaptation")
        self.assertEqual(report["base_commit"], "0750a68ab82d892fc432e93120fcb9cb65a327ee")
        self.assertEqual(report["branch"], "swarm/SDK-VITS-STREAMING-ADAPTATION")
        self.assertEqual(report["profile"], "voice")

    def test_gates_are_all_blocked(self) -> None:
        report = reference.build_report()
        self.assertEqual([g["id"] for g in report["gates"]], verify.GATE_IDS)
        self.assertTrue(all(g["status"] == "blocked" for g in report["gates"]))
        self.assertEqual(report["remaining_gates"], verify.GATE_IDS)

    def test_voice_requirements_are_all_blocked(self) -> None:
        report = reference.build_report()
        requirements = report["acceptance_profile"]["requirements"]
        self.assertEqual([v["id"] for v in requirements], verify.VOICE_IDS)
        self.assertTrue(all(v["status"] == "blocked" for v in requirements))

    def test_installed_v0_geometry_unchanged(self) -> None:
        report = reference.build_report()
        fmt = report["format"]
        self.assertEqual((fmt["sample_rate_hz"], fmt["channels"], fmt["sample_format"], fmt["frame_samples"]), (16000, 1, "f32", 160))
        self.assertTrue(fmt["installed_v0_geometry_preserved"])
        boundary = report["boundary"]
        self.assertFalse(boundary["public_api_abi_change"])
        self.assertFalse(boundary["provider_registration"])
        self.assertFalse(boundary["shared_build_or_ci_change"])
        self.assertFalse(boundary["task_board_or_handoff_change"])

    def test_no_asset_runtime_or_rights_in_worktree(self) -> None:
        probes = reference.build_report()["worktree_probes"]
        for key in ("source_and_assets", "runtime", "rights"):
            self.assertFalse(probes[key]["present"])
            self.assertEqual(probes[key]["found"], [])

    def test_stable_board_identity_only(self) -> None:
        report = reference.build_report()
        self.assertNotIn("board_sha256", report)
        self.assertNotIn("board_file_sha256", report)
        self.assertEqual(report["board_link_projection_sha256"], "a5a5b89617baa61dcef047136d7303176d60e66f125c69c6a96f29a72335c47c")


class ControlTests(unittest.TestCase):
    def test_geometry_control_is_synthetic(self) -> None:
        control = reference.build_report()["controls"]["geometry_control"]["detail"]
        self.assertTrue(control["all_bit_identical"])
        self.assertFalse(control["candidate_processing"])
        self.assertFalse(control["sdk_callback_invoked"])

    def test_asset_manifest_control_is_fail_closed(self) -> None:
        control = reference.asset_manifest_control()
        self.assertTrue(control["all_invalid_rejected"])
        self.assertTrue(control["synthetic_admitted"])
        self.assertFalse(control["real_asset_bytes_read"])
        self.assertFalse(control["sdk_asset_facade_executed"])

    def test_invalid_requests_are_all_rejected(self) -> None:
        cases = reference.admission_cases()
        self.assertTrue(cases["all_rejected"])
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(reference.admission_json_cases()["all_rejected"])

    def test_lifecycle_rejections(self) -> None:
        cases = reference.lifecycle_cases()
        self.assertEqual(cases["closed_process"], "rejected_closed")
        self.assertEqual(cases["finished_process"], "rejected_finished")
        self.assertEqual(cases["stale_reset_epoch"], "rejected_stale")
        self.assertEqual(cases["stale_reset_position"], "rejected_stale")
        self.assertTrue(cases["invalid_never_advances_state"])


class ScopeTests(unittest.TestCase):
    def test_in_scope_change_allowed(self) -> None:
        self.assertEqual(verify.scope_errors([reference.TASK_PREFIX + "/report.json"]), [])

    def test_out_of_scope_change_rejected(self) -> None:
        errors = verify.scope_errors(["CMakeLists.txt"])
        self.assertTrue(any("CMakeLists.txt" in error for error in errors))

    def test_package_file_set(self) -> None:
        actual = sorted(p.name for p in HERE.iterdir() if p.is_file())
        self.assertEqual(actual, sorted(reference.EXPECTED_FILES))


if __name__ == "__main__":
    unittest.main()
