# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Regenerate SDK-ZPLANE-ELASTIQUE DEFER evidence deterministically.

Writes only files under docs/task-evidence/zplane-elastique/. No network, no
vendor runtime, no mutable board read, no audio, and no benchmark execution.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import reference  # noqa: E402

TARGETS = ("contract.json", "report.json", "report.json.sha256", "SOURCES.sha256")
SELECTABLE = set(TARGETS) | {"all"}


def generated_snapshot() -> tuple[tuple[str, bytes], ...]:
    return tuple((name, (HERE / name).read_bytes()) for name in TARGETS)


def write_once(selected: set[str]) -> str:
    report = reference.build_report()
    digest = reference.report_digest(report)
    if "contract.json" in selected:
        (HERE / "contract.json").write_bytes(reference.canonical_bytes(reference.build_contract()))
    if "report.json" in selected:
        (HERE / "report.json").write_bytes(reference.canonical_bytes(report))
    if "report.json.sha256" in selected:
        (HERE / "report.json.sha256").write_text(digest + "  report.json\n", encoding="utf-8")
    if "SOURCES.sha256" in selected:
        (HERE / "SOURCES.sha256").write_text(reference.sources_manifest(), encoding="utf-8")
    return digest


def main(argv: list[str]) -> int:
    selected = {arg[2:] if arg.startswith("--") else arg for arg in argv[1:]} or {"all"}
    if not selected <= SELECTABLE:
        print("usage: run.py [contract.json|report.json|report.json.sha256|SOURCES.sha256|--all]", file=sys.stderr)
        return 2
    if "all" in selected:
        selected = set(TARGETS)
    snapshots: list[tuple[tuple[str, bytes], ...]] = []
    digests: list[str] = []
    for _ in range(3):
        digests.append(write_once(selected))
        snapshots.append(generated_snapshot())
    if len(set(snapshots)) != 1 or len(set(digests)) != 1:
        print("FAIL: non-deterministic regeneration", file=sys.stderr)
        return 1
    print(f"ok repeat=3 byte_identical=True report_sha256={digests[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
