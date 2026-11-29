# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic unittest checks for the SDK-PIPE-VOICE DEFER evidence package."""

from __future__ import annotations

import hashlib
import unittest

import reference as ref


class IdentityTests(unittest.TestCase):
    def test_exact_identity(self) -> None:
        self.assertEqual(ref.TASK, "SDK-PIPE-VOICE")
        self.assertEqual(ref.COMPONENT, "pipe-voice")
        self.assertEqual(ref.BRANCH, "swarm/SDK-PIPE-VOICE")
        self.assertEqual(ref.BASE_COMMIT, "54ebaf888db0ea21e92df7f8fe964d528bc20b27")
        self.assertEqual(ref.PROTOCOL_TEMPLATE_BASE_COMMIT, "b76f0788c22a613b60f11d2084f9dc979aaccb04")
        self.assertEqual((ref.MODE, ref.PROFILE, ref.SECONDARY_PROFILE), ("pipeline", "voice", "pipeline"))
        self.assertEqual(ref.DECISION, "DEFER")
        self.assertEqual(ref.QUALIFICATION_STATUS, "not_qualified")

    def test_board_link_is_stable_identity_only(self) -> None:
        links, digest = ref.board_link_projection()
        self.assertEqual(links, [{
            "task_id": ref.TASK, "title": ref.TITLE, "mode": ref.MODE,
            "repository": ref.REPOSITORY, "component": None,
        }])
        self.assertEqual(ref.LINK_FIELDS, ("task_id", "title", "mode", "repository", "component"))
        self.assertEqual(len(digest), 64)
        self.assertNotIn("status", ref.LINK_FIELDS)
        self.assertIn("status", ref.MUTABLE_FIELDS_EXCLUDED)


class DependencyTests(unittest.TestCase):
    def test_all_declared_prerequisites_verified(self) -> None:
        state = ref.dependency_state()
        self.assertEqual(len(ref.DEPENDENCIES), 5)
        self.assertEqual(
            [item["id"] for item in ref.DEPENDENCIES],
            ["BENCH-FND-CHECK", "SDK-FND-NN", "SDK-PEAK-LIMITER-REFERENCE",
             "SDK-MEANVC2", "SDK-SEED-VC-25M"],
        )
        self.assertTrue(state["all_dependencies_board_done"])
        self.assertTrue(state["all_dependencies_review_approved"])
        self.assertTrue(state["two_voice_dependencies_done_as_defer_packages"])
        self.assertFalse(state["exact_asset_promotion_from_done_status"])
        self.assertTrue(state["qualification_prerequisites_still_absent"])
        self.assertFalse(state["board_file_hashed_or_pinned"])

    def test_voice_dependency_pins_are_exact(self) -> None:
        expected = {
            "SDK-MEANVC2": ("8146dc3894a345bfa8b334512c7c8e5694ec3cf0",
                            "28b6ba69335d2880ccdd66e5388e1808fd3f27e526a776c278a6c74f5002dbab"),
            "SDK-SEED-VC-25M": ("398eaab36064db5be6ab8239bfbe648cf5fe7449",
                                "bb1f31305e6f5ff3d771fd96f2d4743823080d66d48470ab5a9c93f40d5fa7a9"),
        }
        for item in ref.DEPENDENCIES:
            if item["id"] not in expected:
                continue
            head, report_digest = expected[item["id"]]
            self.assertEqual(item["evidence_head_sha"], head)
            self.assertEqual(item["candidate_qualification"], "DEFER_not_qualified")
            self.assertEqual(item["report_sha256"], report_digest)
            self.assertEqual(ref.BOUNDARY_PINS[item["evidence_pin"]], report_digest)
            self.assertEqual(
                hashlib.sha256((ref.SDK_ROOT / item["evidence_pin"].split(":", 1)[1]).read_bytes()).hexdigest(),
                report_digest,
            )


class AbsenceTests(unittest.TestCase):
    def test_exact_assets_and_records_absent(self) -> None:
        probe = ref.absence_probe()
        self.assertEqual(probe["status"], "blocked_exact_evidence_absent")
        self.assertEqual(probe["found"], [])
        self.assertEqual(len(probe["required_assets"]), 12)
        for item in probe["required_assets"]:
            self.assertEqual(item["status"], "absent")
            self.assertIsNone(item["sha256"])
            self.assertIsNone(item["byte_count"])
        self.assertFalse(probe["bytes_opened_by_this_package"])
        self.assertFalse(probe["download_attempted"])
        self.assertFalse(probe["runtime_invoked"])
        self.assertFalse(probe["seed_vc_v2_substitution_permitted"])
        self.assertTrue(probe["fail_closed_on_presence"])


class AdmissionTests(unittest.TestCase):
    def test_vc_and_text_cases_all_fail_closed(self) -> None:
        cases = ref.admission_cases()
        self.assertEqual(cases["case_count"], 33)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertEqual(cases["candidate_calls"], 0)
        self.assertTrue(cases["all_rejected"])

    def test_missing_consent_target_model_suppresses_conversion(self) -> None:
        for kwargs, error in (
            ({"consent_ref": None}, "CONSENT_ABSENT"),
            ({"target_ref": ""}, "TARGET_ABSENT"),
            ({"model_ref": None}, "VERIFIED_MODEL_ABSENT"),
            ({"output_use_ref": ""}, "OUTPUT_USE_ABSENT"),
        ):
            outcome = ref.admit_vc_request(ref._valid_vc(**kwargs))
            self.assertFalse(outcome["accepted"])
            self.assertEqual(outcome["error"], error)
            self.assertFalse(outcome["candidate_call"])
            self.assertFalse(outcome["conversion_produced"])
        valid = ref.admit_vc_request(ref._valid_vc())
        self.assertEqual(valid["error"], "EXACT_ASSETS_ABSENT")

    def test_text_api_is_distinct_and_not_implemented(self) -> None:
        text = ref.admit_text_request(ref._valid_text())
        self.assertEqual(text["error"], "TEXT_API_NOT_IMPLEMENTED")
        self.assertFalse(text["synthesis_produced"])
        self.assertEqual(
            ref.admit_vc_request(ref._valid_vc(api="text_synthesis"))["error"], "WRONG_API")
        self.assertEqual(
            ref.admit_text_request(ref._valid_text(mode="accent_vc"))["error"], "WRONG_API")

    def test_nonfinite_and_out_of_range_rejected(self) -> None:
        for samples, error in (
            ([float("nan")] + [0.0] * 159, "NONFINITE_INPUT"),
            ([float("inf")] + [0.0] * 159, "NONFINITE_INPUT"),
            ([2.0] + [0.0] * 159, "OUT_OF_RANGE"),
            ([True] + [0.0] * 159, "INVALID_SAMPLE"),
        ):
            self.assertEqual(
                ref.admit_vc_request(ref._valid_vc(samples=samples))["error"], error)

    def test_strict_json_negative_cases(self) -> None:
        cases = ref.admission_json_cases()
        self.assertEqual(cases["case_count"], 5)
        self.assertTrue(cases["all_rejected"])
        with self.assertRaises(ValueError):
            ref.strict_json_loads('{"a":1,"a":2}')
        with self.assertRaises(ValueError):
            ref.strict_json_loads('{"a":NaN}')
        with self.assertRaises(ValueError):
            ref.parse_pin_lines("bad")

    def test_stage_policy_never_converts(self) -> None:
        ledger = ref.stage_ledger()
        self.assertEqual(ledger["stage_order"], list(ref.STAGE_ORDER))
        self.assertTrue(ledger["all_fail_closed"])
        self.assertFalse(ledger["audio_produced"])
        self.assertFalse(ledger["text_synthesis_produced"])
        self.assertFalse(ledger["ablations_run"])


class CanonicalTests(unittest.TestCase):
    def test_report_and_contract_byte_identical_across_three_builds(self) -> None:
        reports = [ref.canonical_report_bytes(ref.build_report()) for _ in range(3)]
        self.assertEqual(len(set(reports)), 1)
        contracts = [ref.contract_bytes() for _ in range(3)]
        self.assertEqual(len(set(contracts)), 1)
        self.assertTrue(reports[0].endswith(b"\n"))
        self.assertTrue(contracts[0].endswith(b"\n"))

    def test_committed_artifacts_match_generated_bytes(self) -> None:
        report_bytes = (ref.HERE / "report.json").read_bytes()
        self.assertEqual(report_bytes, ref.canonical_report_bytes(ref.build_report()))
        sidecar = (ref.HERE / "report.json.sha256").read_text(encoding="utf-8")
        self.assertEqual(sidecar, hashlib.sha256(report_bytes).hexdigest() + "  report.json\n")
        self.assertEqual((ref.HERE / "contract.json").read_bytes(), ref.contract_bytes())
        sources = (ref.HERE / "SOURCES.sha256").read_bytes()
        self.assertEqual(sources, ref.sources_bytes())
        for digest, raw in ref.parse_pin_lines(sources.decode("utf-8")):
            self.assertEqual(hashlib.sha256(ref.pin_path(raw).read_bytes()).hexdigest(), digest)
        self.assertFalse(any("TASKS.json" in raw for _, raw in ref.parse_pin_lines(sources.decode("utf-8"))))

    def test_gates_and_profiles_all_blocked(self) -> None:
        report = ref.build_report()
        self.assertEqual([item["id"] for item in report["gates"]], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(item["status"] == "blocked" for item in report["gates"]))
        self.assertEqual(report["remaining_gates"], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(report["voice_profile"]["all_blocked"])
        self.assertEqual(len(report["voice_profile"]["rows"]), 11)
        self.assertTrue(report["pipeline_profile"]["all_blocked"])
        self.assertEqual(len(report["pipeline_profile"]["rows"]), 8)
        self.assertEqual(report["reopen_condition"], ref.REOPEN_CONDITION)

    def test_boundary_and_negative_claims(self) -> None:
        report = ref.build_report()
        boundary = report["boundary"]
        for key, value in boundary.items():
            if key in ("installed_v0_geometry_preserved",):
                self.assertIs(value, True)
            elif key in ("descriptor_settings",):
                self.assertEqual(value, {})
            elif key in ("evaluation_path", "production_callback_path"):
                self.assertIsInstance(value, str)
            else:
                self.assertIs(value, False, key)
        self.assertTrue(all(value is False for value in report["negative_claims"].values()))
        self.assertFalse(report["qualification"]["qualifies_candidate"])
        self.assertFalse(report["qualification"]["missing_result_promoted"])
        self.assertEqual(report["format"]["frame_samples"], 160)


if __name__ == "__main__":
    unittest.main()
