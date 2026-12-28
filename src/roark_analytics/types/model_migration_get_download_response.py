# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ModelMigrationGetDownloadResponse", "Data"]


class Data(BaseModel):
    """A link to one of a result's downloads"""

    expires_at: str = FieldInfo(alias="expiresAt")
    """When the link stops working, five minutes after it was made (ISO 8601)."""

    file_name: str = FieldInfo(alias="fileName")

    url: str
    """The file. Needs no credential, and works until `expiresAt`."""


class ModelMigrationGetDownloadResponse(BaseModel):
    data: Data
    """A link to one of a result's downloads"""
