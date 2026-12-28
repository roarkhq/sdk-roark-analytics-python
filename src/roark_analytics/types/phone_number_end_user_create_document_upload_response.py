# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["PhoneNumberEndUserCreateDocumentUploadResponse", "Data"]


class Data(BaseModel):
    upload_key: str = FieldInfo(alias="uploadKey")
    """Names the uploaded document when the end user is submitted"""

    upload_url: str = FieldInfo(alias="uploadUrl")
    """PUT the file here, with the same Content-Type, within five minutes"""


class PhoneNumberEndUserCreateDocumentUploadResponse(BaseModel):
    data: Data
