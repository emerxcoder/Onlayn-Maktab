"""
Administrator boshqaruv paneli API routeri (/api/admin/*).
Faqat role == 'admin' bo‘lgan foydalanuvchilar uchun ochiq.
"""

from __future__ import annotations

import html
import json
import threading
import time
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status

from backend.auth import (
    ADMIN_COOKIE_NAME,
    JWT_EXPIRE_DAYS,
    create_access_token,
    fetch_user_with_profile,
    get_admin_user,
    verify_password,
)
from backend.database import UZBEKISTAN_REGIONS, db_cursor
from backend.progress import compute_grade_dashboard
from backend.schemas import (
    AdminChapterCreateRequest,
    AdminLessonUpsertRequest,
    AdminQuestionUpsertRequest,
    LoginRequest,
    SubjectStatusUpdateRequest,
)

router = APIRouter(prefix="/api/admin", tags=["Admin panel"])

# Brute-force himoyasi: bitta IP + login bo‘yicha 15 daqiqa ichida 5 ta noto‘g‘ri urinish
_ADMIN_RATE_WINDOW_SECONDS = 15 * 60
_ADMIN_RATE_MAX_FAILURES = 5
_ADMIN_LOGIN_FAILURES: dict[tuple[str, str], list[float]] = {}
_ADMIN_RATE_LOCK = threading.Lock()


def _get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for", "").strip()
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def _prune_and_check_rate_limit(key: tuple[str, str]) -> int:
    """Agar limit oshgan bo‘lsa, qolgan kutish soniyalarini qaytaradi; aks holda 0."""
    now = time.monotonic()
    cutoff = now - _ADMIN_RATE_WINDOW_SECONDS
    with _ADMIN_RATE_LOCK:
        attempts = [t for t in _ADMIN_LOGIN_FAILURES.get(key, []) if t > cutoff]
        if attempts:
            _ADMIN_LOGIN_FAILURES[key] = attempts
        else:
            _ADMIN_LOGIN_FAILURES.pop(key, None)
        if len(attempts) >= _ADMIN_RATE_MAX_FAILURES:
            oldest = attempts[0]
            remaining = int(_ADMIN_RATE_WINDOW_SECONDS - (now - oldest)) + 1
            return max(1, remaining)
    return 0


def _record_admin_login_failure(key: tuple[str, str]) -> None:
    now = time.monotonic()
    cutoff = now - _ADMIN_RATE_WINDOW_SECONDS
    with _ADMIN_RATE_LOCK:
        attempts = [t for t in _ADMIN_LOGIN_FAILURES.get(key, []) if t > cutoff]
        attempts.append(now)
        _ADMIN_LOGIN_FAILURES[key] = attempts


def _clear_admin_login_failures(key: tuple[str, str]) -> None:
    with _ADMIN_RATE_LOCK:
        _ADMIN_LOGIN_FAILURES.pop(key, None)


@router.post("/login")
def admin_login(payload: LoginRequest, request: Request, response: Response) -> dict[str, Any]:
    client_ip = _get_client_ip(request)
    login_key = payload.login.strip().lower()
    rate_key = (client_ip, login_key)

    wait_seconds = _prune_and_check_rate_limit(rate_key)
    if wait_seconds > 0:
        wait_mins = max(1, (wait_seconds + 59) // 60)
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=(
                f"Juda ko‘p noto‘g‘ri urinish! Xavfsizlik sababli kirish vaqtincha cheklandi. "
                f"Iltimos, taxminan {wait_mins} daqiqadan so‘ng qayta urinib ko‘ring."
            ),
            headers={"Retry-After": str(wait_seconds)},
        )

    with db_cursor() as cur:
        cur.execute(
            "SELECT id, username, password_hash, COALESCE(role, 'student') AS role FROM users WHERE username = ?",
            (login_key,),
        )
        row = cur.fetchone()

    if not row or not verify_password(payload.password, row["password_hash"]):
        _record_admin_login_failure(rate_key)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Administrator logini yoki paroli noto‘g‘ri.",
        )

    if row["role"] != "admin":
        _record_admin_login_failure(rate_key)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ushbu sahifa faqat administratorlar uchun mo‘ljallangan.",
        )

    _clear_admin_login_failures(rate_key)
    user_id = int(row["id"])
    token = create_access_token(user_id, row["username"], scope="admin")
    response.set_cookie(
        key=ADMIN_COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=JWT_EXPIRE_DAYS * 86400,
        path="/",
    )
    user = fetch_user_with_profile(user_id)
    return {
        "message": "Administrator paneliga xush kelibsiz!",
        "user": user,
        "redirect_url": "/admin",
    }


@router.get("/me")
def admin_me(user: dict[str, Any] = Depends(get_admin_user)) -> dict[str, Any]:
    return {"user": user}


@router.post("/logout")
def admin_logout(response: Response) -> dict[str, str]:
    response.delete_cookie(key=ADMIN_COOKIE_NAME, path="/")
    return {"message": "Administrator sessiyasi yakunlandi."}


def _normalize_lesson_content(title: str, raw_content: str, book_page: str = "") -> str:
    stripped = raw_content.strip()
    if "<section" in stripped or "<p>" in stripped or "<div" in stripped or "<h3" in stripped:
        return stripped
    paragraphs = [p.strip() for p in stripped.splitlines() if p.strip()]
    parts: list[str] = []
    if book_page.strip():
        parts.append(
            f'<div class="lesson-source-note">📖 Darslik manbasi: <strong>{html.escape(book_page.strip())}</strong></div>'
        )
    parts.append('<section class="lesson-section">')
    parts.append(f"<h3>Mavzu bayoni: {html.escape(title.strip())}</h3>")
    for para in paragraphs:
        parts.append(f"<p>{html.escape(para)}</p>")
    parts.append("</section>")
    return "\n".join(parts)


def _sync_test_question_count(cur: Any, test_id: int) -> int:
    cur.execute("SELECT id FROM questions WHERE test_id = ? ORDER BY order_index, id", (test_id,))
    q_ids = [int(r["id"]) for r in cur.fetchall()]
    for idx, qid in enumerate(q_ids, start=1):
        cur.execute("UPDATE questions SET order_index = ? WHERE id = ?", (idx, qid))
    cur.execute("UPDATE tests SET question_count = ? WHERE id = ?", (len(q_ids), test_id))
    return len(q_ids)


@router.get("/stats")
def get_admin_stats(_: dict[str, Any] = Depends(get_admin_user)) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS cnt FROM users WHERE COALESCE(role, 'student') = 'student'")
        total_students = int(cur.fetchone()["cnt"])

        cur.execute("SELECT COUNT(*) AS cnt FROM subjects WHERE status = 'active'")
        active_subjects = int(cur.fetchone()["cnt"])

        cur.execute("SELECT COUNT(*) AS cnt FROM lessons")
        total_lessons = int(cur.fetchone()["cnt"])

        cur.execute("SELECT COUNT(*) AS cnt FROM test_attempts")
        total_attempts = int(cur.fetchone()["cnt"])

        cur.execute("SELECT COUNT(*) AS cnt FROM questions")
        total_questions = int(cur.fetchone()["cnt"])

    return {
        "total_students": total_students,
        "active_subjects": active_subjects,
        "total_lessons": total_lessons,
        "total_test_attempts": total_attempts,
        "total_questions": total_questions,
        "regions": UZBEKISTAN_REGIONS,
    }


@router.get("/students")
def list_admin_students(
    q: str | None = Query(default=None),
    grade: int | None = Query(default=None, ge=1, le=11),
    region: str | None = Query(default=None),
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    sql = """
        SELECT u.id, u.username, u.phone, u.is_onboarded, u.created_at,
               p.first_name, p.last_name, p.region, p.school, p.birth_date, p.grade_number,
               (SELECT COUNT(*) FROM test_attempts ta WHERE ta.user_id = u.id) AS attempts_count
        FROM users u
        LEFT JOIN profiles p ON p.user_id = u.id
        WHERE COALESCE(u.role, 'student') = 'student'
    """
    params: list[Any] = []

    if grade is not None:
        sql += " AND p.grade_number = ?"
        params.append(grade)

    if region:
        sql += " AND p.region = ?"
        params.append(region.strip())

    if q and q.strip():
        like_q = f"%{q.strip()}%"
        sql += """
            AND (
                u.username LIKE ?
                OR u.phone LIKE ?
                OR COALESCE(p.first_name, '') LIKE ?
                OR COALESCE(p.last_name, '') LIKE ?
                OR (COALESCE(p.first_name, '') || ' ' || COALESCE(p.last_name, '')) LIKE ?
                OR COALESCE(p.school, '') LIKE ?
            )
        """
        params.extend([like_q, like_q, like_q, like_q, like_q, like_q])

    sql += " ORDER BY u.id DESC"

    students_out: list[dict[str, Any]] = []
    with db_cursor() as cur:
        cur.execute(sql, tuple(params))
        rows = cur.fetchall()
        for r in rows:
            uid = int(r["id"])
            g_num = r["grade_number"]
            overall_pct = 0.0
            if g_num is not None:
                dash = compute_grade_dashboard(cur, uid, int(g_num))
                overall_pct = dash["overall_percent"]
            full_name = (
                f"{r['first_name']} {r['last_name']}".strip()
                if r["first_name"] is not None
                else "Profil to‘ldirilmagan"
            )
            students_out.append(
                {
                    "id": uid,
                    "username": r["username"],
                    "phone": r["phone"],
                    "is_onboarded": bool(r["is_onboarded"] and r["first_name"] is not None),
                    "full_name": full_name,
                    "region": r["region"] or "—",
                    "school": r["school"] or "—",
                    "grade_number": g_num,
                    "overall_percent": overall_pct,
                    "attempts_count": int(r["attempts_count"]),
                    "created_at": r["created_at"],
                }
            )

    return {"students": students_out, "count": len(students_out)}


@router.get("/subjects")
def list_admin_subjects(
    grade: int | None = Query(default=None, ge=1, le=11),
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    sql = """
        SELECT s.*,
               (SELECT COUNT(*) FROM chapters c WHERE c.subject_id = s.id) AS chapters_count,
               (SELECT COUNT(*) FROM lessons l WHERE l.subject_id = s.id) AS lessons_count,
               (SELECT COUNT(*) FROM tests t WHERE t.subject_id = s.id) AS tests_count
        FROM subjects s
    """
    params: list[Any] = []
    if grade is not None:
        sql += " WHERE s.grade_number = ?"
        params.append(grade)
    sql += " ORDER BY s.grade_number, CASE WHEN s.status = 'active' THEN 0 ELSE 1 END, s.order_index, s.id"

    with db_cursor() as cur:
        cur.execute(sql, tuple(params))
        subjects = [dict(r) for r in cur.fetchall()]
    return {"subjects": subjects}


@router.patch("/subjects/{subject_id}/status")
def update_subject_status(
    subject_id: int,
    payload: SubjectStatusUpdateRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id, grade_number, name FROM subjects WHERE id = ?", (subject_id,))
        subj = cur.fetchone()
        if not subj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Fan topilmadi.")

        cur.execute("UPDATE subjects SET status = ? WHERE id = ?", (payload.status, subject_id))

        # Sinf holatini ham avtomatik sinxronlash
        grade_num = int(subj["grade_number"])
        cur.execute(
            "SELECT COUNT(*) AS cnt FROM subjects WHERE grade_number = ? AND status = 'active'",
            (grade_num,),
        )
        has_active = int(cur.fetchone()["cnt"]) > 0
        cur.execute(
            "UPDATE grades SET status = ? WHERE grade_number = ?",
            ("active" if has_active else "coming_soon", grade_num),
        )

        cur.execute(
            """
            SELECT s.*,
                   (SELECT COUNT(*) FROM chapters c WHERE c.subject_id = s.id) AS chapters_count,
                   (SELECT COUNT(*) FROM lessons l WHERE l.subject_id = s.id) AS lessons_count,
                   (SELECT COUNT(*) FROM tests t WHERE t.subject_id = s.id) AS tests_count
            FROM subjects s
            WHERE s.id = ?
            """,
            (subject_id,),
        )
        updated = dict(cur.fetchone())

    status_uz = "Faol" if payload.status == "active" else "Tez orada"
    return {
        "message": f"«{updated['name']}» ({updated['grade_number']}-sinf) holati «{status_uz}» ga o‘zgartirildi.",
        "subject": updated,
    }


@router.get("/subjects/{subject_id}/curriculum")
def get_subject_curriculum_admin(
    subject_id: int,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_row = cur.fetchone()
        if not subj_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Fan topilmadi.")

        cur.execute("SELECT * FROM chapters WHERE subject_id = ? ORDER BY order_index, id", (subject_id,))
        ch_rows = cur.fetchall()

        chapters_out: list[dict[str, Any]] = []
        for ch in ch_rows:
            cur.execute(
                """
                SELECT id, chapter_id, subject_id, order_index, title, summary,
                       content_html, book_page, estimated_minutes
                FROM lessons
                WHERE chapter_id = ?
                ORDER BY order_index, id
                """,
                (ch["id"],),
            )
            lessons = [dict(ls) for ls in cur.fetchall()]
            chapters_out.append({**dict(ch), "lessons": lessons})

    return {
        "subject": dict(subj_row),
        "chapters": chapters_out,
    }


@router.post("/subjects/{subject_id}/chapters", status_code=status.HTTP_201_CREATED)
def create_chapter_admin(
    subject_id: int,
    payload: AdminChapterCreateRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id, name, grade_number FROM subjects WHERE id = ?", (subject_id,))
        subj = cur.fetchone()
        if not subj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Fan topilmadi.")

        cur.execute("SELECT COALESCE(MAX(order_index), 0) AS mx FROM chapters WHERE subject_id = ?", (subject_id,))
        next_order = int(cur.fetchone()["mx"]) + 1

        cur.execute(
            """
            INSERT INTO chapters (subject_id, order_index, title, description, page_range)
            VALUES (?, ?, ?, ?, ?)
            """,
            (subject_id, next_order, payload.title.strip(), payload.description.strip(), payload.page_range.strip()),
        )
        chapter_id = int(cur.lastrowid)

        # Bob uchun oraliq nazorat qolipini ham tayyorlab qo‘yish
        cur.execute(
            """
            INSERT INTO tests (
                subject_id, chapter_id, lesson_id, test_type,
                title, description, duration_minutes, passing_percent, question_count, order_index
            )
            VALUES (?, ?, NULL, 'midterm', ?, ?, 15, 70, 0, ?)
            """,
            (
                subject_id,
                chapter_id,
                f"{payload.title.strip()} — Oraliq nazorat testi",
                "Bob yakuni bo‘yicha 15 daqiqalik oraliq nazorat testi.",
                next_order,
            ),
        )

        # Agar fanda Yakuniy nazorat qolipi bo‘lmasa, uni ham yaratish
        cur.execute("SELECT id FROM tests WHERE subject_id = ? AND test_type = 'final' LIMIT 1", (subject_id,))
        if not cur.fetchone():
            cur.execute(
                """
                INSERT INTO tests (
                    subject_id, chapter_id, lesson_id, test_type,
                    title, description, duration_minutes, passing_percent, question_count, order_index
                )
                VALUES (?, NULL, NULL, 'final', ?, ?, 30, 70, 0, 1)
                """,
                (
                    subject_id,
                    f"{subj['grade_number']}-sinf «{subj['name']}» fanidan Yakuniy nazorat testi",
                    "Fan bo‘yicha 30 daqiqalik yakuniy nazorat testi.",
                ),
            )

        cur.execute("SELECT * FROM chapters WHERE id = ?", (chapter_id,))
        chapter = dict(cur.fetchone())

    return {"message": "Yangi bob muvaffaqiyatli qo‘shildi.", "chapter": chapter}


@router.post("/chapters/{chapter_id}/lessons", status_code=status.HTTP_201_CREATED)
def create_lesson_admin(
    chapter_id: int,
    payload: AdminLessonUpsertRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id, subject_id FROM chapters WHERE id = ?", (chapter_id,))
        ch = cur.fetchone()
        if not ch:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bob topilmadi.")

        subject_id = int(ch["subject_id"])
        cur.execute("SELECT COALESCE(MAX(order_index), 0) AS mx FROM lessons WHERE chapter_id = ?", (chapter_id,))
        next_order = int(cur.fetchone()["mx"]) + 1

        formatted_html = _normalize_lesson_content(payload.title, payload.content_html, payload.book_page)
        cur.execute(
            """
            INSERT INTO lessons (
                chapter_id, subject_id, order_index, title, summary,
                content_html, key_rules, examples, book_page, estimated_minutes
            )
            VALUES (?, ?, ?, ?, ?, ?, '[]', '[]', ?, ?)
            """,
            (
                chapter_id,
                subject_id,
                next_order,
                payload.title.strip(),
                payload.summary.strip(),
                formatted_html,
                payload.book_page.strip(),
                payload.estimated_minutes,
            ),
        )
        lesson_id = int(cur.lastrowid)

        # Dars uchun mustahkamlash savollari test qolipini yaratish
        cur.execute(
            """
            INSERT INTO tests (
                subject_id, chapter_id, lesson_id, test_type,
                title, description, duration_minutes, passing_percent, question_count, order_index
            )
            VALUES (?, ?, ?, 'lesson_quiz', ?, ?, 5, 60, 0, ?)
            """,
            (
                subject_id,
                chapter_id,
                lesson_id,
                f"Mustahkamlash savollari: {payload.title.strip()}",
                "Mavzuni mustahkamlash uchun qisqa savollar.",
                next_order,
            ),
        )

        cur.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,))
        created_lesson = dict(cur.fetchone())

    return {"message": "Yangi dars muvaffaqiyatli qo‘shildi.", "lesson": created_lesson}


@router.put("/lessons/{lesson_id}")
def update_lesson_admin(
    lesson_id: int,
    payload: AdminLessonUpsertRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id FROM lessons WHERE id = ?", (lesson_id,))
        if not cur.fetchone():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dars topilmadi.")

        formatted_html = _normalize_lesson_content(payload.title, payload.content_html, payload.book_page)
        cur.execute(
            """
            UPDATE lessons
            SET title = ?,
                summary = ?,
                book_page = ?,
                estimated_minutes = ?,
                content_html = ?
            WHERE id = ?
            """,
            (
                payload.title.strip(),
                payload.summary.strip(),
                payload.book_page.strip(),
                payload.estimated_minutes,
                formatted_html,
                lesson_id,
            ),
        )
        cur.execute(
            "UPDATE tests SET title = ? WHERE lesson_id = ? AND test_type = 'lesson_quiz'",
            (f"Mustahkamlash savollari: {payload.title.strip()}", lesson_id),
        )
        cur.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,))
        updated_lesson = dict(cur.fetchone())

    return {"message": "Dars ma’lumotlari yangilandi.", "lesson": updated_lesson}


@router.get("/tests")
def list_admin_tests(
    subject_id: int = Query(..., ge=1),
    test_type: str | None = Query(default=None),
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    sql = """
        SELECT t.*,
               c.title AS chapter_title,
               l.title AS lesson_title,
               (SELECT COUNT(*) FROM questions q WHERE q.test_id = t.id) AS live_question_count
        FROM tests t
        LEFT JOIN chapters c ON c.id = t.chapter_id
        LEFT JOIN lessons l ON l.id = t.lesson_id
        WHERE t.subject_id = ?
    """
    params: list[Any] = [subject_id]
    if test_type in ("lesson_quiz", "midterm", "final"):
        sql += " AND t.test_type = ?"
        params.append(test_type)

    sql += """
        ORDER BY
            CASE t.test_type
                WHEN 'lesson_quiz' THEN 1
                WHEN 'midterm' THEN 2
                WHEN 'final' THEN 3
                ELSE 4
            END,
            COALESCE(c.order_index, 0),
            t.order_index,
            t.id
    """

    with db_cursor() as cur:
        cur.execute(sql, tuple(params))
        tests = []
        for r in cur.fetchall():
            item = dict(r)
            item["question_count"] = int(item["live_question_count"])
            tests.append(item)

    return {"tests": tests}


@router.get("/tests/{test_id}/questions")
def get_admin_test_questions(
    test_id: int,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT t.*, s.name AS subject_name, s.grade_number,
                   c.title AS chapter_title, l.title AS lesson_title
            FROM tests t
            JOIN subjects s ON s.id = t.subject_id
            LEFT JOIN chapters c ON c.id = t.chapter_id
            LEFT JOIN lessons l ON l.id = t.lesson_id
            WHERE t.id = ?
            """,
            (test_id,),
        )
        test_row = cur.fetchone()
        if not test_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Test topilmadi.")

        cur.execute(
            "SELECT * FROM questions WHERE test_id = ? ORDER BY order_index, id",
            (test_id,),
        )
        questions = [
            {
                "id": q["id"],
                "test_id": q["test_id"],
                "order_index": q["order_index"],
                "question_text": q["question_text"],
                "options": json.loads(q["options_json"]),
                "correct_index": q["correct_index"],
                "explanation": q["explanation"],
            }
            for q in cur.fetchall()
        ]

    return {
        "test": dict(test_row),
        "questions": questions,
    }


@router.post("/tests/{test_id}/questions", status_code=status.HTTP_201_CREATED)
def create_admin_question(
    test_id: int,
    payload: AdminQuestionUpsertRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id FROM tests WHERE id = ?", (test_id,))
        if not cur.fetchone():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Test topilmadi.")

        cur.execute("SELECT COALESCE(MAX(order_index), 0) AS mx FROM questions WHERE test_id = ?", (test_id,))
        next_order = int(cur.fetchone()["mx"]) + 1

        cur.execute(
            """
            INSERT INTO questions (test_id, order_index, question_text, options_json, correct_index, explanation)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                test_id,
                next_order,
                payload.question_text.strip(),
                json.dumps(payload.options, ensure_ascii=False),
                payload.correct_index,
                payload.explanation.strip(),
            ),
        )
        q_id = int(cur.lastrowid)
        new_count = _sync_test_question_count(cur, test_id)

        cur.execute("SELECT * FROM questions WHERE id = ?", (q_id,))
        q_row = cur.fetchone()

    return {
        "message": "Yangi savol muvaffaqiyatli qo‘shildi.",
        "question_count": new_count,
        "question": {
            "id": q_row["id"],
            "test_id": q_row["test_id"],
            "order_index": q_row["order_index"],
            "question_text": q_row["question_text"],
            "options": json.loads(q_row["options_json"]),
            "correct_index": q_row["correct_index"],
            "explanation": q_row["explanation"],
        },
    }


@router.put("/questions/{question_id}")
def update_admin_question(
    question_id: int,
    payload: AdminQuestionUpsertRequest,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id, test_id FROM questions WHERE id = ?", (question_id,))
        existing = cur.fetchone()
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Savol topilmadi.")

        cur.execute(
            """
            UPDATE questions
            SET question_text = ?,
                options_json = ?,
                correct_index = ?,
                explanation = ?
            WHERE id = ?
            """,
            (
                payload.question_text.strip(),
                json.dumps(payload.options, ensure_ascii=False),
                payload.correct_index,
                payload.explanation.strip(),
                question_id,
            ),
        )
        cur.execute("SELECT * FROM questions WHERE id = ?", (question_id,))
        q_row = cur.fetchone()

    return {
        "message": "Savol muvaffaqiyatli tahrirlandi.",
        "question": {
            "id": q_row["id"],
            "test_id": q_row["test_id"],
            "order_index": q_row["order_index"],
            "question_text": q_row["question_text"],
            "options": json.loads(q_row["options_json"]),
            "correct_index": q_row["correct_index"],
            "explanation": q_row["explanation"],
        },
    }


@router.delete("/questions/{question_id}")
def delete_admin_question(
    question_id: int,
    _: dict[str, Any] = Depends(get_admin_user),
) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute("SELECT id, test_id FROM questions WHERE id = ?", (question_id,))
        existing = cur.fetchone()
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Savol topilmadi.")

        test_id = int(existing["test_id"])
        cur.execute("DELETE FROM questions WHERE id = ?", (question_id,))
        new_count = _sync_test_question_count(cur, test_id)

    return {
        "message": "Savol o‘chirildi.",
        "question_count": new_count,
    }
