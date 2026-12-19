# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from roark_analytics import Roark, AsyncRoark
from roark_analytics.types import (
    PhoneNumberEndUserGetResponse,
    PhoneNumberEndUserCreateResponse,
    PhoneNumberEndUserCreateDocumentUploadResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPhoneNumberEndUser:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Roark) -> None:
        phone_number_end_user = client.phone_number_end_user.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        )
        assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Roark) -> None:
        response = client.phone_number_end_user.with_raw_response.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = response.parse()
        assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Roark) -> None:
        with client.phone_number_end_user.with_streaming_response.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = response.parse()
            assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_document_upload(self, client: Roark) -> None:
        phone_number_end_user = client.phone_number_end_user.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        )
        assert_matches_type(PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_raw_response_create_document_upload(self, client: Roark) -> None:
        response = client.phone_number_end_user.with_raw_response.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = response.parse()
        assert_matches_type(PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_streaming_response_create_document_upload(self, client: Roark) -> None:
        with client.phone_number_end_user.with_streaming_response.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = response.parse()
            assert_matches_type(
                PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_get(self, client: Roark) -> None:
        phone_number_end_user = client.phone_number_end_user.get(
            country="MT",
        )
        assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_raw_response_get(self, client: Roark) -> None:
        response = client.phone_number_end_user.with_raw_response.get(
            country="MT",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = response.parse()
        assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

    @parametrize
    def test_streaming_response_get(self, client: Roark) -> None:
        with client.phone_number_end_user.with_streaming_response.get(
            country="MT",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = response.parse()
            assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncPhoneNumberEndUser:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRoark) -> None:
        phone_number_end_user = await async_client.phone_number_end_user.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        )
        assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRoark) -> None:
        response = await async_client.phone_number_end_user.with_raw_response.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = await response.parse()
        assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRoark) -> None:
        async with async_client.phone_number_end_user.with_streaming_response.create(
            address={"city": "Valletta", "postal_code": "VLT 1117", "street": "x"},
            country="MT",
            documents=[
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
                {"content_type": "application/pdf", "filename": "x", "kind": "PASSPORT", "upload_key": "x"},
            ],
            identity={"contact_phone": "+35621234567", "first_name": "x", "last_name": "x", "type": "PERSON"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = await response.parse()
            assert_matches_type(PhoneNumberEndUserCreateResponse, phone_number_end_user, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_document_upload(self, async_client: AsyncRoark) -> None:
        phone_number_end_user = await async_client.phone_number_end_user.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        )
        assert_matches_type(PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_raw_response_create_document_upload(self, async_client: AsyncRoark) -> None:
        response = await async_client.phone_number_end_user.with_raw_response.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = await response.parse()
        assert_matches_type(PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_streaming_response_create_document_upload(self, async_client: AsyncRoark) -> None:
        async with async_client.phone_number_end_user.with_streaming_response.create_document_upload(
            byte_size=482113,
            content_type="application/pdf",
            filename="passport.pdf",
            kind="PASSPORT",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = await response.parse()
            assert_matches_type(
                PhoneNumberEndUserCreateDocumentUploadResponse, phone_number_end_user, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_get(self, async_client: AsyncRoark) -> None:
        phone_number_end_user = await async_client.phone_number_end_user.get(
            country="MT",
        )
        assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRoark) -> None:
        response = await async_client.phone_number_end_user.with_raw_response.get(
            country="MT",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        phone_number_end_user = await response.parse()
        assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRoark) -> None:
        async with async_client.phone_number_end_user.with_streaming_response.get(
            country="MT",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            phone_number_end_user = await response.parse()
            assert_matches_type(PhoneNumberEndUserGetResponse, phone_number_end_user, path=["response"])

        assert cast(Any, response.is_closed) is True
