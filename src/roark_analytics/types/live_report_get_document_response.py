# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .live_report_document_detail import LiveReportDocumentDetail

__all__ = ["LiveReportGetDocumentResponse"]


class LiveReportGetDocumentResponse(BaseModel):
    data: LiveReportDocumentDetail
    """One written report, with the metrics suggested from it."""
