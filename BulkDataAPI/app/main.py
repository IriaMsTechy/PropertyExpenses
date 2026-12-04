from fastapi import FastAPI
from app.routers import routers

app = FastAPI(
    title="Bulk Data API",
    description="API for bulk data operations",
    version="1.0.0"
)

for router in routers:
    app.include_router(router)


#For development, we'll run the app with Uvicorn
if __name__ == "__main__":
    import uvicorn
    #uvicorn.run("main:app", host="localhost", port=8001, reload=True, log_level="info")
    uvicorn.run("app.main:app", host="localhost", port=8001, reload=True, log_level="info")