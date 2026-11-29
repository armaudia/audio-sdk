# Accent conversion local evaluation

Status: **local runnable-model smoke tests and objective checks complete** on
an Apple M1 Mac (8 GB RAM, Python 3.11.5). Runs were CPU-only because MPS was
unavailable in this PyTorch build. Human listening remains outstanding, and
several candidates could not be run because public task checkpoints are absent
or exceed this machine's remaining storage/runtime budget. The report separates
measured local results from paper claims and blocked candidates.

## What has run

### TokAN

Downloaded the public [TokAN implementation](https://github.com/P1ping/TokAN)
and its Hugging Face inference bundle (ARLM 690 MB, quantizer/flow 393 MB,
HiFT 83 MB). Cached the WavLM-Large encoder (1.2 GB). This repository is
inference-only. Its pipeline is WavLM/VQ → autoregressive token LM →
32-step flow-matching mel decoder → HiFT. It does not implement incremental
streaming, and the CLI currently selects CPU or CUDA, with no MPS option.

The repo leaves Transformers unpinned. Its unconstrained install selected
Transformers 5.22.1, which returned `hidden_states=None` for the customized
WavLM code. Pinning Transformers 4.45.2 fixed that API issue. The current
torchaudio 2.11 loader requires TorchCodec, so
[`run_tokan_compat.py`](run_tokan_compat.py) adapts PCM WAV loading through
SoundFile. Resemblyzer also needs `pkg_resources`; setuptools was pinned to
80.9.0. These are environment compatibility adjustments, not model changes.

Three authors' accent-labeled English utterances were downloaded from the
[TokAN sample repository](https://github.com/P1ping/TokAN-Samples) and run
with the **same source clip as the speaker reference**, so these results
primarily test the model's own accent normalization while retaining that
speaker. Inference used the default beam size and flow steps, CPU, and one
process per utterance. Runtime includes process startup, checkpoint loading,
feature extraction, conversion, and waveform writing. It is not a streaming
latency measurement.

| L1 accent | Utterance | Input → output duration | Runtime | RTF | Whisper tiny WER | Resemblyzer cosine |
|---|---|---:|---:|---:|---:|---:|
| Arabic | ABA a0046 | 4.539 → 3.000 s | 78.89 s | 17.38 | 0.00 vs supplied prompt | 0.838 |
| Hindi | RRBI a0391 | 3.490 → 3.180 s | 63.74 s | 18.26 | 0.00 vs source Whisper transcript | 0.798 |
| Korean | HJK a0103 | 3.042 → 2.760 s | 62.55 s | 20.56 | 0.00 vs source Whisper transcript | 0.874 |

All three generated finite 24 kHz mono WAVs. Whisper tiny produced the same
transcript for source and converted clips in all three cases. For ABA, the
transcript also exactly matches the demo prompt. For RRBI and HJK, the WER
comparison is against the source audio's Whisper transcript, **not** a manual
ground-truth transcript. Speaker cosine is a quick similarity proxy, not a
human identity rating. The accent classifier comparison below is only a proxy;
there has been no blinded listening panel. The current evidence establishes
content retention and local execution, but does not show consistent perceived
accent reduction.

The ABA output lost 34% of source duration with default duration prediction.
The other two outputs were about 9% shorter. Duration behavior therefore needs
to be measured and controlled for any real-time/dubbing use.

Artifacts:

- [`tokan-metrics.json`](results/tokan-metrics.json) — per-utterance ASR,
  duration, and speaker-similarity metrics.
- [`tokan-ABA-a0046.wav`](results/tokan-ABA-a0046.wav),
  [`tokan-RRBI_arctic_a0391.wav`](results/tokan-RRBI_arctic_a0391.wav),
  [`tokan-HJK_arctic_a0103.wav`](results/tokan-HJK_arctic_a0103.wav) — converted audio.
- `results/tokan-*.log` — model output and elapsed wall time.
- [`evaluate_tokan_metrics.py`](evaluate_tokan_metrics.py) — reproducible
  Whisper-tiny, WER, duration, and Resemblyzer comparison.

### Accent-classifier proxy

Ran the [six-class English accent classifier](https://huggingface.co/MilesPurvis/english-accent-classifier)
on source and TokAN output for all three pairs. Its training is primarily
native-speaker Common Voice, and its added Latin class uses only 100 samples;
it does not include Korean-accented English. Treat these predictions as a
directional proxy, not ground truth for the L2-ARCTIC speakers. Only the Arabic
sample's US probability increased materially; the Hindi sample remained low
for US, and the Korean sample's US probability decreased.

| L1 group | Source prediction / P(US) | TokAN prediction / P(US) | Δ P(US) |
|---|---|---|---:|
| Arabic | latin / 0.046 | canada / 0.216 | +0.170 |
| Hindi | indian / 0.029 | latin / 0.038 | +0.009 |
| Korean | canada / 0.306 | canada / 0.255 | −0.051 |

The results do **not** show consistent movement toward General American.
Full class probabilities are in [`accent-classifier.json`](results/accent-classifier.json);
[`evaluate_accent_classifier.py`](evaluate_accent_classifier.py) reproduces the
comparison. A blinded human listening test is still needed to judge whether the
phonetic accent sounds more standard while retaining each speaker.

### Seed-VC Realtime

Ran upstream `real-time-gui.py`'s `custom_infer` on the same Arabic L2-ARCTIC
sample, using that clip as the reference voice. The test emitted a single
240 ms block with 2.2 s left context, 0.2 s right context, and 10 diffusion
steps. The checkpoint bundle and XLS-R-300M encoder were downloaded locally.
This is a streaming voice-conversion path smoke test; it does **not** use the
separate Seed-VC V2 accent-conversion path.

The result loaded and produced a finite, mono 22.05 kHz WAV. Model loading took
254.01 s; conversion of the first block took 22.21 s, or 92.55× real-time.
That block time includes semantic feature extraction (12.20 s) and conversion,
and is not a steady-state benchmark. The output is too short for meaningful
ASR, WER, or speaker-embedding comparison. It demonstrates local execution,
but fails the ≤50–100 ms interactive latency target on the available CPU.

Artifacts:

- [`seedvc-realtime-ABA-a0046-block.wav`](results/seedvc-realtime-ABA-a0046-block.wav)
- [`seedvc-realtime.log`](results/seedvc-realtime.log) — load and block timing
- [`run_seedvc_realtime.py`](run_seedvc_realtime.py) — reproducible one-block
  invocation (CPU timing shim for the upstream CUDA-oriented GUI code)

### MeanVC2

Downloaded the official 40 ms model bundle (80 ms ASR checkpoint: 235 MB,
160 ms ASR checkpoint: 235 MB, 40 ms VC model: 68 MB, Vocos: 32 MB). The
ASR checkpoint loads successfully. End-to-end inference is blocked before
conversion because the repo also requires `preprocess/ckpts/wavlm_large.pt`
and `wavlm_large_finetune.pth` for its WavLM + ECAPA speaker encoder. Its
provided Microsoft WavLM release URL returned HTTP 404, and the separate
fine-tuned checkpoint is linked only as a manual Google Drive download. A
third-party [Hugging Face mirror](https://huggingface.co/theoracleguy/MeanVC2-OpenVox-Quality)
claims to bundle the required checkpoints, but
its file listing does not contain the `wavlm_large.pt` path the code requires;
the mirror also states that there is no blanket license for its mixed-source
files. I did not substitute unverified or differently licensed assets.

The upstream package initializer also imports the training/evaluation stack
for inference. [`run_meanvc2_compat.py`](run_meanvc2_compat.py) bypasses only
that unused eager import to reach the actual speaker-checkpoint loading step;
the inference implementation itself is unchanged. The run then failed with
`FileNotFoundError` for `wavlm_large.pt`, confirming the asset blocker. The
public 40 ms checkpoint was acquired but no converted audio or end-to-end
latency score can be reported. The paper's 80 ms chunk-plus-lookahead figure
is a VC design latency claim, not an accent conversion result. The failed run
is captured in [`meanvc2-40ms-run.log`](results/meanvc2-40ms-run.log).
The mixed evaluation environment also has a dependency metadata conflict:
MeanVC2's `s3prl` requires protobuf ≥4.21, while Seed-VC's
`descript-audiotools` declares protobuf <3.20. Both packages imported under
protobuf 6.33.5, but `pip check` still reports the `descript-audiotools`
constraint; separate model environments are preferable for repeatable setup.

### Vocos decoder

Benchmarked the Vocos JIT decoder bundled with MeanVC2 on a synthetic 1 s
80-bin mel input. On CPU (4 Torch threads), mean across five post-warm-up calls
was 173 ms (RTF 0.175); output was finite and 0.99 s long. This is
decoder-only speed using synthetic features, not a quality test or end-to-end
latency, and it does not support replacing another model's decoder without
retraining or compatibility validation. See
[`benchmark_vocos_cpu.py`](benchmark_vocos_cpu.py) and
[`vocos-cpu-benchmark.json`](results/vocos-cpu-benchmark.json).

### Candidate acquisition and test status

| Candidate | Local status | Why / next evaluation |
|---|---|---|
| **TokAN** | **Downloaded and run on 3 accent groups.** | The most direct open-weight accent-normalization model found so far. Current implementation is an offline AR + iterative decoder, far from a 50–100 ms streaming budget on this Mac. The repository has placeholder paper metadata and no visible license file; resolve provenance/licensing before product use. |
| **MeanVC2** | **Public 40 ms model bundle acquired; inference attempted, blocked by missing WavLM checkpoints.** | Generic zero-shot streaming VC, not accent normalization. Official setup's Microsoft WavLM URL returns 404; separate fine-tuned WavLM/ECAPA file is a manual Google Drive dependency. No audio or full-pipeline latency score. Vocos decoder separately benchmarked above. [Upstream setup](https://github.com/ASLP-lab/MeanVC2/blob/main/initialization.py) |
| **Seed-VC Realtime** | **Streaming path run for one 240 ms block on CPU.** | Generic VC streaming baseline, not the newer accent-aware V2. The model loaded in 254.0 s and the block took 22.21 s to compute (92.55× real-time). It produces audio, but misses the interactive budget by orders of magnitude on this host. This is one first block, not a warmed-up sustained-stream measurement. MPS is unavailable in this Python build, so this does not establish Apple GPU/NPU performance. |
| **RVC** | Source is already present under `research/voice-conversion-eval-20261101/repos/rvc`; **not run**. | A target-voice conversion baseline, not a pretrained source-accent → target-accent system. A valid accent experiment would require training on consented target-accent speaker data and separating accent from timbre. |
| **QuickVC / ContentVec** | **Not tested as standalone systems.** | Generic VC architecture/content encoder components, not a ready-made accent conversion model. An encoder alone cannot produce converted speech. No accent-target checkpoint available in this evaluation. |
| **HuBERT / WavLM encoders** | **WavLM-Large is used by TokAN; not tested as standalone models.** | Content encoders, not accent converters. TokAN's complete-pipeline CPU measurements are the relevant local evidence; encoder INT8/mobile performance was not measured. |
| **AccentCL** | **Not run.** | Official 7-class accent classifier; each checkpoint is about 2.56 GB and it also requires Whisper-Large-v3. Not practical to download and run on this 8 GB / low-free-disk host. [Official repository](https://github.com/PSI-TAMU/AccentCL) |
| **YourTTS / VITS streaming adaptations** | **Not run.** | Generic speech synthesis/voice cloning; no official sub-100 ms streaming audio-to-audio accent conversion checkpoint was identified. |
| **Vocos** | **MeanVC2-bundled JIT decoder run on a synthetic 1 s mel input.** | CPU mean 173 ms per 0.99 s output (RTF 0.175), decoder-only. No quality assessment; not a drop-in replacement for another model's decoder. |
| **MS-iSTFT-Generator** | **Not run.** | Vocoder component only; no compatible accent-converter acoustic model/checkpoint was identified for an end-to-end local run. |
| **Micro-HiFi-GAN** | **Not run.** | Vocoder component only; pruning/causal claims do not establish end-to-end accent conversion latency. No compatible checkpoint acquired. |
| **FreGAN / UnivNet** | **Not run.** | General vocoder families, not accent-conversion systems. No task-compatible acoustic model/checkpoint pair acquired. |
| **Streaming non-autoregressive Accent Conversion** | Paper/demo inspected; no public runnable checkpoint or implementation located. | The paper reports about 0.8 s latency and says it remains to be reduced. Use as a research-quality comparison, not a sub-100 ms deployment candidate. [Paper](https://arxiv.org/abs/2506.16580) |
| **Convert and Speak** | Paper/demo inspected; no runnable local checkpoint found. | Strong accent-conversion research comparison with an autoregressive generation component; not a strict low-latency candidate. [Paper/demo](https://convert-and-speak.github.io/demo/) |
| **PSDN zero-shot AC** | Paper and samples inspected; no official runnable checkpoint/repo located. | Relevant reference-free, unseen-speaker method, but currently not install-and-run. [Interspeech paper](https://www.isca-archive.org/interspeech_2023/jia23_interspeech.html) |
| **Voice-Preserving Zero-Shot Multiple Accent Conversion** | Paper inspected; no official weights/repo located. | Research comparison only. [Paper](https://arxiv.org/abs/2211.13282) |
| **PPG foreign-accent conversion** | Official code found, but no pretrained system suitable for an out-of-box test. | Older trainable baseline; code is available at [fac-via-ppg](https://github.com/guanlongzhao/fac-via-ppg). |
| **AccentBox / GenAID** | Code/demo inspected; no inference weights downloaded. | Accent-controlled TTS and accent embeddings rather than real-time audio-to-audio conversion. Useful if the product scope expands to synthesis. [Code](https://github.com/jzmzhong/GenAID/) |
| **StreamVC** | Paper and unofficial code inspected; no trained checkpoint in the unofficial repo and paper-style streaming inference is incomplete. | Cannot run as a pretrained model. [Unofficial implementation](https://github.com/yuval-reshef/StreamVC) |
| **DualVC 3** | Paper/demo inspected; no official runnable checkpoint found. | Streaming generic VC, not dedicated accent normalization. [Paper/demo](https://arxiv.org/abs/2406.07846) |
| **Krisp Accent Conversion** | SDK docs inspected; closed/proprietary model, not locally downloadable. | Product benchmark only. Krisp documents roughly 180 ms, above the target. [SDK docs](https://sdk-docs.krisp.ai/docs/accent-conversion) |
| **Sanas Accent Translation** | Product docs inspected; closed/proprietary model, not locally downloadable. | Product benchmark only; comparable latency and weights are not public. [Model docs](https://help.sanas.ai/portalv3/docs/ai-models-accent-translation) |

## Data and repeatability notes

The sample audio comes from the authors' TokAN demo sample set, using
L2-ARCTIC speakers. L2-ARCTIC is a non-native English research corpus, and the
official corpus terms are CC BY-NC 4.0; keep this test data in noncommercial
research use unless the owners grant other rights. The corpus includes six L1
backgrounds, but these three clips are only a small smoke/evaluation slice.
See the [official corpus documentation](https://psi.engr.tamu.edu/l2-arctic-corpus-docs/).

## Remaining validation

1. Run a blinded listening comparison on source and output clips, plus manual
   transcript verification. Accent classifier results are only a proxy and do
   not support a conclusion for the Korean group.
2. Repeat latency evaluation on a supported accelerator and over a sustained
   stream. This run measured CPU behavior only; the Python build reported MPS
   unavailable.

## Disk cleanup

After the runs, removed the 1.4 GB evaluation virtualenv, 4.0 GB Hugging Face
model cache, 1.1 GB TokAN checkpoint directory, and downloaded MeanVC2 weights.
Kept this report, scripts, source checkouts, 724 KB of sample audio, metrics,
logs, and generated WAVs. Re-running inference requires recreating the
environment and downloading the model checkpoints again; the saved results
remain available without them.
