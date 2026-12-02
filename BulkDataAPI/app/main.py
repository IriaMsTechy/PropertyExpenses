from fastapi import FastAPI

app = FastAPI(
    title="Bulk Data API",
    description="API for bulk data operations",
    version="1.0.0"
)

#For development, we'll run the app with Uvicorn



@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health", tags=["HealthCheck"])
async def health_check():
    """
    Health check endpoint to verify the API is running.
    """
    return {"status": "OK", "message": "API is running smoothly."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="localhost", port=8001, reload=True, log_level="info")
    #uvicorn.run("app.main:app", host="localhost", port=8001, reload=True, log_level="info")