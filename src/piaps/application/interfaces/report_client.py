from datetime import date
from enum import StrEnum
from typing import Protocol
from uuid import UUID

from piaps.application.common.dto import dto
from piaps.application.common.not_set import NOTSET, NotSet


@dto
class DateBetween:
    value_from: date | None = None
    value_to: date | None = None


class PayrollStatus(StrEnum):
    DRAFT = "draft"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


class ReportFormat(StrEnum):
    PDF = "pdf"
    EXCEL = "excel"


@dto
class ReportRequest:
    employee_id: UUID | NotSet = NOTSET
    period: DateBetween
    status: PayrollStatus | None = None
    report_format: ReportFormat

    def assign_employee_id(self, employee_id: UUID) -> None:
        setattr(self, "employee_id", employee_id)  # noqa: B010


@dto
class ReportDocument:
    content: bytes
    filename: str
    mime_type: str


class IReportClient(Protocol):
    async def get_employee_payroll_report(
        self,
        access_token: str,
        request: ReportRequest,
    ) -> ReportDocument: ...
