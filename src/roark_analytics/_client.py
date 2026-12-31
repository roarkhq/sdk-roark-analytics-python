# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import is_given, get_async_library
from ._compat import cached_property
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import RoarkError, APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import (
        me,
        call,
        tool,
        agent,
        usage,
        config,
        health,
        metric,
        project,
        webhook,
        customer,
        analytics,
        benchmark,
        dashboard,
        mcp_server,
        simulation,
        agent_draft,
        live_report,
        agent_config,
        agent_prompt,
        conversation,
        phone_number,
        agent_version,
        customer_flow,
        metric_policy,
        agent_endpoint,
        agent_timeline,
        knowledge_base,
        metric_variant,
        simulation_job,
        autoimprove_job,
        model_migration,
        agent_connection,
        simulation_group,
        voice_compliance,
        agent_conversation,
        simulation_persona,
        calendar_connection,
        simulation_run_plan,
        simulation_template,
        customer_flow_folder,
        simulation_run_group,
        metric_collection_job,
        phone_number_end_user,
        simulation_audio_clip,
        agent_device_tool_list,
        simulation_environment,
        agent_autoimprove_suite,
        customer_flow_edge_case,
        http_request_definition,
        simulation_phone_number,
        simulation_run_plan_job,
        simulation_tool_fixture,
        simulation_job_tool_mock,
        model_migration_replay_set,
        simulation_auto_optimization,
    )
    from .resources.me import MeResource, AsyncMeResource
    from .resources.call import CallResource, AsyncCallResource
    from .resources.tool import ToolResource, AsyncToolResource
    from .resources.agent import AgentResource, AsyncAgentResource
    from .resources.usage import UsageResource, AsyncUsageResource
    from .resources.config import ConfigResource, AsyncConfigResource
    from .resources.health import HealthResource, AsyncHealthResource
    from .resources.metric import MetricResource, AsyncMetricResource
    from .resources.project import ProjectResource, AsyncProjectResource
    from .resources.webhook import WebhookResource, AsyncWebhookResource
    from .resources.customer import CustomerResource, AsyncCustomerResource
    from .resources.analytics import AnalyticsResource, AsyncAnalyticsResource
    from .resources.benchmark import BenchmarkResource, AsyncBenchmarkResource
    from .resources.dashboard import DashboardResource, AsyncDashboardResource
    from .resources.mcp_server import McpServerResource, AsyncMcpServerResource
    from .resources.simulation import SimulationResource, AsyncSimulationResource
    from .resources.agent_draft import AgentDraftResource, AsyncAgentDraftResource
    from .resources.live_report import LiveReportResource, AsyncLiveReportResource
    from .resources.agent_config import AgentConfigResource, AsyncAgentConfigResource
    from .resources.agent_prompt import AgentPromptResource, AsyncAgentPromptResource
    from .resources.conversation import ConversationResource, AsyncConversationResource
    from .resources.phone_number import PhoneNumberResource, AsyncPhoneNumberResource
    from .resources.agent_version import AgentVersionResource, AsyncAgentVersionResource
    from .resources.customer_flow import CustomerFlowResource, AsyncCustomerFlowResource
    from .resources.metric_policy import MetricPolicyResource, AsyncMetricPolicyResource
    from .resources.agent_endpoint import AgentEndpointResource, AsyncAgentEndpointResource
    from .resources.agent_timeline import AgentTimelineResource, AsyncAgentTimelineResource
    from .resources.knowledge_base import KnowledgeBaseResource, AsyncKnowledgeBaseResource
    from .resources.metric_variant import MetricVariantResource, AsyncMetricVariantResource
    from .resources.simulation_job import SimulationJobResource, AsyncSimulationJobResource
    from .resources.autoimprove_job import AutoimproveJobResource, AsyncAutoimproveJobResource
    from .resources.model_migration import ModelMigrationResource, AsyncModelMigrationResource
    from .resources.agent_connection import AgentConnectionResource, AsyncAgentConnectionResource
    from .resources.simulation_group import SimulationGroupResource, AsyncSimulationGroupResource
    from .resources.voice_compliance import VoiceComplianceResource, AsyncVoiceComplianceResource
    from .resources.agent_conversation import AgentConversationResource, AsyncAgentConversationResource
    from .resources.simulation_persona import SimulationPersonaResource, AsyncSimulationPersonaResource
    from .resources.calendar_connection import CalendarConnectionResource, AsyncCalendarConnectionResource
    from .resources.simulation_run_plan import SimulationRunPlanResource, AsyncSimulationRunPlanResource
    from .resources.simulation_template import SimulationTemplateResource, AsyncSimulationTemplateResource
    from .resources.customer_flow_folder import CustomerFlowFolderResource, AsyncCustomerFlowFolderResource
    from .resources.simulation_run_group import SimulationRunGroupResource, AsyncSimulationRunGroupResource
    from .resources.metric_collection_job import MetricCollectionJobResource, AsyncMetricCollectionJobResource
    from .resources.phone_number_end_user import PhoneNumberEndUserResource, AsyncPhoneNumberEndUserResource
    from .resources.simulation_audio_clip import SimulationAudioClipResource, AsyncSimulationAudioClipResource
    from .resources.agent_device_tool_list import AgentDeviceToolListResource, AsyncAgentDeviceToolListResource
    from .resources.simulation_environment import SimulationEnvironmentResource, AsyncSimulationEnvironmentResource
    from .resources.agent_autoimprove_suite import AgentAutoimproveSuiteResource, AsyncAgentAutoimproveSuiteResource
    from .resources.customer_flow_edge_case import CustomerFlowEdgeCaseResource, AsyncCustomerFlowEdgeCaseResource
    from .resources.http_request_definition import HTTPRequestDefinitionResource, AsyncHTTPRequestDefinitionResource
    from .resources.simulation_phone_number import SimulationPhoneNumberResource, AsyncSimulationPhoneNumberResource
    from .resources.simulation_run_plan_job import SimulationRunPlanJobResource, AsyncSimulationRunPlanJobResource
    from .resources.simulation_tool_fixture import SimulationToolFixtureResource, AsyncSimulationToolFixtureResource
    from .resources.simulation_job_tool_mock import SimulationJobToolMockResource, AsyncSimulationJobToolMockResource
    from .resources.model_migration_replay_set import (
        ModelMigrationReplaySetResource,
        AsyncModelMigrationReplaySetResource,
    )
    from .resources.simulation_auto_optimization import (
        SimulationAutoOptimizationResource,
        AsyncSimulationAutoOptimizationResource,
    )

__all__ = ["Timeout", "Transport", "ProxiesTypes", "RequestOptions", "Roark", "AsyncRoark", "Client", "AsyncClient"]


class Roark(SyncAPIClient):
    # client options
    bearer_token: str

    def __init__(
        self,
        *,
        bearer_token: str | None = None,
        project: str | None | NotGiven = not_given,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous Roark client instance.

        This automatically infers the `bearer_token` argument from the `ROARK_API_BEARER_TOKEN` environment variable if it is not provided.
        It does the same for `project` from `ROARK_PROJECT_ID`; pass `project=None` to opt out of an inherited one.
        """
        if bearer_token is None:
            bearer_token = os.environ.get("ROARK_API_BEARER_TOKEN")
        if bearer_token is None:
            raise RoarkError(
                "The bearer_token client option must be set either by passing bearer_token to the client or by setting the ROARK_API_BEARER_TOKEN environment variable"
            )
        self.bearer_token = bearer_token

        # Only a user credential needs a project: it reaches every project its holder belongs to,
        # so each request has to name one. A project API key names its own and ignores this.
        #
        # Kept private, unlike `bearer_token`: `client.project` is the `/v1/projects` resource.
        # Blank is not the same as unset - the API answers an empty `X-Roark-Project-Id` with a
        # 400 - so anything empty after stripping sends no header at all.
        if not is_given(project):
            project = os.environ.get("ROARK_PROJECT_ID")
        self._project = project.strip() or None if isinstance(project, str) else None

        if base_url is None:
            base_url = os.environ.get("ROARK_BASE_URL")
        if base_url is None:
            base_url = f"https://api.roark.ai"

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def health(self) -> HealthResource:
        from .resources.health import HealthResource

        return HealthResource(self)

    @cached_property
    def me(self) -> MeResource:
        from .resources.me import MeResource

        return MeResource(self)

    @cached_property
    def project(self) -> ProjectResource:
        from .resources.project import ProjectResource

        return ProjectResource(self)

    @cached_property
    def usage(self) -> UsageResource:
        from .resources.usage import UsageResource

        return UsageResource(self)

    @cached_property
    def conversation(self) -> ConversationResource:
        from .resources.conversation import ConversationResource

        return ConversationResource(self)

    @cached_property
    def call(self) -> CallResource:
        from .resources.call import CallResource

        return CallResource(self)

    @cached_property
    def analytics(self) -> AnalyticsResource:
        from .resources.analytics import AnalyticsResource

        return AnalyticsResource(self)

    @cached_property
    def dashboard(self) -> DashboardResource:
        from .resources.dashboard import DashboardResource

        return DashboardResource(self)

    @cached_property
    def live_report(self) -> LiveReportResource:
        from .resources.live_report import LiveReportResource

        return LiveReportResource(self)

    @cached_property
    def metric(self) -> MetricResource:
        from .resources.metric import MetricResource

        return MetricResource(self)

    @cached_property
    def metric_policy(self) -> MetricPolicyResource:
        from .resources.metric_policy import MetricPolicyResource

        return MetricPolicyResource(self)

    @cached_property
    def voice_compliance(self) -> VoiceComplianceResource:
        from .resources.voice_compliance import VoiceComplianceResource

        return VoiceComplianceResource(self)

    @cached_property
    def metric_collection_job(self) -> MetricCollectionJobResource:
        from .resources.metric_collection_job import MetricCollectionJobResource

        return MetricCollectionJobResource(self)

    @cached_property
    def metric_variant(self) -> MetricVariantResource:
        from .resources.metric_variant import MetricVariantResource

        return MetricVariantResource(self)

    @cached_property
    def simulation(self) -> SimulationResource:
        from .resources.simulation import SimulationResource

        return SimulationResource(self)

    @cached_property
    def simulation_job(self) -> SimulationJobResource:
        from .resources.simulation_job import SimulationJobResource

        return SimulationJobResource(self)

    @cached_property
    def simulation_job_tool_mock(self) -> SimulationJobToolMockResource:
        from .resources.simulation_job_tool_mock import SimulationJobToolMockResource

        return SimulationJobToolMockResource(self)

    @cached_property
    def simulation_audio_clip(self) -> SimulationAudioClipResource:
        from .resources.simulation_audio_clip import SimulationAudioClipResource

        return SimulationAudioClipResource(self)

    @cached_property
    def simulation_phone_number(self) -> SimulationPhoneNumberResource:
        from .resources.simulation_phone_number import SimulationPhoneNumberResource

        return SimulationPhoneNumberResource(self)

    @cached_property
    def simulation_tool_fixture(self) -> SimulationToolFixtureResource:
        from .resources.simulation_tool_fixture import SimulationToolFixtureResource

        return SimulationToolFixtureResource(self)

    @cached_property
    def simulation_group(self) -> SimulationGroupResource:
        from .resources.simulation_group import SimulationGroupResource

        return SimulationGroupResource(self)

    @cached_property
    def simulation_run_group(self) -> SimulationRunGroupResource:
        from .resources.simulation_run_group import SimulationRunGroupResource

        return SimulationRunGroupResource(self)

    @cached_property
    def simulation_run_plan(self) -> SimulationRunPlanResource:
        from .resources.simulation_run_plan import SimulationRunPlanResource

        return SimulationRunPlanResource(self)

    @cached_property
    def simulation_run_plan_job(self) -> SimulationRunPlanJobResource:
        from .resources.simulation_run_plan_job import SimulationRunPlanJobResource

        return SimulationRunPlanJobResource(self)

    @cached_property
    def simulation_auto_optimization(self) -> SimulationAutoOptimizationResource:
        from .resources.simulation_auto_optimization import SimulationAutoOptimizationResource

        return SimulationAutoOptimizationResource(self)

    @cached_property
    def simulation_persona(self) -> SimulationPersonaResource:
        from .resources.simulation_persona import SimulationPersonaResource

        return SimulationPersonaResource(self)

    @cached_property
    def customer(self) -> CustomerResource:
        from .resources.customer import CustomerResource

        return CustomerResource(self)

    @cached_property
    def simulation_environment(self) -> SimulationEnvironmentResource:
        from .resources.simulation_environment import SimulationEnvironmentResource

        return SimulationEnvironmentResource(self)

    @cached_property
    def simulation_template(self) -> SimulationTemplateResource:
        from .resources.simulation_template import SimulationTemplateResource

        return SimulationTemplateResource(self)

    @cached_property
    def agent_config(self) -> AgentConfigResource:
        from .resources.agent_config import AgentConfigResource

        return AgentConfigResource(self)

    @cached_property
    def autoimprove_job(self) -> AutoimproveJobResource:
        from .resources.autoimprove_job import AutoimproveJobResource

        return AutoimproveJobResource(self)

    @cached_property
    def model_migration(self) -> ModelMigrationResource:
        from .resources.model_migration import ModelMigrationResource

        return ModelMigrationResource(self)

    @cached_property
    def model_migration_replay_set(self) -> ModelMigrationReplaySetResource:
        from .resources.model_migration_replay_set import ModelMigrationReplaySetResource

        return ModelMigrationReplaySetResource(self)

    @cached_property
    def customer_flow(self) -> CustomerFlowResource:
        from .resources.customer_flow import CustomerFlowResource

        return CustomerFlowResource(self)

    @cached_property
    def customer_flow_folder(self) -> CustomerFlowFolderResource:
        from .resources.customer_flow_folder import CustomerFlowFolderResource

        return CustomerFlowFolderResource(self)

    @cached_property
    def customer_flow_edge_case(self) -> CustomerFlowEdgeCaseResource:
        from .resources.customer_flow_edge_case import CustomerFlowEdgeCaseResource

        return CustomerFlowEdgeCaseResource(self)

    @cached_property
    def agent(self) -> AgentResource:
        from .resources.agent import AgentResource

        return AgentResource(self)

    @cached_property
    def agent_endpoint(self) -> AgentEndpointResource:
        from .resources.agent_endpoint import AgentEndpointResource

        return AgentEndpointResource(self)

    @cached_property
    def phone_number(self) -> PhoneNumberResource:
        from .resources.phone_number import PhoneNumberResource

        return PhoneNumberResource(self)

    @cached_property
    def phone_number_end_user(self) -> PhoneNumberEndUserResource:
        from .resources.phone_number_end_user import PhoneNumberEndUserResource

        return PhoneNumberEndUserResource(self)

    @cached_property
    def agent_prompt(self) -> AgentPromptResource:
        from .resources.agent_prompt import AgentPromptResource

        return AgentPromptResource(self)

    @cached_property
    def agent_device_tool_list(self) -> AgentDeviceToolListResource:
        from .resources.agent_device_tool_list import AgentDeviceToolListResource

        return AgentDeviceToolListResource(self)

    @cached_property
    def agent_timeline(self) -> AgentTimelineResource:
        from .resources.agent_timeline import AgentTimelineResource

        return AgentTimelineResource(self)

    @cached_property
    def agent_autoimprove_suite(self) -> AgentAutoimproveSuiteResource:
        from .resources.agent_autoimprove_suite import AgentAutoimproveSuiteResource

        return AgentAutoimproveSuiteResource(self)

    @cached_property
    def agent_version(self) -> AgentVersionResource:
        from .resources.agent_version import AgentVersionResource

        return AgentVersionResource(self)

    @cached_property
    def agent_draft(self) -> AgentDraftResource:
        from .resources.agent_draft import AgentDraftResource

        return AgentDraftResource(self)

    @cached_property
    def agent_conversation(self) -> AgentConversationResource:
        from .resources.agent_conversation import AgentConversationResource

        return AgentConversationResource(self)

    @cached_property
    def tool(self) -> ToolResource:
        from .resources.tool import ToolResource

        return ToolResource(self)

    @cached_property
    def http_request_definition(self) -> HTTPRequestDefinitionResource:
        from .resources.http_request_definition import HTTPRequestDefinitionResource

        return HTTPRequestDefinitionResource(self)

    @cached_property
    def knowledge_base(self) -> KnowledgeBaseResource:
        from .resources.knowledge_base import KnowledgeBaseResource

        return KnowledgeBaseResource(self)

    @cached_property
    def calendar_connection(self) -> CalendarConnectionResource:
        from .resources.calendar_connection import CalendarConnectionResource

        return CalendarConnectionResource(self)

    @cached_property
    def mcp_server(self) -> McpServerResource:
        from .resources.mcp_server import McpServerResource

        return McpServerResource(self)

    @cached_property
    def agent_connection(self) -> AgentConnectionResource:
        from .resources.agent_connection import AgentConnectionResource

        return AgentConnectionResource(self)

    @cached_property
    def webhook(self) -> WebhookResource:
        from .resources.webhook import WebhookResource

        return WebhookResource(self)

    @cached_property
    def benchmark(self) -> BenchmarkResource:
        from .resources.benchmark import BenchmarkResource

        return BenchmarkResource(self)

    @cached_property
    def config(self) -> ConfigResource:
        from .resources.config import ConfigResource

        return ConfigResource(self)

    @cached_property
    def with_raw_response(self) -> RoarkWithRawResponse:
        return RoarkWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RoarkWithStreamedResponse:
        return RoarkWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        bearer_token = self.bearer_token
        return {"Authorization": f"Bearer {bearer_token}"}

    @property
    def project_headers(self) -> dict[str, str]:
        """The project header, when the client was given a project.

        Not part of `auth_headers`: it is not authentication, it selects which of the projects the
        credential can already reach this request is for.
        """
        if self._project is None:
            return {}
        return {"X-Roark-Project-Id": self._project}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": "false",
            **self.project_headers,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        bearer_token: str | None = None,
        project: str | None | NotGiven = not_given,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            bearer_token=bearer_token or self.bearer_token,
            project=project if is_given(project) else self._project,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncRoark(AsyncAPIClient):
    # client options
    bearer_token: str

    def __init__(
        self,
        *,
        bearer_token: str | None = None,
        project: str | None | NotGiven = not_given,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncRoark client instance.

        This automatically infers the `bearer_token` argument from the `ROARK_API_BEARER_TOKEN` environment variable if it is not provided.
        It does the same for `project` from `ROARK_PROJECT_ID`; pass `project=None` to opt out of an inherited one.
        """
        if bearer_token is None:
            bearer_token = os.environ.get("ROARK_API_BEARER_TOKEN")
        if bearer_token is None:
            raise RoarkError(
                "The bearer_token client option must be set either by passing bearer_token to the client or by setting the ROARK_API_BEARER_TOKEN environment variable"
            )
        self.bearer_token = bearer_token

        # Only a user credential needs a project: it reaches every project its holder belongs to,
        # so each request has to name one. A project API key names its own and ignores this.
        #
        # Kept private, unlike `bearer_token`: `client.project` is the `/v1/projects` resource.
        # Blank is not the same as unset - the API answers an empty `X-Roark-Project-Id` with a
        # 400 - so anything empty after stripping sends no header at all.
        if not is_given(project):
            project = os.environ.get("ROARK_PROJECT_ID")
        self._project = project.strip() or None if isinstance(project, str) else None

        if base_url is None:
            base_url = os.environ.get("ROARK_BASE_URL")
        if base_url is None:
            base_url = f"https://api.roark.ai"

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def health(self) -> AsyncHealthResource:
        from .resources.health import AsyncHealthResource

        return AsyncHealthResource(self)

    @cached_property
    def me(self) -> AsyncMeResource:
        from .resources.me import AsyncMeResource

        return AsyncMeResource(self)

    @cached_property
    def project(self) -> AsyncProjectResource:
        from .resources.project import AsyncProjectResource

        return AsyncProjectResource(self)

    @cached_property
    def usage(self) -> AsyncUsageResource:
        from .resources.usage import AsyncUsageResource

        return AsyncUsageResource(self)

    @cached_property
    def conversation(self) -> AsyncConversationResource:
        from .resources.conversation import AsyncConversationResource

        return AsyncConversationResource(self)

    @cached_property
    def call(self) -> AsyncCallResource:
        from .resources.call import AsyncCallResource

        return AsyncCallResource(self)

    @cached_property
    def analytics(self) -> AsyncAnalyticsResource:
        from .resources.analytics import AsyncAnalyticsResource

        return AsyncAnalyticsResource(self)

    @cached_property
    def dashboard(self) -> AsyncDashboardResource:
        from .resources.dashboard import AsyncDashboardResource

        return AsyncDashboardResource(self)

    @cached_property
    def live_report(self) -> AsyncLiveReportResource:
        from .resources.live_report import AsyncLiveReportResource

        return AsyncLiveReportResource(self)

    @cached_property
    def metric(self) -> AsyncMetricResource:
        from .resources.metric import AsyncMetricResource

        return AsyncMetricResource(self)

    @cached_property
    def metric_policy(self) -> AsyncMetricPolicyResource:
        from .resources.metric_policy import AsyncMetricPolicyResource

        return AsyncMetricPolicyResource(self)

    @cached_property
    def voice_compliance(self) -> AsyncVoiceComplianceResource:
        from .resources.voice_compliance import AsyncVoiceComplianceResource

        return AsyncVoiceComplianceResource(self)

    @cached_property
    def metric_collection_job(self) -> AsyncMetricCollectionJobResource:
        from .resources.metric_collection_job import AsyncMetricCollectionJobResource

        return AsyncMetricCollectionJobResource(self)

    @cached_property
    def metric_variant(self) -> AsyncMetricVariantResource:
        from .resources.metric_variant import AsyncMetricVariantResource

        return AsyncMetricVariantResource(self)

    @cached_property
    def simulation(self) -> AsyncSimulationResource:
        from .resources.simulation import AsyncSimulationResource

        return AsyncSimulationResource(self)

    @cached_property
    def simulation_job(self) -> AsyncSimulationJobResource:
        from .resources.simulation_job import AsyncSimulationJobResource

        return AsyncSimulationJobResource(self)

    @cached_property
    def simulation_job_tool_mock(self) -> AsyncSimulationJobToolMockResource:
        from .resources.simulation_job_tool_mock import AsyncSimulationJobToolMockResource

        return AsyncSimulationJobToolMockResource(self)

    @cached_property
    def simulation_audio_clip(self) -> AsyncSimulationAudioClipResource:
        from .resources.simulation_audio_clip import AsyncSimulationAudioClipResource

        return AsyncSimulationAudioClipResource(self)

    @cached_property
    def simulation_phone_number(self) -> AsyncSimulationPhoneNumberResource:
        from .resources.simulation_phone_number import AsyncSimulationPhoneNumberResource

        return AsyncSimulationPhoneNumberResource(self)

    @cached_property
    def simulation_tool_fixture(self) -> AsyncSimulationToolFixtureResource:
        from .resources.simulation_tool_fixture import AsyncSimulationToolFixtureResource

        return AsyncSimulationToolFixtureResource(self)

    @cached_property
    def simulation_group(self) -> AsyncSimulationGroupResource:
        from .resources.simulation_group import AsyncSimulationGroupResource

        return AsyncSimulationGroupResource(self)

    @cached_property
    def simulation_run_group(self) -> AsyncSimulationRunGroupResource:
        from .resources.simulation_run_group import AsyncSimulationRunGroupResource

        return AsyncSimulationRunGroupResource(self)

    @cached_property
    def simulation_run_plan(self) -> AsyncSimulationRunPlanResource:
        from .resources.simulation_run_plan import AsyncSimulationRunPlanResource

        return AsyncSimulationRunPlanResource(self)

    @cached_property
    def simulation_run_plan_job(self) -> AsyncSimulationRunPlanJobResource:
        from .resources.simulation_run_plan_job import AsyncSimulationRunPlanJobResource

        return AsyncSimulationRunPlanJobResource(self)

    @cached_property
    def simulation_auto_optimization(self) -> AsyncSimulationAutoOptimizationResource:
        from .resources.simulation_auto_optimization import AsyncSimulationAutoOptimizationResource

        return AsyncSimulationAutoOptimizationResource(self)

    @cached_property
    def simulation_persona(self) -> AsyncSimulationPersonaResource:
        from .resources.simulation_persona import AsyncSimulationPersonaResource

        return AsyncSimulationPersonaResource(self)

    @cached_property
    def customer(self) -> AsyncCustomerResource:
        from .resources.customer import AsyncCustomerResource

        return AsyncCustomerResource(self)

    @cached_property
    def simulation_environment(self) -> AsyncSimulationEnvironmentResource:
        from .resources.simulation_environment import AsyncSimulationEnvironmentResource

        return AsyncSimulationEnvironmentResource(self)

    @cached_property
    def simulation_template(self) -> AsyncSimulationTemplateResource:
        from .resources.simulation_template import AsyncSimulationTemplateResource

        return AsyncSimulationTemplateResource(self)

    @cached_property
    def agent_config(self) -> AsyncAgentConfigResource:
        from .resources.agent_config import AsyncAgentConfigResource

        return AsyncAgentConfigResource(self)

    @cached_property
    def autoimprove_job(self) -> AsyncAutoimproveJobResource:
        from .resources.autoimprove_job import AsyncAutoimproveJobResource

        return AsyncAutoimproveJobResource(self)

    @cached_property
    def model_migration(self) -> AsyncModelMigrationResource:
        from .resources.model_migration import AsyncModelMigrationResource

        return AsyncModelMigrationResource(self)

    @cached_property
    def model_migration_replay_set(self) -> AsyncModelMigrationReplaySetResource:
        from .resources.model_migration_replay_set import AsyncModelMigrationReplaySetResource

        return AsyncModelMigrationReplaySetResource(self)

    @cached_property
    def customer_flow(self) -> AsyncCustomerFlowResource:
        from .resources.customer_flow import AsyncCustomerFlowResource

        return AsyncCustomerFlowResource(self)

    @cached_property
    def customer_flow_folder(self) -> AsyncCustomerFlowFolderResource:
        from .resources.customer_flow_folder import AsyncCustomerFlowFolderResource

        return AsyncCustomerFlowFolderResource(self)

    @cached_property
    def customer_flow_edge_case(self) -> AsyncCustomerFlowEdgeCaseResource:
        from .resources.customer_flow_edge_case import AsyncCustomerFlowEdgeCaseResource

        return AsyncCustomerFlowEdgeCaseResource(self)

    @cached_property
    def agent(self) -> AsyncAgentResource:
        from .resources.agent import AsyncAgentResource

        return AsyncAgentResource(self)

    @cached_property
    def agent_endpoint(self) -> AsyncAgentEndpointResource:
        from .resources.agent_endpoint import AsyncAgentEndpointResource

        return AsyncAgentEndpointResource(self)

    @cached_property
    def phone_number(self) -> AsyncPhoneNumberResource:
        from .resources.phone_number import AsyncPhoneNumberResource

        return AsyncPhoneNumberResource(self)

    @cached_property
    def phone_number_end_user(self) -> AsyncPhoneNumberEndUserResource:
        from .resources.phone_number_end_user import AsyncPhoneNumberEndUserResource

        return AsyncPhoneNumberEndUserResource(self)

    @cached_property
    def agent_prompt(self) -> AsyncAgentPromptResource:
        from .resources.agent_prompt import AsyncAgentPromptResource

        return AsyncAgentPromptResource(self)

    @cached_property
    def agent_device_tool_list(self) -> AsyncAgentDeviceToolListResource:
        from .resources.agent_device_tool_list import AsyncAgentDeviceToolListResource

        return AsyncAgentDeviceToolListResource(self)

    @cached_property
    def agent_timeline(self) -> AsyncAgentTimelineResource:
        from .resources.agent_timeline import AsyncAgentTimelineResource

        return AsyncAgentTimelineResource(self)

    @cached_property
    def agent_autoimprove_suite(self) -> AsyncAgentAutoimproveSuiteResource:
        from .resources.agent_autoimprove_suite import AsyncAgentAutoimproveSuiteResource

        return AsyncAgentAutoimproveSuiteResource(self)

    @cached_property
    def agent_version(self) -> AsyncAgentVersionResource:
        from .resources.agent_version import AsyncAgentVersionResource

        return AsyncAgentVersionResource(self)

    @cached_property
    def agent_draft(self) -> AsyncAgentDraftResource:
        from .resources.agent_draft import AsyncAgentDraftResource

        return AsyncAgentDraftResource(self)

    @cached_property
    def agent_conversation(self) -> AsyncAgentConversationResource:
        from .resources.agent_conversation import AsyncAgentConversationResource

        return AsyncAgentConversationResource(self)

    @cached_property
    def tool(self) -> AsyncToolResource:
        from .resources.tool import AsyncToolResource

        return AsyncToolResource(self)

    @cached_property
    def http_request_definition(self) -> AsyncHTTPRequestDefinitionResource:
        from .resources.http_request_definition import AsyncHTTPRequestDefinitionResource

        return AsyncHTTPRequestDefinitionResource(self)

    @cached_property
    def knowledge_base(self) -> AsyncKnowledgeBaseResource:
        from .resources.knowledge_base import AsyncKnowledgeBaseResource

        return AsyncKnowledgeBaseResource(self)

    @cached_property
    def calendar_connection(self) -> AsyncCalendarConnectionResource:
        from .resources.calendar_connection import AsyncCalendarConnectionResource

        return AsyncCalendarConnectionResource(self)

    @cached_property
    def mcp_server(self) -> AsyncMcpServerResource:
        from .resources.mcp_server import AsyncMcpServerResource

        return AsyncMcpServerResource(self)

    @cached_property
    def agent_connection(self) -> AsyncAgentConnectionResource:
        from .resources.agent_connection import AsyncAgentConnectionResource

        return AsyncAgentConnectionResource(self)

    @cached_property
    def webhook(self) -> AsyncWebhookResource:
        from .resources.webhook import AsyncWebhookResource

        return AsyncWebhookResource(self)

    @cached_property
    def benchmark(self) -> AsyncBenchmarkResource:
        from .resources.benchmark import AsyncBenchmarkResource

        return AsyncBenchmarkResource(self)

    @cached_property
    def config(self) -> AsyncConfigResource:
        from .resources.config import AsyncConfigResource

        return AsyncConfigResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncRoarkWithRawResponse:
        return AsyncRoarkWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRoarkWithStreamedResponse:
        return AsyncRoarkWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="comma")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        bearer_token = self.bearer_token
        return {"Authorization": f"Bearer {bearer_token}"}

    @property
    def project_headers(self) -> dict[str, str]:
        """The project header, when the client was given a project.

        Not part of `auth_headers`: it is not authentication, it selects which of the projects the
        credential can already reach this request is for.
        """
        if self._project is None:
            return {}
        return {"X-Roark-Project-Id": self._project}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Stainless-Async": f"async:{get_async_library()}",
            **self.project_headers,
            **self._custom_headers,
        }

    def copy(
        self,
        *,
        bearer_token: str | None = None,
        project: str | None | NotGiven = not_given,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        return self.__class__(
            bearer_token=bearer_token or self.bearer_token,
            project=project if is_given(project) else self._project,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class RoarkWithRawResponse:
    _client: Roark

    def __init__(self, client: Roark) -> None:
        self._client = client

    @cached_property
    def health(self) -> health.HealthResourceWithRawResponse:
        from .resources.health import HealthResourceWithRawResponse

        return HealthResourceWithRawResponse(self._client.health)

    @cached_property
    def me(self) -> me.MeResourceWithRawResponse:
        from .resources.me import MeResourceWithRawResponse

        return MeResourceWithRawResponse(self._client.me)

    @cached_property
    def project(self) -> project.ProjectResourceWithRawResponse:
        from .resources.project import ProjectResourceWithRawResponse

        return ProjectResourceWithRawResponse(self._client.project)

    @cached_property
    def usage(self) -> usage.UsageResourceWithRawResponse:
        from .resources.usage import UsageResourceWithRawResponse

        return UsageResourceWithRawResponse(self._client.usage)

    @cached_property
    def conversation(self) -> conversation.ConversationResourceWithRawResponse:
        from .resources.conversation import ConversationResourceWithRawResponse

        return ConversationResourceWithRawResponse(self._client.conversation)

    @cached_property
    def call(self) -> call.CallResourceWithRawResponse:
        from .resources.call import CallResourceWithRawResponse

        return CallResourceWithRawResponse(self._client.call)

    @cached_property
    def analytics(self) -> analytics.AnalyticsResourceWithRawResponse:
        from .resources.analytics import AnalyticsResourceWithRawResponse

        return AnalyticsResourceWithRawResponse(self._client.analytics)

    @cached_property
    def dashboard(self) -> dashboard.DashboardResourceWithRawResponse:
        from .resources.dashboard import DashboardResourceWithRawResponse

        return DashboardResourceWithRawResponse(self._client.dashboard)

    @cached_property
    def live_report(self) -> live_report.LiveReportResourceWithRawResponse:
        from .resources.live_report import LiveReportResourceWithRawResponse

        return LiveReportResourceWithRawResponse(self._client.live_report)

    @cached_property
    def metric(self) -> metric.MetricResourceWithRawResponse:
        from .resources.metric import MetricResourceWithRawResponse

        return MetricResourceWithRawResponse(self._client.metric)

    @cached_property
    def metric_policy(self) -> metric_policy.MetricPolicyResourceWithRawResponse:
        from .resources.metric_policy import MetricPolicyResourceWithRawResponse

        return MetricPolicyResourceWithRawResponse(self._client.metric_policy)

    @cached_property
    def voice_compliance(self) -> voice_compliance.VoiceComplianceResourceWithRawResponse:
        from .resources.voice_compliance import VoiceComplianceResourceWithRawResponse

        return VoiceComplianceResourceWithRawResponse(self._client.voice_compliance)

    @cached_property
    def metric_collection_job(self) -> metric_collection_job.MetricCollectionJobResourceWithRawResponse:
        from .resources.metric_collection_job import MetricCollectionJobResourceWithRawResponse

        return MetricCollectionJobResourceWithRawResponse(self._client.metric_collection_job)

    @cached_property
    def metric_variant(self) -> metric_variant.MetricVariantResourceWithRawResponse:
        from .resources.metric_variant import MetricVariantResourceWithRawResponse

        return MetricVariantResourceWithRawResponse(self._client.metric_variant)

    @cached_property
    def simulation(self) -> simulation.SimulationResourceWithRawResponse:
        from .resources.simulation import SimulationResourceWithRawResponse

        return SimulationResourceWithRawResponse(self._client.simulation)

    @cached_property
    def simulation_job(self) -> simulation_job.SimulationJobResourceWithRawResponse:
        from .resources.simulation_job import SimulationJobResourceWithRawResponse

        return SimulationJobResourceWithRawResponse(self._client.simulation_job)

    @cached_property
    def simulation_job_tool_mock(self) -> simulation_job_tool_mock.SimulationJobToolMockResourceWithRawResponse:
        from .resources.simulation_job_tool_mock import SimulationJobToolMockResourceWithRawResponse

        return SimulationJobToolMockResourceWithRawResponse(self._client.simulation_job_tool_mock)

    @cached_property
    def simulation_audio_clip(self) -> simulation_audio_clip.SimulationAudioClipResourceWithRawResponse:
        from .resources.simulation_audio_clip import SimulationAudioClipResourceWithRawResponse

        return SimulationAudioClipResourceWithRawResponse(self._client.simulation_audio_clip)

    @cached_property
    def simulation_phone_number(self) -> simulation_phone_number.SimulationPhoneNumberResourceWithRawResponse:
        from .resources.simulation_phone_number import SimulationPhoneNumberResourceWithRawResponse

        return SimulationPhoneNumberResourceWithRawResponse(self._client.simulation_phone_number)

    @cached_property
    def simulation_tool_fixture(self) -> simulation_tool_fixture.SimulationToolFixtureResourceWithRawResponse:
        from .resources.simulation_tool_fixture import SimulationToolFixtureResourceWithRawResponse

        return SimulationToolFixtureResourceWithRawResponse(self._client.simulation_tool_fixture)

    @cached_property
    def simulation_group(self) -> simulation_group.SimulationGroupResourceWithRawResponse:
        from .resources.simulation_group import SimulationGroupResourceWithRawResponse

        return SimulationGroupResourceWithRawResponse(self._client.simulation_group)

    @cached_property
    def simulation_run_group(self) -> simulation_run_group.SimulationRunGroupResourceWithRawResponse:
        from .resources.simulation_run_group import SimulationRunGroupResourceWithRawResponse

        return SimulationRunGroupResourceWithRawResponse(self._client.simulation_run_group)

    @cached_property
    def simulation_run_plan(self) -> simulation_run_plan.SimulationRunPlanResourceWithRawResponse:
        from .resources.simulation_run_plan import SimulationRunPlanResourceWithRawResponse

        return SimulationRunPlanResourceWithRawResponse(self._client.simulation_run_plan)

    @cached_property
    def simulation_run_plan_job(self) -> simulation_run_plan_job.SimulationRunPlanJobResourceWithRawResponse:
        from .resources.simulation_run_plan_job import SimulationRunPlanJobResourceWithRawResponse

        return SimulationRunPlanJobResourceWithRawResponse(self._client.simulation_run_plan_job)

    @cached_property
    def simulation_auto_optimization(
        self,
    ) -> simulation_auto_optimization.SimulationAutoOptimizationResourceWithRawResponse:
        from .resources.simulation_auto_optimization import SimulationAutoOptimizationResourceWithRawResponse

        return SimulationAutoOptimizationResourceWithRawResponse(self._client.simulation_auto_optimization)

    @cached_property
    def simulation_persona(self) -> simulation_persona.SimulationPersonaResourceWithRawResponse:
        from .resources.simulation_persona import SimulationPersonaResourceWithRawResponse

        return SimulationPersonaResourceWithRawResponse(self._client.simulation_persona)

    @cached_property
    def customer(self) -> customer.CustomerResourceWithRawResponse:
        from .resources.customer import CustomerResourceWithRawResponse

        return CustomerResourceWithRawResponse(self._client.customer)

    @cached_property
    def simulation_environment(self) -> simulation_environment.SimulationEnvironmentResourceWithRawResponse:
        from .resources.simulation_environment import SimulationEnvironmentResourceWithRawResponse

        return SimulationEnvironmentResourceWithRawResponse(self._client.simulation_environment)

    @cached_property
    def simulation_template(self) -> simulation_template.SimulationTemplateResourceWithRawResponse:
        from .resources.simulation_template import SimulationTemplateResourceWithRawResponse

        return SimulationTemplateResourceWithRawResponse(self._client.simulation_template)

    @cached_property
    def agent_config(self) -> agent_config.AgentConfigResourceWithRawResponse:
        from .resources.agent_config import AgentConfigResourceWithRawResponse

        return AgentConfigResourceWithRawResponse(self._client.agent_config)

    @cached_property
    def autoimprove_job(self) -> autoimprove_job.AutoimproveJobResourceWithRawResponse:
        from .resources.autoimprove_job import AutoimproveJobResourceWithRawResponse

        return AutoimproveJobResourceWithRawResponse(self._client.autoimprove_job)

    @cached_property
    def model_migration(self) -> model_migration.ModelMigrationResourceWithRawResponse:
        from .resources.model_migration import ModelMigrationResourceWithRawResponse

        return ModelMigrationResourceWithRawResponse(self._client.model_migration)

    @cached_property
    def model_migration_replay_set(self) -> model_migration_replay_set.ModelMigrationReplaySetResourceWithRawResponse:
        from .resources.model_migration_replay_set import ModelMigrationReplaySetResourceWithRawResponse

        return ModelMigrationReplaySetResourceWithRawResponse(self._client.model_migration_replay_set)

    @cached_property
    def customer_flow(self) -> customer_flow.CustomerFlowResourceWithRawResponse:
        from .resources.customer_flow import CustomerFlowResourceWithRawResponse

        return CustomerFlowResourceWithRawResponse(self._client.customer_flow)

    @cached_property
    def customer_flow_folder(self) -> customer_flow_folder.CustomerFlowFolderResourceWithRawResponse:
        from .resources.customer_flow_folder import CustomerFlowFolderResourceWithRawResponse

        return CustomerFlowFolderResourceWithRawResponse(self._client.customer_flow_folder)

    @cached_property
    def customer_flow_edge_case(self) -> customer_flow_edge_case.CustomerFlowEdgeCaseResourceWithRawResponse:
        from .resources.customer_flow_edge_case import CustomerFlowEdgeCaseResourceWithRawResponse

        return CustomerFlowEdgeCaseResourceWithRawResponse(self._client.customer_flow_edge_case)

    @cached_property
    def agent(self) -> agent.AgentResourceWithRawResponse:
        from .resources.agent import AgentResourceWithRawResponse

        return AgentResourceWithRawResponse(self._client.agent)

    @cached_property
    def agent_endpoint(self) -> agent_endpoint.AgentEndpointResourceWithRawResponse:
        from .resources.agent_endpoint import AgentEndpointResourceWithRawResponse

        return AgentEndpointResourceWithRawResponse(self._client.agent_endpoint)

    @cached_property
    def phone_number(self) -> phone_number.PhoneNumberResourceWithRawResponse:
        from .resources.phone_number import PhoneNumberResourceWithRawResponse

        return PhoneNumberResourceWithRawResponse(self._client.phone_number)

    @cached_property
    def phone_number_end_user(self) -> phone_number_end_user.PhoneNumberEndUserResourceWithRawResponse:
        from .resources.phone_number_end_user import PhoneNumberEndUserResourceWithRawResponse

        return PhoneNumberEndUserResourceWithRawResponse(self._client.phone_number_end_user)

    @cached_property
    def agent_prompt(self) -> agent_prompt.AgentPromptResourceWithRawResponse:
        from .resources.agent_prompt import AgentPromptResourceWithRawResponse

        return AgentPromptResourceWithRawResponse(self._client.agent_prompt)

    @cached_property
    def agent_device_tool_list(self) -> agent_device_tool_list.AgentDeviceToolListResourceWithRawResponse:
        from .resources.agent_device_tool_list import AgentDeviceToolListResourceWithRawResponse

        return AgentDeviceToolListResourceWithRawResponse(self._client.agent_device_tool_list)

    @cached_property
    def agent_timeline(self) -> agent_timeline.AgentTimelineResourceWithRawResponse:
        from .resources.agent_timeline import AgentTimelineResourceWithRawResponse

        return AgentTimelineResourceWithRawResponse(self._client.agent_timeline)

    @cached_property
    def agent_autoimprove_suite(self) -> agent_autoimprove_suite.AgentAutoimproveSuiteResourceWithRawResponse:
        from .resources.agent_autoimprove_suite import AgentAutoimproveSuiteResourceWithRawResponse

        return AgentAutoimproveSuiteResourceWithRawResponse(self._client.agent_autoimprove_suite)

    @cached_property
    def agent_version(self) -> agent_version.AgentVersionResourceWithRawResponse:
        from .resources.agent_version import AgentVersionResourceWithRawResponse

        return AgentVersionResourceWithRawResponse(self._client.agent_version)

    @cached_property
    def agent_draft(self) -> agent_draft.AgentDraftResourceWithRawResponse:
        from .resources.agent_draft import AgentDraftResourceWithRawResponse

        return AgentDraftResourceWithRawResponse(self._client.agent_draft)

    @cached_property
    def agent_conversation(self) -> agent_conversation.AgentConversationResourceWithRawResponse:
        from .resources.agent_conversation import AgentConversationResourceWithRawResponse

        return AgentConversationResourceWithRawResponse(self._client.agent_conversation)

    @cached_property
    def tool(self) -> tool.ToolResourceWithRawResponse:
        from .resources.tool import ToolResourceWithRawResponse

        return ToolResourceWithRawResponse(self._client.tool)

    @cached_property
    def http_request_definition(self) -> http_request_definition.HTTPRequestDefinitionResourceWithRawResponse:
        from .resources.http_request_definition import HTTPRequestDefinitionResourceWithRawResponse

        return HTTPRequestDefinitionResourceWithRawResponse(self._client.http_request_definition)

    @cached_property
    def knowledge_base(self) -> knowledge_base.KnowledgeBaseResourceWithRawResponse:
        from .resources.knowledge_base import KnowledgeBaseResourceWithRawResponse

        return KnowledgeBaseResourceWithRawResponse(self._client.knowledge_base)

    @cached_property
    def calendar_connection(self) -> calendar_connection.CalendarConnectionResourceWithRawResponse:
        from .resources.calendar_connection import CalendarConnectionResourceWithRawResponse

        return CalendarConnectionResourceWithRawResponse(self._client.calendar_connection)

    @cached_property
    def mcp_server(self) -> mcp_server.McpServerResourceWithRawResponse:
        from .resources.mcp_server import McpServerResourceWithRawResponse

        return McpServerResourceWithRawResponse(self._client.mcp_server)

    @cached_property
    def agent_connection(self) -> agent_connection.AgentConnectionResourceWithRawResponse:
        from .resources.agent_connection import AgentConnectionResourceWithRawResponse

        return AgentConnectionResourceWithRawResponse(self._client.agent_connection)

    @cached_property
    def webhook(self) -> webhook.WebhookResourceWithRawResponse:
        from .resources.webhook import WebhookResourceWithRawResponse

        return WebhookResourceWithRawResponse(self._client.webhook)

    @cached_property
    def benchmark(self) -> benchmark.BenchmarkResourceWithRawResponse:
        from .resources.benchmark import BenchmarkResourceWithRawResponse

        return BenchmarkResourceWithRawResponse(self._client.benchmark)

    @cached_property
    def config(self) -> config.ConfigResourceWithRawResponse:
        from .resources.config import ConfigResourceWithRawResponse

        return ConfigResourceWithRawResponse(self._client.config)


class AsyncRoarkWithRawResponse:
    _client: AsyncRoark

    def __init__(self, client: AsyncRoark) -> None:
        self._client = client

    @cached_property
    def health(self) -> health.AsyncHealthResourceWithRawResponse:
        from .resources.health import AsyncHealthResourceWithRawResponse

        return AsyncHealthResourceWithRawResponse(self._client.health)

    @cached_property
    def me(self) -> me.AsyncMeResourceWithRawResponse:
        from .resources.me import AsyncMeResourceWithRawResponse

        return AsyncMeResourceWithRawResponse(self._client.me)

    @cached_property
    def project(self) -> project.AsyncProjectResourceWithRawResponse:
        from .resources.project import AsyncProjectResourceWithRawResponse

        return AsyncProjectResourceWithRawResponse(self._client.project)

    @cached_property
    def usage(self) -> usage.AsyncUsageResourceWithRawResponse:
        from .resources.usage import AsyncUsageResourceWithRawResponse

        return AsyncUsageResourceWithRawResponse(self._client.usage)

    @cached_property
    def conversation(self) -> conversation.AsyncConversationResourceWithRawResponse:
        from .resources.conversation import AsyncConversationResourceWithRawResponse

        return AsyncConversationResourceWithRawResponse(self._client.conversation)

    @cached_property
    def call(self) -> call.AsyncCallResourceWithRawResponse:
        from .resources.call import AsyncCallResourceWithRawResponse

        return AsyncCallResourceWithRawResponse(self._client.call)

    @cached_property
    def analytics(self) -> analytics.AsyncAnalyticsResourceWithRawResponse:
        from .resources.analytics import AsyncAnalyticsResourceWithRawResponse

        return AsyncAnalyticsResourceWithRawResponse(self._client.analytics)

    @cached_property
    def dashboard(self) -> dashboard.AsyncDashboardResourceWithRawResponse:
        from .resources.dashboard import AsyncDashboardResourceWithRawResponse

        return AsyncDashboardResourceWithRawResponse(self._client.dashboard)

    @cached_property
    def live_report(self) -> live_report.AsyncLiveReportResourceWithRawResponse:
        from .resources.live_report import AsyncLiveReportResourceWithRawResponse

        return AsyncLiveReportResourceWithRawResponse(self._client.live_report)

    @cached_property
    def metric(self) -> metric.AsyncMetricResourceWithRawResponse:
        from .resources.metric import AsyncMetricResourceWithRawResponse

        return AsyncMetricResourceWithRawResponse(self._client.metric)

    @cached_property
    def metric_policy(self) -> metric_policy.AsyncMetricPolicyResourceWithRawResponse:
        from .resources.metric_policy import AsyncMetricPolicyResourceWithRawResponse

        return AsyncMetricPolicyResourceWithRawResponse(self._client.metric_policy)

    @cached_property
    def voice_compliance(self) -> voice_compliance.AsyncVoiceComplianceResourceWithRawResponse:
        from .resources.voice_compliance import AsyncVoiceComplianceResourceWithRawResponse

        return AsyncVoiceComplianceResourceWithRawResponse(self._client.voice_compliance)

    @cached_property
    def metric_collection_job(self) -> metric_collection_job.AsyncMetricCollectionJobResourceWithRawResponse:
        from .resources.metric_collection_job import AsyncMetricCollectionJobResourceWithRawResponse

        return AsyncMetricCollectionJobResourceWithRawResponse(self._client.metric_collection_job)

    @cached_property
    def metric_variant(self) -> metric_variant.AsyncMetricVariantResourceWithRawResponse:
        from .resources.metric_variant import AsyncMetricVariantResourceWithRawResponse

        return AsyncMetricVariantResourceWithRawResponse(self._client.metric_variant)

    @cached_property
    def simulation(self) -> simulation.AsyncSimulationResourceWithRawResponse:
        from .resources.simulation import AsyncSimulationResourceWithRawResponse

        return AsyncSimulationResourceWithRawResponse(self._client.simulation)

    @cached_property
    def simulation_job(self) -> simulation_job.AsyncSimulationJobResourceWithRawResponse:
        from .resources.simulation_job import AsyncSimulationJobResourceWithRawResponse

        return AsyncSimulationJobResourceWithRawResponse(self._client.simulation_job)

    @cached_property
    def simulation_job_tool_mock(self) -> simulation_job_tool_mock.AsyncSimulationJobToolMockResourceWithRawResponse:
        from .resources.simulation_job_tool_mock import AsyncSimulationJobToolMockResourceWithRawResponse

        return AsyncSimulationJobToolMockResourceWithRawResponse(self._client.simulation_job_tool_mock)

    @cached_property
    def simulation_audio_clip(self) -> simulation_audio_clip.AsyncSimulationAudioClipResourceWithRawResponse:
        from .resources.simulation_audio_clip import AsyncSimulationAudioClipResourceWithRawResponse

        return AsyncSimulationAudioClipResourceWithRawResponse(self._client.simulation_audio_clip)

    @cached_property
    def simulation_phone_number(self) -> simulation_phone_number.AsyncSimulationPhoneNumberResourceWithRawResponse:
        from .resources.simulation_phone_number import AsyncSimulationPhoneNumberResourceWithRawResponse

        return AsyncSimulationPhoneNumberResourceWithRawResponse(self._client.simulation_phone_number)

    @cached_property
    def simulation_tool_fixture(self) -> simulation_tool_fixture.AsyncSimulationToolFixtureResourceWithRawResponse:
        from .resources.simulation_tool_fixture import AsyncSimulationToolFixtureResourceWithRawResponse

        return AsyncSimulationToolFixtureResourceWithRawResponse(self._client.simulation_tool_fixture)

    @cached_property
    def simulation_group(self) -> simulation_group.AsyncSimulationGroupResourceWithRawResponse:
        from .resources.simulation_group import AsyncSimulationGroupResourceWithRawResponse

        return AsyncSimulationGroupResourceWithRawResponse(self._client.simulation_group)

    @cached_property
    def simulation_run_group(self) -> simulation_run_group.AsyncSimulationRunGroupResourceWithRawResponse:
        from .resources.simulation_run_group import AsyncSimulationRunGroupResourceWithRawResponse

        return AsyncSimulationRunGroupResourceWithRawResponse(self._client.simulation_run_group)

    @cached_property
    def simulation_run_plan(self) -> simulation_run_plan.AsyncSimulationRunPlanResourceWithRawResponse:
        from .resources.simulation_run_plan import AsyncSimulationRunPlanResourceWithRawResponse

        return AsyncSimulationRunPlanResourceWithRawResponse(self._client.simulation_run_plan)

    @cached_property
    def simulation_run_plan_job(self) -> simulation_run_plan_job.AsyncSimulationRunPlanJobResourceWithRawResponse:
        from .resources.simulation_run_plan_job import AsyncSimulationRunPlanJobResourceWithRawResponse

        return AsyncSimulationRunPlanJobResourceWithRawResponse(self._client.simulation_run_plan_job)

    @cached_property
    def simulation_auto_optimization(
        self,
    ) -> simulation_auto_optimization.AsyncSimulationAutoOptimizationResourceWithRawResponse:
        from .resources.simulation_auto_optimization import AsyncSimulationAutoOptimizationResourceWithRawResponse

        return AsyncSimulationAutoOptimizationResourceWithRawResponse(self._client.simulation_auto_optimization)

    @cached_property
    def simulation_persona(self) -> simulation_persona.AsyncSimulationPersonaResourceWithRawResponse:
        from .resources.simulation_persona import AsyncSimulationPersonaResourceWithRawResponse

        return AsyncSimulationPersonaResourceWithRawResponse(self._client.simulation_persona)

    @cached_property
    def customer(self) -> customer.AsyncCustomerResourceWithRawResponse:
        from .resources.customer import AsyncCustomerResourceWithRawResponse

        return AsyncCustomerResourceWithRawResponse(self._client.customer)

    @cached_property
    def simulation_environment(self) -> simulation_environment.AsyncSimulationEnvironmentResourceWithRawResponse:
        from .resources.simulation_environment import AsyncSimulationEnvironmentResourceWithRawResponse

        return AsyncSimulationEnvironmentResourceWithRawResponse(self._client.simulation_environment)

    @cached_property
    def simulation_template(self) -> simulation_template.AsyncSimulationTemplateResourceWithRawResponse:
        from .resources.simulation_template import AsyncSimulationTemplateResourceWithRawResponse

        return AsyncSimulationTemplateResourceWithRawResponse(self._client.simulation_template)

    @cached_property
    def agent_config(self) -> agent_config.AsyncAgentConfigResourceWithRawResponse:
        from .resources.agent_config import AsyncAgentConfigResourceWithRawResponse

        return AsyncAgentConfigResourceWithRawResponse(self._client.agent_config)

    @cached_property
    def autoimprove_job(self) -> autoimprove_job.AsyncAutoimproveJobResourceWithRawResponse:
        from .resources.autoimprove_job import AsyncAutoimproveJobResourceWithRawResponse

        return AsyncAutoimproveJobResourceWithRawResponse(self._client.autoimprove_job)

    @cached_property
    def model_migration(self) -> model_migration.AsyncModelMigrationResourceWithRawResponse:
        from .resources.model_migration import AsyncModelMigrationResourceWithRawResponse

        return AsyncModelMigrationResourceWithRawResponse(self._client.model_migration)

    @cached_property
    def model_migration_replay_set(
        self,
    ) -> model_migration_replay_set.AsyncModelMigrationReplaySetResourceWithRawResponse:
        from .resources.model_migration_replay_set import AsyncModelMigrationReplaySetResourceWithRawResponse

        return AsyncModelMigrationReplaySetResourceWithRawResponse(self._client.model_migration_replay_set)

    @cached_property
    def customer_flow(self) -> customer_flow.AsyncCustomerFlowResourceWithRawResponse:
        from .resources.customer_flow import AsyncCustomerFlowResourceWithRawResponse

        return AsyncCustomerFlowResourceWithRawResponse(self._client.customer_flow)

    @cached_property
    def customer_flow_folder(self) -> customer_flow_folder.AsyncCustomerFlowFolderResourceWithRawResponse:
        from .resources.customer_flow_folder import AsyncCustomerFlowFolderResourceWithRawResponse

        return AsyncCustomerFlowFolderResourceWithRawResponse(self._client.customer_flow_folder)

    @cached_property
    def customer_flow_edge_case(self) -> customer_flow_edge_case.AsyncCustomerFlowEdgeCaseResourceWithRawResponse:
        from .resources.customer_flow_edge_case import AsyncCustomerFlowEdgeCaseResourceWithRawResponse

        return AsyncCustomerFlowEdgeCaseResourceWithRawResponse(self._client.customer_flow_edge_case)

    @cached_property
    def agent(self) -> agent.AsyncAgentResourceWithRawResponse:
        from .resources.agent import AsyncAgentResourceWithRawResponse

        return AsyncAgentResourceWithRawResponse(self._client.agent)

    @cached_property
    def agent_endpoint(self) -> agent_endpoint.AsyncAgentEndpointResourceWithRawResponse:
        from .resources.agent_endpoint import AsyncAgentEndpointResourceWithRawResponse

        return AsyncAgentEndpointResourceWithRawResponse(self._client.agent_endpoint)

    @cached_property
    def phone_number(self) -> phone_number.AsyncPhoneNumberResourceWithRawResponse:
        from .resources.phone_number import AsyncPhoneNumberResourceWithRawResponse

        return AsyncPhoneNumberResourceWithRawResponse(self._client.phone_number)

    @cached_property
    def phone_number_end_user(self) -> phone_number_end_user.AsyncPhoneNumberEndUserResourceWithRawResponse:
        from .resources.phone_number_end_user import AsyncPhoneNumberEndUserResourceWithRawResponse

        return AsyncPhoneNumberEndUserResourceWithRawResponse(self._client.phone_number_end_user)

    @cached_property
    def agent_prompt(self) -> agent_prompt.AsyncAgentPromptResourceWithRawResponse:
        from .resources.agent_prompt import AsyncAgentPromptResourceWithRawResponse

        return AsyncAgentPromptResourceWithRawResponse(self._client.agent_prompt)

    @cached_property
    def agent_device_tool_list(self) -> agent_device_tool_list.AsyncAgentDeviceToolListResourceWithRawResponse:
        from .resources.agent_device_tool_list import AsyncAgentDeviceToolListResourceWithRawResponse

        return AsyncAgentDeviceToolListResourceWithRawResponse(self._client.agent_device_tool_list)

    @cached_property
    def agent_timeline(self) -> agent_timeline.AsyncAgentTimelineResourceWithRawResponse:
        from .resources.agent_timeline import AsyncAgentTimelineResourceWithRawResponse

        return AsyncAgentTimelineResourceWithRawResponse(self._client.agent_timeline)

    @cached_property
    def agent_autoimprove_suite(self) -> agent_autoimprove_suite.AsyncAgentAutoimproveSuiteResourceWithRawResponse:
        from .resources.agent_autoimprove_suite import AsyncAgentAutoimproveSuiteResourceWithRawResponse

        return AsyncAgentAutoimproveSuiteResourceWithRawResponse(self._client.agent_autoimprove_suite)

    @cached_property
    def agent_version(self) -> agent_version.AsyncAgentVersionResourceWithRawResponse:
        from .resources.agent_version import AsyncAgentVersionResourceWithRawResponse

        return AsyncAgentVersionResourceWithRawResponse(self._client.agent_version)

    @cached_property
    def agent_draft(self) -> agent_draft.AsyncAgentDraftResourceWithRawResponse:
        from .resources.agent_draft import AsyncAgentDraftResourceWithRawResponse

        return AsyncAgentDraftResourceWithRawResponse(self._client.agent_draft)

    @cached_property
    def agent_conversation(self) -> agent_conversation.AsyncAgentConversationResourceWithRawResponse:
        from .resources.agent_conversation import AsyncAgentConversationResourceWithRawResponse

        return AsyncAgentConversationResourceWithRawResponse(self._client.agent_conversation)

    @cached_property
    def tool(self) -> tool.AsyncToolResourceWithRawResponse:
        from .resources.tool import AsyncToolResourceWithRawResponse

        return AsyncToolResourceWithRawResponse(self._client.tool)

    @cached_property
    def http_request_definition(self) -> http_request_definition.AsyncHTTPRequestDefinitionResourceWithRawResponse:
        from .resources.http_request_definition import AsyncHTTPRequestDefinitionResourceWithRawResponse

        return AsyncHTTPRequestDefinitionResourceWithRawResponse(self._client.http_request_definition)

    @cached_property
    def knowledge_base(self) -> knowledge_base.AsyncKnowledgeBaseResourceWithRawResponse:
        from .resources.knowledge_base import AsyncKnowledgeBaseResourceWithRawResponse

        return AsyncKnowledgeBaseResourceWithRawResponse(self._client.knowledge_base)

    @cached_property
    def calendar_connection(self) -> calendar_connection.AsyncCalendarConnectionResourceWithRawResponse:
        from .resources.calendar_connection import AsyncCalendarConnectionResourceWithRawResponse

        return AsyncCalendarConnectionResourceWithRawResponse(self._client.calendar_connection)

    @cached_property
    def mcp_server(self) -> mcp_server.AsyncMcpServerResourceWithRawResponse:
        from .resources.mcp_server import AsyncMcpServerResourceWithRawResponse

        return AsyncMcpServerResourceWithRawResponse(self._client.mcp_server)

    @cached_property
    def agent_connection(self) -> agent_connection.AsyncAgentConnectionResourceWithRawResponse:
        from .resources.agent_connection import AsyncAgentConnectionResourceWithRawResponse

        return AsyncAgentConnectionResourceWithRawResponse(self._client.agent_connection)

    @cached_property
    def webhook(self) -> webhook.AsyncWebhookResourceWithRawResponse:
        from .resources.webhook import AsyncWebhookResourceWithRawResponse

        return AsyncWebhookResourceWithRawResponse(self._client.webhook)

    @cached_property
    def benchmark(self) -> benchmark.AsyncBenchmarkResourceWithRawResponse:
        from .resources.benchmark import AsyncBenchmarkResourceWithRawResponse

        return AsyncBenchmarkResourceWithRawResponse(self._client.benchmark)

    @cached_property
    def config(self) -> config.AsyncConfigResourceWithRawResponse:
        from .resources.config import AsyncConfigResourceWithRawResponse

        return AsyncConfigResourceWithRawResponse(self._client.config)


class RoarkWithStreamedResponse:
    _client: Roark

    def __init__(self, client: Roark) -> None:
        self._client = client

    @cached_property
    def health(self) -> health.HealthResourceWithStreamingResponse:
        from .resources.health import HealthResourceWithStreamingResponse

        return HealthResourceWithStreamingResponse(self._client.health)

    @cached_property
    def me(self) -> me.MeResourceWithStreamingResponse:
        from .resources.me import MeResourceWithStreamingResponse

        return MeResourceWithStreamingResponse(self._client.me)

    @cached_property
    def project(self) -> project.ProjectResourceWithStreamingResponse:
        from .resources.project import ProjectResourceWithStreamingResponse

        return ProjectResourceWithStreamingResponse(self._client.project)

    @cached_property
    def usage(self) -> usage.UsageResourceWithStreamingResponse:
        from .resources.usage import UsageResourceWithStreamingResponse

        return UsageResourceWithStreamingResponse(self._client.usage)

    @cached_property
    def conversation(self) -> conversation.ConversationResourceWithStreamingResponse:
        from .resources.conversation import ConversationResourceWithStreamingResponse

        return ConversationResourceWithStreamingResponse(self._client.conversation)

    @cached_property
    def call(self) -> call.CallResourceWithStreamingResponse:
        from .resources.call import CallResourceWithStreamingResponse

        return CallResourceWithStreamingResponse(self._client.call)

    @cached_property
    def analytics(self) -> analytics.AnalyticsResourceWithStreamingResponse:
        from .resources.analytics import AnalyticsResourceWithStreamingResponse

        return AnalyticsResourceWithStreamingResponse(self._client.analytics)

    @cached_property
    def dashboard(self) -> dashboard.DashboardResourceWithStreamingResponse:
        from .resources.dashboard import DashboardResourceWithStreamingResponse

        return DashboardResourceWithStreamingResponse(self._client.dashboard)

    @cached_property
    def live_report(self) -> live_report.LiveReportResourceWithStreamingResponse:
        from .resources.live_report import LiveReportResourceWithStreamingResponse

        return LiveReportResourceWithStreamingResponse(self._client.live_report)

    @cached_property
    def metric(self) -> metric.MetricResourceWithStreamingResponse:
        from .resources.metric import MetricResourceWithStreamingResponse

        return MetricResourceWithStreamingResponse(self._client.metric)

    @cached_property
    def metric_policy(self) -> metric_policy.MetricPolicyResourceWithStreamingResponse:
        from .resources.metric_policy import MetricPolicyResourceWithStreamingResponse

        return MetricPolicyResourceWithStreamingResponse(self._client.metric_policy)

    @cached_property
    def voice_compliance(self) -> voice_compliance.VoiceComplianceResourceWithStreamingResponse:
        from .resources.voice_compliance import VoiceComplianceResourceWithStreamingResponse

        return VoiceComplianceResourceWithStreamingResponse(self._client.voice_compliance)

    @cached_property
    def metric_collection_job(self) -> metric_collection_job.MetricCollectionJobResourceWithStreamingResponse:
        from .resources.metric_collection_job import MetricCollectionJobResourceWithStreamingResponse

        return MetricCollectionJobResourceWithStreamingResponse(self._client.metric_collection_job)

    @cached_property
    def metric_variant(self) -> metric_variant.MetricVariantResourceWithStreamingResponse:
        from .resources.metric_variant import MetricVariantResourceWithStreamingResponse

        return MetricVariantResourceWithStreamingResponse(self._client.metric_variant)

    @cached_property
    def simulation(self) -> simulation.SimulationResourceWithStreamingResponse:
        from .resources.simulation import SimulationResourceWithStreamingResponse

        return SimulationResourceWithStreamingResponse(self._client.simulation)

    @cached_property
    def simulation_job(self) -> simulation_job.SimulationJobResourceWithStreamingResponse:
        from .resources.simulation_job import SimulationJobResourceWithStreamingResponse

        return SimulationJobResourceWithStreamingResponse(self._client.simulation_job)

    @cached_property
    def simulation_job_tool_mock(self) -> simulation_job_tool_mock.SimulationJobToolMockResourceWithStreamingResponse:
        from .resources.simulation_job_tool_mock import SimulationJobToolMockResourceWithStreamingResponse

        return SimulationJobToolMockResourceWithStreamingResponse(self._client.simulation_job_tool_mock)

    @cached_property
    def simulation_audio_clip(self) -> simulation_audio_clip.SimulationAudioClipResourceWithStreamingResponse:
        from .resources.simulation_audio_clip import SimulationAudioClipResourceWithStreamingResponse

        return SimulationAudioClipResourceWithStreamingResponse(self._client.simulation_audio_clip)

    @cached_property
    def simulation_phone_number(self) -> simulation_phone_number.SimulationPhoneNumberResourceWithStreamingResponse:
        from .resources.simulation_phone_number import SimulationPhoneNumberResourceWithStreamingResponse

        return SimulationPhoneNumberResourceWithStreamingResponse(self._client.simulation_phone_number)

    @cached_property
    def simulation_tool_fixture(self) -> simulation_tool_fixture.SimulationToolFixtureResourceWithStreamingResponse:
        from .resources.simulation_tool_fixture import SimulationToolFixtureResourceWithStreamingResponse

        return SimulationToolFixtureResourceWithStreamingResponse(self._client.simulation_tool_fixture)

    @cached_property
    def simulation_group(self) -> simulation_group.SimulationGroupResourceWithStreamingResponse:
        from .resources.simulation_group import SimulationGroupResourceWithStreamingResponse

        return SimulationGroupResourceWithStreamingResponse(self._client.simulation_group)

    @cached_property
    def simulation_run_group(self) -> simulation_run_group.SimulationRunGroupResourceWithStreamingResponse:
        from .resources.simulation_run_group import SimulationRunGroupResourceWithStreamingResponse

        return SimulationRunGroupResourceWithStreamingResponse(self._client.simulation_run_group)

    @cached_property
    def simulation_run_plan(self) -> simulation_run_plan.SimulationRunPlanResourceWithStreamingResponse:
        from .resources.simulation_run_plan import SimulationRunPlanResourceWithStreamingResponse

        return SimulationRunPlanResourceWithStreamingResponse(self._client.simulation_run_plan)

    @cached_property
    def simulation_run_plan_job(self) -> simulation_run_plan_job.SimulationRunPlanJobResourceWithStreamingResponse:
        from .resources.simulation_run_plan_job import SimulationRunPlanJobResourceWithStreamingResponse

        return SimulationRunPlanJobResourceWithStreamingResponse(self._client.simulation_run_plan_job)

    @cached_property
    def simulation_auto_optimization(
        self,
    ) -> simulation_auto_optimization.SimulationAutoOptimizationResourceWithStreamingResponse:
        from .resources.simulation_auto_optimization import SimulationAutoOptimizationResourceWithStreamingResponse

        return SimulationAutoOptimizationResourceWithStreamingResponse(self._client.simulation_auto_optimization)

    @cached_property
    def simulation_persona(self) -> simulation_persona.SimulationPersonaResourceWithStreamingResponse:
        from .resources.simulation_persona import SimulationPersonaResourceWithStreamingResponse

        return SimulationPersonaResourceWithStreamingResponse(self._client.simulation_persona)

    @cached_property
    def customer(self) -> customer.CustomerResourceWithStreamingResponse:
        from .resources.customer import CustomerResourceWithStreamingResponse

        return CustomerResourceWithStreamingResponse(self._client.customer)

    @cached_property
    def simulation_environment(self) -> simulation_environment.SimulationEnvironmentResourceWithStreamingResponse:
        from .resources.simulation_environment import SimulationEnvironmentResourceWithStreamingResponse

        return SimulationEnvironmentResourceWithStreamingResponse(self._client.simulation_environment)

    @cached_property
    def simulation_template(self) -> simulation_template.SimulationTemplateResourceWithStreamingResponse:
        from .resources.simulation_template import SimulationTemplateResourceWithStreamingResponse

        return SimulationTemplateResourceWithStreamingResponse(self._client.simulation_template)

    @cached_property
    def agent_config(self) -> agent_config.AgentConfigResourceWithStreamingResponse:
        from .resources.agent_config import AgentConfigResourceWithStreamingResponse

        return AgentConfigResourceWithStreamingResponse(self._client.agent_config)

    @cached_property
    def autoimprove_job(self) -> autoimprove_job.AutoimproveJobResourceWithStreamingResponse:
        from .resources.autoimprove_job import AutoimproveJobResourceWithStreamingResponse

        return AutoimproveJobResourceWithStreamingResponse(self._client.autoimprove_job)

    @cached_property
    def model_migration(self) -> model_migration.ModelMigrationResourceWithStreamingResponse:
        from .resources.model_migration import ModelMigrationResourceWithStreamingResponse

        return ModelMigrationResourceWithStreamingResponse(self._client.model_migration)

    @cached_property
    def model_migration_replay_set(
        self,
    ) -> model_migration_replay_set.ModelMigrationReplaySetResourceWithStreamingResponse:
        from .resources.model_migration_replay_set import ModelMigrationReplaySetResourceWithStreamingResponse

        return ModelMigrationReplaySetResourceWithStreamingResponse(self._client.model_migration_replay_set)

    @cached_property
    def customer_flow(self) -> customer_flow.CustomerFlowResourceWithStreamingResponse:
        from .resources.customer_flow import CustomerFlowResourceWithStreamingResponse

        return CustomerFlowResourceWithStreamingResponse(self._client.customer_flow)

    @cached_property
    def customer_flow_folder(self) -> customer_flow_folder.CustomerFlowFolderResourceWithStreamingResponse:
        from .resources.customer_flow_folder import CustomerFlowFolderResourceWithStreamingResponse

        return CustomerFlowFolderResourceWithStreamingResponse(self._client.customer_flow_folder)

    @cached_property
    def customer_flow_edge_case(self) -> customer_flow_edge_case.CustomerFlowEdgeCaseResourceWithStreamingResponse:
        from .resources.customer_flow_edge_case import CustomerFlowEdgeCaseResourceWithStreamingResponse

        return CustomerFlowEdgeCaseResourceWithStreamingResponse(self._client.customer_flow_edge_case)

    @cached_property
    def agent(self) -> agent.AgentResourceWithStreamingResponse:
        from .resources.agent import AgentResourceWithStreamingResponse

        return AgentResourceWithStreamingResponse(self._client.agent)

    @cached_property
    def agent_endpoint(self) -> agent_endpoint.AgentEndpointResourceWithStreamingResponse:
        from .resources.agent_endpoint import AgentEndpointResourceWithStreamingResponse

        return AgentEndpointResourceWithStreamingResponse(self._client.agent_endpoint)

    @cached_property
    def phone_number(self) -> phone_number.PhoneNumberResourceWithStreamingResponse:
        from .resources.phone_number import PhoneNumberResourceWithStreamingResponse

        return PhoneNumberResourceWithStreamingResponse(self._client.phone_number)

    @cached_property
    def phone_number_end_user(self) -> phone_number_end_user.PhoneNumberEndUserResourceWithStreamingResponse:
        from .resources.phone_number_end_user import PhoneNumberEndUserResourceWithStreamingResponse

        return PhoneNumberEndUserResourceWithStreamingResponse(self._client.phone_number_end_user)

    @cached_property
    def agent_prompt(self) -> agent_prompt.AgentPromptResourceWithStreamingResponse:
        from .resources.agent_prompt import AgentPromptResourceWithStreamingResponse

        return AgentPromptResourceWithStreamingResponse(self._client.agent_prompt)

    @cached_property
    def agent_device_tool_list(self) -> agent_device_tool_list.AgentDeviceToolListResourceWithStreamingResponse:
        from .resources.agent_device_tool_list import AgentDeviceToolListResourceWithStreamingResponse

        return AgentDeviceToolListResourceWithStreamingResponse(self._client.agent_device_tool_list)

    @cached_property
    def agent_timeline(self) -> agent_timeline.AgentTimelineResourceWithStreamingResponse:
        from .resources.agent_timeline import AgentTimelineResourceWithStreamingResponse

        return AgentTimelineResourceWithStreamingResponse(self._client.agent_timeline)

    @cached_property
    def agent_autoimprove_suite(self) -> agent_autoimprove_suite.AgentAutoimproveSuiteResourceWithStreamingResponse:
        from .resources.agent_autoimprove_suite import AgentAutoimproveSuiteResourceWithStreamingResponse

        return AgentAutoimproveSuiteResourceWithStreamingResponse(self._client.agent_autoimprove_suite)

    @cached_property
    def agent_version(self) -> agent_version.AgentVersionResourceWithStreamingResponse:
        from .resources.agent_version import AgentVersionResourceWithStreamingResponse

        return AgentVersionResourceWithStreamingResponse(self._client.agent_version)

    @cached_property
    def agent_draft(self) -> agent_draft.AgentDraftResourceWithStreamingResponse:
        from .resources.agent_draft import AgentDraftResourceWithStreamingResponse

        return AgentDraftResourceWithStreamingResponse(self._client.agent_draft)

    @cached_property
    def agent_conversation(self) -> agent_conversation.AgentConversationResourceWithStreamingResponse:
        from .resources.agent_conversation import AgentConversationResourceWithStreamingResponse

        return AgentConversationResourceWithStreamingResponse(self._client.agent_conversation)

    @cached_property
    def tool(self) -> tool.ToolResourceWithStreamingResponse:
        from .resources.tool import ToolResourceWithStreamingResponse

        return ToolResourceWithStreamingResponse(self._client.tool)

    @cached_property
    def http_request_definition(self) -> http_request_definition.HTTPRequestDefinitionResourceWithStreamingResponse:
        from .resources.http_request_definition import HTTPRequestDefinitionResourceWithStreamingResponse

        return HTTPRequestDefinitionResourceWithStreamingResponse(self._client.http_request_definition)

    @cached_property
    def knowledge_base(self) -> knowledge_base.KnowledgeBaseResourceWithStreamingResponse:
        from .resources.knowledge_base import KnowledgeBaseResourceWithStreamingResponse

        return KnowledgeBaseResourceWithStreamingResponse(self._client.knowledge_base)

    @cached_property
    def calendar_connection(self) -> calendar_connection.CalendarConnectionResourceWithStreamingResponse:
        from .resources.calendar_connection import CalendarConnectionResourceWithStreamingResponse

        return CalendarConnectionResourceWithStreamingResponse(self._client.calendar_connection)

    @cached_property
    def mcp_server(self) -> mcp_server.McpServerResourceWithStreamingResponse:
        from .resources.mcp_server import McpServerResourceWithStreamingResponse

        return McpServerResourceWithStreamingResponse(self._client.mcp_server)

    @cached_property
    def agent_connection(self) -> agent_connection.AgentConnectionResourceWithStreamingResponse:
        from .resources.agent_connection import AgentConnectionResourceWithStreamingResponse

        return AgentConnectionResourceWithStreamingResponse(self._client.agent_connection)

    @cached_property
    def webhook(self) -> webhook.WebhookResourceWithStreamingResponse:
        from .resources.webhook import WebhookResourceWithStreamingResponse

        return WebhookResourceWithStreamingResponse(self._client.webhook)

    @cached_property
    def benchmark(self) -> benchmark.BenchmarkResourceWithStreamingResponse:
        from .resources.benchmark import BenchmarkResourceWithStreamingResponse

        return BenchmarkResourceWithStreamingResponse(self._client.benchmark)

    @cached_property
    def config(self) -> config.ConfigResourceWithStreamingResponse:
        from .resources.config import ConfigResourceWithStreamingResponse

        return ConfigResourceWithStreamingResponse(self._client.config)


class AsyncRoarkWithStreamedResponse:
    _client: AsyncRoark

    def __init__(self, client: AsyncRoark) -> None:
        self._client = client

    @cached_property
    def health(self) -> health.AsyncHealthResourceWithStreamingResponse:
        from .resources.health import AsyncHealthResourceWithStreamingResponse

        return AsyncHealthResourceWithStreamingResponse(self._client.health)

    @cached_property
    def me(self) -> me.AsyncMeResourceWithStreamingResponse:
        from .resources.me import AsyncMeResourceWithStreamingResponse

        return AsyncMeResourceWithStreamingResponse(self._client.me)

    @cached_property
    def project(self) -> project.AsyncProjectResourceWithStreamingResponse:
        from .resources.project import AsyncProjectResourceWithStreamingResponse

        return AsyncProjectResourceWithStreamingResponse(self._client.project)

    @cached_property
    def usage(self) -> usage.AsyncUsageResourceWithStreamingResponse:
        from .resources.usage import AsyncUsageResourceWithStreamingResponse

        return AsyncUsageResourceWithStreamingResponse(self._client.usage)

    @cached_property
    def conversation(self) -> conversation.AsyncConversationResourceWithStreamingResponse:
        from .resources.conversation import AsyncConversationResourceWithStreamingResponse

        return AsyncConversationResourceWithStreamingResponse(self._client.conversation)

    @cached_property
    def call(self) -> call.AsyncCallResourceWithStreamingResponse:
        from .resources.call import AsyncCallResourceWithStreamingResponse

        return AsyncCallResourceWithStreamingResponse(self._client.call)

    @cached_property
    def analytics(self) -> analytics.AsyncAnalyticsResourceWithStreamingResponse:
        from .resources.analytics import AsyncAnalyticsResourceWithStreamingResponse

        return AsyncAnalyticsResourceWithStreamingResponse(self._client.analytics)

    @cached_property
    def dashboard(self) -> dashboard.AsyncDashboardResourceWithStreamingResponse:
        from .resources.dashboard import AsyncDashboardResourceWithStreamingResponse

        return AsyncDashboardResourceWithStreamingResponse(self._client.dashboard)

    @cached_property
    def live_report(self) -> live_report.AsyncLiveReportResourceWithStreamingResponse:
        from .resources.live_report import AsyncLiveReportResourceWithStreamingResponse

        return AsyncLiveReportResourceWithStreamingResponse(self._client.live_report)

    @cached_property
    def metric(self) -> metric.AsyncMetricResourceWithStreamingResponse:
        from .resources.metric import AsyncMetricResourceWithStreamingResponse

        return AsyncMetricResourceWithStreamingResponse(self._client.metric)

    @cached_property
    def metric_policy(self) -> metric_policy.AsyncMetricPolicyResourceWithStreamingResponse:
        from .resources.metric_policy import AsyncMetricPolicyResourceWithStreamingResponse

        return AsyncMetricPolicyResourceWithStreamingResponse(self._client.metric_policy)

    @cached_property
    def voice_compliance(self) -> voice_compliance.AsyncVoiceComplianceResourceWithStreamingResponse:
        from .resources.voice_compliance import AsyncVoiceComplianceResourceWithStreamingResponse

        return AsyncVoiceComplianceResourceWithStreamingResponse(self._client.voice_compliance)

    @cached_property
    def metric_collection_job(self) -> metric_collection_job.AsyncMetricCollectionJobResourceWithStreamingResponse:
        from .resources.metric_collection_job import AsyncMetricCollectionJobResourceWithStreamingResponse

        return AsyncMetricCollectionJobResourceWithStreamingResponse(self._client.metric_collection_job)

    @cached_property
    def metric_variant(self) -> metric_variant.AsyncMetricVariantResourceWithStreamingResponse:
        from .resources.metric_variant import AsyncMetricVariantResourceWithStreamingResponse

        return AsyncMetricVariantResourceWithStreamingResponse(self._client.metric_variant)

    @cached_property
    def simulation(self) -> simulation.AsyncSimulationResourceWithStreamingResponse:
        from .resources.simulation import AsyncSimulationResourceWithStreamingResponse

        return AsyncSimulationResourceWithStreamingResponse(self._client.simulation)

    @cached_property
    def simulation_job(self) -> simulation_job.AsyncSimulationJobResourceWithStreamingResponse:
        from .resources.simulation_job import AsyncSimulationJobResourceWithStreamingResponse

        return AsyncSimulationJobResourceWithStreamingResponse(self._client.simulation_job)

    @cached_property
    def simulation_job_tool_mock(
        self,
    ) -> simulation_job_tool_mock.AsyncSimulationJobToolMockResourceWithStreamingResponse:
        from .resources.simulation_job_tool_mock import AsyncSimulationJobToolMockResourceWithStreamingResponse

        return AsyncSimulationJobToolMockResourceWithStreamingResponse(self._client.simulation_job_tool_mock)

    @cached_property
    def simulation_audio_clip(self) -> simulation_audio_clip.AsyncSimulationAudioClipResourceWithStreamingResponse:
        from .resources.simulation_audio_clip import AsyncSimulationAudioClipResourceWithStreamingResponse

        return AsyncSimulationAudioClipResourceWithStreamingResponse(self._client.simulation_audio_clip)

    @cached_property
    def simulation_phone_number(
        self,
    ) -> simulation_phone_number.AsyncSimulationPhoneNumberResourceWithStreamingResponse:
        from .resources.simulation_phone_number import AsyncSimulationPhoneNumberResourceWithStreamingResponse

        return AsyncSimulationPhoneNumberResourceWithStreamingResponse(self._client.simulation_phone_number)

    @cached_property
    def simulation_tool_fixture(
        self,
    ) -> simulation_tool_fixture.AsyncSimulationToolFixtureResourceWithStreamingResponse:
        from .resources.simulation_tool_fixture import AsyncSimulationToolFixtureResourceWithStreamingResponse

        return AsyncSimulationToolFixtureResourceWithStreamingResponse(self._client.simulation_tool_fixture)

    @cached_property
    def simulation_group(self) -> simulation_group.AsyncSimulationGroupResourceWithStreamingResponse:
        from .resources.simulation_group import AsyncSimulationGroupResourceWithStreamingResponse

        return AsyncSimulationGroupResourceWithStreamingResponse(self._client.simulation_group)

    @cached_property
    def simulation_run_group(self) -> simulation_run_group.AsyncSimulationRunGroupResourceWithStreamingResponse:
        from .resources.simulation_run_group import AsyncSimulationRunGroupResourceWithStreamingResponse

        return AsyncSimulationRunGroupResourceWithStreamingResponse(self._client.simulation_run_group)

    @cached_property
    def simulation_run_plan(self) -> simulation_run_plan.AsyncSimulationRunPlanResourceWithStreamingResponse:
        from .resources.simulation_run_plan import AsyncSimulationRunPlanResourceWithStreamingResponse

        return AsyncSimulationRunPlanResourceWithStreamingResponse(self._client.simulation_run_plan)

    @cached_property
    def simulation_run_plan_job(self) -> simulation_run_plan_job.AsyncSimulationRunPlanJobResourceWithStreamingResponse:
        from .resources.simulation_run_plan_job import AsyncSimulationRunPlanJobResourceWithStreamingResponse

        return AsyncSimulationRunPlanJobResourceWithStreamingResponse(self._client.simulation_run_plan_job)

    @cached_property
    def simulation_auto_optimization(
        self,
    ) -> simulation_auto_optimization.AsyncSimulationAutoOptimizationResourceWithStreamingResponse:
        from .resources.simulation_auto_optimization import AsyncSimulationAutoOptimizationResourceWithStreamingResponse

        return AsyncSimulationAutoOptimizationResourceWithStreamingResponse(self._client.simulation_auto_optimization)

    @cached_property
    def simulation_persona(self) -> simulation_persona.AsyncSimulationPersonaResourceWithStreamingResponse:
        from .resources.simulation_persona import AsyncSimulationPersonaResourceWithStreamingResponse

        return AsyncSimulationPersonaResourceWithStreamingResponse(self._client.simulation_persona)

    @cached_property
    def customer(self) -> customer.AsyncCustomerResourceWithStreamingResponse:
        from .resources.customer import AsyncCustomerResourceWithStreamingResponse

        return AsyncCustomerResourceWithStreamingResponse(self._client.customer)

    @cached_property
    def simulation_environment(self) -> simulation_environment.AsyncSimulationEnvironmentResourceWithStreamingResponse:
        from .resources.simulation_environment import AsyncSimulationEnvironmentResourceWithStreamingResponse

        return AsyncSimulationEnvironmentResourceWithStreamingResponse(self._client.simulation_environment)

    @cached_property
    def simulation_template(self) -> simulation_template.AsyncSimulationTemplateResourceWithStreamingResponse:
        from .resources.simulation_template import AsyncSimulationTemplateResourceWithStreamingResponse

        return AsyncSimulationTemplateResourceWithStreamingResponse(self._client.simulation_template)

    @cached_property
    def agent_config(self) -> agent_config.AsyncAgentConfigResourceWithStreamingResponse:
        from .resources.agent_config import AsyncAgentConfigResourceWithStreamingResponse

        return AsyncAgentConfigResourceWithStreamingResponse(self._client.agent_config)

    @cached_property
    def autoimprove_job(self) -> autoimprove_job.AsyncAutoimproveJobResourceWithStreamingResponse:
        from .resources.autoimprove_job import AsyncAutoimproveJobResourceWithStreamingResponse

        return AsyncAutoimproveJobResourceWithStreamingResponse(self._client.autoimprove_job)

    @cached_property
    def model_migration(self) -> model_migration.AsyncModelMigrationResourceWithStreamingResponse:
        from .resources.model_migration import AsyncModelMigrationResourceWithStreamingResponse

        return AsyncModelMigrationResourceWithStreamingResponse(self._client.model_migration)

    @cached_property
    def model_migration_replay_set(
        self,
    ) -> model_migration_replay_set.AsyncModelMigrationReplaySetResourceWithStreamingResponse:
        from .resources.model_migration_replay_set import AsyncModelMigrationReplaySetResourceWithStreamingResponse

        return AsyncModelMigrationReplaySetResourceWithStreamingResponse(self._client.model_migration_replay_set)

    @cached_property
    def customer_flow(self) -> customer_flow.AsyncCustomerFlowResourceWithStreamingResponse:
        from .resources.customer_flow import AsyncCustomerFlowResourceWithStreamingResponse

        return AsyncCustomerFlowResourceWithStreamingResponse(self._client.customer_flow)

    @cached_property
    def customer_flow_folder(self) -> customer_flow_folder.AsyncCustomerFlowFolderResourceWithStreamingResponse:
        from .resources.customer_flow_folder import AsyncCustomerFlowFolderResourceWithStreamingResponse

        return AsyncCustomerFlowFolderResourceWithStreamingResponse(self._client.customer_flow_folder)

    @cached_property
    def customer_flow_edge_case(self) -> customer_flow_edge_case.AsyncCustomerFlowEdgeCaseResourceWithStreamingResponse:
        from .resources.customer_flow_edge_case import AsyncCustomerFlowEdgeCaseResourceWithStreamingResponse

        return AsyncCustomerFlowEdgeCaseResourceWithStreamingResponse(self._client.customer_flow_edge_case)

    @cached_property
    def agent(self) -> agent.AsyncAgentResourceWithStreamingResponse:
        from .resources.agent import AsyncAgentResourceWithStreamingResponse

        return AsyncAgentResourceWithStreamingResponse(self._client.agent)

    @cached_property
    def agent_endpoint(self) -> agent_endpoint.AsyncAgentEndpointResourceWithStreamingResponse:
        from .resources.agent_endpoint import AsyncAgentEndpointResourceWithStreamingResponse

        return AsyncAgentEndpointResourceWithStreamingResponse(self._client.agent_endpoint)

    @cached_property
    def phone_number(self) -> phone_number.AsyncPhoneNumberResourceWithStreamingResponse:
        from .resources.phone_number import AsyncPhoneNumberResourceWithStreamingResponse

        return AsyncPhoneNumberResourceWithStreamingResponse(self._client.phone_number)

    @cached_property
    def phone_number_end_user(self) -> phone_number_end_user.AsyncPhoneNumberEndUserResourceWithStreamingResponse:
        from .resources.phone_number_end_user import AsyncPhoneNumberEndUserResourceWithStreamingResponse

        return AsyncPhoneNumberEndUserResourceWithStreamingResponse(self._client.phone_number_end_user)

    @cached_property
    def agent_prompt(self) -> agent_prompt.AsyncAgentPromptResourceWithStreamingResponse:
        from .resources.agent_prompt import AsyncAgentPromptResourceWithStreamingResponse

        return AsyncAgentPromptResourceWithStreamingResponse(self._client.agent_prompt)

    @cached_property
    def agent_device_tool_list(self) -> agent_device_tool_list.AsyncAgentDeviceToolListResourceWithStreamingResponse:
        from .resources.agent_device_tool_list import AsyncAgentDeviceToolListResourceWithStreamingResponse

        return AsyncAgentDeviceToolListResourceWithStreamingResponse(self._client.agent_device_tool_list)

    @cached_property
    def agent_timeline(self) -> agent_timeline.AsyncAgentTimelineResourceWithStreamingResponse:
        from .resources.agent_timeline import AsyncAgentTimelineResourceWithStreamingResponse

        return AsyncAgentTimelineResourceWithStreamingResponse(self._client.agent_timeline)

    @cached_property
    def agent_autoimprove_suite(
        self,
    ) -> agent_autoimprove_suite.AsyncAgentAutoimproveSuiteResourceWithStreamingResponse:
        from .resources.agent_autoimprove_suite import AsyncAgentAutoimproveSuiteResourceWithStreamingResponse

        return AsyncAgentAutoimproveSuiteResourceWithStreamingResponse(self._client.agent_autoimprove_suite)

    @cached_property
    def agent_version(self) -> agent_version.AsyncAgentVersionResourceWithStreamingResponse:
        from .resources.agent_version import AsyncAgentVersionResourceWithStreamingResponse

        return AsyncAgentVersionResourceWithStreamingResponse(self._client.agent_version)

    @cached_property
    def agent_draft(self) -> agent_draft.AsyncAgentDraftResourceWithStreamingResponse:
        from .resources.agent_draft import AsyncAgentDraftResourceWithStreamingResponse

        return AsyncAgentDraftResourceWithStreamingResponse(self._client.agent_draft)

    @cached_property
    def agent_conversation(self) -> agent_conversation.AsyncAgentConversationResourceWithStreamingResponse:
        from .resources.agent_conversation import AsyncAgentConversationResourceWithStreamingResponse

        return AsyncAgentConversationResourceWithStreamingResponse(self._client.agent_conversation)

    @cached_property
    def tool(self) -> tool.AsyncToolResourceWithStreamingResponse:
        from .resources.tool import AsyncToolResourceWithStreamingResponse

        return AsyncToolResourceWithStreamingResponse(self._client.tool)

    @cached_property
    def http_request_definition(
        self,
    ) -> http_request_definition.AsyncHTTPRequestDefinitionResourceWithStreamingResponse:
        from .resources.http_request_definition import AsyncHTTPRequestDefinitionResourceWithStreamingResponse

        return AsyncHTTPRequestDefinitionResourceWithStreamingResponse(self._client.http_request_definition)

    @cached_property
    def knowledge_base(self) -> knowledge_base.AsyncKnowledgeBaseResourceWithStreamingResponse:
        from .resources.knowledge_base import AsyncKnowledgeBaseResourceWithStreamingResponse

        return AsyncKnowledgeBaseResourceWithStreamingResponse(self._client.knowledge_base)

    @cached_property
    def calendar_connection(self) -> calendar_connection.AsyncCalendarConnectionResourceWithStreamingResponse:
        from .resources.calendar_connection import AsyncCalendarConnectionResourceWithStreamingResponse

        return AsyncCalendarConnectionResourceWithStreamingResponse(self._client.calendar_connection)

    @cached_property
    def mcp_server(self) -> mcp_server.AsyncMcpServerResourceWithStreamingResponse:
        from .resources.mcp_server import AsyncMcpServerResourceWithStreamingResponse

        return AsyncMcpServerResourceWithStreamingResponse(self._client.mcp_server)

    @cached_property
    def agent_connection(self) -> agent_connection.AsyncAgentConnectionResourceWithStreamingResponse:
        from .resources.agent_connection import AsyncAgentConnectionResourceWithStreamingResponse

        return AsyncAgentConnectionResourceWithStreamingResponse(self._client.agent_connection)

    @cached_property
    def webhook(self) -> webhook.AsyncWebhookResourceWithStreamingResponse:
        from .resources.webhook import AsyncWebhookResourceWithStreamingResponse

        return AsyncWebhookResourceWithStreamingResponse(self._client.webhook)

    @cached_property
    def benchmark(self) -> benchmark.AsyncBenchmarkResourceWithStreamingResponse:
        from .resources.benchmark import AsyncBenchmarkResourceWithStreamingResponse

        return AsyncBenchmarkResourceWithStreamingResponse(self._client.benchmark)

    @cached_property
    def config(self) -> config.AsyncConfigResourceWithStreamingResponse:
        from .resources.config import AsyncConfigResourceWithStreamingResponse

        return AsyncConfigResourceWithStreamingResponse(self._client.config)


Client = Roark

AsyncClient = AsyncRoark
