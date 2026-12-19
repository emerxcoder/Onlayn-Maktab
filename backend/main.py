"""
Online Maktab — O‘zbekiston 1–11-sinf o‘quvchilari uchun onlayn ta’lim platformasi.
Asosiy FastAPI ilovasi.
"""

from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncGenerator

from fastapi import Cookie, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles

from backend.auth import decode_access_token, fetch_user_with_profile
from backend.database import BASE_DIR, init_db
from backend.routers import admin_router, auth_router, learning_router, profile_router

FRONTEND_DIR = BASE_DIR / "frontend"


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    init_db()
    yield


app = FastAPI(
    title="Online Maktab — O‘zbekiston Onlayn Ta’lim Platformasi",
    description="1–11-sinf o‘quvchilari uchun darsliklar, mavzulashtirilgan darslar va nazorat testlari tizimi.",
    version="1.0.0",
    lifespan=lifespan,
)

FIELD_LABELS_UZ = {
    "phone": "Telefon raqam",
    "username": "Login",
    "login": "Login yoki telefon",
    "password": "Parol",
    "first_name": "Ism",
    "last_name": "Familiya",
    "region": "Viloyat / hudud",
    "school": "Maktab",
    "birth_date": "Tug‘ilgan sana",
    "grade_number": "Sinf",
    "title": "Sarlavha",
    "content_html": "Dars matni",
    "question_text": "Savol matni",
    "options": "Javob variantlari",
    "correct_index": "To‘g‘ri javob",
}


@app.exception_handler(RequestValidationError)
async def uzbek_validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    messages: list[str] = []
    for err in exc.errors():
        loc = err.get("loc", ())
        field_key = str(loc[-1]) if loc else "maydon"
        label = FIELD_LABELS_UZ.get(field_key, field_key)
        err_type = err.get("type", "")
        msg = str(err.get("msg", ""))
        if "string_too_short" in err_type:
            min_len = err.get("ctx", {}).get("min_length", "")
            messages.append(f"«{label}» kamida {min_len} ta belgidan iborat bo‘lishi kerak.")
        elif "string_too_long" in err_type:
            max_len = err.get("ctx", {}).get("max_length", "")
            messages.append(f"«{label}» ko‘pi bilan {max_len} ta belgidan oshmasligi kerak.")
        elif "missing" in err_type:
            messages.append(f"«{label}» maydoni to‘ldirilishi shart.")
        elif "greater_than_equal" in err_type or "less_than_equal" in err_type:
            messages.append(f"«{label}» qiymati ruxsat etilgan oraliqda emas.")
        elif msg.startswith("Value error, "):
            messages.append(msg.removeprefix("Value error, "))
        else:
            messages.append(f"«{label}» maydoni noto‘g‘ri to‘ldirilgan.")
    return JSONResponse(
        status_code=422,
        content={"detail": " ".join(messages) if messages else "Kiritilgan ma’lumotlarni tekshiring."},
    )

app.include_router(auth_router.router)
app.include_router(profile_router.router)
app.include_router(learning_router.router)
app.include_router(admin_router.router)

if (FRONTEND_DIR / "css").exists() or FRONTEND_DIR.exists():
    FRONTEND_DIR.mkdir(parents=True, exist_ok=True)
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


def _serve_html(filename: str) -> FileResponse:
    target: Path = FRONTEND_DIR / filename
    if not target.exists():
        raise HTTPException(status_code=404, detail=f"Sahifa topilmadi: {filename}")
    return FileResponse(str(target), media_type="text/html; charset=utf-8")


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "Online Maktab"}


@app.get("/")
def page_root() -> FileResponse:
    return _serve_html("index.html")


@app.get("/auth")
@app.get("/login")
def page_auth() -> FileResponse:
    return _serve_html("auth.html")


@app.get("/admin/login")
def page_admin_login() -> FileResponse:
    return _serve_html("admin-login.html")


@app.get("/admin")
def page_admin(request: Request, om_admin_session: str | None = Cookie(default=None)) -> Response:
    token = ""
    if om_admin_session:
        token = om_admin_session
    else:
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            token = auth_header.removeprefix("Bearer ").strip()

    if not token:
        return RedirectResponse(url="/admin/login", status_code=302)

    try:
        payload = decode_access_token(token)
        if payload.get("scope") != "admin":
            return RedirectResponse(url="/admin/login", status_code=302)
        user = fetch_user_with_profile(int(payload["sub"]))
    except Exception:
        return RedirectResponse(url="/admin/login", status_code=302)

    if not user or user.get("role") != "admin":
        return RedirectResponse(url="/admin/login", status_code=302)

    return _serve_html("admin.html")


@app.get("/onboarding")
def page_onboarding() -> FileResponse:
    return _serve_html("onboarding.html")


@app.get("/dashboard")
def page_dashboard() -> FileResponse:
    return _serve_html("dashboard.html")


@app.get("/subject")
def page_subject() -> FileResponse:
    return _serve_html("subject.html")


@app.get("/lesson")
def page_lesson() -> FileResponse:
    return _serve_html("lesson.html")


@app.get("/test")
def page_test() -> FileResponse:
    return _serve_html("test.html")


@app.get("/results")
def page_results() -> FileResponse:
    return _serve_html("results.html")


@app.get("/profile")
def page_profile() -> FileResponse:
    return _serve_html("profile.html")
