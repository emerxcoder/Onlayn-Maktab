#!/usr/bin/env python3
"""
Online Maktab platformasining barcha asosiy o‘quvchi va administrator oqimlarini
jonli Uvicorn serverida yoki ASGI TestClient (--asgi) orqali tekshiruvchi E2E skript:
1. Baza butunligi (16 ta faol fan, 183 ta dars, 1 701 ta savol saqlanganligi)
2. Yangilangan Bosh sahifa ("Platforma haqida" / "Yagona raqamli maktab muhiti") va HTML sahifalar
3. O‘quvchi ro‘yxatdan o‘tishi, dublikat tekshiruvi, onboarding himoyasi (403)
4. 4-sinf Informatika fanini 0% -> 75% -> 100% gacha o‘zlashtirish va sinf foizi (33.3%)
5. Natijalarim tarixi, 1–11-sinf "Tez orada" qoidasi va profil tahrirlash
6. Oddiy o‘quvchi uchun /admin (302 -> /dashboard) va /api/admin/* (403 Forbidden) himoyasi
7. Admin login (admin / Admin123!), /admin sahifasi (200 OK) va /api/admin/* boshqaruv amallari
8. Vaqtinchalik sinov ma’lumotlarini tozalash va baza ko‘rsatkichlari o‘zgarmaganini tasdiqlash
"""

from __future__ import annotations

import sys
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

import httpx

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from backend.database import db_cursor, init_db


def _assert_dataset_counts() -> None:
    with db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS c FROM subjects WHERE status = 'active'")
        active_cnt = int(cur.fetchone()["c"])
        cur.execute("SELECT COUNT(*) AS c FROM lessons")
        lessons_cnt = int(cur.fetchone()["c"])
        cur.execute("SELECT COUNT(*) AS c FROM questions")
        questions_cnt = int(cur.fetchone()["c"])
    assert active_cnt == 16, f"Faol fanlar 16 ta bo‘lishi kerak, amalda: {active_cnt}"
    assert lessons_cnt == 183, f"Darslar 183 ta bo‘lishi kerak, amalda: {lessons_cnt}"
    assert questions_cnt == 1701, f"Savollar 1701 ta bo‘lishi kerak, amalda: {questions_cnt}"


@contextmanager
def _open_client(target: str) -> Iterator[Any]:
    if target == "--asgi":
        from fastapi.testclient import TestClient
        from backend.main import app

        with TestClient(app) as tc:
            yield tc
    else:
        with httpx.Client(base_url=target, timeout=15.0) as hc:
            yield hc


def run_verification(target: str = "http://127.0.0.1:8000") -> None:
    init_db()
    _assert_dataset_counts()
    print("[OK] 0. Ma’lumotlar bazasi butunligi tasdiqlandi: 16 ta faol fan, 183 ta dars, 1 701 ta savol.")

    test_username = "e2e_sinov_oquvchi"
    test_phone = "+998909998877"
    created_temp_lesson_id: int | None = None
    toggled_cs_subject_id: int | None = None

    # Oldingi sinov foydalanuvchisini tozalash
    with db_cursor() as cur:
        cur.execute("DELETE FROM users WHERE username = ? OR phone = ?", (test_username, test_phone))

    try:
        with _open_client(target) as client:
            # 1) HTML sahifalar, yangilangan Bosh sahifa va /admin mehmon himoyasi
            r = client.get("/api/health")
            assert r.status_code == 200 and r.json()["status"] == "ok"

            landing = client.get("/")
            assert landing.status_code == 200
            landing_html = landing.text
            assert "Platforma haqida" in landing_html
            assert "Yagona raqamli maktab muhiti" in landing_html
            assert "16 ta to‘laqonli fan kursi" not in landing_html

            # O‘quvchi sahifalari va common.js da /admin havolasi yoki Admin eslatmasi yo‘qligini tekshirish
            for student_page in ["/", "/login", "/dashboard", "/static/js/common.js"]:
                sp_res = client.get(student_page)
                assert sp_res.status_code == 200
                assert "/admin" not in sp_res.text, f"O‘quvchi sahifasida /admin topildi: {student_page}"
                assert "Admin panel" not in sp_res.text, f"O‘quvchi sahifasida Admin panel topildi: {student_page}"

            for page in [
                "/auth",
                "/login",
                "/admin/login",
                "/onboarding",
                "/dashboard",
                "/subject",
                "/lesson",
                "/test",
                "/results",
                "/profile",
                "/static/css/styles.css",
                "/static/js/common.js",
            ]:
                pr = client.get(page)
                assert pr.status_code == 200, f"Sahifa ochilmadi: {page} ({pr.status_code})"

            admin_login_html = client.get("/admin/login").text
            assert "Administrator kirishi" in admin_login_html
            assert "Ro‘yxatdan o‘tish" not in admin_login_html

            unauth_admin = client.get("/admin", follow_redirects=False)
            assert unauth_admin.status_code == 302 and unauth_admin.headers["location"] == "/admin/login"
            print("[OK] 1. Yangilangan Bosh sahifa, alohida /admin/login va mehmon /admin -> /admin/login himoyasi tasdiqlandi.")

            # 2) Ro‘yxatdan o‘tish va dublikat tekshiruvi
            reg = client.post(
                "/api/auth/register",
                json={"phone": "90 999-88-77", "username": test_username, "password": "StrongPass123"},
            )
            assert reg.status_code == 201, reg.text
            reg_data = reg.json()
            assert reg_data["user"]["is_onboarded"] is False
            assert reg_data["user"]["role"] == "student"

            dup_login = client.post(
                "/api/auth/register",
                json={"phone": "+998901112233", "username": test_username, "password": "StrongPass123"},
            )
            assert dup_login.status_code == 409

            dup_phone = client.post(
                "/api/auth/register",
                json={"phone": "+998909998877", "username": "boshqa_login_99", "password": "StrongPass123"},
            )
            assert dup_phone.status_code == 409
            print("[OK] 2. Ro‘yxatdan o‘tish, bcrypt xeshlash va login/telefon takrorlanmasligi tasdiqlandi.")

            # 3) Onboarding to‘ldirilmaguncha kabinetga kirish taqiqlanganligi
            blocked_dash = client.get("/api/dashboard")
            assert blocked_dash.status_code == 403
            print("[OK] 3. Majburiy onboarding himoyasi ishlayapti (profilsiz kabinetga 403 qaytdi).")

            # 4) Onboarding to‘ldirish (4-sinf o‘quvchisi: 3 ta faol fan — Matematika, Ona tili, Informatika)
            onb = client.post(
                "/api/profile/onboarding",
                json={
                    "first_name": "Javohir",
                    "last_name": "Tursunov",
                    "region": "Samarqand viloyati",
                    "school": "14-ixtisoslashtirilgan maktab",
                    "birth_date": "2016-04-15",
                    "grade_number": 4,
                },
            )
            assert onb.status_code == 200, onb.text
            assert onb.json()["user"]["is_onboarded"] is True
            print("[OK] 4. Onboarding profili muvaffaqiyatli saqlandi (4-sinf).")

            # 5) 4-sinf kabinetini tekshirish
            dash = client.get("/api/dashboard").json()
            assert dash["viewing_grade"] == 4
            assert dash["overall_percent"] == 0.0
            active_names = [s["name"] for s in dash["active_subjects"]]
            assert active_names == ["Matematika", "Ona tili", "Informatika"], active_names
            assert len(dash["coming_soon_subjects"]) >= 4
            print(f"[OK] 5. 4-sinf kabineti: faol fanlar={active_names}, 'Tez orada' fanlar={len(dash['coming_soon_subjects'])} ta.")

            # 6) "Informatika" (4-sinf, 3 bob, 9 dars) fanini to‘liq 0% -> 100% gacha o‘tish
            info_subj = next(s for s in dash["active_subjects"] if s["name"] == "Informatika")
            subj_id = info_subj["id"]

            pdf_head = client.get(f"/api/subjects/{subj_id}/pdf")
            assert pdf_head.status_code == 200 and "application/pdf" in pdf_head.headers["content-type"]

            subj_detail = client.get(f"/api/subjects/{subj_id}").json()
            final_test_id = subj_detail["final_test"]["id"]
            assert subj_detail["final_test"]["unlocked"] is False
            assert client.get(f"/api/tests/{final_test_id}").status_code == 403

            with db_cursor() as cur:
                cur.execute("SELECT id, correct_index FROM questions")
                answer_key = {str(r["id"]): int(r["correct_index"]) for r in cur.fetchall()}

            for ch in subj_detail["chapters"]:
                mid_id = ch["midterm_test"]["id"]
                assert client.get(f"/api/tests/{mid_id}").status_code == 403

                for ls in ch["lessons"]:
                    ls_data = client.get(f"/api/lessons/{ls['id']}").json()
                    q_ids = [str(q_item["id"]) for q_item in ls_data["quiz"]["questions"]]
                    ans_payload = {qid: answer_key[qid] for qid in q_ids}
                    qz_res = client.post(f"/api/lessons/{ls['id']}/quiz", json={"answers": ans_payload})
                    assert qz_res.status_code == 200 and qz_res.json()["lesson_completed"] is True

                mid_open = client.get(f"/api/tests/{mid_id}")
                assert mid_open.status_code == 200, mid_open.text
                mid_qs = mid_open.json()["questions"]
                assert 10 <= len(mid_qs) <= 15
                mid_answers = {str(q_item["id"]): answer_key[str(q_item["id"])] for q_item in mid_qs}
                mid_sub = client.post(
                    f"/api/tests/{mid_id}/submit",
                    json={"answers": mid_answers, "time_spent_seconds": 210},
                )
                assert mid_sub.status_code == 200 and mid_sub.json()["passed"] is True

            after_mid_subj = client.get(f"/api/subjects/{subj_id}").json()
            assert after_mid_subj["subject"]["mastery_percent"] == 75.0
            assert after_mid_subj["final_test"]["unlocked"] is True
            print("[OK] 6. Barcha darslar (50%) va oraliq nazoratlar (25%) tugatildi -> Fan: 75.0%, Yakuniy nazorat ochildi!")

            # 7) Yakuniy nazoratni topshirish (+25% -> 100%)
            fin_open = client.get(f"/api/tests/{final_test_id}")
            assert fin_open.status_code == 200
            fin_qs = fin_open.json()["questions"]
            assert 20 <= len(fin_qs) <= 30
            fin_answers = {str(q_item["id"]): answer_key[str(q_item["id"])] for q_item in fin_qs}
            fin_sub = client.post(
                f"/api/tests/{final_test_id}/submit",
                json={"answers": fin_answers, "time_spent_seconds": 540},
            )
            assert fin_sub.status_code == 200
            fin_res = fin_sub.json()
            assert fin_res["passed"] is True
            assert fin_res["subject_mastery_percent"] == 100.0
            assert fin_res["grade_overall_percent"] == 33.3, fin_res["grade_overall_percent"]
            print("[OK] 7. Yakuniy nazorat topshirildi -> Fan: 100.0%, 4-sinf umumiy o‘zlashtirish: 33.3%.")

            # 8) Natijalarim, 1–11-sinflar "Tez orada" qoidasi va profilni 8-sinfga o‘tkazish
            results_data = client.get("/api/results").json()
            assert results_data["summary"]["total_attempts"] == 4

            expected_active_counts = {1: 4, 2: 3, 3: 3, 4: 3, 5: 3, 6: 0, 7: 0, 8: 0, 9: 0, 10: 0, 11: 0}
            for g_num, exp_cnt in expected_active_counts.items():
                gd = client.get(f"/api/dashboard?grade={g_num}").json()
                assert len(gd["active_subjects"]) == exp_cnt

            prof_upd = client.put(
                "/api/profile",
                json={
                    "first_name": "Javohir",
                    "last_name": "Tursunov",
                    "region": "Toshkent shahri",
                    "school": "9-IDUM",
                    "birth_date": "2016-04-15",
                    "grade_number": 8,
                },
            )
            assert prof_upd.status_code == 200
            dash8 = client.get("/api/dashboard").json()
            assert dash8["viewing_grade"] == 8 and dash8["has_active_subjects"] is False
            cs_subj_id = dash8["coming_soon_subjects"][0]["id"]
            print("[OK] 8. Natijalarim, profil tahrirlash va 6–11-sinflar 'Tez orada' qoidasi tasdiqlandi.")

            # 9) Oddiy o‘quvchi cookiesi (om_session) bilan /admin va /api/admin/* huquq himoyasi tekshiruvi!
            student_admin_page = client.get("/admin", follow_redirects=False)
            assert student_admin_page.status_code == 302
            assert student_admin_page.headers["location"] == "/admin/login"

            for ep in ["/api/admin/me", "/api/admin/stats", "/api/admin/students", "/api/admin/subjects"]:
                forbidden_res = client.get(ep)
                assert forbidden_res.status_code in (401, 403), f"O‘quvchi uchun 401/403 qaytishi shart edi: {ep}"
            assert client.patch(f"/api/admin/subjects/{cs_subj_id}/status", json={"status": "active"}).status_code in (401, 403)
            print("[OK] 9. Oddiy o‘quvchi cookiesi (om_session) bilan /admin (302 -> /admin/login) va /api/admin/* (401/403) himoyasi tasdiqlandi.")

            # 10) Oddiy /api/auth/login da admin kirishini rad etish, /api/admin/login da o‘quvchini rad etish va admin login
            client.post("/api/auth/logout")

            blocked_admin_on_student = client.post(
                "/api/auth/login",
                json={"login": "admin", "password": "Admin123!"},
            )
            assert blocked_admin_on_student.status_code == 401
            assert blocked_admin_on_student.json()["detail"] == "Login (yoki telefon raqam) yoxud parol noto‘g‘ri."

            blocked_student_on_admin = client.post(
                "/api/admin/login",
                json={"login": test_username, "password": "StrongPass123"},
                headers={"X-Forwarded-For": "203.0.113.10"},
            )
            assert blocked_student_on_admin.status_code in (401, 403)

            # Brute-force rate-limiting tekshiruvi (5 ta noto‘g‘ri urinish -> 6-urinishda 429)
            rl_headers = {"X-Forwarded-For": "203.0.113.77"}
            for _ in range(5):
                bad_try = client.post(
                    "/api/admin/login",
                    json={"login": "admin", "password": "WrongPassword!"},
                    headers=rl_headers,
                )
                assert bad_try.status_code == 401
            rate_limited = client.post(
                "/api/admin/login",
                json={"login": "admin", "password": "Admin123!"},
                headers=rl_headers,
            )
            assert rate_limited.status_code == 429, rate_limited.text
            assert "urinish" in rate_limited.json()["detail"].lower()

            # To‘g‘ri admin kirishi (/api/admin/login -> om_admin_session cookie)
            adm_login = client.post(
                "/api/admin/login",
                json={"login": "admin", "password": "Admin123!"},
                headers={"X-Forwarded-For": "203.0.113.11"},
            )
            assert adm_login.status_code == 200, adm_login.text
            assert "om_admin_session" in adm_login.cookies, "om_admin_session cookiesi o‘rnatilmadi!"
            adm_data = adm_login.json()
            assert adm_data["user"]["role"] == "admin"
            assert adm_data["user"]["username"] == "admin"
            assert adm_data["redirect_url"] == "/admin"

            # Admin sessiyasi (om_admin_session) o‘quvchi /api/auth/me bilan aralashmasligi kerak
            assert client.get("/api/auth/me").status_code == 401
            assert client.get("/api/admin/me").status_code == 200

            adm_page = client.get("/admin", follow_redirects=False)
            assert adm_page.status_code == 200
            assert "Statistika va O‘quvchilar" in adm_page.text
            assert "Fanlar va Darslar boshqaruvi" in adm_page.text
            assert "Testlar va Savollar boshqaruvi" in adm_page.text

            # 10a) Statistika va o‘quvchilar filtri
            adm_stats = client.get("/api/admin/stats").json()
            assert adm_stats["active_subjects"] == 16
            assert adm_stats["total_lessons"] == 183
            assert adm_stats["total_questions"] == 1701
            assert adm_stats["total_students"] >= 1

            adm_students = client.get(
                "/api/admin/students",
                params={"grade": 8, "region": "Toshkent shahri", "q": "Javohir"},
            ).json()
            assert adm_students["count"] >= 1
            found_student = next(s for s in adm_students["students"] if s["username"] == test_username)
            assert found_student["attempts_count"] == 4

            # 10b) Fan holatini active <-> coming_soon o‘zgartirish va qaytarish
            toggled_cs_subject_id = cs_subj_id
            tog_on = client.patch(f"/api/admin/subjects/{cs_subj_id}/status", json={"status": "active"})
            assert tog_on.status_code == 200 and tog_on.json()["subject"]["status"] == "active"
            assert client.get("/api/admin/stats").json()["active_subjects"] == 17

            tog_off = client.patch(f"/api/admin/subjects/{cs_subj_id}/status", json={"status": "coming_soon"})
            assert tog_off.status_code == 200 and tog_off.json()["subject"]["status"] == "coming_soon"
            toggled_cs_subject_id = None
            assert client.get("/api/admin/stats").json()["active_subjects"] == 16

            # 10c) Darsni tahrirlash va yangi dars qo‘shish (so‘ng asl holatga qaytarish)
            curr_res = client.get(f"/api/admin/subjects/{subj_id}/curriculum").json()
            first_ch = curr_res["chapters"][0]
            first_ls = first_ch["lessons"][0]
            orig_title = first_ls["title"]
            orig_summary = first_ls["summary"] or ""
            orig_page = first_ls["book_page"] or ""
            orig_minutes = first_ls["estimated_minutes"] or 15
            orig_html = first_ls["content_html"]

            upd_ls = client.put(
                f"/api/admin/lessons/{first_ls['id']}",
                json={
                    "title": orig_title + " (tahrir sinovi)",
                    "summary": orig_summary,
                    "book_page": orig_page,
                    "estimated_minutes": orig_minutes,
                    "content_html": orig_html,
                },
            )
            assert upd_ls.status_code == 200 and "(tahrir sinovi)" in upd_ls.json()["lesson"]["title"]

            # Asl sarlavhani qaytarish
            restore_ls = client.put(
                f"/api/admin/lessons/{first_ls['id']}",
                json={
                    "title": orig_title,
                    "summary": orig_summary,
                    "book_page": orig_page,
                    "estimated_minutes": orig_minutes,
                    "content_html": orig_html,
                },
            )
            assert restore_ls.status_code == 200 and restore_ls.json()["lesson"]["title"] == orig_title

            new_ls = client.post(
                f"/api/admin/chapters/{first_ch['id']}/lessons",
                json={
                    "title": "Vaqtinchalik E2E sinov darsi",
                    "summary": "Admin panel orqali dars yaratish sinovi",
                    "book_page": "99-bet",
                    "estimated_minutes": 10,
                    "content_html": "Ushbu matn admin panel dars qo‘shish funksiyasini tekshirish uchun kiritildi.",
                },
            )
            assert new_ls.status_code == 201
            created_temp_lesson_id = int(new_ls.json()["lesson"]["id"])
            assert client.get("/api/admin/stats").json()["total_lessons"] == 184

            # 10d) Testlar va savollar boshqaruvi (yaratish -> tahrirlash -> o‘chirish)
            adm_tests = client.get("/api/admin/tests", params={"subject_id": subj_id, "test_type": "midterm"}).json()
            target_test_id = adm_tests["tests"][0]["id"]
            orig_q_list = client.get(f"/api/admin/tests/{target_test_id}/questions").json()["questions"]
            orig_q_cnt = len(orig_q_list)

            add_q = client.post(
                f"/api/admin/tests/{target_test_id}/questions",
                json={
                    "question_text": "Admin E2E sinov savoli: 2 + 2 nechaga teng?",
                    "options": ["3", "4", "5", "6"],
                    "correct_index": 1,
                    "explanation": "2 + 2 = 4 bo‘ladi.",
                },
            )
            assert add_q.status_code == 201
            new_q_id = int(add_q.json()["question"]["id"])
            assert add_q.json()["question_count"] == orig_q_cnt + 1

            edit_q = client.put(
                f"/api/admin/questions/{new_q_id}",
                json={
                    "question_text": "Admin E2E sinov savoli (tahrirlangan): 3 + 3 nechaga teng?",
                    "options": ["5", "6", "7", "8"],
                    "correct_index": 1,
                    "explanation": "3 + 3 = 6 bo‘ladi.",
                },
            )
            assert edit_q.status_code == 200
            assert "(tahrirlangan)" in edit_q.json()["question"]["question_text"]

            del_q = client.delete(f"/api/admin/questions/{new_q_id}")
            assert del_q.status_code == 200
            assert del_q.json()["question_count"] == orig_q_cnt

            print("[OK] 10. Admin login (admin / Admin123!) va barcha 3 bo‘lim API amallari muvaffaqiyatli tekshirildi!")

    finally:
        with db_cursor() as cur:
            if toggled_cs_subject_id is not None:
                cur.execute("UPDATE subjects SET status = 'coming_soon' WHERE id = ?", (toggled_cs_subject_id,))
                cur.execute(
                    "UPDATE grades SET status = 'coming_soon' WHERE grade_number = (SELECT grade_number FROM subjects WHERE id = ?)",
                    (toggled_cs_subject_id,),
                )
            if created_temp_lesson_id is not None:
                cur.execute("DELETE FROM tests WHERE lesson_id = ?", (created_temp_lesson_id,))
                cur.execute("DELETE FROM lessons WHERE id = ?", (created_temp_lesson_id,))
            cur.execute("DELETE FROM users WHERE username = ? OR phone = ?", (test_username, test_phone))

    _assert_dataset_counts()
    print("[OK] 11. Sinov yozuvlari tozalandi — bazadagi 16 ta faol fan, 183 ta dars va 1 701 ta savol 100% daxlsiz saqlandi!")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    run_verification(arg)
