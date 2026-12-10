from fastapi import FastAPI
from app.database import Base, engine
from app.routes.posts import router
from app.routes.auth import router as auth_router
from app.services.scheduler_service import check_scheduled_posts
from apscheduler.schedulers.background import BackgroundScheduler

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)
app.include_router(auth_router)

scheduler = BackgroundScheduler()

@app.on_event("startup")
def start():
    scheduler.add_job(check_scheduled_posts, "interval", seconds=30)
    scheduler.start()

@app.on_event("shutdown")
def stop():
    scheduler.shutdown()

@app.get("/")
def home():
    return {"message": "LinkedIn Scheduler is running"}