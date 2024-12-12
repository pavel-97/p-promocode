from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.country.routers import router as country_router
from src.laboratory.routers import router as laboratory_router
from src.loader.router import router as loader_router
from src.promocode.routers import router as promocode_router

from .config import settings

# import sentry_sdk
# from sentry_sdk.integrations.fastapi import FastApiIntegration

# sentry_sdk.init(
#     dsn="http://4b0af51b14824a5bbd1c319cf4596ed9@web:8000/2",
#     integrations=[FastApiIntegration()]
# )

app = FastAPI()


# @app.get("/sentry-debug")
# async def trigger_error():
#     division_by_zero = 1 / 0


app.include_router(promocode_router)
app.include_router(country_router)
app.include_router(laboratory_router)
app.include_router(loader_router)


app.add_middleware(
    CORSMiddleware, allow_origins=settings.CORS_ORIGINS, allow_credentials=True
)
