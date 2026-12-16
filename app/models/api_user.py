import uuid

from sqlalchemy import Column, String, DateTime, Boolean, Uuid
from sqlalchemy.sql import func

from core.database import Base


class ApiUser(Base):
    __tablename__ = "api_users"

    id = Column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)

    def __repr__(self):
        return f"<ApiUser {self.email}>"
