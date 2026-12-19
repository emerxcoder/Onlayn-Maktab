"""Pydantic sxemalari (so‘rov va javob modellari)."""

from __future__ import annotations

from datetime import date
from pydantic import BaseModel, Field, field_validator

from backend.database import UZBEKISTAN_REGIONS


class RegisterRequest(BaseModel):
    phone: str = Field(..., min_length=9, max_length=22)
    username: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=6, max_length=100)


class LoginRequest(BaseModel):
    login: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=1, max_length=100)


class ProfileUpsertRequest(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=60)
    last_name: str = Field(..., min_length=2, max_length=60)
    region: str = Field(..., min_length=3, max_length=80)
    school: str = Field(..., min_length=1, max_length=120)
    birth_date: str = Field(..., min_length=8, max_length=12)
    grade_number: int = Field(..., ge=1, le=11)

    @field_validator("first_name", "last_name", "school")
    @classmethod
    def strip_not_empty(cls, v: str) -> str:
        cleaned = " ".join(v.strip().split())
        if not cleaned:
            raise ValueError("Maydon bo‘sh bo‘lishi mumkin emas.")
        return cleaned

    @field_validator("region")
    @classmethod
    def validate_region(cls, v: str) -> str:
        cleaned = v.strip()
        if cleaned not in UZBEKISTAN_REGIONS:
            raise ValueError("Iltimos, ro‘yxatdan mavjud hududni tanlang.")
        return cleaned

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, v: str) -> str:
        try:
            parsed = date.fromisoformat(v.strip())
        except ValueError as exc:
            raise ValueError("Tug‘ilgan sana YYYY-MM-DD formatida bo‘lishi kerak.") from exc
        if parsed.year < 1980 or parsed > date.today():
            raise ValueError("Tug‘ilgan sana haqiqiy oraliqda bo‘lishi kerak.")
        return parsed.isoformat()


class QuizSubmitRequest(BaseModel):
    answers: dict[str, int] = Field(default_factory=dict)


class TestSubmitRequest(BaseModel):
    answers: dict[str, int] = Field(default_factory=dict)
    time_spent_seconds: int = Field(default=0, ge=0, le=7200)


class SubjectStatusUpdateRequest(BaseModel):
    status: str = Field(..., pattern="^(active|coming_soon)$")


class AdminChapterCreateRequest(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    description: str = Field(default="", max_length=500)
    page_range: str = Field(default="", max_length=60)


class AdminLessonUpsertRequest(BaseModel):
    title: str = Field(..., min_length=2, max_length=220)
    summary: str = Field(default="", max_length=400)
    book_page: str = Field(default="", max_length=60)
    estimated_minutes: int = Field(default=15, ge=1, le=180)
    content_html: str = Field(..., min_length=5)


class AdminQuestionUpsertRequest(BaseModel):
    question_text: str = Field(..., min_length=3, max_length=1500)
    options: list[str] = Field(..., min_length=4, max_length=4)
    correct_index: int = Field(..., ge=0, le=3)
    explanation: str = Field(default="", max_length=1500)

    @field_validator("options")
    @classmethod
    def validate_four_options(cls, opts: list[str]) -> list[str]:
        cleaned = [o.strip() for o in opts]
        if len(cleaned) != 4 or any(not o for o in cleaned):
            raise ValueError("Savolda bo‘sh bo‘lmagan 4 ta javob varianti bo‘lishi shart.")
        return cleaned

