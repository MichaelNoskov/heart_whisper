from fastapi import FastAPI

from app.monitor.router import router as monitor

app = FastAPI(root_path="/heart-whisper/")

app.include_router(monitor)
