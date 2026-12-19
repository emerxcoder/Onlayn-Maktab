#!/usr/bin/env python3
"""
1-5-sinf PDF darsliklarini skanerlash, matn ajratish holatini tekshirish
va mundarija/sahifa matnlarini tahlil uchun JSON formatga saqlash skripti.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

import pymupdf

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "database" / "extracted_cache"

PDF_CATALOG: list[dict[str, Any]] = [
    # 1-sinf
    {
        "grade": 1,
        "subject": "Alifbe",
        "slug": "1-sinf-alifbe",
        "pdf_path": "1-sinf/Alifbe.pdf",
    },
    {
        "grade": 1,
        "subject": "Matematika",
        "slug": "1-sinf-matematika",
        "pdf_path": "1-sinf/Matematika.pdf",
    },
    {
        "grade": 1,
        "subject": "Ona tili va O‘qish",
        "slug": "1-sinf-ona-tili-va-oqish",
        "pdf_path": "1-sinf/Ona tili va o‘qish savodxonligi_1-qism.pdf",
    },
    {
        "grade": 1,
        "subject": "Tarbiya",
        "slug": "1-sinf-tarbiya",
        "pdf_path": "1-sinf/logoТарбия 1-синф ПДФ (2).pdf",
    },
    # 2-sinf
    {
        "grade": 2,
        "subject": "Matematika",
        "slug": "2-sinf-matematika",
        "pdf_path": "2-sinf/Matematika 2-sinf.pdf",
    },
    {
        "grade": 2,
        "subject": "Ona tili",
        "slug": "2-sinf-ona-tili",
        "pdf_path": "2-sinf/Ona tili va o'qish savodxonligi 2-sinf_1-qism.pdf",
    },
    {
        "grade": 2,
        "subject": "Tabiiy fanlar",
        "slug": "2-sinf-tabiiy-fanlar",
        "pdf_path": "2-sinf/Tabiiy fan_2_31,08,21min.pdf",
    },
    # 3-sinf
    {
        "grade": 3,
        "subject": "Matematika",
        "slug": "3-sinf-matematika",
        "pdf_path": "3-sinf/MATEM_3 (Uzbek).pdf",
    },
    {
        "grade": 3,
        "subject": "Ona tili",
        "slug": "3-sinf-ona-tili",
        "pdf_path": "3-sinf/Ona tili_Darslik (3-sinf)_1-qism.pdf",
    },
    {
        "grade": 3,
        "subject": "Tabiiy fanlar",
        "slug": "3-sinf-tabiiy-fanlar",
        "pdf_path": "3-sinf/Tabiiy fan_3 UZB.pdf",
    },
    # 4-sinf
    {
        "grade": 4,
        "subject": "Matematika",
        "slug": "4-sinf-matematika",
        "pdf_path": "4-sinf/4-sinf 4-Sinf Matematika (1-qism).pdf",
    },
    {
        "grade": 4,
        "subject": "Ona tili",
        "slug": "4-sinf-ona-tili",
        "pdf_path": "4-sinf/4-sinf 4-Sinf Ona tili (1-qism).pdf",
    },
    {
        "grade": 4,
        "subject": "Informatika",
        "slug": "4-sinf-informatika",
        "pdf_path": "4-sinf/informatika-4-sinf-uz.pdf",
    },
    # 5-sinf
    {
        "grade": 5,
        "subject": "Matematika",
        "slug": "5-sinf-matematika",
        "pdf_path": "5-sinf/5-sinf 5-Sinf Matematika (1-qism).pdf",
    },
    {
        "grade": 5,
        "subject": "Ona tili",
        "slug": "5-sinf-ona-tili",
        "pdf_path": "5-sinf/5-sinf 5-Sinf Ona tili (1-qism).pdf",
    },
    {
        "grade": 5,
        "subject": "Informatika",
        "slug": "5-sinf-informatika",
        "pdf_path": "5-sinf/5-sinf 5-Sinf Informatika va AT.pdf",
    },
]


def clean_text(raw: str) -> str:
    text = raw.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def detect_script_quality(sample: str) -> dict[str, Any]:
    latin_letters = len(re.findall(r"[A-Za-zO‘o‘G‘g‘]", sample))
    cyrillic_letters = len(re.findall(r"[А-Яа-яЁёЎўҚқҒғҲҳ]", sample))
    weird_chars = len(re.findall(r"[\ufffd\uf000-\uf8ff]", sample))
    total_alpha = latin_letters + cyrillic_letters
    if total_alpha == 0:
        script = "none"
    elif cyrillic_letters > latin_letters * 2:
        script = "cyrillic"
    elif latin_letters > cyrillic_letters * 2:
        script = "latin"
    else:
        script = "mixed"
    return {
        "script": script,
        "latin_letters": latin_letters,
        "cyrillic_letters": cyrillic_letters,
        "weird_chars": weird_chars,
    }


def analyze_pdf(item: dict[str, Any]) -> dict[str, Any]:
    full_path = BASE_DIR / item["pdf_path"]
    if not full_path.exists():
        return {
            **item,
            "exists": False,
            "status": "missing",
        }

    size_mb = round(full_path.stat().st_size / (1024 * 1024), 2)
    doc = pymupdf.open(str(full_path))
    page_count = len(doc)
    toc = doc.get_toc()

    pages_data: list[dict[str, Any]] = []
    text_pages_count = 0
    total_chars = 0
    mundarija_pages: list[dict[str, Any]] = []
    combined_sample = []

    toc_keywords = re.compile(
        r"(mundarija|мундарижа|shartli belgilar|bob|bo[‘'’]lim|mavzu)",
        re.IGNORECASE,
    )

    for idx in range(page_count):
        page = doc[idx]
        txt = clean_text(page.get_text("text"))
        char_len = len(txt)
        total_chars += char_len
        if char_len >= 40:
            text_pages_count += 1
        if len(combined_sample) < 15 and char_len >= 60:
            combined_sample.append(txt[:800])

        if re.search(r"(mundarija|мундарижа)", txt, re.IGNORECASE):
            mundarija_pages.append({"page": idx + 1, "text": txt[:4000]})

        pages_data.append(
            {
                "page": idx + 1,
                "chars": char_len,
                "text": txt,
            }
        )

    doc.close()

    avg_chars = round(total_chars / max(page_count, 1), 1)
    text_ratio = round(text_pages_count / max(page_count, 1), 3)
    quality = detect_script_quality("\n".join(combined_sample))

    if text_pages_count == 0 or (text_ratio < 0.10 and avg_chars < 30):
        extraction_status = "scanned_image_only"
    elif text_ratio < 0.45:
        extraction_status = "partial_text"
    else:
        extraction_status = "full_text"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    book_json = OUTPUT_DIR / f"{item['slug']}.json"
    with open(book_json, "w", encoding="utf-8") as f:
        json.dump(
            {
                **item,
                "size_mb": size_mb,
                "page_count": page_count,
                "text_pages_count": text_pages_count,
                "total_chars": total_chars,
                "avg_chars_per_page": avg_chars,
                "extraction_status": extraction_status,
                "script_info": quality,
                "embedded_toc": toc,
                "mundarija_pages": mundarija_pages,
                "pages": pages_data,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    return {
        **item,
        "exists": True,
        "size_mb": size_mb,
        "page_count": page_count,
        "text_pages_count": text_pages_count,
        "text_ratio": text_ratio,
        "total_chars": total_chars,
        "avg_chars_per_page": avg_chars,
        "extraction_status": extraction_status,
        "script_info": quality,
        "embedded_toc_count": len(toc),
        "mundarija_found_on_pages": [m["page"] for m in mundarija_pages],
        "first_sample": combined_sample[0][:300] if combined_sample else "",
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary: list[dict[str, Any]] = []
    print("=" * 95)
    print(f"{'Sinf':<6} | {'Fan':<22} | {'Betlar':<7} | {'Matnli bet':<10} | {'Holat':<18} | {'Yozuv':<8} | Fayl")
    print("=" * 95)
    for item in PDF_CATALOG:
        res = analyze_pdf(item)
        summary.append(res)
        print(
            f"{str(res['grade'])+'-sinf':<6} | "
            f"{res['subject']:<22} | "
            f"{res.get('page_count', 0):<7} | "
            f"{res.get('text_pages_count', 0):<10} | "
            f"{res.get('extraction_status', 'err'):<18} | "
            f"{res.get('script_info', {}).get('script', '-'):<8} | "
            f"{res['pdf_path']}"
        )

    summary_path = OUTPUT_DIR / "summary.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print("=" * 95)
    print(f"Tahlil yakunlandi. Natijalar: {summary_path}")


if __name__ == "__main__":
    main()
