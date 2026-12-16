from fastapi import APIRouter, status, Depends, HTTPException
from api.deps import get_current_user
from api.schemas.notification import NotificationRequest
from models.api_user import ApiUser
router = APIRouter()


@router.post("/notifications", status_code=status.HTTP_202_ACCEPTED)
async def create_notification(
        notification: NotificationRequest,
        current_user: ApiUser = Depends(get_current_user)
):
    # 1. Сохранение уведомления в БД
    # 2. Отправка через очередь
    # 3. Логирование

    # Возвращаем подтверждение
    return {
        "status": "success",
        "message_id": "some id",
    }
