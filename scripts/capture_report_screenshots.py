#!/usr/bin/env python3
"""
Online Maktab platformasi hisoboti uchun 15 ta haqiqiy 1440x900 PNG skrinshotni
Playwright + Google Chrome yordamida avtomatik olish skripti.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from backend.database import db_cursor

BASE_URL = "http://127.0.0.1:8000"
OUT_DIR = BASE_DIR / "docs" / "screenshots"
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def _shot(page, filename: str, full_page: bool = False) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / filename
    page.screenshot(path=str(path), full_page=full_page)
    print(f"[OK] {filename} ({path.stat().st_size // 1024} KB)")


def capture_all() -> None:
    demo_username = "hisobot_oquvchi"
    demo_phone = "+998905551234"
    demo_pw = "Hisobot2026!"

    # Oldingi namunaviy hisobot foydalanuvchisini tozalash (boshqa ma’lumotlarga tegmasdan)
    with db_cursor() as cur:
        cur.execute("DELETE FROM users WHERE username = ? OR phone = ?", (demo_username, demo_phone))
        cur.execute("SELECT id, correct_index FROM questions")
        answer_key = {int(r["id"]): int(r["correct_index"]) for r in cur.fetchall()}

    launch_kwargs = {"headless": True}
    if os.path.exists(CHROME_PATH):
        launch_kwargs["executable_path"] = CHROME_PATH

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page = context.new_page()

        # 1. Bosh sahifa
        page.goto(f"{BASE_URL}/", wait_until="networkidle")
        page.wait_for_timeout(400)
        _shot(page, "01_bosh_sahifa.png")

        # 2. Kirish va ro‘yxatdan o‘tish sahifasi
        page.goto(f"{BASE_URL}/login", wait_until="networkidle")
        page.wait_for_timeout(300)
        _shot(page, "02_kirish_royxatdan_otish.png")

        # Ro‘yxatdan o‘tish (hisobot_oquvchi)
        page.click("#tab-register")
        page.fill("#reg-phone", demo_phone)
        page.fill("#reg-username", demo_username)
        page.fill("#reg-password", demo_pw)
        page.fill("#reg-password-confirm", demo_pw)
        page.click("#reg-submit-btn")
        page.wait_for_url("**/onboarding", timeout=10000)
        page.wait_for_timeout(500)

        # 3. Majburiy profil to‘ldirish (Onboarding)
        page.fill("#first_name", "Azizbek")
        page.fill("#last_name", "Karimov")
        page.select_option("#region", "Toshkent shahri")
        page.fill("#school", "53-IDUM")
        page.fill("#birth_date", "2014-05-12")
        page.select_option("#grade_number", "5")
        page.wait_for_timeout(250)
        _shot(page, "03_profil_toldirish.png")

        # Onboardingni saqlash -> /dashboard
        page.click("#onb-submit-btn")
        page.wait_for_url("**/dashboard", timeout=10000)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(500)

        # 5-sinf "Informatika" fanini va 1-bobini olish
        dash_data = page.evaluate("""async () => await OM.api('/api/dashboard')""")
        info_subj = next(s for s in dash_data["active_subjects"] if s["name"] == "Informatika")
        subj_id = info_subj["id"]
        subj_detail = page.evaluate(f"""async () => await OM.api('/api/subjects/{subj_id}')""")
        ch1 = subj_detail["chapters"][0]
        ch1_lessons = ch1["lessons"]
        midterm_id = ch1["midterm_test"]["id"]

        # 6. Dars sahifasi (1-dars bayoni, qoidalar va mustahkamlash savollari)
        first_lesson_id = ch1_lessons[0]["id"]
        page.goto(f"{BASE_URL}/lesson?id={first_lesson_id}", wait_until="networkidle")
        page.wait_for_timeout(500)
        _shot(page, "06_dars_sahifasi.png")

        # 1-bobning barcha darslarini muvaffaqiyatli tugatish (oraliq nazorat ochilishi uchun)
        for ls in ch1_lessons:
            ls_detail = page.evaluate(f"""async () => await OM.api('/api/lessons/{ls["id"]}')""")
            ans = {str(q["id"]): answer_key[int(q["id"])] for q in ls_detail["quiz"]["questions"]}
            page.evaluate(
                """async ([lid, answers]) => {
                    await OM.api(`/api/lessons/${lid}/quiz`, { method: 'POST', body: { answers } });
                }""",
                [ls["id"], ans],
            )

        # 7. Taymerli Oraliq nazorat testi jarayoni
        page.goto(f"{BASE_URL}/test?id={midterm_id}", wait_until="networkidle")
        page.wait_for_selector("#active-options-list .option-label", timeout=10000)
        page.wait_for_timeout(400)

        # Barcha savollarni belgilash (11 tasini to‘g‘ri, oxirgisini ataylab xato — tahlil chiroyli ko‘rinishi uchun)
        exam_q_ids = page.evaluate("""() => examData.questions.map(q => q.id)""")
        total_qs = len(exam_q_ids)
        for idx, qid in enumerate(exam_q_ids):
            correct_idx = answer_key[int(qid)]
            chosen_idx = correct_idx if idx < total_qs - 1 else (correct_idx + 1) % 4
            page.click(f'#active-options-list .option-label[data-oidx="{chosen_idx}"]')
            if idx == 3:
                # 4-savolda bir nechta yashil belgilangan savollar + jonli taymer bilan skrinshot!
                page.wait_for_timeout(200)
                _shot(page, "07_oraliq_nazorat.png")
            if idx + 1 < total_qs:
                page.click("#next-q-btn")

        # Testni yakunlash
        page.click("#finish-from-last-btn")
        page.wait_for_selector("#confirm-submit-btn", state="visible", timeout=5000)
        page.click("#confirm-submit-btn")
        page.wait_for_timeout(900)

        # 8. Test yakunidagi natija va xatolar tahlili oynasi
        _shot(page, "08_test_natijasi.png")

        # 4. O‘quvchi kabineti (real progress: tugatilgan darslar, topshirilgan oraliq nazorat, faol va Tez orada fanlar)
        page.goto(f"{BASE_URL}/dashboard", wait_until="networkidle")
        page.wait_for_timeout(600)
        _shot(page, "04_oquvchi_kabineti.png")

        # 5. Faol fan sahifasi (boblar, darslar, oraliq va yakuniy nazorat tuzilmasi)
        page.goto(f"{BASE_URL}/subject?id={subj_id}", wait_until="networkidle")
        page.wait_for_timeout(500)
        _shot(page, "05_fan_boblari.png")

        # 9. O‘quvchining "Natijalarim" sahifasi
        page.goto(f"{BASE_URL}/results", wait_until="networkidle")
        page.wait_for_timeout(500)
        _shot(page, "09_natijalar_tarixi.png")

        # 10. 6–11-sinflardan birining (9-sinf) "Tez orada" holati
        page.goto(f"{BASE_URL}/dashboard?grade=9", wait_until="networkidle")
        page.wait_for_timeout(500)
        _shot(page, "10_yuqori_sinf_tez_orada.png")

        # O‘quvchi sessiyasidan chiqish
        page.evaluate("""async () => { await OM.api('/api/auth/logout', { method: 'POST' }); OM.setToken(''); }""")
        context.clear_cookies()

        # 11. Alohida Administrator kirish sahifasi (/admin/login)
        page.goto(f"{BASE_URL}/admin/login", wait_until="networkidle")
        page.wait_for_timeout(350)
        _shot(page, "11_admin_login.png")

        # Admin sifatida kirish
        page.fill("#admin-username", "admin")
        page.fill("#admin-password", "Admin123!")
        page.click("#admin-submit-btn")
        page.wait_for_url("**/admin", timeout=10000)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(600)

        # 12. Admin panel: Statistika va O‘quvchilar jadvali
        _shot(page, "12_admin_statistika.png")

        # 13. Admin panel: Fanlar va Darslar boshqaruvi (5-sinfni tanlab ko‘rsatish)
        page.click('.admin-tab-btn[data-tab="curriculum"]')
        page.wait_for_selector('.grade-pill[data-grade="5"]', timeout=8000)
        page.click('.grade-pill[data-grade="5"]')
        page.wait_for_timeout(600)
        _shot(page, "13_admin_fan_dars.png")

        # 14. Admin panel: Testlar va Savollar boshqaruvi
        page.click('.admin-tab-btn[data-tab="tests"]')
        page.wait_for_selector(".admin-q-card", timeout=10000)
        page.wait_for_timeout(500)
        _shot(page, "14_admin_testlar.png")

        # 15. FastAPI Swagger API hujjatlari (/docs)
        page.goto(f"{BASE_URL}/docs", wait_until="networkidle")
        page.wait_for_selector(".swagger-ui .opblock-tag", timeout=15000)
        page.wait_for_timeout(500)
        _shot(page, "15_swagger_api.png")

        browser.close()
    print("[OK] Barcha 15 ta skrinshot muvaffaqiyatli olindi!")


if __name__ == "__main__":
    capture_all()
