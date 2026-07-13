from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings as app_settings
from app.database import Base, SessionLocal, engine
from app.routes import auth, settings
from app.seed import seed_demo_user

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
    if app_settings.seed_demo_data:
        db = SessionLocal()
        try:
            seed_demo_user(db)
        finally:
            db.close()


@app.get("/health")
def health_check():
    return {"status": "ok"}
