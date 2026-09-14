from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="HackAlem AI 2026")

app.include_router(router, prefix="/api")

@app.get("/")
def root():
    return {"status": "ok", "message": "HackAlem AI backend running"}