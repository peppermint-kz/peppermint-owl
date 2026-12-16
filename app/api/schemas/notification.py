from typing import Optional

from pydantic import BaseModel, Field, field_validator


class Message(BaseModel):
    title: str = Field(..., min_length=1, max_length=50)
    text: str = Field(..., min_length=1, max_length=5000)

    @field_validator('title')
    @classmethod
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError('Заголовок сообщения не может быть пустым')
        if len(v) > 5000:
            raise ValueError('Заголовок сообщения слишком длинный (максимум 50 символов)')
        return v.strip()

    @field_validator('text')
    @classmethod
    def validate_text(cls, v):
        if not v or not v.strip():
            raise ValueError('Текст сообщения не может быть пустым')
        if len(v) > 5000:
            raise ValueError('Текст сообщения слишком длинный (максимум 5000 символов)')
        return v.strip()


class Additional(BaseModel):
    title: str = Field(..., min_length=1)
    value: str = Field(..., min_length=1)


class Recipient(BaseModel):
    type: str = Field(..., min_length=1)
    value: str = Field(..., min_length=1)

    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        allowed_types = ['email', 'phone', 'user_id', 'telegram', 'push']
        if v not in allowed_types:
            raise ValueError(f'Тип получателя должен быть одним из: {", ".join(allowed_types)}')
        return v

    @field_validator('value')
    @classmethod
    def validate_value(cls, v, info):
        if not v or not v.strip():
            raise ValueError('Значение получателя не может быть пустым')

        # Дополнительная валидация в зависимости от типа
        recipient_type = info.data.get('type')
        if recipient_type == 'email' and '@' not in v:
            raise ValueError('Некорректный email адрес')
        if recipient_type == 'phone' and not v.replace('+', '').isdigit():
            raise ValueError('Некорректный номер телефона')

        return v.strip()


class NotificationRequest(BaseModel):
    message: Message
    recipients: list[Recipient] = Field(..., min_length=1)
    additionals: Optional[list[Additional]] = None
    tags: Optional[list[str]] = None

    @field_validator('recipients')
    @classmethod
    def validate_recipients(cls, v):
        if not v:
            raise ValueError('Должен быть указан хотя бы один получатель')
        return v

    @field_validator('tags')
    @classmethod
    def validate_tags(cls, v):
        if v:
            for tag in v:
                if len(tag) > 50:
                    raise ValueError(f'Тег "{tag}" слишком длинный (максимум 50 символов)')
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "message": {
                    "title": "Новое уведомление",
                    "text": "Текст уведомления"
                },
                "recipients": [
                    {"type": "email", "value": "user@example.com"}
                ],
                "additionals": [
                    {"title": "Приоритет", "value": "высокий"}
                ],
                "tags": ["important", "abc"]
            }
        }
