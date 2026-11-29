# SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for SDK-ZIPENHANCER-S deterministic blocker evidence."""

from __future__ import annotations

import inspect
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import reference  # noqa: E402


class ReferenceTest(unittest.TestCase):
    def test_canonical_json_is_strict(self) -> None:
        obj = {"b": 2, "a": {"z": "x"}}
        self.assertEqual(
            reference.canonical_bytes(obj),
            b'{"a":{"z":"x"},"b":2}\n',
        )
        path = reference.HERE / "contract.json"
        self.assertEqual(reference.load_strict_json(path), reference.build_contract())

    def test_stable_linked_row_identity(self) -> None:
        identity = reference.linked_row_identity()
        self.assertEqual(identity["projection"]["id"], reference.TASK)
        self.assertEqual(identity["projection_sha256"], reference.OWN_ROW_SHA256)
        self.assertEqual(identity["linked_rows_sha256"], reference.LINKED_ROWS_SHA256)
        self.assertIs(identity["mutable_board_hash_used"], False)

    def test_release_gates_all_blocked(self) -> None:
        gates = reference.build_contract()["release_gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([g["id"] for g in gates], [f"RG-0{i}" for i in range(1, 9)])
        for gate in gates:
            self.assertEqual(gate["status"], "blocked")
            self.assertIs(gate["qualifies"], False)
            self.assertTrue(gate["reopen_condition"])

    def test_boundary_and_exact_blocker(self) -> None:
        contract = reference.build_contract()
        for key in (
            "installed_v0_unchanged",
            "no_public_api_abi_change",
            "no_provider_registration_or_default",
            "no_shared_cmake_ci_board_or_handoff_change",
            "no_benchmark_release_or_listening_claim",
        ):
            self.assertIs(contract["boundary"][key], True)
        self.assertEqual(contract["exact_external_blocker"], reference.EXACT_EXTERNAL_BLOCKER)
        self.assertEqual(contract["reopen_condition"], reference.REOPEN_CONDITION)
        self.assertIn("All eight release gates", reference.REOPEN_CONDITION)

    def test_report_digest_and_sources_manifest(self) -> None:
        report = reference.build_report()
        self.assertNotIn("report_sha256", report)
        canonical = reference.canonical_bytes(report)
        digest = reference.sha256_bytes(canonical)
        sidecar = (reference.HERE / "report.json.sha256").read_text(encoding="utf-8")
        self.assertEqual(sidecar, f"{digest}  report.json\n")
        self.assertEqual((reference.HERE / "report.json").read_bytes(), canonical)
        manifest = reference.sources_manifest()
        self.assertEqual((reference.HERE / "SOURCES.sha256").read_text(encoding="utf-8"), manifest)
        for line in manifest.splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(reference.sha256_file(reference.HERE / name), digest)

    def test_absence_probe_is_fail_closed(self) -> None:
        absence = reference.probe_absence()
        self.assertTrue(absence["all_in_repo_assets_absent"])
        self.assertEqual(absence["unexpected_package_files"], [])
        for key in (
            "model_import_attempted",
            "model_load_attempted",
            "audio_read_attempted",
            "download_attempted",
            "runtime_execution_attempted",
        ):
            self.assertIs(absence[key], False)

    def test_no_external_workspace_resolution(self) -> None:
        source = inspect.getsource(reference)
        self.assertNotIn("AUDIO_ROOT", source)
        self.assertNotIn("resolve_source", source)
        self.assertNotIn("audio-benchmark-platform/plan/swarm/TASKS.json", source.replace(
            '"mutable_board_path": "audio-benchmark-platform/plan/swarm/TASKS.json",', ""
        ))


if __name__ == "__main__":
    unittest.main()
