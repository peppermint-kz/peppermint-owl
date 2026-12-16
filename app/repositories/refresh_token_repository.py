from datetime import datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.token import RefreshToken


class RefreshTokenRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_for_user(self, user_id: UUID, refresh_token: str, expires_at: datetime) -> None:
        db_token = RefreshToken(
            token=refresh_token,
            user_id=user_id,
            expires_at=expires_at,
            is_revoked=False
        )
        self.session.add(db_token)

    async def get_by_token(self, token: str) -> RefreshToken | None:
        result = await self.session.execute(
            select(RefreshToken).where(
                RefreshToken.token == token,
                RefreshToken.is_revoked == False,
                RefreshToken.expires_at > datetime.utcnow()
            )
        )
        return result.scalar_one_or_none()

    async def revoke(self, token: str) -> bool:
        """Отзывает токен. Возвращает True, если токен найден и отозван."""
        db_token = await self.get_by_token(token)
        if db_token:
            db_token.is_revoked = True
            return True
        return False
