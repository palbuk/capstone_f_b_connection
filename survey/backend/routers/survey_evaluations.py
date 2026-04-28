# backend/routers/survey_evaluations.py

from fastapi import APIRouter
from database import SessionLocal
import models

from services.item_construct_evaluation_service import evaluate_construct_for_survey

from services.item_quality_dictionary import (
    AMBIGUOUS_TERMS,
    NEGATIVE_TERMS,
    LEADING_TERMS,
    DOUBLE_BARRELED_HINTS
)

from services.item_quality_llm_service import evaluate_item_with_llm
from services.item_quality_score_service import calculate_quality_score

router = APIRouter(prefix="/survey-evaluations")


def count_terms(text, dictionary):
    return sum(1 for w in dictionary if w in text)


@router.post("/{survey_id}/quality")
def evaluate_quality(survey_id: str):
    db = SessionLocal()

    items = db.query(models.SurveyItem).filter_by(
        survey_id=survey_id,
        item_role="normal"
    ).all()

    results = []

    for item in items:

        options = db.query(models.SurveyItemOption).filter_by(
            item_id=item.item_id
        ).all()

        option_texts = [opt.option_label for opt in options]

        # -------------------------
        # Rule feature
        # -------------------------
        rule = {
            "ambiguous": count_terms(item.question_text, AMBIGUOUS_TERMS),
            "negative": count_terms(item.question_text, NEGATIVE_TERMS),
            "leading": count_terms(item.question_text, LEADING_TERMS),
            "double": count_terms(item.question_text, DOUBLE_BARRELED_HINTS),
        }

        # -------------------------
        # LLM 평가
        # -------------------------
        llm_result = evaluate_item_with_llm(
            item.question_text,
            option_texts
        )

        # -------------------------
        # 점수 계산
        # -------------------------
        score = calculate_quality_score(rule, llm_result)

        # -------------------------
        # DB 저장
        # -------------------------
        db_eval = models.ItemQualityEvaluation(
            survey_id=survey_id,
            item_id=item.item_id,
            quality_score=score,
            problem_categories=llm_result.get("problem_categories") if llm_result else None,
            detected_terms=llm_result.get("detected_terms") if llm_result else None,
            llm_comment=llm_result.get("llm_comment") if llm_result else None,
            suggested_rewrite=llm_result.get("suggested_rewrite") if llm_result else None
        )

        db.add(db_eval)

        results.append({
            "item_id": item.item_id,
            "score": score
        })

    db.commit()
    db.close()

    return {
        "survey_id": survey_id,
        "results": results
    }

@router.post("/{survey_id}/construct")
def evaluate_construct(survey_id: str):
    db = SessionLocal()

    result = evaluate_construct_for_survey(
        db=db,
        survey_id=survey_id,
        overwrite=True
    )

    db.close()
    return result