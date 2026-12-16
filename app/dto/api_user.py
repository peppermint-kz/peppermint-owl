from dataclasses import dataclass


@dataclass
class ApiUserCreationResult:
    """Результат создания API-пользователя"""
    user_id: str
    access_token: str
    refresh_token: str
