"""
Ro‘yxatdan o‘tish, tizimga kirish, chiqish va joriy sessiya routeri.
"""

from __future__ import annotations

import sqlite3
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Response, status

from backend.auth import (
    COOKIE_NAME,
    JWT_EXPIRE_DAYS,
    create_access_token,
    fetch_user_with_profile,
    get_current_user,
    hash_password,
    normalize_phone,
    normalize_username,
    verify_password,
)
from backend.database import UZBEKISTAN_REGIONS, db_cursor
from backend.schemas import LoginRequest, RegisterRequest

router = APIRouter(prefix="/api/auth", tags=["Autentifikatsiya"])


def _set_session_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=JWT_EXPIRE_DAYS * 86400,
        path="/",
    )


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, response: Response) -> dict[str, Any]:
    phone = normalize_phone(payload.phone)
    username = normalize_username(payload.username)
    pw_hash = hash_password(payload.password)

    with db_cursor() as cur:
        cur.execute("SELECT id FROM users WHERE username = ?", (username,))
        if cur.fetchone():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ushbu login allaqachon band. Iltimos, boshqa login tanlang.",
            )
        cur.execute("SELECT id FROM users WHERE phone = ?", (phone,))
        if cur.fetchone():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ushbu telefon raqam allaqachon ro‘yxatdan o‘tgan.",
            )
        try:
            cur.execute(
                """
                INSERT INTO users (phone, username, password_hash, is_onboarded)
                VALUES (?, ?, ?, 0)
                """,
                (phone, username, pw_hash),
            )
            user_id = int(cur.lastrowid)
        except sqlite3.IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Login yoki telefon raqam allaqachon mavjud.",
            ) from exc

    token = create_access_token(user_id, username)
    _set_session_cookie(response, token)
    user = fetch_user_with_profile(user_id)
    return {
        "message": "Ro‘yxatdan o‘tish muvaffaqiyatli yakunlandi! Endi profil ma’lumotlaringizni to‘ldiring.",
        "token": token,
        "user": user,
    }


@router.post("/login")
def login(payload: LoginRequest, response: Response) -> dict[str, Any]:
    raw_identifier = payload.login.strip()
    candidate_username = raw_identifier.lower()
    candidate_phone = None
    try:
        candidate_phone = normalize_phone(raw_identifier)
    except HTTPException:
        candidate_phone = None

    with db_cursor() as cur:
        if candidate_phone:
            cur.execute(
                "SELECT id, username, password_hash, COALESCE(role, 'student') AS role FROM users WHERE username = ? OR phone = ?",
                (candidate_username, candidate_phone),
            )
        else:
            cur.execute(
                "SELECT id, username, password_hash, COALESCE(role, 'student') AS role FROM users WHERE username = ?",
                (candidate_username,),
            )
        row = cur.fetchone()

    if not row or row["role"] == "admin" or not verify_password(payload.password, row["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login (yoki telefon raqam) yoxud parol noto‘g‘ri.",
        )

    user_id = int(row["id"])
    token = create_access_token(user_id, row["username"])
    _set_session_cookie(response, token)
    user = fetch_user_with_profile(user_id)
    return {
        "message": "Tizimga muvaffaqiyatli kirdingiz!",
        "token": token,
        "user": user,
    }


@router.post("/logout")
def logout(response: Response) -> dict[str, str]:
    response.delete_cookie(key=COOKIE_NAME, path="/")
    return {"message": "Tizimdan muvaffaqiyatli chiqdingiz."}


@router.get("/me")
def me(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    return {
        "user": user,
        "regions": UZBEKISTAN_REGIONS,
    }
