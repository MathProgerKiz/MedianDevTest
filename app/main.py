from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka

from  app.dependencies import AppProvider
from app.api.applications import router as applications_router
from app.core.config import settings
from app.core.kafka import router_kafka

@asynccontextmanager
async def lifespan(app: FastAPI):

    await router_kafka.startup()
    yield
  
    await router_kafka.shutdown()

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    version="1.0.0",
    lifespan=lifespan
)

container = make_async_container(AppProvider())
setup_dishka(container, app)


app.include_router(applications_router)
app.include_router(router_kafka)


if __name__ == "__main__":

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
