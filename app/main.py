from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.db import Base,engine,SessionLocal
from app.models import User,UserRole
from app.routes.auth import router as auth_router
from app.routes.room import router as room_router
from app.routes.booking import router as booking_router
from app.routes.participant import router as participant_router
from app.utils.auth import hash_password


#create database tables
Base.metadata.create_all(bind=engine)


#create default admin
def create_default_admin():

    db:Session=SessionLocal()

    try:

        admin=db.query(User).filter(
            User.role==UserRole.ADMIN
        ).first()

        if admin is None:

            admin=User(
                name="Admin",
                email="admin@gmail.com",
                password=hash_password("admin123"),
                role=UserRole.ADMIN,
                is_active=True
            )

            db.add(admin)
            db.commit()

            print("default admin created")

        else:

            print("default admin already exists")

    finally:

        db.close()

create_default_admin()



#fastapi app
app=FastAPI(
    title="Meeting Room Booking System",
    version="1.0.0",
)


#include routers
app.include_router(auth_router)
app.include_router(room_router)
app.include_router(booking_router)
app.include_router(participant_router)


#root api
@app.get("/")
def home():
    return {
        "message":"Meeting Room Booking System API is running"
    }