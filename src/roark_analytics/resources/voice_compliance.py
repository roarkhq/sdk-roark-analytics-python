# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import voice_compliance_update_params
from .._types import Body, Query, Headers, NotGiven, SequenceNotStr, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.voice_compliance_get_response import VoiceComplianceGetResponse
from ..types.voice_compliance_update_response import VoiceComplianceUpdateResponse

__all__ = ["VoiceComplianceResource", "AsyncVoiceComplianceResource"]


class VoiceComplianceResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> VoiceComplianceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return VoiceComplianceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VoiceComplianceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return VoiceComplianceResourceWithStreamingResponse(self)

    def update(
        self,
        *,
        jurisdictions: Optional[SequenceNotStr[str]],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceComplianceUpdateResponse:
        """Sets the jurisdictions the Voice AI Compliance checks apply on this project.

        A
        state brings in its country. Send null to go back to the default selection.

        Args:
          jurisdictions: Jurisdiction codes, such as US, US-CA, CA, EU, GB or AU. A state brings in its
              country. Null goes back to the default selection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/v1/voice-compliance",
            body=maybe_transform(
                {"jurisdictions": jurisdictions}, voice_compliance_update_params.VoiceComplianceUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceComplianceUpdateResponse,
        )

    def get(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceComplianceGetResponse:
        """
        Returns the jurisdictions the Voice AI Compliance checks apply on this project,
        and every jurisdiction that can be selected with the rules it adds.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/voice-compliance",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceComplianceGetResponse,
        )


class AsyncVoiceComplianceResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncVoiceComplianceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVoiceComplianceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVoiceComplianceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncVoiceComplianceResourceWithStreamingResponse(self)

    async def update(
        self,
        *,
        jurisdictions: Optional[SequenceNotStr[str]],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceComplianceUpdateResponse:
        """Sets the jurisdictions the Voice AI Compliance checks apply on this project.

        A
        state brings in its country. Send null to go back to the default selection.

        Args:
          jurisdictions: Jurisdiction codes, such as US, US-CA, CA, EU, GB or AU. A state brings in its
              country. Null goes back to the default selection.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/v1/voice-compliance",
            body=await async_maybe_transform(
                {"jurisdictions": jurisdictions}, voice_compliance_update_params.VoiceComplianceUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceComplianceUpdateResponse,
        )

    async def get(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceComplianceGetResponse:
        """
        Returns the jurisdictions the Voice AI Compliance checks apply on this project,
        and every jurisdiction that can be selected with the rules it adds.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/voice-compliance",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceComplianceGetResponse,
        )


class VoiceComplianceResourceWithRawResponse:
    def __init__(self, voice_compliance: VoiceComplianceResource) -> None:
        self._voice_compliance = voice_compliance

        self.update = to_raw_response_wrapper(
            voice_compliance.update,
        )
        self.get = to_raw_response_wrapper(
            voice_compliance.get,
        )


class AsyncVoiceComplianceResourceWithRawResponse:
    def __init__(self, voice_compliance: AsyncVoiceComplianceResource) -> None:
        self._voice_compliance = voice_compliance

        self.update = async_to_raw_response_wrapper(
            voice_compliance.update,
        )
        self.get = async_to_raw_response_wrapper(
            voice_compliance.get,
        )


class VoiceComplianceResourceWithStreamingResponse:
    def __init__(self, voice_compliance: VoiceComplianceResource) -> None:
        self._voice_compliance = voice_compliance

        self.update = to_streamed_response_wrapper(
            voice_compliance.update,
        )
        self.get = to_streamed_response_wrapper(
            voice_compliance.get,
        )


class AsyncVoiceComplianceResourceWithStreamingResponse:
    def __init__(self, voice_compliance: AsyncVoiceComplianceResource) -> None:
        self._voice_compliance = voice_compliance

        self.update = async_to_streamed_response_wrapper(
            voice_compliance.update,
        )
        self.get = async_to_streamed_response_wrapper(
            voice_compliance.get,
        )
