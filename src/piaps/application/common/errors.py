class AppError(Exception):
    pass


class APIError(AppError):
    def __init__(self, status_code: int, message: str) -> None:
        self.status_code: int = status_code
        self.message: str = message
        super().__init__(f"API error {status_code}: {message}")


class UnauthorizedError(AppError):
    pass


class EmployeeNotAssignedError(AppError):
    pass


class UserSessionNotFound(AppError):
    def __init__(self, telegram_id: int) -> None:
        self.telegram_id: int = telegram_id
        super().__init__(f"Session for user with telegram id {telegram_id} not found")
