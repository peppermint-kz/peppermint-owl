from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.api_user import ApiUser


class ApiUserRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> ApiUser | None:
        result = await self.session.execute(
            select(ApiUser).where(ApiUser.email == email)
        )
        return result.scalar_one_or_none()

    async def get_by_id(self, user_id: UUID | str) -> ApiUser | None:
        result = await self.session.execute(
            select(ApiUser).where(ApiUser.id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, id: UUID, name: str, email: str) -> None:
        new_user = ApiUser(id=id, name=name, email=email)
        self.session.add(new_user)
