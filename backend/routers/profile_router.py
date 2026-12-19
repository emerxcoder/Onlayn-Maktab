"""
Foydalanuvchi profili (majburiy onboarding va keyingi tahrirlash) routeri.
"""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status

from backend.auth import fetch_user_with_profile, get_current_user
from backend.database import UZBEKISTAN_REGIONS, db_cursor
from backend.schemas import ProfileUpsertRequest

router = APIRouter(prefix="/api", tags=["Profil"])


@router.get("/meta/options")
def get_meta_options() -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT grade_number, title, status, description FROM grades ORDER BY grade_number")
        grades = [dict(r) for r in cur.fetchall()]
    return {
        "regions": UZBEKISTAN_REGIONS,
        "grades": grades,
    }


@router.get("/profile")
def get_profile(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    return {
        "user": user,
        "regions": UZBEKISTAN_REGIONS,
    }


@router.put("/profile")
@router.post("/profile/onboarding")
def upsert_profile(
    payload: ProfileUpsertRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute("SELECT id FROM grades WHERE grade_number = ?", (payload.grade_number,))
        if not cur.fetchone():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Tanlangan sinf tizimda mavjud emas (1–11-sinflar oralig‘ida bo‘lishi kerak).",
            )

        cur.execute("SELECT id FROM profiles WHERE user_id = ?", (user_id,))
        existing = cur.fetchone()
        if existing:
            cur.execute(
                """
                UPDATE profiles
                SET first_name = ?,
                    last_name = ?,
                    region = ?,
                    school = ?,
                    birth_date = ?,
                    grade_number = ?,
                    updated_at = datetime('now')
                WHERE user_id = ?
                """,
                (
                    payload.first_name,
                    payload.last_name,
                    payload.region,
                    payload.school,
                    payload.birth_date,
                    payload.grade_number,
                    user_id,
                ),
            )
        else:
            cur.execute(
                """
                INSERT INTO profiles (user_id, first_name, last_name, region, school, birth_date, grade_number)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    user_id,
                    payload.first_name,
                    payload.last_name,
                    payload.region,
                    payload.school,
                    payload.birth_date,
                    payload.grade_number,
                ),
            )
        cur.execute("UPDATE users SET is_onboarded = 1 WHERE id = ?", (user_id,))

    updated_user = fetch_user_with_profile(user_id)
    return {
        "message": "Profil ma’lumotlari muvaffaqiyatli saqlandi!",
        "user": updated_user,
    }
