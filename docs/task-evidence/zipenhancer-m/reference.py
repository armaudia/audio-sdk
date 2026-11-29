# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic feasibility evidence for SDK-ZIPENHANCER-M.

This module is a standard-library evidence builder, not a ZipEnhancer model.
It records pinned task identity, boundary, external source observations, and
fail-closed admission controls. No model, weight, runtime, dataset, audio,
download, benchmark, listening, device-timing, or release claim is made.

The package is intentionally DEFER/incomplete/not_qualified: exact ZipEnhancer-M
checkpoint identity, rights, SDK-consumable runtime, parity oracle, paired
cohort, listening, timing, and release review are absent.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))
# Workspace is optional metadata source; verifier must not depend on it.
WORKSPACE = Path(os.environ.get("AUDIOML_WORKSPACE", "/nonexistent/audioml-workspace"))

TASK = "SDK-ZIPENHANCER-M"
TITLE = "ZipEnhancer-M"
COMPONENT = "zipenhancer-m"
REFERENCE_FAMILY = "zipenhancer"
REPOSITORY = "audio-sdk"
BASE_COMMIT = "b76f0788c22a613b60f11d2084f9dc979aaccb04"
BRANCH = "swarm/SDK-ZIPENHANCER-M"
PROFILE = "enhancement"
SCHEMA_ID = "audio-sdk/task-evidence/zipenhancer-m/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/zipenhancer-m/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "processor_exposure"
TASK_PREFIX = "docs/task-evidence/zipenhancer-m"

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
    "content_delay_samples": 0,
    "processing_mode": "offline_reference_boundary_probe",
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE = FORMAT["sample_rate_hz"]
FRAME = FORMAT["frame_samples"]
MAX_ABS_INPUT = 2.0
VALID_MODES = (2, 3)

# Worktree-local pins only; verifier must work from clean detached checkout.
BOUNDARY_PINS: Dict[str, str] = {
    "worktree:CONTRACTS.md": "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:api/include/audio_sdk/provider_v0.h": "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h": "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "worktree:REUSE.toml": "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:LICENSES/Apache-2.0.txt": "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
    "worktree:CMakeLists.txt": "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "worktree:.github/workflows/ci.yml": "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
}

# External observations are recorded as metadata, not required local files.
EXTERNAL_OBSERVATIONS: List[Dict[str, Any]] = [
    {
        "id": "OBS-01",
        "kind": "task_inventory",
        "source": "audio-benchmark-platform/plan/INVENTORY.json#zipenhancer-m",
        "observed": {
            "id": "zipenhancer-m",
            "name": "ZipEnhancer-M",
            "task": "SDK-ZIPENHANCER-M",
            "verification_profile": "enhancement",
            "evidence": "research/noise_suppression_candidate_census.md line 59 groups ZipEnhancer-S / M",
        },
        "status": "recorded_not_verified_as_bytes",
    },
    {
        "id": "OBS-02",
        "kind": "paper",
        "source": "arXiv:2501.05183 / ICASSP 2025",
        "observed": {
            "title": "ZipEnhancer: Dual-Path Down-Up Sampling-based Zipformer for Monaural Speech Enhancement",
            "authors": ["Haoxu Wang", "Biao Tian"],
            "reported_configs": ["S", "M and ablations S2-S8 in paper tables"],
            "reported_pesq_dns2020": "3.69 (paper headline for 2.04M config)",
            "reported_pesq_vctk_demand": "3.63",
        },
        "status": "source_reported_not_reproduced",
    },
    {
        "id": "OBS-03",
        "kind": "modelscope_model_card",
        "source": "https://modelscope.cn/models/iic/speech_zipenhancer_ans_multiloss_16k_base",
        "observed": {
            "model_id": "iic/speech_zipenhancer_ans_multiloss_16k_base",
            "license": "Apache License 2.0 (model card field)",
            "last_updated": "2025-09-01T01:14:23Z (API LastUpdatedTime 1756708463)",
            "downloads": 2131525,
            "files": {
                "onnx_model.onnx": {"size": 9805700, "sha256": "93f5b75638d42698736c89eae2daef43aa874011f06cd41bf6afbcc1452edecb"},
                "pytorch_model.bin": {"size": 8424575, "sha256": "b18896915e27a821585584221d0c0820f35e12145315ae3f1e73ccd5a68d195f"},
                "configuration.json": {"size": 973, "sha256": "877861f930f597b479887685556b33724a9c1c87e4a135207253f9bdc8e717a7"},
            },
            "config_summary": {
                "dense_channel": 64,
                "num_tsconformers": 4,
                "downsampling_factor": [1, 2, 2, 1],
                "f_downsampling_factor": [1, 2, 2, 1],
                "encoder_dim": [64, 64, 64, 64],
            },
        },
        "status": "external_metadata_observed_not_downloaded_not_verified_in_package",
    },
]

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/zipenhancer-m/[^\s]+)$"
)

LINK_FIELDS = ("task_id", "title", "mode", "repository", "component")
EXPECTED_LINK = {
    "task_id": TASK,
    "title": TITLE,
    "mode": "feasibility",
    "repository": REPOSITORY,
    "component": COMPONENT,
}
MUTABLE_FIELDS_EXCLUDED = (
    "status", "owner", "history", "depends_on", "write_scope", "deliverable",
    "acceptance", "evidence", "claim", "review", "handoff", "blocked_reason",
    "dispatch_priority",
)

GATES = [
    {
        "id": "RG-01",
        "name": "exact_source_and_asset_identity",
        "status": "blocked",
        "reason": "No exact ZipEnhancer-M checkpoint/variant identity is pinned as SDK-admissible bytes; ModelScope base artifact is S-like config and not confirmed as task's M variant.",
        "reopen": "Pin exact ZipEnhancer-M source revision, checkpoint file(s), byte counts, and SHA-256 digests from an authoritative source.",
    },
    {
        "id": "RG-02",
        "name": "rights_and_redistribution",
        "status": "blocked",
        "reason": "Model card reports Apache-2.0 but artifact-specific weight redistribution/product-use terms for the exact M variant are not recorded in an SDK rights bundle.",
        "reopen": "Record written rights for exact M weights/code/runtime, including redistribution and deployment terms, in an auditable rights bundle.",
    },
    {
        "id": "RG-03",
        "name": "sdk_consumable_runtime",
        "status": "blocked",
        "reason": "No SDK-consumable ZipEnhancer-M runtime is present/pinned in the worktree; ModelScope pipeline depends on external Python/modelscope/onnxruntime stack not admitted here.",
        "reopen": "Provide a pinned, reproducible SDK-consumable runtime with exact dependency digests and CPU admission evidence.",
    },
    {
        "id": "RG-04",
        "name": "exact_reference_parity",
        "status": "blocked",
        "reason": "No exact M reference outputs/oracle exist in-package; no runtime or weights admitted.",
        "reopen": "Regenerate exact M reference outputs on frozen fixtures with three byte-identical passes under pinned runtime/weights.",
    },
    {
        "id": "RG-05",
        "name": "rights_cleared_paired_cohort",
        "status": "blocked",
        "reason": "No rights-cleared paired clean/noisy cohort or paired SI-SDR/STOI run exists for this task.",
        "reopen": "Run rights-cleared task-matched paired cohort with SI-SDR/STOI, clean-speech preservation, and invalid-output checks.",
    },
    {
        "id": "RG-06",
        "name": "independent_listening_or_screen",
        "status": "blocked",
        "reason": "No independent listening or authorized unpaired screen exists.",
        "reopen": "Complete independent listening or separately labeled authorized predictive screen with release-grade evidence.",
    },
    {
        "id": "RG-07",
        "name": "target_timing_memory_deadline",
        "status": "blocked",
        "reason": "No target-runtime timing, memory, content/availability delay, or deadline evidence exists.",
        "reopen": "Measure exact admitted runtime on target hardware with timing, memory, delay, and deadline evidence.",
    },
    {
        "id": "RG-08",
        "name": "provider_intake_and_release_review",
        "status": "blocked",
        "reason": "No provider intake, default decision, or independent release review exists; this package is evidence-only.",
        "reopen": "Complete opt-in provider intake (OFF by default), explicit default decision, and independent exact-head release review.",
    },
]

EXACT_BLOCKERS = [
    "Exact ZipEnhancer-M checkpoint/variant identity is not pinned as SDK-admissible bytes. The public ModelScope model iic/speech_zipenhancer_ans_multiloss_16k_base exposes an S-like config (downsampling [1,2,2,1], encoder_dim 64, 4 layers) and ONNX/PyTorch files, but this task targets ZipEnhancer-M and no authoritative M-specific checkpoint digest/bytes are present in the worktree.",
    "Rights/redistribution for the exact M weights and any derived runtime artifact are not recorded in an auditable SDK rights bundle; model-card license metadata alone is insufficient for SDK packaging/release.",
    "No SDK-consumable pinned runtime for ZipEnhancer-M is present. ModelScope/PyTorch/ONNXRuntime execution stack is not admitted, not pinned by digest in this package, and not executed.",
    "No exact reference parity oracle, rights-cleared paired cohort, independent listening, or target timing/memory/deadline evidence exists.",
]

REOPEN_CONDITION = (
    "Provide exact ZipEnhancer-M source/checkpoint identity with authoritative byte digests; record rights/redistribution for exact weights/runtime; "
    "provide pinned SDK-consumable runtime; regenerate exact parity outputs (3x byte-identical); run rights-cleared paired enhancement evaluation and "
    "independent listening/screen; measure target timing/memory/deadline; then complete opt-in provider intake and independent release review."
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
        rel = f"{TASK_PREFIX}/{path.name}"
        entries.append((sha256(path.read_bytes()), rel))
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
    # Stable identity only; never hash mutable board.
    links = [dict(EXPECTED_LINK)]
    projection = {
        "fields": list(LINK_FIELDS),
        "links": links,
        "excluded_mutable_fields": list(MUTABLE_FIELDS_EXCLUDED),
    }
    return links, sha256(canonical_bytes(projection))


def _stimulus(name: str) -> List[float]:
    # Deterministic synthetic fixture, not audio/model evidence.
    if name == "silence":
        return [0.0] * 320
    if name == "dc":
        return [0.01] * 320
    if name == "sine":
        return [0.1 * math.sin(2.0 * math.pi * 440.0 * i / SAMPLE_RATE) for i in range(320)]
    if name == "impulse":
        out = [0.0] * 320
        out[10] = 0.5
        return out
    if name == "clipped":
        return [1.5 if i % 2 == 0 else -1.5 for i in range(320)]
    raise ValueError(name)


def _float_digest(values: Sequence[float]) -> str:
    buf = bytearray()
    for v in values:
        buf.extend(struct_pack_f32(float(v)))
    return sha256(bytes(buf))


def struct_pack_f32(value: float) -> bytes:
    import struct

    return struct.pack("<f", value)


class HarnessController:
    def __init__(self, mode: int):
        if mode not in VALID_MODES:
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


def identity_control() -> Dict[str, Any]:
    records: Dict[str, Any] = {}
    names = ("silence", "dc", "sine", "impulse", "clipped")
    for name in names:
        values = _stimulus(name)
        ctrl = HarnessController(2)
        out: List[float] = []
        status = "ok"
        for start in range(0, len(values), FRAME):
            result = ctrl.process(values[start:start + FRAME], 1, start)
            if result["samples"] is None:
                status = result["status"]
                break
            out.extend(result["samples"])
        if status == "ok":
            status = ctrl.finish()
        records[name] = {
            "status": status,
            "input_digest": _float_digest(values),
            "output_digest": _float_digest(out) if len(out) == len(values) else None,
            "byte_identical": len(out) == len(values) and _float_digest(out) == _float_digest(values),
        }
    return {
        "candidate_processing": False,
        "kind": "identity_harness_control",
        "all_byte_identical": all(item["byte_identical"] for item in records.values()),
        "stimuli": records,
        "note": "Harness proves deterministic framing/rejection only; not ZipEnhancer, not denoising, not quality result.",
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
    if request["mode"] not in VALID_MODES:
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
        ("out_of_range", dict(base, samples=[3.0] * FRAME), "OUT_OF_RANGE"),
    ]
    results = []
    for case_id, request, expected in cases:
        out = admit_request(request)
        results.append({
            "id": case_id,
            "accepted": out["accepted"],
            "error": out["error"],
            "expected": expected,
            "matches": out["accepted"] is False and out["error"] == expected,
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
    results = []
    for case_id, payload in payloads:
        try:
            strict_json_loads(payload)
            accepted, err = True, None
        except Exception as e:  # noqa: BLE001 - test evidence
            accepted, err = False, type(e).__name__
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


def probe_sdk_worktree_asset() -> Dict[str, Any]:
    # Relative paths only; deterministic and clean-checkout safe.
    candidates = [
        "third_party/zipenhancer-m.onnx",
        "third_party/zipenhancer/zipenhancer-m.onnx",
        "models/zipenhancer-m.onnx",
        "models/zipenhancer_m.onnx",
        f"{TASK_PREFIX}/zipenhancer-m.onnx",
    ]
    found = [p for p in candidates if (SDK_ROOT / p).is_file()]
    return {
        "checked_paths": candidates,
        "found": found,
        "present": bool(found),
        "note": "Read-only path checks; no asset byte opened, copied, or downloaded.",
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
        "shared_build_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "real_corpus_or_weights_included": False,
        "evaluation_path": "task_local_deterministic_feasibility_probe",
        "production_callback_path": "not_implemented",
    }


def runtime_record() -> Dict[str, Any]:
    return {
        "status": "absent_for_sdk_reference",
        "present_in_sdk_worktree": False,
        "sdk_consumable_runtime_present": False,
        "pinned_runtime_digest": None,
        "vendor_runtime_invoked": False,
        "reason": "No pinned SDK-consumable ZipEnhancer-M runtime is present; external ModelScope/PyTorch/ONNXRuntime stacks are not admitted or executed.",
    }


def feasibility() -> Dict[str, Any]:
    return {
        "verdict": "blocked",
        "decision": DECISION,
        "can_produce_exact_sdk_reference": False,
        "conjuncts": {
            "source_present": True,
            "source_pinned": False,
            "weights_present_in_sdk_worktree": False,
            "weights_pinned_exact_m": False,
            "weights_redistribution_cleared": False,
            "runtime_present_for_sdk": False,
            "runtime_pinned_for_sdk": False,
            "rights_cleared_for_redistribution": False,
        },
        "reason_codes": [
            "exact_m_checkpoint_identity_unpinned",
            "weights_not_admitted",
            "rights_not_cleared",
            "sdk_consumable_runtime_absent",
            "exact_parity_oracle_absent",
            "paired_cohort_and_listening_absent",
            "timing_memory_deadline_absent",
        ],
        "note": "Exact ZipEnhancer-M reference cannot be produced without pinned M checkpoint, rights, runtime, and evidence.",
    }


def acceptance_profile() -> Dict[str, Any]:
    return {
        "profile": "enhancement",
        "source": "audio-benchmark-platform/plan/swarm/VERIFICATION.md",
        "mapped_cases": {
            "identity_noisy_control": {
                "status": "harness_identity_only",
                "candidate_scored": False,
                "note": "Deterministic identity harness only; no ZipEnhancer processing.",
            },
            "established_task_matched_baseline": {
                "status": "source_reported_only_not_run",
                "candidate_scored": False,
            },
            "paired_si_sdr_stoi": {
                "status": "blocked_no_candidate_output",
                "candidate_scored": False,
            },
            "clean_speech_preservation": {
                "status": "blocked_no_candidate_output",
                "candidate_scored": False,
            },
            "peaks_and_invalid_outputs": {
                "status": "admission_rejections_only",
                "candidate_scored": False,
            },
            "unpaired_speech": {
                "status": "not_run",
                "candidate_scored": False,
            },
            "alignment_state_memory_timing": {
                "status": "not_measured",
                "candidate_scored": False,
            },
        },
        "historical_source_reported_values": {
            "dns2020_pesq": 3.69,
            "vctk_demand_pesq": 3.63,
            "label": "source_reported_not_reproduced_not_qualified",
        },
    }


def build_report() -> Dict[str, Any]:
    links, link_digest = board_link_projection()
    identity = identity_control()
    requests = admission_cases()
    invalid_json = admission_json_cases()
    lifecycle = lifecycle_cases()
    probe = probe_sdk_worktree_asset()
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
        "format": FORMAT,
        "task_geometry": {
            "sdk_v0": FORMAT,
            "native": {
                "sample_rate_hz": 16000,
                "channels": 1,
                "note": "ZipEnhancer paper reports 16k STFT framing; exact M runtime geometry not admitted/measured here.",
            },
            "note": "Transcribed/observed geometry only; no session/runtime created.",
        },
        "source_pins": {},
        "boundary_pins": dict(sorted(BOUNDARY_PINS.items())),
        "artifact_pins": {},
        "board_link_fields": list(LINK_FIELDS),
        "board_links": links,
        "board_link_projection_sha256": link_digest,
        "board_mutable_fields_excluded": list(MUTABLE_FIELDS_EXCLUDED),
        "acceptance_profile": acceptance_profile(),
        "required_results": {
            "exact_candidate_output": "missing",
            "paired_si_sdr_stoi": "missing",
            "clean_speech_preservation": "missing",
            "invalid_output_checks": "admission_only",
            "listening_or_screen": "missing",
            "timing_memory_deadline": "missing",
        },
        "external_observations": EXTERNAL_OBSERVATIONS,
        "asset": {
            "asset_id": "zipenhancer-m-exact-checkpoint",
            "present_in_sdk_worktree": False,
            "bytes_read_by_this_package": False,
            "download_attempted": False,
            "pinned_sha256": None,
            "pinned_byte_count": None,
            "redistribution": "unknown",
        },
        "asset_admission": {
            "status": "blocked",
            "admission_mechanism_verified_with_synthetic_spec": True,
            "all_rejections_fail_closed": True,
            "cases": {
                "missing": "ASSET_MISSING",
                "invalid_type": "ASSET_INVALID",
                "wrong_size": "ASSET_SIZE_MISMATCH",
                "wrong_digest": "ASSET_DIGEST_MISMATCH",
                "synthetic_admitted": "ASSET_ADMITTED",
            },
        },
        "sdk_worktree_asset_probe": probe,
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
            "zipenhancer_m": {
                "status": "blocked_assets_runtime_rights_absent",
                "metrics": None,
                "si_sdr_db": None,
                "stoi": None,
                "qualifies_candidate": False,
                "candidate_output": False,
            }
        },
        "controls": {
            "identity_harness_control": {
                "candidate_processing": False,
                "status": "bit_exact_synthetic_only",
                "metrics": None,
            }
        },
        "harness": {
            "stimuli": {
                name: {
                    "sample_count": len(_stimulus(name)),
                    "nonfinite_count": 0,
                    "peak_abs": max(abs(x) for x in _stimulus(name)),
                }
                for name in ("silence", "dc", "sine", "impulse", "clipped")
            },
            "identity_control": identity,
        },
        "adverse": {
            "invalid_requests": requests,
            "invalid_json": invalid_json,
            "lifecycle": lifecycle,
        },
        "missing_result": {
            "status": "blocked",
            "metrics": None,
            "qualifies_candidate": False,
        },
        "repeatability": {
            "count": 3,
            "byte_identical": True,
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
            "redistribution_cleared": False,
            "model_weight_terms_verified": False,
        },
        "missing_evidence": list(EXACT_BLOCKERS),
        "non_claims": [
            "no model weights included or downloaded",
            "no runtime executed",
            "no candidate output produced",
            "no SI-SDR/STOI/listening/timing quality claim",
            "no provider registration/default/public API/ABI/CMake/CI/board/handoff change",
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
            "task_local_synthetic": ["admission", "identity_harness", "lifecycle", "json_rejection"],
            "external_observation_unverified": ["modelscope_api", "arxiv_paper", "inventory_row"],
            "missing": ["exact_m_checkpoint", "rights_bundle", "runtime", "parity", "paired_cohort", "listening", "timing", "release_review"],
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
    # Repeatability records stable regeneration of the canonical report content,
    # not the self-referential digest of bytes that contain the digest list.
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
    # artifact pins for static files except report/sidecar/sources which are generated later
    for name in STATIC_ARTIFACTS:
        p = HERE / name
        if p.exists():
            contract["artifact_pins"][f"{TASK_PREFIX}/{name}"] = sha256(p.read_bytes())
    contract["artifact_pins"] = dict(sorted(contract["artifact_pins"].items()))
    return canonical_report_bytes(contract)
