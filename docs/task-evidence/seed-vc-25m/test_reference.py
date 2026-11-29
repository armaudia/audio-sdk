# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic unit tests for SDK-SEED-VC-25M DEFER evidence package."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import reference  # noqa: E402
import run  # noqa: E402


class TestSeedVC25M(unittest.TestCase):
    def test_report_schema_and_decision(self) -> None:
        r = reference.build_report()
        self.assertEqual(r["schema_id"], reference.SCHEMA_ID)
        self.assertEqual(r["task"], "SDK-SEED-VC-25M")
        self.assertEqual(r["decision"], "DEFER")
        self.assertEqual(r["status"], "proposal_only_not_qualified")
        self.assertEqual(r["qualification_status"], "not_qualified")
        self.assertEqual(r["profile"], "voice")
        self.assertFalse(r["qualification"]["candidate_qualified"])

    def test_eight_blocked_gates(self) -> None:
        r = reference.build_report()
        self.assertEqual(len(r["release_gates"]), 8)
        self.assertEqual([g["id"] for g in r["release_gates"]], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(g["status"] == "blocked" for g in r["release_gates"]))
        self.assertTrue(r["all_release_gates_blocked"])

    def test_exact_v1_assets_absent(self) -> None:
        r = reference.build_report()
        names = {a["name"] for a in r["exact_v1_assets"]}
        self.assertEqual(names, {"seed-uvit-tat-xlsr-tiny", "XLS-R", "CAMPPlus", "HiFT"})
        self.assertTrue(all(a["present"] is False for a in r["exact_v1_assets"]))
        self.assertTrue(all(a["sha256"] is None and a["byte_count"] is None for a in r["exact_v1_assets"]))

    def test_v2_forbidden_non_substitute(self) -> None:
        r = reference.build_report()
        self.assertTrue(r["no_v2_substitution"])
        self.assertTrue(r["blocker"]["v2_substitution"]["allowed"] is False)
        self.assertIn("non-substitute", r["reopen_condition"].lower())
        v2 = r["v2_neighbor_observation"]
        self.assertFalse(v2["substitution_allowed"])
        self.assertFalse(v2["qualifies_v1"])
        if v2.get("present"):
            self.assertFalse(v2.get("present_locally"))
            self.assertEqual(v2.get("caller_manifest_absent_case"), "ASSET_ABSENT")

    def test_no_runtime_consent_latency(self) -> None:
        b = reference.build_report()["blocker"]
        self.assertEqual(b["runtime_pin"]["status"], "absent_unpinned")
        self.assertEqual(b["consent_provenance"]["status"], "unverified_absent")
        self.assertEqual(b["streaming_latency"]["status"], "unmeasured_absent")

    def test_adverse_fail_closed(self) -> None:
        adverse = reference.adverse_results()
        self.assertTrue(adverse["all_pass"])
        ids = {c["id"] for c in adverse["cases"]}
        self.assertIn("v2_substitute", ids)
        self.assertIn("valid_format_but_assets_absent", ids)

    def test_strict_json_rejects_duplicate_and_nonfinite(self) -> None:
        with self.assertRaises(Exception):
            reference.strict_json_loads('{"a":1,"a":2}')
        with self.assertRaises(Exception):
            reference.strict_json_loads('[NaN]')
        with self.assertRaises(Exception):
            reference.strict_json_loads('[Infinity]')

    def test_board_link_stable_only(self) -> None:
        links, digest = reference.board_link_projection()
        self.assertEqual(links, [reference.EXPECTED_LINK])
        r = reference.build_report()
        self.assertEqual(r["board_link_projection_sha256"], digest)
        self.assertIn("status", r["board_mutable_fields_excluded"])

    def test_deterministic_report_bytes(self) -> None:
        b1 = reference.report_bytes()
        b2 = reference.report_bytes()
        self.assertEqual(b1, b2)
        obj = json.loads(b1.decode("utf-8"))
        self.assertEqual(obj["task"], "SDK-SEED-VC-25M")

    def test_run_check_outputs(self) -> None:
        outputs = run.build_outputs()
        self.assertIn("report", outputs)
        self.assertIn("contract", outputs)
        self.assertTrue(outputs["sidecar"].endswith(b"  report.json\n"))

    def test_boundary_unchanged(self) -> None:
        b = reference.boundary()
        self.assertTrue(b["installed_v0_unchanged"])
        self.assertFalse(b["public_api_abi_changed"])
        self.assertFalse(b["provider_registered"])
        self.assertFalse(b["enabled_by_default"])
        self.assertFalse(b["shared_cmake_changed"])
        self.assertFalse(b["ci_changed"])


if __name__ == "__main__":
    unittest.main()
