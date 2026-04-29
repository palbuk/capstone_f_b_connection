# backend/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # CORS 미들웨어 추가
from database import engine
import models

from routers import surveys
from routers import survey_evaluations

app = FastAPI()

# --- CORS 설정 추가 시작 ---
origins = [
    "http://localhost:3000",     # React 기본 로컬호스트
    "http://127.0.0.1:3000",     # React 로컬 IP
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # 프론트엔드 도메인 허용
    allow_credentials=True,
    allow_methods=["*"],         # 모든 HTTP 메서드 허용 (GET, POST 등)
    allow_headers=["*"],         # 모든 HTTP 헤더 허용
)
# --- CORS 설정 추가 끝 ---

models.Base.metadata.create_all(bind=engine)

app.include_router(surveys.router)
app.include_router(survey_evaluations.router)