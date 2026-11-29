# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Canonical generator for SDK-SEED-VC-25M DEFER evidence package."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Dict, List, Mapping

import reference

HERE = Path(__file__).resolve().parent
REPORT_PATH = HERE / "report.json"
SIDECAR_PATH = HERE / "report.json.sha256"
SOURCES_PATH = HERE / "SOURCES.sha256"
CONTRACT_PATH = HERE / "contract.json"
SDK_ROOT = HERE.parents[2]

MANIFEST_FILES = (
    "README.md",
    "LICENSES.md",
    "reference.py",
    "report.json",
    "report.json.sha256",
    "run.py",
    "test_reference.py",
    "verify.py",
    "contract.json.license",
    "report.json.license",
    "report.json.sha256.license",
    "SOURCES.sha256.license",
)
CONTRACT_ARTIFACTS = MANIFEST_FILES + ("SOURCES.sha256",)


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def sidecar_bytes(report_payload: bytes) -> bytes:
    return (sha256_bytes(report_payload) + "  report.json\n").encode("ascii")


def _file_payload(name: str) -> bytes:
    path = HERE / name
    if not path.is_file():
        raise SystemExit("missing package artifact: " + name)
    return path.read_bytes()


def build_sources_bytes(report_payload: bytes, sidecar_payload: bytes) -> bytes:
    lines: List[str] = [
        "# SHA-256 pins for SDK-SEED-VC-25M; all pinned paths are SDK-worktree-relative or task-local.",
        "# No audioml workspace root, mutable board file, host cache, or external source tree is read or pinned.",
        "# No seed-uvit-tat-xlsr-tiny, XLS-R, CAMPPlus, HiFT, runtime, or real corpus audio is pinned because none is present.",
    ]
    for path, digest in sorted(reference.BOUNDARY_PINS.items()):
        target = SDK_ROOT / path
        if not target.is_file():
            raise SystemExit("missing boundary pin target: " + path)
        if sha256_file(target) != digest:
            raise SystemExit("boundary pin changed: " + path)
        lines.append(digest + "  " + path)
    for name in sorted(MANIFEST_FILES):
        if name == "report.json":
            payload = report_payload
        elif name == "report.json.sha256":
            payload = sidecar_payload
        else:
            payload = _file_payload(name)
        lines.append(sha256_bytes(payload) + "  " + reference.TASK_PREFIX + name)
    return ("\n".join(lines) + "\n").encode("utf-8")


def build_contract_bytes(report_payload: bytes, report: Mapping[str, Any], sidecar_payload: bytes, sources_payload: bytes) -> bytes:
    pins: Dict[str, str] = {}
    for name in sorted(CONTRACT_ARTIFACTS):
        if name == "report.json":
            payload = report_payload
        elif name == "report.json.sha256":
            payload = sidecar_payload
        elif name == "SOURCES.sha256":
            payload = sources_payload
        else:
            payload = _file_payload(name)
        pins[name] = sha256_bytes(payload)
    contract = reference.build_contract(dict(report), pins, report_payload, sidecar_payload, sources_payload)
    return canonical_bytes(contract)


def build_outputs() -> Dict[str, bytes]:
    report = reference.build_report()
    report_payload = canonical_bytes(report) + b"\n"
    sidecar_payload = sidecar_bytes(report_payload)
    sources_payload = build_sources_bytes(report_payload, sidecar_payload)
    contract_payload = build_contract_bytes(report_payload, report, sidecar_payload, sources_payload)
    return {
        "report": report_payload,
        "sidecar": sidecar_payload,
        "sources": sources_payload,
        "contract": contract_payload,
    }


def write_outputs(outputs: Mapping[str, bytes]) -> None:
    REPORT_PATH.write_bytes(outputs["report"])
    SIDECAR_PATH.write_bytes(outputs["sidecar"])
    SOURCES_PATH.write_bytes(outputs["sources"])
    CONTRACT_PATH.write_bytes(outputs["contract"])


def check_outputs(outputs: Mapping[str, bytes]) -> int:
    expected = {
        REPORT_PATH: outputs["report"],
        SIDECAR_PATH: outputs["sidecar"],
        SOURCES_PATH: outputs["sources"],
        CONTRACT_PATH: outputs["contract"],
    }
    mismatches: List[str] = []
    for path, payload in expected.items():
        if not path.is_file() or path.read_bytes() != payload:
            mismatches.append(path.name)
    if mismatches:
        for name in mismatches:
            print("MISMATCH " + name)
        return 1
    print("OK report/report.sha256/sources/contract are canonical")
    return 0


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate SDK-SEED-VC-25M blocker evidence")
    parser.add_argument("--check", action="store_true", help="fail if canonical outputs differ")
    parser.add_argument("--stdout-report", action="store_true", help="write canonical report bytes to stdout")
    parser.add_argument("--all", action="store_true", help="write all canonical outputs")
    args = parser.parse_args(argv)
    outputs = build_outputs()
    if args.stdout_report:
        sys.stdout.buffer.write(outputs["report"])
        return 0
    if args.check:
        return check_outputs(outputs)
    if args.all:
        write_outputs(outputs)
        print("WROTE report.json report.json.sha256 SOURCES.sha256 contract.json")
        return 0
    write_outputs(outputs)
    print("WROTE report.json report.json.sha256 SOURCES.sha256 contract.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
