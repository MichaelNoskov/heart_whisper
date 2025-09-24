from fastapi import FastAPI

from app.monitor.router import router as monitor
from app.loader.router import router as loader

app = FastAPI(
)

app.include_router(monitor)
app.include_router(loader)
