/* SPDX-FileCopyrightText: 2026 Tsakanyan Hovhannes
 * SPDX-License-Identifier: MPL-2.0
 */
#include "test_common.h"
#include "expected-provider-ids.h"

int main(void) {
    as_registry_v0 *registry = NULL;
    as_error_v0 error;
    as_error_v0_init(&error);
    CHECK(as_registry_create_v0(&registry, &error) == AS_OK);
    uint32_t required = 0;
    CHECK(as_query_provider_v0(registry, "speex.ns.v0", 11, NULL, 0,
                               &required) == AS_OK);
    CHECK(required > 2);
    CHECK(as_query_provider_v0(registry, "not.registered", 14, NULL, 0,
                               NULL) == AS_UNSUPPORTED);
    char id[128] = {'!'};
    CHECK(as_provider_id_at_v0(registry, 0, NULL, 0, &required) == AS_OK);
    CHECK(required == sizeof("speex.ns.v0"));
    CHECK(as_provider_id_at_v0(registry, 0, id, 1, NULL) == AS_RESOURCE_EXHAUSTED);
    CHECK(id[0] == '!');
    CHECK(as_provider_id_at_v0(registry, 0, id, sizeof(id), NULL) == AS_OK);
    CHECK(strcmp(id, "speex.ns.v0") == 0);
    CHECK(as_provider_id_at_v0(registry, 1, id, sizeof(id), NULL) == AS_OK);
    CHECK(strcmp(id, "dsp.highpass80.v0") == 0);
    const uint32_t expected_count = sizeof(kExpectedProviderIds) / sizeof(kExpectedProviderIds[0]);
    for (uint32_t i = 0; i < expected_count; ++i) {
        CHECK(as_provider_id_at_v0(registry, i, id, sizeof(id), NULL) == AS_OK);
        CHECK(strcmp(id, kExpectedProviderIds[i]) == 0);
        CHECK(as_query_provider_v0(registry, id, (uint32_t)strlen(id),
                                    NULL, 0, &required) == AS_OK);
        CHECK(required > 2);
        uint32_t group = AS_PROVIDER_GROUP_OTHER;
        uint32_t asset_count = 0;
        CHECK(as_provider_metadata_at_v0(registry, i, &group, &asset_count) == AS_OK);
        CHECK(group == kExpectedProviderGroups[i]);
        CHECK(as_provider_group_name_v0(group) != NULL);
        char descriptor[AS_MAX_CONTROL_BYTES + 1u];
        CHECK(as_query_provider_v0(registry, id, (uint32_t)strlen(id),
                                    descriptor, sizeof(descriptor), NULL) == AS_OK);
        CHECK((asset_count == 0) == (strstr(descriptor, "\"required_assets\":[]") != NULL));
    }
    CHECK(as_provider_metadata_at_v0(registry, expected_count, NULL, NULL) == AS_END_OF_STREAM);
    CHECK(as_provider_group_name_v0(UINT32_MAX) == NULL);
    CHECK(as_provider_id_at_v0(registry, expected_count, id, sizeof(id), &required) == AS_END_OF_STREAM);
    CHECK(required == 0);
    CHECK(as_registry_close_v0(&registry) == AS_OK);
    CHECK(registry == NULL);
    CHECK(as_provider_id_at_v0(registry, 0, id, sizeof(id), NULL) == AS_INVALID_ARGUMENT);
    return 0;
}
