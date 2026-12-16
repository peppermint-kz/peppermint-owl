from fastapi import Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


async def http_exception_handler(request: Request, exc: HTTPException):
    default_messages = {
        400: "Некорректный запрос",
        401: "Требуется аутентификация",
        403: "Доступ запрещен",
        404: "Ресурс не найден",
        409: "Конфликт данных",
        422: "Ошибка валидации",
        500: "Внутренняя ошибка сервера",
    }

    if isinstance(exc.detail, str):
        message = exc.detail
    else:
        message = default_messages.get(exc.status_code, "Произошла ошибка")

    response_content = {
        "error": f"http_{exc.status_code}",
        "message": message,
        "status_code": exc.status_code
    }

    # Формируем заголовки (сохраняем WWW-Authenticate для 401)
    headers = getattr(exc, "headers", None) or {}

    return JSONResponse(
        status_code=exc.status_code,
        content=response_content,
        headers=headers
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        field_path = ".".join(str(loc) for loc in error["loc"][1:])
        error_type = error["type"]

        custom_messages = {
            "missing": f"Поле '{field_path}' обязательно для заполнения",
            "string_too_short": f"Поле '{field_path}' слишком короткое",
            "string_too_long": f"Превышена максимальная длина поля '{field_path}'",
            "list_too_short": f"Список '{field_path}' должен содержать хотя бы один элемент",
            "value_error": error.get("msg", f"Некорректное значение в поле '{field_path}'"),
            "int_parsing": f"Поле '{field_path}' должно быть целым числом",
        }

        message = custom_messages.get(error_type, error.get("msg", "Ошибка валидации"))

        error_detail = {
            "field": field_path,
            "message": message,
            "type": error_type
        }
        if "ctx" in error:
            error_detail["ctx"] = error["ctx"]

        if "input" in error:
            error_detail["input"] = error["input"]

        errors.append(error_detail)

    return JSONResponse(
        status_code=422,
        content={
            "error": "validation_failed",
            "message": "Пожалуйста, проверьте корректность переданных данных",
            "status_code": 422,
            "details": errors
        }
    )