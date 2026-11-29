# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Tests for the SDK-FFMPEG-AFFTDN DEFER evidence package."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference  # noqa: E402
import run as runmod  # noqa: E402


class FfmpegAfftdnDeferEvidenceTest(unittest.TestCase):
    def test_contract_identity(self) -> None:
        c = reference.contract_obj()
        self.assertEqual(c["task"], "SDK-FFMPEG-AFFTDN")
        self.assertEqual(c["base_commit"], "0750a68ab82d892fc432e93120fcb9cb65a327ee")
        self.assertEqual(c["branch"], "swarm/SDK-FFMPEG-AFFTDN")
        self.assertEqual(c["profile"], "enhancement")
        self.assertEqual(c["decision"], "DEFER")

    def test_report_identity_and_fail_closed(self) -> None:
        r = reference.build_report()
        self.assertEqual(r["status"], "proposal_only_incomplete")
        self.assertEqual(r["evidence_status"], "incomplete")
        self.assertEqual(r["qualification_status"], "not_qualified")
        self.assertEqual(r["decision"], "DEFER")
        self.assertTrue(r["no_missing_result_qualifies_candidate"])
        self.assertFalse(r["qualification"]["qualifies_candidate"])
        self.assertFalse(r["qualification"]["missing_result_promoted"])

    def test_historical_binary_absent_and_quoted(self) -> None:
        hb = reference.build_report()["historical_binary"]
        self.assertEqual(hb["historical_size_bytes"], 49368728)
        self.assertEqual(
            hb["historical_sha256"],
            "6d175a4743ca50256e89a8cdd731100f9cee33bd79aeea46894d209410dc6617",
        )
        self.assertFalse(hb["present_in_worktree"])
        self.assertFalse(hb["authorized_exact_build_staged"])
        self.assertEqual(hb["digest_state"], "quoted_historical_metadata_not_computed_from_present_bytes")

    def test_pr90_findings_recorded(self) -> None:
        r = reference.build_report()
        self.assertEqual(r["pr90_review"]["reviewed_old_head"], "837826b3512768b8a36971be598efef12db0fdcc")
        self.assertEqual(r["pr90_review"]["review_comment_id"], 7138212844)
        self.assertFalse(r["pr90_review"]["fresh_exact_head_approval"])
        text = json.dumps(r["exact_blockers"], sort_keys=True).lower()
        self.assertIn("nonfinite", text)
        self.assertIn("si-sdr", text)
        self.assertIn("silent estimate", text)
        self.assertIn("python 3.12", text)
        self.assertIn("waveform invocation", text)

    def test_eight_blocked_gates(self) -> None:
        r = reference.build_report()
        self.assertEqual(len(r["gates"]), 8)
        self.assertEqual(r["remaining_gates"], [f"RG-0{i}" for i in range(1, 9)])
        for g in r["gates"]:
            self.assertEqual(g["status"], "blocked")
            self.assertTrue(g["reopen"])

    def test_negative_claims(self) -> None:
        neg = reference.build_report()["negative_claims"]
        for k, v in neg.items():
            self.assertIs(v, False, k)

    def test_boundary_flags(self) -> None:
        b = reference.build_report()["boundary"]
        for k in (
            "installed_v0_unchanged",
            "no_public_api_abi",
            "no_provider_registration",
            "no_default_change",
            "no_shared_cmake_or_ci_change",
            "no_board_or_handoff_change",
            "no_benchmark_release_or_listening_claim",
            "off_by_default",
            "task_local_only",
        ):
            self.assertIs(b[k], True, k)

    def test_board_link_projection_stable(self) -> None:
        r = reference.build_report()
        self.assertEqual(r["board_links"], [reference.EXPECTED_LINK])
        self.assertEqual(
            r["board_link_projection_sha256"],
            hashlib.sha256(reference.canonical_json_bytes([reference.EXPECTED_LINK])).hexdigest(),
        )
        self.assertNotIn("TASKS.json", json.dumps(r["board_links"]))

    def test_canonical_bytes_deterministic(self) -> None:
        b1 = reference.canonical_report_bytes(reference.build_report())
        b2 = reference.canonical_report_bytes(reference.build_report())
        self.assertEqual(b1, b2)
        self.assertTrue(b1.endswith(b"\n"))

    def test_contract_bytes_deterministic(self) -> None:
        self.assertEqual(reference.contract_bytes(), reference.contract_bytes())

    def test_sources_bytes_deterministic(self) -> None:
        self.assertEqual(reference.sources_bytes(), reference.sources_bytes())

    def test_run_generates_report_and_sidecar(self) -> None:
        report_path = HERE / "report.json"
        sidecar_path = HERE / "report.json.sha256"
        old_report = report_path.read_bytes() if report_path.exists() else b""
        old_sidecar = sidecar_path.read_bytes() if sidecar_path.exists() else b""
        try:
            digest = runmod.generate_report()
            report = report_path.read_bytes()
            self.assertEqual(hashlib.sha256(report).hexdigest(), digest)
            self.assertEqual(sidecar_path.read_text(encoding="utf-8"), f"{digest}  report.json\n")
        finally:
            if old_report:
                report_path.write_bytes(old_report)
            if old_sidecar:
                sidecar_path.write_bytes(old_sidecar)

    def test_strict_json_rejects_duplicate_keys(self) -> None:
        tmp = HERE / "_tmp_dup.json"
        tmp.write_text('{"a":1,"a":2}\n', encoding="utf-8")
        try:
            with self.assertRaises(ValueError):
                reference.strict_json(tmp)
        finally:
            tmp.unlink(missing_ok=True)

    def test_strict_json_rejects_nonfinite(self) -> None:
        tmp = HERE / "_tmp_nan.json"
        tmp.write_text('{"a":NaN}\n', encoding="utf-8")
        try:
            with self.assertRaises(Exception):
                reference.strict_json(tmp)
        finally:
            tmp.unlink(missing_ok=True)

    def test_verify_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(HERE / "verify.py")],
            cwd=str(reference.SDK_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("PASS:", proc.stdout)

    def test_no_prohibited_binary_extensions_present(self) -> None:
        prohibited = {".wav", ".onnx", ".pt", ".bin", ".so", ".dylib"}
        for p in HERE.iterdir():
            self.assertNotIn(p.suffix.lower(), prohibited, p.name)

    def test_no_ffmpeg_binary_staged(self) -> None:
        r = reference.build_report()
        self.assertFalse(r["historical_binary"]["present_in_worktree"])
        self.assertFalse(r["historical_binary"]["authorized_exact_build_staged"])
        self.assertFalse(r["negative_claims"]["ffmpeg_binary_present"])
        self.assertFalse(r["negative_claims"]["ffmpeg_executed"])
        self.assertFalse(r["negative_claims"]["download_or_vendoring"])


if __name__ == "__main__":
    unittest.main()
