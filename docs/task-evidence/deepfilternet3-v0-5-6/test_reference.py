# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for SDK-DEEPFILTERNET3-V0-5-6 DEFER evidence package."""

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
CONFIG_SHA = "415eb925d44990d938fb739f514aa3662c1ec0ea836cff044fa1291b82cb4290"
CHECKPOINT_SHA = "23b92884f63ccf54bb026014604625ab231657b6480df65db4095c4c171e6003"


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
        self.assertEqual(SIDECAR.read_text(encoding="utf-8"), f"{digest}  report.json\n")

    def test_03_contract_current(self) -> None:
        self.assertEqual(CONTRACT.read_bytes(), reference.contract_bytes())

    def test_04_status_decision(self) -> None:
        self.assertEqual(self.report["status"], "proposal_only_incomplete")
        self.assertEqual(self.report["evidence_status"], "incomplete")
        self.assertEqual(self.report["qualification_status"], "not_qualified")
        self.assertEqual(self.report["decision"], "DEFER")
        self.assertEqual(self.report["defer_before"], "processor_exposure")
        self.assertTrue(self.report["no_missing_result_qualifies_candidate"])

    def test_05_required_keys(self) -> None:
        for key in ("exact_blockers", "reopen_condition", "external_observations", "exact_assets", "absence_audit"):
            self.assertIn(key, self.report)

    def test_06_boundary_fail_closed(self) -> None:
        boundary = self.report["boundary"]
        for key in (
            "registered", "enabled_by_default", "default_selected", "public_api_abi_change",
            "provider_registration", "processor_exposure", "c_public_boundary",
            "installed_v0_behavior_changed", "descriptor_or_registry_change",
            "shared_build_or_ci_change", "task_board_or_handoff_change",
            "real_corpus_or_weights_included", "approved_intake_present",
            "pinned_runtime_staged", "permitted_matched_cohort_present",
        ):
            self.assertIs(boundary[key], False, key)
        self.assertTrue(boundary["installed_v0_geometry_preserved"])
        self.assertTrue(boundary["own_handoff_only"])

    def test_07_v0_geometry(self) -> None:
        fmt = self.report["format"]
        self.assertEqual(fmt["sample_rate_hz"], 16000)
        self.assertEqual(fmt["channels"], 1)
        self.assertEqual(fmt["sample_format"], "f32")
        self.assertEqual(fmt["frame_samples"], 160)
        self.assertEqual(fmt["hop_samples"], 160)
        self.assertEqual(fmt["content_delay_samples"], 0)

    def test_08_base_commit_branch_and_mode(self) -> None:
        self.assertEqual(self.report["base_commit"], reference.BASE_COMMIT)
        self.assertEqual(self.report["branch"], reference.BRANCH)
        self.assertEqual(self.report["mode"], "implementation")
        self.assertEqual(self.report["task"], reference.TASK)
        self.assertEqual(self.report["component"], reference.COMPONENT)

    def test_09_board_projection_stable(self) -> None:
        links, digest = reference.board_link_projection()
        self.assertEqual(self.report["board_links"], links)
        self.assertEqual(self.report["board_link_projection_sha256"], digest)
        self.assertNotIn("board_sha256", self.report)
        pinned = [raw for _, raw in reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))]
        self.assertFalse(any("TASKS.json" in raw for raw in pinned))
        self.assertFalse(any(raw.startswith("source:") for raw in pinned))

    def test_10_exact_asset_metadata(self) -> None:
        assets = self.report["exact_assets"]
        self.assertEqual(assets["config.ini"]["observed_byte_count"], 2067)
        self.assertEqual(assets["config.ini"]["observed_sha256"], CONFIG_SHA)
        self.assertEqual(assets["model_120.ckpt.best"]["observed_byte_count"], 8714073)
        self.assertEqual(assets["model_120.ckpt.best"]["observed_sha256"], CHECKPOINT_SHA)
        for asset in assets.values():
            self.assertFalse(asset["bytes_read_by_this_package"])
            self.assertFalse(asset["bytes_in_sdk_worktree"])
            self.assertFalse(asset["download_attempted"])

    def test_11_absence_audit(self) -> None:
        audit = self.report["absence_audit"]
        summary = audit["summary"]
        self.assertFalse(summary["approved_intake_found"])
        self.assertFalse(summary["pinned_runtime_staged_in_sdk"])
        self.assertFalse(summary["permitted_matched_cohort_found"])
        self.assertTrue(summary["caller_adapter_outside_sdk_only"])
        self.assertTrue(summary["rights_uncleared"])
        self.assertEqual(len(audit["probes"]), 12)
        self.assertEqual(
            [probe["id"] for probe in audit["probes"]],
            [f"AP-0{i}" for i in range(1, 10)] + ["AP-10", "AP-11", "AP-12"],
        )

    def test_12_asset_probe_absent(self) -> None:
        probe = self.report["sdk_worktree_asset_probe"]
        self.assertFalse(probe["present"])
        self.assertEqual(probe["found"], [])
        self.assertFalse(self.report["asset"]["present_in_sdk_worktree"])
        self.assertFalse(self.report["asset"]["bytes_read_by_this_package"])
        self.assertFalse(self.report["asset"]["download_attempted"])
        self.assertFalse(self.report["asset"]["admitted"])

    def test_13_runtime_absent(self) -> None:
        runtime = self.report["runtime"]
        for key in (
            "present_in_sdk_worktree", "sdk_consumable_runtime_present",
            "pinned_runtime_staged_in_sdk", "approved_runner_stage_present",
            "vendor_runtime_invoked", "execution_attempted",
        ):
            self.assertIs(runtime[key], False, key)
        self.assertIsNone(runtime["pinned_runtime_digest"])

    def test_14_feasibility_blocked(self) -> None:
        feasibility = self.report["feasibility"]
        self.assertEqual(feasibility["verdict"], "blocked")
        self.assertEqual(feasibility["decision"], "DEFER")
        self.assertFalse(feasibility["can_produce_exact_sdk_reference"])
        self.assertTrue(feasibility["conjuncts"]["exact_external_bytes_hashed"])
        self.assertFalse(feasibility["conjuncts"]["rights_cleared"])

    def test_15_candidate_not_qualified(self) -> None:
        candidate = self.report["candidates"]["deepfilternet3_v0_5_6"]
        self.assertIsNone(candidate["metrics"])
        self.assertFalse(candidate["qualifies_candidate"])
        self.assertFalse(candidate["candidate_output"])
        self.assertFalse(self.report["missing_result"]["qualifies_candidate"])

    def test_16_eight_blocked_gates(self) -> None:
        gates = self.report["gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([gate["id"] for gate in gates], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(gate["status"] == "blocked" for gate in gates))
        self.assertEqual(self.report["remaining_gates"], [f"RG-0{i}" for i in range(1, 9)])

    def test_17_identity_harness(self) -> None:
        identity = self.report["harness"]["identity_control"]
        self.assertFalse(identity["candidate_processing"])
        self.assertTrue(identity["all_byte_identical"])

    def test_18_invalid_requests_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_requests"]
        self.assertEqual(cases["case_count"], 20)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertEqual(cases["manifest_valid_count"], 1)
        self.assertTrue(cases["all_rejected"])
        self.assertFalse(reference.admit_request(reference._valid_request())["accepted"])

    def test_19_invalid_json_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_json"]
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '[1,]', '{"a":1} 1'):
            with self.assertRaises(Exception):
                reference.strict_json_loads(payload)

    def test_20_lifecycle_fail_closed(self) -> None:
        lifecycle = self.report["adverse"]["lifecycle"]
        self.assertTrue(str(lifecycle["closed_process"]).startswith("rejected"))
        self.assertTrue(str(lifecycle["finished_process"]).startswith("rejected"))
        self.assertEqual(lifecycle["valid_reset"], "ok")
        self.assertTrue(lifecycle["invalid_never_advances_state"])

    def test_21_no_negative_zero_or_nonfinite(self) -> None:
        for token in (b"-0.0", b"NaN", b"Infinity"):
            self.assertNotIn(token, self.generated)

    def test_22_pin_parser_rejects_invalid(self) -> None:
        for bad in ("not-a-line", "a" * 64 + "  source:foo", "a" * 64 + "  worktree:../escape"):
            with self.assertRaises(ValueError):
                reference.parse_pin_lines(bad)

    def test_23_pins_match_bytes(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        self.assertTrue(pins)
        for digest, raw in pins:
            self.assertEqual(reference.sha256(reference.pin_path(raw).read_bytes()), digest, raw)
        self.assertEqual(PINS.read_bytes(), reference.sources_bytes())

    def test_24_manifest_covers_files(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        names = {Path(raw).name for _, raw in pins}
        for name in reference.EXPECTED_FILES:
            if name != "SOURCES.sha256":
                self.assertIn(name, names, name)

    def test_25_license_headers_and_sidecars(self) -> None:
        for path in sorted(HERE.glob("*.py")):
            head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:4])
            self.assertIn(reference.SPDX_LICENSE_LINE, head)
            self.assertIn(reference.SPDX_COPYRIGHT_LINE, head)
        for name in ("contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license"):
            self.assertEqual((HERE / name).read_text(encoding="utf-8"), reference.LICENSE_TEXT)

    def test_26_no_trailing_whitespace(self) -> None:
        for path in sorted(HERE.iterdir()):
            if path.is_file() and path.suffix in {".py", ".json", ".md", ".sha256", ".license"}:
                for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    self.assertEqual(line, line.rstrip(), f"{path.name}:{number}")

    def test_27_scope_task_local(self) -> None:
        result = subprocess.run(
            ["git", "-C", str(reference.SDK_ROOT), "status", "--porcelain=v1", "--untracked-files=all"],
            capture_output=True, text=True, check=True,
        )
        for line in result.stdout.splitlines():
            path = line[3:] if len(line) > 3 else ""
            if " -> " in path:
                path = path.split(" -> ", 1)[1]
            if path:
                self.assertTrue(path.startswith(reference.TASK_PREFIX + "/"), path)

    def test_28_three_cold_start_passes(self) -> None:
        code = (
            "import sys; sys.path.insert(0, " + repr(str(HERE)) + "); "
            "import reference; sys.stdout.write(reference.sha256(reference.canonical_report_bytes(reference.build_report())))"
        )
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
        digests = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-c", code], cwd=HERE, env=env,
                capture_output=True, text=True, check=True,
            )
            digests.append(result.stdout.strip())
        self.assertEqual(len(set(digests)), 1)
        self.assertEqual(digests[0], hashlib.sha256(REPORT.read_bytes()).hexdigest())

    def test_29_file_set_exact(self) -> None:
        actual = sorted(path.name for path in HERE.iterdir() if path.is_file())
        self.assertEqual(actual, sorted(reference.EXPECTED_FILES))

    def test_30_negative_claims_false(self) -> None:
        for key, value in self.report["negative_claims"].items():
            self.assertIs(value, False, key)

    def test_31_exact_blockers_and_reopen(self) -> None:
        self.assertEqual(len(self.report["exact_blockers"]), 5)
        combined = " ".join(self.report["exact_blockers"]) + " " + self.report["reopen_condition"]
        for token in (CONFIG_SHA, CHECKPOINT_SHA, "Weights not cleared", "permitted matched"):
            self.assertIn(token, combined)

    def test_32_profile_mapped(self) -> None:
        profile = self.report["acceptance_profile"]
        self.assertEqual(profile["profile"], "enhancement")
        self.assertIn("paired_si_sdr_stoi", profile["mapped_cases"])
        self.assertFalse(profile["mapped_cases"]["paired_si_sdr_stoi"]["candidate_scored"])


if __name__ == "__main__":
    unittest.main()
