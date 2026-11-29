# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Byte-identical regeneration for the Zencastr laughter-detection evidence.

Run ``python3.12 run.py all`` (or ``run.py --all``) from this directory. No
network, model, runtime, audio, board status or handoff state is read or
written beyond the pinned read-only documents checked by ``reference.py``.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import reference

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LOCAL_FILES = (
    "LICENSES.md",
    "README.md",
    "SOURCES.sha256.license",
    "contract.json",
    "contract.json.license",
    "reference.py",
    "report.json",
    "report.json.license",
    "report.json.sha256",
    "report.json.sha256.license",
    "run.py",
    "test_reference.py",
    "verify.py",
)

SOURCES_EXCLUDED = ("SOURCES.sha256",)


def _read(name: str) -> bytes:
    return (HERE / name).read_bytes()


def _write(name: str, data: bytes) -> None:
    (HERE / name).write_bytes(data)


def report_bytes() -> bytes:
    return reference.canonical_bytes(reference.build_report())


def contract_bytes() -> bytes:
    return reference.canonical_bytes(reference.build_contract())


def write_report() -> str:
    data = report_bytes()
    _write("report.json", data)
    digest = reference.sha256_bytes(data)
    print("report.json " + digest)
    return digest


def write_report_sha256(digest: str | None = None) -> str:
    if digest is None:
        digest = reference.sha256_bytes(_read("report.json"))
    _write("report.json.sha256", (digest + "  report.json\n").encode("ascii"))
    print("report.json.sha256 " + digest)
    return digest


def write_contract() -> str:
    data = contract_bytes()
    _write("contract.json", data)
    digest = reference.sha256_bytes(data)
    print("contract.json " + digest)
    return digest


def sources_bytes() -> bytes:
    """Self-contained manifest: only bytes inside this package are pinned."""
    rows: list[tuple[str, str]] = []
    for name in sorted(LOCAL_FILES):
        if name in SOURCES_EXCLUDED:
            continue
        rows.append((reference.sha256_file(HERE / name), "local:" + name))
    rows.sort(key=lambda row: row[1])
    return "".join("%s  %s\n" % row for row in rows).encode("ascii")


def write_sources() -> str:
    data = sources_bytes()
    _write("SOURCES.sha256", data)
    digest = reference.sha256_bytes(data)
    print("SOURCES.sha256 " + digest)
    return digest


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--all"]:
        args = ["all"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "artifact", nargs="?", default="all",
        choices=("all", "report", "sha256", "contract", "sources"),
    )
    parsed = parser.parse_args(args)
    if parsed.artifact in ("all", "report"):
        write_report()
    if parsed.artifact in ("all", "sha256"):
        write_report_sha256()
    if parsed.artifact in ("all", "contract"):
        write_contract()
    if parsed.artifact in ("all", "sources"):
        write_sources()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
