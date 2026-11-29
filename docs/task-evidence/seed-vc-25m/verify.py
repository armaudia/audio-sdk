# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Strict read-only verifier for SDK-SEED-VC-25M DEFER evidence package."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import reference

HERE = Path(__file__).resolve().parent
SDK_ROOT = HERE.parents[2]
REPORT_PATH = HERE / "report.json"
SIDECAR_PATH = HERE / "report.json.sha256"
CONTRACT_PATH = HERE / "contract.json"
SOURCES_PATH = HERE / "SOURCES.sha256"
SPDX_NEEDLE = "SPDX-License-" + "Identifier: Apache-2.0"
WORKSPACE_PATTERNS = ("WORKSPACE" + " =", "parents" + "[5]", "BOARD" + "_PATH", "AUDIOML" + "_WORKSPACE", "AUDIOML" + "_ROOT", "Path.home" + "()")
GATE_IDS = [f"RG-0{i}" for i in range(1, 9)]
ARTIFACT_FILES = (
    "README.md", "LICENSES.md", "contract.json", "reference.py", "report.json",
    "report.json.sha256", "run.py", "SOURCES.sha256", "test_reference.py", "verify.py",
    "contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license",
)
SIDECAR_FILES = ("contract.json.license", "report.json.license", "report.json.sha256.license", "SOURCES.sha256.license")
PROHIBITED_SUFFIXES = {".wav", ".flac", ".mp3", ".ogg", ".opus", ".m4a", ".onnx", ".pt", ".pth", ".ckpt", ".safetensors", ".bin", ".so", ".dylib", ".a", ".o", ".zip", ".tar", ".gz", ".whl"}


class VerificationError(AssertionError):
    pass


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def strict_load(path: Path) -> Any:
    return reference.load_json_strict(path)


def check(condition: bool, message: str, problems: List[str]) -> None:
    if not condition:
        problems.append(message)


def check_contract(contract: Dict[str, Any], report: Dict[str, Any], problems: List[str]) -> None:
    check(contract.get("schema_id") == reference.CONTRACT_SCHEMA_ID, "contract schema mismatch", problems)
    check(contract.get("task") == reference.TASK, "contract task mismatch", problems)
    check(contract.get("component") == reference.COMPONENT, "contract component mismatch", problems)
    check(contract.get("branch") == reference.BRANCH, "contract branch mismatch", problems)
    check(contract.get("base_commit") == reference.BASE_COMMIT, "contract base commit mismatch", problems)
    check(contract.get("decision") == "DEFER", "contract decision not DEFER", problems)
    check(contract.get("status") == "proposal_only_not_qualified", "contract status mismatch", problems)
    q = contract.get("qualification", {})
    check(q.get("status") == "not_qualified" and q.get("readiness") == "incomplete", "contract qualification mismatch", problems)
    check(q.get("candidate_qualified") is False and q.get("upstream_parity") is False and q.get("proposal_only") is True, "contract qualification flags wrong", problems)
    check(contract.get("boundary") == report.get("boundary"), "contract/report boundary differ", problems)
    b = contract.get("boundary", {})
    check(b.get("installed_v0_unchanged") is True, "installed v0 changed", problems)
    check(b.get("public_api_abi_changed") is False, "public ABI changed", problems)
    check(b.get("provider_registered") is False, "provider registered", problems)
    check(b.get("descriptor_registration") is False, "descriptor registered", problems)
    check(b.get("enabled_by_default") is False, "enabled by default", problems)
    check(b.get("shared_cmake_changed") is False, "shared cmake changed", problems)
    check(b.get("ci_changed") is False, "ci changed", problems)
    check(b.get("board_or_handoff_changed") is False, "board/handoff changed", problems)
    check(b.get("real_corpus_or_weights") is False, "real corpus/weights claimed", problems)
    check(b.get("benchmark_claim") is False, "benchmark claim", problems)
    check(b.get("release_claim") is False, "release claim", problems)
    check(b.get("listening_claim") is False, "listening claim", problems)
    check(b.get("timing_claim") is False, "timing claim", problems)
    check(b.get("no_workspace_layout_dependency") is True, "workspace layout dependency not excluded", problems)
    check(b.get("format") == {"sample_rate_hz": 16000, "channels": 1, "sample_format": "float32", "frame_samples": 160}, "v0 format mismatch", problems)
    gates = contract.get("release_gates", [])
    check(isinstance(gates, list) and len(gates) == 8, "contract must carry 8 gates", problems)
    if isinstance(gates, list):
        check([g.get("id") for g in gates] == GATE_IDS, "contract gate ids mismatch", problems)
        check(all(g.get("status") == "blocked" for g in gates), "contract gate not blocked", problems)
        check(all("v2" not in str(g.get("reopen", "")).lower() or "non-substitute" in str(g.get("reopen", "")).lower() for g in gates), "reopen condition must forbid V2 substitution", problems)
    check(contract.get("v2_substitution_forbidden") is True, "v2 substitution not forbidden", problems)
    check(contract.get("reopen_condition") == reference.REOPEN_CONDITION, "reopen condition mismatch", problems)
    assets = contract.get("exact_v1_assets", [])
    names = {a.get("name") for a in assets}
    check(names == {"seed-uvit-tat-xlsr-tiny", "XLS-R", "CAMPPlus", "HiFT"}, "exact v1 asset set mismatch", problems)
    check(all(a.get("present") is False and a.get("sha256") is None and a.get("byte_count") is None for a in assets), "v1 asset not absent/unknown", problems)


def check_report(report: Dict[str, Any], problems: List[str]) -> None:
    check(report.get("schema_id") == reference.SCHEMA_ID, "report schema mismatch", problems)
    check(report.get("task") == reference.TASK, "report task mismatch", problems)
    check(report.get("decision") == "DEFER", "report decision not DEFER", problems)
    check(report.get("status") == "proposal_only_not_qualified", "report status mismatch", problems)
    check(report.get("qualification_status") == "not_qualified", "report qualification_status mismatch", problems)
    check(report.get("profile") == "voice", "profile not voice", problems)
    q = report.get("qualification", {})
    check(q.get("status") == "not_qualified" and q.get("readiness") == "incomplete" and q.get("candidate_qualified") is False, "report qualification mismatch", problems)
    gates = report.get("release_gates", [])
    check(isinstance(gates, list) and len(gates) == 8, "report must carry 8 gates", problems)
    if isinstance(gates, list):
        check([g.get("id") for g in gates] == GATE_IDS, "report gate ids mismatch", problems)
        check(all(g.get("status") == "blocked" for g in gates), "report gate not blocked", problems)
    check(report.get("all_release_gates_blocked") is True, "all_release_gates_blocked false", problems)
    check(report.get("no_missing_result_qualifies_candidate") is True, "missing-result guard missing", problems)
    check(report.get("no_v2_substitution") is True, "no_v2_substitution missing", problems)
    check(report.get("reopen_condition") == reference.REOPEN_CONDITION, "report reopen condition mismatch", problems)
    blocker = report.get("blocker", {})
    check(blocker.get("status") == "blocked_exact_v1_assets_absent_removed", "blocker status mismatch", problems)
    check((blocker.get("runtime_pin") or {}).get("status") == "absent_unpinned", "runtime pin not absent", problems)
    check((blocker.get("consent_provenance") or {}).get("status") == "unverified_absent", "consent/provenance not unverified", problems)
    check((blocker.get("streaming_latency") or {}).get("status") == "unmeasured_absent", "streaming latency not unmeasured", problems)
    v2 = report.get("v2_neighbor_observation", {})
    check(v2.get("substitution_allowed") is False, "v2 substitution allowed", problems)
    check(v2.get("qualifies_v1") is False, "v2 qualifies v1", problems)
    if v2.get("present"):
        check(v2.get("present_locally") is False, "v2 neighbor present_locally not false", problems)
        check(str(v2.get("caller_manifest_absent_case")) == "ASSET_ABSENT", "v2 neighbor ASSET_ABSENT not observed", problems)
    adverse = report.get("adverse", {})
    check(adverse.get("all_pass") is True, "adverse cases not all pass", problems)
    probes = report.get("fixed_probe_paths", [])
    check(isinstance(probes, list) and len(probes) >= 4, "fixed probes missing", problems)
    check(all(p.get("present") is False for p in probes), "probed asset unexpectedly present", problems)


def check_pins(contract: Dict[str, Any], report: Dict[str, Any], problems: List[str]) -> int:
    pins = contract.get("artifact_pins", {})
    expected_names = tuple(n for n in ARTIFACT_FILES if n != "contract.json")
    check(set(pins) == set(expected_names), "contract artifact pin set mismatch", problems)
    for name, digest in pins.items():
        path = HERE / name
        check(path.is_file(), "missing artifact: " + name, problems)
        if path.is_file():
            check(sha256_file(path) == digest, "artifact pin mismatch: " + name, problems)
    check(pins.get("report.json") == sha256_file(REPORT_PATH), "report pin mismatch", problems)
    sidecar = SIDECAR_PATH.read_text(encoding="ascii")
    check(sidecar == (sha256_file(REPORT_PATH) + "  report.json\n"), "report sidecar mismatch", problems)
    check(report.get("source_pins", {}) == {}, "source pins must be empty in detached checkout", problems)
    check("  source:" not in SOURCES_PATH.read_text(encoding="utf-8"), "workspace source pin appears in SOURCES", problems)
    for path, digest in report.get("boundary_pins", {}).items():
        target = SDK_ROOT / path
        check(target.is_file(), "missing boundary pin target: " + path, problems)
        if target.is_file():
            check(sha256_file(target) == digest, "boundary pin mismatch: " + path, problems)
    sources = SOURCES_PATH.read_text(encoding="utf-8")
    check("audio-benchmark-platform/plan/swarm/TASKS.json" not in sources, "TASKS.json appears in SOURCES.sha256", problems)
    for path, digest in report.get("boundary_pins", {}).items():
        check((digest + "  " + path) in sources, "boundary pin missing from SOURCES: " + path, problems)
    for name in ARTIFACT_FILES:
        if name in ("contract.json", "SOURCES.sha256"):
            continue
        if (HERE / name).is_file():
            check((sha256_file(HERE / name) + "  " + reference.TASK_PREFIX + name) in sources, "manifest pin missing from SOURCES: " + name, problems)
    return len(pins) + len(report.get("source_pins", {})) + len(report.get("boundary_pins", {}))


def check_board_projection(contract: Dict[str, Any], report: Dict[str, Any], problems: List[str]) -> None:
    links, digest = reference.board_link_projection()
    check(links == [reference.EXPECTED_LINK], "embedded stable linked-row identity changed", problems)
    check(report.get("board_links") == [reference.EXPECTED_LINK], "report board projection mismatch", problems)
    check(report.get("board_link_projection_sha256") == digest, "board projection digest mismatch", problems)
    check(contract.get("board_links") == [reference.EXPECTED_LINK] and contract.get("board_link_projection_sha256") == digest, "contract board projection mismatch", problems)
    for mutable in ("status", "owner", "review", "handoff", "claim", "history", "blocked_reason"):
        check(mutable in report.get("board_mutable_fields_excluded", []), "mutable field not excluded: " + mutable, problems)


def check_licensing(problems: List[str]) -> None:
    for name in SIDECAR_FILES:
        path = HERE / name
        check(path.is_file(), "missing SPDX sidecar: " + name, problems)
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            check("SPDX-FileCopyrightText:" in text, "sidecar lacks copyright: " + name, problems)
            check(SPDX_NEEDLE in text, "sidecar lacks Apache-2.0: " + name, problems)
    for name in ("README.md", "LICENSES.md", "reference.py", "run.py", "test_reference.py", "verify.py"):
        path = HERE / name
        check(path.is_file(), "missing package file: " + name, problems)
        if path.is_file():
            check(SPDX_NEEDLE in path.read_text(encoding="utf-8"), "missing SPDX header: " + name, problems)
    for path in HERE.rglob("*"):
        if path.is_dir():
            continue
        check(path.suffix.lower() not in PROHIBITED_SUFFIXES, "prohibited binary/audio artifact: " + str(path.relative_to(HERE)), problems)


def check_workspace_independence(problems: List[str]) -> None:
    for name in ("reference.py", "run.py", "verify.py", "test_reference.py"):
        text = (HERE / name).read_text(encoding="utf-8")
        for pattern in WORKSPACE_PATTERNS:
            check(pattern not in text, "workspace dependency pattern in " + name + ": " + pattern, problems)


def resolve_scope_base(problems: List[str]) -> str | None:
    for ref in ("origin/main", "main"):
        r = subprocess.run(["git", "-C", str(SDK_ROOT), "rev-parse", "--verify", ref], capture_output=True, text=True, check=False)
        if r.returncode != 0:
            continue
        mb = subprocess.run(["git", "-C", str(SDK_ROOT), "merge-base", "HEAD", ref], capture_output=True, text=True, check=False)
        if mb.returncode == 0:
            return mb.stdout.strip()
    problems.append("scope_base_unavailable")
    return None


def check_scope(problems: List[str]) -> None:
    base = resolve_scope_base(problems)
    if not base:
        return
    diff = subprocess.run(["git", "-C", str(SDK_ROOT), "diff", "--name-only", base + "...HEAD"], capture_output=True, text=True, check=False)
    if diff.returncode != 0:
        problems.append("scope_diff_failed")
        return
    changed = [line.strip() for line in diff.stdout.splitlines() if line.strip()]
    bad = [p for p in changed if not p.startswith(reference.TASK_PREFIX)]
    for p in bad:
        problems.append("base_out_of_scope_change:" + p)


def check_cold_starts(problems: List[str]) -> int:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONHASHSEED"] = "0"
    payloads = []
    for _ in range(3):
        proc = subprocess.run([sys.executable, str(HERE / "run.py"), "--stdout-report"], cwd=str(HERE), env=env, capture_output=True, check=False)
        if proc.returncode != 0:
            problems.append("cold-start regeneration failed: " + proc.stderr.decode("utf-8", "replace")[:200])
            return 0
        payloads.append(proc.stdout)
    check(payloads[0] == payloads[1] == payloads[2], "cold-start bytes differ", problems)
    check(payloads[0] == REPORT_PATH.read_bytes(), "cold-start bytes differ from report.json", problems)
    return 3


def main() -> int:
    problems: List[str] = []
    report = strict_load(REPORT_PATH)
    contract = strict_load(CONTRACT_PATH)
    check_contract(contract, report, problems)
    check_report(report, problems)
    pin_count = check_pins(contract, report, problems)
    check_board_projection(contract, report, problems)
    check_licensing(problems)
    check_workspace_independence(problems)
    check_scope(problems)
    cold = check_cold_starts(problems)
    if problems:
        print("FAIL SDK-SEED-VC-25M verify")
        for p in problems:
            print(" - " + p)
        return 1
    print(f"PASS SDK-SEED-VC-25M verify pins={pin_count} cold_starts={cold} gates=8 decision=DEFER")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
