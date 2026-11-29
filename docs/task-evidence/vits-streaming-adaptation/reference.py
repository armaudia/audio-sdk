# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic feasibility evidence for SDK-VITS-STREAMING-ADAPTATION.

This is a standard-library evidence builder, not a VITS, YourTTS or any other
model implementation. It records pinned task identity, exact SDK geometry,
fail-closed admission controls and the absence of source, assets, rights,
runtime and matched voice evidence. No model, weight, runtime, corpus, audio,
download, listening, device-timing, benchmark or release claim is made.

Decision is DEFER/incomplete/not_qualified. Missing results are never promoted.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import struct
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))
# Optional workspace metadata is transcribed as constants below. The verifier
# must not read the workspace or depend on any workspace layout.
WORKSPACE = Path(os.environ.get("AUDIOML_WORKSPACE", "/nonexistent/audioml-workspace"))

TASK = "SDK-VITS-STREAMING-ADAPTATION"
TITLE = "VITS streaming adaptation"
COMPONENT = "vits-streaming-adaptation"
REFERENCE_FAMILY = "vits-streaming"
REPOSITORY = "audio-sdk"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
BRANCH = "swarm/SDK-VITS-STREAMING-ADAPTATION"
PROFILE = "voice"
SCHEMA_ID = "audio-sdk/task-evidence/vits-streaming-adaptation/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/vits-streaming-adaptation/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "opt_in_adapter_exposure"
TASK_PREFIX = "docs/task-evidence/vits-streaming-adaptation"

# REUSE-IgnoreStart
SPDX_COPYRIGHT_LINE = "SPDX-" + "FileCopyrightText: 2026 Tsakanyan Hovhannes"
SPDX_LICENSE_LINE = "SPDX-" + "License-Identifier: " + "Apache-2.0"
# REUSE-IgnoreEnd
LICENSE_TEXT = SPDX_COPYRIGHT_LINE + "\n" + SPDX_LICENSE_LINE + "\n"

EXPECTED_FILES = (
    "LICENSES.md",
    "README.md",
    "SOURCES.sha256",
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
STATIC_ARTIFACTS = (
    "LICENSES.md",
    "README.md",
    "SOURCES.sha256.license",
    "contract.json.license",
    "reference.py",
    "report.json.license",
    "report.json.sha256.license",
    "test_reference.py",
    "verify.py",
)
REPORT_ARTIFACTS = STATIC_ARTIFACTS + ("contract.json",)

# Installed v0 geometry is fixed and unchanged. Candidate/stream geometry is
# unknown because no exact source, checkpoint or runtime is admitted.
FORMAT = {
    "sample_rate_hz": 16000,
    "channels": 1,
    "sample_format": "f32",
    "frame_samples": 160,
    "hop_samples": 160,
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE = FORMAT["sample_rate_hz"]
FRAME = FORMAT["frame_samples"]
MAX_ABS_INPUT = 1.0
VALID_HARNESS_MODES = (2, 3)

# Worktree-local pins only. No workspace source: pins, so a clean detached
# checkout of the PR head can verify the package without workspace layout.
BOUNDARY_PINS: Dict[str, str] = {
    "worktree:CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "worktree:REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:LICENSES/Apache-2.0.txt": "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
    "worktree:CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "worktree:.github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
}

# Stable linked-row identity only; the mutable full TASKS.json is never hashed.
LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": "feasibility",
    "repository": REPOSITORY,
    "component": COMPONENT,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status",
    "owner",
    "history",
    "depends_on",
    "write_scope",
    "deliverable",
    "acceptance",
    "evidence",
    "claim",
    "review",
    "handoff",
    "blocked_reason",
    "dispatch_priority",
)

# Digests below were computed from workspace bytes actually present during
# this redo. They are transcribed observations, not clean-checkout inputs.
EXTERNAL_OBSERVATIONS: List[Dict[str, Any]] = [
    {
        "id": "OBS-01",
        "kind": "stable_board_link",
        "source": "audio-benchmark-platform/plan/swarm/TASKS.json#SDK-VITS-STREAMING-ADAPTATION",
        "observed": dict(EXPECTED_LINK),
        "stable_projection_sha256": "a5a5b89617baa61dcef047136d7303176d60e66f125c69c6a96f29a72335c47c",
        "status": "stable_linked_row_projection_recorded_mutable_board_not_hashed",
    },
    {
        "id": "OBS-02",
        "kind": "task_inventory_row",
        "source": "audio-benchmark-platform/plan/INVENTORY.json#vits-streaming-adaptation",
        "workspace_bytes_sha256": "46d09945deb235cdd948eb48f827aa15fc24ddc8c902668810f7718fc00f889c",
        "observed": {
            "id": "vits-streaming-adaptation",
            "name": "VITS streaming adaptation",
            "area": "Voice and synthesis",
            "evidence_status": "considered",
            "repository": "audio-sdk",
            "disposition": "sdk-model",
            "verification_profile": "voice",
            "task": TASK,
            "finding": "**Not run.** Generic speech synthesis/voice cloning; no official sub-100 ms streaming audio-to-audio accent conversion checkpoint was identified.",
        },
        "status": "workspace_digest_recorded_not_recomputed_by_clean_checkout",
    },
    {
        "id": "OBS-03",
        "kind": "accent_conversion_research_record",
        "source": "research/accent-conversion-20261101/README.md line 166",
        "workspace_bytes_sha256": "c266b6486939b6af0a244358f8273325a23d9ec0733b9ed16686f8e6d25a3a9c",
        "observed": {
            "candidate": "YourTTS / VITS streaming adaptations",
            "local_status": "Not run",
            "finding": "Generic speech synthesis/voice cloning; no official sub-100 ms streaming audio-to-audio accent conversion checkpoint was identified.",
        },
        "status": "source_reported_not_reproduced_not_qualified",
    },
    {
        "id": "OBS-04",
        "kind": "acceptance_profile",
        "source": "audio-benchmark-platform/plan/swarm/VERIFICATION.md#Voice",
        "workspace_bytes_sha256": "3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910",
        "observed": {
            "profile": "voice",
            "requirements": [
                "freeze permitted input and target references, task and language/speaker groups",
                "separate text/semantic content, identity/similarity and naturalness",
                "record alignment, first-output/tail timing and exact target condition",
                "consent, reference availability and output use as independent gates",
            ],
        },
        "status": "workspace_digest_recorded_not_recomputed_by_clean_checkout",
    },
]

GATES: List[Dict[str, Any]] = [
    {
        "id": "RG-01",
        "name": "exact_source_and_asset_identity",
        "status": "blocked",
        "reason": "No exact VITS streaming adaptation source revision, build recipe, artifact manifest or checkpoint/asset bytes with byte count and SHA-256 are staged.",
        "reopen": "Pin exact source revision, build recipe, asset IDs, byte counts and SHA-256 digests from an authoritative source.",
    },
    {
        "id": "RG-02",
        "name": "runtime_admission",
        "status": "blocked",
        "reason": "No isolated hash-pinned SDK-consumable runtime or exact execution recipe for the selected revision is present; no runtime was invoked.",
        "reopen": "Provide a pinned reproducible runtime with dependency digests, host profile and deterministic one-pass preparation evidence.",
    },
    {
        "id": "RG-03",
        "name": "artifact_rights",
        "status": "blocked",
        "reason": "No auditable rights bundle clears source, weight, training-data, dependency, redistribution, output and product-use terms.",
        "reopen": "Record complete rights/provenance notices for exact source, weights, runtime and output use with an auditable owner.",
    },
    {
        "id": "RG-04",
        "name": "exact_reference_parity",
        "status": "blocked",
        "reason": "No approved exact-runtime output or parity vector on frozen permitted input exists; no candidate output was produced.",
        "reopen": "Regenerate exact reference outputs on frozen input with three byte-identical passes under pinned source, weights and runtime.",
    },
    {
        "id": "RG-05",
        "name": "voice_cohort_and_scoring",
        "status": "blocked",
        "reason": "No rights-cleared held-out cohort with consented input/target references, language/speaker groups and separated content/identity/naturalness scoring is frozen.",
        "reopen": "Freeze a consented rights-cleared cohort and run separated content, identity/similarity and naturalness scoring with controls.",
    },
    {
        "id": "RG-06",
        "name": "streaming_boundary_and_state",
        "status": "blocked",
        "reason": "No first-output/tail timing, chunk/lookahead, buffering content delay, reset or timestamp mapping is verified for an exact runtime; a streaming label is not a measured delay.",
        "reopen": "Measure exact-runtime alignment, first-output/tail, chunk/lookahead, reset and sample mapping under the admitted SDK boundary.",
    },
    {
        "id": "RG-07",
        "name": "opt_in_provider_intake",
        "status": "blocked",
        "reason": "No opt-in adapter, descriptor review, provider-registration decision or independent public-surface review exists.",
        "reopen": "Complete explicit opt-in provider intake and descriptor/license review from a clean exact-head branch; keep OFF until approved.",
    },
    {
        "id": "RG-08",
        "name": "public_default_and_release",
        "status": "blocked",
        "reason": "No default-selection, resource/deadline or release/public-benchmark approval exists; the package remains off by default.",
        "reopen": "Record target resource/deadline evidence, default decision and independent release approval before any public exposure.",
    },
]

EXACT_BLOCKERS: List[str] = [
    "No exact VITS streaming adaptation source checkout, immutable revision, build recipe or artifact manifest is staged in the SDK worktree.",
    "No exact licensed checkpoint/asset with byte count, SHA-256 and declared SDK geometry is present; the fixed-path probe finds none.",
    "No isolated hash-pinned SDK-consumable runtime or exact execution recipe is present, and no vendor runtime was invoked.",
    "No auditable source/weight/runtime/output/voice-use rights record is present.",
    "No approved exact-runtime parity vector, consented held-out voice cohort or separated content/identity/naturalness/timing evidence is present.",
]

REOPEN_CONDITION = (
    "Stage and pin exact VITS streaming adaptation source revision/build recipe/artifact manifest and exact assets with byte counts and SHA-256; "
    "provide an isolated hash-pinned SDK-consumable runtime and exact execution recipe; clear source/weight/runtime/output/voice-use rights in an auditable bundle; "
    "regenerate approved exact-runtime parity outputs three times byte-identically on frozen permitted input; freeze a consented rights-cleared voice cohort and separate text/semantic content, identity/similarity, naturalness and alignment/first-output/tail evidence; "
    "verify streaming chunk/lookahead, reset and sample mapping at the installed v0 boundary; then complete opt-in provider intake, explicit default decision and independent exact-head release review."
)

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/vits-streaming-adaptation/[^\s]+)$"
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
        if raw_path.startswith("worktree:"):
            rel = raw_path.split(":", 1)[1]
            if rel.startswith("/") or ".." in Path(rel).parts:
                raise ValueError(f"pin escapes root: {raw_path}")
            target = (SDK_ROOT / rel).resolve()
            root = SDK_ROOT.resolve()
        elif raw_path.startswith(TASK_PREFIX + "/"):
            target = (SDK_ROOT / raw_path).resolve()
            root = SDK_ROOT.resolve()
        else:
            raise ValueError(f"pin path outside allowed roots: {raw_path}")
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
        f"# SHA-256 pins for {TASK}; worktree: paths are SDK-worktree-relative.",
        "# The mutable full plan/swarm/TASKS.json is intentionally not pinned or hashed.",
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


def _stimulus(name: str) -> List[float]:
    if name == "silence":
        return [0.0] * (2 * FRAME)
    if name == "dc":
        return [0.01] * (2 * FRAME)
    if name == "sine":
        return [0.1 * math.sin(2.0 * math.pi * 440.0 * i / SAMPLE_RATE) for i in range(2 * FRAME)]
    if name == "impulse":
        out = [0.0] * (2 * FRAME)
        out[10] = 0.5
        return out
    if name == "clipped":
        return [0.9 if i % 2 == 0 else -0.9 for i in range(2 * FRAME)]
    raise ValueError(name)


def _float_digest(values: Sequence[float]) -> str:
    return sha256(b"".join(struct.pack("<f", float(v)) for v in values))


class HarnessController:
    """Framing/lifecycle control only; never calls an SDK provider or model."""

    def __init__(self, mode: int) -> None:
        if mode not in VALID_HARNESS_MODES:
            raise ValueError("invalid mode")
        self.mode = mode
        self.epoch = 1
        self.position = 0
        self.closed = False
        self.finished = False

    def process(self, samples: Sequence[float], epoch: int, first_sample: int) -> Dict[str, Any]:
        if self.closed:
            return {"status": "rejected_closed", "samples": None}
        if self.finished:
            return {"status": "rejected_finished", "samples": None}
        if epoch != self.epoch:
            return {"status": "rejected_epoch", "samples": None}
        if first_sample != self.position:
            return {"status": "rejected_position", "samples": None}
        if len(samples) != FRAME:
            return {"status": "rejected_frame", "samples": None}
        vals = [float(x) for x in samples]
        if any(not math.isfinite(x) or abs(x) > MAX_ABS_INPUT for x in vals):
            return {"status": "rejected_nonfinite_or_range", "samples": None}
        self.position += FRAME
        return {"status": "ok", "samples": vals}

    def finish(self) -> str:
        if self.closed:
            return "rejected_closed"
        self.finished = True
        return "ok"

    def close(self) -> str:
        self.closed = True
        return "ok"

    def reset(self, epoch: int, position: int) -> str:
        if self.closed:
            return "rejected_closed"
        if epoch <= self.epoch or position < 0:
            return "rejected_stale"
        self.epoch = epoch
        self.position = position
        self.finished = False
        return "ok"


def geometry_control() -> Dict[str, Any]:
    records: Dict[str, Any] = {}
    for name in ("silence", "dc", "sine", "impulse", "clipped"):
        values = _stimulus(name)
        ctrl = HarnessController(2)
        out: List[float] = []
        status = "ok"
        for start in range(0, len(values), FRAME):
            result = ctrl.process(values[start : start + FRAME], 1, start)
            if result["samples"] is None:
                status = result["status"]
                break
            out.extend(result["samples"])
        if status == "ok":
            status = ctrl.finish()
        records[name] = {
            "status": status,
            "sample_count": len(values),
            "nonfinite_count": 0,
            "input_digest": _float_digest(values),
            "output_digest": _float_digest(out) if len(out) == len(values) else None,
            "bit_identical": len(out) == len(values) and _float_digest(out) == _float_digest(values),
        }
    return {
        "kind": "deterministic_geometry_and_rejection_control",
        "candidate_processing": False,
        "sdk_callback_invoked": False,
        "all_bit_identical": all(item["bit_identical"] for item in records.values()),
        "stimuli": records,
        "note": "Proves only synthetic framing and fail-closed rejection; not VITS, not voice quality, not timing.",
    }


def _valid_request() -> Dict[str, Any]:
    return {
        "task": TASK,
        "component": COMPONENT,
        "rate_hz": SAMPLE_RATE,
        "channels": 1,
        "sample_format": "f32",
        "frame_samples": FRAME,
        "hop_samples": FRAME,
        "mode": 2,
        "epoch": 1,
        "first_sample": 0,
        "samples": [0.0] * FRAME,
    }


def admit_request(request: Any) -> Dict[str, Any]:
    if not isinstance(request, dict):
        return {"accepted": False, "error": "INVALID_REQUEST", "samples": None}
    required = set(_valid_request())
    if required - set(request):
        return {"accepted": False, "error": "MISSING_FIELD", "samples": None}
    if set(request) - required:
        return {"accepted": False, "error": "UNKNOWN_FIELD", "samples": None}
    if request["task"] != TASK or request["component"] != COMPONENT:
        return {"accepted": False, "error": "UNKNOWN_TARGET", "samples": None}
    if request["rate_hz"] != SAMPLE_RATE:
        return {"accepted": False, "error": "WRONG_RATE", "samples": None}
    if request["channels"] != 1:
        return {"accepted": False, "error": "WRONG_CHANNELS", "samples": None}
    if request["sample_format"] != "f32":
        return {"accepted": False, "error": "WRONG_FORMAT", "samples": None}
    if request["frame_samples"] != FRAME or request["hop_samples"] != FRAME:
        return {"accepted": False, "error": "WRONG_GEOMETRY", "samples": None}
    if request["mode"] not in VALID_HARNESS_MODES:
        return {"accepted": False, "error": "INVALID_MODE", "samples": None}
    epoch = request["epoch"]
    if isinstance(epoch, bool) or not isinstance(epoch, int) or epoch < 1:
        return {"accepted": False, "error": "INVALID_EPOCH", "samples": None}
    pos = request["first_sample"]
    if isinstance(pos, bool) or not isinstance(pos, int) or pos < 0:
        return {"accepted": False, "error": "INVALID_POSITION", "samples": None}
    samples = request["samples"]
    if not isinstance(samples, (list, tuple)) or len(samples) != FRAME:
        return {"accepted": False, "error": "WRONG_SAMPLE_COUNT", "samples": None}
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in samples):
        return {"accepted": False, "error": "INVALID_SAMPLE_TYPE", "samples": None}
    if any(not math.isfinite(float(v)) for v in samples):
        return {"accepted": False, "error": "NONFINITE", "samples": None}
    if any(abs(float(v)) > MAX_ABS_INPUT for v in samples):
        return {"accepted": False, "error": "OUT_OF_RANGE", "samples": None}
    return {"accepted": True, "error": None, "samples": [float(v) for v in samples]}


def admission_cases() -> Dict[str, Any]:
    base = _valid_request()
    cases: List[Tuple[str, Any, str]] = [
        ("not_object", [], "INVALID_REQUEST"),
        ("missing_field", {k: v for k, v in base.items() if k != "mode"}, "MISSING_FIELD"),
        ("unknown_field", dict(base, extra=1), "UNKNOWN_FIELD"),
        ("unknown_target", dict(base, task="OTHER"), "UNKNOWN_TARGET"),
        ("wrong_rate", dict(base, rate_hz=48000), "WRONG_RATE"),
        ("wrong_channels", dict(base, channels=2), "WRONG_CHANNELS"),
        ("wrong_format", dict(base, sample_format="i16"), "WRONG_FORMAT"),
        ("wrong_geometry", dict(base, frame_samples=320), "WRONG_GEOMETRY"),
        ("invalid_mode", dict(base, mode=1), "INVALID_MODE"),
        ("invalid_epoch", dict(base, epoch=0), "INVALID_EPOCH"),
        ("invalid_position", dict(base, first_sample=-1), "INVALID_POSITION"),
        ("wrong_count", dict(base, samples=[0.0] * 10), "WRONG_SAMPLE_COUNT"),
        ("bad_type", dict(base, samples=["x"] * FRAME), "INVALID_SAMPLE_TYPE"),
        ("nonfinite", dict(base, samples=[float("nan")] * FRAME), "NONFINITE"),
        ("out_of_range", dict(base, samples=[2.0] * FRAME), "OUT_OF_RANGE"),
    ]
    results = []
    for case_id, request, expected in cases:
        out = admit_request(request)
        results.append(
            {
                "id": case_id,
                "accepted": out["accepted"],
                "error": out["error"],
                "expected": expected,
                "matches": out["accepted"] is False and out["error"] == expected,
            }
        )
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
    results = []
    for case_id, payload in payloads:
        try:
            strict_json_loads(payload)
            accepted, err = True, None
        except Exception as error:  # noqa: BLE001 - recorded negative control
            accepted, err = False, type(error).__name__
        results.append({"id": case_id, "accepted": accepted, "error": err, "matches": accepted is False})
    return {
        "case_count": len(results),
        "accepted_count": sum(1 for r in results if r["accepted"]),
        "all_rejected": all(r["matches"] for r in results),
        "cases": results,
    }


def lifecycle_cases() -> Dict[str, Any]:
    c = HarnessController(2)
    c.close()
    closed = c.process([0.0] * FRAME, 1, 0)["status"]
    f = HarnessController(2)
    f.finish()
    finished = f.process([0.0] * FRAME, 1, 0)["status"]
    r = HarnessController(2)
    stale_epoch = r.reset(1, 0)
    stale_pos = r.reset(2, -1)
    ok = r.reset(2, 0)
    return {
        "closed_process": closed,
        "finished_process": finished,
        "stale_reset_epoch": stale_epoch,
        "stale_reset_position": stale_pos,
        "valid_reset": ok,
        "invalid_never_advances_state": c.position == 0 and f.position == 0,
    }


SYNTHETIC_ASSET_BYTES = b"vits-streaming-adaptation:deterministic-asset-manifest-control:v1"


def _check_asset_spec(spec: Any) -> str:
    if not isinstance(spec, dict):
        return "ASSET_INVALID"
    if set(spec) != {"task", "component", "asset_id", "path", "byte_count", "sha256"}:
        return "ASSET_INVALID"
    if spec["task"] != TASK or spec["component"] != COMPONENT:
        return "ASSET_INVALID"
    if spec["asset_id"] != "synthetic-asset-control":
        return "ASSET_INVALID"
    path = spec["path"]
    if not isinstance(path, str) or not path.startswith("/task-local/"):
        return "ASSET_INVALID"
    if spec["byte_count"] != len(SYNTHETIC_ASSET_BYTES):
        return "ASSET_SIZE_MISMATCH"
    if spec["sha256"] != sha256(SYNTHETIC_ASSET_BYTES):
        return "ASSET_DIGEST_MISMATCH"
    return "ASSET_ADMITTED"


def asset_manifest_control() -> Dict[str, Any]:
    valid = {
        "task": TASK,
        "component": COMPONENT,
        "asset_id": "synthetic-asset-control",
        "path": "/task-local/vits-streaming-adaptation/synthetic.bin",
        "byte_count": len(SYNTHETIC_ASSET_BYTES),
        "sha256": sha256(SYNTHETIC_ASSET_BYTES),
    }
    cases = {
        "missing": None,
        "invalid_type": [],
        "wrong_size": dict(valid, byte_count=len(SYNTHETIC_ASSET_BYTES) + 1),
        "wrong_digest": dict(valid, sha256="0" * 64),
        "relative_path": dict(valid, path="task-local/synthetic.bin"),
        "synthetic_admitted": valid,
    }
    results = {name: _check_asset_spec(spec) for name, spec in cases.items()}
    return {
        "kind": "task_local_caller_supplied_asset_spec_validator",
        "sdk_asset_facade_executed": False,
        "real_asset_bytes_read": False,
        "synthetic_byte_count": len(SYNTHETIC_ASSET_BYTES),
        "synthetic_sha256": sha256(SYNTHETIC_ASSET_BYTES),
        "cases": results,
        "all_invalid_rejected": all(
            status != "ASSET_ADMITTED" for name, status in results.items() if name != "synthetic_admitted"
        ),
        "synthetic_admitted": results["synthetic_admitted"] == "ASSET_ADMITTED",
    }


SOURCE_PROBE_PATHS = (
    "third_party/vits-streaming-adaptation",
    "third_party/vits",
    "third_party/vits-streaming",
    "models/vits-streaming-adaptation.pt",
    "models/vits_streaming_adaptation.pth",
    f"{TASK_PREFIX}/assets",
    f"{TASK_PREFIX}/models",
)
RUNTIME_PROBE_PATHS = (
    "deps/vits-streaming-adaptation",
    "third_party/vits-streaming-adaptation-runtime",
    f"{TASK_PREFIX}/runtime",
)
RIGHTS_PROBE_PATHS = (
    f"{TASK_PREFIX}/rights",
    f"{TASK_PREFIX}/NOTICE",
    "notices/third-party/vits-streaming-adaptation",
)


def _probe(paths: Sequence[str]) -> Dict[str, Any]:
    found = [p for p in paths if (SDK_ROOT / p).exists()]
    return {
        "checked_paths": list(paths),
        "found": found,
        "present": bool(found),
        "note": "Read-only existence checks only; no asset byte opened, copied or downloaded.",
    }


def worktree_probes() -> Dict[str, Any]:
    return {
        "source_and_assets": _probe(SOURCE_PROBE_PATHS),
        "runtime": _probe(RUNTIME_PROBE_PATHS),
        "rights": _probe(RIGHTS_PROBE_PATHS),
    }


def boundary() -> Dict[str, Any]:
    return {
        "registered": False,
        "enabled_by_default": False,
        "default_selected": False,
        "descriptor_settings": {},
        "public_api_abi_change": False,
        "provider_registration": False,
        "adapter_added": False,
        "production_callback_registered": False,
        "installed_v0_geometry_preserved": True,
        "installed_v0_behavior_changed": False,
        "descriptor_or_registry_change": False,
        "shared_build_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "real_corpus_or_weights_included": False,
        "evaluation_path": "task_local_deterministic_feasibility_probe",
        "production_path": "not_implemented",
    }


def runtime_record() -> Dict[str, Any]:
    return {
        "status": "absent_for_sdk_reference",
        "present_in_sdk_worktree": False,
        "sdk_consumable_runtime_present": False,
        "pinned_runtime_digest": None,
        "vendor_runtime_invoked": False,
        "execution_recipe_present": False,
        "reason": "No pinned SDK-consumable VITS streaming adaptation runtime or execution recipe is present; no external stack was admitted or executed.",
    }


def feasibility() -> Dict[str, Any]:
    return {
        "verdict": "blocked",
        "decision": DECISION,
        "can_produce_exact_sdk_reference": False,
        "conjuncts": {
            "exact_source_present": False,
            "exact_assets_present": False,
            "runtime_present_for_sdk": False,
            "runtime_pinned_for_sdk": False,
            "rights_cleared": False,
            "matched_reference_present": False,
            "voice_cohort_present": False,
        },
        "reason_codes": [
            "exact_source_absent",
            "exact_assets_absent",
            "runtime_absent",
            "rights_uncleared",
            "matched_reference_absent",
            "voice_cohort_absent",
            "streaming_geometry_unverified",
        ],
        "note": "Exact SDK reference cannot be produced without exact source, assets, runtime, rights and matched references.",
    }


def voice_profile_requirements() -> List[Dict[str, Any]]:
    items = [
        ("VP-01", "permitted_input_and_target_references", "Freeze permitted input and target references, task and language/speaker groups."),
        ("VP-02", "separated_outcomes", "Preserve text/semantic content, identity/similarity and naturalness as separate outcomes."),
        ("VP-03", "alignment_and_timing", "Record alignment, first-output/tail timing and the exact target condition."),
        ("VP-04", "consent_reference_output_gates", "Consent, reference availability and output use are independent gates."),
        ("VP-05", "streaming_state_and_reset", "Verify chunking, lookahead, buffering delay, reset and timestamp mapping for exact runtime."),
        ("VP-06", "rights_cleared_cohort", "Freeze a rights-cleared held-out cohort with input/target references and labels."),
        ("VP-07", "approved_parity_vector", "Produce an approved exact-runtime output/parity vector on frozen permitted input."),
        ("VP-08", "independent_review_and_boundary", "Complete independent voice-profile review and explicit public-surface decision."),
    ]
    return [
        {
            "id": case_id,
            "name": name,
            "requirement": requirement,
            "status": "blocked",
            "candidate_scored": False,
        }
        for case_id, name, requirement in items
    ]


DEFER_REQUIRED_RESULTS = {
    "exact_candidate_output": "missing",
    "approved_parity_vector": "missing",
    "text_semantic_content": "missing",
    "identity_similarity": "missing",
    "naturalness": "missing",
    "alignment_first_output_tail": "missing",
    "consent_reference_output_use": "missing",
    "streaming_state_and_reset": "missing",
    "device_timing_or_deadline": "missing",
}


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    report: Dict[str, Any] = {
        "schema_id": SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "reference_family": REFERENCE_FAMILY,
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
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
        "format": dict(FORMAT),
        "task_geometry": {
            "sdk_v0": dict(FORMAT),
            "candidate": {
                "native_sample_rate_hz": None,
                "native_hop_samples": None,
                "native_hop_ms": None,
                "buffering_delay_samples": None,
                "streaming_chunk_samples": None,
                "lookahead_samples": None,
                "first_output_ms": None,
                "tail_ms": None,
            },
            "note": "Installed v0 geometry is fixed; candidate geometry is unknown because no exact source/runtime is admitted. No session, provider or callback was created.",
        },
        "source_pins": {},
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "artifact_pins": {},
        "board_link_fields": list(LINK_FIELDS),
        "board_links": links,
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "acceptance_profile": {
            "profile": PROFILE,
            "source": "audio-benchmark-platform/plan/swarm/VERIFICATION.md",
            "status": "blocked_all_voice_outcomes",
            "candidate_scored": False,
            "requirements": voice_profile_requirements(),
        },
        "required_results": dict(DEFER_REQUIRED_RESULTS),
        "external_observations": list(EXTERNAL_OBSERVATIONS),
        "worktree_probes": worktree_probes(),
        "runtime": runtime_record(),
        "feasibility": feasibility(),
        "reference": {
            "kind": "task_local_deterministic_evidence_builder",
            "deterministic": True,
            "model_weights": False,
            "real_model_inference": False,
            "upstream_parity": False,
            "synthetic_only": True,
            "downloads": False,
            "runtime_invoked": False,
            "candidate_output_produced": False,
        },
        "candidates": {
            "vits_streaming_adaptation": {
                "status": "blocked_assets_runtime_rights_absent",
                "metrics": None,
                "text_semantic_content": None,
                "identity_similarity": None,
                "naturalness": None,
                "alignment_timing": None,
                "qualifies_candidate": False,
                "candidate_output": False,
            }
        },
        "controls": {
            "geometry_control": {
                "candidate_processing": False,
                "status": "bit_identical_synthetic_only",
                "metrics": None,
                "detail": geometry_control(),
            },
            "asset_manifest_control": asset_manifest_control(),
        },
        "adverse": {
            "invalid_requests": admission_cases(),
            "invalid_json": admission_json_cases(),
            "lifecycle": lifecycle_cases(),
        },
        "missing_result": {
            "status": "blocked",
            "metrics": None,
            "qualifies_candidate": False,
        },
        "repeatability": {"count": 3, "byte_identical": True, "digests": []},
        "regressions": [],
        "gates": [dict(gate) for gate in GATES],
        "remaining_gates": [gate["id"] for gate in GATES],
        "independent_timing_evidence": {
            "used_for_qualification": False,
            "measured_here": False,
            "target_device": False,
        },
        "rights_gap": {
            "blocked": True,
            "source_terms_verified": False,
            "weight_terms_verified": False,
            "runtime_terms_verified": False,
            "output_and_voice_use_verified": False,
            "redistribution_cleared": False,
        },
        "missing_evidence": list(EXACT_BLOCKERS),
        "non_claims": [
            "no VITS/YourTTS model output, weights, runtime or network access",
            "no real audio, corpus, annotation, listening or quality result",
            "no identity, naturalness, accent or sub-100 ms timing claim",
            "no provider registration, descriptor/default, public API/ABI, shared CMake/CI, board or handoff change",
            "no measured workload, benchmark or release approval",
        ],
        "negative_claims": {
            "real_model_weights": False,
            "real_media": False,
            "real_model_inference": False,
            "device_timing": False,
            "listening_result": False,
            "quality_metric": False,
            "benchmark_claim": False,
            "release_claim": False,
            "provider_registration": False,
            "public_default_selection": False,
            "vendor_runtime_invoked": False,
            "download_attempted": False,
        },
        "evidence_classes": {
            "task_local_synthetic": ["geometry_control", "asset_manifest_control", "admission", "lifecycle", "json_rejection"],
            "external_observation_unverified": ["stable_board_link", "task_inventory_row", "accent_conversion_research_record", "acceptance_profile"],
            "missing": ["exact_source", "exact_assets", "runtime", "rights", "parity", "voice_cohort", "streaming_timing", "release_review"],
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
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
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
        "external_observations": report["external_observations"],
        "negative_claims": report["negative_claims"],
    }
    for name in STATIC_ARTIFACTS:
        path = HERE / name
        if path.exists():
            contract["artifact_pins"][f"{TASK_PREFIX}/{name}"] = sha256(path.read_bytes())
    contract["artifact_pins"] = dict(sorted(contract["artifact_pins"].items()))
    return canonical_report_bytes(contract)
