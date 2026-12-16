from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError, HTTPException
from api.exception_handlers import http_exception_handler, validation_exception_handler

from api.routes import notifications
from core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)


app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)


app.include_router(notifications.router, tags=["Notifications"])
