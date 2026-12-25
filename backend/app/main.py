from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.db.base import Base
from app.db.session import engine
from app.models import scenario
from app.api.scenarios import router as scenarios_router
from app.schemas.calculation import ConvoyInput
from app.services.calc import compute_convoy

app = FastAPI()

# Создаём таблицы при старте
Base.metadata.create_all(bind=engine)

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"


@app.get("/")
def main():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/calc/convoy")
def convoy_calc(data: ConvoyInput):
    return compute_convoy(data)


app.include_router(scenarios_router)
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")