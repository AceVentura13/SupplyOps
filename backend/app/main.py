from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"

@app.get("/")
def main():
    return FileResponse(FRONTEND_DIR / "index.html")

app.mount("/", StaticFiles(directory= "D:\\code\\PraktikaEtudie\\SupplyOps\\frontend"), name = "SupplyOps")