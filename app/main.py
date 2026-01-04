import logging
from fastapi import FastAPI
from app.api.routes import router as api_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

app = FastAPI(
    title="Historical NLP Pipeline",
    description="Structured NLP analysis of historical documents",
    docs_url="/docs",
    version="1.0.0"
)

app.include_router(api_router)
