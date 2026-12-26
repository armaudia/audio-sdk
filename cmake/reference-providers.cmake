# SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
# SPDX-License-Identifier: Apache-2.0
# Developer-only reference implementations; the public release stays unchanged.
set(AS_REFERENCE_PROVIDERS "" CACHE STRING
    "Semicolon-separated task-local reference providers to compile, or all")
set(AS_REFERENCE_NAMES "")
set(AS_REFERENCE_SELECTED "")
set(AS_REFERENCE_INPUTS "")
set(AS_REFERENCE_SOURCES "")
set(AS_REFERENCE_DECLARATIONS "")
set(AS_REFERENCE_CALLS "")
set(AS_REFERENCE_IDS "speex.ns.v0;dsp.highpass80.v0")
set(AS_REFERENCE_GROUPS "AS_PROVIDER_GROUP_NOISE_VAD;AS_PROVIDER_GROUP_DYNAMICS_EQ")
function(as_reference name source prefix header registration ids group)
    list(APPEND AS_REFERENCE_NAMES "${name}")
    set(AS_REFERENCE_NAMES "${AS_REFERENCE_NAMES}" PARENT_SCOPE)
    if(NOT AS_REFERENCE_PROVIDERS STREQUAL "all" AND
       NOT name IN_LIST AS_REFERENCE_PROVIDERS)
        return()
    endif()
    set(dir "${CMAKE_CURRENT_SOURCE_DIR}/docs/task-evidence/${name}/provider")
    set(output "${CMAKE_CURRENT_BINARY_DIR}/reference-providers/${name}")
    file(MAKE_DIRECTORY "${output}")
    file(SHA256 "${dir}/${source}" ${prefix}_SOURCE_DIGEST)
    file(SHA256 "${dir}/config/config.json" ${prefix}_CONFIG_DIGEST)
    set(asset "")
    if(name STREQUAL "classical-spectral-subtraction")
        set(asset "${dir}/../fixtures/noise_profile.f32")
        file(SHA256 "${asset}" CSS_PROFILE_DIGEST)
        # Path macro is test-only; the provider receives caller-supplied bytes.
        set(CSS_PROFILE "")
    elseif(name STREQUAL "block-nlms-afc")
        set(asset "${dir}/../fixtures/reference_asset.f32")
        file(SHA256 "${asset}" AFC_REFERENCE_DIGEST)
        file(SIZE "${asset}" AFC_REFERENCE_BYTES)
    elseif(name STREQUAL "block-nlms-afc-with-margin")
        set(asset "${dir}/../fixtures/reference_loop.f32")
        file(SHA256 "${asset}" AFC_ASSET_DIGEST)
        file(SIZE "${asset}" AFC_ASSET_BYTES)
        set(AFC_REFERENCE "")
    endif()
    configure_file("${dir}/config/descriptor.h.in" "${output}/${header}" @ONLY)
    set(include_dirs "${output}")
    if(name STREQUAL "speexdsp-vad")
        list(APPEND include_dirs "${CMAKE_CURRENT_SOURCE_DIR}/third_party/speexdsp/include")
    endif()
    set_source_files_properties("${dir}/${source}" PROPERTIES
        INCLUDE_DIRECTORIES "${include_dirs}")
    # Standalone reference fixtures use their original source bytes and do
    # not inherit the production core's warnings-as-errors policy. Keep the
    # known benign warnings visible rather than modifying pinned evidence.
    if(name STREQUAL "classical-spectral-subtraction")
        set_property(SOURCE "${dir}/${source}" APPEND PROPERTY
            COMPILE_OPTIONS -Wno-error=unused-parameter)
    elseif(name STREQUAL "narrow-biquad-notch" AND CMAKE_C_COMPILER_ID STREQUAL "GNU")
        set_property(SOURCE "${dir}/${source}" APPEND PROPERTY
            COMPILE_OPTIONS -Wno-error=format-truncation)
    endif()
    # Record all source/config fragments local to the provider and the asset
    # whose digest is in the descriptor (the asset itself is not embedded).
    file(GLOB_RECURSE inputs CONFIGURE_DEPENDS
        "${dir}/*.c" "${dir}/*.h" "${dir}/*.in" "${dir}/*.json")
    if(asset)
        cmake_path(NORMAL_PATH asset)
        list(APPEND inputs "${asset}")
    endif()
    list(APPEND AS_REFERENCE_INPUTS ${inputs})
    list(APPEND AS_REFERENCE_SOURCES "${dir}/${source}")
    list(APPEND AS_REFERENCE_SELECTED "${name}")
    list(APPEND AS_REFERENCE_IDS ${ids})
    if(name STREQUAL "narrow-biquad-notch")
        string(APPEND AS_REFERENCE_DECLARATIONS
            "as_status_v0 narrow_notch_register_v0(as_registry_v0 *, double, double, char *, uint32_t, as_error_v0 *);\n")
        # Existing parameterized implementation owns a tiny process-local
        # preset table. Serialize the two deterministic adapter registrations
        # so concurrent registry creation cannot mutate it simultaneously.
        string(APPEND AS_REFERENCE_CALLS
            "    {\n        static pthread_mutex_t narrow_lock = PTHREAD_MUTEX_INITIALIZER;\n        char id[AS_MAX_PROVIDER_ID + 1u];\n        pthread_mutex_lock(&narrow_lock);\n        status = narrow_notch_register_v0(registry, 50.0, 6.0, id, sizeof(id), error);\n        if (status == AS_OK) status = narrow_notch_register_v0(registry, 60.0, 6.0, id, sizeof(id), error);\n        pthread_mutex_unlock(&narrow_lock);\n        if (status != AS_OK) return status;\n    }\n")
    elseif(name STREQUAL "feed-forward-compressor" OR name STREQUAL "de-esser")
        string(APPEND AS_REFERENCE_DECLARATIONS
            "AS_API as_status_v0 AS_CALL ${registration}(as_registry_v0 *, as_error_v0 *);\n")
        string(APPEND AS_REFERENCE_CALLS
            "    status = ${registration}(registry, error);\n    if (status != AS_OK) return status;\n")
    else()
        string(APPEND AS_REFERENCE_DECLARATIONS
            "as_status_v0 ${registration}(as_registry_v0 *, as_error_v0 *);\n")
        string(APPEND AS_REFERENCE_CALLS
            "    status = ${registration}(registry, error);\n    if (status != AS_OK) return status;\n")
    endif()
    foreach(id IN LISTS ids)
        list(APPEND AS_REFERENCE_GROUPS "${group}")
        string(APPEND AS_REFERENCE_CALLS
            "    status = as_provider_set_group_v0(registry, \"${id}\", (uint32_t)(sizeof(\"${id}\") - 1u), ${group}, error);\n    if (status != AS_OK) return status;\n")
    endforeach()
    foreach(var AS_REFERENCE_INPUTS AS_REFERENCE_SOURCES AS_REFERENCE_SELECTED
                AS_REFERENCE_IDS AS_REFERENCE_GROUPS AS_REFERENCE_DECLARATIONS AS_REFERENCE_CALLS)
        set(${var} "${${var}}" PARENT_SCOPE)
    endforeach()
endfunction()

as_reference("adaptive-energy-to-silero-cascade" "src/cascade_provider.c" "CASCADE" "cascade_descriptor.h" "adaptive_energy_to_silero_cascade_register" "detection.adaptive-energy-to-silero-cascade.refv0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("adaptive-energy-vad" "adaptive_energy_vad_provider.c" "VAD" "adaptive_descriptor.h" "adaptive_energy_vad_register" "detection.adaptive-energy-vad.refv0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("adaptive-feedback-notch" "adaptive_notch_provider.c" "ADAPTIVE" "adaptive_descriptor.h" "adaptive_notch_register" "dsp.adaptive-notch-notchref.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("adaptive-notch-with-gain-margin" "margin_provider.c" "MARGIN" "margin_descriptor.h" "margin_provider_register" "dsp.adaptive-notch-margin.marginref.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("block-nlms-afc" "src/block_nlms_afc_provider.c" "AFC" "afc_descriptor.h" "afc_provider_register" "dsp.block-nlms-afc.afcref.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("block-nlms-afc-with-margin" "src/afc_provider.c" "AFC" "afc_descriptor.h" "afc_margin_register" "dsp.block-nlms-afc-margin.reference.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("classical-spectral-subtraction" "src/css_provider.c" "CSS" "css_descriptor.h" "css_register" "css.reference.v0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("classical-wiener-denoising" "wiener_provider.c" "WIENER" "wiener_descriptor.h" "wiener_register" "enh.wiener-reference.v0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("de-esser" "de_esser_provider.c" "DE" "deesser_descriptor.h" "de_esser_register" "dsp.de-esser.ref.v0" AS_PROVIDER_GROUP_DYNAMICS_EQ)
as_reference("feed-forward-compressor" "feed_forward_compressor.c" "FFC" "compressor_descriptor.h" "feed_forward_compressor_register" "dsp.feed-forward-compressor.ref.v0" AS_PROVIDER_GROUP_DYNAMICS_EQ)
as_reference("fixed-feedback-gain-margin" "fixed_gain_provider.c" "FIXED_MARGIN" "fixed_margin_descriptor.h" "fixed_margin_provider_register" "dsp.fixed-feedback-margin.fixedref.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("fixed-rls-to-nlms-aec" "fixed_rls_nlms_provider.c" "FIXED_RLS_NLMS" "fixed_rls_nlms_descriptor.h" "fixed_rls_nlms_register" "aec.fixed-rls-nlms-reference.v0" AS_PROVIDER_GROUP_ECHO_DEREVERB)
as_reference("fixed-six-band-spectral-tilt" "src/sixband_provider.c" "SIXBAND" "sixband_descriptor.h" "sixband_register" "sixband.tilt.reference.v0" AS_PROVIDER_GROUP_DYNAMICS_EQ)
as_reference("granular-tsm" "granular_tsm_provider.c" "GRANULAR_TSM" "granular_tsm_descriptor.h" "granular_tsm_register" "rate.granular-tsm-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("logistic-feedback-gain-controller" "logistic_feedback_provider.c" "LOGISTIC" "logistic_descriptor.h" "logistic_feedback_register" "dsp.logistic-feedback-reference.v0;dsp.logistic-feedback-static.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("narrow-biquad-notch" "narrow_notch_provider.c" "NN" "narrow_notch_descriptor.h" "narrow_notch_register_v0" "dsp.narrow-notch-50-6.v0;dsp.narrow-notch-60-6.v0" AS_PROVIDER_GROUP_FEEDBACK)
as_reference("nlms-aec" "nlms_aec_provider.c" "NLMS" "nlms_descriptor.h" "nlms_aec_register" "aec.nlms-reference.v0" AS_PROVIDER_GROUP_ECHO_DEREVERB)
as_reference("ola-sola" "ola_sola_provider.c" "OLA_SOLA" "ola_sola_descriptor.h" "ola_sola_register" "rate.ola-sola-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("psola-praat" "psola_praat_provider.c" "PSOLA_PRAAT" "psola_praat_descriptor.h" "psola_praat_register" "rate.psola-praat-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("rls-aec" "rls_aec_provider.c" "RLS_AEC" "rls_aec_descriptor.h" "rls_aec_register" "aec.rls-reference.v0" AS_PROVIDER_GROUP_ECHO_DEREVERB)
as_reference("rubber-band-r3-streaming" "rubber_band_r3_streaming_provider.c" "RB3" "rubber_band_r3_streaming_descriptor.h" "rubber_band_r3_streaming_register" "rate.rubber-band-r3-streaming-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("signalsmith-stretch" "signalsmith_stretch_provider.c" "SIGNALSMITH_STRETCH" "signalsmith_stretch_descriptor.h" "signalsmith_stretch_register" "rate.signalsmith-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("soundtouch" "soundtouch_reference_provider.c" "SOUNDTOUCH_REFERENCE" "soundtouch_reference_descriptor.h" "soundtouch_reference_register" "rate.soundtouch-reference.v0" AS_PROVIDER_GROUP_TIME_SCALE_PITCH)
as_reference("speex-ns-advisory-probability" "speex_ns_advisory_provider.c" "SPEEX_NS_ADVISORY" "speex_ns_advisory_descriptor.h" "as_speex_ns_advisory_register_v0" "analysis.speex-ns-advisory-reference.v0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("speexdsp-vad" "speexdsp_vad_provider.c" "VAD" "speexdsp_vad_descriptor.h" "speexdsp_vad_register" "detection.speexdsp-vad.refv0" AS_PROVIDER_GROUP_NOISE_VAD)
as_reference("webrtc-aec3" "webrtc_aec3_provider.c" "WEBRTC_AEC3" "webrtc_aec3_descriptor.h" "webrtc_aec3_register" "aec.webrtc-aec3.synthetic.v0" AS_PROVIDER_GROUP_ECHO_DEREVERB)

if(NOT AS_REFERENCE_PROVIDERS STREQUAL "all")
    foreach(name IN LISTS AS_REFERENCE_PROVIDERS)
        if(NOT name IN_LIST AS_REFERENCE_NAMES)
            message(FATAL_ERROR "Unknown AS_REFERENCE_PROVIDERS entry: ${name}")
        endif()
    endforeach()
endif()
list(REMOVE_DUPLICATES AS_REFERENCE_INPUTS)
configure_file("${CMAKE_CURRENT_SOURCE_DIR}/cmake/reference-registry.h.in"
    "${CMAKE_CURRENT_BINARY_DIR}/reference-registry.h" @ONLY)
set(AS_EXPECTED_IDS "")
foreach(id IN LISTS AS_REFERENCE_IDS)
    string(APPEND AS_EXPECTED_IDS "    \"${id}\",\n")
endforeach()
set(AS_EXPECTED_GROUPS "")
foreach(group IN LISTS AS_REFERENCE_GROUPS)
    string(APPEND AS_EXPECTED_GROUPS "    ${group},\n")
endforeach()
configure_file("${CMAKE_CURRENT_SOURCE_DIR}/cmake/expected-provider-ids.h.in"
    "${CMAKE_CURRENT_BINARY_DIR}/expected-provider-ids.h" @ONLY)
