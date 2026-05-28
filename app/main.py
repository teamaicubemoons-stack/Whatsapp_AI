from fastapi import FastAPI
from app.api import webhook
from app.core.config import settings
import uvicorn
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="WhatsApp AI Automation")

app.include_router(webhook.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "WhatsApp AI Backend is running"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=settings.PORT, reload=settings.DEBUG)
