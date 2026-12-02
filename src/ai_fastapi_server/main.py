
import os

from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI(
    title="AI FastAPI Server",
    description="My backend API service",
    version="1.0.0",
)

APP_ENV = os.getenv("APP_ENV", "development")
AUTHOR = os.getenv("PROJECT_AUTHOR","sachin")


@app.get("/")
async def root():
    return {
        "message": "AI FastAPI Server is running",
        "environment": APP_ENV,
        "author": AUTHOR,
    }


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "environment": APP_ENV,
    }
