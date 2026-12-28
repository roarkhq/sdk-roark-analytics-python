# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..types import knowledge_base_list_params, knowledge_base_create_params, knowledge_base_update_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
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
from ..types.knowledge_base_list_response import KnowledgeBaseListResponse
from ..types.knowledge_base_create_response import KnowledgeBaseCreateResponse
from ..types.knowledge_base_delete_response import KnowledgeBaseDeleteResponse
from ..types.knowledge_base_update_response import KnowledgeBaseUpdateResponse
from ..types.knowledge_base_get_by_id_response import KnowledgeBaseGetByIDResponse

__all__ = ["KnowledgeBaseResource", "AsyncKnowledgeBaseResource"]


class KnowledgeBaseResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> KnowledgeBaseResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return KnowledgeBaseResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> KnowledgeBaseResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return KnowledgeBaseResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        source_type: Literal["TEXT", "FILE", "JSON", "URL"],
        content: Optional[str] | Omit = omit,
        content_base64: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        filename: Optional[str] | Omit = omit,
        mime_type: Optional[Literal["application/pdf", "text/plain", "text/markdown"]] | Omit = omit,
        url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseCreateResponse:
        """Creates a knowledge base.

        TEXT and JSON sources accept inline `content`. FILE
        sources require `filename`, `mimeType`, and base64-encoded `contentBase64`: the
        file is decoded server-side, stored, and (for PDFs) text-extracted before the
        response returns. URL sources require `url`, a public page that is read into
        markdown before the response returns.

        Args:
          name: Customer-facing name. Unique within the project. Required.

          source_type: How the content is provided: TEXT or JSON inline in `content`, FILE as
              `contentBase64`, URL as a public page in `url` that is read once into markdown.

          content: For TEXT: raw markdown/text. For JSON: a JSON string (validated server-side and
              re-formatted with stable whitespace). Required for TEXT and JSON; omit for FILE.

          content_base64: For FILE: base64-encoded file bytes. Required for FILE. Max 10 MB after
              decoding. PDFs are text-extracted server-side; image-only PDFs are rejected.

          description: Optional short blurb shown in pickers.

          filename: For FILE: customer-supplied filename (informational only — used for download
              links).

          mime_type: For FILE: mime type of the uploaded file. Only `application/pdf`, `text/plain`,
              and `text/markdown` are accepted.

          url: For URL: the public page to read. Required for URL. It is read once, when the
              knowledge base is created.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/knowledge-base",
            body=maybe_transform(
                {
                    "name": name,
                    "source_type": source_type,
                    "content": content,
                    "content_base64": content_base64,
                    "description": description,
                    "filename": filename,
                    "mime_type": mime_type,
                    "url": url,
                },
                knowledge_base_create_params.KnowledgeBaseCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseCreateResponse,
        )

    def update(
        self,
        id: str,
        *,
        content: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseUpdateResponse:
        """Changes the name, the description, or the content of a knowledge base.

        Content
        can be replaced for TEXT, JSON and URL knowledge bases, not FILE ones. Agents
        keep reading the copy they were published with until they are published again;
        metrics read the new content at once.

        Args:
          content: New content, for TEXT, JSON and URL knowledge bases. A FILE knowledge base
              cannot be edited: create a new one. Agents keep the copy they were published
              with until they are published again.

          description: New description. Null clears it.

          name: New name. Unique within the project.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            f"/v1/knowledge-base/{id}",
            body=maybe_transform(
                {
                    "content": content,
                    "description": description,
                    "name": name,
                },
                knowledge_base_update_params.KnowledgeBaseUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseUpdateResponse,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        source_type: Literal["TEXT", "FILE", "JSON", "URL"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseListResponse:
        """
        Returns a cursor-paginated list of knowledge bases for the authenticated
        project. Soft-deleted knowledge bases are excluded.

        Args:
          source_type: How the knowledge base content was provided. TEXT/JSON are stored as-is; FILE
              was uploaded and its text content extracted (PDF → text); URL was scraped from a
              webpage into markdown.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/knowledge-base",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "search_text": search_text,
                        "source_type": source_type,
                    },
                    knowledge_base_list_params.KnowledgeBaseListParams,
                ),
            ),
            cast_to=KnowledgeBaseListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseDeleteResponse:
        """Deletes a knowledge base.

        Metrics stop receiving it at once. Published agents
        keep the copy they were published with; publishing an agent that still uses it
        fails until it is removed from that agent.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            f"/v1/knowledge-base/{id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseDeleteResponse,
        )

    def get_by_id(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseGetByIDResponse:
        """Returns metadata for a single knowledge base.

        Does not include content — content
        is read by metrics at evaluation time and is not exposed over the public API.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            f"/v1/knowledge-base/{id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseGetByIDResponse,
        )


class AsyncKnowledgeBaseResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncKnowledgeBaseResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#accessing-raw-response-data-eg-headers
        """
        return AsyncKnowledgeBaseResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncKnowledgeBaseResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/roarkhq/sdk-roark-analytics-python#with_streaming_response
        """
        return AsyncKnowledgeBaseResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        source_type: Literal["TEXT", "FILE", "JSON", "URL"],
        content: Optional[str] | Omit = omit,
        content_base64: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        filename: Optional[str] | Omit = omit,
        mime_type: Optional[Literal["application/pdf", "text/plain", "text/markdown"]] | Omit = omit,
        url: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseCreateResponse:
        """Creates a knowledge base.

        TEXT and JSON sources accept inline `content`. FILE
        sources require `filename`, `mimeType`, and base64-encoded `contentBase64`: the
        file is decoded server-side, stored, and (for PDFs) text-extracted before the
        response returns. URL sources require `url`, a public page that is read into
        markdown before the response returns.

        Args:
          name: Customer-facing name. Unique within the project. Required.

          source_type: How the content is provided: TEXT or JSON inline in `content`, FILE as
              `contentBase64`, URL as a public page in `url` that is read once into markdown.

          content: For TEXT: raw markdown/text. For JSON: a JSON string (validated server-side and
              re-formatted with stable whitespace). Required for TEXT and JSON; omit for FILE.

          content_base64: For FILE: base64-encoded file bytes. Required for FILE. Max 10 MB after
              decoding. PDFs are text-extracted server-side; image-only PDFs are rejected.

          description: Optional short blurb shown in pickers.

          filename: For FILE: customer-supplied filename (informational only — used for download
              links).

          mime_type: For FILE: mime type of the uploaded file. Only `application/pdf`, `text/plain`,
              and `text/markdown` are accepted.

          url: For URL: the public page to read. Required for URL. It is read once, when the
              knowledge base is created.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/knowledge-base",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "source_type": source_type,
                    "content": content,
                    "content_base64": content_base64,
                    "description": description,
                    "filename": filename,
                    "mime_type": mime_type,
                    "url": url,
                },
                knowledge_base_create_params.KnowledgeBaseCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseCreateResponse,
        )

    async def update(
        self,
        id: str,
        *,
        content: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseUpdateResponse:
        """Changes the name, the description, or the content of a knowledge base.

        Content
        can be replaced for TEXT, JSON and URL knowledge bases, not FILE ones. Agents
        keep reading the copy they were published with until they are published again;
        metrics read the new content at once.

        Args:
          content: New content, for TEXT, JSON and URL knowledge bases. A FILE knowledge base
              cannot be edited: create a new one. Agents keep the copy they were published
              with until they are published again.

          description: New description. Null clears it.

          name: New name. Unique within the project.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            f"/v1/knowledge-base/{id}",
            body=await async_maybe_transform(
                {
                    "content": content,
                    "description": description,
                    "name": name,
                },
                knowledge_base_update_params.KnowledgeBaseUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseUpdateResponse,
        )

    async def list(
        self,
        *,
        after: str | Omit = omit,
        limit: int | Omit = omit,
        search_text: str | Omit = omit,
        source_type: Literal["TEXT", "FILE", "JSON", "URL"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseListResponse:
        """
        Returns a cursor-paginated list of knowledge bases for the authenticated
        project. Soft-deleted knowledge bases are excluded.

        Args:
          source_type: How the knowledge base content was provided. TEXT/JSON are stored as-is; FILE
              was uploaded and its text content extracted (PDF → text); URL was scraped from a
              webpage into markdown.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/knowledge-base",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "limit": limit,
                        "search_text": search_text,
                        "source_type": source_type,
                    },
                    knowledge_base_list_params.KnowledgeBaseListParams,
                ),
            ),
            cast_to=KnowledgeBaseListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseDeleteResponse:
        """Deletes a knowledge base.

        Metrics stop receiving it at once. Published agents
        keep the copy they were published with; publishing an agent that still uses it
        fails until it is removed from that agent.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            f"/v1/knowledge-base/{id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseDeleteResponse,
        )

    async def get_by_id(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KnowledgeBaseGetByIDResponse:
        """Returns metadata for a single knowledge base.

        Does not include content — content
        is read by metrics at evaluation time and is not exposed over the public API.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            f"/v1/knowledge-base/{id}",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=KnowledgeBaseGetByIDResponse,
        )


class KnowledgeBaseResourceWithRawResponse:
    def __init__(self, knowledge_base: KnowledgeBaseResource) -> None:
        self._knowledge_base = knowledge_base

        self.create = to_raw_response_wrapper(
            knowledge_base.create,
        )
        self.update = to_raw_response_wrapper(
            knowledge_base.update,
        )
        self.list = to_raw_response_wrapper(
            knowledge_base.list,
        )
        self.delete = to_raw_response_wrapper(
            knowledge_base.delete,
        )
        self.get_by_id = to_raw_response_wrapper(
            knowledge_base.get_by_id,
        )


class AsyncKnowledgeBaseResourceWithRawResponse:
    def __init__(self, knowledge_base: AsyncKnowledgeBaseResource) -> None:
        self._knowledge_base = knowledge_base

        self.create = async_to_raw_response_wrapper(
            knowledge_base.create,
        )
        self.update = async_to_raw_response_wrapper(
            knowledge_base.update,
        )
        self.list = async_to_raw_response_wrapper(
            knowledge_base.list,
        )
        self.delete = async_to_raw_response_wrapper(
            knowledge_base.delete,
        )
        self.get_by_id = async_to_raw_response_wrapper(
            knowledge_base.get_by_id,
        )


class KnowledgeBaseResourceWithStreamingResponse:
    def __init__(self, knowledge_base: KnowledgeBaseResource) -> None:
        self._knowledge_base = knowledge_base

        self.create = to_streamed_response_wrapper(
            knowledge_base.create,
        )
        self.update = to_streamed_response_wrapper(
            knowledge_base.update,
        )
        self.list = to_streamed_response_wrapper(
            knowledge_base.list,
        )
        self.delete = to_streamed_response_wrapper(
            knowledge_base.delete,
        )
        self.get_by_id = to_streamed_response_wrapper(
            knowledge_base.get_by_id,
        )


class AsyncKnowledgeBaseResourceWithStreamingResponse:
    def __init__(self, knowledge_base: AsyncKnowledgeBaseResource) -> None:
        self._knowledge_base = knowledge_base

        self.create = async_to_streamed_response_wrapper(
            knowledge_base.create,
        )
        self.update = async_to_streamed_response_wrapper(
            knowledge_base.update,
        )
        self.list = async_to_streamed_response_wrapper(
            knowledge_base.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            knowledge_base.delete,
        )
        self.get_by_id = async_to_streamed_response_wrapper(
            knowledge_base.get_by_id,
        )
