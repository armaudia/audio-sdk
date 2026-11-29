# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for SDK-ZPLANE-ELASTIQUE DEFER evidence."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import reference  # noqa: E402
import run  # noqa: E402


class ZplaneElastiqueEvidenceTests(unittest.TestCase):
    def test_canonical_report_repeatable(self) -> None:
        first = reference.canonical_bytes(reference.build_report())
        second = reference.canonical_bytes(reference.build_report())
        self.assertEqual(first, second)

    def test_report_digest_matches_sidecar(self) -> None:
        self.assertEqual(run.main(["all"]), 0)
        report = reference.load_strict_json(HERE / "report.json")
        digest = reference.report_digest(report)
        sidecar = (HERE / "report.json.sha256").read_text(encoding="utf-8").strip()
        self.assertEqual(sidecar, digest + "  report.json")

    def test_three_cold_style_regens_are_byte_identical(self) -> None:
        before = tuple((HERE / name).read_bytes() for name in run.TARGETS)
        for _ in range(3):
            self.assertEqual(run.main(["all"]), 0)
            self.assertEqual(tuple((HERE / name).read_bytes() for name in run.TARGETS), before)

    def test_decision_and_eight_blocked_gates(self) -> None:
        contract = reference.build_contract()
        report = reference.build_report()
        for obj in (contract, report):
            self.assertEqual(obj["task"], reference.TASK)
            self.assertEqual(obj["component"], reference.COMPONENT)
            self.assertEqual(obj["branch"], reference.BRANCH)
            self.assertEqual(obj["base_commit"], reference.BASE_COMMIT)
            self.assertEqual(obj["profile"], reference.PROFILE)
            self.assertEqual(obj["decision"], "DEFER")
            self.assertEqual(obj["status"], "incomplete")
            self.assertEqual(obj["qualification"]["status"], "not_qualified")
            self.assertFalse(obj["qualification"]["qualified"])
            self.assertEqual(len(obj["release_gates"]), 8)
            for gate in obj["release_gates"]:
                self.assertEqual(gate["status"], "blocked")
                self.assertFalse(gate["qualifies"])
                self.assertTrue(gate["reopen_condition"])
        self.assertEqual(contract["release_gates"], report["release_gates"])

    def test_boundary_fields_and_installed_v0(self) -> None:
        boundary = reference.build_contract()["boundary"]
        self.assertTrue(boundary["installed_v0_unchanged"])
        self.assertEqual(boundary["installed_v0_format"]["sample_rate_hz"], 16000)
        self.assertEqual(boundary["installed_v0_format"]["channels"], 1)
        self.assertEqual(boundary["installed_v0_format"]["sample_type"], "float32")
        self.assertEqual(boundary["installed_v0_format"]["frame_samples"], 160)
        self.assertTrue(boundary["public_api_abi_unchanged"])
        self.assertFalse(boundary["public_api_abi_changed"])
        self.assertTrue(boundary["no_provider_registration_or_default"])
        self.assertFalse(boundary["provider_registered"])
        self.assertFalse(boundary["provider_default"])
        self.assertTrue(boundary["no_shared_cmake_ci_board_handoff_change"])
        self.assertTrue(boundary["no_benchmark_release_listening_claim"])
        self.assertFalse(boundary["runtime_executed"])

    def test_no_mutable_board_dependency(self) -> None:
        identity = reference.build_contract()["linked_row_identity"]
        self.assertFalse(identity["mutable_board_hash_used"])
        self.assertFalse(identity["board_read_at_runtime"])
        projection = identity["projection"]
        for forbidden in ("status", "owner", "claim", "review", "handoff", "blocked_reason", "dispatch_priority"):
            self.assertNotIn(forbidden, projection)
        self.assertEqual(projection["id"], reference.TASK)

    def test_absence_and_no_supplied_runtime(self) -> None:
        report = reference.build_report()
        summary = report["absence_summary"]
        self.assertTrue(summary["all_absent"])
        self.assertEqual(summary["present_count"], 0)
        self.assertGreaterEqual(summary["probe_count"], 10)
        self.assertEqual(summary["environment_set_count"], 0)
        self.assertTrue(summary["no_supplied_runtime"])

    def test_vendor_terms_and_source_reporting(self) -> None:
        contract = reference.build_contract()
        terms = contract["vendor_terms"]
        self.assertEqual(terms["verified_on"], "2026-11-29")
        self.assertTrue(terms["claims_are_source_reported"])
        self.assertFalse(terms["public_runtime_download_available"])
        self.assertFalse(terms["public_source_available"])
        self.assertFalse(terms["redistribution_rights_confirmed"])
        self.assertFalse(terms["exact_sdk_agreement_present"])
        self.assertIn("https://licensing.zplane.de/licensing", [s["url"] for s in terms["sources"]])
        self.assertIn("https://licensing.zplane.de/technology/elastique", [s["url"] for s in terms["sources"]])
        source_reported = contract["source_reported_evidence"]
        self.assertFalse(source_reported["measured_scores_present"])
        self.assertFalse(source_reported["vendor_output_scored"])

    def test_prototype_not_attempted(self) -> None:
        prototype = reference.build_contract()["prototype"]
        self.assertFalse(prototype["attempted"])
        self.assertFalse(prototype["isolated_adapter_files_present"])
        self.assertFalse(prototype["registered"])
        self.assertEqual(prototype["condition"], reference.REOPEN_CONDITION)

    def test_blocker_and_reopen_are_exact(self) -> None:
        report = reference.build_report()
        self.assertEqual(report["primary_blocker"]["summary"], reference.PRIMARY_BLOCKER_SUMMARY)
        self.assertEqual(report["reopen_condition"], reference.REOPEN_CONDITION)

    def test_boundary_pins_present(self) -> None:
        pins = reference.actual_boundary_pins()
        self.assertEqual(set(pins), set(reference.BOUNDARY_PIN_PATHS))
        for rel, digest in pins.items():
            self.assertEqual(len(digest), 64)
            self.assertTrue(reference.resolve_worktree(rel).is_file())

    def test_sources_manifest_self_consistent(self) -> None:
        self.assertEqual(run.main(["all"]), 0)
        manifest = (HERE / "SOURCES.sha256").read_text(encoding="utf-8")
        self.assertEqual(manifest, reference.sources_manifest())
        self.assertNotIn("  SOURCES.sha256\n", manifest)

    def test_strict_json_rejects_invalid_input(self) -> None:
        with self.assertRaises(reference.ReferenceError):
            reference.loads_strict('{"a":1,"a":2}')
        with self.assertRaises(reference.ReferenceError):
            reference.loads_strict('{"a":1.5}')
        with self.assertRaises(reference.ReferenceError):
            reference.loads_strict("[NaN]")
        with self.assertRaises(reference.ReferenceError):
            reference.loads_strict("\ufeff{}")
        with self.assertRaises(reference.ReferenceError):
            reference.loads_strict("{} trailing")

    def test_verify_script_passes(self) -> None:
        self.assertEqual(run.main(["all"]), 0)
        proc = subprocess.run(
            [sys.executable, str(HERE / "verify.py")],
            cwd=str(reference.WORKTREE),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("PASS verify.py", proc.stdout)


if __name__ == "__main__":
    unittest.main()
