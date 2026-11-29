# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic tests for SDK-ZIPENHANCER-M feasibility evidence package."""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import tempfile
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
        self.assertIn("exact_blockers", self.report)
        self.assertIn("reopen_condition", self.report)
        self.assertIn("external_observations", self.report)

    def test_06_boundary_fail_closed(self) -> None:
        b = self.report["boundary"]
        for k in ("registered", "enabled_by_default", "default_selected", "public_api_abi_change", "provider_registration", "processor_exposure", "c_public_boundary", "installed_v0_behavior_changed", "descriptor_or_registry_change", "shared_build_or_ci_change", "task_board_or_handoff_change", "real_corpus_or_weights_included"):
            self.assertIs(b[k], False, k)
        self.assertTrue(b["installed_v0_geometry_preserved"])

    def test_07_v0_geometry(self) -> None:
        fmt = self.report["format"]
        self.assertEqual(fmt["sample_rate_hz"], 16000)
        self.assertEqual(fmt["channels"], 1)
        self.assertEqual(fmt["sample_format"], "f32")
        self.assertEqual(fmt["frame_samples"], 160)
        self.assertEqual(fmt["hop_samples"], 160)

    def test_08_base_commit_and_branch(self) -> None:
        self.assertEqual(self.report["base_commit"], reference.BASE_COMMIT)
        self.assertEqual(self.report["branch"], reference.BRANCH)
        self.assertEqual(self.report["task"], reference.TASK)

    def test_09_board_projection_stable(self) -> None:
        links, digest = reference.board_link_projection()
        self.assertEqual(self.report["board_links"], links)
        self.assertEqual(self.report["board_link_projection_sha256"], digest)
        self.assertNotIn("board_sha256", self.report)
        pinned = [raw for _, raw in reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))]
        self.assertFalse(any("TASKS.json" in raw for raw in pinned))
        self.assertFalse(any(raw.startswith("source:") for raw in pinned))

    def test_10_asset_probe_absent(self) -> None:
        self.assertFalse(self.report["sdk_worktree_asset_probe"]["present"])
        self.assertEqual(self.report["sdk_worktree_asset_probe"]["found"], [])
        self.assertFalse(self.report["asset"]["present_in_sdk_worktree"])
        self.assertFalse(self.report["asset"]["bytes_read_by_this_package"])
        self.assertFalse(self.report["asset"]["download_attempted"])

    def test_11_runtime_absent(self) -> None:
        rt = self.report["runtime"]
        self.assertFalse(rt["present_in_sdk_worktree"])
        self.assertFalse(rt["sdk_consumable_runtime_present"])
        self.assertFalse(rt["vendor_runtime_invoked"])

    def test_12_feasibility_blocked(self) -> None:
        f = self.report["feasibility"]
        self.assertEqual(f["verdict"], "blocked")
        self.assertEqual(f["decision"], "DEFER")
        self.assertFalse(f["can_produce_exact_sdk_reference"])

    def test_13_candidate_not_qualified(self) -> None:
        c = self.report["candidates"]["zipenhancer_m"]
        self.assertIsNone(c["metrics"])
        self.assertFalse(c["qualifies_candidate"])
        self.assertFalse(c["candidate_output"])
        self.assertFalse(self.report["missing_result"]["qualifies_candidate"])

    def test_14_eight_blocked_gates(self) -> None:
        gates = self.report["gates"]
        self.assertEqual(len(gates), 8)
        self.assertEqual([g["id"] for g in gates], [f"RG-0{i}" for i in range(1, 9)])
        self.assertTrue(all(g["status"] == "blocked" for g in gates))
        self.assertEqual(self.report["remaining_gates"], [f"RG-0{i}" for i in range(1, 9)])

    def test_15_identity_harness(self) -> None:
        ident = self.report["harness"]["identity_control"]
        self.assertFalse(ident["candidate_processing"])
        self.assertTrue(ident["all_byte_identical"])

    def test_16_invalid_requests_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_requests"]
        self.assertGreaterEqual(cases["case_count"], 10)
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])

    def test_17_invalid_json_rejected(self) -> None:
        cases = self.report["adverse"]["invalid_json"]
        self.assertEqual(cases["accepted_count"], 0)
        self.assertTrue(cases["all_rejected"])
        for payload in ('{"a":1,"a":2}', '{"a":NaN}', '[1,]'):
            with self.assertRaises(Exception):
                reference.strict_json_loads(payload)

    def test_18_lifecycle_fail_closed(self) -> None:
        lc = self.report["adverse"]["lifecycle"]
        self.assertTrue(str(lc["closed_process"]).startswith("rejected"))
        self.assertTrue(str(lc["finished_process"]).startswith("rejected"))
        self.assertEqual(lc["valid_reset"], "ok")

    def test_19_no_negative_zero_or_nonfinite(self) -> None:
        for token in (b"-0.0", b"NaN", b"Infinity"):
            self.assertNotIn(token, self.generated)

    def test_20_pin_parser_rejects_invalid(self) -> None:
        for bad in ("not-a-line", "a" * 64 + "  source:foo", "a" * 64 + "  worktree:../escape"):
            with self.assertRaises(ValueError):
                reference.parse_pin_lines(bad)

    def test_21_pins_match_bytes(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        self.assertTrue(pins)
        for digest, raw in pins:
            self.assertEqual(reference.sha256(reference.pin_path(raw).read_bytes()), digest, raw)
        self.assertEqual(PINS.read_bytes(), reference.sources_bytes())

    def test_22_manifest_covers_files(self) -> None:
        pins = reference.parse_pin_lines(PINS.read_text(encoding="utf-8"))
        names = {Path(raw).name for _, raw in pins}
        for name in reference.EXPECTED_FILES:
            if name != "SOURCES.sha256":
                self.assertIn(name, names, name)

    def test_23_license_headers_and_sidecars(self) -> None:
        for p in sorted(HERE.glob("*.py")):
            head = "\n".join(p.read_text(encoding="utf-8").splitlines()[:4])
            self.assertIn(reference.SPDX_LICENSE_LINE, head)
            self.assertIn(reference.SPDX_COPYRIGHT_LINE, head)
        for name in ("contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license"):
            self.assertEqual((HERE / name).read_text(encoding="utf-8"), reference.LICENSE_TEXT)

    def test_24_no_trailing_whitespace(self) -> None:
        for p in sorted(HERE.iterdir()):
            if p.is_file() and p.suffix in {".py", ".json", ".md", ".sha256", ".license"}:
                for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                    self.assertEqual(line, line.rstrip(), f"{p.name}:{n}")

    def test_25_scope_task_local(self) -> None:
        r = subprocess.run(["git", "-C", str(reference.SDK_ROOT), "status", "--porcelain=v1", "--untracked-files=all"], capture_output=True, text=True, check=True)
        for line in r.stdout.splitlines():
            path = line[3:] if len(line) > 3 else ""
            if " -> " in path:
                path = path.split(" -> ", 1)[1]
            if path:
                self.assertTrue(path.startswith(reference.TASK_PREFIX + "/"), path)

    def test_26_three_cold_start_passes(self) -> None:
        code = (
            "import sys; sys.path.insert(0, " + repr(str(HERE)) + "); "
            "import reference; sys.stdout.write(reference.sha256(reference.canonical_report_bytes(reference.build_report())))"
        )
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        digests = []
        for _ in range(3):
            r = subprocess.run([sys.executable, "-c", code], cwd=HERE, env=env, capture_output=True, text=True, check=True)
            digests.append(r.stdout.strip())
        self.assertEqual(len(set(digests)), 1)
        self.assertEqual(digests[0], hashlib.sha256(REPORT.read_bytes()).hexdigest())

    def test_27_file_set_exact(self) -> None:
        actual = sorted(p.name for p in HERE.iterdir() if p.is_file())
        self.assertEqual(actual, sorted(reference.EXPECTED_FILES))

    def test_28_negative_claims_false(self) -> None:
        for k, v in self.report["negative_claims"].items():
            self.assertIs(v, False, k)

    def test_29_exact_blockers_and_reopen(self) -> None:
        self.assertGreaterEqual(len(self.report["exact_blockers"]), 3)
        self.assertIn("ZipEnhancer-M", self.report["reopen_condition"])
        self.assertIn("rights", self.report["reopen_condition"].lower())

    def test_30_profile_mapped(self) -> None:
        p = self.report["acceptance_profile"]
        self.assertEqual(p["profile"], "enhancement")
        self.assertIn("paired_si_sdr_stoi", p["mapped_cases"])
        self.assertFalse(p["mapped_cases"]["paired_si_sdr_stoi"]["candidate_scored"])


if __name__ == "__main__":
    unittest.main()
