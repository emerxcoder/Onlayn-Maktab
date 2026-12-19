"""
4-sinf faol fanlari o‘quv kontenti:
1) Matematika (4-sinf/4-sinf 4-Sinf Matematika (1-qism).pdf — I. V. Repyova, 130 bet)
2) Ona tili (4-sinf/4-sinf 4-Sinf Ona tili (1-qism).pdf — M. E. Toirova, 90 bet)
3) Informatika (4-sinf/informatika-4-sinf-uz.pdf — M. R. Zakirova, 38 bet)
"""

from __future__ import annotations

from typing import Any

from scripts.curriculum.helpers import q

GRADE_4_SUBJECTS: list[dict[str, Any]] = [
    # =========================================================================
    # 1. MATEMATIKA (4-sinf)
    # =========================================================================
    {
        "grade_number": 4,
        "name": "Matematika",
        "slug": "4-sinf-matematika",
        "icon": "calculator",
        "color": "#2563EB",
        "description": "4-sinf «Matematika» (I qism, I. V. Repyova) darsligi asosida ko‘p xonali sonlar, formulalar, bo‘linish alomatlari, o‘rta arifmetik, diagrammalar va Venn diagrammasi.",
        "pdf_source": "4-sinf/4-sinf 4-Sinf Matematika (1-qism).pdf",
        "chapters": [
            {
                "title": "1-bob. Ko‘p xonali sonlar, amallar va formulalar",
                "description": "Ko‘p xonali sonlar sinflari, to‘rt amal va amal hadlari, harakat, ish unumdorligi hamda yuza-perimetr formulalari.",
                "page_range": "4–36-betlar",
                "lessons": [
                    {
                        "title": "Ko‘p xonali sonlar: sinflar, xona birliklari va amallar",
                        "summary": "Birlar, minglar va millionlar sinfi hamda ko‘p xonali sonlar ustida arifmetik amallar.",
                        "book_page": "4–15-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Ko‘p xonali sonlarni o‘qish va yozish oson bo‘lishi uchun raqamlar o‘ngdan chapga uch-uchtadan guruhlarga — sinflarga ajratiladi: birinchi uchlik — birlar sinfi (birlik, o‘nlik, yuzlik), ikkinchi uchlik — minglar sinfi, uchinchi uchlik — millionlar sinfi. Masalan, darslikning 5-betida O‘zbekiston Respublikasi maydoni 448 924 km² (to‘rt yuz qirq sakkiz ming to‘qqiz yuz yigirma to‘rt) ekani keltirilgan.",
                            "Har bir xonadagi raqam o‘z o‘rniga ko‘ra qiymatga ega: 345 790 sonida o‘n minglar xonasidagi 4 raqamini 3 taga orttirsak, son 30 000 ga ortib 375 790 bo‘ladi (6-bet).",
                            "Amal hadlari nomlarini aniq bilish murakkab ifoda va tenglamalarni yechishga yordam beradi: qo‘shiluvchi + qo‘shiluvchi = yig‘indi; kamayuvchi − ayriluvchi = ayirma; ko‘paytuvchi · ko‘paytuvchi = ko‘paytma; bo‘linuvchi : bo‘luvchi = bo‘linma (13-bet).",
                        ],
                        "key_rules": [
                            "Ko‘p xonali sonlar o‘ngdan chapga har 3 ta raqamdan iborat sinflarga (birlar, minglar, millionlar) ajratiladi.",
                            "Sonda nechta to‘liq minglik borligini bilish uchun o‘ngdagi oxirgi 3 ta raqam (birlar sinfi) tashlab o‘qiladi.",
                            "Noma’lum kamayuvchi = ayirma + ayriluvchi; noma’lum ayriluvchi = kamayuvchi − ayirma.",
                        ],
                        "examples": [
                            {"title": "Darslikdan misol (5–6-betlar)", "text": "O‘zbekiston chegaralari umumiy uzunligi 6 221 km — bunda 6 ta to‘liq minglik bor. 7 million 230 minglik 45 birlik = 7 230 045."},
                            {"title": "Xonani o‘zgartirish (6-bet)", "text": "150 780 sonida yuzlar xonasidagi 7 ni 4 taga kamaytirsak: 150 380 hosil bo‘ladi."},
                        ],
                        "quiz": [
                            q(
                                "«7 million, 230 minglik va 45 birlik»dan iborat son qaysi qatorda to‘g‘ri yozilgan (6-bet)?",
                                "7 230 045",
                                ["7 230 450", "723 045", "70 230 045"],
                                "Birlar sinfida yuzlik yo‘qligi uchun yuzlar o‘rniga 0 yoziladi: 7 230 045.",
                            ),
                            q(
                                "345 790 sonida o‘n minglar xonasidagi raqamni 3 taga orttirsak qaysi son hosil bo‘ladi (6-bet)?",
                                "375 790",
                                ["645 790", "348 790", "345 820"],
                                "345 790 da o‘n minglar xonasida 4 turibdi; 4 + 3 = 7 bo‘lib, son 375 790 ga aylanadi.",
                            ),
                            q(
                                "448 924 sonida jami nechta TO‘LIQ minglik mavjud?",
                                "448 ta",
                                ["4 ta", "48 ta", "924 ta"],
                                "Birlar sinfidagi oxirgi uchta raqamni (924) olib tashlasak, 448 ta to‘liq minglik qoladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Harakat va ish unumdorligiga doir masalalar hamda formulalar",
                        "summary": "Yo‘l, tezlik va vaqt formulasi (s = v · t) hamda bajarilgan ish va unumdorlik (A = v · t).",
                        "book_page": "16–24-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Kattaliklar orasidagi bog‘lanishni harflar yordamida yozilgan tenglik formula deyiladi (19-bet). Harakatga doir masalalarda bosib o‘tilgan yo‘l (s) tezlik (v) bilan vaqtning (t) ko‘paytmasiga teng: s = v · t. Bundan tezlik v = s : t va vaqt t = s : v topiladi.",
                            "Ikki jism bir-biriga qarab (qarama-qarshi) harakatlanganda ularning yaqinlashish tezligi tezliklar yig‘indisiga teng bo‘ladi: v_yaq = v₁ + v₂.",
                            "Ish unumdorligi (v) — vaqt birligi (1 soat, 1 kun) ichida bajarilgan ish miqdoridir. Jami bajarilgan ish (A) unumdorlikni ish vaqtiga ko‘paytirib topiladi: A = v · t (22-bet).",
                        ],
                        "key_rules": [
                            "Yo‘l formulasi: s = v · t; Tezlik: v = s : t; Vaqt: t = s : v.",
                            "Qarama-qarshi harakatda yaqinlashish tezligi: v = v₁ + v₂.",
                            "Ish unumdorligi formulasi: A = v · t (bunda A — jami ish, v — unumdorlik, t — vaqt).",
                        ],
                        "examples": [
                            {"title": "Harakat masalasi (16-bet)", "text": "Tezyurar poyezd 120 km/soat tezlik bilan 3 soatda s = 120 × 3 = 360 km yo‘l bosadi."},
                            {"title": "Ish unumdorligi (22-bet)", "text": "Usta 4 soatda 60 ta detal yasasa, uning unumdorligi v = 60 : 4 = 15 detal/soat."},
                        ],
                        "quiz": [
                            q(
                                "Avtomobil 3 soatda 240 km masofani bir tekis bosib o‘tdi. Avtomobilning tezligini toping.",
                                "80 km/soat",
                                ["720 km/soat", "70 km/soat", "90 km/soat"],
                                "v = s : t = 240 : 3 = 80 km/soat.",
                            ),
                            q(
                                "Birinchi usta soatiga 12 ta, ikkinchi usta soatiga 15 ta buyum tayyorlaydi. Ular birgalikda 4 soatda nechta buyum tayyorlaydi?",
                                "108 ta",
                                ["27 ta", "96 ta", "100 ta"],
                                "Birgalikdagi unumdorlik: 12 + 15 = 27 ta/soat. 4 soatda: A = 27 × 4 = 108 ta.",
                            ),
                            q(
                                "Ikki shahardan bir vaqtda bir-biriga qarab 65 km/soat va 75 km/soat tezlik bilan ikki mashina yo‘lga chiqdi va 2 soatdan keyin uchrashdi. Shaharlar orasidagi masofa qancha?",
                                "280 km",
                                ["140 km", "260 km", "300 km"],
                                "Yaqinlashish tezligi: 65 + 75 = 140 km/soat. Masofa: s = 140 × 2 = 280 km.",
                            ),
                        ],
                    },
                    {
                        "title": "Tenglamalar, tengsizliklar hamda yuza va perimetr",
                        "summary": "Murakkabroq tenglamalar, qo‘sh tengsizliklar hamda to‘g‘ri to‘rtburchak va kvadrat yuzi-perimetri.",
                        "book_page": "25–36-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ikki amaldan iborat tenglamani yechishda oxirgi bajariladigan amalga ko‘ra noma’lum qism ajratib olinadi: masalan, (x − 40) · 5 = 200 tenglamada (x − 40) noma’lum ko‘paytuvchi bo‘lib, x − 40 = 200 : 5 = 40, bundan x = 80.",
                            "Tengsizlikning yechimlari deb, noma’lum o‘rniga qo‘yganda to‘g‘ri sonli tengsizlik hosil qiladigan sonlarga aytiladi (masalan, 4 < x ≤ 7 shartni qanoatlantiruvchi natural sonlar: 5, 6, 7).",
                            "Tomonlari a va b bo‘lgan to‘g‘ri to‘rtburchakning perimetri P = 2 · (a + b), yuzi esa S = a · b formula bilan hisoblanadi. Kvadratning perimetri P = 4 · a, yuzi S = a · a ga teng (34-bet).",
                        ],
                        "key_rules": [
                            "To‘g‘ri to‘rtburchak perimetri: P = 2 · (a + b); yuzi: S = a · b.",
                            "Kvadrat perimetri: P = 4 · a; yuzi: S = a · a.",
                            "1 m² = 100 dm² = 10 000 cm²; 1 ar (sotix) = 100 m²; 1 gektar (ga) = 10 000 m².",
                        ],
                        "examples": [
                            {"title": "Tenglama (25-bet)", "text": "360 : (x + 12) = 18  =>  x + 12 = 360 : 18 = 20  =>  x = 8."},
                            {"title": "Yuza va perimetr (34-bet)", "text": "Bo‘yi 15 m va eni 8 m bog‘ning yuzi S = 15 × 8 = 120 m², perimetri P = 2 × (15 + 8) = 46 m."},
                        ],
                        "quiz": [
                            q(
                                "Perimetri 36 cm bo‘lgan kvadratning yuzini toping.",
                                "81 cm²",
                                ["36 cm²", "72 cm²", "64 cm²"],
                                "Kvadrat tomoni a = 36 : 4 = 9 cm. Uning yuzi S = 9 × 9 = 81 cm².",
                            ),
                            q(
                                "(x + 25) · 4 = 200 tenglamaning ildizini toping.",
                                "25",
                                ["50", "75", "35"],
                                "x + 25 = 200 : 4 = 50; bundan x = 50 − 25 = 25.",
                            ),
                            q(
                                "12 < n < 16 qo‘sh tengsizlikni qanoatlantiruvchi barcha natural sonlar yig‘indisini toping.",
                                "42",
                                ["28", "56", "39"],
                                "Bu oraliqdagi natural sonlar: 13, 14 va 15. Ularning yig‘indisi: 13 + 14 + 15 = 42.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi: Ko‘p xonali sonlar va formulalar",
                "midterm_description": "Ko‘p xonali sonlar, harakat, unumdorlik, tenglamalar va yuza-perimetr yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "1, 8, 9 raqamlaridan (raqamlarni takrorlamasdan) tuzilgan eng katta va eng kichik uch xonali sonlar ayirmasini toping.",
                        "792",
                        ["801", "782", "810"],
                        "Eng kattasi 981, eng kichigi 189. Ayirmasi: 981 − 189 = 792.",
                    ),
                    q(
                        "Yuzi 96 m², bo‘yi 12 m bo‘lgan to‘g‘ri to‘rtburchak shaklidagi xonaning perimetrini toping.",
                        "40 m",
                        ["20 m", "48 m", "36 m"],
                        "Eni b = 96 : 12 = 8 m. Perimetri P = 2 × (12 + 8) = 40 m.",
                    ),
                    q(
                        "Piyoda 5 km/soat tezlik bilan 20 km yo‘lni necha soatda bosib o‘tadi?",
                        "4 soatda",
                        ["15 soatda", "100 soatda", "5 soatda"],
                        "t = s : v = 20 : 5 = 4 soat.",
                    ),
                    q(
                        "500 − 240 : (12 − 4) ifodaning qiymatini hisoblang.",
                        "470",
                        ["32", "480", "460"],
                        "12 − 4 = 8; 240 : 8 = 30; 500 − 30 = 470.",
                    ),
                ],
            },
            {
                "title": "2-bob. Bo‘luvchilar, karralilar va bo‘linish alomatlari",
                "description": "Sonning bo‘luvchilari va karralilari hamda 10, 5, 2, 3, 9 va 4 ga bo‘linish alomatlari.",
                "page_range": "37–65-betlar",
                "lessons": [
                    {
                        "title": "Bo‘luvchilar va karralilar. 10, 5 va 2 ga bo‘linish alomatlari",
                        "summary": "Bo‘luvchi va karrali tushunchasi hamda oxirgi raqamga ko‘ra 10, 5 va 2 ga bo‘linish.",
                        "book_page": "37–48-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Agar a natural son b natural songa qoldiqsiz bo‘linsa, b soni a ning bo‘luvchisi, a soni esa b ning karralisi deyiladi (37-bet). Masalan, 18 sonining bo‘luvchilari: 1, 2, 3, 6, 9, 18 (6 ta); 7 sonining dastlabki karralilari: 7, 14, 21, 28...",
                            "Sonni bo‘lmasdan turib qoldiqsiz bo‘linishini aniqlash qoidalari bo‘linish alomatlari deyiladi: oxiri 0 raqami bilan tugagan sonlar 10 ga bo‘linadi (250, 4700); oxiri 0 yoki 5 raqami bilan tugagan sonlar 5 ga bo‘linadi (135, 640).",
                            "Oxiri juft raqam (0, 2, 4, 6, 8) bilan tugagan barcha sonlar juft sonlar bo‘lib, ular 2 ga qoldiqsiz bo‘linadi (46-bet). Oxiri 1, 3, 5, 7, 9 bilan tugagan sonlar toq sonlardir.",
                        ],
                        "key_rules": [
                            "1 soni har qanday natural sonning bo‘luvchisidir; sonning eng katta bo‘luvchisi o‘ziga teng.",
                            "10 ga bo‘linish alomati: son 0 raqami bilan tugaydi.",
                            "5 ga bo‘linish alomati: son 0 yoki 5 bilan tugaydi; 2 ga bo‘linish alomati: son 0, 2, 4, 6 yoki 8 bilan tugaydi.",
                        ],
                        "examples": [
                            {"title": "Bo‘luvchilar (37-bet)", "text": "12 ning barcha bo‘luvchilari: 1, 2, 3, 4, 6, 12."},
                            {"title": "Umumiy alomat (40–46-betlar)", "text": "380 soni ham 2 ga, ham 5 ga, ham 10 ga bo‘linadi, chunki u 0 bilan tugagan."},
                        ],
                        "quiz": [
                            q(
                                "15 sonining barcha natural bo‘luvchilari to‘liq yozilgan qatorni toping.",
                                "1, 3, 5, 15",
                                ["3, 5, 10, 15", "1, 2, 5, 15", "15, 30, 45, 60"],
                                "15 soni faqat 1, 3, 5 va 15 ga qoldiqsiz bo‘linadi (15, 30, 45 esa 15 ning karralilaridir).",
                            ),
                            q(
                                "Quyidagi sonlardan qaysi biri ham 2 ga, ham 5 ga qoldiqsiz bo‘linadi?",
                                "740",
                                ["745", "742", "755"],
                                "Ham 2 ga, ham 5 ga bo‘linadigan son 10 ga karrali bo‘lib, 0 raqami bilan tugashi shart: 740.",
                            ),
                            q(
                                "Quyidagi sonlardan qaysi biri 5 ga qoldiqsiz bo‘linadi, lekin 10 ga bo‘linmaydi?",
                                "485",
                                ["480", "482", "490"],
                                "5 bilan tugagan son (485) 5 ga bo‘linadi, ammo 0 bilan tugamagani uchun 10 ga bo‘linmaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "3 va 9 ga bo‘linish alomatlari",
                        "summary": "Raqamlar yig‘indisiga qarab sonning 3 ga va 9 ga bo‘linishini tekshirish.",
                        "book_page": "49–54-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "3 va 9 ga bo‘linish alomatlari oxirgi raqamga emas, balki sondagi barcha raqamlar yig‘indisiga bog‘liq! Agar natural sonning raqamlari yig‘indisi 3 ga bo‘linsa, shu sonning o‘zi ham 3 ga qoldiqsiz bo‘linadi (49-bet). Masalan, 534 da 5+3+4=12, 12 soni 3 ga bo‘lingani uchun 534 ham 3 ga bo‘linadi (534 : 3 = 178).",
                            "Agar sonning raqamlari yig‘indisi 9 ga bo‘linsa, u holda sonning o‘zi ham 9 ga qoldiqsiz bo‘linadi (52-bet). Masalan, 7 254 da 7+2+5+4=18, 18 soni 9 ga bo‘lingani uchun 7 254 ham 9 ga bo‘linadi.",
                            "E’tibor bering: 9 ga bo‘linadigan har qanday son albatta 3 ga ham bo‘linadi, ammo 3 ga bo‘linadigan har bir son 9 ga bo‘linavermaydi (masalan, 15 soni 3 ga bo‘linadi, lekin 9 ga bo‘linmaydi).",
                        ],
                        "key_rules": [
                            "3 ga bo‘linish alomati: sonning raqamlari yig‘indisi 3 ga bo‘linishi kerak.",
                            "9 ga bo‘linish alomati: sonning raqamlari yig‘indisi 9 ga bo‘linishi kerak.",
                            "9 ga karrali har bir son 3 ga ham karralidir.",
                        ],
                        "examples": [
                            {"title": "Raqam tanlash (52-bet)", "text": "4*6 soni 9 ga bo‘linishi uchun * o‘rniga 8 qo‘yamiz, chunki 4 + 8 + 6 = 18."},
                            {"title": "Tekshirish", "text": "831 -> 8+3+1=12 -> 3 ga bo‘linadi, 9 ga bo‘linmaydi."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi sonlardan qaysi biri 9 ga qoldiqsiz bo‘linadi?",
                                "6 435",
                                ["6 432", "5 123", "4 400"],
                                "6 435 sonining raqamlari yig‘indisi: 6 + 4 + 3 + 5 = 18; 18 soni 9 ga bo‘linadi.",
                            ),
                            q(
                                "«2 7*4» to‘rt xonali soni 3 ga qoldiqsiz bo‘linishi uchun yulduzcha (*) o‘rniga qaysi eng kichik raqamni qo‘yish kerak?",
                                "2",
                                ["0", "1", "4"],
                                "Ma’lum raqamlar yig‘indisi: 2 + 7 + 4 = 13. 13 ga eng kichik 2 ni qo‘shsak 15 chiqadi va 15 soni 3 ga bo‘linadi.",
                            ),
                            q(
                                "Ham 2 ga, ham 3 ga (ya’ni 6 ga) qoldiqsiz bo‘linadigan sonni toping.",
                                "534",
                                ["535", "532", "531"],
                                "534 juft son (2 ga bo‘linadi) va raqamlari yig‘indisi 5+3+4=12 (3 ga bo‘linadi).",
                            ),
                        ],
                    },
                    {
                        "title": "4 ga bo‘linish alomati va amaliy masalalar",
                        "summary": "Oxirgi ikki raqamga ko‘ra 4 ga bo‘linishni aniqlash va bo‘linishga oid matnli masalalar.",
                        "book_page": "55–65-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "100 soni 4 ga qoldiqsiz bo‘lingani (100 = 25 × 4) sababli har qanday to‘liq yuzliklar ham 4 ga qoldiqsiz bo‘linadi. Shu bois sonning 4 ga bo‘linishi faqat uning oxirgi ikkita raqamiga bog‘liq!",
                            "55-betdagi qoidaga ko‘ra, agar sonning oxirgi ikkita raqami 00 bo‘lsa yoki oxirgi ikki raqamidan tuzilgan ikki xonali son 4 ga bo‘linsa, berilgan ko‘p xonali son ham 4 ga qoldiqsiz bo‘linadi (masalan: 7 900, 5 324, 18 136).",
                            "Bo‘linish alomatlari xarid hisob-kitoblarida va taqsimlash masalalarida juda qo‘l keladi: masalan, 4 ta bir xil kitob uchun jami to‘lov 134 000 so‘m bo‘lishi mumkinmi? Oxirgi ikki raqam 00 — ha, har biri 33 500 so‘mdan to‘g‘ri keladi!",
                        ],
                        "key_rules": [
                            "4 ga bo‘linish alomati: son 00 bilan tugasa yoki oxirgi ikki raqami hosil qilgan son 4 ga bo‘linsa.",
                            "Kabisa yili (366 kunlik yil) raqami ham 4 ga bo‘linish alomati orqali tekshiriladi (masalan, 2024, 2028).",
                            "Toq son hech qachon 4 ga qoldiqsiz bo‘linmaydi.",
                        ],
                        "examples": [
                            {"title": "4 ga bo‘linish (55-bet)", "text": "91 728 -> oxirgi ikki raqami 28 (28 : 4 = 7) -> demak 91 728 soni 4 ga bo‘linadi."},
                            {"title": "Bo‘linmaydigan misol", "text": "4 518 juft bo‘lsa ham oxirgi ikki raqami 18 soni 4 ga bo‘linmagani uchun 4 518 ham 4 ga bo‘linmaydi."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi sonlardan qaysi biri 4 ga qoldiqsiz bo‘linadi (55-bet)?",
                                "37 532",
                                ["37 514", "37 522", "37 535"],
                                "37 532 sonining oxirgi ikki raqami — 32; 32 : 4 = 8 bo‘lgani uchun butun son 4 ga bo‘linadi.",
                            ),
                            q(
                                "Quyidagi yillardan qaysi biri 4 ga qoldiqsiz bo‘linadigan kabisa yili hisoblanadi?",
                                "2028-yil",
                                ["2025-yil", "2026-yil", "2027-yil"],
                                "2028 sonining oxirgi ikki raqami 28 bo‘lib, 28 : 4 = 7.",
                            ),
                            q(
                                "9 ga ham, 4 ga ham bir vaqtda qoldiqsiz bo‘linadigan sonni toping.",
                                "720",
                                ["710", "738", "704"],
                                "720 da 7+2+0=9 (9 ga bo‘linadi) va oxirgi ikki raqami 20 (20 : 4 = 5, 4 ga bo‘linadi).",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi: Bo‘linish alomatlari",
                "midterm_description": "Bo‘luvchi, karrali hamda 2, 3, 4, 5, 9, 10 ga bo‘linish alomatlari yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "24 sonining barcha natural bo‘luvchilari nechta?",
                        "8 ta (1, 2, 3, 4, 6, 8, 12, 24)",
                        ["6 ta", "4 ta", "10 ta"],
                        "24 ning bo‘luvchilari: 1, 2, 3, 4, 6, 8, 12 va 24 — jami 8 ta.",
                    ),
                    q(
                        "8 ga karrali bo‘lgan, 30 dan katta va 50 dan kichik barcha sonlarni toping.",
                        "32, 40, 48",
                        ["30, 38, 46", "32, 36, 44", "24, 32, 40"],
                        "8 × 4 = 32, 8 × 5 = 40, 8 × 6 = 48.",
                    ),
                    q(
                        "«5 4*0» soni 9 ga qoldiqsiz bo‘linishi uchun yulduzcha (*) o‘rniga qaysi ikki raqamdan birini qo‘yish mumkin?",
                        "0 yoki 9",
                        ["1 yoki 8", "3 yoki 6", "4 yoki 5"],
                        "5 + 4 + 0 = 9; raqamlar yig‘indisi 9 yoki 18 bo‘lishi uchun * o‘rniga 0 yoki 9 qo‘yiladi.",
                    ),
                    q(
                        "Do‘kondan 9 ta bir xil daftar xarid qilindi. Xaridning umumiy narxi quyidagilardan qaysi biri bo‘lishi MUMKIN?",
                        "40 500 so‘m",
                        ["41 200 so‘m", "38 500 so‘m", "43 000 so‘m"],
                        "Umumiy narx 9 ga bo‘linishi shart: 40 500 da 4+0+5+0+0=9 (har bir daftar 4 500 so‘mdan).",
                    ),
                ],
            },
            {
                "title": "3-bob. To‘plamlar, o‘rta arifmetik va koordinatalar",
                "description": "To‘plam elementlari, o‘rta arifmetik va chastota, parallel-perpendikulyar chiziqlar hamda koordinata nuri va burchagi.",
                "page_range": "66–92-betlar",
                "lessons": [
                    {
                        "title": "To‘plamlar va ma’lumotlarni taqdim etish usullari",
                        "summary": "To‘plam va uning elementlari, bo‘sh to‘plam hamda ma’lumotlarni jadval ko‘rinishida tartiblash.",
                        "book_page": "66–71-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Umumiy xossaga ega bo‘lgan obyektlar yig‘indisi to‘plam deyiladi, to‘plamni tashkil etuvchi har bir obyekt esa to‘plamning elementi deb ataladi (66-bet). To‘plam bosh lotin harfi va jingalak qavslar yordamida yoziladi: A = {2, 4, 6, 8}.",
                            "To‘plamda elementlar takrorlab yozilmaydi (masalan, «MATEMATIKA» so‘zidagi harflar to‘plami: {M, A, T, E, I, K} — 6 ta element). Birorta ham elementi bo‘lmagan to‘plam bo‘sh to‘plam (∅) deyiladi.",
                            "To‘plangan ma’lumotlarni oson tahlil qilish uchun ular ro‘yxat, jadval, piktogramma yoki diagramma usullarida taqdim etiladi (69-bet).",
                        ],
                        "key_rules": [
                            "To‘plamda bir xil element faqat bir marta yoziladi.",
                            "Agar B to‘plamning barcha elementlari A to‘plamga ham tegishli bo‘lsa, B to‘plam A ning qism to‘plami deyiladi.",
                            "Birorta ham elementga ega bo‘lmagan to‘plam bo‘sh to‘plam deyiladi.",
                        ],
                        "examples": [
                            {"title": "So‘z harflari to‘plami (67-bet)", "text": "«VATAN» so‘zidagi turli harflar to‘plami: {V, A, T, N} — 4 ta element («A» ikki marta yozilmaydi)."},
                            {"title": "Sonli to‘plam", "text": "10 dan kichik juft natural sonlar to‘plami: {2, 4, 6, 8}."},
                        ],
                        "quiz": [
                            q(
                                "«SAMARQAND» so‘zidagi turli harflar to‘plami nechta elementdan iborat?",
                                "7 ta ({S, A, M, R, Q, N, D})",
                                ["9 ta", "8 ta", "6 ta"],
                                "«SAMARQAND» 9 harfli bo‘lsa ham «A» harfi 3 marta qatnashgan; to‘plamda u 1 marta olinadi: S, A, M, R, Q, N, D — 7 ta.",
                            ),
                            q(
                                "Birorta ham elementi bo‘lmagan to‘plam (masalan, «uchishni biladigan fillar to‘plami») qanday ataladi?",
                                "Bo‘sh to‘plam",
                                ["Cheksiz to‘plam", "Juft to‘plam", "Universal to‘plam"],
                                "66-betga ko‘ra, birorta ham elementi mavjud bo‘lmagan to‘plam bo‘sh to‘plam deyiladi.",
                            ),
                            q(
                                "12 sonining barcha bo‘luvchilari to‘plami qaysi qatorda to‘g‘ri yozilgan?",
                                "{1, 2, 3, 4, 6, 12}",
                                ["{2, 4, 6, 8, 10, 12}", "{1, 3, 6, 12}", "{12, 24, 36}"],
                                "12 sonini qoldiqsiz bo‘ladigan barcha natural sonlar: {1, 2, 3, 4, 6, 12}.",
                            ),
                        ],
                    },
                    {
                        "title": "O‘rta arifmetik va chastota",
                        "summary": "Sonlar to‘plamining o‘rta arifmetigini topish hamda tajriba/kuzatuv ma’lumotlari chastotasi.",
                        "book_page": "72–83-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Bir nechta sonning o‘rta arifmetigi deb, bu sonlar yig‘indisini ularning soniga bo‘lishdan chiqqan bo‘linmaga aytiladi (72-bet). Masalan, 14, 18, 20 va 24 sonlarining o‘rta arifmetigi: (14 + 18 + 20 + 24) : 4 = 76 : 4 = 19.",
                            "Agar o‘rta arifmetik va sonlar nechtaligi ma’lum bo‘lsa, ularning yig‘indisini topish mumkin: Yig‘indi = O‘rta arifmetik × Sonlar miqdori.",
                            "Ma’lumotlar qatorida biror qiymatning necha marta takrorlanib uchrashi shu qiymatning chastotasi deyiladi (75-bet). Masalan, «5, 4, 5, 5, 3, 4, 5» baholar qatorida «5» bahosining chastotasi 4 ga teng.",
                        ],
                        "key_rules": [
                            "O‘rta arifmetik = (Sonlar yig‘indisi) : (Sonlar miqdori).",
                            "O‘rtacha tezlik = (Jami bosib o‘tilgan yo‘l) : (Jami sarflangan vaqt).",
                            "Chastota — ma’lum bir natija yoki qiymatning kuzatuvlar qatorida necha marta takrorlangani (75-bet).",
                        ],
                        "examples": [
                            {"title": "O‘rta arifmetik (72-bet)", "text": "Haftaning 3 kunidagi harorat 22 °C, 25 °C va 28 °C bo‘lsa, o‘rtacha harorat: (22+25+28):3 = 25 °C."},
                            {"title": "Chastota jadvali (75-bet)", "text": "20 ta o‘quvchidan 9 nafari futbolni tanlasa, «futbol» javobining chastotasi — 9."},
                        ],
                        "quiz": [
                            q(
                                "16, 20, 24 va 32 sonlarining o‘rta arifmetigini toping.",
                                "23",
                                ["22", "24", "92"],
                                "Yig‘indi: 16 + 20 + 24 + 32 = 92. Sonlar 4 ta bo‘lgani uchun: 92 : 4 = 23.",
                            ),
                            q(
                                "«4, 5, 3, 5, 4, 5, 5, 4, 5» baholar qatorida «5» bahosining chastotasi nechaga teng (75-bet)?",
                                "5 ga",
                                ["4 ga", "9 ga", "3 ga"],
                                "Qatorda «5» raqami 5 marta qatnashgan, demak uning chastotasi 5 ga teng.",
                            ),
                            q(
                                "Ikki sonning o‘rta arifmetigi 35 ga teng. Agar birinchi son 28 bo‘lsa, ikkinchi sonni toping.",
                                "42",
                                ["32", "70", "38"],
                                "Ikki son yig‘indisi: 35 × 2 = 70. Ikkinchi son: 70 − 28 = 42.",
                            ),
                        ],
                    },
                    {
                        "title": "Parallel va perpendikulyar chiziqlar, koordinata nuri va burchagi",
                        "summary": "Chiziqlarning o‘zaro joylashuvi, birlik kesma hamda koordinata nuri va burchagida nuqtalar.",
                        "book_page": "84–92-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tekislikda kesishmaydigan to‘g‘ri chiziqlar parallel (a || b), 90° to‘g‘ri burchak ostida kesishuvchi to‘g‘ri chiziqlar esa perpendikulyar (a ⊥ b) belgisi bilan yoziladi (84-bet).",
                            "Boshlang‘ich nuqtasi O(0), yo‘nalishi va tanlangan birlik kesmasi bor nur koordinata nuri deyiladi (87-bet). Koordinata nurida o‘ngroqda joylashgan nuqtaga kattaroq son mos keladi; A(3) va B(11) nuqtalar orasidagi masofa 11 − 3 = 8 birlik kesmaga teng.",
                            "Umumiy O(0; 0) boshiga ega o‘zaro perpendikulyar Ox (abssissa — gorizontal) va Oy (ordinata — vertikal) nurlari koordinata burchagini tashkil etadi (90-bet). Nuqta koordinatasi M(x; y) tartiblangan juftlikda yoziladi.",
                        ],
                        "key_rules": [
                            "Belgilanishi: a || b — parallel to‘g‘ri chiziqlar; a ⊥ b — perpendikulyar to‘g‘ri chiziqlar.",
                            "Koordinata nurida A(a) va B(b) (b > a) nuqtalar orasidagi masofa (b − a) birlik kesmaga teng.",
                            "Koordinata burchagida K(x; y) nuqtaning birinchi koordinatasi gorizontal Ox nurdan, ikkinchisi vertikal Oy nurdan olinadi.",
                        ],
                        "examples": [
                            {"title": "Koordinata nuri (87-bet)", "text": "Birlik kesma 2 cm bo‘lsa, C(6) nuqta O(0) boshidan 6 × 2 = 12 cm masofada turadi."},
                            {"title": "Koordinata burchagi (90-bet)", "text": "A(2; 5), B(6; 5), C(6; 1), D(2; 1) nuqtalarni tutashtirsak kvadrat hosil bo‘ladi."},
                        ],
                        "quiz": [
                            q(
                                "Koordinata nurida A(7) va B(19) nuqtalar orasida nechta birlik kesma bor?",
                                "12 ta",
                                ["26 ta", "11 ta", "13 ta"],
                                "19 − 7 = 12 birlik kesma.",
                            ),
                            q(
                                "«a va b to‘g‘ri chiziqlar o‘zaro perpendikulyar» jumlasi matematik belgilar bilan qanday yoziladi (84-bet)?",
                                "a ⊥ b",
                                ["a || b", "a ≈ b", "a > b"],
                                "84-betga ko‘ra, ⊥ belgisi perpendikulyarlikni, || belgisi esa parallellikni bildiradi.",
                            ),
                            q(
                                "Koordinata burchagida P(0; 6) nuqta qayerda joylashgan?",
                                "Vertikal Oy o‘qi ustida, 6 birlik yuqorida",
                                ["Gorizontal Ox o‘qi ustida, 6 birlik o‘ngda", "Koordinata boshida (0; 0)", "6 birlik o‘ngda va 6 birlik yuqorida"],
                                "x = 0 va y = 6 bo‘lgani uchun nuqta vertikal Oy nuri ustida yotadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi: To‘plamlar, o‘rta arifmetik va koordinata",
                "midterm_description": "To‘plamlar, o‘rta arifmetik, chastota va koordinata burchagi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Uchta sonning o‘rta arifmetigi 20 ga teng. Birinchi son 15, ikkinchi son 22 bo‘lsa, uchinchi sonni toping.",
                        "23",
                        ["21", "18", "25"],
                        "Uchta son yig‘indisi: 20 × 3 = 60. Uchinchi son: 60 − (15 + 22) = 60 − 37 = 23.",
                    ),
                    q(
                        "Poyezd dastlabki 2 soatda 80 km/soat tezlik bilan, keyingi 3 soatda 90 km/soat tezlik bilan yurdi. Poyezdning butun yo‘ldagi o‘rtacha tezligini toping.",
                        "86 km/soat",
                        ["85 km/soat", "88 km/soat", "84 km/soat"],
                        "Jami yo‘l: 2×80 + 3×90 = 160 + 270 = 430 km. Jami vaqt: 2 + 3 = 5 soat. O‘rtacha tezlik: 430 : 5 = 86 km/soat.",
                    ),
                    q(
                        "Koordinata nurida birlik kesma 3 cm ga teng. M(4) va N(9) nuqtalar orasidagi masofa necha santimetr?",
                        "15 cm",
                        ["5 cm", "27 cm", "12 cm"],
                        "Birlik kesmalar soni: 9 − 4 = 5 ta. Har biri 3 cm bo‘lgani uchun: 5 × 3 = 15 cm.",
                    ),
                    q(
                        "A = {1, 3, 5, 7, 9} to‘plam qanday sonlardan tashkil topgan?",
                        "Bir xonali toq natural sonlardan",
                        ["Bir xonali juft sonlardan", "3 ga bo‘linadigan sonlardan", "Ikki xonali sonlardan"],
                        "1, 3, 5, 7, 9 — barcha bir xonali toq natural sonlardir.",
                    ),
                ],
            },
            {
                "title": "4-bob. Diagrammalar, grafiklar va Venn diagrammasi",
                "description": "Ustunli va chiziqli diagrammalar, o‘zgarish va harakat grafiklari, Venn diagrammasi hamda ekologik masalalar.",
                "page_range": "93–125-betlar",
                "lessons": [
                    {
                        "title": "Ustunli va chiziqli diagrammalar bilan ishlash",
                        "summary": "Diagramma shkalasini o‘qish, miqdorlarni taqqoslash va farqni hisoblash.",
                        "book_page": "93–101-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ustunli diagrammada miqdorlar vertikal yoki gorizontal ustunlar balandligi orqali tasvirlanadi (93-bet). Har bir ustun qiymatini aniqlash uchun uning uchidan vertikal o‘qdagi shkalaga gorizontal chiziq olib borib o‘qiladi.",
                            "Chiziqli diagrammalar esa miqdorlarning vaqt davomida qanday o‘sib yoki kamayib borganini yaqqol ko‘rsatish uchun juda qulaydir (96-bet): nuqtalar ketma-ket kesmalar bilan tutashtiriladi.",
                            "Diagramma asosidagi amaliy masalalarda eng katta va eng kichik ko‘rsatkichlar farqi (o‘zgarish kengligi), jami yig‘indi hamda o‘rtacha qiymat tez va aniq topiladi.",
                        ],
                        "key_rules": [
                            "Ustunli diagramma turli obyektlar miqdorini o‘zaro taqqoslash uchun qulay.",
                            "Chiziqli diagramma biror jarayonning vaqt bo‘yicha o‘zgarishini (harorat, hosildorlik) ko‘rsatish uchun qulay.",
                            "Diagrammani o‘qishdan avval o‘qdagi bitta katak (bo‘linma) qancha birlikka tengligini aniqlash shart.",
                        ],
                        "examples": [
                            {"title": "Maktab kutubxonasi diagrammasi (94-bet)", "text": "Dushanba — 40 ta, Seshanba — 55 ta, Chorshanba — 45 ta, Payshanba — 60 ta kitob olindi; jami 200 ta."},
                            {"title": "Chiziqli diagramma (96-bet)", "text": "Chiziq yuqoriga ko‘tarilsa miqdor o‘sganini, pastga tushsa kamayganini bildiradi."},
                        ],
                        "quiz": [
                            q(
                                "Havo haroratining hafta kunlari davomida qanday ko‘tarilib va pasayib borganini tasvirlash uchun qaysi ko‘rinish eng qulay (96-bet)?",
                                "Chiziqli diagramma (yoki grafik)",
                                ["Faqat bitta son", "Bo‘sh to‘plam", "Perpendikulyar belgi"],
                                "96-betga ko‘ra, chiziqli diagramma vaqt davomidagi o‘sish va pasayishni aniq ko‘rsatadi.",
                            ),
                            q(
                                "Ustunli diagrammada bitta bo‘linma 25 taga teng. Balandligi 6 ta bo‘linmaga teng ustun qanday qiymatni bildiradi?",
                                "150",
                                ["125", "175", "31"],
                                "6 × 25 = 150.",
                            ),
                            q(
                                "To‘rt chorakda yig‘ilgan makulatura diagrammasida 1-chorak 120 kg, 2-chorak 150 kg, 3-chorak 130 kg, 4-chorak 200 kg bo‘lsa, bir yilda o‘rtacha har chorakda necha kg yig‘ilgan?",
                                "150 kg",
                                ["600 kg", "140 kg", "160 kg"],
                                "Jami: 120 + 150 + 130 + 200 = 600 kg. O‘rtacha: 600 : 4 = 150 kg.",
                            ),
                        ],
                    },
                    {
                        "title": "Grafiklar va harakat grafigini tahlil qilish",
                        "summary": "Ikki kattalik bog‘liqligi grafigi, dam olish (to‘xtash) oralig‘i va tezlikni grafikdan topish.",
                        "book_page": "102–110-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Grafik — bir kattalikning ikkinchi kattalikka (masalan, masofaning vaqtga) bog‘liqligini koordinata burchagida chiziq yordamida tasvirlashdir (102-bet). Harakat grafigida gorizontal o‘qqa vaqt (t), vertikal o‘qqa bosib o‘tilgan masofa (s) qo‘yiladi.",
                            "Agar harakat grafigining biror qismi gorizontal (vaqt o‘qiga parallel, yotiq) chiziqdan iborat bo‘lsa, bu vaqt o‘tayotganini, lekin masofa o‘zgarmayotganini — ya’ni yo‘lovchi to‘xtab dam olganini bildiradi!",
                            "Grafik chizig‘i qanchalik tik yuqoriga ko‘tarilsa, jismning tezligi shunchalik katta bo‘ladi.",
                        ],
                        "key_rules": [
                            "Harakat grafigida gorizontal o‘qda vaqt (soat, daqiqa), vertikal o‘qda masofa (km, m) tasvirlanadi.",
                            "Grafikdagi yotiq (gorizontal) kesma jism to‘xtab turgan vaqt oralig‘ini bildiradi.",
                            "Ma’lum vaqt oralig‘idagi tezlikni topish uchun bosib o‘tilgan masofa o‘sha vaqtga bo‘linadi.",
                        ],
                        "examples": [
                            {"title": "Sayyoh grafigi (103-bet)", "text": "Sayyoh 2 soatda 10 km yurdi, keyin 1 soat dam oldi (masofa 10 km ligicha qoldi), so‘ng yana 2 soatda 8 km yurdi."},
                            {"title": "Tezlikni topish", "text": "Grafikda (0; 0) dan (3; 180) ga to‘g‘ri chiziq tortilgan bo‘lsa, tezlik v = 180 : 3 = 60 km/soat."},
                        ],
                        "quiz": [
                            q(
                                "Harakat grafigida chiziq vaqt o‘qiga parallel (gorizontal yotiq) bo‘lib qolgan bo‘lsa, bu nimani anglatadi?",
                                "Jism to‘xtab turganini (vaqt o‘tmoqda, lekin masofa o‘zgarmayapti)",
                                ["Jism eng katta tezlikda uchayotganini", "Vaqt to‘xtab qolganini", "Jism ikki barobar tezlashganini"],
                                "102–105-betlarga ko‘ra, masofa o‘zgarmay vaqt o‘tadigan gorizontal qism to‘xtash (dam olish) vaqtini ko‘rsatadi.",
                            ),
                            q(
                                "Velosipedchi grafigi 0 soatda 0 km, 2 soatda 30 km nuqtadan o‘tgan. Uning tezligi necha km/soat?",
                                "15 km/soat",
                                ["30 km/soat", "60 km/soat", "12 km/soat"],
                                "v = s : t = 30 : 2 = 15 km/soat.",
                            ),
                            q(
                                "Sayyoh uydan chiqib 2 soatda 8 km yurdi, 1 soat dam oldi va yana 1 soatda 4 km yurdi. U jami necha soatda necha km masofaga yetdi?",
                                "4 soatda 12 km masofaga",
                                ["3 soatda 12 km masofaga", "4 soatda 13 km masofaga", "2 soatda 8 km masofaga"],
                                "Jami vaqt: 2 + 1 + 1 = 4 soat. Jami masofa: 8 + 0 + 4 = 12 km.",
                            ),
                        ],
                    },
                    {
                        "title": "Venn diagrammasi va ekologik masalalar",
                        "summary": "Ikki to‘plamning kesishmasi va birlashmasiga oid masalalarni Venn diagrammasida yechish.",
                        "book_page": "111–123-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "To‘plamlar orasidagi munosabatni ustma-ust kesishgan aylanalar (halqalar) yordamida ko‘rgazmali tasvirlash usuli ingliz olimi Jon Venn sharafiga Venn diagrammasi deb ataladi (111-bet).",
                            "Ikki aylananing umumiy ustma-ust tushgan qismi to‘plamlarning kesishmasi (A ∩ B) bo‘lib, har ikkala xossaga birdek ega elementlarni o‘z ichiga oladi. Ikki aylanadagi barcha elementlarning umumiy to‘plami esa birlashma (A ∪ B) deyiladi.",
                            "Muhim formula: ikki to‘garakka qatnashuvchilarning umumiy sonini topishda har bir to‘garak a’zolari qo‘shilib, ikkala to‘garakka ham boradiganlar (kesishma) ikki marta sanalib qolmasligi uchun bir marta ayriladi! Darslik yakunida Orol dengizi, daraxt ekish va suvni tejashga oid ekologik masalalar ham shu bilimlarni hayotga tatbiq etadi (120-bet).",
                        ],
                        "key_rules": [
                            "Venn diagrammasining umumiy o‘rta qismi (kesishma) har ikkala to‘plamga ham tegishli elementlarni bildiradi.",
                            "Jami elementlar soni: n(A ∪ B) = n(A) + n(B) − n(A ∩ B).",
                            "Faqat A to‘plamga tegishlilar soni: n(A) − n(A ∩ B).",
                        ],
                        "examples": [
                            {"title": "To‘garaklar masalasi (111–114-betlar)", "text": "Sinfda 18 o‘quvchi ingliz tiliga, 14 o‘quvchi shaxmatga, 6 nafari ikkalasiga ham qatnashsa, jami: 18 + 14 − 6 = 26 nafar o‘quvchi."},
                            {"title": "Ekologik masala (120-bet)", "text": "1 tonna qog‘oz makulaturasini qayta ishlash 17 ta katta daraxtni kesilishdan saqlab qoladi."},
                        ],
                        "quiz": [
                            q(
                                "Sinfda 16 nafar o‘quvchi suzishga, 13 nafar o‘quvchi futbolga, ulardan 5 nafari har ikkala sportga qatnashadi. Jami necha nafar o‘quvchi sportga qatnashadi (111-bet)?",
                                "24 nafar",
                                ["29 nafar", "34 nafar", "19 nafar"],
                                "Venn diagrammasiga ko‘ra: 16 + 13 − 5 = 24 nafar (5 nafar bola ikki marta hisoblanmasligi uchun bir marta ayriladi).",
                            ),
                            q(
                                "Venn diagrammasida ikkita aylananing ustma-ust tushgan o‘rta qismi nimani bildiradi?",
                                "Har ikkala to‘plamga bir vaqtda tegishli umumiy elementlarni (kesishmani)",
                                ["Hech qaysi to‘plamga kirmaydigan elementlarni", "Faqat birinchi to‘plam elementlarini", "Bo‘sh joyni"],
                                "111-betga ko‘ra, kesishma sohasi har ikki to‘plam uchun umumiy bo‘lgan elementlarni ifodalaydi.",
                            ),
                            q(
                                "1 tonna chiqindi qog‘ozni qayta ishlash 17 ta daraxtni asrab qolsa, maktab o‘quvchilari yig‘gan 4 tonna qog‘oz nechta daraxtni kesilishdan saqlaydi (120-bet)?",
                                "68 ta daraxtni",
                                ["58 ta daraxtni", "21 ta daraxtni", "72 ta daraxtni"],
                                "17 × 4 = 68 ta daraxt.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bob bo‘yicha Oraliq nazorat testi: Diagrammalar, grafiklar va Venn diagrammasi",
                "midterm_description": "Ustunli/chiziqli diagrammalar, harakat grafigi va Venn diagrammasi yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Sinfdagi 28 nafar o‘quvchining hammasi kamida bitta til to‘garagiga boradi: 20 nafari ingliz tiliga, 15 nafari nemis tiliga. Necha nafar o‘quvchi IKKALA til to‘garagiga ham boradi?",
                        "7 nafar",
                        ["5 nafar", "8 nafar", "35 nafar"],
                        "(20 + 15) − 28 = 35 − 28 = 7 nafar o‘quvchi kesishmada (ikkala to‘garakda).",
                    ),
                    q(
                        "Tomchilatib sug‘orish odatiy sug‘orishga nisbatan soatiga 150 litr suvni tejaydi. 8 soatda necha litr suv tejaladi?",
                        "1 200 litr",
                        ["1 000 litr", "900 litr", "1 250 litr"],
                        "150 × 8 = 1 200 litr.",
                    ),
                    q(
                        "Avtobus harakat grafigida 3 soatda 210 km masofa chizilgan bo‘lsa, shu tezlikda 5 soatda necha km yo‘l bosadi?",
                        "350 km",
                        ["315 km", "420 km", "280 km"],
                        "Tezlik v = 210 : 3 = 70 km/soat. 5 soatda: 70 × 5 = 350 km.",
                    ),
                    q(
                        "A = {2, 4, 6, 8, 10} va B = {3, 6, 9, 12} to‘plamlarning kesishmasida (umumiy qismida) qaysi element yoziladi?",
                        "6",
                        ["2 va 3", "10 va 12", "4 va 9"],
                        "Har ikkala to‘plamda ham qatnashgan yagona umumiy son — 6.",
                    ),
                ],
            },
        ],
        "final_title": "4-sinf «Matematika» fanidan Yakuniy nazorat testi",
        "final_description": "4-sinf «Matematika» (I qism) darsligining barcha 39 darsi bo‘yicha 30 daqiqalik yakuniy imtihon.",
        "final_questions": [
            q(
                "23 million, 6 minglik va 190 birlikdan iborat ko‘p xonali sonni toping (6-bet).",
                "23 006 190",
                ["23 060 190", "23 600 190", "2 306 190"],
                "Minglar sinfida 006, birlar sinfida 190 yoziladi: 23 006 190.",
            ),
            q(
                "Qaysi son bir vaqtning o‘zida 2 ga, 3 ga, 5 ga, 9 ga va 10 ga qoldiqsiz bo‘linadi?",
                "4 590",
                ["4 595", "4 580", "4 530"],
                "4 590 soni 0 bilan tugagani uchun 2, 5, 10 ga bo‘linadi; raqamlari yig‘indisi 4+5+9+0=18 bo‘lgani uchun 3 va 9 ga ham bo‘linadi.",
            ),
            q(
                "Quyidagi to‘rt xonali sonlardan qaysi biri 4 ga qoldiqsiz bo‘linadi?",
                "8 764",
                ["8 762", "8 754", "8 718"],
                "8 764 ning oxirgi ikki raqami 64 bo‘lib, 64 : 4 = 16.",
            ),
            q(
                "To‘rtta sonning o‘rta arifmetigi 30 ga teng. Agar ularga 50 soni ham qo‘shilsa, hosil bo‘lgan beshta sonning o‘rta arifmetigi nechaga teng bo‘ladi?",
                "34",
                ["40", "32", "35"],
                "Dastlabki 4 ta son yig‘indisi: 30 × 4 = 120. 50 qo‘shilgach yig‘indi: 120 + 50 = 170. Beshtasining o‘rta arifmetigi: 170 : 5 = 34.",
            ),
            q(
                "Ikki bekatdan bir vaqtda qarama-qarshi yo‘nalishda bir-biridan uzoqlashib 60 km/soat va 80 km/soat tezlikda ikki poyezd jo‘nadi. Agar bekatlar orasida avval 50 km bo‘lgan bo‘lsa, 3 soatdan so‘ng ular orasidagi masofa qancha bo‘ladi?",
                "470 km",
                ["420 km", "370 km", "190 km"],
                "3 soatda uzoqlashgan masofa: (60 + 80) × 3 = 140 × 3 = 420 km. Dastlabki 50 km bilan jami: 420 + 50 = 470 km.",
            ),
            q(
                "To‘g‘ri to‘rtburchakning bo‘yi 16 cm, eni esa bo‘yidan 4 marta qisqa. Shu to‘g‘ri to‘rtburchakning yuzini toping.",
                "64 cm²",
                ["40 cm²", "192 cm²", "32 cm²"],
                "Eni: 16 : 4 = 4 cm. Yuzi: S = 16 × 4 = 64 cm².",
            ),
            q(
                "Sinfdagi 30 o‘quvchidan 19 nafari rasm chizishni, 17 nafari shaxmatni yoqtiradi, 2 nafari esa boshqa mashg‘ulotni tanlagan. Necha nafar o‘quvchi ham rasm, ham shaxmatni yoqtiradi?",
                "8 nafar",
                ["6 nafar", "10 nafar", "4 nafar"],
                "Rasm yoki shaxmatni tanlaganlar: 30 − 2 = 28 nafar. Kesishma: (19 + 17) − 28 = 36 − 28 = 8 nafar.",
            ),
        ],
    },
    # =========================================================================
    # 2. ONA TILI (4-sinf)
    # =========================================================================
    {
        "grade_number": 4,
        "name": "Ona tili",
        "slug": "4-sinf-ona-tili",
        "icon": "pen-tool",
        "color": "#4F46E5",
        "description": "4-sinf «Ona tili» (I qism, M. E. Toirova) darsligi asosida fonetika va imlo, ma’nodosh-zid ma’noli-shakldosh so‘zlar, so‘z tarkibi hamda Ot so‘z turkumi va egalik qo‘shimchalari.",
        "pdf_source": "4-sinf/4-sinf 4-Sinf Ona tili (1-qism).pdf",
        "chapters": [
            {
                "title": "1-bob. Tovushlar, harflar va imlo qoidalari",
                "description": "Unli va undosh tovushlar, yonma-yon unli va undoshlar, talaffuzi va yozilishi farq qiladigan undoshlar hamda tutuq belgisi.",
                "page_range": "6–35-betlar",
                "lessons": [
                    {
                        "title": "Tovushlar va harflar: unli hamda undoshlar",
                        "summary": "6 ta unli va 23 ta undosh harf, o‘zbek lotin alifbosi va yonma-yon kelgan unli-undoshlar imlosi.",
                        "book_page": "6–23-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Nutq tovushlarini talaffuz qilamiz va eshitamiz, harflarni esa yozamiz va ko‘ramiz (9-bet). Hozirgi o‘zbek lotin alifbosida 29 ta harf (26 ta yakka harf va sh, ch, ng harf birikmalari) hamda tutuq belgisi (’) mavjud.",
                            "Og‘iz bo‘shlig‘ida to‘siqqa uchramay, ovoz ishtirokida erkin aytiladigan 6 ta tovush unli tovushlardir: a, o, i, e, u, o‘ (12-bet). Unli tovushlar bo‘g‘in hosil qiladi — so‘zda nechta unli bo‘lsa, shuncha bo‘g‘in bo‘ladi.",
                            "To‘siqqa uchrab shovqin ishtirokida hosil bo‘ladigan tovushlar undosh tovushlardir (17-bet). Ayrim so‘zlarda ikki unli yonma-yon keladi (tabiat, oila, maorif, saodat, matbaa, manfaat) — talaffuzda bir unli o‘zgarsa yoki tushsa ham, yozuvda ikkala unli to‘liq saqlanadi (21-bet).",
                        ],
                        "key_rules": [
                            "Unli harflar 6 ta: a, o, i, e, u, o‘. So‘zda nechta unli bo‘lsa, shuncha bo‘g‘in bor.",
                            "Yonma-yon unlili so‘zlarda har ikki unli saqlab yoziladi: oila, doim, shoir, maorif, manfaat, mutolaa.",
                            "«ng» bitta burun tovushini ifodalovchi harf birikmasidir (ko‘ngil, tong, singil).",
                        ],
                        "examples": [
                            {"title": "Bo‘g‘in va unlilar (12–21-betlar)", "text": "o-i-la (3 ta unli, 3 bo‘g‘in), ta-bi-at (3 bo‘g‘in), mu-to-la-a (4 bo‘g‘in)."},
                            {"title": "Harf va tovush soni", "text": "«tong» so‘zida 4 ta belgidan 3 ta tovush bor: t-o-ng."},
                        ],
                        "quiz": [
                            q(
                                "O‘zbek tilida nechta unli tovush va harf mavjud (12-bet)?",
                                "6 ta (a, o, i, e, u, o‘)",
                                ["5 ta (a, o, i, e, u)", "8 ta", "10 ta"],
                                "12-betga ko‘ra, o‘zbek tilida a, o, i, e, u, o‘ — jami 6 ta unli mavjud.",
                            ),
                            q(
                                "Yonma-yon unlili so‘zlarning barchasi TO‘G‘RI yozilgan qatorni toping (21-bet).",
                                "oila, tabiat, manfaat, mutolaa",
                                ["oyla, tabiyat, manfat, mutola", "oila, tabiyat, manfaat, mutola", "oyla, tabiat, manfat, mutolaa"],
                                "21-betdagi qoidaga ko‘ra, oila, tabiat, manfaat va mutolaa so‘zlarida yonma-yon unlilar tushirilmay va «y» qo‘shilmay yoziladi.",
                            ),
                            q(
                                "«Maorif» so‘zida nechta bo‘g‘in bor?",
                                "3 ta (ma-o-rif)",
                                ["2 ta (mao-rif)", "4 ta", "1 ta"],
                                "So‘zda 3 ta unli (a, o, i) bor, har bir unli alohida bo‘g‘in hosil qiladi: ma-o-rif.",
                            ),
                        ],
                    },
                    {
                        "title": "Talaffuzi va yozilishi farq qiladigan undoshlar",
                        "summary": "So‘z oxirida jarangsizlashuvchi b/p, d/t, v/f, z/s undoshlarini tekshirib yozish.",
                        "book_page": "24–29-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "So‘z oxirida yoki jarangsiz undosh yonida kelgan jarangli undoshlar (b, d, g, v, z, j) ko‘pincha jarangsiz jufti (p, t, k, f, s, ch) kabi eshitiladi: masalan, «kitob» so‘zi «kitop» kabi, «qand» so‘zi «qant» kabi, «avtobus» esa «aftobus» kabi talaffuz qilinadi (24-bet).",
                            "Bunday so‘zlarni xatosiz yozish uchun so‘z oxiriga unli bilan boshlanadigan qo‘shimcha (-i, -im, -ga, -dan emas, balki -i, -imiz, -a) qo‘shib tekshiramiz!",
                            "Masalan: kitob + i = kitobi («b» aniq eshitildi -> kitob); maqsad + im = maqsadim («d» eshitildi -> maqsad); barg + i = bargi («g» -> barg).",
                        ],
                        "key_rules": [
                            "So‘z oxirida b/p, d/t shubhali bo‘lsa, so‘zga unli qo‘shimcha (-i, -im) qo‘shib tekshiriladi.",
                            "Tekshirish namunasi: maktab (maktabi), ozod (ozodlik, ozodi), savod (savodi), javob (javobi).",
                            "O‘rtada jarangsizlashib eshitiladigan so‘zlar asl holicha yoziladi: ijtimoiy, shanba, sunbul, avtobus.",
                        ],
                        "examples": [
                            {"title": "Tekshirish usuli (25-bet)", "text": "hisob -> hisobi, daromad -> daromadi, omad -> omadi, kasb -> kasbi."},
                            {"title": "nb birikmasi", "text": "Talaffuzda «shamba, sumbul, tambal» deyilsa ham, yozuvda «shanba, sunbul, tanbal» yoziladi."},
                        ],
                        "quiz": [
                            q(
                                "Talaffuzi va yozilishi farq qiladigan undoshli so‘zlarning barchasi TO‘G‘RI yozilgan javobni toping (24-bet).",
                                "kitob, maqsad, shanba, avtobus",
                                ["kitop, maqsat, shamba, aftobus", "kitob, maqsat, shamba, avtobus", "kitop, maqsad, shanba, aftobus"],
                                "Unli qo‘shib tekshirganda kitobi (b), maqsadi (d) bo‘ladi; shanba va avtobus asl shaklda yoziladi.",
                            ),
                            q(
                                "So‘z oxirida «b» yoki «p», «d» yoki «t» yozilishini qanday oson tekshirish mumkin?",
                                "So‘z oxiriga unli bilan boshlanuvchi (-i, -im) qo‘shimcha qo‘shib ko‘rish orqali",
                                ["So‘zni juda tez pichirlab aytish orqali", "Oxirgi harfni o‘chirib tashlash orqali", "Bosh harf bilan yozib ko‘rish orqali"],
                                "24–25-betlarga ko‘ra, unli qo‘shimcha qo‘shilganda jarangli undosh o‘z asl tovushini aniq namoyon qiladi.",
                            ),
                            q(
                                "Qaysi qatordagi barcha so‘zlar oxiriga «d» harfi qo‘yiladi?",
                                "oma..., savo..., muro..., ozo...",
                                ["po‘la..., soa..., davla..., san’a...", "makt..., kito..., hiso..., javo...", "dara..., ba..., vaq..."],
                                "Omad (omadi), savod (savodi), murod (murodi), ozod (ozodi) so‘zlari «d» bilan tugaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "Tutuq belgili (’) va undoshlar yonma-yon kelgan so‘zlar imlosi",
                        "summary": "Tutuq belgisining 3 vazifasi, bo‘g‘in ko‘chirish qoidasi hamda qo‘sh va qator undoshlar.",
                        "book_page": "30–35-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tutuq belgisi (’) yozuvda juda muhim vazifalarni bajaradi (30-bet): 1) unlidan keyin kelib uni cho‘zibroq aytishni bildiradi (ma’no, ta’lim, e’lon, a’lo); 2) undoshdan keyin kelib, keyingi unlini oldingi undoshdan ajratib o‘qishni bildiradi (san’at, jur’at, qal’a, mas’ul); 3) «s» va «h» harflarini «sh» harf birikmasidan farqlaydi (Is’hoq, as’hob) hamda so‘z ma’nosini farqlaydi (she’r — nazm, sher — yirtqich hayvon; ta’na — gina, tana — gavda).",
                            "Tutuq belgili so‘zni bo‘g‘inga ko‘chirganda tutuq belgisi har doim oldingi bo‘g‘in oxirida qoldiriladi: ma’-no, ta’-lim, san’-at, qal’-a.",
                            "So‘z o‘rtasida bir xil ikki undosh (qo‘sh undosh: ikki, katta, tabassum, mahalla, grammatika) yoki so‘z oxirida qator undosh (do‘st, go‘sht, past, baxt) kelsa, har ikkala undosh tushirilmay yoziladi (32-bet).",
                        ],
                        "key_rules": [
                            "Tutuq belgisi ma’noni farqlaydi: she’r — sher, sur’at (tezlik) — surat (rasm), da’vo — davo, ta’rif — tarif.",
                            "Bo‘g‘in ko‘chirishda tutuq belgisi oldingi satrda (birinchi bo‘g‘inda) qoladi: e’-lon, jur’-at.",
                            "Qo‘sh undoshli so‘zlar bo‘g‘inga ikki undosh orasidan ajratiladi: mah-al-la emas, ma-hal-la; kat-ta; ik-ki.",
                        ],
                        "examples": [
                            {"title": "Ma’no farqi (30-bet)", "text": "Poyezd katta sur’at (tezlik) bilan keldi. Rassom chiroyli surat (rasm) chizdi."},
                            {"title": "Qo‘sh undoshlar (32-bet)", "text": "ta-bas-sum, ta-fak-kur, mu-hab-bat, til-la, mil-lat."},
                        ],
                        "quiz": [
                            q(
                                "«Tezlik, shiddat» ma’nosini bildiruvchi so‘z bilan «chizilgan rasm» ma’nosini bildiruvchi so‘z qaysi qatorda to‘g‘ri juftlangan (30-bet)?",
                                "sur’at — tezlik; surat — rasm",
                                ["surat — tezlik; sur’at — rasm", "she’r — hayvon; sher — shoir yozgan asar", "qal’a — rasm; qala — bino"],
                                "Tutuq belgisi bilan yozilgan «sur’at» tezlikni, tutuq belgisiz «surat» esa rasm-tasvirni anglatadi.",
                            ),
                            q(
                                "Tutuq belgili so‘zlarning barchasi bo‘g‘inga TO‘G‘RI ajratilgan qatorni toping.",
                                "ta’-lim, san’-at, qal’-a, ma’-no",
                                ["ta-’lim, san-’at, qal-’a, ma-’no", "t-a’lim, sa-n’at, qa-l’a, m-a’no", "ta’l-im, san’a-t, qal’a"],
                                "30-betdagi qoidaga ko‘ra, tutuq belgisi har doim birinchi bo‘g‘in oxirida qoladi: ta’-lim, san’-at.",
                            ),
                            q(
                                "Qo‘sh undoshli so‘zlar bo‘g‘in ko‘chirish qoidasiga mos ajratilgan qatorni belgilang (32-bet).",
                                "ma-hal-la, ta-bas-sum, mil-lat",
                                ["mah-alla, taba-ssum, mi-llat", "maha-lla, tabas-sum, mill-at", "ma-hall-a, ta-bass-um"],
                                "Yonma-yon kelgan bir xil ikki undoshning biri oldingi bo‘g‘inda, ikkinchisi keyingi bo‘g‘inda keladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi: Fonetika va imlo",
                "midterm_description": "Tovush-harf, unli-undosh, tutuq belgisi va imlo qoidalari yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Qaysi so‘zda harflar soni tovushlar sonidan KO‘P?",
                        "ko‘ngil (6 belgi, 5 tovush)",
                        ["kitob (5 harf, 5 tovush)", "oila (4 harf, 4 tovush)", "maktab (6 harf, 6 tovush)"],
                        "«ko‘ngil» so‘zida «ng» ikki harf birikmasi bitta burun tovushini bergani uchun k-o‘-ng-i-l — 5 ta tovush bor.",
                    ),
                    q(
                        "Undoshdan keyin kelib, undoshni keyingi unlidan ajratib talaffuz qilishga xizmat qilgan tutuq belgili so‘zlar qatorini toping.",
                        "san’at, jur’at, qal’a, mas’ul",
                        ["ma’no, ta’lim, me’mor, a’lo", "kitob, daftar, qalam", "shoir, oila, tabiat"],
                        "San’at, jur’at, qal’a, mas’ul so‘zlarida tutuq belgisi undoshdan (n, r, l, s) keyin kelgan.",
                    ),
                    q(
                        "Nuqtalar o‘rniga tutuq belgisi qo‘yilsa, yirtqich hayvon nomi adabiy janr nomiga aylanib qoladigan so‘zni toping.",
                        "sher -> she’r",
                        ["gul -> gu’l", "bog‘ -> bo’g‘", "non -> no’n"],
                        "Sher — hayvon, she’r — shoir ijod qilgan nazmiy asar.",
                    ),
                    q(
                        "Imlo xatosiz yozilgan so‘zlar qatorini belgilang.",
                        "taassurot, grammatika, farzand, daraxt",
                        ["tasurot, gramatika, farzan, darax", "taasurot, grammatika, farzant, daraht", "taassurot, gramatika, farzand, darax"],
                        "«taassurot»da qo‘sh «a» va qo‘sh «s», «grammatika»da qo‘sh «m», «farzand» va «daraxt»da qator undosh yoziladi.",
                    ),
                ],
            },
            {
                "title": "2-bob. So‘z ma’nolari: ma’nodosh, zid ma’noli va shakldosh so‘zlar",
                "description": "Tilimizning lug‘at boyligi: sinonim, antonim va omonim so‘zlarni farqlash hamda nutqda qo‘llash.",
                "page_range": "36–48-betlar",
                "lessons": [
                    {
                        "title": "Ma’nodosh (sinonim) so‘zlar",
                        "summary": "Shakli har xil, ma’nosi bir xil yoki o‘zaro yaqin so‘zlar qatorini tuzish va qo‘llash.",
                        "book_page": "36–42-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yozilishi va aytilishi har xil bo‘lib, bir umumiy ma’noni bildiradigan so‘zlar ma’nodosh so‘zlar (sinonimlar) deyiladi (39-bet). Masalan: yuz — bet — chehra — aft — jamol — oriz; osmon — ko‘k — samo — falak.",
                            "Ma’nodosh so‘zlar nutqimizda bir so‘zni qayta-qayta takrorlashning oldini oladi va fikrni nozik ma’no jilosi bilan chiroyli ifodalashga xizmat qiladi («chehra» ijobiy hurmat ma’nosini bersa, «aft» salbiyroq bo‘yoqqa ega).",
                            "Ma’nodosh so‘zlar doimo bir xil so‘z turkumiga oid bo‘ladi: ot bilan ot (Vatan — yurt — diyor), sifat bilan sifat (botir — mard — jasur — dovyurak), fe’l bilan fe’l (kuldi — jilmaydi — tabassum qildi).",
                        ],
                        "key_rules": [
                            "Ma’nodosh so‘zlar (sinonimlar) — shakli har xil, ma’nosi bir-biriga yaqin so‘zlar.",
                            "Ma’nodoshlar bir xil so‘roqqa javob bo‘ladi (masalan, qanday?: aqlli, dono, zukko, bilimdon).",
                            "Nutqda ma’nodoshlardan o‘rinli foydalanish takror va g‘alizlikni bartaraf etadi.",
                        ],
                        "examples": [
                            {"title": "Ma’nodoshlar uyasi (39-bet)", "text": "bahor — ko‘klam; dunyo — olam — jahon; sovg‘a — tuhfa — hadya — tortiq."},
                            {"title": "Gapda tanlash", "text": "Onajonimning nurli chehrasi (beti emas!) doim kulib turadi."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi qatorlarning qaysi birida barcha so‘zlar o‘zaro MA’NODOSH hisoblanadi (39-bet)?",
                                "sovg‘a, tuhfa, hadya, tortiq",
                                ["katta, kichik, baland, past", "olma, o‘rik, gilos, shaftoli", "yoz, yozmoq, yozuvchi"],
                                "Sovg‘a, tuhfa, hadya va tortiq bir umumiy ma’noni ifodalovchi ma’nodosh so‘zlardir.",
                            ),
                            q(
                                "«Dovyurak» so‘zining ma’nodoshlari to‘g‘ri berilgan qatorni toping.",
                                "jasur, mard, botir, qo‘rqmas",
                                ["qo‘rqoq, jur’atsiz, tortinchoq", "chiroyli, ko‘rkam, go‘zal", "tezkor, chaqqon, epchil"],
                                "Dovyurak, jasur, mard, botir — bir xil ma’nodagi sifat sinonimlardir.",
                            ),
                            q(
                                "«Bahor» so‘zining ma’nodoshi qaysi?",
                                "Ko‘klam",
                                ["Kuzak", "Saraton", "Qahraton"],
                                "Tilimizda «bahor» va «ko‘klam» o‘zaro ma’nodosh so‘zlardir.",
                            ),
                        ],
                    },
                    {
                        "title": "Zid ma’noli (antonim) so‘zlar",
                        "summary": "O‘zaro qarama-qarshi ma’noni bildiruvchi so‘zlar va ularning maqollarda qo‘llanilishi.",
                        "book_page": "43–46-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Ma’nosi bir-biriga qarama-qarshi bo‘lgan so‘zlar zid ma’noli so‘zlar (antonimlar) deyiladi (43-bet). Masalan: kun — tun, oq — qora, do‘st — dushman, rost — yolg‘on, kelmoq — ketmoq, ko‘p — oz.",
                            "Xalq maqollarida fikrni ta’sirchan qiyoslash uchun zid ma’noli so‘zlar juda keng qo‘llaniladi: «Yaxshi topib gapiradi, yomon qopib gapiradi», «Bilimli mingni yengar, bilimsiz — birni», «Ko‘p o‘yla, oz so‘yla».",
                            "E’tibor bering: har qanday bo‘lishsiz qo‘shimchali so‘z emas, balki mustaqil lug‘aviy qarama-qarshi ma’noga ega juftliklar (baland — past, uzun — qisqa, saxiy — xasis) asl zid ma’noli so‘zlardir.",
                        ],
                        "key_rules": [
                            "Zid ma’noli so‘zlar (antonimlar) — o‘zaro qarama-qarshi ma’no anglatuvchi so‘zlar juftligi.",
                            "Zid ma’noli so‘zlar ham bir xil so‘z turkumiga tegishli bo‘ladi (masalan, yosh — qari, achchiq — shirin).",
                            "Maqollarda zid ma’noli so‘zlar yaxshilik va yomonlikni keskin qiyoslash uchun xizmat qiladi.",
                        ],
                        "examples": [
                            {"title": "Maqolda antonimlar (44-bet)", "text": "«Do‘st achitib gapirar, dushman — kuldirib» (do‘st — dushman, achitib — kuldirib)."},
                            {"title": "Juft so‘z yasash", "text": "Zid ma’noli so‘zlardan juft so‘zlar ham yasaladi: katta-kichik, erta-kech, yaxshi-yomon, oq-qora."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi juftliklardan qaysi biri ZID MA’NOLI so‘zlar hisoblanadi (43-bet)?",
                                "Saxiy — xasis",
                                ["Saxiy — qo‘li ochiq", "Ulkan — bahaybat", "Olam — jahon"],
                                "Saxiy (qo‘li ochiq) va xasis (qizg‘anchiq) qarama-qarshi ma’noli antonim so‘zlardir.",
                            ),
                            q(
                                "«Ko‘p tingla, oz so‘zla» hikmatida qaysi so‘zlar zid ma’noli juftlikni hosil qilgan?",
                                "Ko‘p — oz",
                                ["Ko‘p — tingla", "Oz — so‘zla", "Tingla — eshit"],
                                "«Ko‘p» va «oz» miqdor jihatdan qarama-qarshi (zid) ma’noli so‘zlardir.",
                            ),
                            q(
                                "«Tinchlik» va «foydali» so‘zlariga zid ma’noli so‘zlar to‘g‘ri tanlangan qatorni toping.",
                                "urush (notinchlik) va zararli",
                                ["osoyishtalik va naf", "farovonlik va kerakli", "do‘stlik va chiroyli"],
                                "Tinchlikning ziddi — urush/notinchlik; foydalining ziddi — zararli.",
                            ),
                        ],
                    },
                    {
                        "title": "Shakldosh (omonim) so‘zlar",
                        "summary": "Yozilishi va talaffuzi bir xil, ammo ma’nolari butunlay boshqa-boshqa bo‘lgan so‘zlar.",
                        "book_page": "47–48-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Aytilishi ham, yozilishi ham bir xil, ammo butunlay boshqa-boshqa ma’nolarni bildiradigan so‘zlar shakldosh so‘zlar (omonimlar) deyiladi (47-bet).",
                            "Masalan, «olma» so‘zi: 1) bog‘da pishgan shirin meva («Qizil olma yedim»); 2) olmoq fe’lining bo‘lishsiz buyruq shakli («Birovning narsasini so‘roqsiz olma!»). Yoki «yoz»: 1) yilning eng issiq fasli; 2) daftarga xat yozmoq; «ot»: 1) chopqir hayvon; 2) kishining ismi; 3) koptokni otmoq.",
                            "Shakldosh so‘z qaysi ma’noda qo‘llanganini faqat u qatnashgan gap mazmuniga qarab aniqlaymiz. Shoirlar shakldosh so‘zlardan tuyuq va so‘z o‘yinlari yaratishda mohirona foydalanadilar.",
                        ],
                        "key_rules": [
                            "Shakldosh so‘zlar (omonimlar) — talaffuzi va yozilishi bir xil, ma’nosi tamoman farqli so‘zlar.",
                            "Shakldosh so‘zlar turli so‘z turkumlariga oid bo‘lishi ham mumkin (masalan, kul: olov kuli — ot; kulmoq — fe’l).",
                            "Tutuq belgisi yoki bitta harfi bilan farq qiladigan so‘zlar (she’r — sher, xol — hol) shakldosh EMAS!",
                        ],
                        "examples": [
                            {"title": "Shakldosh so‘zlar (47-bet)", "text": "tut (mevali daraxt va ushlab qolmoq); bog‘ (mevazor va ip bog‘ichi); qirq (40 soni va qaychida kesmoq)."},
                            {"title": "Gapda farqlash", "text": "Oq ko‘ylakka dog‘ tegmasin. Oq, daryo suvi, to‘xtamay oq!"},
                        ],
                        "quiz": [
                            q(
                                "Yozilishi va aytilishi bir xil, ammo ma’nolari har xil bo‘lgan so‘zlar nima deb ataladi (47-bet)?",
                                "Shakldosh so‘zlar",
                                ["Ma’nodosh so‘zlar", "Zid ma’noli so‘zlar", "Qo‘shma so‘zlar"],
                                "47-betga ko‘ra, shakli bir xil va ma’nolari boshqa-boshqa so‘zlar shakldosh so‘zlardir.",
                            ),
                            q(
                                "Quyidagi so‘zlardan qaysi biri SHAKLDOSH so‘z sifatida uch xil (hayvon, ism, harakat) ma’noda qo‘llana oladi?",
                                "ot",
                                ["kitob", "maktab", "daftar"],
                                "«Ot» so‘zi: 1) uy hayvoni, 2) ism («Oting nima?»), 3) uloqtirish harakati («To‘pni ot») ma’nolariga ega.",
                            ),
                            q(
                                "Qaysi gaplarda «yosh» shakldosh so‘zi ikki xil ma’noda qo‘llangan?",
                                "«Ukam yetti yoshga to‘ldi» va «Quvonchdan ko‘ziga yosh keldi»",
                                ["«Yosh nihol ekdik» va «Yosh daraxt ko‘kardi»", "«Yaxshi bola» va «Odobli bola»", "«Kun isidi» va «Tun salqin bo‘ldi»"],
                                "Birinchi gapda «yosh» — umr o‘lchovi, ikkinchi gapda esa ko‘zdan chiqqan suyuqlik (ko‘z yoshi) ma’nosida kelgan.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi: So‘z ma’nolari olami",
                "midterm_description": "Ma’nodosh, zid ma’noli va shakldosh so‘zlarni farqlash bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "«Bog‘da shirin tut pishdi» va «Koptokni mahkam tut» gaplaridagi «tut» so‘zlari o‘zaro qanday so‘zlar?",
                        "Shakldosh so‘zlar",
                        ["Zid ma’noli so‘zlar", "Ma’nodosh so‘zlar", "Noto‘g‘ri yozilgan so‘zlar"],
                        "Yozilishi bir xil, ammo biri daraxt/meva (ot), ikkinchisi harakat (fe’l) bo‘lgani uchun shakldosh so‘zlardir.",
                    ),
                    q(
                        "«Osmon» so‘zining ma’nodoshlari jamlangan qatorni belgilang.",
                        "ko‘k, samo, falak",
                        ["yer, tuproq, zamin", "bulut, yomg‘ir, qor", "quyosh, oy, yulduz"],
                        "Osmon, ko‘k, samo va falak o‘zaro ma’nodosh (sinonim) so‘zlardir.",
                    ),
                    q(
                        "Nima uchun «sher» va «she’r» so‘zlari shakldosh (omonim) hisoblanmaydi?",
                        "Yozilishida (tutuq belgisida) va unli cho‘ziqligida farq bo‘lgani uchun",
                        ["Ma’nosi bir xil bo‘lgani uchun", "Ikkalasi ham fe’l bo‘lgani uchun", "Zid ma’noli bo‘lgani uchun"],
                        "Shakldosh bo‘lish uchun harflar va imlo to‘liq bir xil bo‘lishi shart; «sher» va «she’r» yozuvda farqlanadi.",
                    ),
                    q(
                        "«... bosh — ... oyoqqa tinchlik bermas» maqolidagi nuqtalar o‘rniga qaysi so‘zlar qo‘yiladi?",
                        "Aqlsiz (yoki yomon) bosh — ikki oyoqqa; maqollarda zid tushunchalar ham qarama-qarshi qo‘yiladi",
                        ["Baland — baland", "Shirin — mazali", "Ko‘k — yashil"],
                        "Xalq maqollarida sabab va oqibat hamda zid holatlar (bosh — oyoq) obrazli ifodalanadi.",
                    ),
                ],
            },
            {
                "title": "3-bob. So‘z tarkibi: asos va qo‘shimchalar",
                "description": "So‘zning asosi, so‘z yasovchi qo‘shimchalar hamda so‘zlarni o‘zaro bog‘lovchi qo‘shimchalar.",
                "page_range": "49–64-betlar",
                "lessons": [
                    {
                        "title": "So‘z va so‘z tarkibi: asos va qo‘shimcha",
                        "summary": "So‘zning mustaqil ma’no anglatuvchi asosi hamda mustaqil qo‘llanmaydigan qo‘shimchalarni ajratish.",
                        "book_page": "49–51 va 62–64-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "So‘zning qo‘shimchalar olib tashlangandan keyin qoladigan, mustaqil lug‘aviy ma’no bildiradigan asosiy qismi asos deyiladi (49-bet). Masalan, «gulzorlarimizda» so‘zida mustaqil tub qism — «gul».",
                            "Asosga qo‘shilib, yangi so‘z yasaydigan yoki so‘zlarni gapda bir-biriga bog‘laydigan, ammo yakka o‘zi mustaqil ma’no anglatmaydigan qism qo‘shimcha deyiladi (-chi, -kor, -lar, -ning, -da, -dan).",
                            "Bir asosdan turli qo‘shimchalar yordamida yasalgan so‘zlar oilasi o‘zakdosh (asosdosh) so‘zlar hisoblanadi: bilim, bilimli, bilimdon, bilimsiz (asosi — bil).",
                        ],
                        "key_rules": [
                            "Asos — so‘zning mustaqil ma’no bildiradigan va bo‘linmaydigan tub ma’noli qismi.",
                            "Qo‘shimcha — yakka holda mustaqil ma’no bildirmaydigan, asosga qo‘shilib keladigan qism.",
                            "So‘zda avval asos, undan keyin so‘z yasovchi va oxirida so‘z bog‘lovchi (shakl yasovchi) qo‘shimchalar keladi.",
                        ],
                        "examples": [
                            {"title": "Tarkibga ajratish (62-bet)", "text": "paxta + kor + lar + ga: «paxta» — asos, «-kor», «-lar», «-ga» — qo‘shimchalar."},
                            {"title": "Asosdosh so‘zlar", "text": "ish -> ishchi, ishla, ishchan, ishsiz."},
                        ],
                        "quiz": [
                            q(
                                "«Kutubxonachilarimizga» so‘zining tub asosini yoki «Bog‘bonlarning» so‘zining tub asosini toping: «Bog‘bonlarning»da asos qaysi?",
                                "bog‘",
                                ["bog‘bon", "-lar", "-ning"],
                                "«Bog‘bonlarning» so‘zida qo‘shimchalar (-bon, -lar, -ning) olib tashlansa, mustaqil ma’noli «bog‘» asosi qoladi.",
                            ),
                            q(
                                "So‘zning alohida olinganda mustaqil lug‘aviy ma’no bildirmaydigan, asosga qo‘shilib keladigan qismi nima deyiladi?",
                                "Qo‘shimcha",
                                ["Asos", "Gap", "Unli harf"],
                                "49-betga ko‘ra, yakka holda ma’no bildirmay asosga qo‘shiluvchi qism qo‘shimchadir.",
                            ),
                            q(
                                "Quyidagi qatorlarning qaysi birida barcha so‘zlar bitta asosdan yasalgan ASOSDOSH so‘zlar hisoblanadi?",
                                "gulchi, gulzor, gulladi, guldasta",
                                ["suv, suvchi, suvarak, suruv", "bog‘, bo‘g‘in, bug‘doy", "ot, ota, olov, olma"],
                                "Gulchi, gulzor, gulladi, guldasta so‘zlarining barchasi «gul» asosi bilan ma’noviy bog‘liq.",
                            ),
                        ],
                    },
                    {
                        "title": "So‘z yasovchi qo‘shimchalar",
                        "summary": "Asosga qo‘shilib yangi ma’noli so‘z hosil qiladigan qo‘shimchalar va ularning imlosi.",
                        "book_page": "52–57-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Asosga qo‘shilib, undan yangi lug‘aviy ma’noli so‘z hosil qiladigan qo‘shimchalar so‘z yasovchi qo‘shimchalar deyiladi (52-bet).",
                            "Tilimizda eng faol so‘z yasovchi qo‘shimchalar: shaxs va kasb yasovchi (-chi, -kor, -bon, -paz, -soz, -do‘z, -shunos: suvchi, paxtakor, darvozabon, oshpaz, tilshunos); joy nomi yasovchi (-zor, -iston, -loq: olmazor, O‘zbekiston, toshloq); belgi yasovchi (-li, -siz, -chan, -dor, -ser/ba-: aqlli, suvsiz, ishchan, aybdor, serhosil); harakat yasovchi (-la: ishla, oqla, tuzla).",
                            "So‘z yasovchi qo‘shimcha qo‘shilgach hosil bo‘lgan so‘z yasama so‘z deyiladi, tarkibida so‘z yasovchi qo‘shimcha bo‘lmagan so‘z esa tub so‘z hisoblanadi.",
                        ],
                        "key_rules": [
                            "So‘z yasovchi qo‘shimcha asosdan yangi tushuncha va yangi so‘z hosil qiladi.",
                            "Kasb/joy yasovchilar: -chi, -kor, -bon, -soz, -zor, -loq; sifat yasovchilar: -li, -siz, -chan, -dor.",
                            "«-li» bilan «-lik» ni farqlang: aqlli bola (belgi, -li), bolalik davri / shaharlik kishi (-lik).",
                        ],
                        "examples": [
                            {"title": "Yangi so‘z yasash (53-bet)", "text": "temir (metall) + chi = temirchi (usta); anor (meva) + zor = anorzor (bog‘)."},
                            {"title": "Imlo diqqati", "text": "mevali daraxt, bilimli o‘quvchi, chiroyli yozuv (-li yoziladi, -lik emas!)."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi so‘zlardan qaysi biri tarkibida SO‘Z YASOVCHI qo‘shimcha mavjud (52-bet)?",
                                "paxtakor (paxta + kor)",
                                ["paxtani (paxta + ni)", "paxtalar (paxta + lar)", "paxtadan (paxta + dan)"],
                                "«-kor» qo‘shimchasi o‘simlik nomidan kasb egasi nomini yasagan; -ni, -lar, -dan esa yangi so‘z yasamaydi.",
                            ),
                            q(
                                "Qaysi birikmada «-li» va «-lik» qo‘shimchalari imlo qoidasiga mos TO‘G‘RI qo‘llangan?",
                                "aqlli o‘quvchi va do‘stlik rishtasi",
                                ["aqllik o‘quvchi va do‘stli rishtasi", "bilimlik bola va chiroylik gul", "kuchlik pahlavon va yoshli chog‘i"],
                                "Belgi bildirganda «-li» (aqlli, bilimli, chiroyli), mavhum ot yoki mansublikda «-lik» (do‘stlik, yoshlik, toshkentlik) yoziladi.",
                            ),
                            q(
                                "«O‘zbekiston, guliston, bo‘ston» hamda «olmazor, paxtazor» so‘zlaridagi -iston va -zor qo‘shimchalari qanday ma’noli so‘zlar yasagan?",
                                "Biror narsa mo‘l bo‘lgan joy va o‘lka nomlarini",
                                ["Harakat va fe’l so‘zlarini", "Raqam va sonlarni", "Faqat vaqt birliklarini"],
                                "-zor va -iston qo‘shimchalari joy hamda maskan ma’nosidagi yangi otlarni yasaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "So‘zlarni o‘zaro bog‘lovchi qo‘shimchalar",
                        "summary": "Gapda so‘zlarni bir-biriga bog‘lovchi kelishik, egalik va ko‘plik qo‘shimchalari hamda ularning imlosi.",
                        "book_page": "58–64-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "«Men maktab kitob ol» desak so‘zlar o‘zaro bog‘lanmay qoladi; «Men maktabdan kitobni oldim» desak fikr aniq gapga aylanadi. Yangi lug‘aviy ma’no yasamasdan, gapda so‘zlarni o‘zaro bog‘lashga yoki qo‘shimcha shakl berishga xizmat qiluvchi qo‘shimchalar so‘zlarni o‘zaro bog‘lovchi (shakl yasovchi) qo‘shimchalar deyiladi (58-bet).",
                            "Bularga kelishik qo‘shimchalari (-ning, -ni, -ga/-ka/-qa, -da, -dan), egalik va shaxs-son qo‘shimchalari kiradi. Muhim imlo qoidasi: qaratqich kelishigi «-ning» («kitobning muqovasi» — kimga/nimaga tegishli?) va tushum kelishigi «-ni» («kitobni o‘qidim» — nimani?) og‘zaki nutqda «-ni» bo‘lib eshitilsa ham, yozuvda farqlab yoziladi!",
                            "Jo‘nalish kelishigi «-ga» qo‘shimchasi «k» bilan tugagan so‘zga qo‘shilganda «-ka» (maktabga, ammo terak + ga = terakka), «q» yoki «g‘» bilan tugagan so‘zga qo‘shilganda esa «-qa» (qishloq + ga = qishloqqa, bog‘ + ga = bog‘ga!) bo‘lib yoziladi.",
                        ],
                        "key_rules": [
                            "So‘z bog‘lovchi qo‘shimchalar yangi so‘z yasamaydi, gapda so‘zlarni bir-biriga bog‘laydi (-ning, -ni, -ga, -da, -dan).",
                            "«Kimning?», «nimaning?» so‘rog‘iga -ning yoziladi; «kimni?», «nimani?» so‘rog‘iga -ni yoziladi.",
                            "«k» undoshidan keyin -ka (eshikka), «q» undoshidan keyin -qa (toqqa, qishloqqa), «g‘» dan keyin esa -ga (bog‘ga, tog‘ga) yoziladi!",
                        ],
                        "examples": [
                            {"title": "-ning va -ni farqi (59-bet)", "text": "O‘zbekistonning poytaxti (nimaning?) — Toshkent. Men O‘zbekistonni (nimani?) sevaman."},
                            {"title": "Jo‘nalish kelishigi imlosi", "text": "kurak + ga = kurakka; buloq + ga = buloqqa; cho‘g‘ + ga = cho‘g‘ga."},
                        ],
                        "quiz": [
                            q(
                                "Qaysi gapda «-ning» va «-ni» qo‘shimchalari adabiy imlo me’yoriga mos TO‘G‘RI qo‘llangan (59-bet)?",
                                "Ustozning nasihatini diqqat bilan tingladik.",
                                ["Ustozni nasihatini diqqat bilan tingladik.", "Ustozning nasihatining diqqat bilan tingladik.", "Ustozni nasihatning tingladik."],
                                "«Kimning?» -> ustozning (-ning); «nimani tingladik?» -> nasihatini (-ni).",
                            ),
                            q(
                                "«Qishloq», «terak» va «bog‘» so‘zlariga jo‘nalish kelishigi (-ga) qo‘shilganda to‘g‘ri yozilgan qatorni toping.",
                                "qishloqqa, terakka, bog‘ga",
                                ["qishloqga, terakga, bog‘qa", "qishloqa, teraka, boqqa", "qishloqqa, terakga, bog‘qa"],
                                "«q» dan keyin -qa (qishloqqa), «k» dan keyin -ka (terakka), «g‘» dan keyin esa -ga (bog‘ga) yoziladi.",
                            ),
                            q(
                                "«Bolalar kutubxonada qiziqarli ertaklarni o‘qidilar» gapidagi -da va -ni qanday qo‘shimchalar?",
                                "So‘zlarni o‘zaro bog‘lovchi qo‘shimchalar",
                                ["Yangi kasb yasovchi qo‘shimchalar", "Alohida mustaqil asoslar", "Zid ma’noli so‘zlar"],
                                "-da va -ni yangi lug‘aviy so‘z yasamasdan, gap bo‘laklarini o‘zaro bog‘laydi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi: So‘z tarkibi",
                "midterm_description": "Asos, so‘z yasovchi va so‘z bog‘lovchi qo‘shimchalar yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "«Gulkorchilikdan» so‘zida nechta so‘z yasovchi qo‘shimcha bor?",
                        "3 ta (-kor, -chi, -lik) — yoki «Ishchilarimizga» so‘zida 1 ta (-chi); savol: «Suvchilarimizdan» so‘zida qaysi qism so‘z yasovchi?",
                        ["-lar", "-imiz", "-dan"],
                        "«Suvchilarimizdan» (va yuqoridagi misol)da yangi so‘z yasovchi qism kasb yasovchi qo‘shimchadir (-lar ko‘plik, -imiz egalik, -dan kelishik).",
                    ),
                    q(
                        "Tarkibida faqat TUB so‘zlar (so‘z yasovchi qo‘shimcha olmagan so‘zlar) berilgan qatorni toping.",
                        "kitob, maktabda, bolalar, suvni",
                        ["ishchi, bog‘bon, aqlli, olmazor", "paxtakor, suvsiz, sinfdosh, guldasta", "oshpaz, tilshunos, ishchan, tuzla"],
                        "Kitob, maktabda, bolalar, suvni so‘zlarida so‘z yasovchi qo‘shimcha yo‘q (faqat shakl/bog‘lovchi qo‘shimchalar bor).",
                    ),
                    q(
                        "«Daraxt + lar + ning» so‘zidagi «-lar» qo‘shimchasi qanday vazifani bajarmoqda?",
                        "Ko‘plik ma’nosini ifodalab, yangi so‘z yasamaydigan shakl hosil qilmoqda",
                        ["Daraxtdan yangi kasb nomi yasamoqda", "So‘zning tub asosi hisoblanadi", "Zid ma’no yasamoqda"],
                        "«-lar» ko‘plik qo‘shimchasi yangi so‘z yasamaydi, balki predmetning ko‘pligini bildiradi.",
                    ),
                    q(
                        "Qaysi so‘z «Asos + so‘z yasovchi + ko‘plik + kelishik» qolipiga to‘liq mos keladi?",
                        "ishchilarga (ish + chi + lar + ga)",
                        ["kitoblarimiz (kitob + lar + imiz)", "maktabdan (maktab + dan)", "bog‘dagi (bog‘ + dagi)"],
                        "ish (asos) + chi (so‘z yasovchi) + lar (ko‘plik) + ga (jo‘nalish kelishigi).",
                    ),
                ],
            },
            {
                "title": "4-bob. So‘z turkumlari, Ot va egalik qo‘shimchalari",
                "description": "So‘z turkumlari haqida tushuncha, Ot so‘z turkumi (atoqli va turdosh otlar) hamda egalik qo‘shimchalari imlosi.",
                "page_range": "65–86-betlar",
                "lessons": [
                    {
                        "title": "So‘z turkumlari va Ot so‘z turkumi",
                        "summary": "Mustaqil so‘z turkumlari (ot, sifat, son, fe’l) hamda Ot so‘z turkumining so‘roqlari va turlari.",
                        "book_page": "65–72-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tilimizdagi so‘zlar ma’nosi va javob bo‘ladigan so‘rog‘iga ko‘ra guruhlarga — so‘z turkumlariga ajratiladi (65-bet): shaxs, narsa va joy nomini bildiruvchilar — Ot (kim?, nima?, qayer?); belgisini bildiruvchilar — Sifat (qanday?, qanaqa?); miqdori va tartibini bildiruvchilar — Son (nechta?, qancha?, nechanchi?); ish-harakatini bildiruvchilar — Fe’l (nima qildi?, nima qilyapti?, nima qiladi?).",
                            "69-betga ko‘ra, shaxsga nisbatan faqat «kim?» (o‘quvchi, shifokor, ona, Alisher), boshqa barcha jonli hayvonlar, o‘simliklar, jonsiz narsalar va hodisalarga nisbatan «nima?» (qush, kitob, daraxt, yomg‘ir, baxt), o‘rin-joylarga nisbatan «qayer?» (Toshkent, maktab, qishloq) so‘rog‘i beriladi.",
                            "Otlar yakka shaxs-joyga atab qo‘yilgan atoqli otlar (Buxoro, Sirdaryo, Bobur — bosh harf bilan yoziladi) va bir turdagi narsalarning umumiy nomi bo‘lgan turdosh otlarga (shahar, daryo, bola — kichik harf bilan yoziladi) bo‘linadi.",
                        ],
                        "key_rules": [
                            "Ot — shaxs, narsa, hodisa va joy nomini bildirib, kim?, nima?, qayer? so‘roqlariga javob bo‘luvchi so‘z turkumi.",
                            "O‘zbek tilida «kim?» so‘rog‘i faqat insonlarga nisbatan ishlatiladi; hayvon va qushlarga «nima?» so‘rog‘i beriladi!",
                            "Atoqli otlar bosh harf bilan, turdosh otlar kichik harf bilan yoziladi.",
                        ],
                        "examples": [
                            {"title": "So‘roq berish (69-bet)", "text": "kim? — muallim, ustoz, rassom; nima? — sher, laylak, qalam, shamol; qayer? — Farg‘ona, sahro."},
                            {"title": "Birlik va ko‘plik", "text": "daftar (birlikda) — daftarlar (ko‘plikda)."},
                        ],
                        "quiz": [
                            q(
                                "O‘zbek tilida «tulki», «qaldirg‘och» va «asalari» so‘zlariga qaysi so‘roq beriladi (69-bet)?",
                                "nima?",
                                ["kim?", "qanday?", "nechta?"],
                                "O‘zbek tilida «kim?» so‘rog‘i faqat insonlarga beriladi; hayvon, qush va hasharotlarga «nima?» so‘rog‘i beriladi.",
                            ),
                            q(
                                "Quyidagi qatorlarning qaysi birida faqat OT so‘z turkumiga oid so‘zlar jamlangan?",
                                "ustoz, vatan, quyosh, Samarqand",
                                ["qizil, shirin, baland, ko‘rkam", "o‘qidi, yozdi, yugurdi, kuldi", "beshta, o‘ninchi, yigirma, uch"],
                                "Ustoz (kim?), vatan, quyosh (nima?), Samarqand (qayer?) — barchasi ot so‘z turkumiga kiradi.",
                            ),
                            q(
                                "Qaysi qatorda turdosh ot va unga mos atoqli ot to‘g‘ri juftlangan?",
                                "daryo — Amudaryo, shoir — Erkin Vohidov",
                                ["shahar — qishloq, tog‘ — tosh", "kitob — daftar, daryo — suv", "O‘zbekiston — Toshkent, Navoiy — Bobur"],
                                "«daryo» va «shoir» umumiy turdosh otlar, «Amudaryo» va «Erkin Vohidov» esa ularga mos atoqli otlardir.",
                            ),
                        ],
                    },
                    {
                        "title": "Otlarning egalik qo‘shimchalari bilan qo‘llanilishi (birlik va ko‘plik)",
                        "summary": "Predmetning I, II va III shaxsga (birlik va ko‘plikda) qarashliligini bildiruvchi qo‘shimchalar.",
                        "book_page": "73–81-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Narsa-buyumning uch shaxsdan biriga (menga, senga, unga yoki bizga, sizga, ularga) tegishli ekanini bildiradigan qo‘shimchalar egalik qo‘shimchalari deyiladi (73-bet).",
                            "Birlikdagi shaxslar uchun: I shaxs (mening) kitob-im, ona-m; II shaxs (sening) kitob-ing, ona-ng; III shaxs (uning) kitob-i, ona-si.",
                            "Ko‘plikdagi shaxslar uchun (78-bet): I shaxs (bizning) kitob-imiz, ona-miz; II shaxs (sizning) kitob-ingiz, ona-ngiz; III shaxs (ularning) kitob-i (yoki kitoblar-i), ona-si.",
                        ],
                        "key_rules": [
                            "Birlik egalik qo‘shimchalari: I shaxs -(i)m, II shaxs -(i)ng, III shaxs -i / -si.",
                            "Ko‘plik egalik qo‘shimchalari: I shaxs -(i)miz, II shaxs -(i)ngiz, III shaxs -(lar)i / -si.",
                            "II shaxs egalik qo‘shimchasi «-ing» bilan «-ng» tarkibida doimo «g» harfi yoziladi: sening kitobing (kitobin emas!).",
                        ],
                        "examples": [
                            {"title": "Turlash namunasi (74–78-betlar)", "text": "mening Vatanim, sening Vataning, uning Vatani; bizning Vatanimiz, sizning Vataningiz, ularning Vatani."},
                            {"title": "Shaxsni aniqlash", "text": "«Maktabimiz» — I shaxs ko‘plik (-imiz); «Daftaring» — II shaxs birlik (-ing)."},
                        ],
                        "quiz": [
                            q(
                                "«Vatanimiz» so‘ziga qaysi shaxs va sondagi egalik qo‘shimchasi qo‘shilgan (78-bet)?",
                                "I shaxs ko‘plik (-imiz)",
                                ["I shaxs birlik (-im)", "II shaxs ko‘plik (-ingiz)", "III shaxs birlik (-i)"],
                                "«Bizning Vatanimiz» — so‘zlovchilar guruhiga qarashlilikni bildiruvchi I shaxs ko‘plik egalik shaklidir.",
                            ),
                            q(
                                "II shaxs birlikdagi egalik qo‘shimchasi imlo qoidasiga ko‘ra TO‘G‘RI yozilgan birikmani toping.",
                                "sening daftaring va sening ukang",
                                ["seni daftarin va seni ukan", "sening daftarin va sening ukan", "senning daftaringiz"],
                                "«Sening» qaratqichidan keyin II shaxs birlikda «-ing» / «-ng» to‘liq yoziladi: daftaring, ukang.",
                            ),
                            q(
                                "Narsa-buyumning kimgadir tegishli (qarashli) ekanini bildiruvchi qo‘shimchalar qanday ataladi (73-bet)?",
                                "Egalik qo‘shimchalari",
                                ["So‘z yasovchi qo‘shimchalar", "Zid ma’noli qo‘shimchalar", "Tinish belgilari"],
                                "73-betga ko‘ra, buyumning uch shaxsdan biriga qarashliligini bildiruvchi qo‘shimchalar egalik qo‘shimchalaridir.",
                            ),
                        ],
                    },
                    {
                        "title": "Egalik qo‘shimchalarining unli va undoshdan keyin qo‘shilishi hamda tovush o‘zgarishlari",
                        "summary": "Unli va undosh bilan tugagan otlarda egalik shakllari, k->g, q->g‘ almashinishi va unli tushishi.",
                        "book_page": "82–86-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Egalik qo‘shimchalari so‘zning qanday tovush bilan tugashiga qarab ikki xil ko‘rinishda qo‘shiladi (82-bet): 1) Unli bilan tugagan so‘zlarga -m, -ng, -si, -miz, -ngiz, -si qo‘shiladi (ota-m, ota-ng, ota-si, ota-miz, ota-ngiz); 2) Undosh bilan tugagan so‘zlarga -im, -ing, -i, -imiz, -ingiz, -i qo‘shiladi (uy-im, uy-ing, uy-i, uy-imiz, uy-ingiz).",
                            "Oxiri «k» yoki «q» undoshi bilan tugagan ko‘p bo‘g‘inli (va ko‘plab bir bo‘g‘inli) so‘zlarga unli bilan boshlanuvchi egalik qo‘shimchasi qo‘shilganda yozuvda ham, talaffuzda ham «k» -> «g» ga, «q» -> «g‘» ga aylanadi: tilak + im = tilagim, yurak + i = yuragi, qishloq + imiz = qishlog‘imiz, o‘rtoq + ing = o‘rtog‘ing!",
                            "Shuningdek, o‘rin, qorin, burun, o‘g‘il, ko‘ngil, shahar, singil kabi ayrim ikki bo‘g‘inli so‘zlarga egalik qo‘shimchasi qo‘shilganda ikkinchi bo‘g‘indagi qisqa unli tushib qoladi: ko‘ngil + im = ko‘nglim, burun + i = burni, singil + im = singlim, o‘g‘il + i = o‘g‘li.",
                        ],
                        "key_rules": [
                            "Unlidan keyin: -m, -ng, -si, -miz, -ngiz; Undoshdan keyin: -im, -ing, -i, -imiz, -ingiz (istisno: manba -> manbayi, mavzu -> mavzusi/mavzuyi).",
                            "Tovush almashinishi: k -> g (ertak + i = ertagi, bilak + im = bilagim); q -> g‘ (bo‘yoq + i = bo‘yog‘i, varaq + i = varag‘i).",
                            "Unli tushishi: burun + i = burni, o‘g‘il + im = o‘g‘lim, ko‘ngil + ing = ko‘ngling, shahar + i = shahri.",
                        ],
                        "examples": [
                            {"title": "k/q o‘zgarishi (83-bet)", "text": "elak -> elagi, kurak -> kuragi, quloq -> qulog‘i, bayroq -> bayrog‘imiz."},
                            {"title": "Unli tushishi", "text": "og‘iz + i = og‘zi; qorin + im = qornim; o‘rin + ing = o‘rning."},
                        ],
                        "quiz": [
                            q(
                                "«Yurak», «bayroq» va «ko‘ngil» so‘zlariga I shaxs birlik egalik qo‘shimchasi (-im) qo‘shilganda qaysi qatorda TO‘G‘RI yozilgan (82–85-betlar)?",
                                "yuragim, bayrog‘im, ko‘nglim",
                                ["yurakim, bayroqim, ko‘ngilim", "yuragim, bayroqim, ko‘ngilim", "yurakim, bayrog‘im, ko‘nglim"],
                                "«yurak»da k->g (yuragim), «bayroq»da q->g‘ (bayrog‘im), «ko‘ngil»da esa «i» unlisi tushadi (ko‘nglim).",
                            ),
                            q(
                                "Unli tovush bilan tugagan otlarga («ona», «bobo», «aka») III shaxs birlikda qaysi egalik qo‘shimchasi qo‘shiladi (82-bet)?",
                                "-si (onasi, bobosi, akasi)",
                                ["-i (onai, boboi, akai)", "-im (onaim)", "-ing (onaing)"],
                                "82-betga ko‘ra, unli bilan tugagan so‘zlarga III shaxsda «-si» egalik qo‘shimchasi qo‘shiladi.",
                            ),
                            q(
                                "Qaysi so‘zga egalik qo‘shimchasi qo‘shilganda o‘zakdagi unli tushib qolgan?",
                                "singlim (singil + im)",
                                ["kitobim (kitob + im)", "maktabim (maktab + im)", "ustozim (ustoz + im)"],
                                "«singil» so‘ziga «-im» qo‘shilganda ikkinchi bo‘g‘indagi «i» unlisi tushib, «singlim» bo‘lib yoziladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bob bo‘yicha Oraliq nazorat testi: Ot va egalik qo‘shimchalari",
                "midterm_description": "So‘z turkumlari, ot turlari va egalik qo‘shimchalari imlosi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Quyidagi so‘zlardan qaysi biri «nima qildi?» so‘rog‘iga javob bo‘lib, harakatni bildiradi?",
                        "gulladi",
                        ["gulzor", "gulli", "gulchi"],
                        "Gulzor va gulchi — ot, gulli — sifat, gulladi — harakat bildiruvchi fe’l.",
                    ),
                    q(
                        "«O‘rtog‘ingiz» so‘zida qaysi tovush o‘zgarishi yuz bergan va qaysi shaxs egalik qo‘shimchasi qo‘shilgan?",
                        "«q» tovushi «g‘» ga aylangan, II shaxs ko‘plik (-ingiz) qo‘shilgan",
                        ["«k» tovushi «g» ga aylangan, I shaxs birlik qo‘shilgan", "Unli tushib qolgan, III shaxs qo‘shilgan", "Hech qanday tovush o‘zgarmagan"],
                        "o‘rtoq + ingiz -> o‘rtog‘ingiz (q -> g‘ almashinishi, «sizning o‘rtog‘ingiz» — II shaxs ko‘plik).",
                    ),
                    q(
                        "Egalik qo‘shimchasi qo‘shilganda XATO yozilgan so‘zni toping.",
                        "buruni (to‘g‘risi: burni)",
                        ["shahri", "tilagi", "o‘yinchoqlari"],
                        "«burun» so‘ziga «-i» egalik qo‘shimchasi qo‘shilganda ikkinchi «u» unlisi tushib, «burni» yoziladi.",
                    ),
                    q(
                        "«Bog‘imizda qizil gullar ochildi» gapida nechta OT so‘z turkumiga oid so‘z bor?",
                        "2 ta (bog‘imizda, gullar)",
                        ["4 ta", "1 ta", "3 ta"],
                        "Bog‘imizda va gullar — ot; qizil — sifat; ochildi — fe’l.",
                    ),
                ],
            },
        ],
        "final_title": "4-sinf «Ona tili» fanidan Yakuniy nazorat testi",
        "final_description": "4-sinf «Ona tili» (I qism) darsligining barcha 21 darsi yuzasidan 30 daqiqalik yakuniy sinov.",
        "final_questions": [
            q(
                "Qaysi qatordagi barcha so‘zlar imlo qoidalariga ko‘ra BEXATO yozilgan?",
                "tabiat, maqsad, san’at, qishloqqa, ko‘nglim",
                ["tabiyat, maqsat, sanat, qishloqga, ko‘ngilim", "tabiat, maqsat, san’at, qishloqa, ko‘nglim", "tabiyat, maqsad, san-at, qishloqqa, konglim"],
                "Barcha 5 ta imlo qoidasi (yonma-yon unli, d/t, tutuq belgisi, -qa, unli tushishi) birinchi qatorda to‘g‘ri bajarilgan.",
            ),
            q(
                "Berilgan juftliklarni turi bilan to‘g‘ri moslashtiring: 1) ko‘klam — bahor; 2) issiq — sovuq; 3) kul (olov kuli) — kul (jilmay).",
                "1 — ma’nodosh, 2 — zid ma’noli, 3 — shakldosh",
                ["1 — zid ma’noli, 2 — shakldosh, 3 — ma’nodosh", "1 — shakldosh, 2 — ma’nodosh, 3 — zid ma’noli", "Uchalasi ham ma’nodosh"],
                "Ko‘klam-bahor — sinonim, issiq-sovuq — antonim, kul-kul — omonim (shakldosh).",
            ),
            q(
                "«Bilimdonlarimizga» so‘zining tarkibi to‘g‘ri ajratilgan qatorni toping.",
                "bil (yoki bilim) -> bil + im + don + lar + imiz + ga",
                ["bilimdon + larimizga (2 qism)", "bili + mdon + lar + imizga", "bilimdonlar + imizga"],
                "Tub fe’l asos «bil», undan «-im» va «-don» so‘z yasovchi, «-lar» ko‘plik, «-imiz» egalik, «-ga» kelishik qo‘shimchasidir.",
            ),
            q(
                "Tutuq belgisi ma’noni farqlagan gapni toping: «Shifokor bemorga shifobaxsh ... yozdi» va «Hakam bahsli ...ni ko‘rib chiqdi».",
                "Birinchisiga «davo», ikkinchisiga «da’vo»",
                ["Birinchisiga «da’vo», ikkinchisiga «davo»", "Ikkalasiga ham «da’vo»", "Ikkalasiga ham «davo»"],
                "Davo — dori-muolaja, da’vo — talab yoki bahsli arz.",
            ),
            q(
                "Qaysi so‘zga «-im» egalik qo‘shimchasi qo‘shilganda «k» undoshi «g» ga AYLANMAYDI?",
                "ishtirokim (yoki idrokim — o‘zlashma so‘zlar)",
                ["tilak + im -> tilagim", "kurak + im -> kuragim", "ertak + im -> ertagim"],
                "Turkiy so‘zlarda (tilagim, kuragim, ertagim) k->g ga aylanadi; ishtirok, idrok kabi arabcha o‘zlashmalarda «k» saqlanadi: ishtirokim.",
            ),
            q(
                "«Qushlar issiq o‘lkalarga uchib ketdi» gapida nechta ot, nechta sifat bor?",
                "2 ta ot (qushlar, o‘lkalarga) va 1 ta sifat (issiq)",
                ["3 ta ot va 0 ta sifat", "1 ta ot va 2 ta sifat", "4 ta ot"],
                "Qushlar (nimalar?) va o‘lkalarga (qayerga?) — ot; issiq (qanday?) — sifat; uchib ketdi — fe’l.",
            ),
            q(
                "So‘z yasovchi qo‘shimcha olgan YASAMA otlar qatorini belgilang.",
                "paxtakor, gulzor, oshpaz, sinfdosh",
                ["daftarlar, maktabim, kitobni, uyda", "shahar, daryo, tog‘, osmon", "mening, sening, uning, bizning"],
                "-kor, -zor, -paz, -dosh qo‘shimchalari yangi ot yasovchi qo‘shimchalardir.",
            ),
        ],
    },
    # =========================================================================
    # 3. INFORMATIKA (4-sinf)
    # =========================================================================
    {
        "grade_number": 4,
        "name": "Informatika",
        "slug": "4-sinf-informatika",
        "icon": "cpu",
        "color": "#7C3AED",
        "description": "4-sinf «Informatika va axborot texnologiyalari» (M. R. Zakirova, 2026) darsligi asosida algoritmlar, dekompozitsiya, sikllar, xatolarni tuzatish va Scratch dasturlash muhiti.",
        "pdf_source": "4-sinf/informatika-4-sinf-uz.pdf",
        "chapters": [
            {
                "title": "1-bob. Algoritmlar, dekompozitsiya va ijrochilar",
                "description": "Algoritm tushunchasi va ifodalash usullari, murakkab masalani bosqichlarga ajratish va algoritm ijrochilari.",
                "page_range": "5–19-betlar",
                "lessons": [
                    {
                        "title": "Algoritmlar va ularni ifodalash usullari",
                        "summary": "Algoritm ta’rifi, xossalari hamda so‘zli, rasmli va blok-sxema ko‘rinishida tasvirlash.",
                        "book_page": "5–11-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Har kuni maktabga tayyorlanish, choy damlash yoki rasm chizishda ishlarni muayyan tartib bilan bajaramiz. Qo‘yilgan maqsadga yoki natijaga erishish uchun mo‘ljallangan aniq va tushunarli harakatlar ketma-ketligi algoritm deb ataladi (6–8-betlar).",
                            "Har qanday tartibsiz harakatlar algoritm bo‘la olmaydi! Algoritmda qadamlar tartibi qat’iy bo‘lishi, har bir buyruq aniq bo‘lishi va chekli qadamdan keyin natijaga olib kelishi shart (masalan, bosqichlar o‘rni almashib qolsa, ko‘zlangan natija chiqmaydi — 7-bet).",
                            "Algoritmlar turli usullarda ifodalanadi (9–10-betlar): 1) so‘zlar (matnli ro‘yxat) yordamida; 2) rasmlar va belgilar yordamida; 3) geometrik shakllardan tuzilgan grafik sxema — blok-sxema yordamida (oval — boshlanishi/tugashi, to‘g‘ri to‘rtburchak — harakat, romb — shart).",
                        ],
                        "key_rules": [
                            "Algoritm — maqsadga erishish uchun ijrochiga beriladigan aniq, tushunarli va tartibli ko‘rsatmalar ketma-ketligi.",
                            "Algoritmni ifodalash usullari: so‘zli, rasmli, blok-sxema va dasturlash tili.",
                            "Blok-sxemada «Boshlanishi» va «Tugashi» oval (yumaloqlangan) shaklda, harakatlar to‘rtburchakda, shart esa rombda yoziladi (5-bet).",
                        ],
                        "examples": [
                            {"title": "Smaylik chizish algoritmi (6-bet)", "text": "1) Sariq doira chizish -> 2) Ikki ko‘z chizish -> 3) Tabassum yoyini chizish."},
                            {"title": "Tartib buzilishi (7-bet)", "text": "Avval poyabzal kiyib, keyin paypoq kiyib bo‘lmaganidek, algoritmda qadamlar tartibini buzib bo‘lmaydi."},
                        ],
                        "quiz": [
                            q(
                                "Qo‘yilgan maqsadga erishish uchun aniq va tushunarli harakatlar ketma-ketligi nima deb ataladi (8, 17-betlar)?",
                                "Algoritm",
                                ["Piksel", "Sahna foni", "Monitor"],
                                "Darslikning 1- va 3-darslariga ko‘ra, bunday aniq harakatlar ketma-ketligi algoritm deyiladi.",
                            ),
                            q(
                                "Algoritmni geometrik shakllar va yo‘nalish chiziqlari yordamida grafik tasvirlash usuli qanday ataladi (5, 10-betlar)?",
                                "Blok-sxema",
                                ["Fotosurat", "Audioyozuv", "Lug‘at"],
                                "5- va 10-betlarga ko‘ra, geometrik bloklar yordamida tasvirlash blok-sxema deyiladi.",
                            ),
                            q(
                                "Algoritmdagi bosqichlarning o‘rni o‘zboshimchalik bilan almashtirib yuborilsa nima yuz beradi (7-bet)?",
                                "Kutilgan to‘g‘ri natijaga erishib bo‘lmaydi yoki xatolik yuzaga keladi",
                                ["Algoritm ikki barobar tez ishlaydi", "Hech narsa o‘zgarmaydi", "Kompyuter o‘z-o‘zidan yangi o‘yin yaratadi"],
                                "7-betdagi misolda ko‘rsatilganidek, qadamlar o‘rni almashsa kutilgan natija chiqmaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "Masalani bosqichlarga ajratish — dekompozitsiya",
                        "summary": "Katta va murakkab vazifani kichik, oson bajariladigan qismlarga bo‘lib yechish usuli.",
                        "book_page": "12–15-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Katta konstruktor yig‘ish, maktab bayramini tashkil etish yoki kompyuterda multfilm yaratish birdaniga bajarish uchun murakkab tuyuladi. Agar katta vazifani kichik va tushunarli qismlarga bo‘lib olsak, uni bajarish ham, jamoa o‘rtasida taqsimlash ham juda osonlashadi (12–13-betlar).",
                            "Informatikada katta va murakkab masalani kichik qismlarga (kichik vazifalarga) ajratish jarayoni dekompozitsiya deb ataladi (15-bet).",
                            "Dekompozitsiya yordamida xatoni tez topish, ishni ketma-ket rejalashtirish va bir nechta odam bir vaqtda turli qismlar ustida ishlashi mumkin bo‘ladi.",
                        ],
                        "key_rules": [
                            "Dekompozitsiya — murakkab masala yoki katta vazifani kichik, tushunarli qism va bosqichlarga ajratish (13–15-betlar).",
                            "Bosqichlarga ajratish ishni rejalashtirish, taqsimlash va nazorat qilishni yengillashtiradi.",
                            "Har bir kichik qism uchun alohida sodda algoritm tuzish mumkin.",
                        ],
                        "examples": [
                            {"title": "Konstruktor yig‘ish (12-bet)", "text": "Akmal va Aziza katta modelni qismlarga bo‘lib: 1) g‘ildiraklar, 2) korpus, 3) kabinani alohida yig‘ib birlashtiradilar."},
                            {"title": "Uy yig‘ishtirish dekompozitsiyasi", "text": "1) Kitoblarni javonga terish -> 2) Kiyimlarni taxlash -> 3) Changni artish -> 4) Polni supurish."},
                        ],
                        "quiz": [
                            q(
                                "Murakkab masalani kichik va oson bajariladigan qismlarga ajratish informatikada nima deb ataladi (15-bet)?",
                                "Dekompozitsiya",
                                ["Kompilyatsiya", "Animatsiya", "Piksel"],
                                "12–15-betlardagi 2-darsga ko‘ra, murakkab vazifani kichik bosqichlarga ajratish dekompozitsiya deyiladi.",
                            ),
                            q(
                                "Dekompozitsiya usulidan foydalanishning asosiy afzalligi nimada (13–14-betlar)?",
                                "Vazifani tushunish osonlashadi, ishni do‘stlar orasida taqsimlash va xatoni topish qulay bo‘ladi",
                                ["Masala yanada qiyinlashib ketadi", "Algoritm tuzishga hojat qolmaydi", "Kompyuter elektrsiz ishlaydi"],
                                "13–14-betlarga ko‘ra, kichik qismlarga bo‘lingan vazifa tez, tartibli va xatosiz bajariladi.",
                            ),
                            q(
                                "«Scratchda multfilm yaratish» loyihasini dekompozitsiya qilishga qaysi javob mos keladi?",
                                "1) Sahna fonini tanlash; 2) Qahramonlarni (Spraytlarni) qo‘shish; 3) Har biriga skript yozish; 4) Ovoz qo‘shib sinash",
                                ["Barcha tugmalarni tartibsiz bosib ko‘rish", "Kompyuterni o‘chirib qo‘yish", "Faqat bitta rasmga qarab o‘tirish"],
                                "Katta multfilm loyihasi sahna, qahramonlar, skriptlar va sinov kichik bosqichlariga ajratiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Algoritm ijrochilari va ularning buyruqlar tizimi",
                        "summary": "Inson, robot, kompyuter va Sprayt ijrochilari hamda ijrochining buyruqlar tizimi.",
                        "book_page": "16–19 va 38-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tuzilgan algoritmni tushunib, uni amalda bajara oladigan obyekt algoritm ijrochisi deb ataladi (17, 38-betlar). Inson, o‘rgatilgan jonivor, avtomat kir yuvish mashinasi, robot, kompyuter va Scratchdagi qahramon (Sprayt) algoritm ijrochisi bo‘la oladi.",
                            "Inson fikrlab, vaziyatga qarab mustaqil qaror qabul qila olsa, robot va kompyuter — formal (rasmiy) ijrochilardir: ular o‘ylamaydi, faqat inson dasturlab bergan buyruqlarni aynan va aniq bajaradi (19-bet).",
                            "Har bir ijrochi faqat o‘zi tushunadigan va bajara oladigan chekli buyruqlar yig‘indisiga — buyruqlar tizimiga (SKB) ega (18, 38-betlar). Masalan, robot-changyutkichga «she’r yodla» buyrug‘ini bersak, u buni bajara olmaydi, chunki bu buyruq uning buyruqlar tizimida yo‘q!",
                        ],
                        "key_rules": [
                            "Ijrochi — algoritmdagi buyruqlarni bajara oladigan inson, robot, kompyuter yoki dasturiy obyekt (Sprayt).",
                            "Robot — inson kiritgan dastur asosida buyruqlarni avtomatik bajaradigan qurilma (19-bet).",
                            "Ijrochining buyruqlar tizimi — mazkur ijrochi tushunadigan va bajara oladigan barcha aniq buyruqlar to‘plami (38-bet).",
                        ],
                        "examples": [
                            {"title": "Juftlik o‘yini (16-bet)", "text": "A o‘quvchi — algoritm muallifi («3 katak o‘ngga, 2 katak pastga chiz»), B o‘quvchi — ijrochi."},
                            {"title": "Moslik (18-bet)", "text": "Har bir ijrochi uchun aynan uning buyruqlar tizimiga mos algoritm tuziladi."},
                        ],
                        "quiz": [
                            q(
                                "Algoritmdagi ko‘rsatmalarni bajaradigan inson, robot, kompyuter yoki Sprayt umumiy nom bilan qanday ataladi (17, 38-betlar)?",
                                "Algoritm ijrochisi",
                                ["Sahna dekoratsiyasi", "Fayl kengaytmasi", "Klaviatura"],
                                "17- va 38-betlarga ko‘ra, algoritmni bajaradigan obyekt ijrochi deyiladi.",
                            ),
                            q(
                                "Muayyan ijrochi tushuna oladigan va bajara oladigan barcha buyruqlar jamlanmasi nima deb ataladi (38-bet)?",
                                "Ijrochining buyruqlar tizimi",
                                ["Ekran piksellari", "Fonlar kutubxonasi", "Shovqin darajasi"],
                                "38-betga ko‘ra, har bir ijrochining o‘z buyruqlar tizimi mavjud.",
                            ),
                            q(
                                "Nima uchun robot-changyutkichga «Osh pishir» degan buyruq berilsa bajara olmaydi?",
                                "Bu buyruq robot-changyutkichning buyruqlar tizimiga kirmagani uchun",
                                ["Robot faqat kechasi ishlagani uchun", "Algoritm qog‘ozga yozilmagani uchun", "Xonada chiroq yoniq bo‘lgani uchun"],
                                "Har bir texnik ijrochi faqat o‘z buyruqlar tizimidagi amallarnigina bajara oladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi: Algoritmlar va ijrochilar",
                "midterm_description": "Algoritm, blok-sxema, dekompozitsiya va ijrochilar bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Blok-sxemada algoritmning «Boshlanishi» va «Tugashi» qanday shakl ichiga yoziladi (5-bet)?",
                        "Yumaloqlangan to‘rtburchak (oval) ichiga",
                        ["Uchburchak ichiga", "Besh yulduz ichiga", "Nuqta ustiga"],
                        "5-betdagi blok-sxemada «boshlanishi» va «tugashi» oval shaklda, shart esa rombda ko‘rsatilgan.",
                    ),
                    q(
                        "Blok-sxemada «ha» va «yo‘q» tarmoqlari chiqadigan «shart» bloki qaysi geometrik shakl bilan ifodalanadi (5-bet)?",
                        "Romb",
                        ["Doira", "To‘g‘ri chiziq", "Kvadrat"],
                        "5-betdagi bob muqovasi sxemasida «shart» romb shaklida berilib, undan «ha» va «yo‘q» yo‘nalishlari chiqqan.",
                    ),
                    q(
                        "Insonning buyruqlarini dastur asosida bajaradigan avtomatik texnik qurilma nima deb ataladi (19-bet)?",
                        "Robot",
                        ["Daftar", "Chizg‘ich", "Doska"],
                        "19-betga ko‘ra, robot — insonning buyruqlarini bajaradigan qurilma.",
                    ),
                    q(
                        "Ijrochiga buyruq yozayotganda eng muhim qoida qaysi?",
                        "Buyruqlar aniq, bir ma’noli va ijrochining buyruqlar tizimiga mos bo‘lishi",
                        ["Buyruqlar imkon qadar tushunarsiz topishmoq bo‘lishi", "Bosqichlar teskari tartibda bo‘lishi", "Oxiri hech qachon tugamasligi"],
                        "Algoritm ijrochi uchun aniq va tushunarli bo‘lsagina to‘g‘ri natija beradi.",
                    ),
                ],
            },
            {
                "title": "2-bob. Takrorlanuvchi algoritmlar va xatolarni tuzatish",
                "description": "Siklik (takrorlanuvchi) algoritmlar, algoritmni qisqartirish hamda algoritmdagi mantiqiy xatolarni topish va tuzatish.",
                "page_range": "20–27-betlar",
                "lessons": [
                    {
                        "title": "Takrorlanuvchi (siklik) algoritmlar",
                        "summary": "Hayotdagi va dasturlardagi takrorlanuvchi harakatlar hamda sikldan foydalanish foydasi.",
                        "book_page": "20–23-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Kundalik hayotda va tabiatda ko‘plab jarayonlar qayta-qayta takrorlanadi: odam yurganda «o‘ng qadam — chap qadam» harakati, hafta kunlari, kun va tun almashinishi, zinadan yuqoriga ko‘tarilish. Muayyan harakatlar guruhi bir necha marta qayta bajariladigan algoritm takrorlanuvchi (yoki siklik) algoritm deb ataladi (20–23-betlar).",
                            "Masalan, kvadrat chizish uchun «Oldinga 100 qadam yur va 90° ga buril» buyruqlarini 4 marta alohida yozish o‘rniga «4 marta takrorla: [Oldinga 100 qadam, 90° ga buril]» deb yozish kifoya!",
                            "22-betga ko‘ra, algoritmda takrorlashdan (sikldan) foydalanish yozuvni ancha qisqartiradi, vaqtni tejaydi va xato qilish ehtimolini kamaytiradi.",
                        ],
                        "key_rules": [
                            "Takrorlanuvchi (siklik) algoritm — bir xil harakatlar ketma-ketligi ko‘p marta qayta bajariladigan algoritm (23-bet).",
                            "Sikl tanasi — qayta-qayta takrorlanadigan buyruqlar guruhi.",
                            "Takrorlash bloki dasturni ixcham, tushunarli va oson tahrirlanadigan qiladi.",
                        ],
                        "examples": [
                            {"title": "Hayotiy sikl (21-bet)", "text": "10 ta gulga suv quyish: «10 marta takrorla: [navbatdagi tuvakka suv quy, keyingisiga o‘t]»."},
                            {"title": "Geometrik sikl", "text": "Teng tomonli uchburchak chizishda «oldinga yur va 120° buril» bloki 3 marta takrorlanadi."},
                        ],
                        "quiz": [
                            q(
                                "Bir xil harakatlar ketma-ketligini ko‘p marta qayta bajarish uchun qanday algoritm turidan foydalaniladi (23-bet)?",
                                "Takrorlanuvchi (siklik) algoritmdan",
                                ["Faqat bitta qadamli chiziqli yozuvdan", "Xato algoritmdan", "Bo‘sh algoritmdan"],
                                "20–23-betlarga ko‘ra, bunday algoritmlar takrorlanuvchi (siklik) algoritmlar deyiladi.",
                            ),
                            q(
                                "Algoritmda takrorlashdan foydalanish nimaga yordam beradi (22-bet)?",
                                "Buyruqlar yozuvini qisqartirishga, vaqtni tejashga va xatolarni kamaytirishga",
                                ["Dasturni 10 barobar uzaytirishga", "Kompyuter xotirasini to‘ldirib yuborishga", "Natijani yashirishga"],
                                "22-betda takrorlash algoritmni ixchamlashtirishi va soddalashtirishi ko‘rsatilgan.",
                            ),
                            q(
                                "Robot «5 marta takrorla: [2 qadam oldinga yur]» algoritmini bajarsa, u jami nechta qadam oldinga siljiydi?",
                                "10 qadam",
                                ["7 qadam", "5 qadam", "2 qadam"],
                                "Har safar 2 qadamdan 5 marta takrorlangani uchun: 5 × 2 = 10 qadam.",
                            ),
                        ],
                    },
                    {
                        "title": "Algoritmdagi xatolarni aniqlash va tuzatish",
                        "summary": "Nima uchun kichik xato ham noto‘g‘ri natijaga olib kelishi va qadamma-qadam tekshirish usuli.",
                        "book_page": "24–27-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Algoritm tuzishda yo‘l qo‘yilgan hatto bitta kichik xato — tushib qolgan buyruq, noto‘g‘ri burilish yo‘nalishi (chap o‘rniga o‘ng) yoki noto‘g‘ri takrorlash soni — butun ishni noto‘g‘ri natijaga olib keladi (26-bet).",
                            "Dasturlashda bunday xato «bag» (bug), xatoni izlab topib to‘g‘rilash jarayoni esa xatoni tuzatish (debugging / sozlash) deyiladi.",
                            "Xatoni topish uchun algoritmni boshidan boshlab o‘zimiz ijrochi o‘rnida qadamma-qadam bajarib ko‘ramiz (25, 27-betlar), qaysi qadamda natija kutilganidan og‘ib ketganini aniqlaymiz va o‘sha buyruqni tuzatamiz.",
                        ],
                        "key_rules": [
                            "Algoritmdagi xato turlari: 1) noto‘g‘ri buyruq; 2) tushirib qoldirilgan qadam; 3) qadamlar o‘rnining almashib qolishi.",
                            "Barcha ishni qaytadan bajarmaslik uchun algoritmni ishga tushirishdan oldin qadamma-qadam tekshirish ma’qul (26-bet).",
                            "Sinov (testlash) — algoritm to‘g‘ri ishlashiga ishonch hosil qilish jarayoni.",
                        ],
                        "examples": [
                            {"title": "Katakli yo‘lak tekshiruvi (25-bet)", "text": "Robot xazinaga yetish o‘rniga devorga urilsa, burilish yo‘nalishi (o‘ng/chap) yoki qadamlar soni tekshiriladi."},
                            {"title": "Tadqiqot (27-bet)", "text": "Do‘stingiz tuzgan kichik algoritmni qadamma-qadam bajarib, yashiringan xatoni toping."},
                        ],
                        "quiz": [
                            q(
                                "Algoritmdagi yashirin xatoni aniqlashning eng ishonchli usuli qaysi (25–27-betlar)?",
                                "Algoritmni boshidan oxirigacha qadamma-qadam sinab (bajarib) tekshirish",
                                ["Monitorni o‘chirib yoqish", "Barcha buyruqlarni o‘chirib tashlash", "Xatoga e’tibor bermaslik"],
                                "25–27-betlarga ko‘ra, qadamma-qadam bajarib ko‘rish xato aynan qaysi qadamda ekanini ko‘rsatadi.",
                            ),
                            q(
                                "Robot maqsadga borish uchun «3 qadam oldinga -> o‘ngga buril -> 2 qadam oldinga» yurishi kerak edi. Agar dasturchi «o‘ngga buril» qadamini unutib qoldirsa nima bo‘ladi?",
                                "Robot burilmasdan to‘g‘riga 5 qadam ketib, boshqa nuqtaga borib qoladi",
                                ["Robot o‘zi bilib o‘ngga buriladi", "Robot 1 qadam orqaga qaytadi", "Natija baribir to‘g‘ri chiqadi"],
                                "Formal ijrochi tushirib qoldirilgan buyruqni o‘zi o‘ylab topmaydi va to‘g‘riga 3+2=5 qadam yurib ketadi.",
                            ),
                            q(
                                "26-betdagi qoidaga ko‘ra, barcha ishni boshidan qayta qilmaslik uchun nima qilish ma’qul?",
                                "Xatoni oldindan tekshirib topish va tuzatish",
                                ["Hech qachon reja tuzmaslik", "Eng oxirida kompyuterni almashtirish", "Algoritm yozmaslik"],
                                "26-betda: «Barcha ishni qaytadan bajarmaslik uchun xatoni oldindan topgan ma’qul» deb ta’kidlangan.",
                            ),
                        ],
                    },
                    {
                        "title": "Mantiqiy ketma-ketlik va blok-sxema mashqlari",
                        "summary": "Siklik va tarmoqlanuvchi jarayonlarni blok-sxemada o‘qish hamda qadamlar sonini hisoblash.",
                        "book_page": "5 va 21–27-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Ko‘plab masalalarda takrorlash ma’lum bir shart bajarilguncha davom etadi: masalan, «Idish to‘ldimi? Yo‘q bo‘lsa -> yana bir stakan suv quy; Ha bo‘lsa -> to‘xta». Bunday blok-sxemada shart (romb) orqaga — harakat blokiga qaytuvchi strelka hosil qiladi.",
                            "Katakli maydonda harakatlanuvchi ijrochi masalalarini yechishda koordinata va yo‘nalishga diqqat qilish kerak: ijrochi qaysi tomonga qarab turgani keyingi «oldinga» buyrug‘i qayerga olib borishini belgilaydi!",
                            "180° ga burilish ijrochini qarama-qarshi (orqa) tomonga, ikki marta 90° o‘ngga burilish ham qarama-qarshi tomonga, to‘rt marta 90° o‘ngga burilish esa (4 × 90° = 360°) dastlabki qaragan yo‘nalishiga qaytaradi.",
                        ],
                        "key_rules": [
                            "Blok-sxemada strelkaning yuqoridagi oldingi qadamga qaytishi sikl (takrorlash) borligini bildiradi.",
                            "Ijrochining 4 marta 90° bir tomonga burilishi (360°) uni dastlabki yo‘nalishiga qaytaradi.",
                            "Sikl ichida bir nechta buyruq bo‘lsa, har takrorlashda ularning barchasi tartib bilan bajariladi.",
                        ],
                        "examples": [
                            {"title": "Yo‘nalish hisobi", "text": "Shimolga qaragan robot 90° o‘ngga burilsa Sharqqa, yana 90° o‘ngga burilsa Janubga qaraydi."},
                            {"title": "Sikl hisobi", "text": "«3 marta takrorla: [4 qadam oldinga, 1 qadam orqaga]» -> har siklda 4−1=3 qadam, jami 3×3=9 qadam."},
                        ],
                        "quiz": [
                            q(
                                "Ijrochi «4 marta takrorla: [3 qadam oldinga, 1 qadam orqaga]» algoritmini to‘g‘ri yo‘lakda bajarsa, boshlang‘ich joyidan necha qadam oldinda bo‘ladi?",
                                "8 qadam",
                                ["12 qadam", "16 qadam", "4 qadam"],
                                "Har bir takrorlashda 3 − 1 = 2 qadam oldinga siljiydi; 4 marta takrorlanganda: 4 × 2 = 8 qadam.",
                            ),
                            q(
                                "Yuqoriga qarab turgan robot ikki marta ketma-ket «90° o‘ngga buril» buyrug‘ini bajarsa, qaysi tomonga qarab qoladi?",
                                "Pastga (qarama-qarshi tomonga)",
                                ["Yuqoriga", "Chapga", "O‘ngga"],
                                "90° + 90° = 180° burilish robotni dastlabki yo‘nalishiga teskari — pastga qaratadi.",
                            ),
                            q(
                                "Blok-sxemada yo‘nalish chizig‘ining (strelkaning) pastdan yuqoridagi oldingi harakatga qaytib borishi nimani anglatadi?",
                                "Takrorlanish (sikl) jarayonini",
                                ["Dastur o‘chib qolganini", "Chizma xato chizilganini", "Kompyuter qotib qolganini"],
                                "Shartdan keyin oldingi qadamga qaytuvchi chiziq harakatlar takrorlanishini (siklni) ifodalaydi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi: Sikllar va xatolarni tuzatish",
                "midterm_description": "Takrorlanuvchi algoritmlar va xatolarni topish mavzulari bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Kvadrat chizuvchi robot uchun «N marta takrorla: [50 qadam yur, 90° o‘ngga buril]» algoritmida N nechaga teng bo‘lishi kerak?",
                        "4 ga",
                        ["3 ga", "2 ga", "6 ga"],
                        "Kvadratning 4 ta teng tomoni va 4 ta to‘g‘ri burchagi bo‘lgani uchun sikl 4 marta takrorlanadi.",
                    ),
                    q(
                        "«Choy damlash» algoritmi: 1) Choynakka quruq choy solish; 2) Sovuq suvni choynakka quyish; 3) Choygumda suv qaynatish; 4) Damlashga qo‘yish. Bu algoritmda qanday xato bor?",
                        "2- va 3-qadamlar o‘rni almashib qolgan: avval suv qaynatilib, qaynoq suv choynakka quyilishi kerak",
                        ["1-qadam ortiqcha", "Hech qanday xato yo‘q", "Choynak kerak emas"],
                        "Qadamlar ketma-ketligi buzilgan: choy damlash uchun avval suv qaynatiladi, so‘ng qaynoq suv quyiladi.",
                    ),
                    q(
                        "«6 marta takrorla: [gul chiz, barg chiz]» algoritmi bajarilgach jami nechta shakl (gul va barg birgalikda) chiziladi?",
                        "12 ta (6 ta gul va 6 ta barg)",
                        ["6 ta", "8 ta", "18 ta"],
                        "Har bir takrorlashda 2 ta shakl chiziladi; 6 × 2 = 12 ta.",
                    ),
                    q(
                        "Agar siklning to‘xtash sharti hech qachon bajarilmasa (masalan, cheksiz takrorlansa), nima yuz beradi?",
                        "Dastur to‘xtamasdan bir xil amalni cheksiz takrorlayveradi",
                        ["Dastur 1 soniyada o‘zi tugaydi", "Kompyuter yangi klaviatura chiqaradi", "Sikl bir marta ham ishlamaydi"],
                        "To‘xtash sharti bo‘lmagan sikl foydalanuvchi to‘xtatmaguncha cheksiz davom etadi.",
                    ),
                ],
            },
            {
                "title": "3-bob. «Scratch» blokli dasturlash muhiti",
                "description": "Scratch interfeysi, buyruq bloklari, piksel, skript, Spraytlar va Sahna foni bilan ishlash.",
                "page_range": "28–38-betlar",
                "lessons": [
                    {
                        "title": "«Scratch» dasturlash muhiti, piksel va skriptlar",
                        "summary": "Scratch oynasi qismlari, rangli buyruq bloklari, piksel o‘lchovi va birinchi skriptni ishga tushirish.",
                        "book_page": "28–33-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Scratch — bolalar uchun maxsus yaratilgan vizual blokli dasturlash muhiti bo‘lib, unda dasturlar murakkab kod yozmasdan, xuddi konstruktor bo‘laklari kabi rangli bloklarni bir-biriga ulash orqali tuziladi (28–29, 38-betlar).",
                            "Scratchda buyruqlarni bajaradigan asosiy qahramon (odatda mitti mushukcha) Sprayt deb ataladi (38-bet). Chap tomonda ranglar bo‘yicha ajratilgan Buyruqlar palitrasi (Harakat — ko‘k, Ko‘rinish — binafsha, Tovush — pushti, Hodisalar — sariq, Boshqaruv — to‘q sariq), o‘rtada skript yig‘iladigan Dasturlash maydoni, o‘ngda esa natija ko‘rinadigan Sahna joylashgan (30-bet).",
                            "Bir-biriga ulangan buyruq bloklari zanjiri skript deyiladi. Qahramonning ekrandagi o‘lchami va siljish qadami ekrandagi mitti yorug‘lik nuqtalari — piksellarda o‘lchanadi (31–32-betlar). Odatda skript «Yashil bayroqcha bosilganda» bloki bilan ishga tushiriladi.",
                        ],
                        "key_rules": [
                            "Scratch — dasturlar rangli bloklardan yig‘iladigan blokli dasturlash muhiti (38-bet).",
                            "Sprayt — Scratch dasturida buyruqlarni bajaradigan qahramon (ijrochi).",
                            "Skript — ma’lum vazifani bajarish uchun bir-biriga tutashtirilgan buyruq bloklari ketma-ketligi; Piksel — ekrandagi tasvir nuqtasi (31-bet).",
                        ],
                        "examples": [
                            {"title": "Qadamni o‘zgartirish (32-bet)", "text": "«10 qadam yurish» blokidagi 10 soni ustiga bosib 50 yoki 100 ga o‘zgartirsak, Sprayt uzoqroq siljiydi."},
                            {"title": "Ilk skript", "text": "[Yashil bayroqcha bosilganda] -> [50 qadam yurish] -> [2 soniya «Salom!» deyish]."},
                        ],
                        "quiz": [
                            q(
                                "Scratch dasturlash muhitida buyruqlarni bajaradigan qahramon nima deb ataladi (38-bet)?",
                                "Sprayt",
                                ["Brauzer", "Papka", "Kursor"],
                                "38-betga ko‘ra, Scratch dasturidagi buyruqlarni bajaradigan qahramon Sprayt deb ataladi.",
                            ),
                            q(
                                "Kompyuter ekranidagi tasvirni hosil qiluvchi va qahramon o‘lchami belgilanadigan mitti nuqtalar nima deyiladi (31-bet)?",
                                "Piksellar",
                                ["Fayllar", "Papka yorliqlari", "Dinamiklar"],
                                "31-betga ko‘ra, qahramonning o‘lchami va qadami ekrandagi nuqtalar — piksellarda belgilanadi.",
                            ),
                            q(
                                "Scratchda bir-biriga ketma-ket ulangan rangli buyruq bloklari to‘plami nima deb ataladi?",
                                "Skript",
                                ["Antivirus", "Printer", "Kalkulyator"],
                                "Scratchda har bir Sprayt yoki Sahna uchun yig‘ilgan buyruq bloklari ketma-ketligi skript deyiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Spraytlar va obyektlarni boshqarish",
                        "summary": "Sahnaga yangi Sprayt qo‘shish va har bir Sprayt uchun alohida skript yozish.",
                        "book_page": "34–36-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Multfilm va o‘yinlarda xuddi teatr sahnasidagi aktyorlar kabi bitta emas, bir nechta qahramon — Spraytlar birgalikda qatnashadi (34-bet).",
                            "Sahnaga yangi qahramon qo‘shish uchun ekranning pastki o‘ng qismidagi «Spraytni tanlash» tugmasi bosiladi va ochilgan Spraytlar kutubxonasidan kerakli qahramon tanlanadi (yoki o‘zimiz chizamiz — 35-bet).",
                            "36-betdagi juda muhim qoida: har bir Sprayt uchun skript ALOHIDA yoziladi! Qaysi qahramonga buyruq yozmoqchi bo‘lsak, avval pastki ro‘yxatdan o‘sha Sprayt belgisi ustiga bosib uni faollashtirib olamiz.",
                        ],
                        "key_rules": [
                            "Yangi qahramon pastki o‘ng burchakdagi «Spraytni tanlash» tugmasi orqali Spraytlar kutubxonasidan qo‘shiladi (35-bet).",
                            "Har bir Spraytning o‘z dasturlash maydoni bor va har biriga skript alohida yoziladi (36-bet).",
                            "Spraytlarni teatr aktyorlariga qiyoslash mumkin: har biri o‘z rolini (skriptini) ijro etadi.",
                        ],
                        "examples": [
                            {"title": "Ikki qahramon suhbati (34–36-betlar)", "text": "Mushuk Spraytida «Salom, Kuchukcha!» skripti, Kuchukcha Spraytida esa 2 soniya kutib «Salom, do‘stim!» skripti yoziladi."},
                            {"title": "Spraytni boshqarish", "text": "Sprayt nomi, o‘lchami (foizda) va koordinatasi (x, y) Spraytlar panelidan sozlanadi."},
                        ],
                        "quiz": [
                            q(
                                "Scratch loyihasiga yangi qahramon qo‘shish uchun qaysi tugmadan foydalaniladi (35-bet)?",
                                "Pastki qismdagi «Spraytni tanlash» tugmasidan",
                                ["«Dasturdan chiqish» tugmasidan", "«Kompyuterni o‘chirish» tugmasidan", "«Ovozni pasaytirish» tugmasidan"],
                                "35-betga ko‘ra, yangi qahramon «Spraytni tanlash» tugmasi va Spraytlar kutubxonasi orqali qo‘shiladi.",
                            ),
                            q(
                                "Loyihada 3 ta Sprayt bo‘lsa, ularning skriptlari qanday yoziladi (36-bet)?",
                                "Har bir Spraytni pastki ro‘yxatdan tanlab, uning skripti alohida yoziladi",
                                ["Barcha Spraytlar faqat bitta umumiy qatorga majburan yoziladi", "Faqat birinchi Spraytga skript yozish mumkin, qolganlariga mumkin emas", "Skript faqat klaviaturada rus tilida yoziladi"],
                                "36-betda: «Har bir Sprayt uchun skript alohida yoziladi» deb alohida ta’kidlangan.",
                            ),
                            q(
                                "36-betda Spraytlar teatrda kimlarga qiyoslangan?",
                                "Sahnadagi aktyorlarga",
                                ["Tomoshabin o‘rindiqlariga", "Chipta sotuvchiga", "Teatr eshigiga"],
                                "36-betga ko‘ra, Spraytlar aktyorlar bo‘lsa, Sahna barcha voqealar sodir bo‘ladigan joydir.",
                            ),
                        ],
                    },
                    {
                        "title": "Sahna foni bilan ishlash va multfilm loyihasi",
                        "summary": "Sahna fonini o‘zgartirish, fonlar kutubxonasi, optimal Spraytlar soni va yakuniy loyiha.",
                        "book_page": "36–38-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Scratchda barcha voqealar sodir bo‘ladigan maydon Sahna deyiladi va u teatr dekoratsiyalariga o‘xshaydi (36-bet). Sahna fonini (xona, o‘rmon, kosmos, maktab, dengiz va h.k.) o‘zgartirish uchun ekranning pastki o‘ng burchagidagi «Sahna» (Fon tanlash) belgisini bosib, fonlar kutubxonasidan mos tasvir tanlanadi.",
                            "Bitta loyihada bir nechta fon saqlash va multfilm davomida ularni ketma-ket almashtirish mumkin; hatto Sahnaning o‘ziga ham skript (fon almashtirish, musiqa ijro etish) yozsa bo‘ladi!",
                            "37-betdagi qiziqarli texnik faktga ko‘ra, bitta Scratch loyihasiga texnik jihatdan 1000 tagacha Sprayt qo‘shish mumkin, biroq dastur kompyuterda qotmasdan tez va ravon ishlashi uchun 10–15 tadan ko‘p Sprayt ishlatmagan ma’qul.",
                        ],
                        "key_rules": [
                            "Sahna — barcha voqealar yuz beradigan maydon; uning ko‘rinishi fonlar kutubxonasi orqali o‘zgartiriladi (36-bet).",
                            "Sahnaning o‘zi ham buyruqlarni (fonni o‘zgartirish, musiqa qo‘yish) bajara oladi.",
                            "Bitta Scratch loyihasiga 1000 tagacha Sprayt qo‘shish mumkin, ammo tez ishlashi uchun 10–15 tadan ko‘p ishlatmaslik tavsiya etiladi (37-bet).",
                        ],
                        "examples": [
                            {"title": "Fon almashtirish (36-bet)", "text": "Multfilm 1-sahnasida «Maktab hovlisi» foni, qahramon eshikdan kirgach «Sinf xonasi» foni ochiladi."},
                            {"title": "Loyiha bosqichlari (37-bet)", "text": "«Scratch dasturida multfilm yaratish»: ssenariy -> fonlar -> Spraytlar -> harakat va muloqot skriptlari -> namoyish."},
                        ],
                        "quiz": [
                            q(
                                "37-betdagi ma’lumotga ko‘ra, bitta Scratch loyihasiga nechtacha Sprayt qo‘shish mumkin va dastur tez ishlashi uchun nechtadan oshirmagan ma’qul?",
                                "1000 tagacha qo‘shish mumkin, ammo tez ishlashi uchun 10–15 tadan ko‘p ishlatmagan ma’qul",
                                ["Faqat 2 tagacha qo‘shish mumkin", "Faqat 5 tagacha qo‘shish mumkin", "Cheksiz qo‘shilsa kompyuter tezligi oshadi"],
                                "37-betda: «Bitta Scratch loyihasiga 1000 tagacha Sprayt qo‘shish mumkin, ammo dastur tez ishlashi uchun 10–15 tadan ko‘p Sprayt ishlatmagan ma’qul» deb yozilgan.",
                            ),
                            q(
                                "Scratch dasturida Sahna haqida aytilgan qaysi fikr TO‘G‘RI (36-bet)?",
                                "Sahnada bir nechta fonni saqlash, ularni almashtirish va Sahnaning o‘ziga ham musiqa/fon buyruqlarini berish mumkin",
                                ["Sahna faqat oppoq bo‘ladi va uni o‘zgartirib bo‘lmaydi", "Sahnada faqat bitta Sprayt tura oladi", "Sahna faqat matn yozish daftari hisoblanadi"],
                                "36-betga ko‘ra, Sahnada bir nechta fon saqlash va Sahnaning o‘ziga ham skript yozish mumkin.",
                            ),
                            q(
                                "Sahna fonini o‘zgartirish tugmasi Scratch oynasining qaysi qismida joylashgan (36-bet)?",
                                "Ekranning pastki o‘ng qismida",
                                ["Klaviatura ostida", "Brauzerning yopish (X) tugmasida", "Kompyuter sichqonchasi ichida"],
                                "36-betga ko‘ra, Sahna fonini tanlash belgisi ekranning pastki o‘ng qismida joylashgan.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi: Scratch dasturlash muhiti",
                "midterm_description": "Scratch interfeysi, Sprayt, skript, piksel va Sahna bilan ishlash bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Scratch qanday dasturlash muhiti hisoblanadi (38-bet)?",
                        "Dasturlar rangli bloklardan tuziladigan blokli vizual dasturlash muhiti",
                        ["Faqat rasm bo‘yaydigan oddiy bo‘yoq dasturi", "Faqat musiqa eshitadigan pleyer", "Faqat jadval hisoblaydigan kalkulyator"],
                        "38-betdagi bob xulosasiga ko‘ra, Scratch — dasturlar rangli bloklardan tuziladigan blokli dasturlash muhitidir.",
                    ),
                    q(
                        "Scratchda qahramonlar tushunadigan barcha buyruq bloklari ekranning qaysi tomonida joylashgan (30-bet)?",
                        "Chap tomondagi Buyruqlar palitrasida",
                        ["O‘ng tomondagi Sahna ortida", "Monitorning orqa qopqog‘ida", "Faqat internet qidiruv satrida"],
                        "30-betga ko‘ra, barcha buyruqlar chap tomondagi Buyruqlar bo‘limida (palitrasida) joylashgan.",
                    ),
                    q(
                        "«10 qadam yurish» buyrug‘idagi qadamlar sonini 100 qadamga o‘zgartirish uchun nima qilinadi (32-bet)?",
                        "Sichqoncha bilan 10 soni ustiga bosib, klaviaturadan 100 kiritiladi",
                        ["10 ta yangi Sprayt qo‘shiladi", "Sahna foni 10 marta o‘chiriladi", "Kompyuter qayta yuklanadi"],
                        "32-betda blok ichidagi oq darchadagi 10 soni ustiga bosib yangi son kiritish tushuntirilgan.",
                    ),
                    q(
                        "Ikki Sprayt navbat bilan suhbatlashadigan multfilmda ikkalasi bir vaqtda ustma-ust gapirib yubormasligi uchun qaysi blokdan foydalaniladi?",
                        "«... soniya kutish» boshqaruv blokidan (yoki xabar uzatishdan)",
                        ["«Fonni o‘chirish» blokidan", "«O‘lchamni 0 qilish» blokidan", "Hech qanday blok ishlatilmaydi"],
                        "Birinchi qahramon gapirayotgan vaqtda ikkinchi qahramon «kutish» bloki yordamida o‘z navbatini kutadi.",
                    ),
                ],
            },
        ],
        "final_title": "4-sinf «Informatika» fanidan Yakuniy nazorat testi",
        "final_description": "4-sinf «Informatika va axborot texnologiyalari» darsligining barcha mavzulari yuzasidan 30 daqiqalik yakuniy sinov.",
        "final_questions": [
            q(
                "Atamalarni ta’rifi bilan to‘g‘ri moslashtiring: 1) Algoritm; 2) Dekompozitsiya; 3) Ijrochi.",
                "1 — aniq harakatlar ketma-ketligi; 2 — masalani kichik bosqichlarga ajratish; 3 — buyruqlarni bajaruvchi obyekt",
                ["1 — kompyuter ekrani; 2 — xatoni ko‘paytirish; 3 — Sahna foni", "1 — masalani bo‘lish; 2 — rasm chizish; 3 — piksel", "Uchalasi ham bitta tushuncha"],
                "1–3-darslardagi asosiy ta’riflar birinchi variantda to‘liq va aniq moslashtirilgan.",
            ),
            q(
                "Kompyuter xonasida ishlashda xavfsizlik texnikasi qoidasiga TO‘G‘RI keladigan javobni belgilang.",
                "Elektr simlariga tegmaslik, kompyuter oldida ovqatlanmaslik/ichimlik qo‘ymaslik va to‘g‘ri qomatda o‘tirish",
                ["Ho‘l qo‘l bilan elektr rozetkasini ushlash", "Klaviatura ustiga sharbat to‘kib ko‘rish", "Monitor ekraniga qalam uchi bilan bosish"],
                "Darslikdagi «Ogoh bo‘l!» rukni elektr xavfsizligi va ko‘z-umurtqa salomatligiga amal qilishni eslatadi.",
            ),
            q(
                "Scratchda Sprayt «5 marta takrorla: [30 piksel oldinga yur]» skriptini bajarsa, jami necha piksel masofaga siljiydi?",
                "150 piksel",
                ["35 piksel", "120 piksel", "30 piksel"],
                "5 × 30 = 150 piksel.",
            ),
            q(
                "Quyidagilardan qaysi biri algoritm IJROCHISI bo‘la OLMAYDI (38-bet)?",
                "Oddiy tosh bo‘lagi",
                ["Robot-changyutkich", "Scratchdagi Sprayt", "O‘quvchi va kompyuter"],
                "38-betga ko‘ra, inson, robot, kompyuter va Sprayt buyruqlarni bajara oladigan ijrochilardir; oddiy toshning buyruqlar tizimi yo‘q.",
            ),
            q(
                "Algoritmni ifodalashning qaysi usuli geometrik figuralar (oval, to‘rtburchak, romb) va strelkalardan foydalanadi?",
                "Blok-sxema usuli",
                ["Faqat og‘zaki hikoya usuli", "Audio yozuv usuli", "Jadvalsiz raqamlar usuli"],
                "Geometrik bloklar va yo‘nalish chiziqlaridan iborat grafik tasvir blok-sxema deyiladi.",
            ),
            q(
                "Sprayt teng tomonli oltiburchak chizishi uchun «N marta takrorla: [60 qadam yur, 60° buril]» siklida N nechaga teng bo‘lishi kerak?",
                "6 ga",
                ["4 ga", "3 ga", "10 ga"],
                "Oltiburchakning 6 ta tomoni va 6 ta burchagi bo‘lgani uchun harakat 6 marta takrorlanadi (6 × 60° = 360°).",
            ),
            q(
                "Scratchda yozilgan tayyor dasturni (barcha Spraytlar skriptini) bir vaqtda ishga tushirish uchun odatda sahna tepasidagi qaysi belgi bosiladi?",
                "Yashil bayroqcha belgisi",
                ["Qizil sakkizburchak (To‘xtatish) belgisi", "Ovozni o‘chirish belgisi", "Sahna fonini o‘chirish belgisi"],
                "Scratchda «Yashil bayroqcha» loyihani ishga tushiradi, qizil belgi esa barcha skriptlarni to‘xtatadi.",
            ),
        ],
    },
]
