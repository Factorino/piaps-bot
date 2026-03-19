from typing import Any

from adaptix import Retort
import aiohttp

from piaps.application.interfaces.report_client import (
    IReportClient,
    ReportDocument,
    ReportRequest,
)
from piaps.infrastructure.clients.base import BaseHTTPClient


_retort = Retort()


class ReportClient(IReportClient, BaseHTTPClient):
    def __init__(self, session: aiohttp.ClientSession, base_url: str) -> None:
        super().__init__(session)
        self._base_url: str = base_url.rstrip("/")

    async def get_employee_payroll_report(
        self,
        access_token: str,
        request: ReportRequest,
    ) -> ReportDocument:
        url: str = f"{self._base_url}/reports/employee"
        headers: dict[str, str] = {"Authorization": f"Bearer {access_token}"}
        payload: dict[str, Any] = _retort.dump(request)

        async with self._session.post(url, headers=headers, json=payload) as response:
            await self._handle_response(response)
            content: bytes = await response.read()
            mime_type: str = response.content_type or "application/octet-stream"
            disposition: str = response.headers.get("Content-Disposition", "")

        filename: str = self._parse_filename(disposition)

        return ReportDocument(
            content=content,
            filename=filename,
            mime_type=mime_type,
        )

    def _parse_filename(self, disposition: str) -> str:
        if "filename=" not in disposition:
            return "report"

        filename_part: str = disposition.split("filename=", 1)[1]
        if filename_part.startswith('"'):
            return filename_part.split('"', 2)[1]
        
        return filename_part.split(";", 1)[0].strip()
