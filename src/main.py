from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.country.routers import router as country_router
from src.laboratory.routers import router as laboratory_router
from src.loader.router import router as loader_router
from src.promocode.routers import router as promocode_router

from .config import settings

app = FastAPI()


app.include_router(promocode_router)
app.include_router(country_router)
app.include_router(laboratory_router)
app.include_router(loader_router)


app.add_middleware(
    CORSMiddleware, allow_origins=settings.CORS_ORIGINS, allow_credentials=True
)
