# backend/schemas.py

from typing import List, Optional
from pydantic import BaseModel, Field


class SurveyItemOptionCreate(BaseModel):
    option_order: int
    option_label: str


class SurveyItemCreate(BaseModel):
    item_order: int
    question_text: str

    # 기본은 5점 리커트
    question_type: str = "likert_5"
    is_required: bool = True

    options: Optional[List[SurveyItemOptionCreate]] = None


class SurveyCreate(BaseModel):
    title: str

    # 지금은 사용자가 안 넣어도 됨
    description: Optional[str] = None
    construct_name: Optional[str] = None
    construct_description: Optional[str] = None

    # True면 LLM으로 역문항/함정문항 자동 생성
    enable_validation_items: bool = False

    items: List[SurveyItemCreate]


class ResponseAnswerCreate(BaseModel):
    item_id: str

    selected_option_id: Optional[str] = None
    selected_option_order: Optional[int] = None

    # 현재는 selected_option_order와 동일하게 처리
    selected_score: Optional[int] = None

    answer_text: Optional[str] = None
    answered_at: Optional[str] = None


class ResponseItemLogCreate(BaseModel):
    item_id: str

    checked_at: Optional[str] = None
    previous_checked_at: Optional[str] = None

    item_time_ms: float = 0
    time_share: Optional[float] = None
    touch_count: int = 0


class ConnectionEventCreate(BaseModel):
    event_type: str
    timestamp: Optional[str] = None


class ResponseLogCreate(BaseModel):
    started_at: Optional[str] = None
    submitted_at: Optional[str] = None

    total_time_ms: float = 0
    total_touch_count: int = 0

    connection_lost: bool = False
    offline_count: int = 0
    offline_total_ms: float = 0

    item_logs: List[ResponseItemLogCreate] = Field(default_factory=list)
    connection_events: List[ConnectionEventCreate] = Field(default_factory=list)


class ResponseCreate(BaseModel):
    respondent_id: Optional[str] = None

    started_at: Optional[str] = None
    submitted_at: Optional[str] = None

    is_completed: bool = True
    label: Optional[str] = None

    answers: List[ResponseAnswerCreate]
    log: ResponseLogCreate