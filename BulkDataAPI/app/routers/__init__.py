from app.routers.BulkUpload import router as bulk_upload_router
from app.routers.healthCheck import router as health_check_router

routers = [
    bulk_upload_router,
    health_check_router
]