from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# Ruta del frontend
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")

# Montar carpeta frontend como estáticos
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def read_root():
    return FileResponse(os.path.join(frontend_path, "index.html"))

@app.get("/status")
def status():
    return {"status": "ok", "service": "microahorros"}
