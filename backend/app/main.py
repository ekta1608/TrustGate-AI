from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="TrustGate AI API",
    description="Backend security gateway for generative AI applications.",
    version="0.1.0",
)

app.include_router(health_router)
