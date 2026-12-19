"""
O‘quv jarayoni routeri:
- O‘quvchi kabineti (Dashboard) va 1–11-sinflar
- Fanlar, boblar va darslar
- Mavzu yakunidagi mustahkamlash savollari
- Oraliq nazorat (15 daqiqa, 70%) va Yakuniy nazorat (30 daqiqa, 70%)
- Natijalar tarixi va xatolar tahlili
"""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import FileResponse

from backend.auth import get_onboarded_user
from backend.database import BASE_DIR, db_cursor
from backend.progress import compute_grade_dashboard, compute_subject_progress
from backend.schemas import QuizSubmitRequest, TestSubmitRequest

router = APIRouter(prefix="/api", tags=["O‘quv jarayoni"])


@router.get("/grades")
def list_grades(user: dict[str, Any] = Depends(get_onboarded_user)) -> dict[str, Any]:
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT g.grade_number, g.title, g.status, g.description,
                   SUM(CASE WHEN s.status = 'active' THEN 1 ELSE 0 END) AS active_count,
                   SUM(CASE WHEN s.status = 'coming_soon' THEN 1 ELSE 0 END) AS coming_soon_count
            FROM grades g
            LEFT JOIN subjects s ON s.grade_number = g.grade_number
            GROUP BY g.id
            ORDER BY g.grade_number
            """
        )
        grades = [dict(r) for r in cur.fetchall()]
    return {
        "current_grade": user["profile"]["grade_number"],
        "grades": grades,
    }


@router.get("/dashboard")
def get_dashboard(
    grade: int | None = Query(default=None, ge=1, le=11),
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    registered_grade = int(user["profile"]["grade_number"])
    target_grade = grade if grade is not None else registered_grade

    with db_cursor() as cur:
        dashboard_data = compute_grade_dashboard(cur, user_id, target_grade)
        registered_grade_data = (
            dashboard_data
            if target_grade == registered_grade
            else compute_grade_dashboard(cur, user_id, registered_grade)
        )

    return {
        "user": user,
        "registered_grade": registered_grade,
        "registered_grade_overall_percent": registered_grade_data["overall_percent"],
        "viewing_grade": target_grade,
        **dashboard_data,
    }


@router.get("/subjects/{subject_id}")
def get_subject_detail(
    subject_id: int,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_row = cur.fetchone()
        if not subj_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Fan topilmadi.")

        subject_info = compute_subject_progress(cur, user_id, subj_row)

        if subj_row["status"] != "active":
            return {
                "subject": subject_info,
                "is_coming_soon": True,
                "coming_soon_message": (
                    f"{subj_row['grade_number']}-sinf «{subj_row['name']}» fani darsliklari va "
                    "nazorat testlari hozirda tayyorlanmoqda. Tez orada platformaga qo‘shiladi!"
                ),
                "chapters": [],
                "final_test": None,
            }

        cur.execute(
            "SELECT * FROM chapters WHERE subject_id = ? ORDER BY order_index, id",
            (subject_id,),
        )
        chapter_rows = cur.fetchall()

        cur.execute(
            """
            SELECT lesson_id, is_read, quiz_passed, quiz_score_percent, is_completed, completed_at
            FROM lesson_progress
            WHERE user_id = ? AND subject_id = ?
            """,
            (user_id, subject_id),
        )
        progress_map = {int(r["lesson_id"]): dict(r) for r in cur.fetchall()}

        chapters_out: list[dict[str, Any]] = []
        for ch in chapter_rows:
            ch_id = int(ch["id"])
            cur.execute(
                """
                SELECT id, chapter_id, subject_id, order_index, title, summary, book_page, estimated_minutes
                FROM lessons
                WHERE chapter_id = ?
                ORDER BY order_index, id
                """,
                (ch_id,),
            )
            lesson_rows = cur.fetchall()
            lessons_out: list[dict[str, Any]] = []
            ch_completed_count = 0
            for ls in lesson_rows:
                prog = progress_map.get(int(ls["id"]), {})
                is_comp = bool(prog.get("is_completed", 0))
                if is_comp:
                    ch_completed_count += 1
                lessons_out.append(
                    {
                        **dict(ls),
                        "is_read": bool(prog.get("is_read", 0)),
                        "quiz_passed": bool(prog.get("quiz_passed", 0)),
                        "quiz_score_percent": round(float(prog.get("quiz_score_percent", 0.0)), 1),
                        "is_completed": is_comp,
                    }
                )

            cur.execute(
                """
                SELECT id, title, description, duration_minutes, passing_percent, question_count
                FROM tests
                WHERE chapter_id = ? AND test_type = 'midterm'
                ORDER BY order_index, id
                LIMIT 1
                """,
                (ch_id,),
            )
            mid_row = cur.fetchone()
            midterm_out = None
            if mid_row:
                cur.execute(
                    """
                    SELECT COUNT(*) AS cnt, MAX(score_percent) AS best_score, MAX(passed) AS is_passed
                    FROM test_attempts
                    WHERE user_id = ? AND test_id = ?
                    """,
                    (user_id, mid_row["id"]),
                )
                att = cur.fetchone()
                mid_unlocked = len(lessons_out) > 0 and ch_completed_count >= len(lessons_out)
                midterm_out = {
                    **dict(mid_row),
                    "test_type": "midterm",
                    "unlocked": mid_unlocked,
                    "lock_reason": (
                        ""
                        if mid_unlocked
                        else f"Ushbu bobdagi barcha darslarni yakunlang ({ch_completed_count}/{len(lessons_out)} bajarilgan)."
                    ),
                    "attempts_count": int(att["cnt"]) if att else 0,
                    "best_score": round(float(att["best_score"]), 1) if att and att["best_score"] is not None else None,
                    "is_passed": bool(att["is_passed"]) if att and att["is_passed"] is not None else False,
                }

            chapters_out.append(
                {
                    **dict(ch),
                    "total_lessons": len(lessons_out),
                    "completed_lessons": ch_completed_count,
                    "lessons": lessons_out,
                    "midterm_test": midterm_out,
                }
            )

        cur.execute(
            """
            SELECT id, title, description, duration_minutes, passing_percent, question_count
            FROM tests
            WHERE subject_id = ? AND test_type = 'final'
            ORDER BY id
            LIMIT 1
            """,
            (subject_id,),
        )
        final_row = cur.fetchone()
        final_out = None
        if final_row:
            cur.execute(
                """
                SELECT COUNT(*) AS cnt, MAX(score_percent) AS best_score, MAX(passed) AS is_passed
                FROM test_attempts
                WHERE user_id = ? AND test_id = ?
                """,
                (user_id, final_row["id"]),
            )
            f_att = cur.fetchone()
            final_unlocked = subject_info["final_unlocked"]
            final_out = {
                **dict(final_row),
                "test_type": "final",
                "unlocked": final_unlocked,
                "lock_reason": (
                    ""
                    if final_unlocked
                    else (
                        "Yakuniy nazorat testi fanning barcha darslari "
                        f"({subject_info['completed_lessons']}/{subject_info['total_lessons']}) va "
                        f"barcha oraliq nazoratlari ({subject_info['passed_midterms']}/{subject_info['total_midterms']}) "
                        "muvaffaqiyatli topshirilgandan so‘ng ochiladi."
                    )
                ),
                "attempts_count": int(f_att["cnt"]) if f_att else 0,
                "best_score": round(float(f_att["best_score"]), 1) if f_att and f_att["best_score"] is not None else None,
                "is_passed": bool(f_att["is_passed"]) if f_att and f_att["is_passed"] is not None else False,
            }

    return {
        "subject": subject_info,
        "is_coming_soon": False,
        "chapters": chapters_out,
        "final_test": final_out,
    }


@router.get("/subjects/{subject_id}/pdf")
def download_or_view_subject_pdf(
    subject_id: int,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> FileResponse:
    with db_cursor() as cur:
        cur.execute("SELECT name, grade_number, pdf_source, status FROM subjects WHERE id = ?", (subject_id,))
        row = cur.fetchone()
    if not row or row["status"] != "active" or not row["pdf_source"]:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="PDF darslik topilmadi.")
    pdf_path = (BASE_DIR / row["pdf_source"]).resolve()
    if not pdf_path.exists() or BASE_DIR not in pdf_path.parents:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="PDF fayl diskda topilmadi.")
    return FileResponse(path=str(pdf_path), media_type="application/pdf")


@router.get("/lessons/{lesson_id}")
def get_lesson_detail(
    lesson_id: int,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT l.*, c.title AS chapter_title, c.order_index AS chapter_order,
                   s.name AS subject_name, s.grade_number, s.status AS subject_status
            FROM lessons l
            JOIN chapters c ON c.id = l.chapter_id
            JOIN subjects s ON s.id = l.subject_id
            WHERE l.id = ?
            """,
            (lesson_id,),
        )
        row = cur.fetchone()
        if not row or row["subject_status"] != "active":
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dars topilmadi.")

        subject_id = int(row["subject_id"])
        chapter_id = int(row["chapter_id"])

        # Mark lesson as read
        cur.execute(
            """
            INSERT INTO lesson_progress (user_id, subject_id, lesson_id, is_read)
            VALUES (?, ?, ?, 1)
            ON CONFLICT(user_id, lesson_id) DO UPDATE SET is_read = 1
            """,
            (user_id, subject_id, lesson_id),
        )

        cur.execute(
            """
            SELECT is_read, quiz_passed, quiz_score_percent, is_completed, completed_at
            FROM lesson_progress
            WHERE user_id = ? AND lesson_id = ?
            """,
            (user_id, lesson_id),
        )
        prog_row = cur.fetchone()

        # Fetch all lessons in subject in curriculum order for prev/next navigation
        cur.execute(
            """
            SELECT l.id, l.title, l.chapter_id
            FROM lessons l
            JOIN chapters c ON c.id = l.chapter_id
            WHERE l.subject_id = ?
            ORDER BY c.order_index, l.order_index, l.id
            """,
            (subject_id,),
        )
        ordered_lessons = [dict(r) for r in cur.fetchall()]
        idx = next((i for i, item in enumerate(ordered_lessons) if item["id"] == lesson_id), 0)
        prev_ls = ordered_lessons[idx - 1] if idx > 0 else None
        next_ls = ordered_lessons[idx + 1] if idx + 1 < len(ordered_lessons) else None

        cur.execute(
            "SELECT id, title FROM tests WHERE chapter_id = ? AND test_type = 'midterm' LIMIT 1",
            (chapter_id,),
        )
        ch_midterm = cur.fetchone()

        # Lesson consolidation quiz
        cur.execute(
            "SELECT id, title, description, passing_percent FROM tests WHERE lesson_id = ? AND test_type = 'lesson_quiz' LIMIT 1",
            (lesson_id,),
        )
        quiz_row = cur.fetchone()
        quiz_out = None
        if quiz_row:
            cur.execute(
                """
                SELECT id, order_index, question_text, options_json
                FROM questions
                WHERE test_id = ?
                ORDER BY order_index, id
                """,
                (quiz_row["id"],),
            )
            q_rows = cur.fetchall()
            quiz_out = {
                "id": quiz_row["id"],
                "title": quiz_row["title"],
                "description": quiz_row["description"],
                "passing_percent": quiz_row["passing_percent"],
                "questions": [
                    {
                        "id": q["id"],
                        "order_index": q["order_index"],
                        "question_text": q["question_text"],
                        "options": json.loads(q["options_json"]),
                    }
                    for q in q_rows
                ],
            }

        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_progress = compute_subject_progress(cur, user_id, cur.fetchone())

    return {
        "lesson": {
            "id": row["id"],
            "chapter_id": chapter_id,
            "subject_id": subject_id,
            "order_index": row["order_index"],
            "title": row["title"],
            "summary": row["summary"],
            "content_html": row["content_html"],
            "key_rules": json.loads(row["key_rules"] or "[]"),
            "examples": json.loads(row["examples"] or "[]"),
            "book_page": row["book_page"],
            "estimated_minutes": row["estimated_minutes"],
        },
        "chapter": {
            "id": chapter_id,
            "title": row["chapter_title"],
            "order_index": row["chapter_order"],
            "midterm_test_id": ch_midterm["id"] if ch_midterm else None,
            "midterm_title": ch_midterm["title"] if ch_midterm else None,
        },
        "subject": {
            "id": subject_id,
            "name": row["subject_name"],
            "grade_number": row["grade_number"],
            "mastery_percent": subj_progress["mastery_percent"],
            "completed_lessons": subj_progress["completed_lessons"],
            "total_lessons": subj_progress["total_lessons"],
        },
        "progress": {
            "is_read": bool(prog_row["is_read"]) if prog_row else True,
            "quiz_passed": bool(prog_row["quiz_passed"]) if prog_row else False,
            "quiz_score_percent": round(float(prog_row["quiz_score_percent"]), 1) if prog_row else 0.0,
            "is_completed": bool(prog_row["is_completed"]) if prog_row else False,
        },
        "navigation": {
            "prev_lesson": prev_ls,
            "next_lesson": next_ls,
            "lesson_position": idx + 1,
            "total_subject_lessons": len(ordered_lessons),
        },
        "quiz": quiz_out,
    }


@router.post("/lessons/{lesson_id}/quiz")
def submit_lesson_quiz(
    lesson_id: int,
    payload: QuizSubmitRequest,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute("SELECT id, subject_id, chapter_id, title FROM lessons WHERE id = ?", (lesson_id,))
        lesson_row = cur.fetchone()
        if not lesson_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dars topilmadi.")

        subject_id = int(lesson_row["subject_id"])
        chapter_id = int(lesson_row["chapter_id"])

        cur.execute(
            "SELECT id, passing_percent FROM tests WHERE lesson_id = ? AND test_type = 'lesson_quiz' LIMIT 1",
            (lesson_id,),
        )
        quiz_row = cur.fetchone()
        if not quiz_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mavzu savollari topilmadi.")

        cur.execute(
            "SELECT id, order_index, question_text, options_json, correct_index, explanation FROM questions WHERE test_id = ? ORDER BY order_index, id",
            (quiz_row["id"],),
        )
        questions = cur.fetchall()
        if not questions:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Savollar mavjud emas.")

        correct_count = 0
        review: list[dict[str, Any]] = []
        for q in questions:
            q_id_str = str(q["id"])
            selected = payload.answers.get(q_id_str)
            is_correct = selected is not None and int(selected) == int(q["correct_index"])
            if is_correct:
                correct_count += 1
            review.append(
                {
                    "question_id": q["id"],
                    "order_index": q["order_index"],
                    "question_text": q["question_text"],
                    "options": json.loads(q["options_json"]),
                    "selected_index": selected,
                    "correct_index": q["correct_index"],
                    "is_correct": is_correct,
                    "explanation": q["explanation"],
                }
            )

        total_q = len(questions)
        score_percent = round((correct_count / total_q) * 100.0, 1)
        passing_percent = int(quiz_row["passing_percent"])
        passed = score_percent >= passing_percent

        cur.execute(
            "SELECT quiz_passed, quiz_score_percent, is_completed FROM lesson_progress WHERE user_id = ? AND lesson_id = ?",
            (user_id, lesson_id),
        )
        existing = cur.fetchone()
        best_score = max(score_percent, float(existing["quiz_score_percent"])) if existing else score_percent
        now_passed = 1 if (passed or (existing and existing["quiz_passed"])) else 0
        now_completed = 1 if now_passed else 0

        cur.execute(
            """
            INSERT INTO lesson_progress (
                user_id, subject_id, lesson_id, is_read, quiz_passed, quiz_score_percent, is_completed, completed_at
            )
            VALUES (?, ?, ?, 1, ?, ?, ?, CASE WHEN ? = 1 THEN datetime('now') ELSE NULL END)
            ON CONFLICT(user_id, lesson_id) DO UPDATE SET
                is_read = 1,
                quiz_passed = excluded.quiz_passed,
                quiz_score_percent = excluded.quiz_score_percent,
                is_completed = excluded.is_completed,
                completed_at = COALESCE(lesson_progress.completed_at, excluded.completed_at)
            """,
            (user_id, subject_id, lesson_id, now_passed, best_score, now_completed, now_completed),
        )

        # Check if chapter midterm is now unlocked
        cur.execute("SELECT COUNT(*) AS cnt FROM lessons WHERE chapter_id = ?", (chapter_id,))
        ch_total = int(cur.fetchone()["cnt"])
        cur.execute(
            """
            SELECT COUNT(*) AS cnt
            FROM lesson_progress lp
            JOIN lessons l ON l.id = lp.lesson_id
            WHERE lp.user_id = ? AND l.chapter_id = ? AND lp.is_completed = 1
            """,
            (user_id, chapter_id),
        )
        ch_done = int(cur.fetchone()["cnt"])
        cur.execute("SELECT id, title FROM tests WHERE chapter_id = ? AND test_type = 'midterm' LIMIT 1", (chapter_id,))
        mid_row = cur.fetchone()

        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_row = cur.fetchone()
        subj_progress = compute_subject_progress(cur, user_id, subj_row)
        grade_dash = compute_grade_dashboard(cur, user_id, int(subj_row["grade_number"]))

    return {
        "passed": passed,
        "lesson_completed": bool(now_completed),
        "total_questions": total_q,
        "correct_answers": correct_count,
        "wrong_answers": total_q - correct_count,
        "score_percent": score_percent,
        "passing_percent": passing_percent,
        "chapter_midterm_unlocked": bool(mid_row and ch_total > 0 and ch_done >= ch_total),
        "chapter_midterm_id": mid_row["id"] if mid_row else None,
        "chapter_midterm_title": mid_row["title"] if mid_row else None,
        "subject_mastery_percent": subj_progress["mastery_percent"],
        "grade_overall_percent": grade_dash["overall_percent"],
        "review": review,
    }


def _check_test_unlocked(cur: Any, user_id: int, test_row: Any) -> tuple[bool, str]:
    test_type = test_row["test_type"]
    subject_id = int(test_row["subject_id"])
    if test_type == "midterm":
        chapter_id = int(test_row["chapter_id"])
        cur.execute("SELECT COUNT(*) AS cnt FROM lessons WHERE chapter_id = ?", (chapter_id,))
        total_ls = int(cur.fetchone()["cnt"])
        cur.execute(
            """
            SELECT COUNT(*) AS cnt
            FROM lesson_progress lp
            JOIN lessons l ON l.id = lp.lesson_id
            WHERE lp.user_id = ? AND l.chapter_id = ? AND lp.is_completed = 1
            """,
            (user_id, chapter_id),
        )
        done_ls = int(cur.fetchone()["cnt"])
        if total_ls > 0 and done_ls < total_ls:
            return (
                False,
                f"Oraliq nazoratni boshlash uchun avval ushbu bobdagi barcha mavzularni yakunlang ({done_ls}/{total_ls} bajarilgan).",
            )
        return True, ""

    if test_type == "final":
        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_prog = compute_subject_progress(cur, user_id, cur.fetchone())
        if not subj_prog["final_unlocked"]:
            return (
                False,
                (
                    "Yakuniy nazorat testi fanning barcha darslari "
                    f"({subj_prog['completed_lessons']}/{subj_prog['total_lessons']}) va "
                    f"oraliq nazoratlari ({subj_prog['passed_midterms']}/{subj_prog['total_midterms']}) "
                    "muvaffaqiyatli tugatilgandan so‘ng ochiladi."
                ),
            )
        return True, ""

    return True, ""


@router.get("/tests/{test_id}")
def get_test_for_taking(
    test_id: int,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT t.*, s.name AS subject_name, s.grade_number, s.status AS subject_status,
                   c.title AS chapter_title
            FROM tests t
            JOIN subjects s ON s.id = t.subject_id
            LEFT JOIN chapters c ON c.id = t.chapter_id
            WHERE t.id = ? AND t.test_type IN ('midterm', 'final')
            """,
            (test_id,),
        )
        test_row = cur.fetchone()
        if not test_row or test_row["subject_status"] != "active":
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nazorat testi topilmadi.")

        unlocked, reason = _check_test_unlocked(cur, user_id, test_row)
        if not unlocked:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=reason)

        cur.execute(
            """
            SELECT id, order_index, question_text, options_json
            FROM questions
            WHERE test_id = ?
            ORDER BY order_index, id
            """,
            (test_id,),
        )
        q_rows = cur.fetchall()

    return {
        "test": {
            "id": test_row["id"],
            "subject_id": test_row["subject_id"],
            "subject_name": test_row["subject_name"],
            "grade_number": test_row["grade_number"],
            "chapter_id": test_row["chapter_id"],
            "chapter_title": test_row["chapter_title"],
            "test_type": test_row["test_type"],
            "title": test_row["title"],
            "description": test_row["description"],
            "duration_minutes": test_row["duration_minutes"],
            "passing_percent": test_row["passing_percent"],
            "question_count": len(q_rows),
        },
        "questions": [
            {
                "id": q["id"],
                "order_index": q["order_index"],
                "question_text": q["question_text"],
                "options": json.loads(q["options_json"]),
            }
            for q in q_rows
        ],
    }


@router.post("/tests/{test_id}/submit")
def submit_exam_test(
    test_id: int,
    payload: TestSubmitRequest,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT t.*, s.name AS subject_name, s.grade_number, s.status AS subject_status,
                   c.title AS chapter_title
            FROM tests t
            JOIN subjects s ON s.id = t.subject_id
            LEFT JOIN chapters c ON c.id = t.chapter_id
            WHERE t.id = ? AND t.test_type IN ('midterm', 'final')
            """,
            (test_id,),
        )
        test_row = cur.fetchone()
        if not test_row or test_row["subject_status"] != "active":
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nazorat testi topilmadi.")

        unlocked, reason = _check_test_unlocked(cur, user_id, test_row)
        if not unlocked:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=reason)

        cur.execute(
            """
            SELECT id, order_index, question_text, options_json, correct_index, explanation
            FROM questions
            WHERE test_id = ?
            ORDER BY order_index, id
            """,
            (test_id,),
        )
        questions = cur.fetchall()
        if not questions:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Test savollari topilmadi.")

        correct_count = 0
        review_items: list[dict[str, Any]] = []
        stored_answers: list[dict[str, Any]] = []

        for q in questions:
            q_id_str = str(q["id"])
            selected = payload.answers.get(q_id_str)
            selected_int = int(selected) if selected is not None else None
            correct_idx = int(q["correct_index"])
            is_correct = selected_int is not None and selected_int == correct_idx
            if is_correct:
                correct_count += 1

            opts = json.loads(q["options_json"])
            item = {
                "question_id": q["id"],
                "order_index": q["order_index"],
                "question_text": q["question_text"],
                "options": opts,
                "selected_index": selected_int,
                "correct_index": correct_idx,
                "is_correct": is_correct,
                "explanation": q["explanation"],
            }
            review_items.append(item)
            stored_answers.append(
                {
                    "question_id": q["id"],
                    "selected_index": selected_int,
                    "correct_index": correct_idx,
                    "is_correct": is_correct,
                }
            )

        total_q = len(questions)
        wrong_count = total_q - correct_count
        score_percent = round((correct_count / total_q) * 100.0, 1)
        passing_percent = int(test_row["passing_percent"])
        passed = 1 if score_percent >= passing_percent else 0

        subject_id = int(test_row["subject_id"])
        cur.execute(
            """
            INSERT INTO test_attempts (
                user_id, subject_id, test_id, test_type,
                total_questions, correct_answers, wrong_answers,
                score_percent, passed, time_spent_seconds, answers_json
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                subject_id,
                test_id,
                test_row["test_type"],
                total_q,
                correct_count,
                wrong_count,
                score_percent,
                passed,
                payload.time_spent_seconds,
                json.dumps(stored_answers, ensure_ascii=False),
            ),
        )
        attempt_id = int(cur.lastrowid)

        cur.execute("SELECT * FROM subjects WHERE id = ?", (subject_id,))
        subj_prog = compute_subject_progress(cur, user_id, cur.fetchone())
        grade_dash = compute_grade_dashboard(cur, user_id, int(test_row["grade_number"]))

    return {
        "attempt_id": attempt_id,
        "test": {
            "id": test_row["id"],
            "title": test_row["title"],
            "test_type": test_row["test_type"],
            "subject_id": subject_id,
            "subject_name": test_row["subject_name"],
            "grade_number": test_row["grade_number"],
            "chapter_title": test_row["chapter_title"],
            "passing_percent": passing_percent,
        },
        "total_questions": total_q,
        "correct_answers": correct_count,
        "wrong_answers": wrong_count,
        "score_percent": score_percent,
        "passed": bool(passed),
        "time_spent_seconds": payload.time_spent_seconds,
        "subject_mastery_percent": subj_prog["mastery_percent"],
        "final_unlocked": subj_prog["final_unlocked"],
        "grade_overall_percent": grade_dash["overall_percent"],
        "review": review_items,
    }


@router.get("/results")
def get_my_results(user: dict[str, Any] = Depends(get_onboarded_user)) -> dict[str, Any]:
    user_id = int(user["id"])
    grade_num = int(user["profile"]["grade_number"])
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT ta.id, ta.subject_id, ta.test_id, ta.test_type,
                   ta.total_questions, ta.correct_answers, ta.wrong_answers,
                   ta.score_percent, ta.passed, ta.time_spent_seconds, ta.created_at,
                   t.title AS test_title, t.passing_percent,
                   s.name AS subject_name, s.grade_number, s.color AS subject_color,
                   c.title AS chapter_title
            FROM test_attempts ta
            JOIN tests t ON t.id = ta.test_id
            JOIN subjects s ON s.id = ta.subject_id
            LEFT JOIN chapters c ON c.id = t.chapter_id
            WHERE ta.user_id = ?
            ORDER BY ta.id DESC
            """,
            (user_id,),
        )
        attempts = [
            {
                **dict(r),
                "passed": bool(r["passed"]),
                "score_percent": round(float(r["score_percent"]), 1),
            }
            for r in cur.fetchall()
        ]
        grade_dash = compute_grade_dashboard(cur, user_id, grade_num)

    total_attempts = len(attempts)
    passed_attempts = sum(1 for a in attempts if a["passed"])
    avg_score = round(sum(a["score_percent"] for a in attempts) / total_attempts, 1) if total_attempts else 0.0

    return {
        "summary": {
            "total_attempts": total_attempts,
            "passed_attempts": passed_attempts,
            "average_score_percent": avg_score,
            "current_grade": grade_num,
            "grade_overall_percent": grade_dash["overall_percent"],
        },
        "subject_progress": grade_dash["active_subjects"],
        "attempts": attempts,
    }


@router.get("/results/{attempt_id}")
def get_attempt_detail(
    attempt_id: int,
    user: dict[str, Any] = Depends(get_onboarded_user),
) -> dict[str, Any]:
    user_id = int(user["id"])
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT ta.*, t.title AS test_title, t.passing_percent,
                   s.name AS subject_name, s.grade_number,
                   c.title AS chapter_title
            FROM test_attempts ta
            JOIN tests t ON t.id = ta.test_id
            JOIN subjects s ON s.id = ta.subject_id
            LEFT JOIN chapters c ON c.id = t.chapter_id
            WHERE ta.id = ? AND ta.user_id = ?
            """,
            (attempt_id, user_id),
        )
        att = cur.fetchone()
        if not att:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Test natijasi topilmadi.")

        saved_map = {
            int(item["question_id"]): item.get("selected_index")
            for item in json.loads(att["answers_json"] or "[]")
        }

        cur.execute(
            """
            SELECT id, order_index, question_text, options_json, correct_index, explanation
            FROM questions
            WHERE test_id = ?
            ORDER BY order_index, id
            """,
            (att["test_id"],),
        )
        q_rows = cur.fetchall()

    review = []
    for q in q_rows:
        sel = saved_map.get(int(q["id"]))
        corr = int(q["correct_index"])
        review.append(
            {
                "question_id": q["id"],
                "order_index": q["order_index"],
                "question_text": q["question_text"],
                "options": json.loads(q["options_json"]),
                "selected_index": sel,
                "correct_index": corr,
                "is_correct": sel is not None and int(sel) == corr,
                "explanation": q["explanation"],
            }
        )

    return {
        "attempt": {
            "id": att["id"],
            "test_id": att["test_id"],
            "test_title": att["test_title"],
            "test_type": att["test_type"],
            "subject_id": att["subject_id"],
            "subject_name": att["subject_name"],
            "grade_number": att["grade_number"],
            "chapter_title": att["chapter_title"],
            "total_questions": att["total_questions"],
            "correct_answers": att["correct_answers"],
            "wrong_answers": att["wrong_answers"],
            "score_percent": round(float(att["score_percent"]), 1),
            "passing_percent": att["passing_percent"],
            "passed": bool(att["passed"]),
            "time_spent_seconds": att["time_spent_seconds"],
            "created_at": att["created_at"],
        },
        "review": review,
    }
