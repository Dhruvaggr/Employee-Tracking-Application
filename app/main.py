
#Entry Point
from fastapi import FastAPI

app = FastAPI(
    title="Employee Tracking Application",
    description="Employee Tracking and Workforce Analytics API",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Employee Tracking API is running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
