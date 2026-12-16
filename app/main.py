from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from api.routes import notifications
from core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)


@app.exception_handler(RequestValidationError)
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
            "error": "Validation failed",
            "message": "Пожалуйста, проверьте корректность переданных данных",
            "details": errors
        }
    )


app.include_router(notifications.router, tags=["Notifications"])
