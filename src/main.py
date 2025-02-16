from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routers.country import router as country_router
from src.routers.laboratory import router as laboratory_router
from src.routers.loader import router as loader_router
from src.routers.promocode import router as promocode_router
from .config import settings
import sentry_sdk

print(settings.CORS_ORIGINS)
print([str(origin) for origin in settings.CORS_ORIGINS])

sentry_sdk.init(
    settings.GLITCHTIP_DSN,
    traces_sample_rate=1.0
)

app = FastAPI()

app.include_router(promocode_router)
app.include_router(country_router)
app.include_router(laboratory_router)
app.include_router(loader_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin) for origin in settings.CORS_ORIGINS],
    allow_credentials=True
)
