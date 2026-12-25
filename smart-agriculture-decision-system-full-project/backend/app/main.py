from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import APP_NAME, FRONTEND_ORIGIN
from app.routes import router

app = FastAPI(title=APP_NAME, version="1.0.0", description="Agricultural decision support APIs")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
app.include_router(router, prefix="/api")

@app.get("/")
def root():
    return {"name": APP_NAME, "status": "running", "docs": "/docs"}
