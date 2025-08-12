from fastapi import FastAPI
from utilites.database import Base, engine
from route.routes import router

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

app.include_router(router, prefix="/auth")
