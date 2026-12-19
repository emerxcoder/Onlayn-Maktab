"""
Autentifikatsiya va xavfsizlik moduli:
- bcrypt orqali parol xeshlash va tekshirish
- JWT token yaratish va HttpOnly session cookie / Bearer header orqali tasdiqlash
"""

from __future__ import annotations

import os
import re
from datetime import datetime, timedelta, timezone
from typing import Any

import bcrypt
import jwt
from fastapi import Cookie, Depends, HTTPException, Request, status

from backend.database import db_cursor

JWT_SECRET = os.environ.get("ONLINE_MAKTAB_SECRET", "uz-online-maktab-edtech-secret-key-2026-x9f4k2")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_DAYS = 7
COOKIE_NAME = "om_session"
ADMIN_COOKIE_NAME = "om_admin_session"


def hash_password(plain_password: str) -> str:
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(plain_password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(plain_password.encode("utf-8"), password_hash.encode("utf-8"))
    except Exception:
        return False


def normalize_phone(raw_phone: str) -> str:
    digits = re.sub(r"\D", "", raw_phone.strip())
    if len(digits) == 9:
        digits = "998" + digits
    if not (10 <= len(digits) <= 15):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Telefon raqam noto‘g‘ri formatda kiritildi (masalan: +998 90 123 45 67).",
        )
    return "+" + digits


def normalize_username(raw_username: str) -> str:
    cleaned = raw_username.strip().lower()
    if not re.fullmatch(r"[a-z0-9_.-]{3,30}", cleaned):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Login 3–30 ta belgidan iborat bo‘lishi va faqat lotin harflari, raqamlar yoki (_, ., -) belgilarni o‘z ichiga olishi kerak.",
        )
    return cleaned


def create_access_token(user_id: int, username: str, scope: str = "student") -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": str(user_id),
        "username": username,
        "scope": scope,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(days=JWT_EXPIRE_DAYS)).timestamp()),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def decode_access_token(token: str) -> dict[str, Any]:
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sessiya muddati tugagan. Iltimos, qaytadan tizimga kiring.",
        ) from exc
    except jwt.InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Autentifikatsiya xatosi. Iltimos, tizimga qaytadan kiring.",
        ) from exc


def fetch_user_with_profile(user_id: int) -> dict[str, Any] | None:
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT u.id, u.phone, u.username, u.role, u.is_onboarded, u.created_at,
                   p.first_name, p.last_name, p.region, p.school, p.birth_date, p.grade_number, p.updated_at
            FROM users u
            LEFT JOIN profiles p ON p.user_id = u.id
            WHERE u.id = ?
            """,
            (user_id,),
        )
        row = cur.fetchone()
        if not row:
            return None
        profile = None
        if row["first_name"] is not None:
            profile = {
                "first_name": row["first_name"],
                "last_name": row["last_name"],
                "full_name": f"{row['first_name']} {row['last_name']}".strip(),
                "region": row["region"],
                "school": row["school"],
                "birth_date": row["birth_date"],
                "grade_number": row["grade_number"],
                "updated_at": row["updated_at"],
            }
        role = row["role"] if row["role"] else "student"
        return {
            "id": row["id"],
            "phone": row["phone"],
            "username": row["username"],
            "role": role,
            "is_onboarded": bool(role == "admin" or (row["is_onboarded"] and profile is not None)),
            "created_at": row["created_at"],
            "profile": profile,
        }


def extract_token(request: Request, om_session: str | None = Cookie(default=None)) -> str:
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header.removeprefix("Bearer ").strip()
        if token:
            return token
    if om_session:
        return om_session
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Tizimga kirish talab etiladi.",
    )


def get_current_user(token: str = Depends(extract_token)) -> dict[str, Any]:
    payload = decode_access_token(token)
    if payload.get("scope", "student") != "student":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="O‘quvchi sessiyasi topilmadi. Iltimos, qaytadan tizimga kiring.",
        )
    user_id = int(payload["sub"])
    user = fetch_user_with_profile(user_id)
    if not user or user.get("role") == "admin":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Foydalanuvchi topilmadi. Iltimos, qaytadan tizimga kiring.",
        )
    return user


def get_onboarded_user(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    if not user["is_onboarded"] or not user["profile"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Kabinet va darslardan foydalanish uchun avval profil ma’lumotlarini to‘ldiring.",
        )
    return user


def extract_admin_token(
    request: Request,
    om_admin_session: str | None = Cookie(default=None),
) -> str:
    if om_admin_session:
        return om_admin_session
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header.removeprefix("Bearer ").strip()
        if token:
            return token
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Administrator autentifikatsiyasi talab etiladi.",
    )


def get_admin_user(token: str = Depends(extract_admin_token)) -> dict[str, Any]:
    payload = decode_access_token(token)
    if payload.get("scope") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ushbu sahifa va amallar faqat administratorlar uchun ruxsat etilgan.",
        )
    user_id = int(payload["sub"])
    user = fetch_user_with_profile(user_id)
    if not user or user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ushbu sahifa va amallar faqat administratorlar uchun ruxsat etilgan.",
        )
    return user
