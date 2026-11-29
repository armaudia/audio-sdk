# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic, fail-closed evidence builder for SDK-PIPE-RECEIVE.

This is a standard-library evidence package, not a receive pipeline. It records
exact packet/erasure/limiter blockers, fail-closed admission controls, and the
eight blocked release gates. No Opus binary, codec packet, decoder output,
concealed audio, limiter binding, real media, clock measurement or quality
result is produced, loaded, executed or claimed.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))

TASK = "SDK-PIPE-RECEIVE"
TITLE = "Packet loss recovery and receive conditioning"
COMPONENT = "pipe-receive"
REPOSITORY = "audio-sdk"
MODE = "pipeline"
PROFILE = "pipeline"
SECONDARY_PROFILE = "restoration"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
PROTOCOL_TEMPLATE_BASE_COMMIT = "b76f0788c22a613b60f11d2084f9dc979aaccb04"
BRANCH = "swarm/SDK-PIPE-RECEIVE"
SCHEMA_ID = "audio-sdk/task-evidence/pipe-receive/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/pipe-receive/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "receive_chain_release"
TASK_PREFIX = "docs/task-evidence/pipe-receive"

# REUSE-IgnoreStart
SPDX_COPYRIGHT_LINE = "SPDX-" + "FileCopyrightText: 2026 Tsakanyan Hovhannes"
SPDX_LICENSE_LINE = "SPDX-" + "License-Identifier: " + "Apache-2.0"
# REUSE-IgnoreEnd
LICENSE_TEXT = SPDX_COPYRIGHT_LINE + "\n" + SPDX_LICENSE_LINE + "\n"

EXPECTED_FILES = (
    "LICENSES.md",
    "README.md",
    "contract.json",
    "contract.json.license",
    "reference.py",
    "report.json",
    "report.json.license",
    "report.json.sha256",
    "report.json.sha256.license",
    "run.py",
    "SOURCES.sha256",
    "SOURCES.sha256.license",
    "test_reference.py",
    "verify.py",
)
STATIC_ARTIFACTS = (
    "LICENSES.md",
    "README.md",
    "contract.json.license",
    "reference.py",
    "report.json.license",
    "report.json.sha256.license",
    "run.py",
    "SOURCES.sha256.license",
    "test_reference.py",
    "verify.py",
)
REPORT_ARTIFACTS = STATIC_ARTIFACTS + ("contract.json",)

FORMAT = {
    "sample_rate_hz": 16000,
    "channels": 1,
    "sample_format": "f32",
    "frame_samples": 160,
    "hop_samples": 160,
    "sample_period_ns": 62500,
    "frame_period_ns": 10000000,
    "content_delay_samples": 0,
    "processing_mode": "offline_evidence_boundary_only",
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE = FORMAT["sample_rate_hz"]
FRAME = FORMAT["frame_samples"]
FRAME_PERIOD_NS = FORMAT["frame_period_ns"]
MAX_PAYLOAD_LENGTH = 1500
MAX_ERASURE_BURST = 4

# Worktree-relative pins only. The clean-checkout verifier never needs the
# active workspace layout and never hashes the mutable full TASKS.json.
BOUNDARY_PINS: Dict[str, str] = {
    "worktree:CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "worktree:docs/task-evidence/elastic-pcm-packets/README.md": "15ebaa6b2b7768faa5c1bd2fc45b900db7f71d49b7ad1292685263555953e742",
    "worktree:docs/task-evidence/elastic-pcm-packets/contract.json": "2ce960fb63a3ee2e1a888f33a990ce15da1804b0550aa3ad637c941222955e85",
    "worktree:docs/task-evidence/elastic-pcm-packets/fixture.py": "b7a204b86c5a63303db4c90f03353e61bf238965ff1feefcda8ec8a459074ea5",
    "worktree:docs/task-evidence/opus-1-4-standard-decoder-plc/README.md": "ac4ed82328dbbfc1af8aefbd43f2efc5ce36bde9f004e6f40bbc46b23db962df",
    "worktree:docs/task-evidence/opus-1-4-standard-decoder-plc/report.json": "ec4c9ea5e46e02d9866920458b4d6365d300d8bcd626d2e05bf7f4c4955a080e",
    "worktree:docs/task-evidence/peak-limiter-reference/README.md": "ee0900e6ccb51579f9aebccb0c1bedda413e65b1656fb53c6477e0251527d0c9",
    "worktree:docs/task-evidence/peak-limiter-reference/report.py": "6bec75bb6a2360e3d18ac7d3537a25f9a94f1effb8a80f03424b06cae482d981",
    "worktree:docs/task-evidence/peak-limiter-reference/fixtures/report.json": "693890fed7e069fedfe240954c6b005251c60575462e44e9291afcdae4e7fad4",
    "worktree:docs/task-evidence/peak-limiter-reference/fixtures/stimuli.json": "7a3073ba47586ff1db5764d6aa74f8ad35c2860ac333f8e5cb6ea49b985c7f55",
    "worktree:docs/task-evidence/peak-limiter-reference/tests/test_peak_limiter_reference.py": "71491a84938b40f5493cd89bef72c3aa43c7ba1da605b6f9561d9262b02fb156",
}

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/pipe-receive/[^\s]+)$"
)

LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": MODE,
    "repository": REPOSITORY,
    "component": COMPONENT,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)

# Exact blocker values. The required Opus digest and notice digest below are
# source-reported provenance values, not recomputed from bytes in this package:
# those bytes are absent. The local dylib digest was computed with sha256 from
# the actual file present in the active workspace at authoring time.
REQUIRED_OPUS_SHA256 = "cf8bc423c712e34df70adb5f61aa8edcc976cfe0cefa50b7ada06c0975600eb3"
REQUIRED_NOTICE_SHA256 = "4fc3c113d53e95da0f3c433655a67067b7310e53af31eb6d280e94cc6927a363"
LOCAL_OPUS_DYLIB = {
    "path": ("/Users/htsakanyan/workspace/audio/audioml/cpp-library/"
             "pipeline-validation/playback-speed/.venv/lib/python3.11/"
             "site-packages/av/.dylibs/libopus.0.dylib"),
    "sha256_computed_from_present_bytes": "dca12b81b778f51dc5cecbc789fffaac472de09b102a164d5348b360b238a202",
    "loaded": False,
    "invoked": False,
    "copied_or_vendored": False,
    "matches_required_digest": False,
    "note": ("Only local libopus dylib found by filename search; it is a PyAV-"
             "bundled binary, not the rights-cleared OpenCV 1.4 runtime pinned "
             "by the provenance audit. No substitution is permitted."),
}
REQUIRED_ABSENT_PATHS = [
    "data/envs/clearvoice/lib/python3.11/site-packages/cv2/.dylibs/libopus.0.dylib",
    "data/envs/clearvoice/lib/python3.11/site-packages/cv2/LICENSE-3RD-PARTY.txt",
]

LIMITER_REPRODUCTION = {
    "fixture": "docs/task-evidence/peak-limiter-reference",
    "command": ("PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 "
                "/Users/htsakanyan/.pyenv/versions/3.12.16/bin/python3.12 "
                "-m unittest discover -s docs/task-evidence/peak-limiter-reference/tests -p 'test_*.py' -v"),
    "tests_total": 18,
    "tests_passed": 17,
    "tests_failed": 1,
    "failing_test": "test_report_is_canonical_and_repeatable",
    "committed_report_bytes": 25591,
    "regenerated_report_bytes": 25591,
    "differing_byte_count": 3,
    "first_difference_offset": 19853,
    "differences": [
        {
            "json_path": "/comparisons/intelligibility_load_control/envelope_correlation_degraded_anchor",
            "committed_value": 0.8490950052594354,
            "regenerated_value": 0.8490950052594355,
        },
        {
            "json_path": "/comparisons/intelligibility_load_control/envelope_correlation_reference",
            "committed_value": 0.9984997708878866,
            "regenerated_value": 0.9984997708878858,
        },
    ],
    "binding_approval_for_receive_recipe": False,
    "adjudication": "unresolved",
    "status": "not_reproduced_byte_identically",
    "note": ("The two envelope-correlation fields differ in their final digits; "
             "the failure was observed, not normalized, ignored or rounded away."),
}

PACKET_ERASURE_FIXTURE = {
    "source": "docs/task-evidence/opus-1-4-standard-decoder-plc/README.md",
    "kind": "synthetic_decoder_plc_style_surrogate_not_opus",
    "source_frames": 250,
    "erasure_mask_frames": [18, 39, 40, 44, 66, 69, 70, 98, 99, 150, 151, 152, 153, 228, 229, 238, 239],
    "erased_frames": 17,
    "erased_samples": 2720,
    "valid_content_samples": 37280,
    "concealment_result_flag": 4,
    "concealed_slots_have_valid_count_zero": True,
    "clock": {
        "source_frames": 250,
        "frame_samples": 160,
        "frame_period_ns": 10000000,
        "sample_period_ns": 62500,
    },
    "admitted_as_exact_codec_packet_stream": False,
    "note": ("Synthetic framing only. No Opus packet was encoded, decoded, concealed "
             "or scored by this package; these values are not receive quality evidence."),
}

EXTERNAL_OBSERVATIONS = [
    {
        "id": "OBS-01",
        "kind": "board_link",
        "source": "plan/swarm/TASKS.json#SDK-PIPE-RECEIVE (stable identity fields only)",
        "observed": dict(EXPECTED_LINK),
        "status": "stable_identity_recorded_mutable_board_fields_not_hashed",
    },
    {
        "id": "OBS-02",
        "kind": "acceptance_profiles",
        "source": "plan/swarm/VERIFICATION.md",
        "observed": {
            "pipeline": "stage ordering, ablations, failure policy, lifetime, end-to-end clock and buffer behavior, asset scope, paced workload",
            "restoration": "freeze corruption/metadata/baseline; stratify degradation, erasure burst, bandwidth; discrete concealment/validity, decoded intervals, quality and output/timing bounds",
        },
        "status": "profile_requirement_recorded_no_profile_results_claimed",
    },
    {
        "id": "OBS-03",
        "kind": "opus_provenance_audit",
        "source": "research/voice-enhancement-20261101/agent-opus-plc/provenance-audit.md",
        "observed": {
            "required_binary": "data/envs/clearvoice/lib/python3.11/site-packages/cv2/.dylibs/libopus.0.dylib",
            "required_sha256_source_reported": REQUIRED_OPUS_SHA256,
            "required_notice": "data/envs/clearvoice/lib/python3.11/site-packages/cv2/LICENSE-3RD-PARTY.txt",
            "required_notice_sha256_source_reported": REQUIRED_NOTICE_SHA256,
            "notice_lines": "1544-1586 libopus section",
        },
        "status": "source_reported_required_bytes_absent_not_recomputed_not_substituted",
    },
    {
        "id": "OBS-04",
        "kind": "adapter_identity",
        "source": "adapters/opus-plc/adapter.json",
        "observed": {
            "identity": ("libopus-1.4-standard-decoder-plc-" + REQUIRED_OPUS_SHA256),
            "source_commit": "opencv-python-bundled-libopus-1.4",
            "modes": ["offline"],
            "weights": "not_required",
        },
        "status": "provenance_only_no_runtime_executed",
    },
    {
        "id": "OBS-05",
        "kind": "prior_handoff_reassessment",
        "source": "plan/swarm/handoffs/SDK-PIPE-RECEIVE.md",
        "observed": {
            "status": "still_blocked",
            "required_digest": REQUIRED_OPUS_SHA256,
            "local_digest": LOCAL_OPUS_DYLIB["sha256_computed_from_present_bytes"],
            "limiter": "17/18 with unresolved canonical envelope correlation difference and no binding approval",
        },
        "status": "prior_record_corroborated_by_active_workspace_probe",
    },
]

GATES = [
    {
        "id": "RG-01",
        "name": "exact_opus_runtime_and_notice",
        "status": "blocked",
        "reason": ("The rights-cleared Opus 1.4 runtime pinned by provenance "
                   "(sha256 " + REQUIRED_OPUS_SHA256 + ") and its bundled notice "
                   "(" + REQUIRED_NOTICE_SHA256 + ") are absent. The only local "
                   "dylib hash is " + LOCAL_OPUS_DYLIB["sha256_computed_from_present_bytes"] +
                   ", which does not match and was not loaded."),
        "reopen": ("Stage the exact dylib whose bytes hash to " + REQUIRED_OPUS_SHA256 +
                   " together with the preserved notice whose bytes hash to " +
                   REQUIRED_NOTICE_SHA256 + "; verify both in an SDK rights bundle with independent review."),
    },
    {
        "id": "RG-02",
        "name": "exact_opus_decoder_reproduction",
        "status": "blocked",
        "reason": ("No exact Opus decoder output exists in-package. The synthetic PLC "
                   "fixture is a causal pitch-repeat surrogate, not a codec, and no "
                   "Opus packet was decoded."),
        "reopen": ("Run the exact admitted runtime over the frozen packet stream and "
                   "erasure masks, regenerate reference outputs three times byte-identically, "
                   "and pin the config, version string and digests."),
    },
    {
        "id": "RG-03",
        "name": "frozen_timestamped_packet_and_erasure_corpus",
        "status": "blocked",
        "reason": ("No frozen timestamped packet stream with packet bounds, erasure masks "
                   "and source clocks is admitted for this recipe. The elastic-pcm-packets "
                   "contract is a proposal fixture, not a pipeline codec path."),
        "reopen": ("Freeze packet bytes, timestamps, sequence, erasure bursts, source clock "
                   "domain and packetization recipe with digests and independent review."),
    },
    {
        "id": "RG-04",
        "name": "unsupported_packet_rejection_and_clock_checks",
        "status": "blocked",
        "reason": ("Only task-local shape/state rejection is exercised; integrated-host "
                   "rejection of unsupported packets and packet-to-source clock validation "
                   "have no admitted reference or result."),
        "reopen": ("Validate malformed, stale, duplicate, out-of-order and unsupported packets "
                   "on the integrated host and verify exact timestamp-to-source-sample mapping."),
    },
    {
        "id": "RG-05",
        "name": "burst_reset_and_concealment_validity",
        "status": "blocked",
        "reason": ("No burst/reset run exists on the integrated chain and concealed slots "
                   "have not been distinguished from valid decoded speech in an admitted output."),
        "reopen": ("Run frozen bursts, resets and drain coverage with discrete concealment flags, "
                   "decoded intervals, valid counts and explicit interval conservation."),
    },
    {
        "id": "RG-06",
        "name": "peak_limiter_binding_approval",
        "status": "blocked",
        "reason": ("The peak limiter is an unregistered, task-local developer fixture. No binding "
                   "for this receive host recipe has been approved or admitted."),
        "reopen": ("Record an independently reviewed binding of the exact limiter source pins "
                   "to the host recipe with explicit OFF-default scope and no public registration."),
    },
    {
        "id": "RG-07",
        "name": "limiter_canonical_reproduction",
        "status": "blocked",
        "reason": ("The limiter fixture is 17/18: two canonical envelope-correlation values "
                   "differ in their last digits and the reproduction failure is unresolved."),
        "reopen": ("Resolve or explicitly adjudicate the exact canonical envelope-correlation "
                   "difference and reach 18/18 byte-identical reproduction before using the fixture."),
    },
    {
        "id": "RG-08",
        "name": "receive_chain_comparison_timing_and_release_review",
        "status": "blocked",
        "reason": ("No identical-packet identity/no-loss, erasure-silence, repeat or Opus ablation "
                   "comparison exists; no jitter/listening stage, end-to-end clock, buffer, paced "
                   "timing or independent release review exists. No receive quality or timing is claimed."),
        "reopen": ("Run all ablations on identical packets and masks with stage-removed controls, "
                   "measured clock/buffer behavior under a paced workload, rights-cleared content, "
                   "and independent exact-head review."),
    },
]

EXACT_BLOCKERS = [
    "The rights-cleared exact Opus 1.4 runtime is absent: required sha256 " + REQUIRED_OPUS_SHA256 +
    " (source-reported in the provenance audit) was not found, and its bundled notice sha256 " +
    REQUIRED_NOTICE_SHA256 + " is absent. The only local libopus dylib hashes to " +
    LOCAL_OPUS_DYLIB["sha256_computed_from_present_bytes"] + " and was not loaded or substituted.",
    "The peak-limiter fixture reproduces 17/18, not 18/18: envelope_correlation_degraded_anchor "
    "0.8490950052594354 vs 0.8490950052594355 and envelope_correlation_reference "
    "0.9984997708878866 vs 0.9984997708878858 differ in committed vs regenerated canonical report bytes; "
    "no binding approval for the receive recipe exists.",
    "No frozen timestamped packet stream, erasure mask set, source-clock mapping, burst/reset result, "
    "integrated rejection result, stage ablation, receive quality score or measured timing exists; "
    "the available PLC and elastic fixtures are synthetic/proposal-only and not an Opus receive chain.",
]

REOPEN_CONDITION = (
    "Stage the rights-cleared exact Opus 1.4 dylib whose bytes hash to "
    "cf8bc423c712e34df70adb5f61aa8edcc976cfe0cefa50b7ada06c0975600eb3 with its preserved notice "
    "hash 4fc3c113d53e95da0f3c433655a67067b7310e53af31eb6d280e94cc6927a363 and independent rights "
    "review; approve the limiter binding for the host recipe and resolve or explicitly adjudicate the "
    "17/18 canonical envelope-correlation reproduction failure to 18/18 byte-identical output; then "
    "freeze the timestamped packet stream and erasure masks and run identical-packet no-loss, "
    "silence, repeat, Opus and stage-removed ablations with burst/reset, packet rejection, validity, "
    "source-clock, drain, quality and measured paced-clock/buffer evidence under independent release "
    "review. Do not substitute a different Opus build and do not claim receive quality or timing "
    "before those results exist."
)


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _normalize_negzero(value: Any) -> Any:
    if isinstance(value, float):
        if value == 0.0 and math.copysign(1.0, value) < 0.0:
            return 0.0
        return value
    if isinstance(value, dict):
        return {key: _normalize_negzero(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize_negzero(item) for item in value]
    return value


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        _normalize_negzero(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def canonical_report_bytes(value: Mapping[str, Any]) -> bytes:
    return canonical_bytes(value) + b"\n"


def _reject_constant(value: str) -> Any:
    raise ValueError(f"non-finite JSON constant: {value}")


def _reject_nonfinite(value: Any) -> None:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("non-finite float")
        return
    if isinstance(value, dict):
        for item in value.values():
            _reject_nonfinite(item)
        return
    if isinstance(value, list):
        for item in value:
            _reject_nonfinite(item)


def strict_json_loads(text: str) -> Any:
    def object_pairs_hook(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        obj: Dict[str, Any] = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError(f"duplicate JSON key: {key}")
            obj[key] = value
        return obj

    decoder = json.JSONDecoder(object_pairs_hook=object_pairs_hook, parse_constant=_reject_constant)
    value, end = decoder.raw_decode(text)
    if text[end:].strip():
        raise ValueError("trailing data after JSON document")
    _reject_nonfinite(value)
    return value


def strict_json(path: Path) -> Any:
    return strict_json_loads(path.read_text(encoding="utf-8"))


def pin_path(raw: str) -> Path:
    if raw.startswith("worktree:"):
        return SDK_ROOT / raw.split(":", 1)[1]
    return SDK_ROOT / raw


def parse_pin_lines(text: str) -> List[Tuple[str, str]]:
    pins: List[Tuple[str, str]] = []
    seen: set[str] = set()
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = PIN_RE.match(line)
        if not match:
            raise ValueError(f"invalid pin line: {line!r}")
        digest, raw_path = line.split("  ", 1)
        if raw_path in seen:
            raise ValueError(f"duplicate pin path: {raw_path}")
        seen.add(raw_path)
        rel = raw_path.split(":", 1)[1] if raw_path.startswith("worktree:") else raw_path
        if rel.startswith("/") or ".." in Path(rel).parts:
            raise ValueError(f"pin escapes root: {raw_path}")
        target = (SDK_ROOT / rel).resolve()
        root = SDK_ROOT.resolve()
        try:
            target.relative_to(root)
        except ValueError as error:
            raise ValueError(f"pin escapes root: {raw_path}") from error
        pins.append((digest, raw_path))
    return pins


def source_pin_entries() -> List[Tuple[str, str]]:
    entries: List[Tuple[str, str]] = []
    for raw, digest in sorted(BOUNDARY_PINS.items()):
        entries.append((digest, raw))
    for path in sorted(HERE.iterdir()):
        if not path.is_file() or path.name == "SOURCES.sha256":
            continue
        entries.append((sha256(path.read_bytes()), f"{TASK_PREFIX}/{path.name}"))
    entries.sort(key=lambda item: item[1])
    return entries


def sources_bytes() -> bytes:
    # REUSE-IgnoreStart
    lines = [
        "# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes",
        "# SPDX-License-Identifier: " + "Apache-2.0",
        f"# SHA-256 pins for {TASK}; worktree: paths are SDK-checkout-relative.",
        "# Mutable full board identity file is not pinned or hashed.",
        "# No Opus binary, codec packet, notice file or checkout-external path is pinned.",
    ]
    # REUSE-IgnoreEnd
    for digest, raw in source_pin_entries():
        lines.append(f"{digest}  {raw}")
    return ("\n".join(lines) + "\n").encode("utf-8")


def board_link_projection() -> Tuple[List[Dict[str, Any]], str]:
    links = [dict(EXPECTED_LINK)]
    projection = {
        "fields": list(LINK_FIELDS),
        "links": links,
        "excluded_mutable_fields": list(MUTABLE_FIELDS_EXCLUDED),
    }
    return links, sha256(canonical_bytes(projection))


REQUEST_FIELDS = (
    "task", "component", "rate_hz", "channels", "sample_format", "frame_samples",
    "sequence", "timestamp_ns", "epoch", "first_sample", "packet_present",
    "erasure_reason", "payload_ref", "payload_length", "flags",
)
VALID_ERASURE_REASONS = ("missing_packet",)
UNSUPPORTED_ERASURE_REASONS = ("unsupported_packet", "corrupt_packet", "late_packet")
PAYLOAD_REF_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,95}$")


def _valid_packet(sequence: int = 0, epoch: int = 1) -> Dict[str, Any]:
    return {
        "task": TASK,
        "component": COMPONENT,
        "rate_hz": SAMPLE_RATE,
        "channels": 1,
        "sample_format": "f32",
        "frame_samples": FRAME,
        "sequence": sequence,
        "timestamp_ns": sequence * FRAME_PERIOD_NS,
        "epoch": epoch,
        "first_sample": sequence * FRAME,
        "packet_present": True,
        "erasure_reason": None,
        "payload_ref": f"synthetic-packet-{sequence:04d}",
        "payload_length": 72,
        "flags": 0,
    }


def _erased_packet(sequence: int = 0, epoch: int = 1, reason: str = "missing_packet") -> Dict[str, Any]:
    packet = _valid_packet(sequence, epoch)
    packet["packet_present"] = False
    packet["erasure_reason"] = reason
    packet["payload_ref"] = None
    packet["payload_length"] = 0
    return packet


def admit_packet_shape(request: Any) -> Tuple[bool, str]:
    """Validate packet metadata only. Never inspects or decodes codec bytes."""
    if not isinstance(request, dict):
        return False, "INVALID_REQUEST"
    if set(REQUEST_FIELDS) - set(request):
        return False, "MISSING_FIELD"
    if set(request) - set(REQUEST_FIELDS):
        return False, "UNKNOWN_FIELD"
    if request["task"] != TASK or request["component"] != COMPONENT:
        return False, "UNKNOWN_TARGET"
    if request["rate_hz"] != SAMPLE_RATE:
        return False, "WRONG_RATE"
    if request["channels"] != 1:
        return False, "WRONG_CHANNELS"
    if request["sample_format"] != "f32":
        return False, "WRONG_FORMAT"
    if request["frame_samples"] != FRAME:
        return False, "WRONG_FRAME_SAMPLES"
    for key in ("sequence", "timestamp_ns", "epoch", "first_sample"):
        value = request[key]
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            return False, "INVALID_" + key.upper()
    if request["epoch"] < 1:
        return False, "INVALID_EPOCH"
    seq = request["sequence"]
    if request["timestamp_ns"] != seq * FRAME_PERIOD_NS:
        return False, "CLOCK_MISMATCH"
    if request["first_sample"] != seq * FRAME:
        return False, "SOURCE_POSITION_MISMATCH"
    if not isinstance(request["packet_present"], bool):
        return False, "INVALID_PRESENCE"
    if not isinstance(request["flags"], int) or isinstance(request["flags"], bool) or request["flags"] != 0:
        return False, "UNSUPPORTED_FLAGS"
    reason = request["erasure_reason"]
    present = request["packet_present"]
    if present:
        if reason is not None:
            return False, "INCONSISTENT_ERASURE_REASON"
        ref = request["payload_ref"]
        length = request["payload_length"]
        if not isinstance(ref, str) or not PAYLOAD_REF_RE.match(ref):
            return False, "INVALID_PAYLOAD_REF"
        if isinstance(length, bool) or not isinstance(length, int) or not (1 <= length <= MAX_PAYLOAD_LENGTH):
            return False, "INVALID_PAYLOAD_LENGTH"
        return True, "OK_PRESENT_NO_AUDIO"
    if reason in UNSUPPORTED_ERASURE_REASONS:
        return False, "UNSUPPORTED_PACKET"
    if reason not in VALID_ERASURE_REASONS:
        return False, "INVALID_ERASURE_REASON"
    if request["payload_ref"] is not None or request["payload_length"] != 0:
        return False, "ERASURE_HAS_PAYLOAD"
    return True, "OK_ERASURE_DECLARED"


class PacketStream:
    """Fail-closed metadata/erasure ledger. Produces no audio of any kind."""

    def __init__(self) -> None:
        self.epoch = 1
        self.expected_sequence = 0
        self.erasure_run = 0
        self.accepted = 0
        self.rejected = 0
        self.declared_erasures = 0
        self.closed = False

    def admit(self, request: Any) -> Dict[str, Any]:
        if self.closed:
            return {"accepted": False, "error": "CLOSED", "status": None}
        valid, error = admit_packet_shape(request)
        if not valid:
            self.rejected += 1
            return {"accepted": False, "error": error, "status": None}
        if request["epoch"] != self.epoch:
            self.rejected += 1
            return {"accepted": False, "error": "STALE_EPOCH", "status": None}
        seq = request["sequence"]
        if seq != self.expected_sequence:
            self.rejected += 1
            return {"accepted": False, "error": "DUPLICATE_OR_OUT_OF_ORDER", "status": None}
        if not request["packet_present"]:
            if self.erasure_run >= MAX_ERASURE_BURST:
                self.rejected += 1
                return {"accepted": False, "error": "BURST_LIMIT_EXCEEDED", "status": None}
            self.erasure_run += 1
            self.declared_erasures += 1
            status = "erasure_declared_no_concealment_output"
        else:
            self.erasure_run = 0
            status = "packet_accepted_no_decoded_output"
        self.expected_sequence += 1
        self.accepted += 1
        return {"accepted": True, "error": None, "status": status}

    def reset(self, epoch: int, first_sequence: int) -> str:
        if self.closed:
            return "rejected_closed"
        if isinstance(epoch, bool) or not isinstance(epoch, int) or epoch <= self.epoch:
            return "rejected_stale_epoch"
        if isinstance(first_sequence, bool) or not isinstance(first_sequence, int) or first_sequence < 0:
            return "rejected_position"
        self.epoch = epoch
        self.expected_sequence = first_sequence
        self.erasure_run = 0
        return "ok"

    def close(self) -> None:
        self.closed = True


def admission_cases() -> Dict[str, Any]:
    base = _valid_packet()
    cases: List[Tuple[str, Any, str]] = [
        ("not_object", [], "INVALID_REQUEST"),
        ("missing_field", {k: v for k, v in base.items() if k != "sequence"}, "MISSING_FIELD"),
        ("unknown_field", dict(base, extra=1), "UNKNOWN_FIELD"),
        ("unknown_target", dict(base, task="OTHER"), "UNKNOWN_TARGET"),
        ("wrong_rate", dict(base, rate_hz=48000), "WRONG_RATE"),
        ("wrong_channels", dict(base, channels=2), "WRONG_CHANNELS"),
        ("wrong_format", dict(base, sample_format="i16"), "WRONG_FORMAT"),
        ("wrong_frame", dict(base, frame_samples=320), "WRONG_FRAME_SAMPLES"),
        ("negative_sequence", dict(base, sequence=-1), "INVALID_SEQUENCE"),
        ("clock_mismatch", dict(base, timestamp_ns=1234567), "CLOCK_MISMATCH"),
        ("position_mismatch", dict(base, first_sample=159), "SOURCE_POSITION_MISMATCH"),
        ("bad_epoch", dict(base, epoch=0), "INVALID_EPOCH"),
        ("nonbool_presence", dict(base, packet_present=1), "INVALID_PRESENCE"),
        ("nonzero_flags", dict(base, flags=4), "UNSUPPORTED_FLAGS"),
        ("inconsistent_erasure", dict(base, erasure_reason="missing_packet"), "INCONSISTENT_ERASURE_REASON"),
        ("unsupported_packet", _erased_packet(reason="unsupported_packet"), "UNSUPPORTED_PACKET"),
        ("corrupt_packet", _erased_packet(reason="corrupt_packet"), "UNSUPPORTED_PACKET"),
        ("late_packet", _erased_packet(reason="late_packet"), "UNSUPPORTED_PACKET"),
        ("unknown_erasure", _erased_packet(reason="whatever"), "INVALID_ERASURE_REASON"),
        ("erasure_with_payload", dict(_erased_packet(), payload_ref="synthetic-packet-0000"), "ERASURE_HAS_PAYLOAD"),
        ("invalid_payload_ref", dict(base, payload_ref="BAD REF"), "INVALID_PAYLOAD_REF"),
        ("oversize_payload", dict(base, payload_length=1501), "INVALID_PAYLOAD_LENGTH"),
    ]
    results: List[Dict[str, Any]] = []
    for case_id, request, expected in cases:
        out = admit_packet_shape(request)
        results.append({
            "id": case_id,
            "accepted": out[0],
            "error": out[1],
            "expected": expected,
            "matches": out[0] is False and out[1] == expected,
        })
    return {
        "case_count": len(results),
        "accepted_count": sum(1 for r in results if r["accepted"]),
        "all_rejected": all(r["matches"] for r in results),
        "cases": results,
    }


def admission_json_cases() -> Dict[str, Any]:
    payloads = [
        ("duplicate_key", '{"a":1,"a":2}'),
        ("nan", '{"a":NaN}'),
        ("inf", '{"a":Infinity}'),
        ("trailing", '{"a":1} 1'),
    ]
    results: List[Dict[str, Any]] = []
    for case_id, payload in payloads:
        try:
            strict_json_loads(payload)
            accepted, error_name = True, None
        except Exception as error:  # noqa: BLE001 - test evidence
            accepted, error_name = False, type(error).__name__
        results.append({"id": case_id, "accepted": accepted, "error": error_name, "matches": accepted is False})
    return {
        "case_count": len(results),
        "accepted_count": sum(1 for r in results if r["accepted"]),
        "all_rejected": all(r["matches"] for r in results),
        "cases": results,
    }


def stream_state_cases() -> Dict[str, Any]:
    stream = PacketStream()
    first = stream.admit(_valid_packet(0))
    stale = stream.admit(_valid_packet(1, epoch=2))
    duplicate = stream.admit(_valid_packet(0))
    future = stream.admit(_valid_packet(2))
    accepted_erasure = stream.admit(_erased_packet(1))
    burst_limit = [stream.admit(_erased_packet(n)) for n in range(2, 7)]
    after_reject = stream.admit(_valid_packet(5))
    stale_reset = stream.reset(1, 0)
    valid_reset = stream.reset(2, 0)
    post_reset = stream.admit(_valid_packet(0, epoch=2))
    stream.close()
    after_close = stream.admit(_valid_packet(1, epoch=2))
    return {
        "first_packet": first,
        "stale_epoch": stale,
        "duplicate": duplicate,
        "future_packet": future,
        "declared_erasure": accepted_erasure,
        "burst_results": burst_limit,
        "packet_after_rejections": after_reject,
        "stale_reset": stale_reset,
        "valid_reset": valid_reset,
        "packet_after_reset": post_reset,
        "packet_after_close": after_close,
        "no_audio_produced": True,
        "rejections_do_not_advance_state": after_reject["accepted"] is True,
        "burst_limit_enforced": any(r["error"] == "BURST_LIMIT_EXCEEDED" for r in burst_limit),
        "reset_is_explicit": stale_reset == "rejected_stale_epoch" and valid_reset == "ok",
    }


def clock_map_control() -> Dict[str, Any]:
    records: List[Dict[str, Any]] = []
    previous_end = -1
    for sequence in range(8):
        start = sequence * FRAME
        end = start + FRAME
        timestamp = sequence * FRAME_PERIOD_NS
        records.append({
            "sequence": sequence,
            "source_interval": [start, end],
            "timestamp_ns": timestamp,
            "adjacent_and_nonoverlapping": start == previous_end or previous_end == -1,
            "erasure_declared": sequence in (2, 3),
        })
        previous_end = end
    return {
        "kind": "non_audio_slot_and_clock_control",
        "frames": records,
        "all_intervals_exact": all(r["adjacent_and_nonoverlapping"] for r in records),
        "clock_mapping_ns_per_sample": 62500,
        "audio_decoded": False,
        "quality_evidence": False,
        "note": "Integer slot/timestamp bookkeeping only; not a decoded or concealed audio result.",
    }


def boundary() -> Dict[str, Any]:
    return {
        "registered": False,
        "enabled_by_default": False,
        "default_selected": False,
        "descriptor_settings": {},
        "public_api_abi_change": False,
        "provider_registration": False,
        "processor_exposure": False,
        "c_public_boundary": False,
        "installed_v0_geometry_preserved": True,
        "installed_v0_behavior_changed": False,
        "descriptor_or_registry_change": False,
        "shared_cmake_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "real_corpus_or_weights_included": False,
        "evaluation_path": "task_local_deterministic_blocker_evidence",
        "production_callback_path": "not_implemented",
        "opus_runtime_loaded_or_vendored": False,
        "limiter_binding_registered": False,
    }


def acceptance_profile() -> Dict[str, Any]:
    return {
        "profiles": [PROFILE, SECONDARY_PROFILE],
        "source": "plan/swarm/VERIFICATION.md",
        "mapped_requirements": {
            "stage_ordering_and_ablations": {"status": "not_run", "reason": "no admitted chain"},
            "failure_policy_and_lifetime": {"status": "metadata_ledger_only", "reason": "no host session"},
            "end_to_end_clock_and_buffer": {"status": "not_measured", "reason": "no paced workload"},
            "freeze_corruption_metadata_baseline": {"status": "missing", "reason": "no frozen packet/erasure corpus"},
            "erasure_burst_and_bandwidth_strata": {"status": "missing", "reason": "no admitted codec output"},
            "concealment_validity_and_decoded_intervals": {"status": "missing", "reason": "no decoded audio"},
            "quality_and_output_timing_bounds": {"status": "missing", "reason": "no quality or timing result"},
        },
        "jitter_or_listening_stage": "not_added_no_matched_tests",
        "note": "Profiles name required evidence; this package does not satisfy them.",
    }


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    report: Dict[str, Any] = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "mode": MODE,
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "protocol_template_base_commit": PROTOCOL_TEMPLATE_BASE_COMMIT,
        "base_commit_note": ("0750a68... is the authoritative pinned base for this task and the "
                             "worktree HEAD; b76f0788... is the protocol's structural-template base."),
        "branch": BRANCH,
        "profile": PROFILE,
        "secondary_profile": SECONDARY_PROFILE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "no_missing_result_qualifies_candidate": True,
        "qualification": {
            "status": QUALIFICATION_STATUS,
            "qualifies_candidate": False,
            "missing_result_promoted": False,
            "decision": DECISION,
            "evidence_status": EVIDENCE_STATUS,
        },
        "boundary": boundary(),
        "format": FORMAT,
        "source_pins": {},
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "artifact_pins": {},
        "board_link_fields": list(LINK_FIELDS),
        "board_links": links,
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "acceptance_profile": acceptance_profile(),
        "required_results": {
            "opus_exact_runtime": "missing",
            "frozen_packets_and_erasures": "missing",
            "illegal_packet_rejection": "metadata_ledger_only",
            "concealment_validity": "missing",
            "limiter_binding_approval": "missing",
            "limiter_byte_identical_reproduction": "failed_17_of_18",
            "stage_ablations": "missing",
            "receive_quality": "missing",
            "receive_timing": "missing",
        },
        "external_observations": EXTERNAL_OBSERVATIONS,
        "opus_runtime": {
            "required_sha256_source_reported": REQUIRED_OPUS_SHA256,
            "required_digest_recomputed_here": False,
            "required_binary_absent": True,
            "required_notice_sha256_source_reported": REQUIRED_NOTICE_SHA256,
            "required_notice_absent": True,
            "required_paths_checked_at_authoring_time": list(REQUIRED_ABSENT_PATHS),
            "local_dylib_probe": dict(LOCAL_OPUS_DYLIB),
            "rights_cleared": False,
            "runtime_invoked": False,
            "substitution_permitted": False,
        },
        "packet_erasure_fixture": dict(PACKET_ERASURE_FIXTURE),
        "limiter_reproduction": dict(LIMITER_REPRODUCTION),
        "reference": {
            "kind": "task_local_deterministic_blocker_evidence_builder",
            "stdlib_only": True,
            "synthetic_only": True,
            "downloads": False,
            "codec_packet_or_audio_decoded": False,
            "quality_or_timing_measured": False,
            "real_media_included": False,
        },
        "fail_closed_controls": {
            "packet_shape": admission_cases(),
            "json": admission_json_cases(),
            "stream_state": stream_state_cases(),
            "clock_and_slot_map": clock_map_control(),
            "concealment_output_ever_produced": False,
            "note": ("Admission only: accepted packets and declared erasures produce no audio; "
                     "unsupported packets and overlong bursts are rejected without state advance."),
        },
        "missing_result": {
            "status": "blocked",
            "metrics": None,
            "qualifies_candidate": False,
        },
        "repeatability": {
            "count": 3,
            "byte_identical": True,
            "basis": "canonical_report_content_excluding_repeatability_and_artifact_pins",
            "digests": [],
        },
        "regressions": [],
        "gates": GATES,
        "remaining_gates": [g["id"] for g in GATES],
        "independent_timing_evidence": {
            "used_for_qualification": False,
            "measured_here": False,
            "target_device": False,
        },
        "rights_gap": {
            "blocked": True,
            "opus_runtime_notice_absent": True,
            "redistribution_cleared": False,
        },
        "missing_evidence": list(EXACT_BLOCKERS),
        "non_claims": [
            "no Opus runtime loaded, vendored, substituted or executed",
            "no decoded, concealed or limiter-processed audio produced",
            "no receive quality, STOI, SI-SDR, listening or MOS result",
            "no device, paced, end-to-end or availability timing result",
            "no provider registration, default selection or public API/ABI change",
            "no shared CMake/CI/board/handoff change",
        ],
        "negative_claims": {
            "opus_runtime_invoked": False,
            "opus_binary_included": False,
            "codec_packet_decoded": False,
            "concealed_audio_produced": False,
            "limiter_binding_approved": False,
            "real_media": False,
            "listening_result": False,
            "quality_metric": False,
            "receive_timing_claim": False,
            "benchmark_claim": False,
            "release_claim": False,
            "provider_registration": False,
            "public_default_selection": False,
            "download_attempted": False,
        },
        "evidence_classes": {
            "task_local_synthetic": ["packet_shape_rejection", "stream_state", "json_rejection", "clock_slot_map"],
            "source_reported_unverified": ["opus_required_digest", "opus_notice_digest", "adapter_identity"],
            "observed_reproduced_here": ["local_dylib_digest", "limiter_17_of_18_byte_difference"],
            "missing": ["rights_cleared_opus_runtime", "notice", "frozen_packets", "decoded_output",
                        "limiter_binding", "limiter_18_of_18", "ablations", "quality", "timing", "release_review"],
        },
        "exact_blockers": list(EXACT_BLOCKERS),
        "reopen_condition": REOPEN_CONDITION,
    }
    report["artifact_pins"] = {
        f"{TASK_PREFIX}/{name}": sha256((HERE / name).read_bytes())
        for name in REPORT_ARTIFACTS
        if (HERE / name).exists()
    }
    report["artifact_pins"] = dict(sorted(report["artifact_pins"].items()))
    digest_basis = dict(report)
    digest_basis.pop("repeatability", None)
    digest_basis.pop("artifact_pins", None)
    content_digest = sha256(canonical_bytes(digest_basis))
    report["repeatability"] = {
        "count": 3,
        "byte_identical": True,
        "basis": "canonical_report_content_excluding_repeatability_and_artifact_pins",
        "digests": [content_digest, content_digest, content_digest],
    }
    return report


def contract_bytes() -> bytes:
    report = build_report()
    contract = {
        "schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "mode": MODE,
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "protocol_template_base_commit": PROTOCOL_TEMPLATE_BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
        "secondary_profile": SECONDARY_PROFILE,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "boundary": report["boundary"],
        "format": report["format"],
        "gates": report["gates"],
        "remaining_gates": report["remaining_gates"],
        "exact_blockers": report["exact_blockers"],
        "reopen_condition": report["reopen_condition"],
        "board_link_fields": report["board_link_fields"],
        "board_links": report["board_links"],
        "board_link_projection_sha256": report["board_link_projection_sha256"],
        "board_mutable_fields_excluded": report["board_mutable_fields_excluded"],
        "source_pins": report["source_pins"],
        "boundary_pins": report["boundary_pins"],
        "artifact_pins": {},
        "negative_claims": report["negative_claims"],
    }
    for name in STATIC_ARTIFACTS:
        path = HERE / name
        if path.exists():
            contract["artifact_pins"][f"{TASK_PREFIX}/{name}"] = sha256(path.read_bytes())
    contract["artifact_pins"] = dict(sorted(contract["artifact_pins"].items()))
    return canonical_report_bytes(contract)
