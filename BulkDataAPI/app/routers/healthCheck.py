from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["HealthCheck"]
)

@router.get("/health", tags=["HealthCheck"])
async def health_check():
    """
    Health check endpoint to verify the API is running.
    """
    return {"status": "OK", "message": "API is running smoothly."}