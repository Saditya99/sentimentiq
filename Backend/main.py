from contextlib import asynccontextmanager
from fastapi import FastAPI

from model.model import load_model
from DB.connect import manager
from App.router import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await manager.connect()
    app.state.model = load_model()

    yield

    await manager.close()


app = FastAPI(lifespan=lifespan)
app.include_router(router)