# SPDX-FileCopyrightText: 2026 Hovhannes Tsakanyan
# SPDX-License-Identifier: Apache-2.0
"""Regenerate SDK-ZIPENHANCER-S blocker evidence deterministically."""

from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))

import reference  # noqa: E402


def write_generated() -> dict[str, str]:
    contract = reference.build_contract()
    report = reference.build_report()
    contract_bytes = reference.canonical_bytes(contract)
    report_bytes = reference.canonical_bytes(report)
    digest = reference.report_digest(report)

    (reference.HERE / "contract.json").write_bytes(contract_bytes)
    (reference.HERE / "report.json").write_bytes(report_bytes)
    (reference.HERE / "report.json.sha256").write_text(
        f"{digest}  report.json\n", encoding="utf-8"
    )
    # SOURCES.sha256 is written last and excludes itself.
    (reference.HERE / "SOURCES.sha256").write_text(
        reference.sources_manifest(), encoding="utf-8"
    )
    return {
        "contract_sha256": reference.sha256_bytes(contract_bytes),
        "report_sha256": digest,
        "sources_sha256": reference.sha256_file(reference.HERE / "SOURCES.sha256"),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--all",
        action="store_true",
        help="regenerate contract, report, report digest and SOURCES manifest (default)",
    )
    args = parser.parse_args(argv)
    digests = write_generated()
    print(
        "PASS run --all decision=DEFER status=incomplete qualification=not_qualified "
        f"contract_sha256={digests['contract_sha256']} "
        f"report_sha256={digests['report_sha256']} "
        f"sources_sha256={digests['sources_sha256']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
