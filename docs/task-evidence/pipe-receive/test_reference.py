# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for the SDK-PIPE-RECEIVE blocker evidence package."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402


class IdentityAndCanonicalTests(unittest.TestCase):
    def test_exact_task_identity(self):
        self.assertEqual(reference.TASK, "SDK-PIPE-RECEIVE")
        self.assertEqual(reference.TITLE, "Packet loss recovery and receive conditioning")
        self.assertEqual(reference.COMPONENT, "pipe-receive")
        self.assertEqual(reference.BRANCH, "swarm/SDK-PIPE-RECEIVE")
        self.assertEqual(reference.BASE_COMMIT, "0750a68ab82d892fc432e93120fcb9cb65a327ee")
        self.assertEqual(reference.PROTOCOL_TEMPLATE_BASE_COMMIT,
                         "b76f0788c22a613b60f11d2084f9dc979aaccb04")

    def test_profiles_and_decision(self):
        self.assertEqual(reference.PROFILE, "pipeline")
        self.assertEqual(reference.SECONDARY_PROFILE, "restoration")
        self.assertEqual(reference.DECISION, "DEFER")
        self.assertEqual(reference.QUALIFICATION_STATUS, "not_qualified")

    def test_canonical_bytes_reject_nonfinite(self):
        with self.assertRaises(ValueError):
            reference.canonical_bytes({"x": float("nan")})
        self.assertEqual(reference.canonical_bytes({"b": 1, "a": 2}), b'{"a":2,"b":1}')

    def test_strict_json_rejects_bad_documents(self):
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}', '{"a":1} 1', '[1,]'):
            with self.subTest(payload=payload):
                with self.assertRaises(Exception):
                    reference.strict_json_loads(payload)

    def test_board_projection_is_stable_and_excludes_mutable_fields(self):
        links, digest = reference.board_link_projection()
        self.assertEqual(links, [
            {"task_id": reference.TASK, "title": reference.TITLE,
             "mode": reference.MODE, "repository": reference.REPOSITORY,
             "component": reference.COMPONENT}])
        self.assertEqual(len(digest), 64)
        self.assertIn("status", reference.MUTABLE_FIELDS_EXCLUDED)
        self.assertIn("history", reference.MUTABLE_FIELDS_EXCLUDED)

    def test_source_pins_are_checkout_relative_only(self):
        lines = reference.sources_bytes().decode("utf-8")
        self.assertNotIn("TASKS.json", lines)
        self.assertNotIn("/Users/", lines)
        self.assertNotIn("workspace", lines)
        pins = reference.parse_pin_lines(lines)
        self.assertTrue(all(raw.startswith("worktree:") or
                            raw.startswith(reference.TASK_PREFIX + "/") for _, raw in pins))
        with self.assertRaises(ValueError):
            reference.parse_pin_lines("bad line")


class FailClosedAdmissionTests(unittest.TestCase):
    def test_valid_packet_is_accepted_without_audio(self):
        accepted, error = reference.admit_packet_shape(reference._valid_packet(0))
        self.assertTrue(accepted)
        self.assertEqual(error, "OK_PRESENT_NO_AUDIO")

    def test_valid_erasure_is_declared_without_concealment(self):
        accepted, error = reference.admit_packet_shape(reference._erased_packet(0))
        self.assertTrue(accepted)
        self.assertEqual(error, "OK_ERASURE_DECLARED")

    def test_all_malformed_packets_rejected(self):
        cases = reference.admission_cases()
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])
        self.assertGreaterEqual(cases["case_count"], 20)

    def test_unsupported_packets_are_rejected_explicitly(self):
        for reason in reference.UNSUPPORTED_ERASURE_REASONS:
            with self.subTest(reason=reason):
                accepted, error = reference.admit_packet_shape(reference._erased_packet(reason=reason))
                self.assertFalse(accepted)
                self.assertEqual(error, "UNSUPPORTED_PACKET")

    def test_clock_and_source_position_must_match_sequence(self):
        base = reference._valid_packet(3)
        self.assertFalse(reference.admit_packet_shape(dict(base, timestamp_ns=0))[0])
        self.assertFalse(reference.admit_packet_shape(dict(base, first_sample=481))[0])
        self.assertTrue(reference.admit_packet_shape(base)[0])

    def test_stream_rejections_do_not_advance_state(self):
        state = reference.stream_state_cases()
        self.assertTrue(state["rejections_do_not_advance_state"])
        self.assertEqual(state["duplicate"]["error"], "DUPLICATE_OR_OUT_OF_ORDER")
        self.assertEqual(state["future_packet"]["error"], "DUPLICATE_OR_OUT_OF_ORDER")
        self.assertEqual(state["stale_epoch"]["error"], "STALE_EPOCH")
        self.assertTrue(state["no_audio_produced"])

    def test_burst_limit_and_reset(self):
        state = reference.stream_state_cases()
        self.assertTrue(state["burst_limit_enforced"])
        self.assertTrue(state["reset_is_explicit"])
        self.assertEqual(state["packet_after_close"]["error"], "CLOSED")

    def test_json_rejections(self):
        cases = reference.admission_json_cases()
        self.assertTrue(cases["all_rejected"])
        self.assertEqual(cases["accepted_count"], 0)

    def test_clock_slot_map_is_exact_and_produces_no_audio(self):
        control = reference.clock_map_control()
        self.assertTrue(control["all_intervals_exact"])
        self.assertEqual(control["clock_mapping_ns_per_sample"], 62500)
        self.assertFalse(control["audio_decoded"])
        self.assertEqual(control["frames"][2]["source_interval"], [320, 480])


class BlockerEvidenceTests(unittest.TestCase):
    def test_required_and_local_opus_digests_are_exact(self):
        report = reference.build_report()
        opus = report["opus_runtime"]
        self.assertEqual(opus["required_sha256_source_reported"],
                         "cf8bc423c712e34df70adb5f61aa8edcc976cfe0cefa50b7ada06c0975600eb3")
        self.assertEqual(opus["local_dylib_probe"]["sha256_computed_from_present_bytes"],
                         "dca12b81b778f51dc5cecbc789fffaac472de09b102a164d5348b360b238a202")
        self.assertFalse(opus["local_dylib_probe"]["matches_required_digest"])
        self.assertFalse(opus["substitution_permitted"])

    def test_limiter_17_of_18_evidence_is_exact(self):
        report = reference.build_report()
        limiter = report["limiter_reproduction"]
        self.assertEqual((limiter["tests_total"], limiter["tests_passed"], limiter["tests_failed"]),
                         (18, 17, 1))
        self.assertEqual(limiter["first_difference_offset"], 19853)
        paths = [item["json_path"] for item in limiter["differences"]]
        self.assertEqual(paths, [
            "/comparisons/intelligibility_load_control/envelope_correlation_degraded_anchor",
            "/comparisons/intelligibility_load_control/envelope_correlation_reference"])
        self.assertFalse(limiter["binding_approval_for_receive_recipe"])

    def test_packet_erasure_mask_is_stored_not_scored(self):
        packet = reference.PACKET_ERASURE_FIXTURE
        self.assertEqual(len(packet["erasure_mask_frames"]), 17)
        self.assertEqual(packet["erasure_mask_frames"][:4], [18, 39, 40, 44])
        self.assertFalse(packet["admitted_as_exact_codec_packet_stream"])

    def test_eight_gates_all_blocked(self):
        self.assertEqual([g["id"] for g in reference.GATES],
                         [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(g["status"] == "blocked" and g["reason"] and g["reopen"]
                            for g in reference.GATES))

    def test_reopen_condition_forbids_substitution(self):
        self.assertIn("Do not substitute a different Opus build", reference.REOPEN_CONDITION)
        self.assertIn("receive quality or timing", reference.REOPEN_CONDITION)

    def test_report_is_fail_closed(self):
        report = reference.build_report()
        self.assertFalse(report["qualification"]["qualifies_candidate"])
        self.assertFalse(report["qualification"]["missing_result_promoted"])
        self.assertTrue(report["no_missing_result_qualifies_candidate"])
        self.assertTrue(report["boundary"]["installed_v0_geometry_preserved"])
        self.assertTrue(all(value is False for key, value in report["negative_claims"].items()))
        self.assertEqual(report["remaining_gates"], [g["id"] for g in reference.GATES])

    def test_contract_and_report_regenerate_byte_identically(self):
        report_a = reference.canonical_report_bytes(reference.build_report())
        report_b = reference.canonical_report_bytes(reference.build_report())
        self.assertEqual(report_a, report_b)
        contract_a = reference.contract_bytes()
        contract_b = reference.contract_bytes()
        self.assertEqual(contract_a, contract_b)
        self.assertTrue(report_a.endswith(b"\n"))
        self.assertTrue(contract_a.endswith(b"\n"))

    def test_committed_report_matches_sidecar_and_builder(self):
        committed = (HERE / "report.json").read_bytes()
        self.assertEqual(committed, reference.canonical_report_bytes(reference.build_report()))
        sidecar = (HERE / "report.json.sha256").read_text(encoding="utf-8")
        self.assertEqual(sidecar, reference.sha256(committed) + "  report.json\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
