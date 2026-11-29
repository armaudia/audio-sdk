# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
"""Deterministic, stdlib-only feasibility reference for SDK-ZENCASTR-LAUGHTER-DETECTION.

The task requires pinning the exact Zencastr laughter-detection event encoder
and measuring laugh false alarms on speech. This module records that neither
the exact encoder (weights, revision, ONNX graph digest), its rights record,
nor a matched speech/laughter cohort is present. It therefore produces a
DEFER / not_qualified readiness report with explicit blockers and reopen
conditions. No model, runtime or audio is loaded, imported, downloaded or
executed; no detection-quality value is produced.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any, Iterable, Mapping

TASK = "SDK-ZENCASTR-LAUGHTER-DETECTION"
COMPONENT_ID = "zencastr-laughter-detection"
TASK_TITLE = "Zencastr laughter-detection"
CONTRACT_SCHEMA_ID = "audio-sdk/task-evidence-contract/0.2"
REPORT_SCHEMA_ID = "audio-sdk/zencastr-laughter-detection-readiness/0.1"
PROFILE = "rate"
PROFILE_LABEL = "Rate"
MODE = "feasibility"
BASE_COMMIT = "b76f0788c22a613b60f11d2084f9dc979aaccb04"
BRANCH = "swarm/SDK-ZENCASTR-LAUGHTER-DETECTION"
WRITE_SCOPE = "docs/task-evidence/zencastr-laughter-detection/ only"
TASK_PREFIX = "docs/task-evidence/zencastr-laughter-detection/"

STATUS = "incomplete"
DECISION = "DEFER"
QUALIFICATION_STATUS = "not_qualified"
DISPOSITION = (
    "No exact event encoder, encoder rights record, pinned runtime or matched "
    "speech/laughter cohort is staged; laugh false alarms on speech are not "
    "measured. DEFER with exact reopen conditions."
)
PROFILE_NOTE = (
    "Rate acceptance profile applied to a feasibility-mode investigation; no "
    "detection-quality, benchmark, listening or release claim is made."
)

HERE = Path(__file__).resolve().parent
WORKTREE = HERE.parents[2]

BOARD_TASK_ROW = "audio-benchmark-platform/plan/swarm/TASKS.json"
BOARD_ROW_FIELDS = ("id", "title", "component", "mode", "repository", "depends_on")
LINKED_ROW_IDS = (
    TASK,
    "SDK-FND-AUDIT",
    "SDK-FND-EVIDENCE",
    "SDK-FND-PROVIDER",
    "SDK-SURVEY-DET-04",
)

# REUSE-IgnoreStart
LICENSE_TEXT = (
    "SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes\n"
    "SPDX-License-Identifier: Apache-2.0\n"
)
# REUSE-IgnoreEnd

# Workspace-relative read-only documents. Digests are computed from the bytes
# actually present; they ground the source-reported candidate notes only and
# do not grant rights or verify absent weights/audio.
SOURCE_PINS: dict[str, str] = {
    "audio-benchmark-platform/plan/INVENTORY.json":
        "46d09945deb235cdd948eb48f827aa15fc24ddc8c902668810f7718fc00f889c",
    "audio-benchmark-platform/plan/swarm/VERIFICATION.md":
        "3f2631333e4436a6441236a2b21f4d5b45fb3bb3619f600767e22eb957f77910",
    "cpp-library/pipeline-validation/playback-speed-candidates.md":
        "661a471ad50e3335b18fdb6d8664f6fda0534ad37196fb9e3f58ff61c58f34b3",
}

# SDK-worktree-relative boundary documents. These pins prove the installed v0
# surface and shared build/CI were not changed by this task.
BOUNDARY_PINS: dict[str, str] = {
    "CONTRACTS.md":
        "f6fdd18f9d5361ab9592015dce1db9733e18674b15bf0c3f657add1416653c69",
    "REUSE.toml":
        "c6f61bc93dd65da80edd41b69527e401b43a7437a31e8adaf97cc6f4ac9490f8",
    "CMakeLists.txt":
        "af72dba58c79637fb006720aa1a6f9dd3bad3ae1f70520b7151a1f260c659d04",
    "api/include/audio_sdk/provider_v0.h":
        "f168965ade4f342c8a222b15be625551789158891cab24f9ce135a583f2e1766",
    "api/include/audio_sdk/session_v0.h":
        "a81f9c74941b3a2e735f1b8f39f6ca0ea610818fc3c402fa2709c4d118fb0ca1",
    "docs/task-evidence/analysis-events/README.md":
        "a3c65bf53b00288ff10d9c69e64ad93f1e919b74ba9697958cdc5a197b0d6dba",
    "docs/task-evidence/survey-det-04/README.md":
        "a9b004e08b3eb213a2627094f6ba41e912419abc00249325662a1fd7df3fefc8",
}

DOC_ANCHORS: dict[str, tuple[str, ...]] = {
    "audio-benchmark-platform/plan/INVENTORY.json": (
        '"id": "zencastr-laughter-detection"',
        '"plan_note": "Pin exact event encoder and measure laugh false alarms on speech."',
        '"verification_profile": "rate"',
    ),
    "audio-benchmark-platform/plan/swarm/VERIFICATION.md": (
        "| Rate | Measure source/output mapping, duration, pitch, transient audibility and playback buffering.",
        "Include 1×, rate changes, unfamiliar speech, music, silence, rebuffer, drift and the final partial window.",
        "Keep pause or filler decisions tied to source timestamps and measure speech preservation.",
    ),
    "cpp-library/pipeline-validation/playback-speed-candidates.md": (
        "| Laughter, podcast domain | **Zencastr laughter-detection** | MIT | Close-mic conversational speech, ONNX, MIT base encoder | Single-event model; window/hop and real-time cost need measuring |",
        "- No local build or benchmark of pbshift, sherpa-onnx, Vosk, Moonshine, YAMNet, Zencastr laughter, speech-rate-meter or findsylls.",
        "3. **S3 — laughter/noise:** add an audio-event classifier (verify its model licence separately).",
    ),
}

WORKTREE_ANCHORS: dict[str, tuple[str, ...]] = {
    "docs/task-evidence/survey-det-04/README.md": (
        "Considered only: single-event, close-mic conversational, MIT base encoder; window/hop, cost and laugh false alarms on speech unmeasured",
        "Source-reported documentation only; no weights, runtime, annotations, audio, scorer or listening item",
    ),
    "docs/task-evidence/analysis-events/README.md": (
        "Known events require finite values and availability; unknown",
    ),
}

# Candidate asset/runtime/cache paths probed without recursive walks. A probe
# is an existence check only; nothing is imported, downloaded or mounted.
WORKSPACE_ABSENCE_PROBES: tuple[str, ...] = (
    "data/models/zencastr-laughter-detection",
    "data/models/zencastr",
    "data/runs/zencastr-laughter-detection",
    "cpp-library/pipeline-validation/playback-speed/models/zencastr",
    "research/zencastr-laughter-detection",
)
EXTERNAL_ABSENCE_PROBES: tuple[str, ...] = (
    "/private/tmp/zencastr-laughter-detection",
    "/private/tmp/zencastr",
    "/private/tmp/zencastr-laughter-env",
    "/private/tmp/zencastr-laughter-model",
    "~/.cache/huggingface/hub/models--zencastr--laughter-detection",
    "~/.cache/huggingface/hub/models--zencastr--laughter",
)

# Frozen linked-row identity read once from the board at authoring time. Only
# stable fields are projected; mutable status/history is never hashed or
# carried into the package. This makes regeneration independent of the board's
# location and of any mutable board edits after the PR head is cut.
LINKED_ROW_IDENTITY: dict[str, Any] = {
    "linked_rows": [
        {
            "id": "SDK-FND-AUDIT",
            "title": "Public provider intake and asset boundary",
            "component": None,
            "mode": "foundation",
            "repository": "audio-sdk",
            "depends_on": [],
        },
        {
            "id": "SDK-FND-EVIDENCE",
            "title": "Task-matched conformance and reproducible benchmark evidence",
            "component": None,
            "mode": "foundation",
            "repository": "audio-sdk",
            "depends_on": [],
        },
        {
            "id": "SDK-FND-PROVIDER",
            "title": "Provider integration boundaries and build fragments",
            "component": None,
            "mode": "foundation",
            "repository": "audio-sdk",
            "depends_on": ["SDK-FND-AUDIT", "SDK-FND-TIMING"],
        },
        {
            "id": "SDK-SURVEY-DET-04",
            "title": "Review coverage for Sound-event, vocal-event and scene analysis",
            "component": None,
            "mode": "taxonomy",
            "repository": "audio-sdk",
            "depends_on": ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE"],
        },
        {
            "id": TASK,
            "title": TASK_TITLE,
            "component": COMPONENT_ID,
            "mode": MODE,
            "repository": "audio-sdk",
            "depends_on": ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE", "SDK-FND-PROVIDER"],
        },
    ],
    "linked_rows_sha256": "42979c2b38805e1ba3bd7603db227d58df43c77e7ab419f7391df642215874dc",
    "mutable_fields_gate": False,
    "projected_fields": list(BOARD_ROW_FIELDS),
    "board_path": BOARD_TASK_ROW,
    "board_file_pinned": False,
    "frozen_at_authoring": True,
}

CONTEXT_NOTE = (
    "Source pins, worktree boundary pins, document anchors, linked-row identity "
    "and absence probes are recorded constants derived once from the bytes and "
    "files present at authoring time. Regeneration and verification need only "
    "this package; optional rechecks are performed when those original files "
    "are still reachable. No external file is required for byte-identical "
    "reproduction from a clean detached checkout."
)


class ReadinessError(ValueError):
    """Raised when a pin, anchor, probe or disposition rule fails closed."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                digest.update(chunk)
    except OSError as exc:
        raise ReadinessError("cannot hash file: %s" % path) from exc
    return digest.hexdigest()


def canonical_text(document: Mapping[str, Any]) -> str:
    try:
        return json.dumps(
            document, sort_keys=True, separators=(",", ":"),
            ensure_ascii=True, allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise ReadinessError("value is not canonical JSON: %s" % exc) from exc


def canonical_bytes(document: Mapping[str, Any]) -> bytes:
    return (canonical_text(document) + "\n").encode("utf-8")


def _object_digest(document: Mapping[str, Any]) -> str:
    return sha256_bytes(canonical_bytes(document))


def _no_floats(value: Any, path: str = "document") -> None:
    if isinstance(value, float):
        raise ReadinessError("non-integral number at " + path)
    if isinstance(value, dict):
        for key, item in value.items():
            _no_floats(item, path + "." + str(key))
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            _no_floats(item, "%s[%d]" % (path, index))


def _strict_pairs(pairs: Iterable[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if not isinstance(key, str):
            raise ReadinessError("non-string JSON key")
        if key in result:
            raise ReadinessError("duplicate JSON key: " + key)
        result[key] = value
    return result


def _reject_constant(token: str) -> None:
    raise ReadinessError("nonfinite JSON constant is not allowed: " + token)


def read_strict_json_text(text: str) -> dict[str, Any]:
    if not isinstance(text, str):
        raise ReadinessError("JSON text must be str")
    try:
        document = json.loads(
            text, object_pairs_hook=_strict_pairs, parse_constant=_reject_constant
        )
    except (ValueError, TypeError) as exc:
        raise ReadinessError("strict JSON parse failed: %s" % exc) from exc
    if not isinstance(document, dict):
        raise ReadinessError("top-level JSON must be an object")
    _no_floats(document)
    return document


def read_strict_json(path: Path) -> dict[str, Any]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ReadinessError("cannot read JSON: %s" % path) from exc
    return read_strict_json_text(text)


def find_workspace(explicit: str | None = None) -> Path:
    """Locate the enclosing audioml checkout without writing to it."""
    if explicit:
        root = Path(explicit).resolve()
    else:
        env = os.environ.get("AUDIOML_WORKSPACE_ROOT")
        if env:
            root = Path(env).resolve()
        else:
            root = None
            for candidate in [HERE] + list(HERE.parents):
                if ((candidate / "audio-benchmark-platform/plan/INVENTORY.json").is_file()
                        and (candidate / "cpp-library/pipeline-validation/playback-speed-candidates.md").is_file()):
                    root = candidate
                    break
            if root is None:
                raise ReadinessError("workspace root not found; set AUDIOML_WORKSPACE_ROOT")
    if not (root / "audio-benchmark-platform/plan/INVENTORY.json").is_file():
        raise ReadinessError("workspace marker missing: INVENTORY.json")
    return root


def try_find_workspace() -> Path | None:
    """Opt-in recheck lookup from AUDIOML_WORKSPACE_ROOT only.

    Auto-discovery from parent directories is deliberately not used: a clean
    detached checkout must verify with no workspace at any path.
    """
    env = os.environ.get("AUDIOML_WORKSPACE_ROOT")
    if not env:
        return None
    try:
        return find_workspace(env)
    except ReadinessError:
        return None


def _check_pins(root: Path, pins: Mapping[str, str], label: str) -> None:
    for relative, expected in pins.items():
        path = root / relative
        if not path.is_file():
            raise ReadinessError(label + " pin missing: " + relative)
        if sha256_file(path) != expected:
            raise ReadinessError(label + " pin mismatch: " + relative)


def _check_anchors(root: Path, anchors: Mapping[str, tuple[str, ...]], label: str) -> None:
    for relative, needles in anchors.items():
        text = (root / relative).read_text(encoding="utf-8")
        for needle in needles:
            if needle not in text:
                raise ReadinessError(
                    label + " anchor missing: %s :: %s" % (relative, needle)
                )


def board_row_projection(board_path: Path, task: str = TASK) -> dict[str, Any]:
    """Project only stable linked-row identity; status is never projected."""
    board = read_strict_json(board_path)
    rows = board.get("tasks")
    if not isinstance(rows, list):
        raise ReadinessError("board tasks is not a list")
    selected = [row for row in rows if row.get("id") in LINKED_ROW_IDS]
    projection = []
    for row in selected:
        projected = {field: row.get(field) for field in BOARD_ROW_FIELDS}
        projection.append(projected)
    projection.sort(key=lambda row: str(row["id"]))
    return {
        "linked_rows": projection,
        "linked_rows_sha256": _object_digest(projection),
        "mutable_fields_gate": False,
        "projected_fields": list(BOARD_ROW_FIELDS),
        "board_path": BOARD_TASK_ROW,
        "board_file_pinned": False,
    }


def _present(path: Path) -> bool:
    return path.exists() or path.is_symlink()


def _expanded(path: str) -> Path:
    return Path(os.path.expanduser(path))


def absence_probes(workspace: Path) -> list[dict[str, Any]]:
    return [
        {
            "kind": "candidate_encoder_weights_runtime_or_run_path",
            "path": relative,
            "present": _present(workspace / relative),
            "scope": "workspace",
        }
        for relative in WORKSPACE_ABSENCE_PROBES
    ]


def external_absence_probes() -> list[dict[str, Any]]:
    return [
        {
            "kind": "candidate_weight_runtime_or_cache_path",
            "path": raw,
            "present": _present(_expanded(raw)),
            "scope": "external",
        }
        for raw in EXTERNAL_ABSENCE_PROBES
    ]


def recorded_absence() -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Frozen authoring-time absence record; no live probe is needed to build."""
    rows = [
        {
            "kind": "candidate_encoder_weights_runtime_or_run_path",
            "path": relative,
            "present": False,
            "scope": "workspace",
        }
        for relative in WORKSPACE_ABSENCE_PROBES
    ]
    external = [
        {
            "kind": "candidate_weight_runtime_or_cache_path",
            "path": raw,
            "present": False,
            "scope": "external",
        }
        for raw in EXTERNAL_ABSENCE_PROBES
    ]
    return rows, external, absence_summary(rows, external)


def absence_summary(rows: list[dict[str, Any]], external: list[dict[str, Any]]) -> dict[str, Any]:
    all_rows = rows + external
    present = [row["path"] for row in all_rows if row["present"]]
    return {
        "all_probes_absent": not present,
        "present_count": len(present),
        "present_paths": present,
        "probe_count": len(all_rows),
        "workspace_probe_count": len(rows),
        "external_probe_count": len(external),
        "recursive_workspace_walk": False,
        "download_attempted": False,
        "network_used": False,
        "source_or_runtime_imported": False,
        "weights_loaded": False,
        "model_executed": False,
        "audio_read": False,
    }


def documented_context() -> dict[str, Any]:
    return {
        "record": "cpp-library/pipeline-validation/playback-speed-candidates.md line 883",
        "reported_license": "MIT (base encoder claim recorded from the pinned note)",
        "reported_scope": "Close-mic conversational speech; single-event model; ONNX",
        "reported_encoder": "MIT base encoder; no model id, revision, weights digest or graph digest is recorded",
        "unmeasured_in_note": "window/hop and real-time cost",
        "task_plan_note": "Pin exact event encoder and measure laugh false alarms on speech.",
        "inventory_evidence_status": "considered",
        "inventory_verification_profile": "rate",
        "source_reported_only": True,
        "verified_locally": False,
        "note": (
            "The candidate note is documentation only. It does not supply an "
            "exact encoder identity, weights, runtime, audio, laughter labels, "
            "threshold sweep or false-alarm result."
        ),
    }


def exact_models() -> dict[str, Any]:
    return {
        "event_encoder": {
            "documented_name": "Zencastr laughter-detection",
            "documented_base_encoder_claim": "MIT base encoder (source-reported)",
            "exact_encoder_id": None,
            "source_revision": None,
            "weights_sha256": None,
            "weights_byte_count": None,
            "onnx_graph_sha256": None,
            "present": False,
            "loaded": False,
            "executed": False,
        },
        "runtime": {
            "lockfile_sha256": None,
            "python_version": None,
            "offline_load_verified": False,
            "present": False,
            "invoked": False,
        },
        "laughter_labels": {
            "corpus_id": None,
            "annotation_sha256": None,
            "present": False,
        },
        "speech_false_alarm_cohort": {
            "cohort_id": None,
            "audio_sha256": None,
            "present": False,
        },
        "adapter": {
            "registered": False,
            "enabled_by_default": False,
            "present": False,
        },
    }


def required_artifacts() -> list[dict[str, Any]]:
    return [
        {
            "id": "ART-01", "kind": "pinned_candidate_note_and_inventory_row",
            "present": True, "blocked": False, "sha256": None, "revision": None,
            "requirement": "The exact pinned candidate note, inventory row, plan note and Rate verification profile.",
        },
        {
            "id": "ART-02", "kind": "exact_event_encoder_identity",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Exact event encoder id, immutable source revision, weights SHA-256/byte count, ONNX graph digest and per-weight terms.",
        },
        {
            "id": "ART-03", "kind": "encoder_rights_record",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Reviewed MIT/base-encoder and head weights terms with explicit commercial/output-use decision; no vendored bytes.",
        },
        {
            "id": "ART-04", "kind": "pinned_offline_runtime",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Pinned offline runtime/lockfile with deterministic settings and a clean-room load trace; no download or vendoring.",
        },
        {
            "id": "ART-05", "kind": "matched_speech_and_laughter_cohort",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Rights-cleared speech-only negatives and laughter positives with frozen labels, annotators and partitions.",
        },
        {
            "id": "ART-06", "kind": "laugh_false_alarm_measurement",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Frozen scorer producing laugh false alarms on speech with threshold sweep, controls and stratified FN/FP.",
        },
        {
            "id": "ART-07", "kind": "rate_profile_and_timing_evidence",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Rate-profile evidence or reviewed waiver plus paced window/hop/state and target-device timing/resources.",
        },
        {
            "id": "ART-08", "kind": "opt_in_adapter",
            "present": False, "blocked": True, "sha256": None, "revision": None,
            "requirement": "Separate versioned OFF-by-default opt-in SDK adapter with exact descriptor/config, clean-install proof and exact-head review after all prior gates clear.",
        },
    ]


def exact_blockers() -> list[dict[str, Any]]:
    return [
        {
            "id": "BLK-01", "artifact_id": "ART-02", "status": "open",
            "qualifies": False, "linked_gates": ["RG-01"],
            "statement": (
                "The exact Zencastr event encoder is not pinned. The note records "
                "only 'MIT base encoder'; no model id, source revision, weights "
                "digest/byte count or ONNX graph digest is staged."
            ),
            "required_action": (
                "Supply the exact event encoder identity, immutable revision, "
                "weights SHA-256/byte count and ONNX graph digest, with the exact "
                "laughter head version."
            ),
        },
        {
            "id": "BLK-02", "artifact_id": "ART-03", "status": "open",
            "qualifies": False, "linked_gates": ["RG-02"],
            "statement": (
                "No reviewed rights bundle exists for the encoder/head weights "
                "or for any audio/labels used to evaluate them; the note's MIT "
                "claim is source-reported only."
            ),
            "required_action": (
                "Provide per-artifact terms with an independent rights review and "
                "a written commercial/output-use decision; keep research data "
                "outside the SDK artifact."
            ),
        },
        {
            "id": "BLK-03", "artifact_id": "ART-04", "status": "open",
            "qualifies": False, "linked_gates": ["RG-03"],
            "statement": (
                "No pinned offline runtime, lockfile, deterministic settings or "
                "offline load trace is present; no model/runtime was imported or run."
            ),
            "required_action": (
                "Provide exact runtime identities, digests, deterministic settings "
                "and a clean-room offline load trace with no network."
            ),
        },
        {
            "id": "BLK-04", "artifact_id": "ART-05", "status": "open",
            "qualifies": False, "linked_gates": ["RG-04", "RG-05"],
            "statement": (
                "No rights-cleared speech-only negative cohort, laughter-positive "
                "set, annotation set or partition is staged. Laugh false alarms on "
                "speech cannot be computed."
            ),
            "required_action": (
                "Stage a rights-cleared, speaker/session-disjoint cohort with "
                "frozen labels, explicit unknown regions and matched controls."
            ),
        },
        {
            "id": "BLK-05", "artifact_id": "ART-06", "status": "open",
            "qualifies": False, "linked_gates": ["RG-05"],
            "statement": (
                "No laugh-on-speech false-alarm result exists. No threshold sweep, "
                "frozen scorer, finite/adverse rejection or stratified FN/FP was "
                "run; no detection-quality value is claimed."
            ),
            "required_action": (
                "Run the exact encoder offline and produce a frozen-scorer "
                "threshold sweep with false alarms on speech, onset/offset and "
                "stratified FN/FP on the matched cohort."
            ),
        },
        {
            "id": "BLK-06", "artifact_id": "ART-07", "status": "open",
            "qualifies": False, "linked_gates": ["RG-06", "RG-07"],
            "statement": (
                "No Rate-profile evidence exists: source/output mapping, duration, "
                "speech/music/silence coverage, rebuffer/drift, final partial "
                "window, window/hop cadence, lookahead and device timing are all "
                "unmeasured."
            ),
            "required_action": (
                "Supply Rate-profile evidence or a reviewed waiver, plus paced "
                "window/hop/state and target-device availability, memory and "
                "deadline measurements."
            ),
        },
        {
            "id": "BLK-07", "artifact_id": "ART-08", "status": "open",
            "qualifies": False, "linked_gates": ["RG-08"],
            "statement": (
                "No provider/tool/adapter intake exists. Installed v0 geometry, "
                "registry, default, public ABI and shared build/CI remain unchanged."
            ),
            "required_action": (
                "Open a separate versioned OFF-by-default opt-in intake with exact "
                "descriptor/config, clean-install proof and independent exact-head "
                "review after all prior gates clear."
            ),
        },
    ]


def release_gates() -> list[dict[str, Any]]:
    titles = (
        "exact_event_encoder_identity_pinned",
        "encoder_and_data_rights_reviewed",
        "pinned_offline_runtime_and_load",
        "matched_speech_and_laughter_cohort",
        "laugh_false_alarms_on_speech_measured_with_controls",
        "rate_profile_and_paced_timing_coverage",
        "opt_in_adapter_with_off_default",
        "release_approval_defer_remains_in_force",
    )
    reopens = (
        "Pin exact encoder id, revision, weights digest, byte count and ONNX graph digest.",
        "Provide reviewed per-artifact terms and a written commercial/output-use decision.",
        "Provide pinned offline runtime identities, digests, deterministic settings and a load trace.",
        "Stage a rights-cleared, speaker/session-disjoint speech-negative and laughter-positive cohort.",
        "Reproduce the pinned encoder and score laugh false alarms on speech with a frozen scorer, threshold sweep and matched controls.",
        "Supply Rate-profile evidence or a reviewed waiver with paced window/hop/state and device timing/resources.",
        "Open a separate versioned OFF-by-default opt-in adapter with exact descriptor/config and clean-install proof.",
        "Obtain independent exact-head review and explicit release approval after every prior gate is closed.",
    )
    statements = (
        "Only the candidate note and inventory row are pinned; no exact encoder identity exists.",
        "The MIT/base-encoder claim is source-reported; no terms bundle or rights review is staged.",
        "No lockfile, digest, deterministic settings or offline load trace exists.",
        "No audio, labels, unknown regions or partition manifest is staged.",
        "No false-alarm value, threshold sweep, finite scan or stratified FN/FP exists; no quality is claimed.",
        "No source/output mapping, duration, cadence, rebuffer/drift, final window or device timing exists.",
        "No provider, registry, default, public ABI, shared build or CI change was made.",
        "DEFER remains in force; no benchmark or release approval exists.",
    )
    linked = {
        "id": TASK, "title": TASK_TITLE, "component": COMPONENT_ID,
        "mode": MODE, "repository": "audio-sdk",
        "depends_on": ["SDK-FND-AUDIT", "SDK-FND-EVIDENCE", "SDK-FND-PROVIDER"],
    }
    return [
        {
            "id": "RG-%02d" % (index + 1),
            "title": titles[index],
            "status": "blocked",
            "blocked": True,
            "qualifies": False,
            "statement": statements[index],
            "reopen_condition": reopens[index],
            "linked_row": dict(linked),
        }
        for index in range(8)
    ]


RATE_ROWS: tuple[tuple[str, str, str], ...] = (
    ("RATE-01", "Measure source/output mapping and duration.",
     "No encoder/runtime is present; no analysis-only event path maps to source samples."),
    ("RATE-02", "Measure pitch and transient audibility.",
     "No rendered waveform, F0/transient measurement or listening result exists."),
    ("RATE-03", "Measure playback buffering.",
     "No playback chain, queue, fill/flush or buffering measurement exists."),
    ("RATE-04", "Include 1× and rate changes.",
     "No stretcher/runtime or rate-change comparison exists."),
    ("RATE-05", "Include unfamiliar speech, music and silence.",
     "No rights-cleared cohort exists; no speech/music/silence coverage was tested."),
    ("RATE-06", "Include rebuffer, drift and the final partial window.",
     "No stream, rebuffer, clock-drift or final-window behavior was measured."),
    ("RATE-07", "Keep pause or filler decisions tied to source timestamps and measure speech preservation.",
     "A laughter label is advisory only; no timestamp-tied policy or speech-preservation measurement exists."),
    ("RATE-08", "Map output to a reviewed preferred-speed policy.",
     "No preference labels, rate-to-speed policy or acceptability result exists."),
)

QUALITY_ROWS: tuple[tuple[str, str, str], ...] = (
    ("QUAL-01", "laugh_false_alarms_on_speech",
     "No encoder, speech-negative cohort, scorer or threshold sweep exists; value is withheld, not zero."),
    ("QUAL-02", "laughter_detection_precision_recall",
     "No laughter-positive labels or reproduced detections exist."),
    ("QUAL-03", "event_onset_offset_and_boundary_error",
     "No event intervals, collar or annotated boundaries exist."),
    ("QUAL-04", "finite_output_and_adverse_input_rejection",
     "No runtime exists to scan outputs or reject adverse inputs."),
    ("QUAL-05", "matched_controls_and_baselines",
     "Only structural documentation exists; no run, baseline or control result was produced."),
)

TIMING_ROWS: tuple[tuple[str, str, str], ...] = (
    ("TIME-01", "window_hop_and_lookahead_cadence",
     "The pinned note explicitly leaves window/hop unmeasured; no cadence result exists."),
    ("TIME-02", "model_load_and_inference_latency",
     "No model/runtime load or inference p50/p95/RTF was measured."),
    ("TIME-03", "device_deadline_and_callback",
     "No device, pacing, callback deadline or availability measurement exists."),
    ("TIME-04", "cpu_memory_energy",
     "No resource, thermal or energy measurement exists."),
)

NON_CLAIMS: tuple[str, ...] = (
    "No exact event encoder, weights, ONNX graph, runtime or lockfile is present in this package.",
    "No audio, laughter label, speech-negative cohort or annotation file is present.",
    "No Zencastr model, runtime or inference path is imported, downloaded, vendored or executed.",
    "No laugh false-alarm rate, precision/recall, boundary error, listening, device-timing or benchmark result is reproduced.",
    "No provider, registry, descriptor, public ABI, default, shared build or CI change exists.",
    "The source-reported MIT base-encoder note is not a rights basis or a detection-quality claim.",
    "A candidate inventory row and adjacent survey map are scoping leads only, not component evidence.",
)

REQUIRED_RESULTS: tuple[str, ...] = (
    "Exact event encoder identity, revision, weights digest/byte count and ONNX graph digest.",
    "Reviewed per-artifact terms and written commercial/output-use decision.",
    "Pinned offline runtime, digests, deterministic settings and clean-room load trace.",
    "Rights-cleared matched speech-negative and laughter-positive cohort with frozen labels.",
    "Laugh false alarms on speech with frozen scorer, threshold sweep and stratified FN/FP.",
    "Rate-profile evidence or reviewed waiver plus paced window/hop/state and device timing/resources.",
    "Separate OFF-by-default opt-in adapter and independent exact-head review.",
)


def _blocked_rows(rows: tuple[tuple[str, str, str], ...], id_key: str,
                  value_key: str) -> list[dict[str, Any]]:
    result = []
    for identifier, name, evidence in rows:
        result.append({
            "id": identifier,
            value_key: name,
            "status": "blocked",
            "value": None,
            "qualifies": False,
            "evidence": evidence,
        })
    return result


def build_contract() -> dict[str, Any]:
    return {
        "SPDX-FileCopyrightText": "2026 Tsakanyan Hovhannes",
        "SPDX-License-Identifier": "Apache-2.0",
        "schema_id": CONTRACT_SCHEMA_ID,
        "contract_schema_id": CONTRACT_SCHEMA_ID,
        "task": TASK,
        "title": TASK_TITLE,
        "component": COMPONENT_ID,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "mode": MODE,
        "profile": PROFILE,
        "profile_label": PROFILE_LABEL,
        "profile_note": PROFILE_NOTE,
        "write_scope": WRITE_SCOPE,
        "status": STATUS,
        "decision": DECISION,
        "disposition": DISPOSITION,
        "proposal_only": True,
        "qualification_status": QUALIFICATION_STATUS,
        "public_v0_geometry": {
            "changed": False,
            "sample_rate_hz": 16000,
            "channels": 1,
            "sample_format": "float32",
            "frame_samples": 160,
        },
        "source_pins": dict(SOURCE_PINS),
        "boundary_pins": dict(BOUNDARY_PINS),
        "context_note": CONTEXT_NOTE,
        "linked_row_projection": json.loads(json.dumps(LINKED_ROW_IDENTITY)),
        "exact_models": exact_models(),
        "exact_blockers": exact_blockers(),
        "release_gates": release_gates(),
        "rate_profile_requirements": _blocked_rows(RATE_ROWS, "id", "requirement"),
        "quality_outcomes": _blocked_rows(QUALITY_ROWS, "id", "outcome"),
        "required_artifacts": required_artifacts(),
        "required_results": list(REQUIRED_RESULTS),
        "non_claims": list(NON_CLAIMS),
        "scope": {
            "task_local_only": True,
            "real_assets_used": False,
            "model_executed": False,
            "audio_read": False,
            "network_used": False,
            "download_attempted": False,
            "provider_registered": False,
            "registry_or_default_changed": False,
            "public_abi_changed": False,
            "installed_v0_changed": False,
            "shared_build_or_ci_changed": False,
            "board_changed": False,
            "handoff_changed": False,
            "processor_exposed": False,
            "listening_performed": False,
            "device_timing_measured": False,
            "benchmark_run": False,
            "release_claim": False,
            "detection_quality_claim": False,
            "adapter_implemented": False,
        },
        "boundary": {
            "installed_v0_unchanged": True,
            "no_public_api_abi": True,
            "no_provider_registration": True,
            "no_registry_or_default_change": True,
            "no_shared_cmake_or_ci_change": True,
            "no_board_change": True,
            "no_handoff_change": True,
            "no_benchmark_release_or_listening_claim": True,
            "no_detection_quality_claim": True,
            "off_by_default": True,
        },
        "license_sidecars": {
            "contract.json": "contract.json.license",
            "report.json": "report.json.license",
            "report.json.sha256": "report.json.sha256.license",
            "SOURCES.sha256": "SOURCES.sha256.license",
        },
        "reproduction": {
            "all": "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 run.py all",
            "tests": "PYTHONDONTWRITEBYTECODE=1 python3.12 -m unittest -v test_reference.py",
            "verify": "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 verify.py",
        },
    }


def build_report() -> dict[str, Any]:
    """Build from recorded constants only; no external path is required."""
    probes, external, summary = recorded_absence()
    linked = json.loads(json.dumps(LINKED_ROW_IDENTITY))
    models = exact_models()
    gates = release_gates()
    blockers = exact_blockers()
    artifacts = required_artifacts()
    quality = _blocked_rows(QUALITY_ROWS, "id", "outcome")
    rate = _blocked_rows(RATE_ROWS, "id", "requirement")
    timing = _blocked_rows(TIMING_ROWS, "id", "metric")

    report: dict[str, Any] = {
        "schema_id": REPORT_SCHEMA_ID,
        "task": TASK,
        "title": TASK_TITLE,
        "component": COMPONENT_ID,
        "base_commit": BASE_COMMIT,
        "branch": BRANCH,
        "mode": MODE,
        "profile": PROFILE,
        "profile_label": PROFILE_LABEL,
        "profile_note": PROFILE_NOTE,
        "status": STATUS,
        "decision": DECISION,
        "disposition": DISPOSITION,
        "proposal_only": True,
        "qualification_status": QUALIFICATION_STATUS,
        "qualification": {
            "status": QUALIFICATION_STATUS,
            "readiness": "incomplete",
            "qualifies": False,
            "not_qualified": True,
            "exact_encoder_pinned": False,
            "rights_reviewed": False,
            "runtime_present": False,
            "matched_cohort_present": False,
            "laugh_false_alarms_on_speech_measured": False,
            "detection_quality_claim": False,
            "missing_result_promoted": False,
            "all_release_gates_blocked": True,
        },
        "boundary": build_contract()["boundary"],
        "scope": build_contract()["scope"],
        "public_v0_geometry": build_contract()["public_v0_geometry"],
        "documented_context": documented_context(),
        "source_presence": {
            "candidate_note_present": True,
            "inventory_row_present": True,
            "verification_profile_present": True,
            "exact_encoder_present": False,
            "source_reported_claim_only": True,
        },
        "absence_evidence": {
            "workspace_probes": probes,
            "external_probes": external,
            "summary": summary,
            "note": (
                "Existence probes only; no recursive walk, download, import, "
                "audio read or model execution. Absence is recorded as missing, "
                "not as a negative detection result."
            ),
        },
        "exact_models": models,
        "required_artifacts": artifacts,
        "exact_blockers": blockers,
        "gates": gates,
        "rate_profile": rate,
        "quality_outcomes": quality,
        "timing": timing,
        "non_claims": list(NON_CLAIMS),
        "required_results": list(REQUIRED_RESULTS),
        "linked_row_identity": linked,
        "source_pins": dict(SOURCE_PINS),
        "boundary_pins": dict(BOUNDARY_PINS),
        "context_note": CONTEXT_NOTE,
        "contract_sha256": sha256_bytes(canonical_bytes(build_contract())),
        "reproduction": {
            "comparison": "exact SHA-256 over canonical JSON; no tolerance",
            "all": "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 run.py all",
            "tests": "PYTHONDONTWRITEBYTECODE=1 python3.12 -m unittest -v test_reference.py",
            "verify": "PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 python3.12 verify.py",
            "cold_starts": 3,
        },
    }

    # Fail-closed disposition: no gate may be weakened and no result promoted.
    if report["decision"] != DECISION or report["status"] != STATUS:
        raise ReadinessError("decision or status changed")
    if report["qualification_status"] != QUALIFICATION_STATUS:
        raise ReadinessError("qualification changed")
    if len(gates) != 8 or any(gate["status"] != "blocked" or gate["qualifies"] is not False for gate in gates):
        raise ReadinessError("a release gate is not blocked")
    if any(block["status"] != "open" or block["qualifies"] is not False for block in blockers):
        raise ReadinessError("a blocker is not open")
    if any(row["status"] != "blocked" or row["value"] is not None for row in quality + rate + timing):
        raise ReadinessError("a blocked result row carries a value")
    if summary["all_probes_absent"] is not True or summary["present_count"] != 0:
        raise ReadinessError("absence probes are not all absent")
    encoder = models["event_encoder"]
    if (encoder["present"] or encoder["executed"] or encoder["exact_encoder_id"] is not None
            or encoder["weights_sha256"] is not None or encoder["onnx_graph_sha256"] is not None):
        raise ReadinessError("an exact encoder was claimed")
    if (models["runtime"]["present"] or models["runtime"]["invoked"]
            or models["laughter_labels"]["present"]
            or models["speech_false_alarm_cohort"]["present"]):
        raise ReadinessError("an absent model/cohort was claimed present")
    unsupported_scope = (
        "real_assets_used", "model_executed", "audio_read", "network_used",
        "download_attempted", "provider_registered", "registry_or_default_changed",
        "public_abi_changed", "installed_v0_changed", "shared_build_or_ci_changed",
        "board_changed", "handoff_changed", "processor_exposed",
        "listening_performed", "device_timing_measured", "benchmark_run",
        "release_claim", "detection_quality_claim", "adapter_implemented",
    )
    if any(report["scope"][key] is not False for key in unsupported_scope):
        raise ReadinessError("scope claims an unsupported action")
    if report["scope"]["task_local_only"] is not True:
        raise ReadinessError("scope is not task-local")
    if any(value is not True for value in report["boundary"].values()):
        raise ReadinessError("boundary is not closed")
    if report["profile"] != PROFILE or report["mode"] != MODE:
        raise ReadinessError("profile or mode changed")
    if linked["linked_rows_sha256"] != _object_digest(linked["linked_rows"]):
        raise ReadinessError("linked row identity digest mismatch")
    if linked["mutable_fields_gate"] is not False or linked["board_file_pinned"] is not False:
        raise ReadinessError("mutable board state was pinned")
    canonical_bytes(report)
    return report


def validate_contract(contract: Mapping[str, Any]) -> None:
    expected = build_contract()
    if contract != expected:
        raise ReadinessError("contract does not match deterministic build")
    if contract.get("base_commit") != BASE_COMMIT or contract.get("branch") != BRANCH:
        raise ReadinessError("contract identity mismatch")
    if contract.get("decision") != DECISION or contract.get("status") != STATUS:
        raise ReadinessError("contract disposition mismatch")
    if len(contract.get("release_gates", [])) != 8:
        raise ReadinessError("contract gate count is not eight")


def validate_report(report: Mapping[str, Any]) -> None:
    if report != build_report():
        raise ReadinessError("report does not match deterministic build")
    if report.get("task") != TASK or report.get("component") != COMPONENT_ID:
        raise ReadinessError("report identity mismatch")
    if report.get("decision") != DECISION:
        raise ReadinessError("report decision is not DEFER")
    if len(report.get("gates", [])) != 8:
        raise ReadinessError("report gate count is not eight")
