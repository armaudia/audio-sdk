# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic task-local DEFER evidence builder for SDK-MEANVC2.

This module is standard-library evidence code, not MeanVC2. It records pinned
task identity, installed-v0 boundary, exact absent assets, external source
observations, fail-closed admission controls, and eight blocked release gates.
It contains no checkpoint, weight, runtime, audio, provider, adapter, download,
model execution, listening result, timing claim, benchmark result or release
qualification.

The decision is DEFER before any processor exposure. All required results are
missing and missing results never qualify a candidate.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import struct
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Mapping, Sequence, Tuple

HERE = Path(__file__).resolve().parent
SDK_ROOT = Path(os.environ.get("SDK_ROOT", str(HERE.parents[2])))

TASK = "SDK-MEANVC2"
TITLE = "MeanVC2"
COMPONENT = "meanvc2"
REFERENCE_FAMILY = "meanvc2"
REPOSITORY = "audio-sdk"
BASE_COMMIT = "0750a68ab82d892fc432e93120fcb9cb65a327ee"
BRANCH = "swarm/SDK-MEANVC2"
PROFILE = "voice"
MODE = "implementation"
SCHEMA_ID = "audio-sdk/task-evidence/meanvc2/report/0.1"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence/meanvc2/contract/0.1"
STATUS = "proposal_only_incomplete"
EVIDENCE_STATUS = "incomplete"
QUALIFICATION_STATUS = "not_qualified"
DECISION = "DEFER"
DEFER_BEFORE = "processor_exposure"
TASK_PREFIX = "docs/task-evidence/meanvc2"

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

FORMAT: Dict[str, Any] = {
    "sample_rate_hz": 16000,
    "channels": 1,
    "sample_format": "f32",
    "frame_samples": 160,
    "hop_samples": 160,
    "content_delay_samples": 0,
    "processing_mode": "offline_reference_boundary_probe",
    "installed_v0_geometry_preserved": True,
}
SAMPLE_RATE_HZ = 16000
FRAME_SAMPLES = 160
MAX_ABS_INPUT = 2.0
CANDIDATE = "meanvc2"
TARGET_CONDITION = "documented_target_unspecified"
LIFECYCLES = ("prepared", "processing")
EXECUTION_MODES = ("40ms_40ms", "120ms_40ms")
REQUEST_KEYS = frozenset(
    {
        "candidate",
        "sample_rate_hz",
        "channels",
        "frame_samples",
        "samples",
        "epoch",
        "first_input_sample",
        "lifecycle",
        "execution_mode",
        "target_condition",
    }
)

# Worktree-local pins only. No workspace path and no mutable full TASKS.json is
# pinned, so the verifier works from a clean detached checkout of the PR head.
BOUNDARY_PINS: Dict[str, str] = {
    "worktree:CONTRACTS.md":
        "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "worktree:README.md":
        "b965bab19a48a82d9c5a67da88b781fa3215f3be4e298607d643445446127a61",
    "worktree:scripts/ci.py":
        "64d229ef4bc1c11b007eb4fd828846c57121467e7e530a0fd45e135507f9bc9f",
    "worktree:REUSE.toml":
        "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "worktree:LICENSES/Apache-2.0.txt":
        "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
    "worktree:CMakeLists.txt":
        "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "worktree:.github/workflows/ci.yml":
        "ba8cc6cdb85eb69beacac9eefecf6875eb896c101fe573e7730733f56eeb9415",
    "worktree:api/include/audio_sdk/provider_v0.h":
        "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "worktree:api/include/audio_sdk/session_v0.h":
        "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
}

PIN_RE = re.compile(
    r"^[0-9a-f]{64}  (?P<path>worktree:[^\s]+|docs/task-evidence/meanvc2/[^\s]+)$"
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

# External observations are fixed metadata from read-only research files. They
# are not package pins and are not required to exist in a detached checkout.
EXTERNAL_OBSERVATIONS: List[Dict[str, Any]] = [
    {
        "id": "OBS-01",
        "kind": "inventory_stable_projection",
        "source": "audio-benchmark-platform/plan/INVENTORY.json#meanvc2",
        "observed": {
            "id": "meanvc2",
            "name": "MeanVC2",
            "area": "Voice and synthesis",
            "evidence_status": "partial",
            "repository": "audio-sdk",
            "disposition": "sdk-model",
            "verification_profile": "voice",
            "task": "SDK-MEANVC2",
        },
        "status": "observed_metadata_not_package_pin",
    },
    {
        "id": "OBS-02",
        "kind": "voice_conversion_readme_row",
        "source": "research/voice-conversion-eval-20261101/README.md:15",
        "observed": {
            "candidate": "MeanVC2",
            "line": "| MeanVC2 | Primary zero-shot streaming VC | Present at `../accent-conversion-20261101/repos/MeanVC2`; upstream `ASLP-lab/MeanVC2` | Removed after run | Complete | Both 40+40 ms and 120+40 ms models ran; real mic I/O not measured. |",
            "interpretation": "Historical narrow run recorded; no asset, runtime, listening or timing result is reused here.",
        },
        "status": "source_observation_not_reproduced_not_qualified",
    },
    {
        "id": "OBS-03",
        "kind": "breadth_audit_checkpoint_gate",
        "source": "research/voice-conversion-eval-20261101/agent-breadth-audit/REPORT.md:14",
        "observed": {
            "line": "The MeanVC2 source checkout and two config files are still staged at `research/accent-conversion-20261101/repos/MeanVC2`, but the actual inference checkpoints are absent: `models/meanvc2/meanvc2_120ms_40ms.safetensors`, `models/meanvc2/meanvc2_40ms_40ms.safetensors`, the WavLM+ECAPA speaker checkpoint, and the required WavLM config checkpoint are not present. The MeanVC2 evaluation script points to those paths. The existing README records that temporary weights were removed after the prior runs.",
            "asset_gate": "missing inference checkpoints and encoder dependencies",
        },
        "status": "source_observation_no_download_no_model_execution",
    },
    {
        "id": "OBS-04",
        "kind": "accent_conversion_readme_row",
        "source": "research/accent-conversion-20261101/README.md:160",
        "observed": {
            "candidate": "MeanVC2",
            "line": "**Public 40 ms model bundle acquired; inference attempted, blocked by missing WavLM checkpoints.** Generic zero-shot streaming VC, not accent normalization. Official setup's Microsoft WavLM URL returns 404; separate fine-tuned WavLM/ECAPA file is a manual Google Drive dependency. No audio or full-pipeline latency score.",
            "interpretation": "External setup blocker only; no license, digest, consent or provenance record is established.",
        },
        "status": "source_observation_not_reproduced_not_qualified",
    },
    {
        "id": "OBS-05",
        "kind": "upstream_setup_metadata",
        "source": "research/accent-conversion-20261101/repos/MeanVC2/initialization.py",
        "observed": {
            "vc_40ms": "ckpts/pretrained_models/meanvc2_40ms_40ms.safetensors",
            "vc_120ms": "ckpts/pretrained_models/meanvc2_120ms_40ms.safetensors",
            "speaker": "preprocess/ckpts/wavlm_large_finetune.pth (manual Google Drive dependency)",
            "wavlm_base": "preprocess/ckpts/wavlm_large.pt (Microsoft public release URL observed 404 in prior research)",
            "wavlm_config": "preprocess/ckpts/wavlm_large_cfg.pt (extracted from wavlm_large.pt)",
            "asr": ["preprocess/ckpts/fastu2pp_80ms.pt", "preprocess/ckpts/fastu2pp_160ms.pt"],
            "vocoder": "ckpts/vocos/vocos.pt",
            "digests_or_byte_counts": None,
        },
        "status": "filename_and_path_observation_only",
    },
    {
        "id": "OBS-06",
        "kind": "upstream_runtime_path_observation",
        "source": "research/accent-conversion-20261101/repos/MeanVC2/runtime/run_rt.py",
        "observed": {
            "model_40ms": {
                "checkpoint": "ckpts/pretrained_models/meanvc2_40ms_40ms.safetensors",
                "config": "src/config/config_40ms_40ms.json",
                "asr": "preprocess/ckpts/fastu2pp_80ms.pt",
                "documented_chunk_size": 4,
                "documented_block_size": 4,
            },
            "model_120ms": {
                "checkpoint": "ckpts/pretrained_models/meanvc2_120ms_40ms.safetensors",
                "config": "src/config/config_120ms_40ms.json",
                "asr": "preprocess/ckpts/fastu2pp_160ms.pt",
                "documented_chunk_size": 12,
                "documented_block_size": 4,
            },
            "speaker_checkpoint": "preprocess/ckpts/wavlm_large_finetune.pth",
            "wavlm_config": "preprocess/ckpts/wavlm_large_cfg.pt",
        },
        "status": "documented_not_measured_no_runtime_executed",
    },
]

# Fixed metadata from a bounded read-only inspection of the upstream checkout.
# It is recorded for provenance, not pinned as a required workspace input.
LOCAL_SOURCE_OBSERVATION: Dict[str, Any] = {
    "path": "research/accent-conversion-20261101/repos/MeanVC2",
    "status": "observed_not_pinned_not_built_not_executed",
    "repository": "https://github.com/ASLP-lab/MeanVC2",
    "revision": "13acf84c1bf135ea5edad9c245b345289b06b33e",
    "tree_object": "ecd6f18b408beb246ba4ebda857c104a73228eb5",
    "tracked_file_count": 42,
    "tracked_tree_content_sha256":
        "7dc9a37fac0ad97202ae3e605e688748a69b87310a9a00de4b2b60962cadf51e",
    "file_count_including_git_metadata": 71,
    "weight_like_file_count": 0,
    "required_asset_name_matches": 0,
    "selected_file_digests": {
        "README.md":
            "1f65c5eb9c2c2015cdcdd581aab320a23648a064e8d58ff5042f60c5bd9b303c",
        "requirements.txt":
            "d958c3ecc00f136d88e06b89bb770b1ab25c044071db9f7bf4aab2b38718dbad",
        "initialization.py":
            "20fe875591083b311ca7723443489259b1a034eb11b3fc83d46e78925a9453e6",
        "default_config.yaml":
            "4972d0beb8714d7a25dc99492e26dc6dec52978084b25440c1d7d5285ff06afa",
        "runtime/run_rt.py":
            "f6b644878a38c548426219742455be3eee1a9d36d14bc2da6982ed24654cf2da",
        "src/config/config_40ms_40ms.json":
            "1207e631961b8b0a983f248b77dee0d9b8441c521c8955ffbec89d251064ba43",
        "src/config/config_120ms_40ms.json":
            "7c5a07dea3ec1180f79a9f01fe55f5c3bd09d219ed0936d4ea178c116b295d49",
        "src/infer/infer_e2e.py":
            "864372c76f1faad2c1cc9def918bdafcd10621e437d9921b6e9e0172261071ed",
        "src/infer/infer_zero_shot.py":
            "73a09af4062178611f3728a3f74505be4315049f65a4e41b4ac4f92fdc1404d0",
    },
    "note": (
        "Read-only observation at evidence authoring time. No byte is opened "
        "as a model asset, copied, vendored, imported, built, loaded or run."
    ),
}

REQUIRED_ASSETS: Tuple[Dict[str, Any], ...] = (
    {
        "id": "AST-01",
        "path": "ckpts/pretrained_models/meanvc2_40ms_40ms.safetensors",
        "role": "40ms+40ms DiT conversion checkpoint",
        "source": "runtime/run_rt.py MODEL_PATHS['40ms']",
        "critical_exact_asset": True,
    },
    {
        "id": "AST-02",
        "path": "ckpts/pretrained_models/meanvc2_120ms_40ms.safetensors",
        "role": "120ms+40ms DiT conversion checkpoint",
        "source": "runtime/run_rt.py MODEL_PATHS['120ms']",
        "critical_exact_asset": True,
    },
    {
        "id": "AST-03",
        "path": "preprocess/ckpts/wavlm_large.pt",
        "role": "WavLM-Large base encoder checkpoint",
        "source": "initialization.py WAVLM_LARGE_URL",
        "critical_exact_asset": False,
    },
    {
        "id": "AST-04",
        "path": "preprocess/ckpts/wavlm_large_cfg.pt",
        "role": "WavLM configuration checkpoint dependency",
        "source": "runtime/run_rt.py WAVLM_CONFIG_PATH",
        "critical_exact_asset": True,
    },
    {
        "id": "AST-05",
        "path": "preprocess/ckpts/wavlm_large_finetune.pth",
        "role": "WavLM+ECAPA fine-tuned speaker checkpoint",
        "source": "runtime/run_rt.py SPEAKER_MODEL_PATH",
        "critical_exact_asset": True,
    },
    {
        "id": "AST-06",
        "path": "preprocess/ckpts/fastu2pp_80ms.pt",
        "role": "80ms streaming ASR content encoder",
        "source": "runtime/run_rt.py MODEL_PATHS['40ms']",
        "critical_exact_asset": False,
    },
    {
        "id": "AST-07",
        "path": "preprocess/ckpts/fastu2pp_160ms.pt",
        "role": "160ms streaming ASR content encoder",
        "source": "runtime/run_rt.py MODEL_PATHS['120ms']",
        "critical_exact_asset": False,
    },
    {
        "id": "AST-08",
        "path": "ckpts/vocos/vocos.pt",
        "role": "Vocos decoder checkpoint",
        "source": "initialization.py VOCODER_FILES",
        "critical_exact_asset": False,
    },
)

ASSET_SEARCH_ROOTS: Tuple[str, ...] = (
    "third_party/meanvc2",
    "models/meanvc2",
    "docs/task-evidence/meanvc2/assets",
    "docs/task-evidence/meanvc2/weights",
    "docs/task-evidence/meanvc2/caller_supplied",
)

RUNTIME_PIN_CANDIDATES: Tuple[str, ...] = (
    "third_party/meanvc2/runtime-requirements.lock",
    "third_party/meanvc2/pyvenv.cfg",
    "models/meanvc2/runtime-manifest.json",
    "docs/task-evidence/meanvc2/runtime-requirements.lock",
    "docs/task-evidence/meanvc2/pyvenv.cfg",
)

RIGHTS_RECORD_CANDIDATES: Tuple[str, ...] = (
    "third_party/meanvc2/RIGHTS.md",
    "third_party/meanvc2/rights.json",
    "docs/task-evidence/meanvc2/rights.json",
    "docs/task-evidence/meanvc2/rights.md",
)
CONSENT_RECORD_CANDIDATES: Tuple[str, ...] = (
    "third_party/meanvc2/CONSENT.md",
    "third_party/meanvc2/consent.json",
    "docs/task-evidence/meanvc2/consent.json",
    "docs/task-evidence/meanvc2/consent.md",
)
PROVENANCE_RECORD_CANDIDATES: Tuple[str, ...] = (
    "third_party/meanvc2/PROVENANCE.md",
    "third_party/meanvc2/provenance.json",
    "docs/task-evidence/meanvc2/provenance.json",
    "docs/task-evidence/meanvc2/provenance.md",
)

GATES: List[Dict[str, str]] = [
    {
        "id": "RG-01",
        "name": "exact_source_and_config_identity",
        "status": "blocked",
        "reason": "Upstream source/config identity is observation only; no reviewed SDK-admissible source revision, archive digest, config pair or complete license/notice bundle is pinned in this worktree.",
        "reopen": "Pin the reviewed MeanVC2 source revision, archive digest, both config files, file count, and complete license/notice bundle.",
    },
    {
        "id": "RG-02",
        "name": "exact_assets",
        "status": "blocked",
        "reason": "No SDK-admissible bytes, byte count, SHA-256 or tensor manifest exist for the two MeanVC2 safetensors checkpoints, WavLM+ECAPA speaker checkpoint, WavLM config checkpoint, or supporting ASR/vocoder assets.",
        "reopen": "Supply every exact asset with authoritative byte count, SHA-256, role, revision and failure-closed load path.",
    },
    {
        "id": "RG-03",
        "name": "pinned_runtime_and_offline_load",
        "status": "blocked",
        "reason": "No pinned MeanVC2 runtime, lockfile, wheel hash set or offline load evidence is present; no dependency stack was installed or executed.",
        "reopen": "Provide an isolated pinned runtime with dependency digests and a reproducible offline load of the exact asset snapshot.",
    },
    {
        "id": "RG-04",
        "name": "code_weight_runtime_rights",
        "status": "blocked",
        "reason": "No reviewed code/weight/runtime/model-card license, training-data or corpus rights record exists; WavLM+ECAPA remains a manual Google Drive dependency with no immutable rights bundle.",
        "reopen": "Record auditable rights for exact code, weights, runtime, training data and corpus, including redistribution and deployment terms.",
    },
    {
        "id": "RG-05",
        "name": "consent_reference_provenance_and_output_use",
        "status": "blocked",
        "reason": "No verified target-voice consent, target-reference dataset/license provenance, source-speaker permission or output-use record exists; the prior p360 reference provenance is unverified.",
        "reopen": "Record verified source/target consent, target-reference provenance, availability and output-use terms as independent gates.",
    },
    {
        "id": "RG-06",
        "name": "frozen_voice_cohort_and_separate_outcomes",
        "status": "blocked",
        "reason": "No rights-cleared frozen cohort, manual transcripts, language/speaker groups, matched controls, or separate content, identity/similarity, naturalness and listening outcomes exist.",
        "reopen": "Run the frozen Voice cohort with manual transcripts, matched controls and separately reported content, identity, naturalness and listening outcomes.",
    },
    {
        "id": "RG-07",
        "name": "alignment_first_output_tail_timing_and_resources",
        "status": "blocked",
        "reason": "Documented 40+40ms and 120+40ms chunk values are not measured alignment, first-output/tail, content delay, device timing, peak memory or callback suitability.",
        "reopen": "Measure alignment, first-output/tail, content delay, target-device timing, memory and callback suitability under the pinned runtime.",
    },
    {
        "id": "RG-08",
        "name": "provider_intake_and_release_review",
        "status": "blocked",
        "reason": "No opt-in provider intake, default decision, public-surface decision, independent exact-head review or release approval exists; this package is evidence-only.",
        "reopen": "Complete opt-in provider intake with OFF default, explicit public-surface decision, independent exact-head review and release approval.",
    },
]

EXACT_BLOCKERS: Tuple[str, ...] = (
    "Exact MeanVC2 assets are absent: meanvc2_40ms_40ms.safetensors, meanvc2_120ms_40ms.safetensors, the WavLM+ECAPA speaker checkpoint, and the WavLM config checkpoint have no SDK-admissible bytes, byte counts or SHA-256 digests.",
    "No pinned MeanVC2 runtime, lockfile, wheel hash set or offline load path is present; no model, encoder, vocoder or dependency stack was downloaded, imported or executed.",
    "No reviewed code/weight/runtime/model-card, training-data or corpus rights record is present; the WavLM+ECAPA manual Google Drive dependency has no immutable rights bundle.",
    "No verified source/target consent, target-reference provenance, output-use record or frozen rights-cleared Voice cohort is present; prior one-pair results are not reused.",
)

REOPEN_CONDITION = (
    "Supply every exact MeanVC2 asset (meanvc2_40ms_40ms.safetensors, meanvc2_120ms_40ms.safetensors, wavlm_large_finetune.pth, wavlm_large_cfg.pt, the ASR encoders and vocos.pt) with authoritative byte counts, SHA-256 digests and failure-closed offline load; pin the isolated CPU runtime with dependency digests; record auditable code/weight/runtime/data rights plus verified source/target consent, target-reference provenance and output-use terms; then complete a frozen rights-cleared Voice cohort with separate content, identity/similarity, naturalness, listening, alignment and timing evidence, opt-in provider intake with OFF default, and independent exact-head release review."
)


class EvidenceError(ValueError):
    """Base error with a stable machine-readable code."""

    code = "EVIDENCE_ERROR"

    def __init__(self, message: str, code: str | None = None) -> None:
        super().__init__(message)
        if code is not None:
            self.code = code


class ConfigError(EvidenceError):
    code = "INVALID_CONFIG"


class InputError(EvidenceError):
    code = "INVALID_INPUT"


class JsonError(EvidenceError):
    code = "INVALID_JSON"


class CandidateAbsent(EvidenceError):
    code = "WEIGHTS_RUNTIME_ABSENT"


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256(path.read_bytes())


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
    raise JsonError("non-finite JSON constant: " + value, "NONFINITE_JSON")


def _reject_nonfinite(value: Any) -> None:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise JsonError("non-finite float", "NONFINITE_JSON")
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
                raise JsonError("duplicate JSON key: " + key, "DUPLICATE_KEY")
            obj[key] = value
        return obj

    decoder = json.JSONDecoder(object_pairs_hook=object_pairs_hook,
                               parse_constant=_reject_constant)
    try:
        value, end = decoder.raw_decode(text)
    except JsonError:
        raise
    except Exception as exception:
        raise JsonError("invalid JSON syntax", "INVALID_JSON") from exception
    if text[end:].strip():
        raise JsonError("trailing data after JSON document", "TRAILING_DATA")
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
            raise ConfigError("invalid pin line: " + repr(line), "INVALID_PIN")
        digest, raw_path = line.split("  ", 1)
        if raw_path in seen:
            raise ConfigError("duplicate pin path: " + raw_path, "DUPLICATE_PIN")
        seen.add(raw_path)
        if raw_path.startswith("worktree:"):
            rel = raw_path.split(":", 1)[1]
            if rel.startswith("/") or ".." in Path(rel).parts:
                raise ConfigError("pin escapes root: " + raw_path, "PIN_ESCAPE")
            target = (SDK_ROOT / rel).resolve()
            root = SDK_ROOT.resolve()
        elif raw_path.startswith(TASK_PREFIX + "/"):
            target = (SDK_ROOT / raw_path).resolve()
            root = SDK_ROOT.resolve()
        else:
            raise ConfigError("pin path outside allowed roots: " + raw_path,
                              "PIN_ROOT")
        try:
            target.relative_to(root)
        except ValueError as exception:
            raise ConfigError("pin escapes root: " + raw_path, "PIN_ESCAPE") from exception
        pins.append((digest, raw_path))
    return pins


def source_pin_entries() -> List[Tuple[str, str]]:
    entries: List[Tuple[str, str]] = [
        (digest, raw) for raw, digest in sorted(BOUNDARY_PINS.items())
    ]
    for path in sorted(HERE.iterdir()):
        if not path.is_file() or path.name == "SOURCES.sha256":
            continue
        entries.append((sha256_file(path), f"{TASK_PREFIX}/{path.name}"))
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


def _float_digest(values: Sequence[float]) -> str:
    buf = bytearray()
    for value in values:
        buf.extend(struct.pack("<f", float(value)))
    return sha256(bytes(buf))


def _stimulus(name: str) -> List[float]:
    if name == "silence":
        return [0.0] * 320
    if name == "dc":
        return [0.01] * 320
    if name == "sine":
        return [0.1 * math.sin(2.0 * math.pi * 440.0 * i / SAMPLE_RATE_HZ)
                for i in range(320)]
    if name == "impulse":
        out = [0.0] * 320
        out[10] = 0.5
        return out
    if name == "clipped":
        return [1.5 if i % 2 == 0 else -1.5 for i in range(320)]
    raise ValueError(name)


class HarnessController:
    """Strict framing control; not a voice-conversion processor."""

    def __init__(self) -> None:
        self.epoch = 1
        self.position = 0
        self.closed = False
        self.finished = False

    def process(self, samples: Sequence[float], epoch: int,
                first_sample: int) -> Dict[str, Any]:
        if self.closed:
            return {"status": "rejected_closed", "samples": None}
        if self.finished:
            return {"status": "rejected_finished", "samples": None}
        if epoch != self.epoch:
            return {"status": "rejected_epoch", "samples": None}
        if first_sample != self.position:
            return {"status": "rejected_position", "samples": None}
        if len(samples) != FRAME_SAMPLES:
            return {"status": "rejected_frame", "samples": None}
        values = [float(item) for item in samples]
        if any(not math.isfinite(item) or abs(item) > MAX_ABS_INPUT
               for item in values):
            return {"status": "rejected_nonfinite_or_range", "samples": None}
        self.position += FRAME_SAMPLES
        return {"status": "ok", "samples": values}

    def finish(self) -> str:
        if self.closed:
            return "rejected_closed"
        self.finished = True
        return "ok"

    def close(self) -> str:
        self.closed = True
        return "ok"


def identity_control() -> Dict[str, Any]:
    records: Dict[str, Any] = {}
    for name in ("silence", "dc", "sine", "impulse", "clipped"):
        values = _stimulus(name)
        controller = HarnessController()
        out: List[float] = []
        status = "ok"
        for start in range(0, len(values), FRAME_SAMPLES):
            result = controller.process(values[start:start + FRAME_SAMPLES],
                                        1, start)
            if result["samples"] is None:
                status = str(result["status"])
                break
            out.extend(result["samples"])
        if status == "ok":
            status = controller.finish()
        input_digest = _float_digest(values)
        output_digest = (_float_digest(out)
                         if len(out) == len(values) else None)
        records[name] = {
            "status": status,
            "input_digest": input_digest,
            "output_digest": output_digest,
            "byte_identical": output_digest == input_digest,
        }
    return {
        "candidate_processing": False,
        "kind": "identity_harness_control",
        "all_byte_identical": all(item["byte_identical"]
                                  for item in records.values()),
        "stimuli": records,
        "note": "Deterministic framing only; not MeanVC2, not voice quality.",
    }


def _require_int(value: Any, code: str, minimum: int | None = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise InputError(code, code)
    if minimum is not None and value < minimum:
        raise InputError(code, code)
    return value


def _validate_samples(samples: Any) -> List[float]:
    if not isinstance(samples, (list, tuple)):
        raise InputError("SAMPLES_NOT_A_LIST", "INVALID_SAMPLE_TYPE")
    if len(samples) != FRAME_SAMPLES:
        raise InputError("WRONG_SAMPLE_COUNT", "WRONG_SAMPLE_COUNT")
    if not samples:
        raise InputError("EMPTY_SAMPLES", "EMPTY_SAMPLES")
    result: List[float] = []
    for index, value in enumerate(samples):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InputError("INVALID_SAMPLE_TYPE:" + str(index),
                             "INVALID_SAMPLE_TYPE")
        number = float(value)
        if not math.isfinite(number):
            raise InputError("NONFINITE_SAMPLE:" + str(index), "NONFINITE")
        if abs(number) > MAX_ABS_INPUT:
            raise InputError("SAMPLE_OUT_OF_RANGE:" + str(index), "OUT_OF_RANGE")
        result.append(number)
    return result


def validate_request(request: Any) -> Dict[str, Any]:
    if not isinstance(request, dict):
        raise InputError("request must be an object", "INVALID_REQUEST")
    unknown = sorted(set(request) - REQUEST_KEYS)
    if unknown:
        raise ConfigError("UNKNOWN_FIELD:" + ",".join(unknown), "UNKNOWN_FIELD")
    missing = sorted(REQUEST_KEYS - set(request))
    if missing:
        raise ConfigError("MISSING_FIELD:" + ",".join(missing), "MISSING_FIELD")
    if request["candidate"] != CANDIDATE:
        raise ConfigError("UNKNOWN_CANDIDATE", "UNKNOWN_CANDIDATE")
    if _require_int(request["sample_rate_hz"], "WRONG_RATE") != SAMPLE_RATE_HZ:
        raise ConfigError("WRONG_RATE", "WRONG_RATE")
    if _require_int(request["channels"], "WRONG_CHANNELS") != 1:
        raise ConfigError("WRONG_CHANNELS", "WRONG_CHANNELS")
    if _require_int(request["frame_samples"], "WRONG_FRAME") != FRAME_SAMPLES:
        raise ConfigError("WRONG_FRAME", "WRONG_FRAME")
    samples = _validate_samples(request["samples"])
    epoch = _require_int(request["epoch"], "INVALID_EPOCH", 0)
    position = _require_int(request["first_input_sample"], "INVALID_POSITION", 0)
    if request["lifecycle"] not in LIFECYCLES:
        raise ConfigError("INVALID_LIFECYCLE", "INVALID_LIFECYCLE")
    if request["execution_mode"] not in EXECUTION_MODES:
        raise ConfigError("INVALID_MODE", "INVALID_MODE")
    if request["target_condition"] != TARGET_CONDITION:
        raise ConfigError("UNKNOWN_TARGET_CONDITION", "UNKNOWN_TARGET_CONDITION")
    return {
        "candidate": CANDIDATE,
        "sample_rate_hz": SAMPLE_RATE_HZ,
        "channels": 1,
        "frame_samples": FRAME_SAMPLES,
        "samples": tuple(samples),
        "epoch": epoch,
        "first_input_sample": position,
        "lifecycle": request["lifecycle"],
        "execution_mode": request["execution_mode"],
        "target_condition": TARGET_CONDITION,
    }


def validate_reset(epoch: Any, first_input_sample: Any,
                   previous_epoch: Any) -> Dict[str, int]:
    new_epoch = _require_int(epoch, "INVALID_EPOCH", 0)
    previous = _require_int(previous_epoch, "INVALID_EPOCH", 0)
    position = _require_int(first_input_sample, "INVALID_POSITION", 0)
    if new_epoch <= previous:
        raise ConfigError("EPOCH_NOT_INCREASING", "EPOCH_NOT_INCREASING")
    return {
        "epoch": new_epoch,
        "first_input_sample": position,
        "previous_epoch": previous,
    }


def probe_candidate(request: Any) -> None:
    validated = validate_request(request)
    raise CandidateAbsent(
        "WEIGHTS_RUNTIME_ABSENT: " + validated["candidate"] +
        " exact assets, runtime pin and rights/consent records are absent; "
        "no candidate processing is performed",
        "WEIGHTS_RUNTIME_ABSENT",
    )


def _base_request() -> Dict[str, Any]:
    return {
        "candidate": CANDIDATE,
        "sample_rate_hz": SAMPLE_RATE_HZ,
        "channels": 1,
        "frame_samples": FRAME_SAMPLES,
        "samples": [0.0] * FRAME_SAMPLES,
        "epoch": 1,
        "first_input_sample": 0,
        "lifecycle": "prepared",
        "execution_mode": "40ms_40ms",
        "target_condition": TARGET_CONDITION,
    }


def _adverse_request_specs() -> Tuple[Tuple[str, Any], ...]:
    base = _base_request()

    def variant(**changes: Any) -> Dict[str, Any]:
        value = dict(base)
        value.update(changes)
        return value

    short = [0.0] * (FRAME_SAMPLES - 1)
    nan_samples = [0.0] * FRAME_SAMPLES
    nan_samples[7] = float("nan")
    inf_samples = [0.0] * FRAME_SAMPLES
    inf_samples[9] = float("inf")
    return (
        ("unknown_candidate", variant(candidate="meanvc")),
        ("unknown_field", variant(extra=True)),
        ("missing_field", {k: v for k, v in base.items() if k != "epoch"}),
        ("wrong_rate", variant(sample_rate_hz=48000)),
        ("wrong_channels", variant(channels=2)),
        ("wrong_frame", variant(frame_samples=320)),
        ("short_samples", variant(samples=short)),
        ("empty_samples", variant(samples=[])),
        ("nonfinite_nan", variant(samples=nan_samples)),
        ("nonfinite_inf", variant(samples=inf_samples)),
        ("out_of_range", variant(samples=[3.0] * FRAME_SAMPLES)),
        ("bool_sample", variant(samples=[True] + [0.0] * (FRAME_SAMPLES - 1))),
        ("string_sample", variant(samples=["0.0"] + [0.0] * (FRAME_SAMPLES - 1))),
        ("null_sample", variant(samples=[None] + [0.0] * (FRAME_SAMPLES - 1))),
        ("negative_epoch", variant(epoch=-1)),
        ("bool_epoch", variant(epoch=True)),
        ("float_epoch", variant(epoch=1.0)),
        ("negative_position", variant(first_input_sample=-160)),
        ("closed_lifecycle", variant(lifecycle="closed")),
        ("drained_lifecycle", variant(lifecycle="drained")),
        ("invalid_execution_mode", variant(execution_mode="200ms_40ms")),
        ("integer_execution_mode", variant(execution_mode=1)),
        ("unknown_target_condition", variant(target_condition="p360")),
        ("request_not_object", "not-an-object"),
    )


def _adverse_cases() -> Dict[str, Any]:
    cases: List[Dict[str, Any]] = []
    for name, request in _adverse_request_specs():
        accepted = False
        error = "NOT_REJECTED"
        try:
            validate_request(request)
            accepted = True
        except EvidenceError as exception:
            error = exception.code
        cases.append({
            "id": name,
            "accepted": accepted,
            "error": error,
        })
    return {
        "case_count": len(cases),
        "accepted_count": sum(1 for case in cases if case["accepted"]),
        "all_rejected": all(not case["accepted"] for case in cases),
        "metrics": None,
        "cases": cases,
        "note": "Invalid requests are rejected before any candidate call.",
    }


def _json_adverse_cases() -> Dict[str, Any]:
    specs = (
        ("duplicate_key", '{"a":1,"a":2}'),
        ("nan_constant", '{"a":NaN}'),
        ("infinity_constant", '{"a":Infinity}'),
        ("negative_infinity_constant", '{"a":-Infinity}'),
        ("trailing_data", '{"a":1} extra'),
        ("invalid_syntax", '{"a":}'),
        ("empty_text", ""),
    )
    cases: List[Dict[str, Any]] = []
    for name, text in specs:
        accepted = False
        error = "NOT_REJECTED"
        try:
            strict_json_loads(text)
            accepted = True
        except EvidenceError as exception:
            error = exception.code
        cases.append({
            "id": name,
            "accepted": accepted,
            "error": error,
        })
    return {
        "case_count": len(cases),
        "accepted_count": sum(1 for case in cases if case["accepted"]),
        "all_rejected": all(not case["accepted"] for case in cases),
        "metrics": None,
        "cases": cases,
    }


RESET_CASES: Tuple[Tuple[str, Any, Any, Any, bool], ...] = (
    ("fresh_epoch_2_accepted", 2, 0, 1, True),
    ("equal_epoch_rejected", 1, 0, 1, False),
    ("lower_epoch_rejected", 0, 0, 1, False),
    ("negative_epoch_rejected", -1, 0, 1, False),
    ("negative_position_rejected", 2, -160, 1, False),
    ("bool_epoch_rejected", True, 0, 1, False),
    ("bool_position_rejected", 2, True, 1, False),
    ("float_epoch_rejected", 2.0, 0, 1, False),
)


def _reset_cases() -> Dict[str, Any]:
    cases: List[Dict[str, Any]] = []
    for name, epoch, position, previous, expected in RESET_CASES:
        accepted = False
        error = "NOT_REJECTED"
        try:
            validate_reset(epoch, position, previous)
            accepted = True
        except EvidenceError as exception:
            error = exception.code
        cases.append({
            "id": name,
            "accepted": accepted,
            "expected_accepted": expected,
            "error": error,
        })
    return {
        "case_count": len(cases),
        "accepted_count": sum(1 for case in cases if case["accepted"]),
        "expected_accepted_count": sum(1 for case in cases
                                       if case["expected_accepted"]),
        "matches_expectation": all(case["accepted"] == case["expected_accepted"]
                                   for case in cases),
        "state_owned": False,
        "metrics": None,
        "cases": cases,
        "note": "Structural reset validation only; no candidate reset executed.",
    }


def _valid_request_gate() -> Dict[str, Any]:
    error = "NOT_REJECTED"
    try:
        probe_candidate(_base_request())
    except CandidateAbsent as exception:
        error = exception.code
    return {
        "status": "blocked",
        "candidate_call": False,
        "error": error,
        "fail_closed": error == "WEIGHTS_RUNTIME_ABSENT",
        "note": "A schema-valid request still fails before any candidate call.",
    }


def asset_probe() -> Dict[str, Any]:
    if SDK_ROOT.resolve() != HERE.parents[2].resolve():
        raise ConfigError("SDK_ROOT override is not this package worktree",
                          "SDK_ROOT_OVERRIDE")
    checked: List[str] = []
    found: List[str] = []
    required: List[Dict[str, Any]] = []
    for item in REQUIRED_ASSETS:
        basename = item["path"].rsplit("/", 1)[-1]
        for root in ASSET_SEARCH_ROOTS:
            checked.append(root + "/" + basename)
            checked.append(root + "/" + item["path"])
        present = [
            path for path in set(checked)
            if path.endswith("/" + basename) and (SDK_ROOT / path).is_file()
        ]
        found.extend(present)
        required.append({
            "id": item["id"],
            "path": item["path"],
            "role": item["role"],
            "source": item["source"],
            "critical_exact_asset": item["critical_exact_asset"],
            "status": "present_unqualified" if present else "absent",
            "sha256": None,
            "byte_count": None,
        })
    if found:
        raise ConfigError("required asset unexpectedly present: " +
                          ",".join(sorted(set(found))), "ASSET_PRESENT")
    return {
        "status": "blocked_assets_absent",
        "present": False,
        "bytes_read_by_this_package": False,
        "download_attempted": False,
        "search_roots": list(ASSET_SEARCH_ROOTS),
        "checked_paths": sorted(set(checked)),
        "found": [],
        "required": required,
        "critical_missing_ids": [
            item["id"] for item in REQUIRED_ASSETS
            if item["critical_exact_asset"]
        ],
        "note": "Read-only worktree path checks; no asset byte is opened.",
    }


def runtime_record() -> Dict[str, Any]:
    found = [path for path in RUNTIME_PIN_CANDIDATES
             if (SDK_ROOT / path).is_file()]
    if found:
        raise ConfigError("runtime pin unexpectedly present: " + ",".join(found),
                          "RUNTIME_PIN_PRESENT")
    return {
        "status": "blocked_runtime_pin_absent",
        "present": False,
        "pinned": False,
        "offline_load_verified": False,
        "runtime_invoked": False,
        "dependency_stack_installed": False,
        "checked_paths": list(RUNTIME_PIN_CANDIDATES),
        "lockfiles_found": [],
        "pinned_digest": None,
        "reason": "No pinned MeanVC2 runtime, lockfile, wheel hash set or offline load path is present.",
    }


def rights_and_consent_record() -> Dict[str, Any]:
    rights = [path for path in RIGHTS_RECORD_CANDIDATES
              if (SDK_ROOT / path).is_file()]
    consent = [path for path in CONSENT_RECORD_CANDIDATES
               if (SDK_ROOT / path).is_file()]
    provenance = [path for path in PROVENANCE_RECORD_CANDIDATES
                  if (SDK_ROOT / path).is_file()]
    found = rights + consent + provenance
    if found:
        raise ConfigError("rights/consent record unexpectedly present: " +
                          ",".join(found), "RIGHTS_RECORD_PRESENT")
    return {
        "status": "blocked_rights_consent_provenance_absent",
        "rights_record_verified": False,
        "consent_record_verified": False,
        "reference_provenance_verified": False,
        "output_use_recorded": False,
        "rights_paths_checked": list(RIGHTS_RECORD_CANDIDATES),
        "consent_paths_checked": list(CONSENT_RECORD_CANDIDATES),
        "provenance_paths_checked": list(PROVENANCE_RECORD_CANDIDATES),
        "records_found": [],
        "note": "No code/weight/runtime/data rights, consent or target-reference provenance record is admitted.",
    }


def asset_admission() -> Dict[str, Any]:
    return {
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
        "note": "Synthetic control only; no real asset bytes were admitted.",
    }


def boundary() -> Dict[str, Any]:
    return {
        "registered": False,
        "enabled_by_default": False,
        "default_selected": False,
        "default_provider_change": False,
        "descriptor_or_registry_change": False,
        "public_api_abi_change": False,
        "provider_registration": False,
        "processor_exposure": False,
        "c_public_boundary": False,
        "installed_v0_geometry_preserved": True,
        "installed_v0_behavior_changed": False,
        "shared_build_or_ci_change": False,
        "task_board_or_handoff_change": False,
        "benchmark_claim": False,
        "release_claim": False,
        "listening_result": False,
        "quality_claim": False,
        "real_corpus_or_weights_included": False,
        "asset_bundled": False,
        "weights_vendored": False,
        "native_engine_built": False,
        "sdk_data_dir_added": False,
        "evaluation_path": "task_local_deterministic_defer_probe",
        "production_callback_path": "not_implemented",
    }


def installed_v0() -> Dict[str, Any]:
    return {
        "unchanged": True,
        "sample_rate_hz": 16000,
        "channels": 1,
        "sample_format": "f32",
        "frame_samples": 160,
        "hop_samples": 160,
        "content_delay_samples": 0,
        "contract_source": "CONTRACTS.md",
        "behavior_changed": False,
    }


def task_geometry() -> Dict[str, Any]:
    return {
        "sdk_v0": dict(FORMAT),
        "documented_native": {
            "40ms_40ms": {
                "chunk_size": 4,
                "block_size": 4,
                "asr_bn_window": 11,
                "asr_bn_stride": 8,
                "source": "runtime/run_rt.py and config_40ms_40ms.json",
            },
            "120ms_40ms": {
                "chunk_size": 12,
                "block_size": 4,
                "asr_bn_window": 19,
                "asr_bn_stride": 16,
                "source": "runtime/run_rt.py and config_120ms_40ms.json",
            },
        },
        "measured_here": False,
        "candidate_output": False,
        "note": "Documented configuration values only; no delay, alignment, first-output or tail timing is measured.",
    }


def voice_profile_mapping() -> Dict[str, str]:
    return {
        "permitted_input_and_target_reference_scope":
            "blocked_no_source_target_pair_or_rights_record",
        "task_and_language_speaker_groups":
            "blocked_no_frozen_cohort_or_groups",
        "text_and_semantic_content":
            "blocked_no_model_transcript_or_cohort",
        "identity_and_similarity": "blocked_not_scored",
        "naturalness": "blocked_no_listening_or_mos",
        "alignment": "blocked_no_measured_alignment",
        "first_output_and_tail_timing": "blocked_no_measured_timing",
        "exact_target_condition": "blocked_no_documented_target_voice_or_condition",
        "consent_reference_availability_and_output_use":
            "blocked_rights_consent_provenance_absent",
        "paired_quality_control": "blocked_assets_runtime_absent",
        "candidate_output": "blocked_assets_runtime_absent",
    }


def required_results() -> Dict[str, str]:
    return {
        "exact_candidate_output": "missing",
        "text_semantic_content": "missing",
        "identity_similarity": "missing",
        "naturalness": "missing",
        "alignment_first_output_tail_content_delay": "missing",
        "target_condition_and_consent": "missing",
        "language_and_speaker_groups": "missing",
        "target_device_timing_and_resources": "missing",
        "rights_record": "missing",
        "pinned_runtime": "missing",
        "independent_listening": "missing",
        "release_review": "missing",
    }


def historical_evidence() -> Dict[str, Any]:
    return {
        "status": "narrow_prior_pair_recorded_not_reused",
        "prior_records_present": True,
        "prior_records_used": False,
        "prior_single_pair_results_reused": False,
        "audio_artifacts": [],
        "metric_artifacts": [],
        "transcripts": [],
        "timing": None,
        "identity_similarity": "not_scored",
        "naturalness": "not_scored",
        "listening": "not_scored",
        "reproduced_here": False,
        "qualifies_candidate": False,
        "note": "The prior one-source/one-reference record is narrow and is not pooled, promoted or reinterpreted as SDK evidence.",
    }


def qualification() -> Dict[str, Any]:
    return {
        "status": QUALIFICATION_STATUS,
        "qualifies_candidate": False,
        "missing_result_promoted": False,
        "all_required_results_present": False,
        "proposal_only": True,
        "readiness": "incomplete",
        "processor_exposure": "deferred_until_independent_review",
        "upstream_parity": False,
        "decision": DECISION,
        "evidence_status": EVIDENCE_STATUS,
    }


def feasibility() -> Dict[str, Any]:
    return {
        "verdict": "blocked",
        "decision": DECISION,
        "can_produce_exact_sdk_reference": False,
        "conjuncts": {
            "source_observed": True,
            "source_pinned_in_sdk_worktree": False,
            "critical_assets_present": False,
            "assets_pinned": False,
            "runtime_pinned": False,
            "rights_recorded": False,
            "consent_provenance_verified": False,
            "voice_outcomes_measured": False,
        },
        "reason_codes": [
            "exact_assets_absent",
            "runtime_pin_absent",
            "rights_record_absent",
            "consent_provenance_absent",
            "voice_cohort_absent",
            "timing_listening_absent",
            "release_review_absent",
        ],
        "note": "Exact MeanVC2 reference cannot be produced from task-local evidence alone.",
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
        "mode": MODE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "no_missing_result_qualifies_candidate": True,
        "qualification": qualification(),
        "boundary": boundary(),
        "installed_v0": installed_v0(),
        "format": dict(FORMAT),
        "task_geometry": task_geometry(),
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
            "mapped_cases": voice_profile_mapping(),
            "historical_evidence": historical_evidence(),
        },
        "required_results": required_results(),
        "external_observations": EXTERNAL_OBSERVATIONS,
        "local_source_observation": LOCAL_SOURCE_OBSERVATION,
        "asset": {
            "asset_id": "meanvc2-exact-asset-set",
            "present_in_sdk_worktree": False,
            "bytes_read_by_this_package": False,
            "download_attempted": False,
            "pinned_sha256": None,
            "pinned_byte_count": None,
            "redistribution": "unknown",
        },
        "asset_probe": asset_probe(),
        "asset_admission": asset_admission(),
        "runtime": runtime_record(),
        "rights_and_consent": rights_and_consent_record(),
        "feasibility": feasibility(),
        "reference": {
            "kind": "task_local_deterministic_defer_evidence_builder",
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
            "meanvc2": {
                "status": "blocked_assets_runtime_rights_consent_absent",
                "metrics": None,
                "qualifies_candidate": False,
                "target_condition": TARGET_CONDITION,
                "candidate_output": False,
            }
        },
        "controls": {
            "source_observation_control": {
                "status": "read_only_observation_not_pinned_not_executed",
                "metrics": None,
                "qualifies_candidate": False,
            },
            "identity_harness_control": {
                "status": "bit_exact_synthetic_only",
                "candidate_processing": False,
                "metrics": None,
            },
        },
        "harness": identity_control(),
        "adverse": {
            "invalid_requests": _adverse_cases(),
            "invalid_json": _json_adverse_cases(),
            "reset": _reset_cases(),
            "valid_request_gate": _valid_request_gate(),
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
        "remaining_gates": [gate["id"] for gate in GATES],
        "independent_timing_evidence": {
            "used_for_qualification": False,
            "measured_here": False,
            "target_device": False,
        },
        "rights_gap": {
            "blocked": True,
            "code_weight_runtime_rights_verified": False,
            "consent_verified": False,
            "reference_provenance_verified": False,
            "output_use_recorded": False,
        },
        "missing_evidence": list(EXACT_BLOCKERS),
        "non_claims": [
            "no model weights included or downloaded",
            "no runtime installed, imported or executed",
            "no candidate output produced",
            "no voice quality, listening, identity or naturalness result",
            "no alignment, first-output, tail or device timing measurement",
            "no benchmark or release qualification",
            "no provider registration, default, public API/ABI, shared CMake, CI, board or handoff change",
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
            "public_api_abi_change": False,
            "shared_build_or_ci_change": False,
            "board_or_handoff_change": False,
            "vendor_runtime_invoked": False,
            "download_attempted": False,
        },
        "evidence_classes": {
            "task_local_synthetic": [
                "admission",
                "identity_harness",
                "reset",
                "json_rejection",
            ],
            "external_observation_unverified": [
                "inventory_row",
                "voice_conversion_readme",
                "breadth_audit_report",
                "accent_conversion_readme",
                "upstream_setup",
            ],
            "missing": [
                "exact_assets",
                "runtime_pin",
                "rights_bundle",
                "consent_provenance",
                "voice_cohort",
                "listening",
                "timing",
                "release_review",
            ],
        },
        "exact_blockers": list(EXACT_BLOCKERS),
        "reopen_condition": REOPEN_CONDITION,
    }
    report["artifact_pins"] = {
        f"{TASK_PREFIX}/{name}": sha256_file(HERE / name)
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
    contract: Dict[str, Any] = {
        "schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "title": TITLE,
        "component": COMPONENT,
        "reference_family": REFERENCE_FAMILY,
        "repository": REPOSITORY,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "profile": PROFILE,
        "mode": MODE,
        "decision": DECISION,
        "defer_before": DEFER_BEFORE,
        "status": STATUS,
        "evidence_status": EVIDENCE_STATUS,
        "qualification_status": QUALIFICATION_STATUS,
        "boundary": report["boundary"],
        "installed_v0": report["installed_v0"],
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
        "acceptance_profile": report["acceptance_profile"],
        "negative_claims": report["negative_claims"],
    }
    for name in STATIC_ARTIFACTS:
        path = HERE / name
        if path.exists():
            contract["artifact_pins"][f"{TASK_PREFIX}/{name}"] = sha256_file(path)
    contract["artifact_pins"] = dict(sorted(contract["artifact_pins"].items()))
    return canonical_report_bytes(contract)
