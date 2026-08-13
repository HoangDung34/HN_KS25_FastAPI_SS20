from fastapi import FastAPI
from database import Base, engine
import models
from router.get_student_router import router as get_router
from router.create_student_router import router as create_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(get_router)
app.include_router(create_router)

