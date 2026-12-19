"""
Dars bayonlari (HTML), qoidalar, misollar va test savollarini yig‘uvchi yordamchi funksiyalar.
"""

from __future__ import annotations

import hashlib
import html
from typing import Any


def q(
    question_text: str,
    correct_option: str,
    wrong_options: list[str],
    explanation: str,
) -> dict[str, Any]:
    """
    Savol obyektini yaratadi. Variantlar deterministik aralashtirilib,
    to‘g‘ri javob indeksi (0..3) avtomatik hisoblanadi.
    """
    if len(wrong_options) != 3:
        raise ValueError(f"Savolda 3 ta noto‘g‘ri variant bo‘lishi shart: {question_text}")

    raw_all = [correct_option.strip()] + [w.strip() for w in wrong_options]
    if len(set(raw_all)) != 4:
        raise ValueError(f"Savol variantlari takrorlanmas bo‘lishi kerak: {question_text} -> {raw_all}")

    # Deterministic permutation based on question text
    scored = []
    for opt in raw_all:
        digest = hashlib.sha256(f"{question_text}::{opt}".encode("utf-8")).hexdigest()
        scored.append((digest, opt))
    scored.sort(key=lambda item: item[0])
    options = [item[1] for item in scored]
    correct_index = options.index(correct_option.strip())

    return {
        "question_text": question_text.strip(),
        "options": options,
        "correct_index": correct_index,
        "explanation": explanation.strip(),
    }


def build_lesson_html(
    title: str,
    paragraphs: list[str],
    key_rules: list[str],
    examples: list[dict[str, str]],
    book_page: str = "",
) -> str:
    """
    O‘quvchi yoshiga mos, chiroyli strukturalangan HTML dars bayonini hosil qiladi.
    """
    parts: list[str] = []
    if book_page:
        parts.append(
            f'<div class="lesson-source-note">📖 Darslik manbasi: <strong>{html.escape(book_page)}</strong></div>'
        )

    parts.append('<section class="lesson-section">')
    parts.append(f"<h3>Mavzu bayoni: {html.escape(title)}</h3>")
    for p in paragraphs:
        parts.append(f"<p>{html.escape(p)}</p>")
    parts.append("</section>")

    if key_rules:
        parts.append('<section class="lesson-section lesson-rules-box">')
        parts.append("<h3>📌 Asosiy qoida va ta’riflar</h3>")
        parts.append("<ul>")
        for rule in key_rules:
            parts.append(f"<li>{html.escape(rule)}</li>")
        parts.append("</ul>")
        parts.append("</section>")

    if examples:
        parts.append('<section class="lesson-section lesson-examples-box">')
        parts.append("<h3>✍️ Darslikdan misollar va amaliy topshiriqlar</h3>")
        for ex in examples:
            ex_title = html.escape(ex.get("title", "Misol"))
            ex_text = html.escape(ex.get("text", ""))
            parts.append(
                f'<div class="example-item"><strong>{ex_title}:</strong> <span>{ex_text}</span></div>'
            )
        parts.append("</section>")

    return "\n".join(parts)


def assemble_subject_tests(subject_data: dict[str, Any]) -> None:
    """
    Har bir bob uchun 10–15 savolli Oraliq nazorat va fan yakunida
    20–30 savolli Yakuniy nazorat savollar ro‘yxatini shakllantiradi va tekshiradi.
    """
    all_subject_pool: list[dict[str, Any]] = []
    seen_final_texts: set[str] = set()

    for ch in subject_data["chapters"]:
        ch_pool: list[dict[str, Any]] = []
        seen_ch_texts: set[str] = set()

        # First add dedicated chapter midterm extra questions
        for mq in ch.get("midterm_questions", []):
            if mq["question_text"] not in seen_ch_texts:
                ch_pool.append(mq)
                seen_ch_texts.add(mq["question_text"])

        # Supplement from chapter lessons if needed to reach 10..15
        for ls in ch["lessons"]:
            quiz_qs = ls.get("quiz", [])
            if not (3 <= len(quiz_qs) <= 5):
                raise ValueError(
                    f"Dars savollari 3-5 ta bo‘lishi kerak ({ls['title']}): {len(quiz_qs)} ta"
                )
            for lq in quiz_qs:
                if len(ch_pool) < 12 and lq["question_text"] not in seen_ch_texts:
                    ch_pool.append(lq)
                    seen_ch_texts.add(lq["question_text"])

        if not (10 <= len(ch_pool) <= 15):
            raise ValueError(
                f"Oraliq nazorat savollari 10-15 ta bo‘lishi kerak ({subject_data['slug']} / {ch['title']}): {len(ch_pool)} ta"
            )
        ch["assembled_midterm_questions"] = ch_pool

    # Assemble Final Exam: dedicated final_questions + balanced selection across all chapters -> 20..30 questions
    final_pool: list[dict[str, Any]] = []
    for fq in subject_data.get("final_questions", []):
        if fq["question_text"] not in seen_final_texts:
            final_pool.append(fq)
            seen_final_texts.add(fq["question_text"])

    # Round-robin across chapters from midterm_questions and lesson quizzes until 24 questions
    round_idx = 0
    chapters = subject_data["chapters"]
    while len(final_pool) < 24 and round_idx < 20:
        added_any = False
        for ch in chapters:
            candidates = ch.get("midterm_questions", []) + [
                q_item for ls in ch["lessons"] for q_item in ls.get("quiz", [])
            ]
            if round_idx < len(candidates):
                cand = candidates[round_idx]
                if cand["question_text"] not in seen_final_texts and len(final_pool) < 25:
                    final_pool.append(cand)
                    seen_final_texts.add(cand["question_text"])
                    added_any = True
        if not added_any and round_idx > 12:
            break
        round_idx += 1

    if not (20 <= len(final_pool) <= 30):
        raise ValueError(
            f"Yakuniy nazorat savollari 20-30 ta bo‘lishi kerak ({subject_data['slug']}): {len(final_pool)} ta"
        )
    subject_data["assembled_final_questions"] = final_pool
