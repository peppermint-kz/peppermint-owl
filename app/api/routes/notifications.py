from fastapi import APIRouter, Depends, HTTPException, status
from api.schemas.notification import NotificationRequest

router = APIRouter()


@router.post("/notifications", status_code=status.HTTP_202_ACCEPTED)
async def create_notification(
        notification: NotificationRequest
):

    # 1. Сохранение уведомления в БД
    # 2. Отправка через очередь
    # 3. Логирование


    # Возвращаем подтверждение
    return {
        "status": "success",
        "message_id": "some id",
    }