# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for the SDK-MEANVC2 DEFER evidence package."""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import unittest
from pathlib import Path

import reference

HERE = Path(__file__).resolve().parent
REPORT = HERE / "report.json"
SIDECAR = HERE / "report.json.sha256"
PINS = HERE / "SOURCES.sha256"
CONTRACT = HERE / "contract.json"


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = reference.strict_json(REPORT)
        cls.contract = reference.strict_json(CONTRACT)
        cls.generated = reference.canonical_report_bytes(reference.build_report())

    def test_01_report_regenerates_byte_identically(self) -> None:
        self.assertEqual(self.generated, REPORT.read_bytes())

    def test_02_sidecar_matches(self) -> None:
        digest = hashlib.sha256(REPORT.read_bytes()).hexdigest()
        self.assertEqual(SIDECAR.read_text(encoding="utf-8"),
                         f"{digest}  report.json\n")

    def test_03_contract_current(self) -> None:
        self.assertEqual(CONTRACT.read_bytes(), reference.contract_bytes())

    def test_04_status_decision(self) -> None:
        self.assertEqual(self.report["status"], "proposal_only_incomplete")
        self.assertEqual(self.report["evidence_status"], "incomplete")
        self.assertEqual(self.report["qualification_status"], "not_qualified")
        self.assertEqual(self.report["decision"], "DEFER")
        self.assertEqual(self.report["defer_before"], "processor_exposure")
        self.assertTrue(self.report["no_missing_result_qualifies_candidate"])

    def test_05_exact_identity(self) -> None:
        self.assertEqual(self.report["task"], "SDK-MEANVC2")
        self.assertEqual(self.report["title"], "MeanVC2")
        self.assertEqual(self.report["component"], "meanvc2")
        self.assertEqual(self.report["repository"], "audio-sdk")
        self.assertEqual(self.report["mode"], "implementation")
        self.assertEqual(self.report["profile"], "voice")
        self.assertEqual(self.report["base_commit"],
                         "0750a68ab82d892fc432e93120fcb9cb65a327ee")
        self.assertEqual(self.report["branch"], "swarm/SDK-MEANVC2")

    def test_06_boundary_fail_closed(self) -> None:
        boundary = self.report["boundary"]
        for key in (
            "registered", "enabled_by_default", "default_selected",
            "default_provider_change", "descriptor_or_registry_change",
            "public_api_abi_change", "provider_registration",
            "processor_exposure", "c_public_boundary",
            "installed_v0_behavior_changed", "shared_build_or_ci_change",
            "task_board_or_handoff_change", "benchmark_claim",
            "release_claim", "listening_result", "quality_claim",
            "real_corpus_or_weights_included", "asset_bundled",
            "weights_vendored", "native_engine_built", "sdk_data_dir_added",
        ):
            self.assertIs(boundary[key], False, key)
        self.assertTrue(boundary["installed_v0_geometry_preserved"])

    def test_07_installed_v0_geometry(self) -> None:
        installed = self.report["installed_v0"]
        self.assertTrue(installed["unchanged"])
        self.assertEqual(installed["sample_rate_hz"], 16000)
        self.assertEqual(installed["channels"], 1)
        self.assertEqual(installed["sample_format"], "f32")
        self.assertEqual(installed["frame_samples"], 160)
        self.assertEqual(installed["hop_samples"], 160)
        self.assertFalse(installed["behavior_changed"])

    def test_08_board_projection_stable(self) -> None:
        links, digest = reference.board_link_projection()
        self.assertEqual(self.report["board_links"], links)
        self.assertEqual(self.report["board_link_projection_sha256"], digest)
        self.assertNotIn("board_sha256", self.report)
        self.assertNotIn("board_file_sha256", self.report)
        pinned = [raw for _, raw in reference.parse_pin_lines(PINS.read_text())]
        self.assertFalse(any("TASKS.json" in raw for raw in pinned))
        self.assertFalse(any(raw.startswith("source:") for raw in pinned))

    def test_09_asset_absence(self) -> None:
        probe = self.report["asset_probe"]
        self.assertFalse(probe["present"])
        self.assertEqual(probe["found"], [])
        self.assertFalse(probe["bytes_read_by_this_package"])
        self.assertFalse(probe["download_attempted"])
        critical = {item["id"] for item in reference.REQUIRED_ASSETS
                    if item["critical_exact_asset"]}
        self.assertEqual(set(probe["critical_missing_ids"]), critical)
        for item in probe["required"]:
            self.assertIsNone(item["sha256"])
            self.assertIsNone(item["byte_count"])

    def test_10_named_exact_assets(self) -> None:
        names = {item["path"].rsplit("/", 1)[-1]
                 for item in self.report["asset_probe"]["required"]}
        for name in (
            "meanvc2_40ms_40ms.safetensors",
            "meanvc2_120ms_40ms.safetensors",
            "wavlm_large_cfg.pt",
            "wavlm_large_finetune.pth",
        ):
            self.assertIn(name, names)

    def test_11_runtime_absence(self) -> None:
        runtime = self.report["runtime"]
        self.assertFalse(runtime["present"])
        self.assertFalse(runtime["pinned"])
        self.assertFalse(runtime["runtime_invoked"])
        self.assertFalse(runtime["offline_load_verified"])
        self.assertIsNone(runtime["pinned_digest"])

    def test_12_rights_consent_absence(self) -> None:
        rights = self.report["rights_and_consent"]
        self.assertFalse(rights["rights_record_verified"])
        self.assertFalse(rights["consent_record_verified"])
        self.assertFalse(rights["reference_provenance_verified"])
        self.assertFalse(rights["output_use_recorded"])
        self.assertEqual(rights["records_found"], [])

    def test_13_feasibility_blocked(self) -> None:
        feasibility = self.report["feasibility"]
        self.assertEqual(feasibility["verdict"], "blocked")
        self.assertEqual(feasibility["decision"], "DEFER")
        self.assertFalse(feasibility["can_produce_exact_sdk_reference"])

    def test_14_candidate_not_qualified(self) -> None:
        candidate = self.report["candidates"]["meanvc2"]
        self.assertIsNone(candidate["metrics"])
        self.assertFalse(candidate["qualifies_candidate"])
        self.assertFalse(candidate["candidate_output"])
        self.assertFalse(self.report["missing_result"]["qualifies_candidate"])

    def test_15_eight_blocked_gates(self) -> None:
        gates = self.report["gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([gate["id"] for gate in gates],
                         [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(gate["status"] == "blocked" for gate in gates))
        self.assertEqual(self.report["remaining_gates"],
                         [f"RG-0{i}" for i in range(1, 9)])
        self.assertEqual(self.contract["gates"], gates)

    def test_16_voice_rows_blocked(self) -> None:
        cases = self.report["acceptance_profile"]["mapped_cases"]
        self.assertEqual(len(cases), 11)
        for key, value in cases.items():
            self.assertTrue(str(value).startswith("blocked"), key)

    def test_17_historical_results_not_reused(self) -> None:
        history = self.report["acceptance_profile"]["historical_evidence"]
        self.assertTrue(history["prior_records_present"])
        self.assertFalse(history["prior_records_used"])
        self.assertFalse(history["prior_single_pair_results_reused"])
        self.assertFalse(history["qualifies_candidate"])
        self.assertEqual(history["audio_artifacts"], [])
        self.assertEqual(history["metric_artifacts"], [])

    def test_18_identity_harness(self) -> None:
        identity = self.report["harness"]
        self.assertFalse(identity["candidate_processing"])
        self.assertTrue(identity["all_byte_identical"])

    def test_19_invalid_requests_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_requests"]
        self.assertEqual(cases["case_count"], 24)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])

    def test_20_invalid_json_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_json"]
        self.assertEqual(cases["case_count"], 7)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}', '[1,]'):
            with self.assertRaises(ValueError):
                reference.strict_json_loads(payload)

    def test_21_reset_fail_closed(self) -> None:
        reset = self.report["adverse"]["reset"]
        self.assertEqual(reset["case_count"], 8)
        self.assertEqual(reset["accepted_count"], 1)
        self.assertEqual(reset["expected_accepted_count"], 1)
        self.assertTrue(reset["matches_expectation"])
        self.assertFalse(reset["state_owned"])

    def test_22_valid_request_gate(self) -> None:
        gate = self.report["adverse"]["valid_request_gate"]
        self.assertFalse(gate["candidate_call"])
        self.assertEqual(gate["error"], "WEIGHTS_RUNTIME_ABSENT")
        self.assertTrue(gate["fail_closed"])

    def test_23_no_negative_zero_or_nonfinite(self) -> None:
        for token in (b"-0.0", b"NaN", b"Infinity"):
            self.assertNotIn(token, self.generated)

    def test_24_pin_parser_rejects_invalid(self) -> None:
        for bad in ("not-a-line", "a" * 64 + "  source:foo",
                    "a" * 64 + "  worktree:../escape"):
            with self.assertRaises(ValueError):
                reference.parse_pin_lines(bad)

    def test_25_pins_match_bytes(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text())
        self.assertGreater(len(pins), 10)
        for digest, raw in pins:
            self.assertEqual(reference.sha256_file(reference.pin_path(raw)),
                             digest, raw)
        self.assertEqual(PINS.read_bytes(), reference.sources_bytes())

    def test_26_manifest_covers_files(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text())
        names = {Path(raw).name for _, raw in pins}
        for name in reference.EXPECTED_FILES:
            if name != "SOURCES.sha256":
                self.assertIn(name, names, name)

    def test_27_license_headers_and_sidecars(self) -> None:
        for path in sorted(HERE.glob("*.py")):
            head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:4])
            self.assertIn(reference.SPDX_LICENSE_LINE, head)
            self.assertIn(reference.SPDX_COPYRIGHT_LINE, head)
        for name in (
            "contract.json.license", "report.json.license",
            "report.json.sha256.license", "SOURCES.sha256.license",
        ):
            self.assertEqual((HERE / name).read_text(), reference.LICENSE_TEXT)

    def test_28_no_trailing_whitespace(self) -> None:
        for path in sorted(HERE.iterdir()):
            if path.is_file() and path.suffix in {".py", ".json", ".md", ".sha256", ".license"}:
                for number, line in enumerate(
                    path.read_text(encoding="utf-8").splitlines(), 1
                ):
                    self.assertEqual(line, line.rstrip(),
                                     f"{path.name}:{number}")

    def test_29_scope_task_local(self) -> None:
        result = subprocess.run(
            ["git", "-C", str(reference.SDK_ROOT), "status",
             "--porcelain=v1", "--untracked-files=all"],
            capture_output=True,
            text=True,
            check=True,
        )
        for line in result.stdout.splitlines():
            path = line[3:] if len(line) > 3 else ""
            if " -> " in path:
                path = path.split(" -> ", 1)[1]
            if path.strip():
                self.assertTrue(
                    path.strip().startswith(reference.TASK_PREFIX + "/"), path
                )

    def test_30_three_cold_start_passes(self) -> None:
        code = (
            "import sys; sys.path.insert(0, " + repr(str(HERE)) + "); "
            "import reference; sys.stdout.write("
            "reference.sha256(reference.canonical_report_bytes(reference.build_report()))"
            ")"
        )
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
        digests = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-c", code], cwd=HERE, env=env,
                capture_output=True, text=True, check=True
            )
            digests.append(result.stdout.strip())
        self.assertEqual(len(set(digests)), 1)
        self.assertEqual(digests[0],
                         hashlib.sha256(REPORT.read_bytes()).hexdigest())

    def test_31_file_set_exact(self) -> None:
        actual = sorted(path.name for path in HERE.iterdir() if path.is_file())
        self.assertEqual(actual, sorted(reference.EXPECTED_FILES))

    def test_32_negative_claims_false(self) -> None:
        for key, value in self.report["negative_claims"].items():
            self.assertIs(value, False, key)

    def test_33_exact_blockers_and_reopen(self) -> None:
        self.assertEqual(self.report["exact_blockers"],
                         list(reference.EXACT_BLOCKERS))
        self.assertEqual(self.report["reopen_condition"],
                         reference.REOPEN_CONDITION)
        self.assertIn("meanvc2_40ms_40ms.safetensors",
                      self.report["reopen_condition"])
        self.assertIn("consent", self.report["reopen_condition"].lower())

    def test_34_external_observations_not_reused(self) -> None:
        observations = self.report["external_observations"]
        self.assertEqual(len(observations), 6)
        self.assertTrue(all("observed" in item for item in observations))
        self.assertEqual(self.report["source_pins"], {})


if __name__ == "__main__":
    unittest.main()
