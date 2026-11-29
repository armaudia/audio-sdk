# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Tests for the Zencastr laughter-detection feasibility evidence package."""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import reference
import run

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


class StrictJsonTests(unittest.TestCase):
    def test_duplicate_key_rejected(self) -> None:
        with self.assertRaises(reference.ReadinessError):
            reference.read_strict_json_text('{"a": 1, "a": 2}')

    def test_nonfinite_constant_rejected(self) -> None:
        with self.assertRaises(reference.ReadinessError):
            reference.read_strict_json_text('{"a": NaN}')

    def test_float_rejected(self) -> None:
        with self.assertRaises(reference.ReadinessError):
            reference.read_strict_json_text('{"a": 1.5}')

    def test_canonical_bytes_are_sorted_and_terminal_lf(self) -> None:
        data = reference.canonical_bytes({"b": 1, "a": 2})
        self.assertEqual(data, b'{"a":2,"b":1}\n')


class DispositionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.report = reference.build_report()
        self.contract = reference.build_contract()

    def test_identity_and_profile(self) -> None:
        self.assertEqual(self.report["task"], "SDK-ZENCASTR-LAUGHTER-DETECTION")
        self.assertEqual(self.report["component"], "zencastr-laughter-detection")
        self.assertEqual(self.report["branch"], "swarm/SDK-ZENCASTR-LAUGHTER-DETECTION")
        self.assertEqual(self.report["base_commit"],
                         "b76f0788c22a613b60f11d2084f9dc979aaccb04")
        self.assertEqual(self.report["profile"], "rate")
        self.assertEqual(self.report["mode"], "feasibility")
        self.assertEqual(self.report["decision"], "DEFER")
        self.assertEqual(self.report["qualification_status"], "not_qualified")

    def test_eight_gates_all_blocked(self) -> None:
        gates = self.report["gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([g["id"] for g in gates],
                         ["RG-%02d" % n for n in range(1, 9)])
        for gate in gates:
            self.assertIs(gate["status"], "blocked")
            self.assertIs(gate["blocked"], True)
            self.assertIs(gate["qualifies"], False)
            self.assertTrue(gate["reopen_condition"])

    def test_blockers_are_open_with_reopen_actions(self) -> None:
        blockers = self.report["exact_blockers"]
        self.assertEqual(len(blockers), 7)
        for blocker in blockers:
            self.assertIs(blocker["status"], "open")
            self.assertIs(blocker["qualifies"], False)
            self.assertTrue(blocker["required_action"])

    def test_no_exact_encoder_identity(self) -> None:
        encoder = self.report["exact_models"]["event_encoder"]
        self.assertIs(encoder["present"], False)
        self.assertIs(encoder["executed"], False)
        for key in ("exact_encoder_id", "source_revision", "weights_sha256",
                    "weights_byte_count", "onnx_graph_sha256"):
            self.assertIsNone(encoder[key])
        self.assertIn("MIT base encoder", encoder["documented_base_encoder_claim"])
        self.assertIs(encoder["documented_base_encoder_claim"].endswith("(source-reported)"), True)

    def test_laugh_false_alarms_on_speech_are_blocked_with_no_value(self) -> None:
        rows = {row["id"]: row for row in self.report["quality_outcomes"]}
        row = rows["QUAL-01"]
        self.assertEqual(row["outcome"], "laugh_false_alarms_on_speech")
        self.assertIs(row["status"], "blocked")
        self.assertIsNone(row["value"])
        self.assertIs(row["qualifies"], False)
        for row in self.report["quality_outcomes"] + self.report["rate_profile"] + self.report["timing"]:
            self.assertIsNone(row["value"])

    def test_no_detection_quality_claim(self) -> None:
        qual = self.report["qualification"]
        self.assertIs(qual["detection_quality_claim"], False)
        self.assertIs(qual["missing_result_promoted"], False)
        self.assertIs(qual["laugh_false_alarms_on_speech_measured"], False)
        boundary = self.report["boundary"]
        self.assertIs(boundary["installed_v0_unchanged"], True)
        self.assertIs(boundary["no_public_api_abi"], True)
        self.assertIs(boundary["no_provider_registration"], True)
        self.assertIs(boundary["no_benchmark_release_or_listening_claim"], True)
        self.assertIs(boundary["no_detection_quality_claim"], True)

    def test_absence_probes_all_absent(self) -> None:
        summary = self.report["absence_evidence"]["summary"]
        self.assertIs(summary["all_probes_absent"], True)
        self.assertEqual(summary["present_count"], 0)
        self.assertIs(summary["model_executed"], False)
        self.assertIs(summary["audio_read"], False)
        self.assertIs(summary["network_used"], False)
        self.assertEqual(summary["workspace_probe_count"], 5)
        self.assertEqual(summary["external_probe_count"], 6)

    def test_board_identity_excludes_mutable_status(self) -> None:
        identity = self.report["linked_row_identity"]
        self.assertIs(identity["mutable_fields_gate"], False)
        self.assertIs(identity["board_file_pinned"], False)
        self.assertNotIn("status", identity["projected_fields"])
        self.assertNotIn("status", reference.BOARD_ROW_FIELDS)
        row = [r for r in identity["linked_rows"] if r["id"] == reference.TASK][0]
        self.assertEqual(set(row), set(reference.BOARD_ROW_FIELDS))

    def test_contract_and_report_digests(self) -> None:
        self.assertEqual(self.report["contract_sha256"],
                         hashlib.sha256(reference.canonical_bytes(self.contract)).hexdigest())
        reference.validate_contract(self.contract)
        reference.validate_report(self.report)


class RejectionTests(unittest.TestCase):
    def test_tampered_pin_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "doc.txt").write_bytes(b"abc")
            with self.assertRaises(reference.ReadinessError):
                reference._check_pins(root, {"doc.txt": "0" * 64}, "source")

    def test_forced_quality_value_rejected(self) -> None:
        report = reference.build_report()
        report["quality_outcomes"][0]["value"] = 0.0
        with self.assertRaises(reference.ReadinessError):
            reference.validate_report(report)

    def test_forced_gate_open_rejected(self) -> None:
        report = reference.build_report()
        report["gates"][0]["status"] = "closed"
        with self.assertRaises(reference.ReadinessError):
            reference.validate_report(report)


class ColdStartTests(unittest.TestCase):
    def test_three_cold_starts_are_byte_identical(self) -> None:
        committed = tuple(
            (HERE / name).read_bytes()
            for name in ("contract.json", "report.json", "report.json.sha256", "SOURCES.sha256")
        )
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
        script = (
            "import sys; sys.path.insert(0, %r); "
            "import reference; sys.stdout.buffer.write("
            "reference.canonical_bytes(reference.build_report()))" % str(HERE)
        )
        outputs = []
        for _ in range(3):
            process = subprocess.run([sys.executable, "-c", script],
                                     capture_output=True, env=env)
            self.assertEqual(process.returncode, 0, process.stderr.decode("utf-8", "replace"))
            outputs.append(process.stdout)
        self.assertEqual(len(set(outputs)), 1)
        self.assertEqual(outputs[0], committed[1])

    def test_sources_manifest_is_byte_identical(self) -> None:
        self.assertEqual((HERE / "SOURCES.sha256").read_bytes(), run.sources_bytes())


if __name__ == "__main__":
    unittest.main()
