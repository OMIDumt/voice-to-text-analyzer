from fastapi import FastAPI
from .api.routes import router
from .storage import db
from .logger import logger, setup_logging
from .config import settings

app = FastAPI(title="Voice-to-Text Customer Support Analyzer", version="0.1.0")
app.include_router(router)

@app.on_event("startup")
async def startup():
    logger.info("Starting app, connecting to database...")
    await db.database.connect()
    # create tables if not exist
    db.metadata.create_all(db.engine)
    logger.info("Connected to DB")

@app.on_event("shutdown")
async def shutdown():
    logger.info("Shutting down, disconnecting DB...")
    await db.database.disconnect()
