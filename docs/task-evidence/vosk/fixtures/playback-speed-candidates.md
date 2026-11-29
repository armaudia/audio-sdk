# Real-time playback-speed control — candidate list

**Prepared:** 2026-11-04  
**Scope:** real-time playback speed (time-scale modification, TSM) and rate-factor providers that can feed a TSM stage.  
**Constraint:** every candidate must be usable in a commercial product, or its commercial condition must be stated explicitly.  
**Status:** research note, not a benchmark report. Numbers marked `[local]` come from this repository's earlier experiments; numbers marked `[vendor]` come from the vendor's own documentation; everything else is an engineering estimate and is labelled as such.

This file lives in `pipeline-validation/`, which is git-ignored. It does not change the library or its frozen v1 C ABI.

---

## 0. Short answer

| Need | Start with | Why |
|---|---|---|
| Drop-in stretcher, already measured locally, variable rate | **Bungee Basic** (MPL-2.0) | Local step/ramp runs, 100 ms blocks, ~1% CPU RTF, first output after 100 ms of input `[local]`. Per-grain rate control. |
| Drop-in stretcher, permissive licence | **Signalsmith Stretch** (MIT) | Header-only C++11, no copyleft, real-time, pitch/time independent, documented latency split. Best licence/effort ratio. |
| Light conventional baseline | **SoundTouch** (LGPL-2.1 or commercial) | ~100 ms upstream latency `[vendor]`, lowest local CPU `[local]`, built-in BPM detector. LGPL obligations must be handled. |
| Speech only, large speed-ups | **Sonic** (Apache-2.0) | PICOLA/AMDF, designed for speech, speed up to 6× and beyond `[vendor]`, tiny C API. |
| Best-quality comparator / willing to pay | **Rubber Band** (GPL-2.0 or commercial) or **zplane elastique** (commercial) | Rubber Band is GPL by default; zplane is a paid SDK used by DAWs. |
| Implement it ourselves | **WSOLA** first, then **phase vocoder + phase locking + transient handling** | SoX and FFmpeg contain readable LGPL WSOLA references; the papers are old and the core patents have expired. |
| Get a rate factor from music | **librosa** for prototyping; **BeatNet** (CC-BY-4.0) for online; **Beat This!** (MIT) for file-level | Licences checked; madmom models are non-commercial; Essentia/aubio are copyleft. |
| Get a rate factor from speech | **sherpa-onnx** token timestamps (words/min) or a Mermelstein-style syllable-envelope estimator; **speech-rate-meter** (MIT) as a C++ reference | ASR timestamps are the robust route; the envelope method avoids a model and is easy to implement. |
| Semantic-aware adaptive rate (slow fast meaningful speech, repay on fillers/silence) | **sherpa-onnx** content gate + **Bungee/pbshift** actuator + **D1 offline / D2 receding-horizon** planner | See §14 for the shortlist. The §8.6 debt controller reads on US20260075269A1; use the D1/D2 variants in §14.6.2 instead. |

**Most important architectural finding:** the current `Stage` contract is one-in/one-out with an identical frame count (`src/core/stage.hpp`). A time stretcher produces a different number of output frames per input block. It therefore **cannot be a `Stage`** and must not be added to the current enhancer chain. Put it in a separate buffered playback module with its own FIFO, as `PIPELINE_DESIGN_REPORT.md` already recommends.

---

## 1. Definitions and factor semantics

Playback rate `r`:

- `r = 1.0` — original speed.
- `r > 1` — faster, shorter output.
- `r < 1` — slower, longer output.
- Output frames per input frame = `1 / r`.
- Time ratio used by some libraries = `r` (Rubber Band `timeRatio`, Bungee `speed`), while SoundTouch `tempo` is also `r`.
- "Stretch factor" is sometimes defined as `1 / r`; check every API before integrating.

Two different operations:

1. **Time-scale modification (TSM)** — change duration, keep pitch. This is what "playback speed" normally means for speech/video.
2. **Varispeed / resampling** — change duration *and* pitch, like a tape machine. Much cheaper, but changes voice pitch and formants. Only acceptable if the product explicitly wants that effect.

The candidates below are TSM unless marked "varispeed only".

---

## 2. Comparison matrix

Legend: **RT** = real-time capable; **Rate** = can change rate while running; **Lat.** = reported or locally measured algorithmic/stream latency, not device round-trip; **Effort** = integration effort for this repository.

### 2.1 Stretchers

| Candidate | Type / algorithm | Licence | Commercial use | RT | Rate | Lat. | Effort | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Bungee Basic** | Phase vocoder, granular + stream API | MPL-2.0 | Yes; file-level copyleft only | Yes | Yes, per grain | ~147 ms reported internal `[local]`; 100 ms first output `[local]` | Low (CMake, C++20) | **Primary prototype** |
| **pbshift** | Multi-resolution spectral + pitch-synchronous voice path (vendors Signalsmith for extremes) | MIT | Yes | Yes | Yes, automatable while streaming | Vendor: 56–64 ms Live / 99–128 ms Studio-RT at 48 kHz `[vendor]` | Low–medium (C++17 static lib) | **P0 challenger, unproven** (pre-1.0, 2 stars) |
| **Signalsmith Stretch** | Spectral, ADC22 approach; formant options | MIT | Yes | Yes | Yes, via buffer sizes / automation | `inputLatency()` + `outputLatency()`, config dependent | Low (header-only) | **Primary alternative** |
| **SoundTouch** | WSOLA-like time domain | LGPL-2.1; commercial licence available | Yes with LGPL compliance, or paid | Yes | Yes (`setTempo`) | ~100 ms streaming I/O `[vendor]`; 200 ms first output `[local]` | Low | **Baseline + BPM** |
| **Sonic** | PICOLA + AMDF pitch periods | Apache-2.0 | Yes, patent grant | Yes | Yes (`setSpeed`) | Not specified; short internal buffer | Low (C API) | **Speech-only option** |
| **Rubber Band** | Phase vocoder, R2/R3 engines | GPL-2.0+ or commercial | GPL is not usable closed-source; pay for commercial | Yes | Yes (`setTimeRatio`) | Real-time mode has documented start delay | Medium | **Quality comparator only** |
| **SBSMS** | Subband sinusoidal modelling | GPL-2.0 | No for closed source | Yes | Yes | Not verified | High | **Excluded** |
| **zplane elastique** | Commercial phase vocoder family | Commercial SDK | Yes, paid | Yes | Yes | Vendor-specific | Medium (SDK, NDA) | **Paid premium option** |
| **Zynaptiq ZTX** | Wavelet-based, commercial SDK | Commercial / free LE contract | Yes; LE free-to-use with a signed SLA | Yes | Yes on STUDIO/PRO; **no** on LE | Vendor-specific | Medium (SDK) | **Paid premium option** |
| **Bungee Pro** | Commercial Bungee upgrade | Commercial | Yes, paid | Yes | Yes | Similar to Basic | Low if Basic is integrated | **Upgrade path** |
| **IRCAM SuperVP** | Extended phase vocoder, transient preservation | Commercial / IRCAM Forum | Yes via agreement | Yes | Yes | Not verified | High (contact, agreement) | **Research/premium option** |
| **FFmpeg `atempo`** | WSOLA | LGPL-2.1 | Yes with LGPL compliance | Yes (filter) | Yes (runtime command) | Window-dependent, ~20–80 ms design estimate | Medium (libavfilter) | **Reference / offline** |
| **SoX `tempo`** | WSOLA | LGPL-2.1 (`libsox`) | Yes with LGPL compliance | Yes | Yes | Segment/search/overlap, ~20–80 ms estimate | Medium | **Reference / offline** |
| **Superpowered** | Commercial SDK | Commercial | Yes, but product is sunsetting | Yes | Yes | Vendor-specific | High (migration risk) | **Do not adopt** |
| **libsamplerate / libsoxr / Speex resampler** | Varispeed only (resampling) | BSD-2 / LGPL-2.1 / BSD-3 | Yes (LGPL caveat for soxr) | Yes | Yes | Very low | Very low | **Cheap fallback if pitch shift is acceptable** |

### 2.2 Platform APIs

| Platform | API | Licence | Commercial use | Notes |
|---|---|---|---|---|
| Apple | `AVAudioUnitTimePitch` (`rate`, `pitch`, `overlap`) | OS platform | Yes, part of the OS | Easiest on iOS/macOS; source is not available; behaviour can change between OS versions. |
| Android | Media3 `SonicAudioProcessor` (Java port of Sonic) | Apache-2.0 | Yes | Apache-2.0 source; useful as a reference and as the platform-native path. |
| Android | `AudioTrack.setPlaybackParams(PlaybackParams)` | OS platform | Yes | Speed/pitch on the platform audio path; API 23+. |
| Web | `AudioBufferSourceNode.playbackRate` + `preservesPitch` | Browser platform | Yes | Quality and pitch-preservation algorithm are browser-dependent. |

### 2.3 Factor providers (tempo / speech rate)

| Candidate | What it returns | Licence | Commercial use | Online? | Notes |
|---|---|---|---|---|---|
| UI / container rate | factor directly | n/a | Yes | n/a | Always available; no estimation error. |
| **SoundTouch `BPMDetect`** | BPM | LGPL-2.1 / commercial | Yes with LGPL or paid | Yes | Already in the SoundTouch dependency; music-oriented. |
| **librosa** `beat_track` / `tempo` | BPM, beat times | ISC | Yes | No (file/window) | Best prototyping reference; DP beat tracking (Ellis 2007). |
| **madmom** | BPM, beats, downbeats | Source BSD; **models CC BY-NC-SA 4.0** | **No** with shipped models | Some models | Code is permissive, but pretrained models are non-commercial. Contact JKU. |
| **Essentia** | BPM, beats, rhythm | **AGPL-3.0** | **No** for closed source | Some | Strong copyleft, including network use. |
| **aubio** | tempo, beats, onsets | **GPL-3.0** | **No** for closed source | Yes | Good code, unusable in a proprietary product without relicensing. |
| **BeatNet** | beats, downbeats, tempo, meter | **CC-BY-4.0** | Yes with attribution | Yes, real-time/online modes | CRNN + particle filter; 22.05 kHz input. |
| **Beat This!** | beats, downbeats | **MIT** (code and weights) | Yes | File-level inference; no streaming API documented | Very accurate; 8.1 MB small model, 78 MB main model. |
| Syllable-nuclei speech rate | syllables/s | Algorithm reimplementable; original Praat script is GPL | Yes if reimplemented | Yes | de Jong & Wempe 2009 method; needs tuning per language. |
| ASR word timestamps | words/min | Depends on ASR | Depends | Yes | Most robust speech-rate proxy when an ASR path already exists. |
| Buffer-occupancy controller | factor | n/a | Yes | Yes | Not an estimator: a control law for catch-up/slow-down. |

---

## 3. Production libraries — candidate cards

### 3.1 Signalsmith Stretch

- **Links:** <https://github.com/Signalsmith-Audio/signalsmith-stretch> · project page <https://signalsmith-audio.co.uk/code/stretch/> · licence <https://github.com/Signalsmith-Audio/signalsmith-stretch/blob/main/LICENSE.txt>
- **What it is:** C++11, header-only pitch/time library. The README says it uses the final approach from the ADC22 talk "Four Ways To Write A Pitch-Shifter"; time-stretching is described as sounding best between 0.75× and 1.5×.
- **Licence:** MIT. Commercial use is permitted; keep the copyright and permission notice. It depends on Signalsmith Linear for FFTs (also permissive); optional Accelerate/IPP/PFFFT backends have their own terms.
- **Real-time:** designed for it. `presetDefault()` / `presetCheaper()` set block/interval sizes. The README exposes `inputLatency()` and `outputLatency()` and recommends feeding automation from the current processing time.
- **How stretching works:** you pass differently sized input and output blocks to `process()`; the library does not have a `setRate()` that owns a sample clock. The caller must keep the long-term ratio exact.
- **Integration sketch:**

```cpp
#include "signalsmith-stretch.h"

signalsmith::stretch::SignalsmithStretch<float> stretch;
stretch.presetDefault(channels, sample_rate);   // or presetCheaper()
stretch.reset();

// per block: input_frames available, want output_frames
int out = stretch.process(input_ptrs, input_frames, output_ptrs, output_frames);
// long-term rate: output_frames / input_frames == 1 / rate
```

- **Rate automation:** pass rate values from the processing time, not from "now"; the README explicitly warns about `inputLatency()`/`outputLatency()`. Smooth rate changes over at least a few blocks.
- **Flush/seek:** `seek()` for pre-roll, `flush()` for end-of-stream. Add `inputLatency()` of silence at the end of a fixed-length render.
- **Limits:** the header is C++11 and should compile in this C++20 project, but it has not been built here yet. No copyleft. No built-in BPM/rate estimator. Extremes (0.5×/2.5×) are outside the vendor's "best" range and need listening/ASR checks.
- **Test plan:** rate accuracy, first-output latency, rate-step click, 0.75/1.0/1.25/1.5×, mono/stereo, 16/48 kHz, reset/flush, denormals/NaN.
- **Verdict:** best licence/effort candidate for a first integration; compare directly against Bungee on the same clips.
- **Evidence status:** licence and API verified from the upstream README and LICENSE on 2026-11-04; no local performance run yet.

### 3.2 Bungee Basic

- **Links:** <https://github.com/bungee-audio-stretch/bungee> · demos/comparisons <https://bungee.parabolaresearch.com/>
- **What it is:** C++ phase-vocoder stretcher with a low-level granular API and a simplified `Stream` API. Supports continually changing speed and pitch, including zero and negative speed in granular mode.
- **Licence:** MPL-2.0. Commercial use is allowed; MPL is file-level copyleft, so modifications to Bungee's own files must be published under MPL, while the larger work (this library) can stay MIT. Keep the source available and do not relicense Bungee files.
- **Real-time:** yes. About 100 grains/second. `Stream` is forward-only; granular mode allows seeking, reverse and scrub.
- **Local evidence `[local]`:** with 100 ms input blocks paced against a monotonic clock, step and ramp profiles at 0.8/1.0/1.25× measured process-CPU RTF 0.00973–0.00984, block p95 1.208–1.218 ms, max 1.288 ms, zero blocks over 100 ms. First output followed 100 ms of consumed input. Bungee reports ~147 ms internal stream latency in the earlier run. Outputs matched the tight-loop run byte-for-byte. This is a scheduler smoke on an Apple Silicon Mac, not a device or listener test.
- **Integration sketch (Stream API, from the upstream README):**

```cpp
#include <bungee/Stream.h>

Bungee::Stretcher<Bungee::Basic> stretcher({input_rate, output_rate}, channels);
Bungee::Stream<Bungee::Basic> stream(stretcher, max_input_frames, channels);

const double rate = 1.25;                       // faster
const double ideal_out = input_frames * output_rate / (rate * input_rate);
const int actual_out =
    stream.process(input_ptrs.data(), output_ptrs.data(), input_frames, ideal_out, pitch);
```

- **Rate semantics:** `request.speed = 0.75` means 75% speed (slower). In the Stream API the desired speed is expressed by `outputFrameCountIdeal`.
- **Limits:** `Stream` is forward-only. It expects float samples in [-1, 1] and performs no clipping; NaN/Inf can destroy output. Granular mode is more flexible but more integration work. Eigen and PFFFT are dependencies.
- **Test plan:** same matrix as Signalsmith, plus negative/zero speed only if granular mode is used. Check long-term duration drift with a fractional output accumulator.
- **Verdict:** already the local rate-varying prototype; keep it as the reference implementation. Bungee Pro is the paid upgrade if quality is insufficient.
- **Evidence status:** licence/API verified; local timing measured; no device-qualified latency or listening score.

### 3.3 SoundTouch

- **Links:** <https://www.surina.net/soundtouch/> · source <https://codeberg.org/soundtouch/soundtouch> · licence <https://www.surina.net/soundtouch/license.html>
- **What it is:** long-standing C++ tempo/pitch/rate library, WSOLA-like time-domain processing, plus `BPMDetect` for music tempo.
- **Licence:** LGPL-2.1; the vendor also offers an unrestricted royalty-free commercial licence on request. LGPL means: dynamic link, keep the licence and notices, allow the user to relink against a modified SoundTouch. Static linking in a mobile app needs the commercial licence or a relinkable object-file arrangement.
- **Real-time:** yes. The vendor states maximum input/output stream latency ~100 ms. Local `[local]`: first output followed 200 ms of consumed input, process-CPU RTF 0.00147–0.00149 on 100 ms blocks, block p95 0.194–0.225 ms.
- **API:** `SoundTouch` class: `setSampleRate`, `setChannels`, `setTempo`, `setPitch`, `setRate`, `putSamples`, `receiveSamples`, `flush`. `BPMDetect` class: feed samples, `getBpm()`.
- **Rate semantics:** `setTempo(1.25)` = 1.25× faster, pitch preserved; `setRate(1.25)` = faster *and* higher pitch.
- **Limits:** rate steps produced a large boundary-jump proxy in the local test (2.83× the clip-wide p99, median of 3 on one crop), so ramp rate changes rather than stepping them. That proxy is a failure locator on one clip, not a perceptual score. Upstream latency is high for interactive calls; keep this on the buffered playback path. LGPL is a distribution constraint, not a technical one.
- **Test plan:** rate accuracy, step vs ramp, BPM accuracy on music, 16/44.1/48 kHz, static vs dynamic linking audit.
- **Verdict:** lowest local CPU and a useful baseline; avoid in the core unless LGPL compliance is acceptable, or buy the commercial licence.
- **Evidence status:** licence/latency verified from vendor; local timing measured.

### 3.4 Sonic

- **Links:** <https://github.com/waywardgeek/sonic> · header <https://github.com/waywardgeek/sonic/blob/master/sonic.h>
- **What it is:** small C library for speech speed/pitch/rate. Uses PICOLA for factors below 2× and a pitch-period (AMDF) method for large speed-ups; the header says speed factors as high as 6× are possible.
- **Licence:** Apache-2.0. Commercial use allowed, including the patent grant. Keep NOTICE/attribution.
- **Real-time:** yes; streaming C API with internal buffering. Header clamps speed/rate to 0.05–20.0 and expects 1–32 channels.
- **API:**

```c
sonicStream s = sonicCreateStream(16000, 1);
sonicSetSpeed(s, 1.5f);                 // 1.5x faster, pitch preserved
sonicWriteFloatToStream(s, in, n);
int got = sonicReadFloatFromStream(s, out, max_out);
sonicFlushStream(s);
sonicDestroyStream(s);
```

- **Limits:** speech-oriented. Music and polyphonic material are not its target; quality at large factors is explicitly speech-focused. No built-in rate estimator. Internal buffering means latency is not directly exposed; measure it.
- **Test plan:** speech 0.5–4×, first-output latency, WER proxy, music as a negative control, 8/16/48 kHz, mono/stereo.
- **Verdict:** strong candidate if the product is speech-only and wants very high speed factors with a permissive licence.
- **Evidence status:** licence/API verified from upstream header; no local run yet.

### 3.5 Rubber Band

- **Links:** <https://www.breakfastquay.com/rubberband/> · licence <https://www.breakfastquay.com/rubberband/license.html> · repo <https://github.com/breakfastquay/rubberband>
- **What it is:** high-quality phase-vocoder stretcher with R2 (finer) and R3 (faster) engines, real-time and offline APIs, pitch and formant controls.
- **Licence:** GPL-2.0-or-later **or** a paid commercial licence. The vendor's page states that GPL use requires the whole application to be free software and that some distribution channels (for example the App Store) are incompatible with GPL. Closed-source use therefore requires the commercial licence.
- **Real-time:** `RubberBandStretcher` with `OptionProcessRealTime`, `setTimeRatio`, `setPitchScale`, `setMaxProcessSize`, `process`, `retrieve`.
- **Local evidence `[local]`:** offline R3 was the slowest of the four tested engines (median RTF 0.0294–0.0541), RSS ~7.9–8.1 MiB. In the real-time dynamic-rate run, the step profile ended +149.1 ms long with a 1.78× boundary-jump proxy and the ramp +153.8 ms with 1.55×. Constant-rate real-time controls also overran by 108–156 ms, so this points at the minimal harness's output-queue/end-padding policy, not proven engine drift. The local build needed a `<stddef.h>` include under AppleClang 21.
- **Limits:** licence is the main blocker. The real-time API has a start delay that must be trimmed, and this minimal harness also overran at constant rates, so an exact output-queue/end-padding policy still needs to be built and tested.
- **Verdict:** keep as the quality comparator after a commercial licence is obtained; do not ship the GPL build.
- **Evidence status:** licence verified from vendor; local offline and dynamic-rate measurements.

### 3.6 SBSMS (libsbsms)

- **Links:** <https://github.com/claytonotey/libsbsms>
- **What it is:** subband sinusoidal modelling synthesis; high-quality, offline-style stretching with separate tonal and transient handling.
- **Licence:** GPL-2.0 (verified via GitHub licence metadata). Not usable in a closed-source product without a separate licence from the author.
- **Verdict:** excluded. Keep only as an offline quality reference if a GPL tool is acceptable in the lab.
- **Evidence status:** licence verified; no local run.

### 3.7 zplane elastique

- **Links:** <https://licensing.zplane.de/technology/elastique> · licensing <https://licensing.zplane.de/>
- **What it is:** commercial family of time-stretch/pitch-shift engines (ELASTIQUE PRO, EFFICIENT, TUNE). Vendor states all three run in real time; PRO targets studio/broadcast quality with transient preservation and inter-channel phase coherence, 32–384 kHz.
- **Licence:** commercial SDK; terms via zplane licensing, typically NDA and per-product fee. No public source.
- **Commercial use:** yes, under the negotiated licence.
- **Limits:** cost, procurement time, closed source, platform binaries. Requires an SDK integration and licence-key handling.
- **When to use:** if Bungee/Signalsmith quality is insufficient for music or premium playback, and the budget supports a paid engine.
- **Evidence status:** product and real-time claims verified from the vendor page on 2026-11-04; pricing and terms not verified.

### 3.8 Bungee Pro

- **Links:** described in the Bungee README (same repository link).
- **What it is:** commercial upgrade to Bungee Basic with proprietary algorithms, claimed sharper transients/timbre, SIMD optimisations (NEON, x86-64, WASM), professional support.
- **Licence:** commercial.
- **When to use:** if Basic is already integrated and quality at 0.5–0.75× or 1.5–2.5× is the limiting factor.
- **Evidence status:** vendor claims only; no local evaluation.

### 3.9 IRCAM SuperVP

- **Links:** <http://anasynth.ircam.fr/home/english/software/supervp> · IRCAM Forum TS2 page <https://forum.ircam.fr/projects/detail/ts2/>
- **What it is:** extended phase vocoder with transient preservation, pitch shifting with/without envelope preservation, filtering, cross-synthesis. The historical page lists MakeMusic, Xtranormal and Univers Sons as users and says SuperVP is the kernel of AudioSculpt.
- **Licence:** commercial/research access through the IRCAM Forum software suite; no public open-source licence. Terms must be negotiated with IRCAM.
- **Commercial use:** possible under an agreement; not verified in this pass.
- **Limits:** heavy integration, research-grade API, procurement. TS2 is distributed as an application; embedding it needs a separate agreement with IRCAM.
- **Verdict:** premium/research fallback; not a first prototype.
- **Evidence status:** product description verified from the IRCAM/Anasynth page; current SDK availability and pricing not verified.

### 3.10 FFmpeg `atempo` (WSOLA reference)

- **Links:** <https://ffmpeg.org/ffmpeg-filters.html#atempo> · source <https://github.com/FFmpeg/FFmpeg/blob/master/libavfilter/af_atempo.c> · legal <https://ffmpeg.org/legal.html>
- **What it is:** a clean, readable WSOLA implementation in `libavfilter`. The source header says it is based on the MIT-licensed `yaeAudioTempoFilter` from Apprentice Video and explains the SOLA/WSOLA difference.
- **Licence:** LGPL-2.1-or-later for this file. FFmpeg can be built with GPL parts; `atempo` itself is LGPL. Commercial use is possible with LGPL compliance (dynamic link, notices, relink rights), but embedding all of libavfilter is usually unnecessary.
- **Parameters:** tempo 0.5–100.0; window = sample_rate/24 rounded to a power of two; Hann overlap-add; FFT cross-correlation for alignment.
- **Use:** read it to implement our own WSOLA; do not pull libavfilter into a callback path.
- **Limits:** not designed as a low-latency streaming library; the filter graph imposes buffering. Quality is good for speech, audibly phasey for some music.
- **Verdict:** best free reference implementation of WSOLA.

### 3.11 SoX `tempo` (WSOLA reference)

- **Links:** <https://sox.sourceforge.net/sox.html> · source <https://github.com/chirlu/sox/blob/master/src/tempo.c>
- **What it is:** SoX `tempo`/`pitch` effects. The source says it is based on ideas from Olli Parviainen's SoundTouch and implements waveform-similarity overlap-add with a quick hierarchical search or a linear search.
- **Licence:** the effect file is LGPL-2.1; the `sox` binary is GPL-2.0. Use `libsox` under LGPL, or reimplement the algorithm.
- **Parameters:** factor > 0 (the file documents no hard cap); `-q` quick search; `-m` music, `-s` speech, `-l` linear profiles; segment/search/overlap in ms. The speech profile starts at a 35 ms segment and scales it with the factor (for example 32 ms at 1.25×), with proportional overlap/search.
- **Use:** second reference for WSOLA; the profile table is useful for choosing segment sizes.
- **Verdict:** good reference; avoid linking `libsox` into a real-time callback.

### 3.12 Superpowered (excluded)

- **Link:** <https://superpowered.com/> · farewell notice <https://superpowered.com/superpowered-farewell>
- **What it is:** commercial cross-platform audio SDK with time-stretch/pitch features.
- **Status:** the vendor site now says Superpowered is sunsetting and points to Yuby. A new dependency on a sunsetting SDK is a maintenance risk.
- **Verdict:** do not adopt for a new product. Mention only if an existing codebase already uses it.

### 3.13 Zynaptiq ZTX (and legacy DIRAC)

- **Links:** <https://www.zynaptiq.com/ztx/> · versions <https://www.zynaptiq.com/ztx/ztx-versions/> · licence/evaluation <https://www.zynaptiq.com/ztx/license-or-evaluate-ztx/>
- **What it is:** cross-platform C/C++ time-stretch, pitch-shift and formant-shift SDK from Zynaptiq (which acquired The DSP Dimension, the original DIRAC vendor). Vendor describes adaptive wavelet processing and dedicated real-time APIs (ZTX FX) for desktop, iOS and Android.
- **Versions:** **LE** is free-to-use but limited to one channel at 44.1/48 kHz per instance and does **not** support dynamic stretch/pitch changes; it requires one signed SLA per product. **STUDIO** adds two channels, 8–96 kHz, still no dynamic changes. **PRO** supports any rate, unlimited channels and dynamic parameter changes — the version that fits variable-speed playback.
- **Licence:** commercial for STUDIO/PRO; LE is free-to-use under a per-product SLA. No public source.
- **Commercial use:** yes, under the applicable SLA or commercial licence.
- **Limits:** procurement and contract, closed source, platform binaries. LE's single channel and fixed parameters make it unsuitable for the variable-rate requirement unless the product is mono and rate is set once.
- **When to use:** same tier as zplane — a paid alternative if open-source/MPL quality is insufficient; evaluate STUDIO/PRO, not LE.
- **Evidence status:** versions, limitations and licence path verified from the vendor pages on 2026-11-04; no evaluation kit, pricing or local run.

### 3.14 Checked and not carried forward

- **AudioTK** (BSD-3-Clause) — general DSP/filter toolkit. This pass did not identify a ready-made time-stretch stage in it, so it is not listed as a stretcher; it may still be useful for supporting DSP.
- **DIRAC** — legacy name for the DSP Dimension technology; current licensing is through Zynaptiq (see 3.13). Old free binaries should not be adopted without checking their terms.
- **PaulStretch** — GPL, extreme offline stretching, not a real-time candidate for this library.
- **ClearScale** — abandoned open-source predecessor of DIRAC; no usable current licence/status.

### 3.15 Varispeed-only resamplers

If the product accepts pitch change (tape/vinyl effect), do not use a stretcher at all:

| Library | Licence | Notes |
|---|---|---|
| **libsamplerate** | BSD-2-Clause | High-quality SRC; commercial-friendly. |
| **libsoxr** | LGPL-2.1+ (verify current files) | Very fast; LGPL obligations. |
| **Speex resampler** | BSD-3-Clause | Already vendored in `third_party/speexdsp`; zero new dependency. |

Use this only when the UX explicitly wants "chipmunk"/"slow tape" behaviour. It is not a substitute for pitch-preserving speed control.

---

## 4. Platform APIs

### 4.1 Apple — `AVAudioUnitTimePitch`

- **Link:** <https://developer.apple.com/documentation/avfaudio/avaudiounittimepitch>
- **What it is:** an `AVAudioUnit` with `rate` (0.03125–32), `pitch` (cents) and `overlap` parameters, inserted into `AVAudioEngine`.
- **Commercial use:** part of the OS; no extra licence.
- **Pros:** no third-party dependency, hardware/OS optimisation, trivial integration on iOS/macOS.
- **Cons:** closed implementation, behaviour may vary by OS version, no control over algorithm details, cannot be used on Android/Linux/Windows. It is not a C++ library we can vendor.
- **When to use:** Apple-only builds where time-to-market matters more than portability.

### 4.2 Android — Media3 `SonicAudioProcessor`

- **Link:** <https://developer.android.com/reference/androidx/media3/common/audio/SonicAudioProcessor>
- **What it is:** Apache-2.0 Java implementation of Sonic, used by ExoPlayer's audio pipeline; supports speed and pitch.
- **Commercial use:** Apache-2.0; yes.
- **Pros:** permissive, readable reference, integrates with Media3.
- **Cons:** Java/Kotlin, not our C++ library; Android-only. `AudioTrack.setPlaybackParams` is the platform-level alternative.
- **When to use:** Android-only builds, or as a cross-check for Sonic's behaviour.

### 4.3 Web — Web Audio / HTML media

- **Links:** <https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/playbackRate> · <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/preservesPitch>
- **What it is:** `playbackRate` changes speed; `preservesPitch` (or `mozPreservesPitch`/`webkitPreservesPitch`) requests pitch preservation.
- **Commercial use:** browser platform; yes.
- **Pros:** zero dependencies.
- **Cons:** the pitch-preservation algorithm and quality are browser-specific; `preservesPitch` support/behaviour has changed over time; not suitable when we need deterministic output.
- **When to use:** web playback where determinism is not required; otherwise use the WASM build of Signalsmith/Bungee.

---

## 5. Algorithms and papers we can implement

These are the build-it-ourselves options. For each: origin, idea, parameters, cost/latency, artifacts, licence/patent note.

### 5.1 OLA and SOLA

- **SOLA:** Roucos & Wilgus, "High quality time-scale modification for speech", ICASSP 1985, <https://doi.org/10.1109/ICASSP.1985.1168381>.
- **Idea:** cut overlapping segments from the input, shift each new segment within a search window to maximise waveform similarity with the already-written output, then cross-fade (overlap-add).
- **Parameters:** segment 20–40 ms for speech, overlap 5–10 ms, search ±5–10 ms.
- **Cost/latency:** one segment + search + overlap; roughly 30–60 ms algorithmic latency. No FFT.
- **Artifacts:** pitch-period doubling/halving, transient smearing; better than plain OLA but worse than WSOLA for speech.
- **Patent/licence:** the 1985 paper is copyrighted; the algorithm is old and its original patent term has long expired. Implement from the paper, not from copied code.
- **Use:** teaching baseline; WSOLA supersedes it.

### 5.2 WSOLA (recommended first implementation)

- **Paper:** Verhelst & Roelands, "An overlap-add technique based on waveform similarity (WSOLA) for high quality time-scale modification of speech", ICASSP 1993, <https://doi.org/10.1109/ICASSP.1993.319366>.
- **Idea:** like SOLA, but the similarity search moves the *analysis* position in the input rather than shifting the output. The overlap length is constant, so the cross-fade window can be precomputed.
- **Reference code:** SoX `src/tempo.c` (LGPL-2.1) and FFmpeg `libavfilter/af_atempo.c` (LGPL-2.1). Both are readable and small.
- **Parameters for speech:** segment 20–40 ms, overlap 5–10 ms, search ±10 ms; for music, 40–80 ms segment with proportional overlap/search. SoX starts at 82 ms (music) and 35 ms (speech) and scales the segment with the factor; its proportional overlap is about segment/7 for music and segment/2.5 for speech.
- **Cost/latency:** no FFT if using time-domain similarity; one segment + search. Expect ~30–60 ms for speech settings. With FFT correlation (FFmpeg) the cost is still small.
- **Artifacts:** good for speech; can produce "wobbly" or doubled transients on music; pitch is preserved because segments are copied, not resampled.
- **Rate changes:** because the search is local, a rate step can cause a jump. Slew the target rate and keep a fractional sample accumulator to avoid drift.
- **Patent/licence:** algorithm from 1993; original patents expired. Implement from the paper/own code; do not copy LGPL code into an MIT file unless the LGPL obligations are accepted.
- **Why first:** simplest to make correct, easiest to test, and a good fallback if library quality is unacceptable.

### 5.3 Phase vocoder (baseline)

- **Paper:** Flanagan & Golden, "Phase Vocoder", Bell System Technical Journal, 1966, <https://doi.org/10.1002/j.1538-7305.1966.tb01706.x>.
- **Idea:** STFT analysis with hop `Ha`, phase advance per bin, synthesis with hop `Hs`; scale the phase advance by `Hs/Ha` so partials stay coherent.
- **Parameters:** 1024–2048 FFT at 16 kHz, 2048–4096 at 48 kHz; Hann window; 75% overlap; hop ratio = rate.
- **Cost/latency:** one to two windows; ~20–90 ms depending on size.
- **Artifacts:** "phasiness", transient smearing, loss of stereo coherence if channels are processed independently. Not acceptable alone for music; usable for speech with care.
- **Reference:** `librosa.effects.time_stretch` (ISC) and `torchaudio` phase vocoder are readable prototypes.
- **Patent/licence:** the original patent expired; implementations are copyrighted. Modern improvements may be patented.
- **Use:** baseline and the framework for the next two algorithms.

### 5.4 Phase-locking phase vocoder

- **Paper:** Laroche & Dolson, "Improved phase vocoder time-scale modification of audio", IEEE Trans. Speech and Audio Processing 7(3), 1999, <https://doi.org/10.1109/89.759041>.
- **Idea:** instead of propagating every bin's phase independently, identify spectral peaks and lock the phase of neighbouring bins to the peak's phase. Greatly reduces phasiness and preserves harmonic structure.
- **Parameters:** same STFT as 5.3; peak picking on magnitude; identity phase locking (lock to nearest peak) is the cheap version.
- **Cost/latency:** same order as the phase vocoder; a little extra peak logic.
- **Artifacts:** much better tonal quality; still smears sharp transients unless combined with 5.5.
- **Use:** the minimum quality bar for a self-built music-capable stretcher.

### 5.5 Transient-aware phase vocoder

- **Paper:** Röbel, "A new approach to transient processing in the phase vocoder", DAFx-03, <https://dafx.de/paper-archive/2003/pdfs/dafx32.pdf>.
- **Idea:** detect attack transients from the centre of gravity of partial energy; reset phases at the transient instead of propagating them, so attacks are reproduced rather than smeared. Works locally in frequency, so stationary partials are unaffected.
- **Parameters:** COG threshold, transient detection sensitivity; operates per spectral bin.
- **Cost/latency:** phase vocoder + detector; negligible extra.
- **Artifacts:** preserves attacks; can produce slight discontinuities if the detector misfires.
- **Use:** add after 5.4 for music/percussion; this is the family SuperVP/Bungee-class engines exploit.
- **Patent/licence:** published method; check for patents on specific transient detectors before shipping at scale.

### 5.6 TD-PSOLA

- **Paper:** Moulines & Charpentier, "Pitch-synchronous waveform processing techniques for text-to-speech synthesis using diphones", Speech Communication 9(5–6), 1990, <https://doi.org/10.1016/0167-6393(90)90021-Z>.
- **Idea:** detect pitch marks (epochs), extract pitch-synchronous grains of ~2 periods, and place them at the desired output period. Time scaling is achieved by repeating/dropping grains; pitch can be changed independently by resampling grains.
- **Parameters:** F0 range (e.g. 65–400 Hz, Sonic's defaults), frame/hop = pitch period, window = 2 periods.
- **Cost/latency:** cheap; latency ~2–3 pitch periods (e.g. 10–30 ms for speech).
- **Artifacts:** excellent for voiced speech, poor for unvoiced/noise and music; requires robust pitch marks. Octave errors cause buzz/doubling.
- **Licence note:** Praat's implementation is GPL; the `psola` PyPI wrapper used in the local screen is GPLv3. Reimplement from the paper or use a permissive implementation.
- **Use:** speech-only, especially if the product needs natural slow-down. Not a general-purpose music stretcher.
- **Local evidence `[local]`:** the Praat/PSOLA Python stack was the slowest and heaviest of four engines (offline RTF 0.138–0.161, RSS ~110 MiB), so it is a quality reference, not a runtime candidate.

### 5.7 Granular synthesis

- **Reference:** Roads, *Microsound*, MIT Press, 2001, <https://mitpress.mit.edu/9780262681544/microsound/>.
- **Idea:** cut the input into short grains (10–100 ms), window them, and schedule them at a different density; pitch is preserved if grains are not resampled.
- **Parameters:** grain 20–100 ms, overlap 50–90%, scheduling jitter, window shape.
- **Cost/latency:** low; latency ~ one grain.
- **Artifacts:** "cloudy"/diffuse, periodic comb effects if grains are uniform; transients smear. Good for textures, not for intelligible speech at extreme rates.
- **Use:** creative/ambient effects; not the default for calls or video.

### 5.8 Sinusoidal modelling / SMS / SBSMS

- **Paper:** Serra & Smith, "Spectral Modeling Synthesis", Computer Music Journal 14(4), 1990, <https://doi.org/10.2307/3680788>.
- **Idea:** decompose into deterministic sinusoids + stochastic residual + transients; stretch each component with its own rule, then resynthesise.
- **Parameters:** peak tracking, harmonic grouping, residual noise model, transient model.
- **Cost/latency:** high; analysis/synthesis is expensive and latency is at least a few frames.
- **Artifacts:** excellent tonal quality; can sound "synthetic" on speech; complex to implement.
- **Licence:** SBSMS implementation is GPL-2.0; the SMS paper is copyrighted but the method is public. WORLD is another analysis/synthesis option, but GitHub does not auto-detect its licence, so verify its BSD-style terms before relying on it.
- **Use:** offline/high-quality music, not a first real-time implementation.

### 5.9 Non-stationary Gabor / "phase vocoder done right"

- **Paper:** Průša & Holighaus, "Phase vocoder done right", EUSIPCO 2017, <https://doi.org/10.23919/EUSIPCO.2017.8081353>.
- **Idea:** use a non-stationary Gabor transform with time-varying windows and a well-conditioned inverse, avoiding the usual phase-vocoder heuristics.
- **Cost/latency:** higher than a plain STFT; research-grade.
- **Use:** if we need a principled, high-quality spectral stretcher and have DSP time. Reference implementations may be copyleft (LTFAT is GPL-3.0), so treat them as papers, not vendored code.

### 5.10 Recommended implementation ladder

1. **WSOLA** — 1–2 days, speech-quality, easy to test.
2. **Phase vocoder + identity phase locking** — 1–2 weeks, music-capable.
3. **Transient detection/reset (Röbel)** — 3–5 days on top, fixes attacks.
4. **TD-PSOLA** — only if speech-only and natural slow-down is the priority.
5. **Sinusoidal/SMS** — only for offline or premium music, not v1.

Do not start with a neural stretcher: no permissively licensed, real-time, low-latency model was verified in this pass, and the evaluation burden is much higher.

---

## 6. Factor providers: turning an estimate into a rate

### 6.1 The five ways to get a factor

1. **User/UI rate** — the user picks 0.75×/1.0×/1.25×; no estimation, no error. Always the default.
2. **Container/media rate** — a stored `playbackRate` or an edit decision; no estimation.
3. **Musical tempo ratio** — `factor = target_bpm / detected_bpm`. Only for music with a stable beat.
4. **Speech-rate ratio** — `factor = target_rate / measured_rate` (words/min or syllables/s). Only for speech.
5. **Buffer-occupancy control** — `factor = 1 + k·(occupancy − target)/target`; used to catch up or slow down a live stream without changing content semantics.

### 6.2 Music tempo estimators

| Candidate | Link | Licence | Online | How to use | Caveats |
|---|---|---|---|---|---|
| SoundTouch `BPMDetect` | <https://www.surina.net/soundtouch/> | LGPL-2.1 / commercial | Yes | Feed float PCM, call `getBpm()` | Music-oriented; needs a few seconds; can lock to the wrong metrical level. |
| librosa `beat_track` / `tempo` | <https://librosa.org/doc/main/api/generated/librosa.beat.beat_track.html> | ISC | No (window/file) | `tempo, beats = librosa.beat.beat_track(y=y, sr=sr)` | Python; best for prototyping and offline analysis; not a C++ dependency. |
| madmom | <https://github.com/CPJKU/madmom> | BSD code; **models CC BY-NC-SA 4.0** | Some | RNN/DBN beat and downbeat tracking | **Pretrained models are non-commercial.** Do not ship without permission from JKU. |
| Essentia | <https://essentia.upf.edu/> | **AGPL-3.0** | Some | `RhythmExtractor2013`, `TempoTap` | Strong copyleft; unsuitable for a closed-source product. |
| aubio | <https://aubio.org/> | **GPL-3.0** | Yes | `aubio tempo`, `aubio beat` | GPL; unsuitable for a closed-source product. |
| BeatNet | <https://github.com/mjhydri/BeatNet> | **CC-BY-4.0** | Yes (stream/realtime/online) | CRNN + particle filter; 22.05 kHz input | Attribution required; Python/PyTorch; model weights included. |
| Beat This! | <https://github.com/CPJKU/beat_this> | **MIT** (code and weights) | File-level inference | `File2Beats` / `Audio2Beats` | Very accurate; no documented streaming API; 8.1 MB small model, 78 MB main model; PyTorch. |

**Conversion:** if the detected tempo is 120 BPM and the target is 100 BPM, `rate = 100/120 = 0.833` (slower). Clamp to the stretcher's comfortable range. For speech, do **not** use a beat tracker; use 6.3.

### 6.3 Speech-rate estimators

1. **ASR word timestamps** — `words/min = word_count / speech_duration`. Most robust if an ASR path exists; language/model dependent; not part of this library today.
2. **Syllable nuclei** — de Jong & Wempe, "Praat script to detect syllable nuclei and measure speech rate automatically", Behavior Research Methods 41(2), 2009, <https://doi.org/10.3758/BRM.41.2.385>. Reimplement the peak-picking method (intensity envelope, minimum prominence, min pause) rather than copying the GPL Praat script.
3. **Energy-envelope modulation** — find the 2–8 Hz peak in the modulation spectrum of the speech-band energy. Cheap, but noisy and speaker-dependent.
4. **VAD duty cycle** — speech-active fraction per window. Not a rate, only a weak proxy; do not present it as speech rate.
5. **Fixed policy** — e.g. 1.15× for "summary mode", 0.9× for "language learner mode". Often better than a noisy estimate.

**Conversion:** `rate = target_syllables_per_sec / measured_syllables_per_sec`, clamped, smoothed over 2–5 s.

### 6.4 Buffer-occupancy controller (live playback)

For a live stream with a playout FIFO:

```text
error = (occupancy_frames - target_frames) / target_frames
rate  = 1 + kp * error + ki * integral(error)
rate  = clamp(rate, 0.95, 1.05)
rate  = slew_limit(rate, max_change_per_second)   // e.g. 0.5 %/s
```

- Positive error (too much buffered) → rate > 1, drain faster.
- Negative error → rate < 1, build buffer.
- Slew limiting is essential: step changes are audible and, for SoundTouch, produced a large local boundary-jump proxy.
- This controller is the most natural "real-time playback speed" use case: it compensates clock drift and network jitter without changing content.

### 6.5 Smoothing and clamping

- Clamp speech to **0.75–1.5×** for the first product; the local ASR proxy degraded sharply at 0.5× and 2.5× for every engine tested `[local]`.
- Clamp music more widely only if the engine handles it (Bungee/elastique/SuperVP claim wide ranges; Signalsmith says 0.75–1.5× is best).
- Smooth rate changes over 200–500 ms; Bungee accepts per-grain changes, SoundTouch needs ramps, Signalsmith wants automation aligned to its latency.
- Keep a fractional output accumulator so long-term duration does not drift.

---

## 7. Commercial-use matrix

| Licence | Commercial closed-source | Obligations | Candidates in this note |
|---|---|---|---|
| MIT | Yes | Notice | Signalsmith, pbshift, Beat This!, Moonshine (code and streaming models), Zencastr laughter, speech-rate-meter, findsylls |
| ISC | Yes | Notice | librosa |
| BSD-2/3 | Yes | Notice | libsamplerate, SpeexDSP, madmom *code* |
| Apache-2.0 | Yes | Notice, patent grant | Sonic, Media3, sherpa-onnx, Vosk, YAMNet ONNX |
| MPL-2.0 | Yes | Publish modifications to MPL files; larger work may stay proprietary | Bungee Basic |
| LGPL-2.1 | Yes, with care | Dynamic link, notices, relink rights; static linking needs object files or a commercial licence | SoundTouch, FFmpeg `atempo`, SoX `tempo`, libsoxr |
| GPL-2.0/3.0 | **No** | Whole derivative must be GPL | Rubber Band (GPL build), SBSMS, aubio, Praat/PSOLA |
| AGPL-3.0 | **No** | Network use triggers source disclosure | Essentia |
| CC-BY-4.0 | Yes | Attribution | BeatNet |
| CC BY-NC-SA 4.0 | **No** | Non-commercial only | madmom pretrained models |
| CC BY-NC-4.0 | **No** | Non-commercial only | CrisperWhisper **model weights** (code is MIT) |
| Non-commercial annotations | **No** as training data for a shipped model | Separate terms | PodcastFillers dataset |
| Commercial | Yes | Per agreement | zplane elastique, Zynaptiq ZTX, Bungee Pro, IRCAM SuperVP, SampleSumo TS, SoundTouch commercial licence, Rubber Band commercial licence |

**Recommendation for this MIT project:** keep the core free of LGPL/GPL. If SoundTouch is used, make it an optional, dynamically linked build with a documented relink path, or buy the commercial licence. Do not ship Rubber Band GPL, SBSMS, aubio or Essentia in the default build.

**Patent note:** the classic algorithms (phase vocoder 1966, SOLA 1985, TD-PSOLA 1990, WSOLA 1993) are old enough that their original patents have expired, but specific improvements (transient detection, phase locking, neural methods, commercial engines) may be patented. This note is not a freedom-to-operate opinion; get a legal review before shipping a self-built stretcher in a commercial product. Commercial SDKs normally include patent indemnity in their terms—verify that in the contract.

---

## 8. Integration plan for this repository

### 8.1 Do not make it a `Stage`

`src/core/stage.hpp` defines:

```cpp
virtual StageStatus process(const StageIo &io, StageResult &result) noexcept = 0;
```

`StageIo` has one `frames` count and one output buffer. A stretcher changes the frame count, so it does not fit. The existing `BufferedExecutor` is also fixed-frame (`kMaxFrames`, fixed delivery). Adding a stretcher inside either would force zero-padding or drop frames and would break the v1 latency contract.

### 8.2 Proposed shape

Add a separate, optional playback module, outside the enhancer chain:

```text
decoded PCM ──► rate controller ──► stretcher ──► output FIFO ──► playout
                     ▲                    │
                     └── buffer occupancy ┘
```

Suggested internal interface (not part of the frozen C ABI):

```cpp
namespace ae::playback {

struct RateConfig {
    uint32_t sample_rate_hz;
    uint32_t channels;
    uint32_t max_input_frames;
    float min_rate = 0.75f;
    float max_rate = 1.50f;
    uint32_t engine = 0;          // bungee | signalsmith | soundtouch | sonic
};

class RateProcessor {
public:
    virtual ~RateProcessor() = default;
    virtual bool prepare(const RateConfig &, Error &) = 0;   // allocate everything here
    virtual void reset() noexcept = 0;                      // control thread
    virtual uint32_t process(const float *const *in, uint32_t in_frames,
                             float *const *out, uint32_t max_out_frames,
                             float rate) noexcept = 0;      // audio thread
    virtual uint32_t latency_frames() const noexcept = 0;
};

} // namespace ae::playback
```

Rules:

- Allocate in `prepare`, never in `process`.
- One engine per instance, selected at build time or by a factory.
- `process` returns the number of output frames actually written; the caller owns the FIFO and the playout clock.
- Keep `rate` as a double/float parameter, but smooth it outside or inside the engine, not both.
- Expose `latency_frames()` and report it separately from queueing and device latency.
- Keep the v1 C ABI untouched; this is a new target (`ae_playback`) or a v2 API.

### 8.3 CMake options

```cmake
option(AE_ENABLE_PLAYBACK_RATE "Build optional playback-rate module" OFF)
set(AE_PLAYBACK_ENGINE "bungee" CACHE STRING "bungee | signalsmith | soundtouch | sonic | custom")

# Bungee: FetchContent or vendored source, pinned tag + hash.
# Signalsmith: header-only, add include dir.
# SoundTouch: optional, dynamic link only (LGPL) or commercial licence.
```

Vendor licences into `NOTICE` exactly as the existing SpeexDSP entry does. For MPL-2.0, record the Bungee version and keep modifications in separate files where possible.

### 8.4 Delay accounting

Report separately:

1. algorithmic delay (`latency_frames()`),
2. FIFO/queue delay,
3. playout/device delay,
4. rate-controller smoothing delay.

The local Bungee run reported ~147 ms internal latency and 100 ms of input consumed before first output. Do not present either as end-to-end device latency.

### 8.5 Rate-change policy

- Speech: clamp 0.75–1.5×, slew ≤ 0.5×/s, update every 200–500 ms.
- Music: clamp per engine, slew ≤ 0.25×/s, cross-fade at transient boundaries if the engine exposes them.
- Live buffer control: clamp ±5%, slew ≤ 0.5 %/s, and never change rate during a detected onset.

### 8.6 Semantic-aware adaptive rate ("slow the important parts, repay on the rest")

This is the policy where the product is *on average* real time but occasionally slower than 1.0× so fast, meaningful speech is easier to follow. Every library in §3 is only the **actuator**; none of them knows what is being said. The intelligence has to be built around them.

```text
input ──► lookahead buffer L ──► content gate ──► rate planner ──► stretcher ──► FIFO ──► playout
                                   VAD / ASR partials / audio-event model        ▲
                                                                                 └── debt D
```

**Content gate.** Classify 20–50 ms frames, then aggregate into segments of at least 200–300 ms:

| Class | Detect with | Rate policy |
|---|---|---|
| Silence / pause | VAD (Silero is already vendored) | Compress hard, or cut with a 5–10 ms crossfade |
| Non-semantic speech (fillers, hesitation, laughter) | Streaming ASR partials for "um/uh/erm/like/you know"; acoustic-event model for laughter | Compress moderately (1.0–1.5×) |
| Meaningful speech, normal rate | ASR words + syllable/word rate | 1.0× |
| Meaningful speech, too fast | Syllables/s or words/min from ASR timestamps | Slow, 0.7–0.9× |
| Music / noise | VAD + classifier | 1.0× unless debt needs modest compression |

**Rate planner.**

```text
measured = syllables_per_second(segment)
r_speech = clamp(target_rate / measured, r_min, 1.0)          # never > 1.0
r_repair = clamp(1 + Kp * (D - D0) + Ki * integral(D - D0), 1.0, r_max)
if D > Dmax: r_speech = min(1.0, r_speech + Kd * (D - Dmax))  # give up slowing before breaking the cap
```

**The budget identity.** With `D = ∫(1/r − 1) dt_in`, slowing a fraction `s` of the input at `r_s` requires compressing a fraction `f` at `r_f`:

```text
f = s · (1/r_s − 1) / (1 − 1/r_f)
```

| Slow fraction `s` | `r_s` | Required fast fraction `f` at 1.4× | at 1.5× |
|---|---:|---:|---:|
| 20% | 0.80 | 17.5% | 15.0% |
| 30% | 0.80 | 26.3% | 22.5% |
| 40% | 0.75 | 46.7% | 40.0% |

Two consequences follow. First, the scheme only closes if enough silence/filler exists; a long fast monologue with no pauses cannot be slowed and still stay real time. Second, with a symmetric 0.75/1.5 pair, `f = s`: half the material can be slowed only if the other half is compressed. If the budget is short, **slow less** — do not let latency grow without bound.

**Lookahead is unavoidable.** You cannot slow the start of an utterance after you have already played it. The output must be delayed by the classifier's lookahead `L` (roughly 200–500 ms for streaming ASR partials; 0.5–1 s for reliable word timestamps). That `L` is added latency even at 1.0× and must be reported separately from the stretcher's algorithmic delay. Without lookahead, the first 200–500 ms of a fast utterance plays at 1.0×.

**Guards.**

- Never speed meaningful speech above 1.0×; the intelligibility cost is the whole point of the feature.
- Protect the latency cap over the slow-down: if `D` reaches `Dmax`, reduce `r_s` toward 1.0 rather than exceeding it.

> **Patent note.** The debt integral plus the `Dmax` revert above is the research formulation. It corresponds closely to US20260075269A1; the shipping variants (offline D1, receding-horizon D2) are in §14.6.2. Do not put this controller in a product path without counsel review.
- Keep `r_min` at 0.70–0.75. Local WER at 0.5× was far worse (+12.5 to +33.8 pp), so deeper slowing is not free.
- Start with `r_max` 1.5×; Sonic can go higher on pure non-speech, but short fillers rarely repay much.
- Slew ≤ 0.5×/s, minimum dwell 200–300 ms, hysteresis on the class decision, ramps not steps (the SoundTouch boundary proxy was 2.83× on a step).
- Classification errors are asymmetric: speeding a real content word is much worse than failing to speed a filler. Bias toward protecting speech when uncertain. ASR is also least reliable exactly on fast speech, so use the acoustic syllable rate as the primary trigger and semantics as the gate.

**Staged rollout.**

1. **S1 — no semantics:** VAD + syllable rate + silence compression. This already delivers most of the benefit and needs no ASR.
2. **S2 — fillers:** add streaming ASR partials and a filler lexicon; protect content words, compress "um/uh".
3. **S3 — laughter/noise:** add an audio-event classifier (verify its model licence separately).
4. **S4 — full planner:** content-aware rates with the debt controller above.

**Extra tests for this mode** (in addition to §9):

- Windowed average rate ≈ 1.0 (e.g. |mean − 1| < 1–2% over 60 s).
- p99 added latency ≤ `Dmax`; zero unbounded growth on a 10-minute fast monologue.
- WER on fast segments improves versus both 1.0× and a constant 0.8× baseline.
- No meaningful word is time-compressed: align reference word timestamps and assert the rate over content words is ≤ 1.0.
- Unnecessary-slow rate: percentage of normal-rate speech slowed by false positives.
- Perceptual check: it should sound like a speaker who slows down, not a broken player.

The targeted re-search in §14 turns the generic "VAD / ASR / event model" boxes above into a concrete stack and adds the patent analysis. The controller above is the **research** version; the **shipping** versions are D1 (offline) and D2 (receding-horizon) in §14.6.2.

### 8.7 Offline planning mode (D1)

The same feature applied to **complete** audio — podcasts, lecture recordings, voicemail, meeting recordings — needs none of the live machinery and is the lowest-risk way to ship it (see §14.6.2):

```text
decoded PCM (whole file) ──► content gate ──► global planner ──► stretcher ──► PCM out
                                                 │
                                                 └── constraint: total output duration = input duration
```

Differences from §8.2:

- **No FIFO and no playout clock.** The file is finite, so there is no debt to track and no latency cap to enforce.
- **No real-time lookahead.** The classifier can see the future because the whole file is available; `L` becomes an implementation detail, not a product latency.
- **Exact duration guarantee.** The planner solves for rates first and scales them so `Σ d_i / r_i = Σ d_i`; the stretcher is then driven open-loop. This is testable as one number: output length versus input length.
- **Same components.** Content gate, actuator and quality gates are unchanged; only the planner and the transport differ.

It still benefits from §9 (duration, quality, rate-change artifacts) but not from §9.3 (latency/real-time), which is the point.

---

## 9. Test plan

### 9.1 Correctness and rate accuracy

- Feed a known-length signal at 0.5/0.75/1.0/1.25/1.5/2.0/2.5×; assert output duration error < 1 ms per second.
- Step and ramp profiles; assert monotonic duration and no NaN/Inf.
- Reset mid-stream; assert first output after reset is finite and the declared latency matches.
- Flush; assert the tail is emitted and no samples are duplicated/dropped.
- Mono/stereo; 16/44.1/48 kHz; block sizes 10/20/100 ms; non-multiple block sizes.
- NaN/Inf/denormal input; assert the engine does not hang or emit NaN (Bungee explicitly warns that NaN can destroy output).

### 9.2 Quality

- **Speech:** PESQ (check ITU licensing), STOI (`pystoi`, MIT), MCD, and an ASR WER proxy (Whisper tiny.en or a held-out ASR). Align before scoring: time-stretch changes duration, so naive sample-aligned metrics are invalid.
- **Music:** ViSQOL (Apache-2.0), spectral flux/transient preservation, and listening.
- **Subjective:** ABX or MUSHRA with aligned anchors; at least speech and music, male/female, clean/noisy.
- **Local prior `[local]`:** pooled WER on ten AMI crops degraded by +12.5 pp (Bungee) to +33.8 pp (PSOLA) at 0.5× and +36 to +54 pp at 2.5×. That is a strong reason to clamp the first product to 0.75–1.5× and to gate on WER, not just listening.

### 9.3 Latency and real-time behaviour

- Timestamped impulse: measure input frames consumed before the first output frame, output latency, and total.
- Paced replay at the target block period; report process CPU RTF, wall/audio, p50/p95/p99/max service, and missed deadlines.
- Underrun/overrun injection; assert concealment and recovery.
- Rate-change stress: step/ramp every 100 ms; measure click proxy (spectral flux) and duration drift.
- Run on the target device, not only the Mac. The existing local numbers are Apple Silicon scheduler smokes.

### 9.4 Licence/distribution checks

- `ldd`/`otool -L` the shipped binary; confirm no GPL/AGPL library is linked.
- If LGPL: confirm dynamic linking, notices, and a relink path; test a static build separately.
- If MPL: confirm Bungee source and modifications are available.
- If Apache: ship NOTICE and patent grant.
- If CC-BY: attribution in the about box/documentation.

### 9.5 Suggested acceptance gates for a first prototype

These are proposals, not measured results:

| Gate | Target |
|---|---|
| Duration error | < 1 ms per audio second |
| Service time | p99 < 25% of the block period at 100 ms blocks |
| Missed deadlines | 0 in a 10-minute paced run |
| Speech WER delta at 1.25× | ≤ 2 pp vs source on a held-out set |
| Speech WER delta at 0.75× | ≤ 3 pp vs source |
| Click proxy at rate change | no isolated broadband event above the source's own transient floor |
| Memory | < 10 MiB per mono stream for the chosen engine (measure, do not assume) |
| Licence | no GPL/AGPL in the default build |

---

## 10. Recommended first prototypes

**Superseded for the semantic-aware feature by §14.7.** The plan below is the original actuator-only prototype ladder and remains valid as background; §14.7 is the current recommendation for the adaptive-rate product.

### P0 — compare the two best permissive engines (1–2 days)

- Bungee Basic vs Signalsmith Stretch on the same 10 AMI speech crops and 5 music clips.
- Rates 0.75/1.0/1.25/1.5; step and ramp.
- Measure duration error, first-output latency, CPU RTF, WER proxy, and a short listening pass.
- Success: one engine meets the gates in §9.5 and is clearly simpler to integrate.

### P1 — speech-only high-rate option (1 day)

- Sonic at 1.5/2.0/3.0× on speech.
- Compare WER and listening against P0 at the same rates.
- Success: Sonic is acceptable at ≥2× where P0 degrades, or it is rejected.

### P2 — self-built WSOLA (3–5 days)

- Implement from the 1993 paper; use SoX/FFmpeg only as behavioural references, not copied code.
- Speech profile (~35 ms segment at 1×, scaled by factor) and music profile (82 ms at 1×).
- Success: within ~2 pp WER of the best library at 1.25×, with no licence constraints.

### P3 — phase vocoder + phase locking + transient reset (2–3 weeks)

- Only if P0/P2 quality is insufficient for music or wide-rate speech.
- Success: better transient/tonal scores than WSOLA on music, acceptable CPU, and no new licence obligations.

### P4 — factor providers (parallel, 2–3 days)

- Wire a UI rate first; add a buffer-occupancy controller; then a music tempo provider (SoundTouch BPM or librosa offline) and a speech-rate provider (ASR timestamps or syllable nuclei).
- Success: rate factor is stable (no oscillation), clamped, and audibly smooth.

---

## 11. What was not verified

- No local build or benchmark of Signalsmith, Sonic, zplane, ZTX, SuperVP or Bungee Pro in this pass.
- No local build or benchmark of pbshift, sherpa-onnx, Vosk, Moonshine, YAMNet, Zencastr laughter, speech-rate-meter or findsylls.
- No pricing, contract terms or patent indemnity for zplane, ZTX, Bungee Pro, IRCAM SuperVP or SampleSumo.
- No legal review of the patent applications in §14.6. Their grant status and claim scope were not verified, and the claim analysis in §14.6.1 is an engineer's paraphrase, not a claim chart.
- No Android/iOS device latency or energy measurement for any candidate.
- No listening test, no MOS, no held-out WER for Signalsmith/Sonic.
- The local Bungee/SoundTouch numbers are 100 ms-block Python/CLI smokes on an Apple Silicon Mac; they are not device-qualified and not a hard real-time guarantee.
- Patent status of specific modern improvements (phase locking, transient detection, neural TSM) was not searched; this is not a freedom-to-operate opinion.
- `libsoxr`'s licence metadata was not auto-detected by GitHub (`NOASSERTION`); verify the files before shipping.
- The exact current commercial availability of IRCAM SuperVP as an embeddable SDK was not confirmed.

---

## 12. References

### Libraries and SDKs

1. Signalsmith Stretch — <https://github.com/Signalsmith-Audio/signalsmith-stretch>
2. Bungee — <https://github.com/bungee-audio-stretch/bungee>
3. SoundTouch — <https://www.surina.net/soundtouch/>
4. Sonic — <https://github.com/waywardgeek/sonic>
5. Rubber Band — <https://www.breakfastquay.com/rubberband/>
6. SBSMS — <https://github.com/claytonotey/libsbsms>
7. zplane elastique — <https://licensing.zplane.de/technology/elastique>
8. Zynaptiq ZTX — <https://www.zynaptiq.com/ztx/>
9. IRCAM SuperVP — <http://anasynth.ircam.fr/home/english/software/supervp>
10. FFmpeg `atempo` — <https://ffmpeg.org/ffmpeg-filters.html#atempo>
11. SoX `tempo` — <https://sox.sourceforge.net/sox.html>
12. libsamplerate — <https://github.com/libsndfile/libsamplerate>
13. libsoxr — <https://github.com/chirlu/soxr>

### Papers

14. Flanagan, J. L., & Golden, R. M. (1966). Phase Vocoder. *Bell System Technical Journal*, 45(9), 1493–1509. <https://doi.org/10.1002/j.1538-7305.1966.tb01706.x>
15. Roucos, S., & Wilgus, A. (1985). High quality time-scale modification for speech. *ICASSP*. <https://doi.org/10.1109/ICASSP.1985.1168381>
16. Moulines, E., & Charpentier, F. (1990). Pitch-synchronous waveform processing techniques for text-to-speech synthesis using diphones. *Speech Communication*, 9(5–6), 453–467. <https://doi.org/10.1016/0167-6393(90)90021-Z>
17. Verhelst, W., & Roelands, M. (1993). An overlap-add technique based on waveform similarity (WSOLA) for high quality time-scale modification of speech. *ICASSP*. <https://doi.org/10.1109/ICASSP.1993.319366>
18. Laroche, J., & Dolson, M. (1999). Improved phase vocoder time-scale modification of audio. *IEEE Trans. Speech and Audio Processing*, 7(3), 323–332. <https://doi.org/10.1109/89.759041>
19. Serra, X., & Smith, J. (1990). Spectral Modeling Synthesis. *Computer Music Journal*, 14(4), 12–24. <https://doi.org/10.2307/3680788>
20. Röbel, A. (2003). A new approach to transient processing in the phase vocoder. *DAFx-03*. <https://dafx.de/paper-archive/2003/pdfs/dafx32.pdf>
21. Driedger, J., & Müller, M. (2016). A Review of Time-Scale Modification of Music Signals. *Applied Sciences*, 6(2), 57. <https://doi.org/10.3390/app6020057>
22. Průša, Z., & Holighaus, N. (2017). Phase vocoder done right. *EUSIPCO*. <https://doi.org/10.23919/EUSIPCO.2017.8081353>
23. Roads, C. (2001). *Microsound*. MIT Press. <https://mitpress.mit.edu/9780262681544/microsound/>

### Factor estimation

24. Ellis, D. P. W. (2007). Beat Tracking by Dynamic Programming. *Journal of New Music Research*, 36(1), 51–60. <https://doi.org/10.1080/09298210701653344>
25. Böck, S., Korzeniowski, F., Schlüter, J., Krebs, F., & Widmer, G. (2016). madmom: a new Python Audio and Music Signal Processing Library. *ACM Multimedia*. <https://doi.org/10.1145/2964284.2973795>
26. Heydari, M., Cwitkowitz, F., & Duan, Z. (2021). BeatNet: CRNN and Particle Filtering for Online Joint Beat, Downbeat and Meter Tracking. *ISMIR*. <https://arxiv.org/abs/2108.03576>
27. Foscarin, F., Schlüter, J., & Widmer, G. (2024). Beat This! Accurate Beat Tracking Without DBN Postprocessing. *ISMIR*. <https://arxiv.org/abs/2407.21658>
28. de Jong, N. H., & Wempe, T. (2009). Praat script to detect syllable nuclei and measure speech rate automatically. *Behavior Research Methods*, 41(2), 385–390. <https://doi.org/10.3758/BRM.41.2.385>

---

## 13. Local evidence referenced above

- `../research/tsm-followup-20261101/agent-stretchers/REPORT.md` — four-engine offline screen (Bungee, SoundTouch, Rubber Band R3, PSOLA/Praat), rates 0.5–2.5×, duration/RSS/F0 proxy/ASR proxy.
- `../research/tsm-followup-20261101/agent-stretchers/paced_stream/report.md` — 100 ms-block paced Bungee/SoundTouch step/ramp run.
- `../research/tsm-followup-20261101/agent-stretchers/dynamic_rate_screen.json` — stateful rate-change results.
- `PIPELINE_DESIGN_REPORT.md` — buffered playback branch, Bungee/SoundTouch latency notes, deferred-API rationale.
- `src/core/stage.hpp` — fixed one-in/one-out stage contract.
- `src/execution/buffered.hpp` — fixed-frame buffered executor.

---

## 14. Targeted re-search for semantic-aware adaptive playback (2026-11-04)

This section supplements §2–§3 for the specific policy in §8.6: **slow fast, meaningful speech; recover the time on silence, fillers, laughter and other non-content**. It does not re-score the existing matrix; it adds the pieces that were missing and names better-fitting alternatives.

### 14.1 What was missing

The original shortlist covered the **actuator** well but had no concrete **content gate** and no **planner**. The re-search found:

1. a speech-specific low-latency actuator (`pbshift`) that is a better technical fit than the general-purpose engines;
2. one C++ dependency that supplies VAD + streaming ASR + token timestamps + audio tagging (`sherpa-onnx`);
3. two small permissive event models for laughter/non-speech (YAMNet, Zencastr);
4. three papers that describe this exact policy, including a worked planner (`Speeda`);
5. a patent application that describes the requested policy closely enough that the planner had to be redesigned around it (§14.6).

### 14.2 Shortlist by role

| Role | Best fit | Licence | Why it fits | Main caveat |
|---|---|---|---|---|
| Speech actuator, lowest latency | **pbshift** | MIT | C++17, pitch-synchronous voice path, 0.25–4×, automatable rate, Live tier 56–64 ms at 48 kHz (vendor) | Pre-1.0, 2 GitHub stars, self-reported metrics; not independently tested |
| Speech actuator, proven | **Bungee Basic** | MPL-2.0 | Already measured locally, per-grain rate, seamless changes | ~147 ms reported internal latency `[local]` |
| Speech actuator, permissive fallback | **Signalsmith Stretch** | MIT | Header-only, mature, automation-aware | Best 0.75–1.5×; not speech-specialised |
| Repair side (>1× on fillers/noise) | **Sonic** | Apache-2.0 | Speech-only PICOLA/AMDF, cheap, 0.05–20× | Weak for deep slowing; 1–32 channels |
| Commercial time-varying actuator | **SampleSumo TS** | Commercial | Explicitly documents time-varying factor, push/pull, mono/stereo, desktop/iOS | Pricing/terms not published; procurement |
| Content gate (all-in-one) | **sherpa-onnx** | Apache-2.0 | C++ API; streaming ASR, VAD, keyword spotting, audio tagging, token timestamps, endpointing | Each model has its own licence; verify the card |
| Content gate (alternative) | **Vosk** | Apache-2.0 | Streaming ASR with word timestamps, small models, C API | Older acoustic models; check accuracy on fast speech |
| Low-latency English STT | **Moonshine** | MIT code + MIT streaming models | Very low latency, C API, streaming models | English-first; timestamp granularity needs testing |
| Verbatim/filler timestamps | **CrisperWhisper** | Code MIT, **weights CC-BY-NC-4.0** | Emits `[um]`, `[uh]`, `[laughter]` and ~30–41 ms word boundaries | **Non-commercial weights**; benchmark/oracle only |
| VAD | **Silero VAD** | MIT | Already vendored as a stage | Frame-based; reuse outside the Stage chain needs care |
| Laughter/non-speech events | **YAMNet ONNX** | Apache-2.0 | 521 AudioSet classes, ONNX, 0.96 s window / 0.48 s hop | Generic event model, not podcast-tuned; AudioSet labels CC BY 4.0 |
| Laughter, podcast domain | **Zencastr laughter-detection** | MIT | Close-mic conversational speech, ONNX, MIT base encoder | Single-event model; window/hop and real-time cost need measuring |
| Speech-rate estimate | **speech-rate-meter / inton-core** | MIT | C++, reports wpm, articulation rate, pause statistics | Desktop/Qt heritage, low maintenance; may be easier to reimplement |
| Offline syllable ground truth | **findsylls** | MIT | Python toolkit for syllable segmentation/embedding | Offline only; use for evaluation |

### 14.3 Actuator notes

**pbshift.** MIT, C++17 static library, streaming pull API (`feed` → `available` → `read`), independent pitch/stretch, rate automatable between `feed()` calls, 0.25–4× (clamped), formant preservation, deterministic output. Its `Voice` path is pitch-synchronous and time-domain, which is the right family for speech; the vendor reports **56 ms (formant) / 64 ms (no formant)** Live latency at 48 kHz, versus ~99–128 ms for Studio-RT. The project is pre-1.0 and effectively unproven, so treat it as a **P0 challenger**, not a dependency to ship without measurement. It vendors a modified Signalsmith Stretch 1.3.2 for its extreme-speech path (MIT) and pffft (BSD-like).

**Bungee Basic** remains the safe primary: it is the only engine with local step/ramp evidence. The new option changes the comparison, not the conclusion.

**SampleSumo TS** is the commercial option that actually advertises this use case (time-varying factor, speech transcription). It is a better functional match than zplane/ZTX for a first quote, though pricing is unknown.

### 14.4 Content-gate notes

**sherpa-onnx** is the single most useful find. Its C++ header exposes streaming ASR with per-token timestamps, VAD, keyword spotting, audio tagging and endpointing in one ONNX-based dependency. That covers VAD, word timestamps, and filler keyword spotting without a Python service. Two cautions:

- model licences are per model, not per repository; pin and record the exact model card;
- token timestamps are model-dependent (`timestamps` may be null); verify the chosen streaming model actually emits them before designing the lookahead around them.

**Vosk** is the conservative alternative: Apache-2.0, streaming, word-level timing in its JSON result, very small models. It is less actively developed than sherpa-onnx but simpler to embed.

**Moonshine** is worth a look if the product is English-only and the lookahead budget is tight: MIT code and MIT streaming models, low latency, C API. Confirm token/word timing before relying on it.

**CrisperWhisper** is the best *verbatim* transcript found — filler and laughter tags with word-level timing — but its **model weights are CC-BY-NC-4.0**, so it cannot ship in a commercial product without a separate licence. Use it as an offline oracle to label evaluation data, not as a runtime dependency. The same applies to **PodcastFillers** annotations (non-commercial); the useful part is its pipeline (VAD + ASR + classifier), not its data.

**Speech rate.** ASR timestamps give words/min directly. For a cheaper trigger, the Mermelstein-style band-limited energy-envelope peak picker is implementable in a few dozen lines and needs no model; `speech-rate-meter`/`inton-core` (MIT) and `findsylls` (MIT) are references. Avoid linking Praat (GPL) just for the syllable script.

### 14.5 Planner and papers

**Speeda (Stanford, 2014)** is the closest published planner to the requested behaviour. It computes, per segment:

```text
speedup_ratio = desired_speed × segment_syllable_density / global_syllable_density
```

and shortens every pause to ~0.2 s, then renders with PSOLA. It was built for lecture speed-up, but the same rule inverted gives "slow the dense parts, compress the sparse parts". It has no public code, but the algorithm is a page of arithmetic and fits §8.6 directly.

**AIx Speed (AHs '23 / arXiv 2403.02938)** goes finer: it chooses playback speed per phoneme, using an ASR model's recognition score as a proxy for human intelligibility, and reports ~1.3× average with lower CER/WER than constant-speed playback. It is a stronger but heavier design (Wav2Vec2-based, joint speed/ASR training); no public implementation was found. Use it as the upper bound on quality, not the first build.

**CAPSC (ACM MMSys 2021)** is the control-theory reference for the debt side: content-aware playback-speed control for low-latency live streaming, with the same slow-down/speed-up trade-off against a latency target. It supports the §8.6 debt controller — and, because it already couples content-aware rates to a latency target, it is also the closest prior art to element C of the claim in §14.6.3.

**Perceptual anchors (Lancaster, 2018)**: in video playback tests, 0.9× was largely imperceptible, 0.8× was imperceptible for about half the content, 0.7× was noticeable and disliked, and up to 1.3× was acceptable to many viewers. These are video/rate-change results, not speech-intelligibility guarantees, but they argue for starting at **0.8–0.9×** rather than 0.7×, and for keeping repair below ~1.3× where possible.

### 14.6 Patent landscape — US20260075269A1 and how to design around it

**Nothing in this subsection is a legal opinion.** It records what the published claims say, where the §8.6 design reads on them, and which concrete alternatives differ. Counsel must confirm any conclusion before shipping.

**Status.** US20260075269A1, "Reproduction at adaptive speed for real-time media streaming", Saima Inc. Priority 2024-09-11 (provisional US 63/693,243), filed 2025-09-09, published 2026-03-12, **pending** (US 19/322,739). The public record shows one US application in the family; verify the family in Espacenet/Patentscope before relying on geography.

#### 14.6.1 What independent claim 1 actually requires

| # | Claim element (paraphrased) | §8.6 as written |
|---|---|---|
| P | while receiving a media stream for playback at an original speed, **in real time** | matches |
| A | determine optimal playback speeds for a received segment | matches |
| B | determine a **delay time amount accumulated** versus the original speed | matches (`D`) |
| C | determine that the delay **exceeds a latency threshold** | matches (`D > Dmax`) |
| D | based on (C) **and a predicted content density for a to-be-received segment**, decide whether to assign **new speeds or the original speed** to the received segment | matches (lookahead `L` + revert to 1.0×) |

The narrow hook is **D**: threshold-triggered, look-ahead-predicted, binary re-assignment. A and B appear old on the face of the literature — Speeda (2014) already sets per-segment rates from syllable density against a global duration target, and adaptive media playout (AMP) already drives rate from buffer state. Dependent claim 2 adds acoustic units, claim 3 speech density, claim 4 a per-user comprehension index, claims 6–8 the maximum-delay branch, and claim 9 predicting future acoustic units. Those narrow the fallback positions but do not narrow claim 1 as published.

Consequence: a design that removes **B, C or D** is a candidate design-around; a design that removes **P** (the real-time receive path) is outside the claim entirely.

#### 14.6.2 Design-around options, strongest first

| ID | Change | Elements avoided | Product impact | Strength |
|---|---|---|---|---|
| **D1** | **Offline / whole-file mode.** Plan rates over the entire recording with a constrained optimisation: window duration must equal original wall time, then render once | P (not "while receiving … in real time"), B, C, D | no user-visible loss for podcasts, lectures, voicemail, meeting recordings; not available for live | **Strong** — a different mode of operation, not a wording trick |
| **D2** | **Receding-horizon optimiser on buffered audio.** Every 200–500 ms recompute a rate envelope for the *already-received* lookahead window, subject to "this window plays in its original wall time". No integral debt, no threshold branch, continuous rates, no binary revert | B (no accumulated-delay quantity), C (no threshold comparison), D (no predicted density of *to-be-received* content; rates move continuously) | same experience in live mode; more planner CPU; the planner is a small convex problem | **Strong on claim text; medium overall** — same commercial purpose, so equivalents doctrine is the risk |
| **D3** | **Accelerate-only adaptive layer.** Adaptive rates ∈ [1.0, r_max]; never below original; the user picks any baseline separately | B, C (adaptive layer never accumulates delay) | loses "slow fast speech"; becomes "compress dead air" | **Very strong legally, fails the requirement** unless paired with D1 or D2 |
| **D4** | **Transport-level recovery.** Fixed playout clock enforced by pre-buffering plus dropping/skipping silence, never by assigning a different speed to the received segment | D (no choice between new speed and original speed) | audible skips if silence detection errs; simpler timing | **Medium** — a court may treat skips as equivalent |
| **D5** | **User-set constant baseline** (e.g. 0.9×) plus adaptive speed-up only on non-content; no per-segment "optimal speeds" relative to original | A (no per-segment optimal speeds), B, C | product becomes "0.9× with pause compression" | **Medium** — a manual baseline is not claim 1's determined speeds |

**Recommendation: D1 for recorded content, D2 for live.** Those cover the feature without reproducing claim 1's decision structure. Do not ship D4 alone. D2 is the closest in purpose, so it needs the counsel memo before it goes into a product.

What D2 looks like concretely — this replaces the §8.6 debt controller for shipped code:

```text
every window of W seconds of buffered input (W = playout capacity, e.g. 1-2 s):
    segments s_i inside the window, durations d_i, class c_i
    choose r_i to minimise  sum_i w(c_i) * (1 - r_i)^2      # prefer 1.0x
    subject to              sum_i d_i / r_i = sum_i d_i    # window plays in original time
                            r_min <= r_i <= r_max
                            r_i >= 1.0 if c_i is meaningful speech
```

That equality constraint enforces "average real time" locally and exactly, with no debt variable and no latency-threshold test. It is also easier to test: the window-level duration error is directly measurable. And it is always feasible — if the window contains nothing but meaningful speech, the optimum is `r_i = 1.0` for all `i`, so the planner degrades to normal speed instead of accumulating delay or needing a revert branch.

**Design-arounds are arguments, not guarantees.** Equivalence doctrine and later claim amendments can erase the difference, and D2 has the same commercial purpose as the claimed method. A licence is the only way to remove the question entirely; treat D1/D2 as risk reduction pending counsel's opinion.

#### 14.6.3 Prior art worth counsel's attention

Because the application is **pending**, a **third-party pre-grant submission** of prior art is a real option if the goal is to keep the feature broadly available rather than only design around it. Candidates:

| Reference | What it discloses | Relation to claim 1 |
|---|---|---|
| Speeda, Kao et al., Stanford 2014 | per-segment rate from syllable density, pauses shortened to ~0.2 s, target overall duration | A and B in substance; no real-time transport, no latency threshold, no future-content prediction |
| AIx Speed, Kawamura & Rekimoto 2023 | per-phoneme playback speed chosen from ASR comprehension | A; no delay/threshold structure |
| CAPSC, ACM MMSys 2021 | latency-aware, content-aware playback-rate control for live streaming | P, B, C; no predicted-density decision |
| Adaptive media playout (AMP) literature, 2000s | buffer-occupancy-driven rate control for streaming | P and B/C under a different formulation |
| Silence-removal / pause-compression players | never play silence, recover the time | D in a simpler form |

These are candidates for counsel to assess, not an invalidity conclusion. The submission window and format are governed by 37 CFR 1.290; confirm the current rules before relying on it.

#### 14.6.4 Other levers

- **Licence.** Saima is a small applicant. A licence or covenant may be cheaper than a rewrite — ask before investing in D2.
- **Scope.** The record shows a US filing only. Do not rely on that without checking the family; a PCT or national-phase entry may appear.
- **Prosecution monitoring.** Claims change. Re-read them at allowance and re-run this analysis; a design that avoids today's claim 1 may not avoid the issued claim.
- **Defensive publication.** Publish the D1/D2 design with dates to build prior art against *later* filings; it cannot reach back before 2024-09-11.

#### 14.6.5 Other applications in the same space

| Publication | Title | Applicant | Filed / published | Relevance |
|---|---|---|---|---|
| US20240265933A1 | Systems and methods for intelligent playback | Dish Network Technologies India | 2024-03-27 / 2024-08-08 | Syllable-density thresholds (e.g. 6.7/6.9 syll/s), rate changes, capped speeds |
| US20230066854A1 | Setting a playback speed of media content comprising audio | Dolby Laboratories | 2021-01-06 / 2023-03-02 | Content-type/dialogue detection and switching TSM algorithms |

These are applications too; grant status was not verified. They are less close to the requested policy than US20260075269A1, but they confirm the area is being actively claimed.

#### 14.6.6 Posture

1. Do not ship §8.6 as written until counsel has reviewed claim 1 and the D2 variant.
2. Build **D1** first: it is outside the real-time preamble and covers most of the value (recorded podcasts, lectures, voicemail, meetings).
3. Prototype **D2** for live; keep the debt-integral formulation as internal research only.
4. Ask Saima for a licence in parallel — it may make the whole question moot.
5. Store the counsel memo and the chosen design with the feature, not in this note.

### 14.7 Revised recommendation

0. **P-1 (decision, before code):** pick the patent posture — **D1 offline** for the first product, **D2 receding-horizon** for live, and get counsel review of §14.6.1–14.6.2. Do not build the §8.6 debt controller into a shipping path.
1. **P0 (done in the local harness, 2026-11-05):** Bungee Basic, Signalsmith Stretch 1.3.2 and Sonic were compared on three 34–47 s clips through a 100 ms streaming harness with per-block rates. All three are real-time with zero deadline misses; Sonic uses ~26× less actuator CPU than Bungee; the Vosk gate is ~98 % of chain cost. See `playback-speed/README.md` and `playback-speed/results/report.md`.
2. **P1 (partly done):** the content gate exists as a Vosk batch call in the harness (IoU 0.94–0.95 against construction-time labels on TTS). It has **not** been measured as a block-streaming gate, and its word timestamps are uncalibrated. The planned sherpa-onnx streaming gate remains P1.
3. **P2 (partly done):** both D1 and D2 are implemented and keep duration within −6 to +30 ms of source. D2 is still a receding-horizon **simulation with full-file access**; a live implementation only sees the configured lookahead. DETF remains research-only under §14.6.
4. **P3:** add **YAMNet** or **Zencastr** for laughter/non-speech; add **Moonshine** only if the Vosk/sherpa gate is too heavy.
5. **Before launch:** licence audit of every model card and the counsel memo on §14.6.

Measured pre-screen, for the record (all numbers from this host, `playback-speed/results/results.json`):

| Actuator | Licence | Chain RTF | Actuator CPU s/h | p95 / max block | WER proxy |
|---|---|---:|---:|---:|---:|
| Bungee Basic | MPL-2.0 | 0.058 | 6.1 | 0.28 / 0.32 ms | 3.5 % med (D1) |
| Signalsmith 1.3.2 | MIT | 0.058 | 5.0 | 0.28 / 0.60 ms | 3.5 % med (D1) |
| Sonic | Apache-2.0 | 0.057 | 0.24 | 0.01 / 0.24 ms | 3.5 % med (D1) |

The pre-screen does **not** establish a WER difference between D1 and D2, and no listener has scored the output. Carry **D2 + Sonic** as the cost baseline and **D2 + Bungee** as the quality reference into the next gate. Do not choose the gate or the planner on three clips.

Do **not** start with CrisperWhisper (non-commercial weights), PodcastFillers-trained models (non-commercial annotations), AIx Speed (no code, heavy), or a neural stretcher (none was found that is permissive, real-time and low-latency).

### 14.8 Sources checked

- pbshift — <https://github.com/pbtechlab/pbshift> (MIT; README latency/API; 2026-11-04)
- sherpa-onnx — <https://github.com/k2-fsa/sherpa-onnx> (Apache-2.0; C++ streaming API, VAD, KWS, tagging)
- Vosk — <https://github.com/alphacep/vosk-api> (Apache-2.0)
- Moonshine — <https://github.com/moonshine-ai/moonshine> (MIT code and streaming models)
- CrisperWhisper — <https://github.com/nyrahealth/CrisperWhisper> (code MIT; weights CC-BY-NC-4.0 on Hugging Face)
- YAMNet ONNX — <https://huggingface.co/audiomagic/yamnet-onnx> (Apache-2.0)
- Zencastr laughter — <https://huggingface.co/zencastr/laughter-detection> (MIT)
- PodcastFillers — <https://podcastfillers.github.io/> (annotations non-commercial)
- speech-rate-meter — <https://github.com/zhitko/speech-rate-meter> (MIT)
- findsylls — <https://github.com/hjvm/findsylls> (MIT)
- Speeda — <https://andrew-liu.info/file/speeda.pdf>
- AIx Speed — <https://arxiv.org/abs/2403.02938>
- CAPSC — <https://dl.acm.org/doi/10.1145/3458305.3478437> (DOI; the publisher returns 403 to automated fetches)
- Lancaster playback-rate study — <https://www.lancaster.ac.uk/scc/about-us/news/video-streaming-speed-changes-could-help-replace-pauses-and-the-frustrating-buffering-circle>
- US20260075269A1 — <https://patents.google.com/patent/US20260075269A1/en>
- US20240265933A1 — <https://patents.google.com/patent/US20240265933A1/en>
- US20230066854A1 — <https://patents.google.com/patent/US20230066854A1/en>
