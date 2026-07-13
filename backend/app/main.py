import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, SessionLocal, engine
from app.routes import auth, settings
from app.seed import seed_demo_user

logger = logging.getLogger(__name__)

app = FastAPI(title="AI Finance Advisor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(settings.router)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_demo_user(db)
    except Exception:
        db.rollback()
        logger.exception("Failed to seed demo user during startup")
        raise
    finally:
        db.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}
