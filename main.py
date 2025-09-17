from fastapi import FastAPI
from contextlib import asynccontextmanager

from utils.logging_config import get_file_logger
from services.first import router
from services.services import model_routers

logger = get_file_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(" App starting up...")
    yield
    logger.info(" App shutting down...")

app = FastAPI(title="Basic FastAPI App", lifespan=lifespan)

app.include_router(router, prefix="/api")
app.include_router(model_routers, prefix="/api")
