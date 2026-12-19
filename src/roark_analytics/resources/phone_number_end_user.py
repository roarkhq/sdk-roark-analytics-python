# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ..types import (
    phone_number_end_user_get_params,
    phone_number_end_user_create_params,
    phone_number_end_user_create_document_upload_params,
)
from .._types import Body, Query, Headers, NotGiven, not_given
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
from ..types.phone_number_end_user_get_response import PhoneNumberEndUserGetResponse
from ..types.phone_number_end_user_create_response import PhoneNumberEndUserCreateResponse
from ..types.phone_number_end_user_create_document_upload_response import PhoneNumberEndUserCreateDocumentUploadResponse

__all__ = ["PhoneNumberEndUserResource", "AsyncPhoneNumberEndUserResource"]


class PhoneNumberEndUserResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PhoneNumberEndUserResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return PhoneNumberEndUserResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PhoneNumberEndUserResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return PhoneNumberEndUserResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        address: phone_number_end_user_create_params.Address,
        country: Literal["MT"],
        documents: Iterable[phone_number_end_user_create_params.Document],
        identity: phone_number_end_user_create_params.Identity,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserCreateResponse:
        """
        Puts the end user on file for a country whose numbers must be registered to one
        (Malta) and hands it to the carrier. Upload each document first. Once the
        response says ready, Maltese numbers can be bought, and each goes through a
        short carrier verification before it takes calls. A record whose hand-off failed
        can be submitted again; one that is ready cannot be replaced here (409).

        Args:
          country: ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only.

          documents: A PASSPORT or ID_CARD for a person, or an INCORPORATION_CERT for a business, and
              one UTILITY_BILL for the address

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/phone-number/end-user",
            body=maybe_transform(
                {
                    "address": address,
                    "country": country,
                    "documents": documents,
                    "identity": identity,
                },
                phone_number_end_user_create_params.PhoneNumberEndUserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberEndUserCreateResponse,
        )

    def create_document_upload(
        self,
        *,
        byte_size: int,
        content_type: Literal["application/pdf", "image/jpeg", "image/png"],
        filename: str,
        kind: Literal["PASSPORT", "ID_CARD", "INCORPORATION_CERT", "UTILITY_BILL"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserCreateDocumentUploadResponse:
        """
        Returns a short-lived URL to PUT one proof document to (PDF, JPEG or PNG, at
        most 4 MB), and the key that names it in POST /v1/phone-number/end-user.
        Documents are stored privately.

        Args:
          byte_size: The file size in bytes, at most 4 MB

          content_type: application/pdf, image/jpeg or image/png

          kind: PASSPORT or ID_CARD proves a person, INCORPORATION_CERT a business, and
              UTILITY_BILL (dated within the last six months) the address

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/phone-number/end-user/document-upload",
            body=maybe_transform(
                {
                    "byte_size": byte_size,
                    "content_type": content_type,
                    "filename": filename,
                    "kind": kind,
                },
                phone_number_end_user_create_document_upload_params.PhoneNumberEndUserCreateDocumentUploadParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberEndUserCreateDocumentUploadResponse,
        )

    def get(
        self,
        *,
        country: Literal["MT"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserGetResponse:
        """
        Returns the end user the organization has on file for a country whose numbers
        must be registered to one (Malta), or null when there is none yet. A Maltese
        number bought while the end user is ready is registered to it and verified by
        the carrier.

        Args:
          country: ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/phone-number/end-user",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"country": country}, phone_number_end_user_get_params.PhoneNumberEndUserGetParams
                ),
            ),
            cast_to=PhoneNumberEndUserGetResponse,
        )


class AsyncPhoneNumberEndUserResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPhoneNumberEndUserResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPhoneNumberEndUserResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPhoneNumberEndUserResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncPhoneNumberEndUserResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        address: phone_number_end_user_create_params.Address,
        country: Literal["MT"],
        documents: Iterable[phone_number_end_user_create_params.Document],
        identity: phone_number_end_user_create_params.Identity,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserCreateResponse:
        """
        Puts the end user on file for a country whose numbers must be registered to one
        (Malta) and hands it to the carrier. Upload each document first. Once the
        response says ready, Maltese numbers can be bought, and each goes through a
        short carrier verification before it takes calls. A record whose hand-off failed
        can be submitted again; one that is ready cannot be replaced here (409).

        Args:
          country: ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only.

          documents: A PASSPORT or ID_CARD for a person, or an INCORPORATION_CERT for a business, and
              one UTILITY_BILL for the address

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/phone-number/end-user",
            body=await async_maybe_transform(
                {
                    "address": address,
                    "country": country,
                    "documents": documents,
                    "identity": identity,
                },
                phone_number_end_user_create_params.PhoneNumberEndUserCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberEndUserCreateResponse,
        )

    async def create_document_upload(
        self,
        *,
        byte_size: int,
        content_type: Literal["application/pdf", "image/jpeg", "image/png"],
        filename: str,
        kind: Literal["PASSPORT", "ID_CARD", "INCORPORATION_CERT", "UTILITY_BILL"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserCreateDocumentUploadResponse:
        """
        Returns a short-lived URL to PUT one proof document to (PDF, JPEG or PNG, at
        most 4 MB), and the key that names it in POST /v1/phone-number/end-user.
        Documents are stored privately.

        Args:
          byte_size: The file size in bytes, at most 4 MB

          content_type: application/pdf, image/jpeg or image/png

          kind: PASSPORT or ID_CARD proves a person, INCORPORATION_CERT a business, and
              UTILITY_BILL (dated within the last six months) the address

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/phone-number/end-user/document-upload",
            body=await async_maybe_transform(
                {
                    "byte_size": byte_size,
                    "content_type": content_type,
                    "filename": filename,
                    "kind": kind,
                },
                phone_number_end_user_create_document_upload_params.PhoneNumberEndUserCreateDocumentUploadParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberEndUserCreateDocumentUploadResponse,
        )

    async def get(
        self,
        *,
        country: Literal["MT"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberEndUserGetResponse:
        """
        Returns the end user the organization has on file for a country whose numbers
        must be registered to one (Malta), or null when there is none yet. A Maltese
        number bought while the end user is ready is registered to it and verified by
        the carrier.

        Args:
          country: ISO 3166-1 alpha-2 country whose numbers must name an end user. MT only.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/phone-number/end-user",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"country": country}, phone_number_end_user_get_params.PhoneNumberEndUserGetParams
                ),
            ),
            cast_to=PhoneNumberEndUserGetResponse,
        )


class PhoneNumberEndUserResourceWithRawResponse:
    def __init__(self, phone_number_end_user: PhoneNumberEndUserResource) -> None:
        self._phone_number_end_user = phone_number_end_user

        self.create = to_raw_response_wrapper(
            phone_number_end_user.create,
        )
        self.create_document_upload = to_raw_response_wrapper(
            phone_number_end_user.create_document_upload,
        )
        self.get = to_raw_response_wrapper(
            phone_number_end_user.get,
        )


class AsyncPhoneNumberEndUserResourceWithRawResponse:
    def __init__(self, phone_number_end_user: AsyncPhoneNumberEndUserResource) -> None:
        self._phone_number_end_user = phone_number_end_user

        self.create = async_to_raw_response_wrapper(
            phone_number_end_user.create,
        )
        self.create_document_upload = async_to_raw_response_wrapper(
            phone_number_end_user.create_document_upload,
        )
        self.get = async_to_raw_response_wrapper(
            phone_number_end_user.get,
        )


class PhoneNumberEndUserResourceWithStreamingResponse:
    def __init__(self, phone_number_end_user: PhoneNumberEndUserResource) -> None:
        self._phone_number_end_user = phone_number_end_user

        self.create = to_streamed_response_wrapper(
            phone_number_end_user.create,
        )
        self.create_document_upload = to_streamed_response_wrapper(
            phone_number_end_user.create_document_upload,
        )
        self.get = to_streamed_response_wrapper(
            phone_number_end_user.get,
        )


class AsyncPhoneNumberEndUserResourceWithStreamingResponse:
    def __init__(self, phone_number_end_user: AsyncPhoneNumberEndUserResource) -> None:
        self._phone_number_end_user = phone_number_end_user

        self.create = async_to_streamed_response_wrapper(
            phone_number_end_user.create,
        )
        self.create_document_upload = async_to_streamed_response_wrapper(
            phone_number_end_user.create_document_upload,
        )
        self.get = async_to_streamed_response_wrapper(
            phone_number_end_user.get,
        )
