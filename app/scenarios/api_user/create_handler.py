import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from core.database import engine
from core.security import (
    create_access_token,
    create_refresh_token,
    get_expires_at
)
from dto.api_user import ApiUserCreationResult
from repositories.api_user_repository import ApiUserRepository
from repositories.refresh_token_repository import RefreshTokenRepository
from scenarios.api_user.exceptions import ApiUserExist, ApiUserNotCreated


class ApiUserCreateHandler:
    async def handle(self, name: str, email: str) -> ApiUserCreationResult:
        async with AsyncSession(engine) as session:
            user_repository = ApiUserRepository(session)
            token_repository = RefreshTokenRepository(session)
            existing_user = await user_repository.get_by_email(email)

            if existing_user is not None:
                raise ApiUserExist(f"User {email} already exists")

            try:
                user_id = uuid.uuid4()
                await user_repository.create(id=user_id, name=name, email=email)

                access_token = create_access_token(data={
                    "sub": str(user_id),
                    "type": "api_access"
                })
                refresh_token = create_refresh_token(data={
                    "sub": str(user_id),
                    "type": "api_refresh"
                })
                expires_at = get_expires_at()

                await token_repository.create_for_user(
                    user_id=user_id,
                    refresh_token=refresh_token,
                    expires_at=expires_at,
                )

                await session.commit()

                return ApiUserCreationResult(
                    user_id=str(user_id),
                    access_token=access_token,
                    refresh_token=refresh_token,
                )

            except Exception as e:
                await session.rollback()
                raise ApiUserNotCreated(e)
