from fastapi import FastAPI

from app.core.Config import settings


app = FastAPI(
    title=settings.app_name,
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": settings.app_name,
    }
