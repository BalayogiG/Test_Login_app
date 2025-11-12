from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from db import Base, engine
from auth import router as auth_router
import os

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(auth_router, prefix="/auth", tags=["auth"])

# point directly to the React build folder
frontend_dir = os.path.join(os.path.dirname(__file__), "../frontend/build")
app.mount("/static", StaticFiles(directory=os.path.join(frontend_dir, "static")), name="static")

@app.get("/{full_path:path}")
def serve_react(full_path: str):
    return FileResponse(os.path.join(frontend_dir, "index.html"))
