# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for SDK-PIPE-OFFLINE task-local DEFER evidence package."""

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
DEEPFILTER_REPORT_SHA = "20a148d96571a53efddff972752de25f45d0b3b83702ec87c58bb658585284d2"
LOUDNORM_REPORT_SHA = "186639e731d78ea00939c5491311c599fb63d1c563777588ff186320aa311e4d"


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
        self.assertEqual(self.report["defer_before"], "pipeline_recipe_exposure")
        self.assertTrue(self.report["no_missing_result_qualifies_candidate"])

    def test_05_required_keys(self) -> None:
        for key in (
            "exact_blockers", "reopen_condition", "external_observations",
            "dependency_state", "exact_assets", "absence_audit", "pipeline",
        ):
            self.assertIn(key, self.report)

    def test_06_boundary_fail_closed(self) -> None:
        boundary = self.report["boundary"]
        for key in (
            "registered", "enabled_by_default", "default_selected", "public_api_abi_change",
            "provider_registration", "pipeline_recipe_exposure", "processor_exposure",
            "c_public_boundary", "installed_v0_behavior_changed",
            "descriptor_or_registry_change", "shared_build_or_ci_change",
            "task_board_or_handoff_change", "other_task_evidence_changed",
            "real_corpus_or_weights_included", "approved_intake_present",
            "pinned_runtime_staged", "permitted_cohort_present",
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

    def test_08_base_branch_and_mode(self) -> None:
        self.assertEqual(self.report["base_commit"], reference.BASE_COMMIT)
        self.assertEqual(self.report["branch"], reference.BRANCH)
        self.assertEqual(self.report["mode"], "pipeline")
        self.assertEqual(self.report["profile"], "pipeline")
        self.assertEqual(self.report["task"], reference.TASK)
        self.assertEqual(self.report["component"], "pipe-offline")
        self.assertIsNone(self.report["board_component"])

    def test_09_board_projection_stable(self) -> None:
        links, digest = reference.board_link_projection()
        self.assertEqual(self.report["board_links"], links)
        self.assertEqual(self.report["board_link_projection_sha256"], digest)
        self.assertNotIn("board_sha256", self.report)
        pinned = [raw for _, raw in reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))]
        self.assertFalse(any("TASKS.json" in raw for raw in pinned))
        self.assertFalse(any(raw.startswith("source:") for raw in pinned))

    def test_10_dependency_states_exact(self) -> None:
        state = self.report["dependency_state"]
        self.assertTrue(state["all_board_statuses_done"])
        self.assertTrue(state["all_review_decisions_approved"])
        self.assertFalse(state["any_dependency_qualifies_pipeline_stage"])
        self.assertTrue(state["board_done_is_not_capability_admission"])
        records = state["dependencies"]
        self.assertEqual(
            [item["task_id"] for item in records],
            [
                "BENCH-FND-CHECK", "SDK-DEEPFILTERNET3-V0-5-6",
                "SDK-EBU-R128-FFMPEG-LOUDNORM", "SDK-FND-NN",
            ],
        )
        for item in records:
            self.assertEqual(item["status"], "done", item["task_id"])
            self.assertEqual(item["review_decision"], "approved", item["task_id"])
            self.assertFalse(item["qualifies_pipeline_stage"], item["task_id"])
            self.assertEqual(
                item["projection_sha256"],
                reference.sha256(reference.canonical_bytes(reference.dependency_projection(item))),
            )

    def test_11_blocking_dependency_exact_defer_state(self) -> None:
        blocking = self.report["dependency_state"]["blocking_dependency"]
        self.assertEqual(blocking["board_status"], "done")
        self.assertEqual(blocking["package_decision"], "DEFER")
        self.assertEqual(blocking["package_status"], "proposal_only_incomplete")
        self.assertEqual(blocking["package_qualification"], "not_qualified")
        self.assertEqual(blocking["board_head"], "5eb23cef8258ec1e6d069bf72f43c3b911d2013f")
        self.assertEqual(blocking["report_sha256"], DEEPFILTER_REPORT_SHA)
        self.assertEqual(blocking["gates_blocked"], 8)
        self.assertEqual(blocking["rights_status"], "Weights not cleared.")
        self.assertFalse(blocking["approved_intake_present"])
        self.assertFalse(blocking["pinned_runtime_staged"])
        self.assertFalse(blocking["permitted_matched_cohort_present"])

    def test_12_exact_asset_metadata(self) -> None:
        assets = self.report["exact_assets"]
        self.assertEqual(assets["config.ini"]["observed_byte_count"], 2067)
        self.assertEqual(assets["config.ini"]["observed_sha256"], CONFIG_SHA)
        self.assertEqual(assets["model_120.ckpt.best"]["observed_byte_count"], 8714073)
        self.assertEqual(assets["model_120.ckpt.best"]["observed_sha256"], CHECKPOINT_SHA)
        for asset in assets.values():
            self.assertFalse(asset["bytes_read_by_this_package"])
            self.assertFalse(asset["bytes_in_sdk_worktree"])
            self.assertFalse(asset["download_attempted"])

    def test_13_absence_audit(self) -> None:
        audit = self.report["absence_audit"]
        summary = audit["summary"]
        for key in (
            "approved_intake_found", "pinned_runtime_staged_in_sdk",
            "permitted_cohort_found", "built_in_pipeline_provider_found",
        ):
            self.assertIs(summary[key], False, key)
        self.assertTrue(summary["rights_uncleared"])
        self.assertTrue(summary["loudness_tool_unavailable"])
        self.assertEqual(len(audit["probes"]), 14)
        self.assertEqual([probe["id"] for probe in audit["probes"]], [f"AP-{i:02d}" for i in range(1, 15)])

    def test_14_asset_probe_absent(self) -> None:
        probe = self.report["sdk_worktree_asset_probe"]
        self.assertFalse(probe["present"])
        self.assertEqual(probe["found"], [])
        self.assertFalse(self.report["asset"]["present_in_sdk_worktree"])
        self.assertFalse(self.report["asset"]["bytes_read_by_this_package"])
        self.assertFalse(self.report["asset"]["download_attempted"])
        self.assertFalse(self.report["asset"]["admitted"])

    def test_15_runtime_absent(self) -> None:
        runtime = self.report["runtime"]
        for key in (
            "present_in_sdk_worktree", "sdk_consumable_runtime_present",
            "pinned_runtime_staged_in_sdk", "approved_runner_stage_present",
            "vendor_runtime_invoked", "execution_attempted",
        ):
            self.assertIs(runtime[key], False, key)
        self.assertIsNone(runtime["pinned_runtime_digest"])

    def test_16_decoder_and_normalization_absent(self) -> None:
        decoder = self.report["decoder"]
        self.assertIsNone(decoder["decoder_tool_id"])
        self.assertIsNone(decoder["decoder_sha256"])
        self.assertFalse(decoder["input_file_present"])
        self.assertFalse(decoder["length_and_valid_intervals_measured"])
        norm = self.report["normalization"]
        self.assertIsNone(norm["tool_sha256"])
        self.assertIsNone(norm["measured_lufs"])
        self.assertIsNone(norm["measured_true_peak"])
        self.assertFalse(norm["independent_meter_present"])

    def test_17_feasibility_blocked(self) -> None:
        feasibility = self.report["feasibility"]
        self.assertEqual(feasibility["verdict"], "blocked")
        self.assertEqual(feasibility["decision"], "DEFER")
        self.assertFalse(feasibility["can_produce_exact_pipeline_reference"])
        self.assertTrue(feasibility["conjuncts"]["dependencies_board_done"])
        self.assertFalse(feasibility["conjuncts"]["blocking_dependency_qualified"])

    def test_18_candidate_not_qualified(self) -> None:
        candidate = self.report["candidates"]["pipe_offline"]
        self.assertIsNone(candidate["metrics"])
        self.assertIsNone(candidate["loudness_lufs"])
        self.assertFalse(candidate["qualifies_candidate"])
        self.assertFalse(candidate["candidate_output"])
        self.assertFalse(self.report["missing_result"]["qualifies_candidate"])

    def test_19_eight_blocked_gates(self) -> None:
        gates = self.report["gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([gate["id"] for gate in gates], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(gate["status"] == "blocked" for gate in gates))
        self.assertEqual(self.report["remaining_gates"], [f"RG-0{i}" for i in range(1, 9)])

    def test_20_identity_harness(self) -> None:
        identity = self.report["harness"]["identity_control"]
        self.assertFalse(identity["candidate_processing"])
        self.assertTrue(identity["all_byte_identical"])

    def test_21_stage_order_control(self) -> None:
        control = self.report["pipeline"]["stage_order_control"]
        self.assertFalse(control["execution_attempted"])
        self.assertTrue(control["all_cases_match"])
        self.assertEqual(control["stages"], list(reference.STAGES))
        self.assertEqual(self.report["pipeline"]["stage_status"], {stage: "blocked_not_executed" for stage in reference.STAGES})
        self.assertFalse(self.report["pipeline"]["execution_attempted"])

    def test_22_invalid_requests_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_requests"]
        self.assertEqual(cases["case_count"], 26)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertEqual(cases["manifest_valid_count"], 1)
        self.assertTrue(cases["all_rejected"])
        self.assertFalse(reference.admit_request(reference._valid_request())["accepted"])

    def test_23_invalid_json_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_json"]
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '[1,]', '{"a":1} 1'):
            with self.assertRaises(Exception):
                reference.strict_json_loads(payload)

    def test_24_lifecycle_fail_closed(self) -> None:
        lifecycle = self.report["adverse"]["lifecycle"]
        self.assertTrue(str(lifecycle["closed_process"]).startswith("rejected"))
        self.assertTrue(str(lifecycle["finished_process"]).startswith("rejected"))
        self.assertEqual(lifecycle["valid_reset"], "ok")
        self.assertTrue(lifecycle["invalid_never_advances_state"])

    def test_25_no_negative_zero_or_nonfinite(self) -> None:
        for token in (b"-0.0", b"NaN", b"Infinity"):
            self.assertNotIn(token, self.generated)

    def test_26_pin_parser_rejects_invalid(self) -> None:
        for bad in ("not-a-line", "a" * 64 + "  source:foo", "a" * 64 + "  worktree:../escape"):
            with self.assertRaises(ValueError):
                reference.parse_pin_lines(bad)

    def test_27_pins_match_bytes(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        self.assertTrue(pins)
        for digest, raw in pins:
            self.assertEqual(reference.sha256(reference.pin_path(raw).read_bytes()), digest, raw)
        self.assertEqual(PINS.read_bytes(), reference.sources_bytes())

    def test_28_manifest_covers_files(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        names = {Path(raw).name for _, raw in pins}
        for name in reference.EXPECTED_FILES:
            if name != "SOURCES.sha256":
                self.assertIn(name, names, name)

    def test_29_license_headers_and_sidecars(self) -> None:
        for path in sorted(HERE.glob("*.py")):
            head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:4])
            self.assertIn(reference.SPDX_LICENSE_LINE, head)
            self.assertIn(reference.SPDX_COPYRIGHT_LINE, head)
        for name in ("contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license"):
            self.assertEqual((HERE / name).read_text(encoding="utf-8"), reference.LICENSE_TEXT)

    def test_30_no_trailing_whitespace(self) -> None:
        for path in sorted(HERE.iterdir()):
            if path.is_file() and path.suffix in {".py", ".json", ".md", ".sha256", ".license"}:
                for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    self.assertEqual(line, line.rstrip(), f"{path.name}:{number}")

    def test_31_scope_task_local(self) -> None:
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

    def test_32_three_cold_start_passes(self) -> None:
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

    def test_33_file_set_exact(self) -> None:
        actual = sorted(path.name for path in HERE.iterdir() if path.is_file())
        self.assertEqual(actual, sorted(reference.EXPECTED_FILES))

    def test_34_negative_claims_false(self) -> None:
        for key, value in self.report["negative_claims"].items():
            self.assertIs(value, False, key)

    def test_35_exact_blockers_and_reopen(self) -> None:
        self.assertEqual(len(self.report["exact_blockers"]), 6)
        combined = " ".join(self.report["exact_blockers"]) + " " + self.report["reopen_condition"]
        for token in (CONFIG_SHA, CHECKPOINT_SHA, "Weights not cleared.", DEEPFILTER_REPORT_SHA, LOUDNORM_REPORT_SHA, "permitted paired and unpaired"):
            self.assertIn(token, combined)

    def test_36_profile_mapped(self) -> None:
        profile = self.report["acceptance_profile"]
        self.assertEqual(profile["profile"], "pipeline")
        self.assertEqual(profile["required_execution"], "not_performed")
        self.assertIn("stage_ordering_and_acceptance", profile["mapped_cases"])
        self.assertFalse(profile["mapped_cases"]["paired_and_unpaired_quality_reports"]["candidate_scored"])

    def test_37_clock_and_buffers_unmeasured(self) -> None:
        clock = self.report["clock"]
        self.assertIsNone(clock["measured_stage_time_ns"])
        self.assertIsNone(clock["measured_end_to_end_availability_ns"])
        self.assertTrue(clock["source_timestamps_are_not_availability_evidence"])
        buffers = self.report["buffers"]
        self.assertFalse(buffers["backpressure_measured"])
        self.assertFalse(buffers["paced_workload_measured"])
        self.assertEqual(buffers["worker_count"], 0)


if __name__ == "__main__":
    unittest.main()
