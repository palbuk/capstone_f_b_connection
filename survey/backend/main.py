# backend/main.py

from fastapi import FastAPI
from database import engine
import models

from routers import surveys
from routers import survey_evaluations

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(surveys.router)
app.include_router(survey_evaluations.router)