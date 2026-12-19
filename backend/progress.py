"""
O‘zlashtirish foizlarini hisoblash xizmati.

Qoida:
- Mavzularni tugatish (o‘qish + qisqa test): 50%
- Oraliq nazorat testlaridan o‘tish: 25%
- Yakuniy nazorat testidan o‘tish: 25%
- Umumiy sinf o‘zlashtirish foizi = faqat o‘sha sinfdagi faol (active) fanlar foizlarining o‘rtacha qiymati.
  ("Tez orada" fanlar umumiy foiz hisobiga qo‘shilmaydi!)
"""

from __future__ import annotations

import sqlite3
from typing import Any


def compute_subject_progress(cur: sqlite3.Cursor, user_id: int, subject_row: sqlite3.Row | dict[str, Any]) -> dict[str, Any]:
    subj = dict(subject_row)
    subject_id = subj["id"]

    if subj["status"] != "active":
        return {
            **subj,
            "total_lessons": 0,
            "completed_lessons": 0,
            "total_midterms": 0,
            "passed_midterms": 0,
            "has_final": False,
            "final_unlocked": False,
            "final_passed": False,
            "final_best_score": None,
            "lesson_share_percent": 0.0,
            "midterm_share_percent": 0.0,
            "final_share_percent": 0.0,
            "mastery_percent": 0.0,
            "exam_status_label": "Tez orada",
        }

    cur.execute("SELECT COUNT(*) AS cnt FROM lessons WHERE subject_id = ?", (subject_id,))
    total_lessons = int(cur.fetchone()["cnt"])

    cur.execute(
        """
        SELECT COUNT(*) AS cnt
        FROM lesson_progress
        WHERE user_id = ? AND subject_id = ? AND is_completed = 1
        """,
        (user_id, subject_id),
    )
    completed_lessons = int(cur.fetchone()["cnt"])
    if total_lessons > 0:
        completed_lessons = min(completed_lessons, total_lessons)

    cur.execute(
        """
        SELECT id, chapter_id, title, duration_minutes, passing_percent, question_count
        FROM tests
        WHERE subject_id = ? AND test_type = 'midterm'
        ORDER BY order_index, id
        """,
        (subject_id,),
    )
    midterm_rows = cur.fetchall()
    total_midterms = len(midterm_rows)
    passed_midterms = 0
    for m in midterm_rows:
        cur.execute(
            """
            SELECT MAX(passed) AS is_passed
            FROM test_attempts
            WHERE user_id = ? AND test_id = ?
            """,
            (user_id, m["id"]),
        )
        attempt_row = cur.fetchone()
        if attempt_row and attempt_row["is_passed"]:
            passed_midterms += 1

    cur.execute(
        """
        SELECT id, title, duration_minutes, passing_percent, question_count
        FROM tests
        WHERE subject_id = ? AND test_type = 'final'
        ORDER BY id
        LIMIT 1
        """,
        (subject_id,),
    )
    final_row = cur.fetchone()
    has_final = final_row is not None
    final_passed = False
    final_best_score = None
    final_test_id = final_row["id"] if final_row else None

    if final_row:
        cur.execute(
            """
            SELECT MAX(passed) AS is_passed, MAX(score_percent) AS best_score
            FROM test_attempts
            WHERE user_id = ? AND test_id = ?
            """,
            (user_id, final_row["id"]),
        )
        f_att = cur.fetchone()
        if f_att and f_att["best_score"] is not None:
            final_best_score = round(float(f_att["best_score"]), 1)
            final_passed = bool(f_att["is_passed"])

    all_lessons_done = total_lessons > 0 and completed_lessons >= total_lessons
    all_midterms_done = total_midterms > 0 and passed_midterms >= total_midterms
    final_unlocked = bool(has_final and all_lessons_done and all_midterms_done)

    lesson_share = (completed_lessons / total_lessons) * 50.0 if total_lessons > 0 else 0.0
    midterm_share = (passed_midterms / total_midterms) * 25.0 if total_midterms > 0 else 0.0
    final_share = 25.0 if final_passed else 0.0

    mastery_percent = round(lesson_share + midterm_share + final_share, 1)

    if final_passed:
        exam_status_label = "Yakuniy nazorat topshirilgan"
    elif final_unlocked:
        exam_status_label = "Yakuniy nazorat ochiq"
    elif passed_midterms > 0:
        exam_status_label = f"Oraliq: {passed_midterms}/{total_midterms} topshirilgan"
    else:
        exam_status_label = f"Oraliq: 0/{total_midterms} • Yakuniy qulflangan"

    return {
        **subj,
        "total_lessons": total_lessons,
        "completed_lessons": completed_lessons,
        "total_midterms": total_midterms,
        "passed_midterms": passed_midterms,
        "has_final": has_final,
        "final_test_id": final_test_id,
        "final_unlocked": final_unlocked,
        "final_passed": final_passed,
        "final_best_score": final_best_score,
        "lesson_share_percent": round(lesson_share, 1),
        "midterm_share_percent": round(midterm_share, 1),
        "final_share_percent": round(final_share, 1),
        "mastery_percent": mastery_percent,
        "exam_status_label": exam_status_label,
    }


def compute_grade_dashboard(cur: sqlite3.Cursor, user_id: int, grade_number: int) -> dict[str, Any]:
    cur.execute("SELECT * FROM grades WHERE grade_number = ?", (grade_number,))
    grade_row = cur.fetchone()
    if not grade_row:
        raise ValueError(f"{grade_number}-sinf topilmadi")

    cur.execute(
        """
        SELECT *
        FROM subjects
        WHERE grade_number = ?
        ORDER BY CASE WHEN status = 'active' THEN 0 ELSE 1 END, order_index, id
        """,
        (grade_number,),
    )
    subject_rows = cur.fetchall()

    active_subjects: list[dict[str, Any]] = []
    coming_soon_subjects: list[dict[str, Any]] = []

    for row in subject_rows:
        enriched = compute_subject_progress(cur, user_id, row)
        if row["status"] == "active":
            active_subjects.append(enriched)
        else:
            coming_soon_subjects.append(enriched)

    if active_subjects:
        overall_percent = round(
            sum(s["mastery_percent"] for s in active_subjects) / len(active_subjects),
            1,
        )
    else:
        overall_percent = 0.0

    total_lessons_in_grade = sum(s["total_lessons"] for s in active_subjects)
    completed_lessons_in_grade = sum(s["completed_lessons"] for s in active_subjects)
    total_midterms_in_grade = sum(s["total_midterms"] for s in active_subjects)
    passed_midterms_in_grade = sum(s["passed_midterms"] for s in active_subjects)
    passed_finals_in_grade = sum(1 for s in active_subjects if s["final_passed"])

    return {
        "grade": dict(grade_row),
        "has_active_subjects": len(active_subjects) > 0,
        "overall_percent": overall_percent,
        "stats": {
            "active_subjects_count": len(active_subjects),
            "coming_soon_subjects_count": len(coming_soon_subjects),
            "total_lessons": total_lessons_in_grade,
            "completed_lessons": completed_lessons_in_grade,
            "total_midterms": total_midterms_in_grade,
            "passed_midterms": passed_midterms_in_grade,
            "passed_finals": passed_finals_in_grade,
        },
        "active_subjects": active_subjects,
        "coming_soon_subjects": coming_soon_subjects,
    }
