#!/usr/bin/env python3
"""
SQLite ma’lumotlar bazasini (database/online_maktab.db) 1–11-sinflar,
16 ta faol PDF darslik kontenti (boblar, darslar, mustahkamlash savollari,
15 daqiqalik oraliq nazoratlar va 30 daqiqalik yakuniy nazoratlar) hamda
"Tez orada" fanlar bilan to‘ldirish skripti.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from backend.database import db_cursor, init_db
from scripts.curriculum.catalog import COMING_SOON_SUBJECTS_BY_GRADE, GRADES_METADATA
from scripts.curriculum.grade1 import GRADE_1_SUBJECTS
from scripts.curriculum.grade2 import GRADE_2_SUBJECTS
from scripts.curriculum.grade3 import GRADE_3_SUBJECTS
from scripts.curriculum.grade4 import GRADE_4_SUBJECTS
from scripts.curriculum.grade5 import GRADE_5_SUBJECTS
from scripts.curriculum.helpers import assemble_subject_tests, build_lesson_html


def slugify_uz(text: str) -> str:
    s = text.lower()
    for ch in ("‘", "’", "'", "`", "ʻ", "ʼ"):
        s = s.replace(ch, "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def insert_questions(cur: Any, test_id: int, questions: list[dict[str, Any]]) -> None:
    for idx, q_item in enumerate(questions, start=1):
        cur.execute(
            """
            INSERT INTO questions (test_id, order_index, question_text, options_json, correct_index, explanation)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                test_id,
                idx,
                q_item["question_text"],
                json.dumps(q_item["options"], ensure_ascii=False),
                int(q_item["correct_index"]),
                q_item["explanation"],
            ),
        )


def seed_all(reset_curriculum: bool = True) -> dict[str, int]:
    init_db()

    all_active_subjects = (
        GRADE_1_SUBJECTS
        + GRADE_2_SUBJECTS
        + GRADE_3_SUBJECTS
        + GRADE_4_SUBJECTS
        + GRADE_5_SUBJECTS
    )

    if len(all_active_subjects) != 16:
        raise RuntimeError(f"16 ta faol fan bo‘lishi shart, amalda: {len(all_active_subjects)}")

    # Pre-validate and assemble midterm & final questions for all 16 active books
    for subj in all_active_subjects:
        pdf_file = BASE_DIR / subj["pdf_source"]
        if not pdf_file.exists():
            raise FileNotFoundError(f"PDF darslik topilmadi: {pdf_file}")
        assemble_subject_tests(subj)

    stats = {
        "grades": 0,
        "active_subjects": 0,
        "coming_soon_subjects": 0,
        "chapters": 0,
        "lessons": 0,
        "lesson_quizzes": 0,
        "midterm_tests": 0,
        "final_tests": 0,
        "questions": 0,
    }

    with db_cursor() as cur:
        if reset_curriculum:
            # Clear curriculum tables cleanly (preserve registered users if re-seeding, or cascade progress)
            cur.execute("DELETE FROM questions;")
            cur.execute("DELETE FROM tests;")
            cur.execute("DELETE FROM lessons;")
            cur.execute("DELETE FROM chapters;")
            cur.execute("DELETE FROM subjects;")
            cur.execute("DELETE FROM grades;")

        grade_id_map: dict[int, int] = {}
        for g in GRADES_METADATA:
            cur.execute(
                """
                INSERT INTO grades (grade_number, title, status, description)
                VALUES (?, ?, ?, ?)
                """,
                (g["grade_number"], g["title"], g["status"], g["description"]),
            )
            grade_id_map[g["grade_number"]] = int(cur.lastrowid)
            stats["grades"] += 1

        # Group active subjects by grade
        active_by_grade: dict[int, list[dict[str, Any]]] = {}
        for subj in all_active_subjects:
            active_by_grade.setdefault(int(subj["grade_number"]), []).append(subj)

        for grade_num in range(1, 12):
            grade_id = grade_id_map[grade_num]
            order_counter = 1

            # 1) Insert active subjects for grades 1..5
            for subj in active_by_grade.get(grade_num, []):
                cur.execute(
                    """
                    INSERT INTO subjects (
                        grade_id, grade_number, name, slug, icon, color,
                        description, status, pdf_source, order_index
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?, ?)
                    """,
                    (
                        grade_id,
                        grade_num,
                        subj["name"],
                        subj["slug"],
                        subj.get("icon", "book-open"),
                        subj.get("color", "#4F46E5"),
                        subj["description"],
                        subj["pdf_source"],
                        order_counter,
                    ),
                )
                subject_id = int(cur.lastrowid)
                order_counter += 1
                stats["active_subjects"] += 1

                for ch_idx, ch in enumerate(subj["chapters"], start=1):
                    cur.execute(
                        """
                        INSERT INTO chapters (subject_id, order_index, title, description, page_range)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            subject_id,
                            ch_idx,
                            ch["title"],
                            ch.get("description", ""),
                            ch.get("page_range", ""),
                        ),
                    )
                    chapter_id = int(cur.lastrowid)
                    stats["chapters"] += 1

                    for ls_idx, ls in enumerate(ch["lessons"], start=1):
                        content_html = build_lesson_html(
                            title=ls["title"],
                            paragraphs=ls["paragraphs"],
                            key_rules=ls.get("key_rules", []),
                            examples=ls.get("examples", []),
                            book_page=ls.get("book_page", ""),
                        )
                        cur.execute(
                            """
                            INSERT INTO lessons (
                                chapter_id, subject_id, order_index, title, summary,
                                content_html, key_rules, examples, book_page, estimated_minutes
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                chapter_id,
                                subject_id,
                                ls_idx,
                                ls["title"],
                                ls.get("summary", ""),
                                content_html,
                                json.dumps(ls.get("key_rules", []), ensure_ascii=False),
                                json.dumps(ls.get("examples", []), ensure_ascii=False),
                                ls.get("book_page", ""),
                                int(ls.get("estimated_minutes", 15)),
                            ),
                        )
                        lesson_id = int(cur.lastrowid)
                        stats["lessons"] += 1

                        # Lesson consolidation quiz (3–5 questions)
                        quiz_qs = ls["quiz"]
                        cur.execute(
                            """
                            INSERT INTO tests (
                                subject_id, chapter_id, lesson_id, test_type,
                                title, description, duration_minutes, passing_percent,
                                question_count, order_index
                            )
                            VALUES (?, ?, ?, 'lesson_quiz', ?, ?, 5, 60, ?, ?)
                            """,
                            (
                                subject_id,
                                chapter_id,
                                lesson_id,
                                f"Mustahkamlash savollari: {ls['title']}",
                                "Mavzuni o‘zlashtirganingizni tekshirish uchun qisqa savollar.",
                                len(quiz_qs),
                                ls_idx,
                            ),
                        )
                        quiz_test_id = int(cur.lastrowid)
                        insert_questions(cur, quiz_test_id, quiz_qs)
                        stats["lesson_quizzes"] += 1
                        stats["questions"] += len(quiz_qs)

                    # Chapter Midterm Test (10–15 questions, 15 minutes, 70% passing)
                    mid_qs = ch["assembled_midterm_questions"]
                    cur.execute(
                        """
                        INSERT INTO tests (
                            subject_id, chapter_id, lesson_id, test_type,
                            title, description, duration_minutes, passing_percent,
                            question_count, order_index
                        )
                        VALUES (?, ?, NULL, 'midterm', ?, ?, 15, 70, ?, ?)
                        """,
                        (
                            subject_id,
                            chapter_id,
                            ch.get("midterm_title", f"{ch['title']} — Oraliq nazorat testi"),
                            ch.get(
                                "midterm_description",
                                "Ushbu bob mavzulari yuzasidan 15 daqiqalik oraliq nazorat testi (o‘tish bali: 70%).",
                            ),
                            len(mid_qs),
                            ch_idx,
                        ),
                    )
                    midterm_id = int(cur.lastrowid)
                    insert_questions(cur, midterm_id, mid_qs)
                    stats["midterm_tests"] += 1
                    stats["questions"] += len(mid_qs)

                # Subject Final Exam (20–30 questions, 30 minutes, 70% passing)
                final_qs = subj["assembled_final_questions"]
                cur.execute(
                    """
                    INSERT INTO tests (
                        subject_id, chapter_id, lesson_id, test_type,
                        title, description, duration_minutes, passing_percent,
                        question_count, order_index
                    )
                    VALUES (?, NULL, NULL, 'final', ?, ?, 30, 70, ?, 1)
                    """,
                    (
                        subject_id,
                        subj.get("final_title", f"{grade_num}-sinf «{subj['name']}» fanidan Yakuniy nazorat testi"),
                        subj.get(
                            "final_description",
                            "Butun darslikni qamrab oluvchi yakuniy sinov testi (30 daqiqa, o‘tish bali: 70%).",
                        ),
                        len(final_qs),
                    ),
                )
                final_id = int(cur.lastrowid)
                insert_questions(cur, final_id, final_qs)
                stats["final_tests"] += 1
                stats["questions"] += len(final_qs)

            # 2) Insert "Tez orada" (coming_soon) subjects — ZERO fake lessons/tests!
            for cs_subj in COMING_SOON_SUBJECTS_BY_GRADE.get(grade_num, []):
                slug = f"{grade_num}-sinf-{slugify_uz(cs_subj['name'])}-tez-orada"
                cur.execute(
                    """
                    INSERT INTO subjects (
                        grade_id, grade_number, name, slug, icon, color,
                        description, status, pdf_source, order_index
                    )
                    VALUES (?, ?, ?, ?, ?, '#94A3B8', ?, 'coming_soon', NULL, ?)
                    """,
                    (
                        grade_id,
                        grade_num,
                        cs_subj["name"],
                        slug,
                        cs_subj.get("icon", "lock"),
                        cs_subj.get("description", "Tez orada platformaga qo‘shiladi."),
                        order_counter,
                    ),
                )
                order_counter += 1
                stats["coming_soon_subjects"] += 1

    return stats


def main() -> None:
    stats = seed_all(reset_curriculum=True)
    print("=" * 70)
    print("ONLINE MAKTAB — BAZA MUVAFFAQIYATLI TO‘LDIRILDI!")
    print("=" * 70)
    for k, v in stats.items():
        print(f"  • {k:<22}: {v}")
    print("=" * 70)


if __name__ == "__main__":
    main()
