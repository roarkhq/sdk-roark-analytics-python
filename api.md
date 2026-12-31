# Health

Types:

```python
from roark_analytics.types import HealthGetResponse
```

Methods:

- <code title="get /health">client.health.<a href="./src/roark_analytics/resources/health.py">get</a>() -> <a href="./src/roark_analytics/types/health_get_response.py">HealthGetResponse</a></code>

# Me

Types:

```python
from roark_analytics.types import (
    MeCreateAPIKeyResponse,
    MeGetResponse,
    MeListAPIKeysResponse,
    MeRevokeAPIKeyResponse,
)
```

Methods:

- <code title="post /v1/me/api-keys">client.me.<a href="./src/roark_analytics/resources/me.py">create_api_key</a>(\*\*<a href="src/roark_analytics/types/me_create_api_key_params.py">params</a>) -> <a href="./src/roark_analytics/types/me_create_api_key_response.py">MeCreateAPIKeyResponse</a></code>
- <code title="get /v1/me">client.me.<a href="./src/roark_analytics/resources/me.py">get</a>() -> <a href="./src/roark_analytics/types/me_get_response.py">MeGetResponse</a></code>
- <code title="get /v1/me/api-keys">client.me.<a href="./src/roark_analytics/resources/me.py">list_api_keys</a>(\*\*<a href="src/roark_analytics/types/me_list_api_keys_params.py">params</a>) -> <a href="./src/roark_analytics/types/me_list_api_keys_response.py">MeListAPIKeysResponse</a></code>
- <code title="delete /v1/me/api-keys/{id}">client.me.<a href="./src/roark_analytics/resources/me.py">revoke_api_key</a>(id) -> <a href="./src/roark_analytics/types/me_revoke_api_key_response.py">MeRevokeAPIKeyResponse</a></code>

# Project

Types:

```python
from roark_analytics.types import ProjectListResponse
```

Methods:

- <code title="get /v1/projects">client.project.<a href="./src/roark_analytics/resources/project.py">list</a>() -> <a href="./src/roark_analytics/types/project_list_response.py">ProjectListResponse</a></code>

# Usage

Types:

```python
from roark_analytics.types import UsageGetResponse
```

Methods:

- <code title="get /v1/usage">client.usage.<a href="./src/roark_analytics/resources/usage.py">get</a>(\*\*<a href="src/roark_analytics/types/usage_get_params.py">params</a>) -> <a href="./src/roark_analytics/types/usage_get_response.py">UsageGetResponse</a></code>

# Conversation

Types:

```python
from roark_analytics.types import ConversationGetByIDResponse
```

Methods:

- <code title="get /v1/conversation/{conversationId}">client.conversation.<a href="./src/roark_analytics/resources/conversation.py">get_by_id</a>(conversation_id) -> <a href="./src/roark_analytics/types/conversation_get_by_id_response.py">ConversationGetByIDResponse</a></code>

# Call

Types:

```python
from roark_analytics.types import (
    CallCreateResponse,
    CallListResponse,
    CallDeleteResponse,
    CallAppendToolInvocationsResponse,
    CallBatchDeleteResponse,
    CallGetByIDResponse,
    CallGetCostResponse,
    CallGetTranscriptResponse,
    CallListMetricsResponse,
    CallListSentimentRunsResponse,
    CallUpdatePropertiesResponse,
)
```

Methods:

- <code title="post /v1/call">client.call.<a href="./src/roark_analytics/resources/call.py">create</a>(\*\*<a href="src/roark_analytics/types/call_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_create_response.py">CallCreateResponse</a></code>
- <code title="get /v1/call">client.call.<a href="./src/roark_analytics/resources/call.py">list</a>(\*\*<a href="src/roark_analytics/types/call_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_list_response.py">CallListResponse</a></code>
- <code title="delete /v1/call/{callId}">client.call.<a href="./src/roark_analytics/resources/call.py">delete</a>(call_id) -> <a href="./src/roark_analytics/types/call_delete_response.py">CallDeleteResponse</a></code>
- <code title="post /v1/call/{callId}/tool-invocations">client.call.<a href="./src/roark_analytics/resources/call.py">append_tool_invocations</a>(call_id, \*\*<a href="src/roark_analytics/types/call_append_tool_invocations_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_append_tool_invocations_response.py">CallAppendToolInvocationsResponse</a></code>
- <code title="post /v1/call/batch-delete">client.call.<a href="./src/roark_analytics/resources/call.py">batch_delete</a>(\*\*<a href="src/roark_analytics/types/call_batch_delete_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_batch_delete_response.py">CallBatchDeleteResponse</a></code>
- <code title="get /v1/call/{callId}">client.call.<a href="./src/roark_analytics/resources/call.py">get_by_id</a>(call_id) -> <a href="./src/roark_analytics/types/call_get_by_id_response.py">CallGetByIDResponse</a></code>
- <code title="get /v1/call/{callId}/cost">client.call.<a href="./src/roark_analytics/resources/call.py">get_cost</a>(call_id) -> <a href="./src/roark_analytics/types/call_get_cost_response.py">CallGetCostResponse</a></code>
- <code title="get /v1/call/{callId}/transcript">client.call.<a href="./src/roark_analytics/resources/call.py">get_transcript</a>(call_id, \*\*<a href="src/roark_analytics/types/call_get_transcript_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_get_transcript_response.py">CallGetTranscriptResponse</a></code>
- <code title="get /v1/call/{callId}/metrics">client.call.<a href="./src/roark_analytics/resources/call.py">list_metrics</a>(call_id, \*\*<a href="src/roark_analytics/types/call_list_metrics_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_list_metrics_response.py">CallListMetricsResponse</a></code>
- <code title="get /v1/call/{callId}/sentiment-run">client.call.<a href="./src/roark_analytics/resources/call.py">list_sentiment_runs</a>(call_id) -> <a href="./src/roark_analytics/types/call_list_sentiment_runs_response.py">CallListSentimentRunsResponse</a></code>
- <code title="patch /v1/call/{callId}/properties">client.call.<a href="./src/roark_analytics/resources/call.py">update_properties</a>(call_id, \*\*<a href="src/roark_analytics/types/call_update_properties_params.py">params</a>) -> <a href="./src/roark_analytics/types/call_update_properties_response.py">CallUpdatePropertiesResponse</a></code>

# Analytics

Types:

```python
from roark_analytics.types import AnalyticsGetSchemaResponse, AnalyticsQueryResponse
```

Methods:

- <code title="get /v1/analytics/schema">client.analytics.<a href="./src/roark_analytics/resources/analytics.py">get_schema</a>() -> <a href="./src/roark_analytics/types/analytics_get_schema_response.py">AnalyticsGetSchemaResponse</a></code>
- <code title="post /v1/analytics/query">client.analytics.<a href="./src/roark_analytics/resources/analytics.py">query</a>(\*\*<a href="src/roark_analytics/types/analytics_query_params.py">params</a>) -> <a href="./src/roark_analytics/types/analytics_query_response.py">AnalyticsQueryResponse</a></code>

# Dashboard

Types:

```python
from roark_analytics.types import (
    DashboardCreateResponse,
    DashboardUpdateResponse,
    DashboardListResponse,
    DashboardDeleteResponse,
    DashboardCreateWidgetResponse,
    DashboardDeleteWidgetResponse,
    DashboardGetByIDResponse,
    DashboardGetDataResponse,
    DashboardGetWidgetDataResponse,
    DashboardUpdateWidgetResponse,
)
```

Methods:

- <code title="post /v1/dashboard">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">create</a>(\*\*<a href="src/roark_analytics/types/dashboard_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_create_response.py">DashboardCreateResponse</a></code>
- <code title="put /v1/dashboard/{dashboardId}">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">update</a>(dashboard_id, \*\*<a href="src/roark_analytics/types/dashboard_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_update_response.py">DashboardUpdateResponse</a></code>
- <code title="get /v1/dashboard">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">list</a>() -> <a href="./src/roark_analytics/types/dashboard_list_response.py">DashboardListResponse</a></code>
- <code title="delete /v1/dashboard/{dashboardId}">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">delete</a>(dashboard_id) -> <a href="./src/roark_analytics/types/dashboard_delete_response.py">DashboardDeleteResponse</a></code>
- <code title="post /v1/dashboard/{dashboardId}/widget">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">create_widget</a>(dashboard_id, \*\*<a href="src/roark_analytics/types/dashboard_create_widget_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_create_widget_response.py">DashboardCreateWidgetResponse</a></code>
- <code title="delete /v1/dashboard/{dashboardId}/widget/{widgetId}">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">delete_widget</a>(widget_id, \*\*<a href="src/roark_analytics/types/dashboard_delete_widget_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_delete_widget_response.py">DashboardDeleteWidgetResponse</a></code>
- <code title="get /v1/dashboard/{dashboardId}">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">get_by_id</a>(dashboard_id) -> <a href="./src/roark_analytics/types/dashboard_get_by_id_response.py">DashboardGetByIDResponse</a></code>
- <code title="get /v1/dashboard/{dashboardId}/data">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">get_data</a>(dashboard_id, \*\*<a href="src/roark_analytics/types/dashboard_get_data_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_get_data_response.py">DashboardGetDataResponse</a></code>
- <code title="get /v1/dashboard/{dashboardId}/widget/{widgetId}/data">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">get_widget_data</a>(widget_id, \*\*<a href="src/roark_analytics/types/dashboard_get_widget_data_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_get_widget_data_response.py">DashboardGetWidgetDataResponse</a></code>
- <code title="put /v1/dashboard/{dashboardId}/widget/{widgetId}">client.dashboard.<a href="./src/roark_analytics/resources/dashboard.py">update_widget</a>(widget_id, \*\*<a href="src/roark_analytics/types/dashboard_update_widget_params.py">params</a>) -> <a href="./src/roark_analytics/types/dashboard_update_widget_response.py">DashboardUpdateWidgetResponse</a></code>

# LiveReport

Types:

```python
from roark_analytics.types import (
    LiveReportDocumentDetail,
    LiveReportCreateResponse,
    LiveReportUpdateResponse,
    LiveReportListResponse,
    LiveReportDeleteResponse,
    LiveReportGetByIDResponse,
    LiveReportGetDocumentResponse,
    LiveReportListDocumentsResponse,
    LiveReportRunResponse,
)
```

Methods:

- <code title="post /v1/live-report">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">create</a>(\*\*<a href="src/roark_analytics/types/live_report_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_create_response.py">LiveReportCreateResponse</a></code>
- <code title="patch /v1/live-report/{reportId}">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">update</a>(report_id, \*\*<a href="src/roark_analytics/types/live_report_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_update_response.py">LiveReportUpdateResponse</a></code>
- <code title="get /v1/live-report">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">list</a>(\*\*<a href="src/roark_analytics/types/live_report_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_list_response.py">LiveReportListResponse</a></code>
- <code title="delete /v1/live-report/{reportId}">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">delete</a>(report_id) -> <a href="./src/roark_analytics/types/live_report_delete_response.py">LiveReportDeleteResponse</a></code>
- <code title="get /v1/live-report/{reportId}">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">get_by_id</a>(report_id) -> <a href="./src/roark_analytics/types/live_report_get_by_id_response.py">LiveReportGetByIDResponse</a></code>
- <code title="get /v1/live-report/{reportId}/document/{documentId}">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">get_document</a>(document_id, \*\*<a href="src/roark_analytics/types/live_report_get_document_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_get_document_response.py">LiveReportGetDocumentResponse</a></code>
- <code title="get /v1/live-report/{reportId}/document">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">list_documents</a>(report_id, \*\*<a href="src/roark_analytics/types/live_report_list_documents_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_list_documents_response.py">LiveReportListDocumentsResponse</a></code>
- <code title="post /v1/live-report/{reportId}/generate">client.live_report.<a href="./src/roark_analytics/resources/live_report.py">run</a>(report_id, \*\*<a href="src/roark_analytics/types/live_report_run_params.py">params</a>) -> <a href="./src/roark_analytics/types/live_report_run_response.py">LiveReportRunResponse</a></code>

# Metric

Types:

```python
from roark_analytics.types import (
    MetricCreateDefinitionResponse,
    MetricCreatePronunciationListResponse,
    MetricDeletePronunciationListResponse,
    MetricGetPronunciationListResponse,
    MetricListDefinitionsResponse,
    MetricListPronunciationListsResponse,
    MetricReplacePronunciationListEntriesResponse,
    MetricUpdateDefinitionResponse,
    MetricUpdatePronunciationListResponse,
)
```

Methods:

- <code title="post /v1/metric/definitions">client.metric.<a href="./src/roark_analytics/resources/metric.py">create_definition</a>(\*\*<a href="src/roark_analytics/types/metric_create_definition_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_create_definition_response.py">MetricCreateDefinitionResponse</a></code>
- <code title="post /v1/metric/pronunciation-lists">client.metric.<a href="./src/roark_analytics/resources/metric.py">create_pronunciation_list</a>(\*\*<a href="src/roark_analytics/types/metric_create_pronunciation_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_create_pronunciation_list_response.py">MetricCreatePronunciationListResponse</a></code>
- <code title="delete /v1/metric/pronunciation-lists/{listId}">client.metric.<a href="./src/roark_analytics/resources/metric.py">delete_pronunciation_list</a>(list_id) -> <a href="./src/roark_analytics/types/metric_delete_pronunciation_list_response.py">MetricDeletePronunciationListResponse</a></code>
- <code title="get /v1/metric/pronunciation-lists/{listId}">client.metric.<a href="./src/roark_analytics/resources/metric.py">get_pronunciation_list</a>(list_id) -> <a href="./src/roark_analytics/types/metric_get_pronunciation_list_response.py">MetricGetPronunciationListResponse</a></code>
- <code title="get /v1/metric/definitions">client.metric.<a href="./src/roark_analytics/resources/metric.py">list_definitions</a>(\*\*<a href="src/roark_analytics/types/metric_list_definitions_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_list_definitions_response.py">MetricListDefinitionsResponse</a></code>
- <code title="get /v1/metric/pronunciation-lists">client.metric.<a href="./src/roark_analytics/resources/metric.py">list_pronunciation_lists</a>(\*\*<a href="src/roark_analytics/types/metric_list_pronunciation_lists_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_list_pronunciation_lists_response.py">MetricListPronunciationListsResponse</a></code>
- <code title="put /v1/metric/pronunciation-lists/{listId}/entries">client.metric.<a href="./src/roark_analytics/resources/metric.py">replace_pronunciation_list_entries</a>(list_id, \*\*<a href="src/roark_analytics/types/metric_replace_pronunciation_list_entries_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_replace_pronunciation_list_entries_response.py">MetricReplacePronunciationListEntriesResponse</a></code>
- <code title="put /v1/metric/definitions/{idOrSlug}">client.metric.<a href="./src/roark_analytics/resources/metric.py">update_definition</a>(id_or_slug, \*\*<a href="src/roark_analytics/types/metric_update_definition_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_update_definition_response.py">MetricUpdateDefinitionResponse</a></code>
- <code title="put /v1/metric/pronunciation-lists/{listId}">client.metric.<a href="./src/roark_analytics/resources/metric.py">update_pronunciation_list</a>(list_id, \*\*<a href="src/roark_analytics/types/metric_update_pronunciation_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_update_pronunciation_list_response.py">MetricUpdatePronunciationListResponse</a></code>

# MetricPolicy

Types:

```python
from roark_analytics.types import (
    MetricPolicyCreateResponse,
    MetricPolicyUpdateResponse,
    MetricPolicyListResponse,
    MetricPolicyDeleteResponse,
    MetricPolicyGetByIDResponse,
)
```

Methods:

- <code title="post /v1/metric/policies">client.metric_policy.<a href="./src/roark_analytics/resources/metric_policy.py">create</a>(\*\*<a href="src/roark_analytics/types/metric_policy_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_policy_create_response.py">MetricPolicyCreateResponse</a></code>
- <code title="put /v1/metric/policies/{policyId}">client.metric_policy.<a href="./src/roark_analytics/resources/metric_policy.py">update</a>(policy_id, \*\*<a href="src/roark_analytics/types/metric_policy_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_policy_update_response.py">MetricPolicyUpdateResponse</a></code>
- <code title="get /v1/metric/policies">client.metric_policy.<a href="./src/roark_analytics/resources/metric_policy.py">list</a>(\*\*<a href="src/roark_analytics/types/metric_policy_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_policy_list_response.py">MetricPolicyListResponse</a></code>
- <code title="delete /v1/metric/policies/{policyId}">client.metric_policy.<a href="./src/roark_analytics/resources/metric_policy.py">delete</a>(policy_id) -> <a href="./src/roark_analytics/types/metric_policy_delete_response.py">MetricPolicyDeleteResponse</a></code>
- <code title="get /v1/metric/policies/{policyId}">client.metric_policy.<a href="./src/roark_analytics/resources/metric_policy.py">get_by_id</a>(policy_id) -> <a href="./src/roark_analytics/types/metric_policy_get_by_id_response.py">MetricPolicyGetByIDResponse</a></code>

# VoiceCompliance

Types:

```python
from roark_analytics.types import VoiceComplianceUpdateResponse, VoiceComplianceGetResponse
```

Methods:

- <code title="put /v1/voice-compliance">client.voice_compliance.<a href="./src/roark_analytics/resources/voice_compliance.py">update</a>(\*\*<a href="src/roark_analytics/types/voice_compliance_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/voice_compliance_update_response.py">VoiceComplianceUpdateResponse</a></code>
- <code title="get /v1/voice-compliance">client.voice_compliance.<a href="./src/roark_analytics/resources/voice_compliance.py">get</a>() -> <a href="./src/roark_analytics/types/voice_compliance_get_response.py">VoiceComplianceGetResponse</a></code>

# MetricCollectionJob

Types:

```python
from roark_analytics.types import (
    MetricCollectionJobCreateResponse,
    MetricCollectionJobListResponse,
    MetricCollectionJobCancelResponse,
    MetricCollectionJobEstimateResponse,
    MetricCollectionJobGetByIDResponse,
)
```

Methods:

- <code title="post /v1/metric/collection-jobs">client.metric_collection_job.<a href="./src/roark_analytics/resources/metric_collection_job.py">create</a>(\*\*<a href="src/roark_analytics/types/metric_collection_job_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_collection_job_create_response.py">MetricCollectionJobCreateResponse</a></code>
- <code title="get /v1/metric/collection-jobs">client.metric_collection_job.<a href="./src/roark_analytics/resources/metric_collection_job.py">list</a>(\*\*<a href="src/roark_analytics/types/metric_collection_job_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_collection_job_list_response.py">MetricCollectionJobListResponse</a></code>
- <code title="post /v1/metric/collection-jobs/{jobId}/cancel">client.metric_collection_job.<a href="./src/roark_analytics/resources/metric_collection_job.py">cancel</a>(job_id) -> <a href="./src/roark_analytics/types/metric_collection_job_cancel_response.py">MetricCollectionJobCancelResponse</a></code>
- <code title="post /v1/metric/collection-jobs/estimate">client.metric_collection_job.<a href="./src/roark_analytics/resources/metric_collection_job.py">estimate</a>(\*\*<a href="src/roark_analytics/types/metric_collection_job_estimate_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_collection_job_estimate_response.py">MetricCollectionJobEstimateResponse</a></code>
- <code title="get /v1/metric/collection-jobs/{jobId}">client.metric_collection_job.<a href="./src/roark_analytics/resources/metric_collection_job.py">get_by_id</a>(job_id) -> <a href="./src/roark_analytics/types/metric_collection_job_get_by_id_response.py">MetricCollectionJobGetByIDResponse</a></code>

# MetricVariant

Types:

```python
from roark_analytics.types import (
    MetricVariantCreateResponse,
    MetricVariantUpdateResponse,
    MetricVariantListResponse,
    MetricVariantDeleteResponse,
    MetricVariantGetByIDResponse,
)
```

Methods:

- <code title="post /v1/metric/definitions/{idOrSlug}/variants">client.metric_variant.<a href="./src/roark_analytics/resources/metric_variant.py">create</a>(id_or_slug, \*\*<a href="src/roark_analytics/types/metric_variant_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_variant_create_response.py">MetricVariantCreateResponse</a></code>
- <code title="put /v1/metric/definitions/{idOrSlug}/variants/{variantId}">client.metric_variant.<a href="./src/roark_analytics/resources/metric_variant.py">update</a>(variant_id, \*\*<a href="src/roark_analytics/types/metric_variant_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_variant_update_response.py">MetricVariantUpdateResponse</a></code>
- <code title="get /v1/metric/definitions/{idOrSlug}/variants">client.metric_variant.<a href="./src/roark_analytics/resources/metric_variant.py">list</a>(id_or_slug) -> <a href="./src/roark_analytics/types/metric_variant_list_response.py">MetricVariantListResponse</a></code>
- <code title="delete /v1/metric/definitions/{idOrSlug}/variants/{variantId}">client.metric_variant.<a href="./src/roark_analytics/resources/metric_variant.py">delete</a>(variant_id, \*\*<a href="src/roark_analytics/types/metric_variant_delete_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_variant_delete_response.py">MetricVariantDeleteResponse</a></code>
- <code title="get /v1/metric/definitions/{idOrSlug}/variants/{variantId}">client.metric_variant.<a href="./src/roark_analytics/resources/metric_variant.py">get_by_id</a>(variant_id, \*\*<a href="src/roark_analytics/types/metric_variant_get_by_id_params.py">params</a>) -> <a href="./src/roark_analytics/types/metric_variant_get_by_id_response.py">MetricVariantGetByIDResponse</a></code>

# Simulation

Types:

```python
from roark_analytics.types import (
    SimulationAnswerResourceGenerationResponse,
    SimulationCancelResourceGenerationResponse,
    SimulationGenerateResourcesResponse,
    SimulationGetResourceGenerationResponse,
    SimulationGuideResourceGenerationResponse,
    SimulationListResourceGenerationsResponse,
    SimulationMockToolResponse,
    SimulationRunResponse,
)
```

Methods:

- <code title="post /v1/simulation/generations/resources/{generationId}/answer">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">answer_resource_generation</a>(generation_id, \*\*<a href="src/roark_analytics/types/simulation_answer_resource_generation_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_answer_resource_generation_response.py">SimulationAnswerResourceGenerationResponse</a></code>
- <code title="post /v1/simulation/generations/resources/{generationId}/cancel">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">cancel_resource_generation</a>(generation_id) -> <a href="./src/roark_analytics/types/simulation_cancel_resource_generation_response.py">SimulationCancelResourceGenerationResponse</a></code>
- <code title="post /v1/simulation/generations/resources">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">generate_resources</a>(\*\*<a href="src/roark_analytics/types/simulation_generate_resources_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_generate_resources_response.py">SimulationGenerateResourcesResponse</a></code>
- <code title="get /v1/simulation/generations/resources/{generationId}">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">get_resource_generation</a>(generation_id) -> <a href="./src/roark_analytics/types/simulation_get_resource_generation_response.py">SimulationGetResourceGenerationResponse</a></code>
- <code title="post /v1/simulation/generations/resources/{generationId}/guidance">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">guide_resource_generation</a>(generation_id, \*\*<a href="src/roark_analytics/types/simulation_guide_resource_generation_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_guide_resource_generation_response.py">SimulationGuideResourceGenerationResponse</a></code>
- <code title="get /v1/simulation/generations/resources">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">list_resource_generations</a>(\*\*<a href="src/roark_analytics/types/simulation_list_resource_generations_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_list_resource_generations_response.py">SimulationListResourceGenerationsResponse</a></code>
- <code title="post /v1/simulation/tool-mock">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">mock_tool</a>(\*\*<a href="src/roark_analytics/types/simulation_mock_tool_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_mock_tool_response.py">SimulationMockToolResponse</a></code>
- <code title="post /v1/simulation/run">client.simulation.<a href="./src/roark_analytics/resources/simulation.py">run</a>(\*\*<a href="src/roark_analytics/types/simulation_run_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_response.py">SimulationRunResponse</a></code>

# SimulationJob

Types:

```python
from roark_analytics.types import SimulationJobGetByIDResponse, SimulationJobLookupResponse
```

Methods:

- <code title="get /v1/simulation/job/{jobId}">client.simulation_job.<a href="./src/roark_analytics/resources/simulation_job.py">get_by_id</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_job_get_by_id_response.py">SimulationJobGetByIDResponse</a></code>
- <code title="get /v1/simulation/job/lookup">client.simulation_job.<a href="./src/roark_analytics/resources/simulation_job.py">lookup</a>(\*\*<a href="src/roark_analytics/types/simulation_job_lookup_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_job_lookup_response.py">SimulationJobLookupResponse</a></code>

# SimulationJobToolMock

Types:

```python
from roark_analytics.types import SimulationJobToolMockListResponse
```

Methods:

- <code title="get /v1/simulation/job/{jobId}/tool-mock">client.simulation_job_tool_mock.<a href="./src/roark_analytics/resources/simulation_job_tool_mock.py">list</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_job_tool_mock_list_response.py">SimulationJobToolMockListResponse</a></code>

# SimulationAudioClip

Types:

```python
from roark_analytics.types import SimulationAudioClipListResponse
```

Methods:

- <code title="get /v1/simulation/audio-clip">client.simulation_audio_clip.<a href="./src/roark_analytics/resources/simulation_audio_clip.py">list</a>() -> <a href="./src/roark_analytics/types/simulation_audio_clip_list_response.py">SimulationAudioClipListResponse</a></code>

# SimulationPhoneNumber

Types:

```python
from roark_analytics.types import SimulationPhoneNumberListResponse
```

Methods:

- <code title="get /v1/simulation/phone-number">client.simulation_phone_number.<a href="./src/roark_analytics/resources/simulation_phone_number.py">list</a>() -> <a href="./src/roark_analytics/types/simulation_phone_number_list_response.py">SimulationPhoneNumberListResponse</a></code>

# SimulationToolFixture

Types:

```python
from roark_analytics.types import (
    SimulationToolFixtureCreateResponse,
    SimulationToolFixtureUpdateResponse,
    SimulationToolFixtureListResponse,
    SimulationToolFixtureDeleteResponse,
)
```

Methods:

- <code title="post /v1/simulation/tool-fixture">client.simulation_tool_fixture.<a href="./src/roark_analytics/resources/simulation_tool_fixture.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_tool_fixture_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_tool_fixture_create_response.py">SimulationToolFixtureCreateResponse</a></code>
- <code title="put /v1/simulation/tool-fixture/{fixtureId}">client.simulation_tool_fixture.<a href="./src/roark_analytics/resources/simulation_tool_fixture.py">update</a>(fixture_id, \*\*<a href="src/roark_analytics/types/simulation_tool_fixture_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_tool_fixture_update_response.py">SimulationToolFixtureUpdateResponse</a></code>
- <code title="get /v1/simulation/tool-fixture">client.simulation_tool_fixture.<a href="./src/roark_analytics/resources/simulation_tool_fixture.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_tool_fixture_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_tool_fixture_list_response.py">SimulationToolFixtureListResponse</a></code>
- <code title="delete /v1/simulation/tool-fixture/{fixtureId}">client.simulation_tool_fixture.<a href="./src/roark_analytics/resources/simulation_tool_fixture.py">delete</a>(fixture_id) -> <a href="./src/roark_analytics/types/simulation_tool_fixture_delete_response.py">SimulationToolFixtureDeleteResponse</a></code>

# SimulationGroup

Types:

```python
from roark_analytics.types import (
    SimulationGroupCreateResponse,
    SimulationGroupUpdateResponse,
    SimulationGroupListResponse,
    SimulationGroupDeleteResponse,
    SimulationGroupGetByIDResponse,
    SimulationGroupRunResponse,
)
```

Methods:

- <code title="post /v1/simulation/group">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_group_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_group_create_response.py">SimulationGroupCreateResponse</a></code>
- <code title="put /v1/simulation/group/{groupId}">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">update</a>(group_id, \*\*<a href="src/roark_analytics/types/simulation_group_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_group_update_response.py">SimulationGroupUpdateResponse</a></code>
- <code title="get /v1/simulation/group">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_group_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_group_list_response.py">SimulationGroupListResponse</a></code>
- <code title="delete /v1/simulation/group/{groupId}">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">delete</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_group_delete_response.py">SimulationGroupDeleteResponse</a></code>
- <code title="get /v1/simulation/group/{groupId}">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">get_by_id</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_group_get_by_id_response.py">SimulationGroupGetByIDResponse</a></code>
- <code title="post /v1/simulation/group/{groupId}/run">client.simulation_group.<a href="./src/roark_analytics/resources/simulation_group.py">run</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_group_run_response.py">SimulationGroupRunResponse</a></code>

# SimulationRunGroup

Types:

```python
from roark_analytics.types import (
    SimulationRunGroupCreateResponse,
    SimulationRunGroupListResponse,
    SimulationRunGroupDeleteResponse,
    SimulationRunGroupGetByIDResponse,
    SimulationRunGroupRegenerateReportResponse,
)
```

Methods:

- <code title="post /v1/simulation/run-group">client.simulation_run_group.<a href="./src/roark_analytics/resources/simulation_run_group.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_run_group_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_group_create_response.py">SimulationRunGroupCreateResponse</a></code>
- <code title="get /v1/simulation/run-group">client.simulation_run_group.<a href="./src/roark_analytics/resources/simulation_run_group.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_run_group_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_group_list_response.py">SimulationRunGroupListResponse</a></code>
- <code title="delete /v1/simulation/run-group/{groupId}">client.simulation_run_group.<a href="./src/roark_analytics/resources/simulation_run_group.py">delete</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_run_group_delete_response.py">SimulationRunGroupDeleteResponse</a></code>
- <code title="get /v1/simulation/run-group/{groupId}">client.simulation_run_group.<a href="./src/roark_analytics/resources/simulation_run_group.py">get_by_id</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_run_group_get_by_id_response.py">SimulationRunGroupGetByIDResponse</a></code>
- <code title="post /v1/simulation/run-group/{groupId}/report">client.simulation_run_group.<a href="./src/roark_analytics/resources/simulation_run_group.py">regenerate_report</a>(group_id) -> <a href="./src/roark_analytics/types/simulation_run_group_regenerate_report_response.py">SimulationRunGroupRegenerateReportResponse</a></code>

# SimulationRunPlan

Types:

```python
from roark_analytics.types import (
    SimulationRunPlanCreateResponse,
    SimulationRunPlanUpdateResponse,
    SimulationRunPlanListResponse,
    SimulationRunPlanDeleteResponse,
    SimulationRunPlanGetByIDResponse,
)
```

Methods:

- <code title="post /v1/simulation/plan">client.simulation_run_plan.<a href="./src/roark_analytics/resources/simulation_run_plan.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_run_plan_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_create_response.py">SimulationRunPlanCreateResponse</a></code>
- <code title="put /v1/simulation/plan/{planId}">client.simulation_run_plan.<a href="./src/roark_analytics/resources/simulation_run_plan.py">update</a>(plan_id, \*\*<a href="src/roark_analytics/types/simulation_run_plan_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_update_response.py">SimulationRunPlanUpdateResponse</a></code>
- <code title="get /v1/simulation/plan">client.simulation_run_plan.<a href="./src/roark_analytics/resources/simulation_run_plan.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_run_plan_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_list_response.py">SimulationRunPlanListResponse</a></code>
- <code title="delete /v1/simulation/plan/{planId}">client.simulation_run_plan.<a href="./src/roark_analytics/resources/simulation_run_plan.py">delete</a>(plan_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_delete_response.py">SimulationRunPlanDeleteResponse</a></code>
- <code title="get /v1/simulation/plan/{planId}">client.simulation_run_plan.<a href="./src/roark_analytics/resources/simulation_run_plan.py">get_by_id</a>(plan_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_get_by_id_response.py">SimulationRunPlanGetByIDResponse</a></code>

# SimulationRunPlanJob

Types:

```python
from roark_analytics.types import (
    SimulationRunPlanJobListResponse,
    SimulationRunPlanJobDeleteResponse,
    SimulationRunPlanJobCancelResponse,
    SimulationRunPlanJobCreateDebriefResponse,
    SimulationRunPlanJobGetByIDResponse,
    SimulationRunPlanJobGetCostResponse,
    SimulationRunPlanJobGetRescoreResponse,
    SimulationRunPlanJobGetResultsResponse,
    SimulationRunPlanJobRescoreResponse,
    SimulationRunPlanJobStartResponse,
)
```

Methods:

- <code title="get /v1/simulation/plan/jobs">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_run_plan_job_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_list_response.py">SimulationRunPlanJobListResponse</a></code>
- <code title="delete /v1/simulation/plan/job/{jobId}">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">delete</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_delete_response.py">SimulationRunPlanJobDeleteResponse</a></code>
- <code title="post /v1/simulation/plan/job/{jobId}/cancel">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">cancel</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_cancel_response.py">SimulationRunPlanJobCancelResponse</a></code>
- <code title="post /v1/simulation/plan/job/{jobId}/debrief">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">create_debrief</a>(job_id, \*\*<a href="src/roark_analytics/types/simulation_run_plan_job_create_debrief_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_create_debrief_response.py">SimulationRunPlanJobCreateDebriefResponse</a></code>
- <code title="get /v1/simulation/plan/job/{jobId}">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">get_by_id</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_get_by_id_response.py">SimulationRunPlanJobGetByIDResponse</a></code>
- <code title="get /v1/simulation/plan/job/{jobId}/cost">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">get_cost</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_get_cost_response.py">SimulationRunPlanJobGetCostResponse</a></code>
- <code title="get /v1/simulation/plan/job/{jobId}/rescore">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">get_rescore</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_get_rescore_response.py">SimulationRunPlanJobGetRescoreResponse</a></code>
- <code title="get /v1/simulation/plan/job/{jobId}/results">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">get_results</a>(job_id, \*\*<a href="src/roark_analytics/types/simulation_run_plan_job_get_results_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_get_results_response.py">SimulationRunPlanJobGetResultsResponse</a></code>
- <code title="post /v1/simulation/plan/job/{jobId}/rescore">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">rescore</a>(job_id) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_rescore_response.py">SimulationRunPlanJobRescoreResponse</a></code>
- <code title="post /v1/simulation/plan/{planId}/job">client.simulation_run_plan_job.<a href="./src/roark_analytics/resources/simulation_run_plan_job.py">start</a>(plan_id, \*\*<a href="src/roark_analytics/types/simulation_run_plan_job_start_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_run_plan_job_start_response.py">SimulationRunPlanJobStartResponse</a></code>

# SimulationAutoOptimization

Types:

```python
from roark_analytics.types import (
    SimulationAutoOptimizationListResponse,
    SimulationAutoOptimizationCancelResponse,
    SimulationAutoOptimizationGetByIDResponse,
    SimulationAutoOptimizationStartResponse,
)
```

Methods:

- <code title="get /v1/simulation/auto-optimization">client.simulation_auto_optimization.<a href="./src/roark_analytics/resources/simulation_auto_optimization.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_auto_optimization_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_auto_optimization_list_response.py">SimulationAutoOptimizationListResponse</a></code>
- <code title="post /v1/simulation/auto-optimization/{autoOptimizationId}/cancel">client.simulation_auto_optimization.<a href="./src/roark_analytics/resources/simulation_auto_optimization.py">cancel</a>(auto_optimization_id) -> <a href="./src/roark_analytics/types/simulation_auto_optimization_cancel_response.py">SimulationAutoOptimizationCancelResponse</a></code>
- <code title="get /v1/simulation/auto-optimization/{autoOptimizationId}">client.simulation_auto_optimization.<a href="./src/roark_analytics/resources/simulation_auto_optimization.py">get_by_id</a>(auto_optimization_id) -> <a href="./src/roark_analytics/types/simulation_auto_optimization_get_by_id_response.py">SimulationAutoOptimizationGetByIDResponse</a></code>
- <code title="post /v1/simulation/auto-optimization">client.simulation_auto_optimization.<a href="./src/roark_analytics/resources/simulation_auto_optimization.py">start</a>(\*\*<a href="src/roark_analytics/types/simulation_auto_optimization_start_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_auto_optimization_start_response.py">SimulationAutoOptimizationStartResponse</a></code>

# SimulationPersona

Types:

```python
from roark_analytics.types import (
    SimulationPersonaCreateResponse,
    SimulationPersonaUpdateResponse,
    SimulationPersonaListResponse,
    SimulationPersonaGetByIDResponse,
)
```

Methods:

- <code title="post /v1/persona">client.simulation_persona.<a href="./src/roark_analytics/resources/simulation_persona.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_persona_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_persona_create_response.py">SimulationPersonaCreateResponse</a></code>
- <code title="put /v1/persona/{personaId}">client.simulation_persona.<a href="./src/roark_analytics/resources/simulation_persona.py">update</a>(persona_id, \*\*<a href="src/roark_analytics/types/simulation_persona_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_persona_update_response.py">SimulationPersonaUpdateResponse</a></code>
- <code title="get /v1/persona">client.simulation_persona.<a href="./src/roark_analytics/resources/simulation_persona.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_persona_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_persona_list_response.py">SimulationPersonaListResponse</a></code>
- <code title="get /v1/persona/{personaId}">client.simulation_persona.<a href="./src/roark_analytics/resources/simulation_persona.py">get_by_id</a>(persona_id) -> <a href="./src/roark_analytics/types/simulation_persona_get_by_id_response.py">SimulationPersonaGetByIDResponse</a></code>

# Customer

Types:

```python
from roark_analytics.types import (
    CustomerListResponse,
    CustomerDeleteResponse,
    CustomerClearAttributeResponse,
    CustomerCreateFieldResponse,
    CustomerDeleteFieldResponse,
    CustomerGetByIDResponse,
    CustomerListConversationsResponse,
    CustomerListFieldsResponse,
    CustomerSetAttributeResponse,
    CustomerUnlockAttributeResponse,
    CustomerUpdateFieldResponse,
    CustomerUpdateNotesResponse,
)
```

Methods:

- <code title="get /v1/customer">client.customer.<a href="./src/roark_analytics/resources/customer.py">list</a>(\*\*<a href="src/roark_analytics/types/customer_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_list_response.py">CustomerListResponse</a></code>
- <code title="delete /v1/customer/{customerProfileId}">client.customer.<a href="./src/roark_analytics/resources/customer.py">delete</a>(customer_profile_id) -> <a href="./src/roark_analytics/types/customer_delete_response.py">CustomerDeleteResponse</a></code>
- <code title="delete /v1/customer/{customerProfileId}/attributes/{key}">client.customer.<a href="./src/roark_analytics/resources/customer.py">clear_attribute</a>(key, \*\*<a href="src/roark_analytics/types/customer_clear_attribute_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_clear_attribute_response.py">CustomerClearAttributeResponse</a></code>
- <code title="post /v1/customer/fields">client.customer.<a href="./src/roark_analytics/resources/customer.py">create_field</a>(\*\*<a href="src/roark_analytics/types/customer_create_field_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_create_field_response.py">CustomerCreateFieldResponse</a></code>
- <code title="delete /v1/customer/fields/{key}">client.customer.<a href="./src/roark_analytics/resources/customer.py">delete_field</a>(key) -> <a href="./src/roark_analytics/types/customer_delete_field_response.py">CustomerDeleteFieldResponse</a></code>
- <code title="get /v1/customer/{customerProfileId}">client.customer.<a href="./src/roark_analytics/resources/customer.py">get_by_id</a>(customer_profile_id) -> <a href="./src/roark_analytics/types/customer_get_by_id_response.py">CustomerGetByIDResponse</a></code>
- <code title="get /v1/customer/{customerProfileId}/conversations">client.customer.<a href="./src/roark_analytics/resources/customer.py">list_conversations</a>(customer_profile_id, \*\*<a href="src/roark_analytics/types/customer_list_conversations_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_list_conversations_response.py">CustomerListConversationsResponse</a></code>
- <code title="get /v1/customer/fields">client.customer.<a href="./src/roark_analytics/resources/customer.py">list_fields</a>() -> <a href="./src/roark_analytics/types/customer_list_fields_response.py">CustomerListFieldsResponse</a></code>
- <code title="put /v1/customer/{customerProfileId}/attributes/{key}">client.customer.<a href="./src/roark_analytics/resources/customer.py">set_attribute</a>(key, \*\*<a href="src/roark_analytics/types/customer_set_attribute_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_set_attribute_response.py">CustomerSetAttributeResponse</a></code>
- <code title="post /v1/customer/{customerProfileId}/attributes/{key}/unlock">client.customer.<a href="./src/roark_analytics/resources/customer.py">unlock_attribute</a>(key, \*\*<a href="src/roark_analytics/types/customer_unlock_attribute_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_unlock_attribute_response.py">CustomerUnlockAttributeResponse</a></code>
- <code title="patch /v1/customer/fields/{key}">client.customer.<a href="./src/roark_analytics/resources/customer.py">update_field</a>(key, \*\*<a href="src/roark_analytics/types/customer_update_field_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_update_field_response.py">CustomerUpdateFieldResponse</a></code>
- <code title="put /v1/customer/{customerProfileId}/notes">client.customer.<a href="./src/roark_analytics/resources/customer.py">update_notes</a>(customer_profile_id, \*\*<a href="src/roark_analytics/types/customer_update_notes_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_update_notes_response.py">CustomerUpdateNotesResponse</a></code>

# SimulationEnvironment

Types:

```python
from roark_analytics.types import (
    SimulationEnvironmentCreateResponse,
    SimulationEnvironmentUpdateResponse,
    SimulationEnvironmentListResponse,
    SimulationEnvironmentDeleteResponse,
    SimulationEnvironmentGetByIDResponse,
)
```

Methods:

- <code title="post /v1/simulation/environment">client.simulation_environment.<a href="./src/roark_analytics/resources/simulation_environment.py">create</a>(\*\*<a href="src/roark_analytics/types/simulation_environment_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_environment_create_response.py">SimulationEnvironmentCreateResponse</a></code>
- <code title="put /v1/simulation/environment/{environmentId}">client.simulation_environment.<a href="./src/roark_analytics/resources/simulation_environment.py">update</a>(environment_id, \*\*<a href="src/roark_analytics/types/simulation_environment_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_environment_update_response.py">SimulationEnvironmentUpdateResponse</a></code>
- <code title="get /v1/simulation/environment">client.simulation_environment.<a href="./src/roark_analytics/resources/simulation_environment.py">list</a>(\*\*<a href="src/roark_analytics/types/simulation_environment_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/simulation_environment_list_response.py">SimulationEnvironmentListResponse</a></code>
- <code title="delete /v1/simulation/environment/{environmentId}">client.simulation_environment.<a href="./src/roark_analytics/resources/simulation_environment.py">delete</a>(environment_id) -> <a href="./src/roark_analytics/types/simulation_environment_delete_response.py">SimulationEnvironmentDeleteResponse</a></code>
- <code title="get /v1/simulation/environment/{environmentId}">client.simulation_environment.<a href="./src/roark_analytics/resources/simulation_environment.py">get_by_id</a>(environment_id) -> <a href="./src/roark_analytics/types/simulation_environment_get_by_id_response.py">SimulationEnvironmentGetByIDResponse</a></code>

# SimulationTemplate

Types:

```python
from roark_analytics.types import SimulationTemplateListResponse
```

Methods:

- <code title="get /v1/simulation/template">client.simulation_template.<a href="./src/roark_analytics/resources/simulation_template.py">list</a>() -> <a href="./src/roark_analytics/types/simulation_template_list_response.py">SimulationTemplateListResponse</a></code>

# AgentConfig

Types:

```python
from roark_analytics.types import (
    ManagedAgentConfigRevision,
    AgentConfigUpdateResponse,
    AgentConfigListResponse,
    AgentConfigDeleteStagingResponse,
    AgentConfigGetByIDResponse,
    AgentConfigPromoteResponse,
    AgentConfigResolveResponse,
)
```

Methods:

- <code title="put /v1/agent-config/{key}">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">update</a>(key, \*\*<a href="src/roark_analytics/types/agent_config_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_config_update_response.py">AgentConfigUpdateResponse</a></code>
- <code title="get /v1/agent-config">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">list</a>() -> <a href="./src/roark_analytics/types/agent_config_list_response.py">AgentConfigListResponse</a></code>
- <code title="delete /v1/agent-config/{key}/staging">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">delete_staging</a>(key) -> <a href="./src/roark_analytics/types/agent_config_delete_staging_response.py">AgentConfigDeleteStagingResponse</a></code>
- <code title="get /v1/agent-config/{key}">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">get_by_id</a>(key) -> <a href="./src/roark_analytics/types/agent_config_get_by_id_response.py">AgentConfigGetByIDResponse</a></code>
- <code title="post /v1/agent-config/{key}/promote">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">promote</a>(key) -> <a href="./src/roark_analytics/types/agent_config_promote_response.py">AgentConfigPromoteResponse</a></code>
- <code title="post /v1/agent-config/{key}/resolve">client.agent_config.<a href="./src/roark_analytics/resources/agent_config.py">resolve</a>(key, \*\*<a href="src/roark_analytics/types/agent_config_resolve_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_config_resolve_response.py">AgentConfigResolveResponse</a></code>

# AutoimproveJob

Types:

```python
from roark_analytics.types import (
    AutoimproveLogEntry,
    AutoimproveJobEffect,
    AutoimproveJobPullRequest,
    AutoimproveJobCreateResponse,
    AutoimproveJobListResponse,
    AutoimproveJobAnswerQuestionResponse,
    AutoimproveJobCancelResponse,
    AutoimproveJobCreatePullRequestResponse,
    AutoimproveJobDismissResponse,
    AutoimproveJobGetByIDResponse,
    AutoimproveJobPromoteResponse,
    AutoimproveJobRollbackResponse,
    AutoimproveJobSendGuidanceResponse,
)
```

Methods:

- <code title="post /v1/autoimprove/job">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">create</a>(\*\*<a href="src/roark_analytics/types/autoimprove_job_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/autoimprove_job_create_response.py">AutoimproveJobCreateResponse</a></code>
- <code title="get /v1/autoimprove/job">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">list</a>() -> <a href="./src/roark_analytics/types/autoimprove_job_list_response.py">AutoimproveJobListResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/answer">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">answer_question</a>(job_id, \*\*<a href="src/roark_analytics/types/autoimprove_job_answer_question_params.py">params</a>) -> <a href="./src/roark_analytics/types/autoimprove_job_answer_question_response.py">AutoimproveJobAnswerQuestionResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/cancel">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">cancel</a>(job_id) -> <a href="./src/roark_analytics/types/autoimprove_job_cancel_response.py">AutoimproveJobCancelResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/pull-request">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">create_pull_request</a>(job_id) -> <a href="./src/roark_analytics/types/autoimprove_job_create_pull_request_response.py">AutoimproveJobCreatePullRequestResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/dismiss">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">dismiss</a>(job_id, \*\*<a href="src/roark_analytics/types/autoimprove_job_dismiss_params.py">params</a>) -> <a href="./src/roark_analytics/types/autoimprove_job_dismiss_response.py">AutoimproveJobDismissResponse</a></code>
- <code title="get /v1/autoimprove/job/{jobId}">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">get_by_id</a>(job_id) -> <a href="./src/roark_analytics/types/autoimprove_job_get_by_id_response.py">AutoimproveJobGetByIDResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/promote">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">promote</a>(job_id) -> <a href="./src/roark_analytics/types/autoimprove_job_promote_response.py">AutoimproveJobPromoteResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/rollback">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">rollback</a>(job_id, \*\*<a href="src/roark_analytics/types/autoimprove_job_rollback_params.py">params</a>) -> <a href="./src/roark_analytics/types/autoimprove_job_rollback_response.py">AutoimproveJobRollbackResponse</a></code>
- <code title="post /v1/autoimprove/job/{jobId}/guidance">client.autoimprove_job.<a href="./src/roark_analytics/resources/autoimprove_job.py">send_guidance</a>(job_id, \*\*<a href="src/roark_analytics/types/autoimprove_job_send_guidance_params.py">params</a>) -> <a href="./src/roark_analytics/types/autoimprove_job_send_guidance_response.py">AutoimproveJobSendGuidanceResponse</a></code>

# ModelMigration

Types:

```python
from roark_analytics.types import (
    ModelMigrationCreateResponse,
    ModelMigrationListResponse,
    ModelMigrationAnswerQuestionResponse,
    ModelMigrationCancelResponse,
    ModelMigrationClearAnswerResponse,
    ModelMigrationContinueRunResponse,
    ModelMigrationEstimateResponse,
    ModelMigrationFinishResponse,
    ModelMigrationGetByIDResponse,
    ModelMigrationGetDownloadResponse,
    ModelMigrationListModelsResponse,
    ModelMigrationUpdateSpendCapResponse,
)
```

Methods:

- <code title="post /v1/model-migration">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">create</a>(\*\*<a href="src/roark_analytics/types/model_migration_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_create_response.py">ModelMigrationCreateResponse</a></code>
- <code title="get /v1/model-migration">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">list</a>(\*\*<a href="src/roark_analytics/types/model_migration_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_list_response.py">ModelMigrationListResponse</a></code>
- <code title="post /v1/model-migration/{migrationId}/question/{questionId}/answer">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">answer_question</a>(question_id, \*\*<a href="src/roark_analytics/types/model_migration_answer_question_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_answer_question_response.py">ModelMigrationAnswerQuestionResponse</a></code>
- <code title="post /v1/model-migration/{migrationId}/cancel">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">cancel</a>(migration_id) -> <a href="./src/roark_analytics/types/model_migration_cancel_response.py">ModelMigrationCancelResponse</a></code>
- <code title="delete /v1/model-migration/{migrationId}/question/{questionId}/answer">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">clear_answer</a>(question_id, \*\*<a href="src/roark_analytics/types/model_migration_clear_answer_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_clear_answer_response.py">ModelMigrationClearAnswerResponse</a></code>
- <code title="post /v1/model-migration/{migrationId}/continue">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">continue_run</a>(migration_id, \*\*<a href="src/roark_analytics/types/model_migration_continue_run_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_continue_run_response.py">ModelMigrationContinueRunResponse</a></code>
- <code title="post /v1/model-migration/estimate">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">estimate</a>(\*\*<a href="src/roark_analytics/types/model_migration_estimate_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_estimate_response.py">ModelMigrationEstimateResponse</a></code>
- <code title="post /v1/model-migration/{migrationId}/finish">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">finish</a>(migration_id) -> <a href="./src/roark_analytics/types/model_migration_finish_response.py">ModelMigrationFinishResponse</a></code>
- <code title="get /v1/model-migration/{migrationId}">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">get_by_id</a>(migration_id) -> <a href="./src/roark_analytics/types/model_migration_get_by_id_response.py">ModelMigrationGetByIDResponse</a></code>
- <code title="get /v1/model-migration/{migrationId}/download/{kind}">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">get_download</a>(kind, \*\*<a href="src/roark_analytics/types/model_migration_get_download_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_get_download_response.py">ModelMigrationGetDownloadResponse</a></code>
- <code title="get /v1/model-migration/models">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">list_models</a>() -> <a href="./src/roark_analytics/types/model_migration_list_models_response.py">ModelMigrationListModelsResponse</a></code>
- <code title="put /v1/model-migration/{migrationId}/spend-cap">client.model_migration.<a href="./src/roark_analytics/resources/model_migration.py">update_spend_cap</a>(migration_id, \*\*<a href="src/roark_analytics/types/model_migration_update_spend_cap_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_update_spend_cap_response.py">ModelMigrationUpdateSpendCapResponse</a></code>

# ModelMigrationReplaySet

Types:

```python
from roark_analytics.types import (
    ModelMigrationReplaySetCreateResponse,
    ModelMigrationReplaySetListResponse,
    ModelMigrationReplaySetGetByIDResponse,
    ModelMigrationReplaySetSubmitResponse,
)
```

Methods:

- <code title="post /v1/model-migration/replay-set">client.model_migration_replay_set.<a href="./src/roark_analytics/resources/model_migration_replay_set.py">create</a>(\*\*<a href="src/roark_analytics/types/model_migration_replay_set_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/model_migration_replay_set_create_response.py">ModelMigrationReplaySetCreateResponse</a></code>
- <code title="get /v1/model-migration/replay-set">client.model_migration_replay_set.<a href="./src/roark_analytics/resources/model_migration_replay_set.py">list</a>() -> <a href="./src/roark_analytics/types/model_migration_replay_set_list_response.py">ModelMigrationReplaySetListResponse</a></code>
- <code title="get /v1/model-migration/replay-set/{replaySetId}">client.model_migration_replay_set.<a href="./src/roark_analytics/resources/model_migration_replay_set.py">get_by_id</a>(replay_set_id) -> <a href="./src/roark_analytics/types/model_migration_replay_set_get_by_id_response.py">ModelMigrationReplaySetGetByIDResponse</a></code>
- <code title="post /v1/model-migration/replay-set/{replaySetId}/submit">client.model_migration_replay_set.<a href="./src/roark_analytics/resources/model_migration_replay_set.py">submit</a>(replay_set_id) -> <a href="./src/roark_analytics/types/model_migration_replay_set_submit_response.py">ModelMigrationReplaySetSubmitResponse</a></code>

# CustomerFlow

Types:

```python
from roark_analytics.types import (
    FlowStep,
    CustomerFlowCreateResponse,
    CustomerFlowUpdateResponse,
    CustomerFlowListResponse,
    CustomerFlowDeleteResponse,
    CustomerFlowDuplicateResponse,
    CustomerFlowGetByIDResponse,
    CustomerFlowReplaceGraphResponse,
    CustomerFlowUpdateHappyPathResponse,
)
```

Methods:

- <code title="post /v1/customer-flow">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">create</a>(\*\*<a href="src/roark_analytics/types/customer_flow_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_create_response.py">CustomerFlowCreateResponse</a></code>
- <code title="put /v1/customer-flow/{flowId}">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">update</a>(flow_id, \*\*<a href="src/roark_analytics/types/customer_flow_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_update_response.py">CustomerFlowUpdateResponse</a></code>
- <code title="get /v1/customer-flow">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">list</a>(\*\*<a href="src/roark_analytics/types/customer_flow_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_list_response.py">CustomerFlowListResponse</a></code>
- <code title="delete /v1/customer-flow/{flowId}">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">delete</a>(flow_id) -> <a href="./src/roark_analytics/types/customer_flow_delete_response.py">CustomerFlowDeleteResponse</a></code>
- <code title="post /v1/customer-flow/{flowId}/duplicate">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">duplicate</a>(flow_id, \*\*<a href="src/roark_analytics/types/customer_flow_duplicate_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_duplicate_response.py">CustomerFlowDuplicateResponse</a></code>
- <code title="get /v1/customer-flow/{flowId}">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">get_by_id</a>(flow_id) -> <a href="./src/roark_analytics/types/customer_flow_get_by_id_response.py">CustomerFlowGetByIDResponse</a></code>
- <code title="put /v1/customer-flow/{flowId}/graph">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">replace_graph</a>(flow_id, \*\*<a href="src/roark_analytics/types/customer_flow_replace_graph_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_replace_graph_response.py">CustomerFlowReplaceGraphResponse</a></code>
- <code title="put /v1/customer-flow/{flowId}/happy-path">client.customer_flow.<a href="./src/roark_analytics/resources/customer_flow.py">update_happy_path</a>(flow_id, \*\*<a href="src/roark_analytics/types/customer_flow_update_happy_path_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_update_happy_path_response.py">CustomerFlowUpdateHappyPathResponse</a></code>

# CustomerFlowFolder

Types:

```python
from roark_analytics.types import (
    CustomerFlowFolderCreateResponse,
    CustomerFlowFolderUpdateResponse,
    CustomerFlowFolderListResponse,
    CustomerFlowFolderDeleteResponse,
)
```

Methods:

- <code title="post /v1/customer-flow/folder">client.customer_flow_folder.<a href="./src/roark_analytics/resources/customer_flow_folder.py">create</a>(\*\*<a href="src/roark_analytics/types/customer_flow_folder_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_folder_create_response.py">CustomerFlowFolderCreateResponse</a></code>
- <code title="put /v1/customer-flow/folder/{folderId}">client.customer_flow_folder.<a href="./src/roark_analytics/resources/customer_flow_folder.py">update</a>(folder_id, \*\*<a href="src/roark_analytics/types/customer_flow_folder_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_folder_update_response.py">CustomerFlowFolderUpdateResponse</a></code>
- <code title="get /v1/customer-flow/folder">client.customer_flow_folder.<a href="./src/roark_analytics/resources/customer_flow_folder.py">list</a>() -> <a href="./src/roark_analytics/types/customer_flow_folder_list_response.py">CustomerFlowFolderListResponse</a></code>
- <code title="delete /v1/customer-flow/folder/{folderId}">client.customer_flow_folder.<a href="./src/roark_analytics/resources/customer_flow_folder.py">delete</a>(folder_id) -> <a href="./src/roark_analytics/types/customer_flow_folder_delete_response.py">CustomerFlowFolderDeleteResponse</a></code>

# CustomerFlowEdgeCase

Types:

```python
from roark_analytics.types import (
    CustomerFlowEdgeCaseUpdateResponse,
    CustomerFlowEdgeCaseAddResponse,
    CustomerFlowEdgeCasePromoteResponse,
    CustomerFlowEdgeCaseRemoveResponse,
)
```

Methods:

- <code title="put /v1/customer-flow/{flowId}/edge-case/{edgeCaseId}">client.customer_flow_edge_case.<a href="./src/roark_analytics/resources/customer_flow_edge_case.py">update</a>(edge_case_id, \*\*<a href="src/roark_analytics/types/customer_flow_edge_case_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_edge_case_update_response.py">CustomerFlowEdgeCaseUpdateResponse</a></code>
- <code title="post /v1/customer-flow/{flowId}/edge-case">client.customer_flow_edge_case.<a href="./src/roark_analytics/resources/customer_flow_edge_case.py">add</a>(flow_id, \*\*<a href="src/roark_analytics/types/customer_flow_edge_case_add_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_edge_case_add_response.py">CustomerFlowEdgeCaseAddResponse</a></code>
- <code title="post /v1/customer-flow/{flowId}/edge-case/{edgeCaseId}/promote">client.customer_flow_edge_case.<a href="./src/roark_analytics/resources/customer_flow_edge_case.py">promote</a>(edge_case_id, \*\*<a href="src/roark_analytics/types/customer_flow_edge_case_promote_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_edge_case_promote_response.py">CustomerFlowEdgeCasePromoteResponse</a></code>
- <code title="delete /v1/customer-flow/{flowId}/edge-case/{edgeCaseId}">client.customer_flow_edge_case.<a href="./src/roark_analytics/resources/customer_flow_edge_case.py">remove</a>(edge_case_id, \*\*<a href="src/roark_analytics/types/customer_flow_edge_case_remove_params.py">params</a>) -> <a href="./src/roark_analytics/types/customer_flow_edge_case_remove_response.py">CustomerFlowEdgeCaseRemoveResponse</a></code>

# Agent

Types:

```python
from roark_analytics.types import (
    AgentCreateResponse,
    AgentUpdateResponse,
    AgentListResponse,
    AgentDeleteResponse,
    AgentGetByIDResponse,
    AgentListOptionsResponse,
)
```

Methods:

- <code title="post /v1/agent">client.agent.<a href="./src/roark_analytics/resources/agent.py">create</a>(\*\*<a href="src/roark_analytics/types/agent_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_create_response.py">AgentCreateResponse</a></code>
- <code title="put /v1/agent/{agentId}">client.agent.<a href="./src/roark_analytics/resources/agent.py">update</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_update_response.py">AgentUpdateResponse</a></code>
- <code title="get /v1/agent">client.agent.<a href="./src/roark_analytics/resources/agent.py">list</a>(\*\*<a href="src/roark_analytics/types/agent_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_list_response.py">AgentListResponse</a></code>
- <code title="delete /v1/agent/{agentId}">client.agent.<a href="./src/roark_analytics/resources/agent.py">delete</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_delete_response.py">AgentDeleteResponse</a></code>
- <code title="get /v1/agent/{agentId}">client.agent.<a href="./src/roark_analytics/resources/agent.py">get_by_id</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_get_by_id_response.py">AgentGetByIDResponse</a></code>
- <code title="get /v1/agent/options">client.agent.<a href="./src/roark_analytics/resources/agent.py">list_options</a>() -> <a href="./src/roark_analytics/types/agent_list_options_response.py">AgentListOptionsResponse</a></code>

# AgentEndpoint

Types:

```python
from roark_analytics.types import (
    AgentEndpointCreateResponse,
    AgentEndpointUpdateResponse,
    AgentEndpointListResponse,
    AgentEndpointDeleteResponse,
    AgentEndpointGetByIDResponse,
)
```

Methods:

- <code title="post /v1/agent/endpoint">client.agent_endpoint.<a href="./src/roark_analytics/resources/agent_endpoint.py">create</a>(\*\*<a href="src/roark_analytics/types/agent_endpoint_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_endpoint_create_response.py">AgentEndpointCreateResponse</a></code>
- <code title="put /v1/agent/endpoint/{endpointId}">client.agent_endpoint.<a href="./src/roark_analytics/resources/agent_endpoint.py">update</a>(endpoint_id, \*\*<a href="src/roark_analytics/types/agent_endpoint_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_endpoint_update_response.py">AgentEndpointUpdateResponse</a></code>
- <code title="get /v1/agent/endpoint">client.agent_endpoint.<a href="./src/roark_analytics/resources/agent_endpoint.py">list</a>(\*\*<a href="src/roark_analytics/types/agent_endpoint_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_endpoint_list_response.py">AgentEndpointListResponse</a></code>
- <code title="delete /v1/agent/endpoint/{endpointId}">client.agent_endpoint.<a href="./src/roark_analytics/resources/agent_endpoint.py">delete</a>(endpoint_id) -> <a href="./src/roark_analytics/types/agent_endpoint_delete_response.py">AgentEndpointDeleteResponse</a></code>
- <code title="get /v1/agent/endpoint/{endpointId}">client.agent_endpoint.<a href="./src/roark_analytics/resources/agent_endpoint.py">get_by_id</a>(endpoint_id) -> <a href="./src/roark_analytics/types/agent_endpoint_get_by_id_response.py">AgentEndpointGetByIDResponse</a></code>

# PhoneNumber

Types:

```python
from roark_analytics.types import (
    PhoneNumberCreateResponse,
    PhoneNumberUpdateResponse,
    PhoneNumberListResponse,
    PhoneNumberDeleteResponse,
    PhoneNumberGetAllowanceResponse,
    PhoneNumberListAvailableResponse,
    PhoneNumberRefreshVerificationResponse,
)
```

Methods:

- <code title="post /v1/phone-number">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">create</a>(\*\*<a href="src/roark_analytics/types/phone_number_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_create_response.py">PhoneNumberCreateResponse</a></code>
- <code title="put /v1/phone-number/{phoneNumberId}">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">update</a>(phone_number_id, \*\*<a href="src/roark_analytics/types/phone_number_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_update_response.py">PhoneNumberUpdateResponse</a></code>
- <code title="get /v1/phone-number">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">list</a>(\*\*<a href="src/roark_analytics/types/phone_number_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_list_response.py">PhoneNumberListResponse</a></code>
- <code title="delete /v1/phone-number/{phoneNumberId}">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">delete</a>(phone_number_id) -> <a href="./src/roark_analytics/types/phone_number_delete_response.py">PhoneNumberDeleteResponse</a></code>
- <code title="get /v1/phone-number/allowance">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">get_allowance</a>(\*\*<a href="src/roark_analytics/types/phone_number_get_allowance_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_get_allowance_response.py">PhoneNumberGetAllowanceResponse</a></code>
- <code title="get /v1/phone-number/available">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">list_available</a>(\*\*<a href="src/roark_analytics/types/phone_number_list_available_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_list_available_response.py">PhoneNumberListAvailableResponse</a></code>
- <code title="post /v1/phone-number/{phoneNumberId}/refresh-verification">client.phone_number.<a href="./src/roark_analytics/resources/phone_number.py">refresh_verification</a>(phone_number_id) -> <a href="./src/roark_analytics/types/phone_number_refresh_verification_response.py">PhoneNumberRefreshVerificationResponse</a></code>

# PhoneNumberEndUser

Types:

```python
from roark_analytics.types import (
    PhoneNumberEndUserCreateResponse,
    PhoneNumberEndUserCreateDocumentUploadResponse,
    PhoneNumberEndUserGetResponse,
)
```

Methods:

- <code title="post /v1/phone-number/end-user">client.phone_number_end_user.<a href="./src/roark_analytics/resources/phone_number_end_user.py">create</a>(\*\*<a href="src/roark_analytics/types/phone_number_end_user_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_end_user_create_response.py">PhoneNumberEndUserCreateResponse</a></code>
- <code title="post /v1/phone-number/end-user/document-upload">client.phone_number_end_user.<a href="./src/roark_analytics/resources/phone_number_end_user.py">create_document_upload</a>(\*\*<a href="src/roark_analytics/types/phone_number_end_user_create_document_upload_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_end_user_create_document_upload_response.py">PhoneNumberEndUserCreateDocumentUploadResponse</a></code>
- <code title="get /v1/phone-number/end-user">client.phone_number_end_user.<a href="./src/roark_analytics/resources/phone_number_end_user.py">get</a>(\*\*<a href="src/roark_analytics/types/phone_number_end_user_get_params.py">params</a>) -> <a href="./src/roark_analytics/types/phone_number_end_user_get_response.py">PhoneNumberEndUserGetResponse</a></code>

# AgentPrompt

Types:

```python
from roark_analytics.types import (
    AgentPromptUpdateResponse,
    AgentPromptListResponse,
    AgentPromptListVersionsResponse,
)
```

Methods:

- <code title="put /v1/agent/{agentId}/prompts">client.agent_prompt.<a href="./src/roark_analytics/resources/agent_prompt.py">update</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_prompt_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_prompt_update_response.py">AgentPromptUpdateResponse</a></code>
- <code title="get /v1/agent/{agentId}/prompts">client.agent_prompt.<a href="./src/roark_analytics/resources/agent_prompt.py">list</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_prompt_list_response.py">AgentPromptListResponse</a></code>
- <code title="get /v1/agent/{agentId}/prompts/{promptId}/versions">client.agent_prompt.<a href="./src/roark_analytics/resources/agent_prompt.py">list_versions</a>(prompt_id, \*\*<a href="src/roark_analytics/types/agent_prompt_list_versions_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_prompt_list_versions_response.py">AgentPromptListVersionsResponse</a></code>

# AgentDeviceToolList

Types:

```python
from roark_analytics.types import (
    AgentDeviceToolListUpdateResponse,
    AgentDeviceToolListDeleteResponse,
    AgentDeviceToolListGetResponse,
)
```

Methods:

- <code title="put /v1/agent/{agentId}/device-tool-list">client.agent_device_tool_list.<a href="./src/roark_analytics/resources/agent_device_tool_list.py">update</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_device_tool_list_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_device_tool_list_update_response.py">AgentDeviceToolListUpdateResponse</a></code>
- <code title="delete /v1/agent/{agentId}/device-tool-list">client.agent_device_tool_list.<a href="./src/roark_analytics/resources/agent_device_tool_list.py">delete</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_device_tool_list_delete_response.py">AgentDeviceToolListDeleteResponse</a></code>
- <code title="get /v1/agent/{agentId}/device-tool-list">client.agent_device_tool_list.<a href="./src/roark_analytics/resources/agent_device_tool_list.py">get</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_device_tool_list_get_response.py">AgentDeviceToolListGetResponse</a></code>

# AgentTimeline

Types:

```python
from roark_analytics.types import AgentTimelineGetResponse
```

Methods:

- <code title="get /v1/agent/{agentId}/timeline">client.agent_timeline.<a href="./src/roark_analytics/resources/agent_timeline.py">get</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_timeline_get_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_timeline_get_response.py">AgentTimelineGetResponse</a></code>

# AgentAutoimproveSuite

Types:

```python
from roark_analytics.types import AgentAutoimproveSuiteGetResponse
```

Methods:

- <code title="get /v1/agent/{agentId}/autoimprove-suite">client.agent_autoimprove_suite.<a href="./src/roark_analytics/resources/agent_autoimprove_suite.py">get</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_autoimprove_suite_get_response.py">AgentAutoimproveSuiteGetResponse</a></code>

# AgentVersion

Types:

```python
from roark_analytics.types import (
    AgentVersionListResponse,
    AgentVersionGetByIDResponse,
    AgentVersionRollbackResponse,
)
```

Methods:

- <code title="get /v1/agent/{agentId}/versions">client.agent_version.<a href="./src/roark_analytics/resources/agent_version.py">list</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_version_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_version_list_response.py">AgentVersionListResponse</a></code>
- <code title="get /v1/agent/{agentId}/versions/{versionId}">client.agent_version.<a href="./src/roark_analytics/resources/agent_version.py">get_by_id</a>(version_id, \*\*<a href="src/roark_analytics/types/agent_version_get_by_id_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_version_get_by_id_response.py">AgentVersionGetByIDResponse</a></code>
- <code title="post /v1/agent/{agentId}/versions/{versionId}/rollback">client.agent_version.<a href="./src/roark_analytics/resources/agent_version.py">rollback</a>(version_id, \*\*<a href="src/roark_analytics/types/agent_version_rollback_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_version_rollback_response.py">AgentVersionRollbackResponse</a></code>

# AgentDraft

Types:

```python
from roark_analytics.types import (
    AgentDraftCreateResponse,
    AgentDraftUpdateResponse,
    AgentDraftDeleteResponse,
    AgentDraftGetResponse,
    AgentDraftPublishResponse,
)
```

Methods:

- <code title="post /v1/agent/{agentId}/draft">client.agent_draft.<a href="./src/roark_analytics/resources/agent_draft.py">create</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_draft_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_draft_create_response.py">AgentDraftCreateResponse</a></code>
- <code title="put /v1/agent/{agentId}/draft">client.agent_draft.<a href="./src/roark_analytics/resources/agent_draft.py">update</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_draft_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_draft_update_response.py">AgentDraftUpdateResponse</a></code>
- <code title="delete /v1/agent/{agentId}/draft">client.agent_draft.<a href="./src/roark_analytics/resources/agent_draft.py">delete</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_draft_delete_response.py">AgentDraftDeleteResponse</a></code>
- <code title="get /v1/agent/{agentId}/draft">client.agent_draft.<a href="./src/roark_analytics/resources/agent_draft.py">get</a>(agent_id) -> <a href="./src/roark_analytics/types/agent_draft_get_response.py">AgentDraftGetResponse</a></code>
- <code title="post /v1/agent/{agentId}/draft/publish">client.agent_draft.<a href="./src/roark_analytics/resources/agent_draft.py">publish</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_draft_publish_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_draft_publish_response.py">AgentDraftPublishResponse</a></code>

# AgentConversation

Types:

```python
from roark_analytics.types import AgentConversationCreateResponse
```

Methods:

- <code title="post /v1/agent/{agentId}/conversations">client.agent_conversation.<a href="./src/roark_analytics/resources/agent_conversation.py">create</a>(agent_id, \*\*<a href="src/roark_analytics/types/agent_conversation_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_conversation_create_response.py">AgentConversationCreateResponse</a></code>

# Tool

Types:

```python
from roark_analytics.types import (
    ToolCreateResponse,
    ToolUpdateResponse,
    ToolListResponse,
    ToolDeleteResponse,
    ToolGetByIDResponse,
)
```

Methods:

- <code title="post /v1/tool">client.tool.<a href="./src/roark_analytics/resources/tool.py">create</a>(\*\*<a href="src/roark_analytics/types/tool_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/tool_create_response.py">ToolCreateResponse</a></code>
- <code title="put /v1/tool/{toolId}">client.tool.<a href="./src/roark_analytics/resources/tool.py">update</a>(tool_id, \*\*<a href="src/roark_analytics/types/tool_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/tool_update_response.py">ToolUpdateResponse</a></code>
- <code title="get /v1/tool">client.tool.<a href="./src/roark_analytics/resources/tool.py">list</a>(\*\*<a href="src/roark_analytics/types/tool_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/tool_list_response.py">ToolListResponse</a></code>
- <code title="delete /v1/tool/{toolId}">client.tool.<a href="./src/roark_analytics/resources/tool.py">delete</a>(tool_id) -> <a href="./src/roark_analytics/types/tool_delete_response.py">ToolDeleteResponse</a></code>
- <code title="get /v1/tool/{toolId}">client.tool.<a href="./src/roark_analytics/resources/tool.py">get_by_id</a>(tool_id) -> <a href="./src/roark_analytics/types/tool_get_by_id_response.py">ToolGetByIDResponse</a></code>

# HTTPRequestDefinition

Types:

```python
from roark_analytics.types import (
    HTTPRequestDefinitionCreateResponse,
    HTTPRequestDefinitionUpdateResponse,
    HTTPRequestDefinitionListResponse,
    HTTPRequestDefinitionGetByIDResponse,
)
```

Methods:

- <code title="post /v1/http-request-definition">client.http_request_definition.<a href="./src/roark_analytics/resources/http_request_definition.py">create</a>(\*\*<a href="src/roark_analytics/types/http_request_definition_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/http_request_definition_create_response.py">HTTPRequestDefinitionCreateResponse</a></code>
- <code title="put /v1/http-request-definition/{definitionId}">client.http_request_definition.<a href="./src/roark_analytics/resources/http_request_definition.py">update</a>(definition_id, \*\*<a href="src/roark_analytics/types/http_request_definition_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/http_request_definition_update_response.py">HTTPRequestDefinitionUpdateResponse</a></code>
- <code title="get /v1/http-request-definition">client.http_request_definition.<a href="./src/roark_analytics/resources/http_request_definition.py">list</a>(\*\*<a href="src/roark_analytics/types/http_request_definition_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/http_request_definition_list_response.py">HTTPRequestDefinitionListResponse</a></code>
- <code title="get /v1/http-request-definition/{definitionId}">client.http_request_definition.<a href="./src/roark_analytics/resources/http_request_definition.py">get_by_id</a>(definition_id) -> <a href="./src/roark_analytics/types/http_request_definition_get_by_id_response.py">HTTPRequestDefinitionGetByIDResponse</a></code>

# KnowledgeBase

Types:

```python
from roark_analytics.types import (
    KnowledgeBaseCreateResponse,
    KnowledgeBaseUpdateResponse,
    KnowledgeBaseListResponse,
    KnowledgeBaseDeleteResponse,
    KnowledgeBaseGetByIDResponse,
)
```

Methods:

- <code title="post /v1/knowledge-base">client.knowledge_base.<a href="./src/roark_analytics/resources/knowledge_base.py">create</a>(\*\*<a href="src/roark_analytics/types/knowledge_base_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/knowledge_base_create_response.py">KnowledgeBaseCreateResponse</a></code>
- <code title="put /v1/knowledge-base/{id}">client.knowledge_base.<a href="./src/roark_analytics/resources/knowledge_base.py">update</a>(id, \*\*<a href="src/roark_analytics/types/knowledge_base_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/knowledge_base_update_response.py">KnowledgeBaseUpdateResponse</a></code>
- <code title="get /v1/knowledge-base">client.knowledge_base.<a href="./src/roark_analytics/resources/knowledge_base.py">list</a>(\*\*<a href="src/roark_analytics/types/knowledge_base_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/knowledge_base_list_response.py">KnowledgeBaseListResponse</a></code>
- <code title="delete /v1/knowledge-base/{id}">client.knowledge_base.<a href="./src/roark_analytics/resources/knowledge_base.py">delete</a>(id) -> <a href="./src/roark_analytics/types/knowledge_base_delete_response.py">KnowledgeBaseDeleteResponse</a></code>
- <code title="get /v1/knowledge-base/{id}">client.knowledge_base.<a href="./src/roark_analytics/resources/knowledge_base.py">get_by_id</a>(id) -> <a href="./src/roark_analytics/types/knowledge_base_get_by_id_response.py">KnowledgeBaseGetByIDResponse</a></code>

# CalendarConnection

Types:

```python
from roark_analytics.types import (
    CalendarConnectionCreateResponse,
    CalendarConnectionUpdateResponse,
    CalendarConnectionListResponse,
    CalendarConnectionDeleteResponse,
    CalendarConnectionCheckResponse,
    CalendarConnectionCreateTargetResponse,
    CalendarConnectionDeleteTargetResponse,
    CalendarConnectionGetByIDResponse,
    CalendarConnectionGetTargetResponse,
    CalendarConnectionListCalendarsResponse,
    CalendarConnectionListTargetsResponse,
    CalendarConnectionStartCalendlyOauthResponse,
    CalendarConnectionStartGoogleOauthResponse,
    CalendarConnectionUpdateTargetResponse,
)
```

Methods:

- <code title="post /v1/connections/calendar">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">create</a>(\*\*<a href="src/roark_analytics/types/calendar_connection_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_create_response.py">CalendarConnectionCreateResponse</a></code>
- <code title="patch /v1/connections/calendar/{connectionId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">update</a>(connection_id, \*\*<a href="src/roark_analytics/types/calendar_connection_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_update_response.py">CalendarConnectionUpdateResponse</a></code>
- <code title="get /v1/connections/calendar">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">list</a>(\*\*<a href="src/roark_analytics/types/calendar_connection_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_list_response.py">CalendarConnectionListResponse</a></code>
- <code title="delete /v1/connections/calendar/{connectionId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">delete</a>(connection_id) -> <a href="./src/roark_analytics/types/calendar_connection_delete_response.py">CalendarConnectionDeleteResponse</a></code>
- <code title="post /v1/connections/calendar/{connectionId}/check">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">check</a>(connection_id) -> <a href="./src/roark_analytics/types/calendar_connection_check_response.py">CalendarConnectionCheckResponse</a></code>
- <code title="post /v1/connections/calendar/{connectionId}/targets">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">create_target</a>(connection_id, \*\*<a href="src/roark_analytics/types/calendar_connection_create_target_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_create_target_response.py">CalendarConnectionCreateTargetResponse</a></code>
- <code title="delete /v1/connections/calendar/{connectionId}/targets/{targetId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">delete_target</a>(target_id, \*\*<a href="src/roark_analytics/types/calendar_connection_delete_target_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_delete_target_response.py">CalendarConnectionDeleteTargetResponse</a></code>
- <code title="get /v1/connections/calendar/{connectionId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">get_by_id</a>(connection_id) -> <a href="./src/roark_analytics/types/calendar_connection_get_by_id_response.py">CalendarConnectionGetByIDResponse</a></code>
- <code title="get /v1/connections/calendar/{connectionId}/targets/{targetId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">get_target</a>(target_id, \*\*<a href="src/roark_analytics/types/calendar_connection_get_target_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_get_target_response.py">CalendarConnectionGetTargetResponse</a></code>
- <code title="get /v1/connections/calendar/{connectionId}/calendars">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">list_calendars</a>(connection_id) -> <a href="./src/roark_analytics/types/calendar_connection_list_calendars_response.py">CalendarConnectionListCalendarsResponse</a></code>
- <code title="get /v1/connections/calendar/{connectionId}/targets">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">list_targets</a>(connection_id) -> <a href="./src/roark_analytics/types/calendar_connection_list_targets_response.py">CalendarConnectionListTargetsResponse</a></code>
- <code title="post /v1/connections/calendar/calendly/authorize-url">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">start_calendly_oauth</a>(\*\*<a href="src/roark_analytics/types/calendar_connection_start_calendly_oauth_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_start_calendly_oauth_response.py">CalendarConnectionStartCalendlyOauthResponse</a></code>
- <code title="post /v1/connections/calendar/google/authorize-url">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">start_google_oauth</a>(\*\*<a href="src/roark_analytics/types/calendar_connection_start_google_oauth_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_start_google_oauth_response.py">CalendarConnectionStartGoogleOauthResponse</a></code>
- <code title="put /v1/connections/calendar/{connectionId}/targets/{targetId}">client.calendar_connection.<a href="./src/roark_analytics/resources/calendar_connection.py">update_target</a>(target_id, \*\*<a href="src/roark_analytics/types/calendar_connection_update_target_params.py">params</a>) -> <a href="./src/roark_analytics/types/calendar_connection_update_target_response.py">CalendarConnectionUpdateTargetResponse</a></code>

# McpServer

Types:

```python
from roark_analytics.types import (
    McpServerCreateResponse,
    McpServerUpdateResponse,
    McpServerListResponse,
    McpServerDeleteResponse,
    McpServerDiscoverResponse,
    McpServerGetByIDResponse,
    McpServerRefreshResponse,
)
```

Methods:

- <code title="post /v1/connections/mcp-server">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">create</a>(\*\*<a href="src/roark_analytics/types/mcp_server_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/mcp_server_create_response.py">McpServerCreateResponse</a></code>
- <code title="patch /v1/connections/mcp-server/{serverId}">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">update</a>(server_id, \*\*<a href="src/roark_analytics/types/mcp_server_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/mcp_server_update_response.py">McpServerUpdateResponse</a></code>
- <code title="get /v1/connections/mcp-server">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">list</a>() -> <a href="./src/roark_analytics/types/mcp_server_list_response.py">McpServerListResponse</a></code>
- <code title="delete /v1/connections/mcp-server/{serverId}">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">delete</a>(server_id) -> <a href="./src/roark_analytics/types/mcp_server_delete_response.py">McpServerDeleteResponse</a></code>
- <code title="post /v1/connections/mcp-server/discover">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">discover</a>(\*\*<a href="src/roark_analytics/types/mcp_server_discover_params.py">params</a>) -> <a href="./src/roark_analytics/types/mcp_server_discover_response.py">McpServerDiscoverResponse</a></code>
- <code title="get /v1/connections/mcp-server/{serverId}">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">get_by_id</a>(server_id) -> <a href="./src/roark_analytics/types/mcp_server_get_by_id_response.py">McpServerGetByIDResponse</a></code>
- <code title="post /v1/connections/mcp-server/{serverId}/refresh">client.mcp_server.<a href="./src/roark_analytics/resources/mcp_server.py">refresh</a>(server_id) -> <a href="./src/roark_analytics/types/mcp_server_refresh_response.py">McpServerRefreshResponse</a></code>

# AgentConnection

Types:

```python
from roark_analytics.types import (
    AgentConnectionCreateResponse,
    AgentConnectionUpdateResponse,
    AgentConnectionListResponse,
    AgentConnectionDeleteResponse,
    AgentConnectionCancelBackfillResponse,
    AgentConnectionCreateBackfillResponse,
    AgentConnectionDiscoverResponse,
    AgentConnectionGetByIDResponse,
    AgentConnectionListBackfillsResponse,
    AgentConnectionListProvidersResponse,
)
```

Methods:

- <code title="post /v1/connections/agent">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">create</a>(\*\*<a href="src/roark_analytics/types/agent_connection_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_create_response.py">AgentConnectionCreateResponse</a></code>
- <code title="patch /v1/connections/agent/{connectionId}">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">update</a>(connection_id, \*\*<a href="src/roark_analytics/types/agent_connection_update_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_update_response.py">AgentConnectionUpdateResponse</a></code>
- <code title="get /v1/connections/agent">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">list</a>(\*\*<a href="src/roark_analytics/types/agent_connection_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_list_response.py">AgentConnectionListResponse</a></code>
- <code title="delete /v1/connections/agent/{connectionId}">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">delete</a>(connection_id) -> <a href="./src/roark_analytics/types/agent_connection_delete_response.py">AgentConnectionDeleteResponse</a></code>
- <code title="post /v1/connections/agent/{connectionId}/backfills/{backfillId}/cancel">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">cancel_backfill</a>(backfill_id, \*\*<a href="src/roark_analytics/types/agent_connection_cancel_backfill_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_cancel_backfill_response.py">AgentConnectionCancelBackfillResponse</a></code>
- <code title="post /v1/connections/agent/{connectionId}/backfills">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">create_backfill</a>(connection_id, \*\*<a href="src/roark_analytics/types/agent_connection_create_backfill_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_create_backfill_response.py">AgentConnectionCreateBackfillResponse</a></code>
- <code title="post /v1/connections/agent/discover">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">discover</a>(\*\*<a href="src/roark_analytics/types/agent_connection_discover_params.py">params</a>) -> <a href="./src/roark_analytics/types/agent_connection_discover_response.py">AgentConnectionDiscoverResponse</a></code>
- <code title="get /v1/connections/agent/{connectionId}">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">get_by_id</a>(connection_id) -> <a href="./src/roark_analytics/types/agent_connection_get_by_id_response.py">AgentConnectionGetByIDResponse</a></code>
- <code title="get /v1/connections/agent/{connectionId}/backfills">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">list_backfills</a>(connection_id) -> <a href="./src/roark_analytics/types/agent_connection_list_backfills_response.py">AgentConnectionListBackfillsResponse</a></code>
- <code title="get /v1/connections/agent/providers">client.agent_connection.<a href="./src/roark_analytics/resources/agent_connection.py">list_providers</a>() -> <a href="./src/roark_analytics/types/agent_connection_list_providers_response.py">AgentConnectionListProvidersResponse</a></code>

# Webhook

Types:

```python
from roark_analytics.types import (
    WebhookCreateResponse,
    WebhookListResponse,
    WebhookDeleteResponse,
    WebhookGetByIDResponse,
)
```

Methods:

- <code title="post /v1/webhook">client.webhook.<a href="./src/roark_analytics/resources/webhook.py">create</a>(\*\*<a href="src/roark_analytics/types/webhook_create_params.py">params</a>) -> <a href="./src/roark_analytics/types/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="get /v1/webhook">client.webhook.<a href="./src/roark_analytics/resources/webhook.py">list</a>(\*\*<a href="src/roark_analytics/types/webhook_list_params.py">params</a>) -> <a href="./src/roark_analytics/types/webhook_list_response.py">WebhookListResponse</a></code>
- <code title="delete /v1/webhook/{webhookId}">client.webhook.<a href="./src/roark_analytics/resources/webhook.py">delete</a>(webhook_id) -> <a href="./src/roark_analytics/types/webhook_delete_response.py">WebhookDeleteResponse</a></code>
- <code title="get /v1/webhook/{webhookId}">client.webhook.<a href="./src/roark_analytics/resources/webhook.py">get_by_id</a>(webhook_id) -> <a href="./src/roark_analytics/types/webhook_get_by_id_response.py">WebhookGetByIDResponse</a></code>

# Benchmark

Types:

```python
from roark_analytics.types import (
    BenchmarkGetLeaderboardResponse,
    BenchmarkGetTargetResponse,
    BenchmarkListMetricsResponse,
    BenchmarkListSuitesResponse,
    BenchmarkListTargetHistoryResponse,
    BenchmarkListTargetScoreSamplesResponse,
)
```

Methods:

- <code title="get /v1/benchmark/leaderboard">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">get_leaderboard</a>(\*\*<a href="src/roark_analytics/types/benchmark_get_leaderboard_params.py">params</a>) -> <a href="./src/roark_analytics/types/benchmark_get_leaderboard_response.py">BenchmarkGetLeaderboardResponse</a></code>
- <code title="get /v1/benchmark/target/{targetKey}">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">get_target</a>(target_key, \*\*<a href="src/roark_analytics/types/benchmark_get_target_params.py">params</a>) -> <a href="./src/roark_analytics/types/benchmark_get_target_response.py">BenchmarkGetTargetResponse</a></code>
- <code title="get /v1/benchmark/metric">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">list_metrics</a>(\*\*<a href="src/roark_analytics/types/benchmark_list_metrics_params.py">params</a>) -> <a href="./src/roark_analytics/types/benchmark_list_metrics_response.py">BenchmarkListMetricsResponse</a></code>
- <code title="get /v1/benchmark/suite">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">list_suites</a>() -> <a href="./src/roark_analytics/types/benchmark_list_suites_response.py">BenchmarkListSuitesResponse</a></code>
- <code title="get /v1/benchmark/target/{targetKey}/history">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">list_target_history</a>(target_key, \*\*<a href="src/roark_analytics/types/benchmark_list_target_history_params.py">params</a>) -> <a href="./src/roark_analytics/types/benchmark_list_target_history_response.py">BenchmarkListTargetHistoryResponse</a></code>
- <code title="get /v1/benchmark/target/{targetKey}/score-sample">client.benchmark.<a href="./src/roark_analytics/resources/benchmark.py">list_target_score_samples</a>(target_key, \*\*<a href="src/roark_analytics/types/benchmark_list_target_score_samples_params.py">params</a>) -> <a href="./src/roark_analytics/types/benchmark_list_target_score_samples_response.py">BenchmarkListTargetScoreSamplesResponse</a></code>

# Config

Types:

```python
from roark_analytics.types import Bundle, ConfigFlowStep, ConfigApplyResponse, ConfigDiffResponse
```

Methods:

- <code title="post /v1/config/apply">client.config.<a href="./src/roark_analytics/resources/config.py">apply</a>(\*\*<a href="src/roark_analytics/types/config_apply_params.py">params</a>) -> <a href="./src/roark_analytics/types/config_apply_response.py">ConfigApplyResponse</a></code>
- <code title="post /v1/config/diff">client.config.<a href="./src/roark_analytics/resources/config.py">diff</a>(\*\*<a href="src/roark_analytics/types/config_diff_params.py">params</a>) -> <a href="./src/roark_analytics/types/config_diff_response.py">ConfigDiffResponse</a></code>
