from piaps.application.common.dto import dto
from piaps.application.common.errors import (
    EmployeeNotAssignedError,
    UnauthorizedError,
    UserSessionNotFound,
)
from piaps.application.interactors.base import Interactor
from piaps.application.interfaces.auth_client import AuthUser, IAuthClient
from piaps.application.interfaces.report_client import IReportClient, ReportDocument, ReportRequest
from piaps.application.interfaces.user_session_repository import (
    IUserSessionRepository,
    UserSession,
)


@dto
class GetReportRequest:
    telegram_id: int
    report_request: ReportRequest


class GetReportInteractor(Interactor[GetReportRequest, ReportDocument]):
    def __init__(
        self,
        report_client: IReportClient,
        auth_client: IAuthClient,
        session_repository: IUserSessionRepository,
    ) -> None:
        self._report_client: IReportClient = report_client
        self._auth_client: IAuthClient = auth_client
        self._session_repository: IUserSessionRepository = session_repository

    async def execute(self, request: GetReportRequest) -> ReportDocument:
        session: UserSession | None = await self._session_repository.find(request.telegram_id)
        if session is None:
            raise UserSessionNotFound(request.telegram_id)
        if session.employee_id is None:
            raise EmployeeNotAssignedError("User is not assigned to any employee record")

        request.report_request.assign_employee_id(session.employee_id)

        try:
            return await self._report_client.get_employee_payroll_report(
                access_token=session.access_token,
                request=request.report_request,
            )
        except UnauthorizedError:
            refreshed: AuthUser = await self._auth_client.refresh(session.refresh_token)
            refreshed_session = UserSession(
                telegram_id=request.telegram_id,
                access_token=refreshed.access_token,
                refresh_token=refreshed.refresh_token,
                role=refreshed.user.role,
                employee_id=refreshed.user.employee_id,
            )
            await self._session_repository.save(refreshed_session)

            return await self._report_client.get_employee_payroll_report(
                access_token=refreshed_session.access_token,
                request=request.report_request,
            )
