# Acceptance profiles

Use the profile named on the component's [structured inventory record](../INVENTORY.json).
The board adds acceptance checks for foundations and recipes. Start with
deterministic synthetic inputs and exact validity, then run a frozen matched
cohort and the intended execution profile. Before collecting qualification
results, agree on coverage, metric margins, content delay, availability,
resource limits and deadline budget for the intended workload. Keep historical
pilot values labeled with their original scope.

## Profiles by task

| Profile | Required comparisons and evidence |
| --- | --- |
| Analysis | Score timestamped probabilities, event boundaries and detections. Include quiet and active speech, idle noise, known positives and negatives, onset/offset delay and stratified FN/FP. Separate validity from nonspeech. Verify independent state, exact source intervals, availability, dropped/stale events and cross-hop behavior. |
| Enhancement | Run identity/noisy control and an established task-matched baseline. Score paired SI-SDR and STOI where permitted clean references exist. Measure clean-speech preservation, peaks and invalid outputs. For unpaired speech use a separately labeled predictive screen or authorized listening. Report alignment, state, memory and measured content/availability timing for the exact runtime. |
| Room | Freeze render/reference or measured RIRs, channel/rate/hop, excitation, delay, movement, noise and reset schedule. Include echo-only, near-end-only, overlap and no-reference cases. Report echo attenuation, near-end damage, nonfinite failures and alignments, including delayed/missing render. A no-reference suppressor gets its own independent comparison. |
| DSP | Use sweeps, steps, impulses, silence, clean speech and an intelligibility or load-specific control. Measure gain, response, attack/release where applicable, headroom, delay and numerical behavior. Capture state transitions and interacting nonlinear configurations. |
| Restoration | Freeze corruption, metadata and corresponding clean/audio packet baseline. Stratify by degradation, erasure burst and bandwidth. Report discrete concealment/validity, decoded intervals, task-specific quality and bounds on output peaks and timing. |
| Spatial | Record geometry, layout, timestamp calibration, source/target/reference conditions and permissions. Compare localization/activity/extraction with task-matched held-out labels. Report leakage, target damage, channel loss, and changes in room/reference conditions. |
| Rate | Measure source/output mapping, duration, pitch, transient audibility and playback buffering. Include 1×, rate changes, unfamiliar speech, music, silence, rebuffer, drift and the final partial window. Keep pause or filler decisions tied to source timestamps and measure speech preservation. |
| Voice | Freeze permitted input and target references, task and language/speaker groups. Preserve text and semantic content, identity/similarity and naturalness as separate outcomes. Record alignment, first-output/tail timing and the exact target condition. Consent, reference availability and output use are independent gates. |
| Evidence | Pin the scorer, corpus and cohort, aggregation, failed items and controls. Preserve separation between paired, unpaired, synthetic, human and source-reported evidence. Validate one invalid/missing case and one representative valid result through the reported bundle. |
| Tool | Record version, install location and provenance. Verify a clean checkout or extracted package, one typical CLI/API use, caller-owned inputs, malformed inputs and missing optional selections. Separate compile/build evidence, synthetic runtime evidence and measured workload support. |
| External | Document the allowed access and exact candidate or processed data. Separate local runtime, vendor-output scoring and vendor claim. Verify what fallback and disclosure are possible without a licensed runtime, code or asset in the default package. |
| Pipeline | Apply the stage ordering and acceptance in the recipe task. Record control and stage-removed ablations, failure policy, lifetime, end-to-end clock and buffer behavior, asset scope and paced workload. Assess a stage's timing independently of end-to-end availability. |

## Historical evidence to preserve

- The DNS denoising pilot uses 30 paired items. The EARS preservation screen
  uses 743 recordings without separate clean references and reports predicted
  scores. Retain each cohort and scoring protocol independently.
  [DNS pilot](../../../research/noise_suppression_pilot_20261027.md) ·
  [EARS screen](../../../research/voice-enhancement-20261101/agent-dnsmos-ears-743/REPORT.md)
- Three held-out AMI meetings informed the activity-policy replay. A noisy
  synthetic fixture returned 100% false negatives for a frozen cascade.
  Require continuous controls and cross-condition regression for any state
  transition or suppression decision.
  [Runnable component evidence](../../../REALTIME_COMPONENT_CANDIDATES.md) ·
  [Paced chain reruns](../../../research/voice-enhancement-20261101/agent-chain-ami-paced/CLEANLOAD-RERUNS.md)
- Recorded AEC pilots found nonfinite RLS output on near-end-only cases and
  serious double-talk damage in the fixed hybrid. WPE results depended on room
  and matched scoring. Freeze preservation gates alongside attenuation.
  [Recorded AEC research](../../../research/aec_research_20261028.md) ·
  [WPE evidence](../../../research/dereverberation_candidates_20261028.md)
- DPDFNet scheduling, FastEnhancer wrapper/native latency and the adaptive
  playback pre-screen use specific hosts, clips, frame sizes and modes. For
  service claims, collect pacing, backpressure, installed runtime, fill/flush
  and actual delivery under load. For playback, measure the gate and actuator
  independently on the target.
  [Scheduled prototype record](../../../realtime-audio-library/implementation_record.md) ·
  [Pipeline design and evidence](../../../cpp-library/PIPELINE_DESIGN_REPORT.md) ·
  [Playback pre-screen](../../../cpp-library/pipeline-validation/playback-speed/README.md)

## Installed and benchmark checks

Use the [SDK build instructions](../audio-sdk/README.md#build-and-integration)
or [Pro build instructions](../audio-pro/README.md#rights-parity-and-workload).
In audio-bench, follow its development setup with the pinned SDK and run
`scripts/ci.py`. Validate each bundle with `python -m audio_bench validate`.
Use the current submission and publication policy for any hosted entry. Privately
run real-model data on an approved runner using a locked asset, config and
revision. Store resulting validation and rights references for review.

[Bench development](../../audio-bench/README.md#development) ·
[Evidence specification](../../audio-bench/EVIDENCE_SPEC.md) ·
[Corpus policy](../../audio-bench/docs/CORPUS.md) ·
[Submission guide](../../audio-bench/docs/SUBMISSIONS.md)
