"""
5-sinf faol fanlari o‘quv kontenti:
1) Matematika (5-sinf/5-sinf 5-Sinf Matematika (1-qism).pdf — Erik Chan Chun Ming, "AHA! Matematika", 180 bet)
2) Ona tili (5-sinf/5-sinf 5-Sinf Ona tili (1-qism).pdf — K. Mavlonova va b., 150 bet)
3) Informatika (5-sinf/5-sinf 5-Sinf Informatika va AT.pdf — Cambridge ICT Starters, 176 bet)
"""

from __future__ import annotations

from typing import Any

from scripts.curriculum.helpers import q

GRADE_5_SUBJECTS: list[dict[str, Any]] = [
    # =========================================================================
    # 1. MATEMATIKA (5-sinf — AHA! Matematika)
    # =========================================================================
    {
        "grade_number": 5,
        "name": "Matematika",
        "slug": "5-sinf-matematika",
        "icon": "calculator",
        "color": "#2563EB",
        "description": "5-sinf «AHA! Matematika» (I qism) darsligi asosida 10 milliongacha natural sonlar, to‘rt amal, oddiy va aralash kasrlar, uchburchak yuzi, hajm hamda nisbatlar.",
        "pdf_source": "5-sinf/5-sinf 5-Sinf Matematika (1-qism).pdf",
        "chapters": [
            {
                "title": "1-bob. Natural sonlar va sonlar ustida to‘rt amal",
                "description": "10 milliongacha natural sonlar, 10/100/1000 hamda o‘nlik-yuzlik-mingliklarga ko‘paytirish va bo‘lish, amallar tartibi.",
                "page_range": "1–44-betlar",
                "lessons": [
                    {
                        "title": "1 million va 10 milliongacha bo‘lgan natural sonlar",
                        "summary": "Yetti va sakkiz xonali sonlarni o‘qish, yozish, xona qiymatlarini aniqlash va taqqoslash.",
                        "book_page": "2–12-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Sanashda ishlatiladigan 1, 2, 3, ... sonlari natural sonlar deyiladi. 10 ta yuz minglik bitta millionni (1 000 000 — olti noldan iborat 7 xonali son), 10 ta million esa o‘n millionni (10 000 000 — 8 xonali son) tashkil qiladi (4–8-betlar).",
                            "Ko‘p xonali sonda har bir raqamning xona o‘rni va xona qiymati farqlanadi: masalan, 6 482 519 sonida «4» raqami yuz minglar xonasida turibdi va uning xona qiymati 400 000 ga teng; «6» raqami esa millionlar xonasida turibdi va qiymati 6 000 000 ga teng.",
                            "Katta sonlarni xona qo‘shiluvchilari yig‘indisi shaklida yozish va chapdagi eng yuqori xonadan boshlab taqqoslash hisob-kitoblarda aniqlik beradi.",
                        ],
                        "key_rules": [
                            "1 million = 1 000 ming = 1 000 000; 10 million = 10 000 000.",
                            "Raqamning xona qiymati = (shu raqam) × (u turgan xona birligi).",
                            "Yaxlitlashda keyingi xonadagi raqam 5 yoki undan katta bo‘lsa, yaxlitlanayotgan xona 1 taga orttiriladi.",
                        ],
                        "examples": [
                            {"title": "O‘qish va yozish (8-bet)", "text": "8 305 070 — sakkiz million uch yuz besh ming yetmish (8 000 000 + 300 000 + 5 000 + 70)."},
                            {"title": "Minglikka yaxlitlash", "text": "456 720 ≈ 457 000 (chunki yuzlar xonasida 7 ≥ 5)."},
                        ],
                        "quiz": [
                            q(
                                "«To‘qqiz million qirq besh ming olti yuz uch» soni raqamlar bilan qanday yoziladi?",
                                "9 045 603",
                                ["9 450 603", "9 045 630", "945 603"],
                                "Millionlar sinfida 9, minglar sinfida 045 (yuz minglik yo‘q), birlar sinfida 603: 9 045 603.",
                            ),
                            q(
                                "7 538 210 sonidagi «5» raqamining xona qiymati nechaga teng?",
                                "500 000",
                                ["50 000", "5 000 000", "5 000"],
                                "«5» raqami yuz minglar xonasida turibdi, demak uning xona qiymati 500 000.",
                            ),
                            q(
                                "10 million (10 000 000) soni nechta yuz minglikdan tashkil topgan?",
                                "100 ta yuz minglikdan",
                                ["10 ta yuz minglikdan", "1 000 ta yuz minglikdan", "50 ta yuz minglikdan"],
                                "10 000 000 : 100 000 = 100 ta yuz minglik.",
                            ),
                        ],
                    },
                    {
                        "title": "Sonlarni 10, 100, 1000 ga hamda o‘nlik, yuzlik va mingliklarga ko‘paytirish va bo‘lish",
                        "summary": "Nollar bilan tugaydigan sonlarga tezkor ko‘paytirish va bo‘lish usullari.",
                        "book_page": "13–28-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Natural sonni 10, 100 yoki 1000 ga ko‘paytirish uchun shu sonning o‘ng tomoniga mos ravishda bitta, ikkita yoki uchta nol yozib qo‘yiladi (14-bet): 345 × 1000 = 345 000.",
                            "Sonni yaxlit o‘nlik, yuzlik yoki minglikka (masalan, 40, 300, 6000 ga) ko‘paytirishda son avval bir xonali songa ko‘paytiriladi va keyin 10, 100 yoki 1000 ga ko‘paytiriladi (19-bet): 25 × 400 = 25 × 4 × 100 = 100 × 100 = 10 000.",
                            "Oxiri nollar bilan tugagan sonni yaxlit o‘nlik, yuzlik yoki minglikka bo‘lishda avval ikkala sondan teng miqdordagi nollar qisqartiriladi (10, 100, 1000 ga bo‘linadi), so‘ng bir xonali songa bo‘linadi (21–26-betlar): 56 000 : 800 = 560 : 8 = 70.",
                        ],
                        "key_rules": [
                            "a × 10 -> o‘ngga 1 ta nol; a × 100 -> 2 ta nol; a × 1000 -> 3 ta nol yoziladi.",
                            "a × (k · 100) = (a × k) × 100.",
                            "Bo‘lishda bo‘linuvchi va bo‘luvchining oxiridan bir xil sondagi nollar olib tashlanishi mumkin: 72 000 : 9 000 = 72 : 9 = 8.",
                        ],
                        "examples": [
                            {"title": "Ko‘paytirish (19-bet)", "text": "125 × 8 000 = (125 × 8) × 1 000 = 1 000 × 1 000 = 1 000 000."},
                            {"title": "Bo‘lish (26-bet)", "text": "420 000 : 600 = 4 200 : 6 = 700."},
                        ],
                        "quiz": [
                            q(
                                "450 × 600 ko‘paytmaning qiymatini toping.",
                                "270 000",
                                ["27 000", "2 700 000", "240 000"],
                                "45 × 6 = 270; ikkala ko‘paytuvchidagi jami 3 ta nolni qo‘shsak: 270 000.",
                            ),
                            q(
                                "540 000 : 900 bo‘linmaning qiymati nechaga teng?",
                                "600",
                                ["60", "6 000", "6"],
                                "Har ikkala sondan 2 tadan nolni qisqartirsak: 5 400 : 9 = 600.",
                            ),
                            q(
                                "250 × 4 000 ko‘paytma nechaga teng?",
                                "1 000 000",
                                ["100 000", "10 000 000", "800 000"],
                                "25 × 4 = 100; jami 4 ta nol bilan: 1 000 000 (1 million).",
                            ),
                        ],
                    },
                    {
                        "title": "Qavssiz va qavsli ifodalarda amallar tartibi hamda matnli masalalar",
                        "summary": "Ko‘p bosqichli arifmetik ifodalarni hisoblash va ko‘p amalli turmush masalalari.",
                        "book_page": "29–44-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Qavssiz ifodada faqat qo‘shish va ayirish yoki faqat ko‘paytirish va bo‘lish qatnashsa, amallar chapdan o‘ngga ketma-ket bajariladi (29-bet). Agar to‘rtala amal aralash kelsa, avval ko‘paytirish va bo‘lish, keyin qo‘shish va ayirish bajariladi.",
                            "Qavsli ifodalarda har doim birinchi navbatda qavs ichidagi amallar (qavs ichida ham ko‘paytirish/bo‘lish ustunligi saqlangan holda) hisoblanadi, so‘ng qavsdan tashqaridagi amallarga o‘tiladi (37-bet).",
                            "«AHA! Matematika» darsligidagi matnli masalalarni yechishda kesmali (ustunli) model chizish noma’lum miqdorlar orasidagi bog‘lanishni ko‘z bilan ko‘rib oson yechishga yordam beradi (39-bet).",
                        ],
                        "key_rules": [
                            "1-bosqich: Qavslar ichi; 2-bosqich: Ko‘paytirish va bo‘lish (chapdan o‘ngga); 3-bosqich: Qo‘shish va ayirish (chapdan o‘ngga).",
                            "Faqat ko‘paytirish va bo‘lishdan iborat ifodada amallar qat’iy chapdan o‘ngga bajariladi: 48 : 6 × 2 = 8 × 2 = 16 (4 emas!).",
                            "Matnli masalada kesmali model tuzish berilgan va izlanayotgan qismlarni aniq ko‘rsatadi.",
                        ],
                        "examples": [
                            {"title": "Qavsli ifoda (37-bet)", "text": "200 − (45 + 15 × 3) : 9 = 200 − (45 + 45) : 9 = 200 − 90 : 9 = 200 − 10 = 190."},
                            {"title": "Model masalasi (40-bet)", "text": "Akmal va Sardorda jami 180 000 so‘m bor. Akmalning puli Sardornikidan 3 marta ko‘p -> 4 teng bo‘lak = 180 000, 1 bo‘lak = 45 000, Akmalda 135 000 so‘m."},
                        ],
                        "quiz": [
                            q(
                                "72 : 8 × 3 + 15 ifodaning qiymatini toping.",
                                "42",
                                ["18", "39", "24"],
                                "Chapdan o‘ngga: 72 : 8 = 9; 9 × 3 = 27; 27 + 15 = 42.",
                            ),
                            q(
                                "150 − (24 + 36 : 3) × 2 ifodaning qiymatini hisoblang.",
                                "78",
                                ["110", "40", "82"],
                                "Qavs ichida avval bo‘lish: 36 : 3 = 12; 24 + 12 = 36. So‘ng ko‘paytirish: 36 × 2 = 72. Oxirida: 150 − 72 = 78.",
                            ),
                            q(
                                "Madina va Azizada jami 120 ta stiker bor. Madinadagi stikerlar Azizadagidan 3 marta ko‘p bo‘lsa, Madinada nechta stiker bor?",
                                "90 ta",
                                ["30 ta", "80 ta", "60 ta"],
                                "Aziza — 1 qism, Madina — 3 qism, jami 4 qism = 120. 1 qism = 30 ta, Madinada 3 × 30 = 90 ta.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bob bo‘yicha Oraliq nazorat testi: Natural sonlar va to‘rt amal",
                "midterm_description": "10 milliongacha sonlar, yaxlit ko‘paytirish-bo‘lish va amallar tartibi yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "6 080 500 sonini yuz mingliklar xonasigacha yaxlitlang.",
                        "6 100 000",
                        ["6 000 000", "6 080 000", "6 200 000"],
                        "Yuz minglar xonasida 0, undan keyin o‘n minglarda 8 (8 ≥ 5) turgani uchun 1 taga ortib 6 100 000 bo‘ladi.",
                    ),
                    q(
                        "3 600 000 : 4 000 bo‘linmani toping.",
                        "900",
                        ["90", "9 000", "800"],
                        "Har ikkala sondan 3 tadan nolni qisqartiramiz: 3 600 : 4 = 900.",
                    ),
                    q(
                        "(480 − 180 : 6) : 15 ifodaning qiymati nechaga teng?",
                        "30",
                        ["3", "20", "32"],
                        "Qavs ichida: 180 : 6 = 30; 480 − 30 = 450. Tashqarida: 450 : 15 = 30.",
                    ),
                    q(
                        "Fermer 125 quti olma yig‘di, har qutida 20 kg dan olma bor. Agar 1 kg olma 8 000 so‘mdan sotilsa, jami tushum necha so‘m bo‘ladi?",
                        "20 000 000 so‘m",
                        ["2 000 000 so‘m", "16 000 000 so‘m", "25 000 000 so‘m"],
                        "Jami massa: 125 × 20 = 2 500 kg. Tushum: 2 500 × 8 000 = 20 000 000 (20 million) so‘m.",
                    ),
                ],
            },
            {
                "title": "2-bob. Oddiy kasrlar va aralash sonlar",
                "description": "Bo‘lishni kasr bilan ifodalash, o‘nli kasrga o‘tish, aralash sonlarni qo‘shish-ayirish va kasrlarni ko‘paytirish.",
                "page_range": "45–88-betlar",
                "lessons": [
                    {
                        "title": "Bo‘lishni kasr ko‘rinishida ifodalash va o‘nli kasrga aylantirish",
                        "summary": "a : b = a/b munosabati, kasrlarni qisqartirish hamda oddiy kasrni o‘nli kasr shaklida yozish.",
                        "book_page": "46–55-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Ikki natural sonning bo‘linmasini kasr ko‘rinishida ifodalash mumkin: bo‘linuvchi kasrning suratiga, bo‘luvchi esa maxrajiga yoziladi (46-bet): a : b = a/b. Masalan, 3 ta bir xil kulchani 4 bolaga teng bo‘lsak, har biriga 3 : 4 = 3/4 kulcha tegadi; 7 : 4 = 7/4 = 1 3/4.",
                            "Kasrning surati va maxrajini bir xil nolmas songa bo‘lish kasrni qisqartirish, ko‘paytirish esa kengaytirish deyiladi (masalan, 6/8 = 3/4).",
                            "Maxraji 10, 100, 1000 ga keltiriladigan oddiy kasrlarni o‘nli kasrga aylantirish juda oson (52-bet): masalan, 3/5 = (3×2)/(5×2) = 6/10 = 0,6; 7/20 = 35/100 = 0,35; 3/4 = 75/100 = 0,75.",
                        ],
                        "key_rules": [
                            "Bo‘lish va kasr bog‘lanishi: a : b = a/b (b ≠ 0).",
                            "Noto‘g‘ri kasrni aralash songa aylantirish uchun surat maxrajga qoldiqli bo‘linadi: 11/4 = 2 3/4.",
                            "O‘nli kasrga o‘tish: 1/2 = 0,5; 1/4 = 0,25; 3/4 = 0,75; 1/5 = 0,2; 1/8 = 0,125.",
                        ],
                        "examples": [
                            {"title": "Bo‘lishdan kasrga (47-bet)", "text": "9 : 4 = 9/4 = 2 1/4 = 2,25."},
                            {"title": "O‘nli kasrga aylantirish (52-bet)", "text": "9/25 = (9 × 4)/(25 × 4) = 36/100 = 0,36."},
                        ],
                        "quiz": [
                            q(
                                "«3/4» oddiy kasrni o‘nli kasr ko‘rinishida ifodalang (52-bet).",
                                "0,75",
                                ["0,34", "0,43", "0,25"],
                                "3/4 = (3 × 25)/(4 × 25) = 75/100 = 0,75.",
                            ),
                            q(
                                "17 : 5 bo‘linmani aralash son ko‘rinishida yozing (46-bet).",
                                "3 2/5",
                                ["2 3/5", "3 4/5", "5 2/17"],
                                "17 ni 5 ga bo‘lsak: 3 butun va 2 qoldiq, demak 17/5 = 3 2/5.",
                            ),
                            q(
                                "«7/20» kasri qaysi o‘nli kasrga teng?",
                                "0,35",
                                ["0,7", "0,14", "0,72"],
                                "Maxrajni 100 ga keltiramiz: (7 × 5)/(20 × 5) = 35/100 = 0,35.",
                            ),
                        ],
                    },
                    {
                        "title": "Har xil maxrajli kasrlar va aralash sonlarni qo‘shish hamda ayirish",
                        "summary": "Umumiy maxrajga keltirib aralash sonlar ustida qo‘shish va ayirish amallari.",
                        "book_page": "56–64-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Butun va kasr qismdan iborat son aralash son deyiladi (masalan, 3 2/5). Maxrajlari har xil bo‘lgan kasr va aralash sonlarni qo‘shish yoki ayirish uchun avval ularning kasr qismlari eng kichik umumiy maxrajga keltiriladi (58-bet).",
                            "Qo‘shishda butun qismlar alohida, umumiy maxrajga keltirilgan kasr qismlar alohida qo‘shiladi: 2 1/3 + 1 1/2 = 2 2/6 + 1 3/6 = 3 5/6. Agar kasr qism noto‘g‘ri kasr bo‘lib qolsa, undan butun qism ajratilib butun qismga qo‘shiladi!",
                            "Ayirishda kasr qism ayriluvchi kasrdan kichik bo‘lsa, butun qismdan 1 butun qarz olinib kasrga qo‘shiladi: masalan, 4 1/4 − 1 3/4 = 3 5/4 − 1 3/4 = 2 2/4 = 2 1/2.",
                        ],
                        "key_rules": [
                            "Har xil maxrajli kasrlarni qo‘shish-ayirishda avval kasrlar umumiy maxrajga keltiriladi.",
                            "Natijadagi kasr qism doimo to‘g‘ri va qisqarmas kasr ko‘rinishiga keltiriladi.",
                            "Butundan qarz olish: 5 1/6 = 4 + 6/6 + 1/6 = 4 7/6.",
                        ],
                        "examples": [
                            {"title": "Qo‘shish (59-bet)", "text": "1 3/4 + 2 2/3 = 1 9/12 + 2 8/12 = 3 17/12 = 4 5/12."},
                            {"title": "Ayirish (61-bet)", "text": "5 1/3 − 2 5/6 = 5 2/6 − 2 5/6 = 4 8/6 − 2 5/6 = 2 3/6 = 2 1/2."},
                        ],
                        "quiz": [
                            q(
                                "2 1/4 + 3 1/2 yig‘indining qiymatini toping.",
                                "5 3/4",
                                ["5 2/6", "5 1/4", "6 1/4"],
                                "1/2 = 2/4; demak 2 1/4 + 3 2/4 = 5 3/4.",
                            ),
                            q(
                                "4 1/5 − 1 3/5 ayirmaning qiymatini hisoblang.",
                                "2 3/5",
                                ["3 2/5", "2 2/5", "3 3/5"],
                                "4 1/5 = 3 6/5. Ayiramiz: 3 6/5 − 1 3/5 = 2 3/5.",
                            ),
                            q(
                                "1 2/3 + 2 3/4 yig‘indini qisqarmas aralash son ko‘rinishida toping.",
                                "4 5/12",
                                ["3 5/7", "3 17/12", "4 7/12"],
                                "Umumiy maxraj 12: 1 8/12 + 2 9/12 = 3 17/12 = 4 5/12.",
                            ),
                        ],
                    },
                    {
                        "title": "Oddiy kasrlar va aralash sonlarni ko‘paytirish. Qolgan qismning qismi",
                        "summary": "To‘g‘ri, noto‘g‘ri kasrlar va aralash sonlarni ko‘paytirish hamda «qolgan qismning qismi» masalalari.",
                        "book_page": "65–88-betlar",
                        "estimated_minutes": 19,
                        "paragraphs": [
                            "Kasrni natural songa ko‘paytirish uchun uning surati natural songa ko‘paytirilib, maxraji o‘zi yoziladi (65-bet): (3/8) × 4 = 12/8 = 3/2 = 1 1/2. Ikkita kasrni ko‘paytirishda esa surat suratga, maxraj maxrajga ko‘paytiriladi (ko‘paytirishdan oldin qisqartirish hisoblashni osonlashtiradi — 70-bet): (3/5) × (10/9) = (1 × 2)/(1 × 3) = 2/3.",
                            "Aralash sonni natural songa yoki kasrga ko‘paytirishda avval aralash son noto‘g‘ri kasrga aylantiriladi (79-bet): 2 1/3 × 6 = (7/3) × 6 = 14.",
                            "«Qolgan qismning qismi» masalalarida (82–83-betlar) ketma-ket kasr ko‘paytmasi qo‘llanadi: masalan, pulning 1/3 qismi sarflangach 2/3 qismi qoladi; qolgan pulning 1/4 qismi butun pulning (2/3) × (1/4) = 1/6 qismiga teng!",
                        ],
                        "key_rules": [
                            "Kasrlarni ko‘paytirish: (a/b) × (c/d) = (a · c) / (b · d).",
                            "Aralash sonni ko‘paytirishdan oldin uni noto‘g‘ri kasrga aylantiramiz: 2 3/4 = (2×4 + 3)/4 = 11/4.",
                            "Sonning kasr qismini (yoki kasrning kasr qismini) topish uchun ular o‘zaro ko‘paytiriladi.",
                        ],
                        "examples": [
                            {"title": "Kasrlarni ko‘paytirish (70–79-betlar)", "text": "(4/9) × (3/8) = 1/6; 1 1/2 × 12 = (3/2) × 12 = 18."},
                            {"title": "Qolgan qismning qismi (82-bet)", "text": "60 ta olmaning 1/3 qismi tarqatildi (qoldi 40 ta), qolganining 3/5 qismidan sharbat tayyorlandi: 40 × (3/5) = 24 ta."},
                        ],
                        "quiz": [
                            q(
                                "(5/6) × (9/10) ko‘paytmaning qisqartirilgan qiymatini toping.",
                                "3/4",
                                ["45/60", "14/16", "2/3"],
                                "5 bilan 10 ni 5 ga (1 va 2), 9 bilan 6 ni 3 ga (3 va 2) qisqartiramiz: (1×3)/(2×2) = 3/4.",
                            ),
                            q(
                                "2 2/5 × 15 ifodaning qiymatini hisoblang (79-bet).",
                                "36",
                                ["30", "32", "24"],
                                "2 2/5 = 12/5. Ko‘paytiramiz: (12/5) × 15 = 12 × 3 = 36.",
                            ),
                            q(
                                "Sardor o‘zidagi 80 000 so‘m pulning 1/4 qismiga daftar oldi, QOLGAN pulning 1/3 qismiga kitob oldi. Kitob necha so‘m turadi (82–83-betlar)?",
                                "20 000 so‘m",
                                ["30 000 so‘m", "40 000 so‘m", "15 000 so‘m"],
                                "Daftardan keyin qolgan pul: 80 000 − 20 000 = 60 000 so‘m. Qolganining 1/3 qismi: 60 000 × (1/3) = 20 000 so‘m.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bob bo‘yicha Oraliq nazorat testi: Oddiy kasrlar va aralash sonlar",
                "midterm_description": "O‘nli kasrga o‘tish, aralash sonlarni qo‘shish-ayirish va kasrlarni ko‘paytirish bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "«5/8» kasrini o‘nli kasr ko‘rinishida yozing.",
                        "0,625",
                        ["0,58", "0,65", "0,375"],
                        "1/8 = 0,125 bo‘lgani uchun 5/8 = 5 × 0,125 = 0,625 (yoki 625/1000).",
                    ),
                    q(
                        "(7/9) × 27 ifodaning qiymatini toping.",
                        "21",
                        ["18", "24", "63"],
                        "(7 × 27) / 9 = 7 × 3 = 21.",
                    ),
                    q(
                        "6 − 2 3/7 ayirmaning qiymati nechaga teng?",
                        "3 4/7",
                        ["4 4/7", "4 3/7", "3 3/7"],
                        "6 = 5 7/7; 5 7/7 − 2 3/7 = 3 4/7.",
                    ),
                    q(
                        "Piishiriq uchun olingan unning 2/5 qismi ertalab ishlatildi. Tushlikda QOLGAN unning 1/2 qismi ishlatildi. Dastlabki unning qancha qismi qoldi (82-bet)?",
                        "3/10 qismi",
                        ["1/10 qismi", "1/2 qismi", "2/5 qismi"],
                        "Ertalabdan keyin 1 − 2/5 = 3/5 qismi qoldi. Uning yarmi ishlatilgach, qolgan yarmi: (3/5) × (1/2) = 3/10.",
                    ),
                ],
            },
            {
                "title": "3-bob. Uchburchakning yuzi va fazoviy jismlar hajmi",
                "description": "Uchburchakning asosi, balandligi va yuzi formulasi, murakkab shakllar yuzi hamda kub va kuboid hajmi.",
                "page_range": "89–138-betlar",
                "lessons": [
                    {
                        "title": "Uchburchakning asosi, balandligi va yuzini topish",
                        "summary": "Asosga tushirilgan perpendikulyar balandlik hamda S = (a · h) : 2 formulasi.",
                        "book_page": "90–102-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Uchburchakning ixtiyoriy tomonini uning asosi (a) deb tanlash mumkin. Uchburchakning tanlangan asosiga qarama-qarshi uchidan shu asos yotgan to‘g‘ri chiziqqacha tushirilgan perpendikulyar kesma uchburchakning balandligi (h) deyiladi (91-bet). Asos va balandlik doimo o‘zaro to‘g‘ri burchak (90°) tashkil etadi!",
                            "Har qanday uchburchakning yuzi xuddi shunday asos va balandlikka ega bo‘lgan mos to‘g‘ri to‘rtburchak yuzining yarmiga teng (96-bet): S = (a · h) : 2 (yoki 1/2 · a · h).",
                            "O‘tmas burchakli uchburchakda o‘tkir burchak uchidan tushirilgan balandlik asosning davomiga (uchburchakdan tashqariga) tushishi mumkin — bunda ham formula o‘zgarmaydi: faqat uchburchak asosining o‘zi balandlikka ko‘paytirilib 2 ga bo‘linadi.",
                        ],
                        "key_rules": [
                            "Uchburchakning asosi (a) va unga tushirilgan balandligi (h) har doim o‘zaro perpendikulyar (a ⊥ h) bo‘ladi!",
                            "Uchburchak yuzi formulasi: S = (a · h) : 2.",
                            "To‘g‘ri burchakli uchburchakda to‘g‘ri burchak hosil qiluvchi ikki tomon (katetlar) biri asos, ikkinchisi balandlik bo‘ladi.",
                        ],
                        "examples": [
                            {"title": "Yuzani hisoblash (97-bet)", "text": "Asosi a = 14 cm, unga tushirilgan balandligi h = 9 cm bo‘lsa: S = (14 × 9) : 2 = 63 cm²."},
                            {"title": "Teskari masala", "text": "Uchburchak yuzi 40 cm², asosi 10 cm bo‘lsa, balandligi h = (2 × 40) : 10 = 8 cm."},
                        ],
                        "quiz": [
                            q(
                                "Asosi 16 cm va shu asosga tushirilgan balandligi 11 cm bo‘lgan uchburchakning yuzini toping (96-bet).",
                                "88 cm²",
                                ["176 cm²", "27 cm²", "44 cm²"],
                                "S = (a × h) : 2 = (16 × 11) : 2 = 8 × 11 = 88 cm².",
                            ),
                            q(
                                "Uchburchakning asosi va shu asosga tushirilgan balandligi orasidagi burchak doimo necha gradus bo‘ladi (91-bet)?",
                                "90° (to‘g‘ri burchak)",
                                ["45°", "60°", "180°"],
                                "91-betga ko‘ra, balandlik qarama-qarshi uchdan asosga tushirilgan perpendikulyar bo‘lgani uchun 90° burchak hosil qiladi.",
                            ),
                            q(
                                "Yuzi 54 m² va balandligi 9 m bo‘lgan uchburchakning asosini toping.",
                                "12 m",
                                ["6 m", "18 m", "9 m"],
                                "(a × 9) : 2 = 54  =>  a × 9 = 108  =>  a = 108 : 9 = 12 m.",
                            ),
                        ],
                    },
                    {
                        "title": "Murakkab shakllar yuzi hamda fazoviy jismlar va birlik kublar",
                        "summary": "To‘g‘ri to‘rtburchak va uchburchaklardan tuzilgan murakkab shakllar yuzi hamda cm³ va m³ birliklari.",
                        "book_page": "103–122-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "To‘g‘ri to‘rtburchak va uchburchaklardan tashkil topgan murakkab shakl yuzini topishning ikki qulay usuli bor (103-bet): 1) shaklni oddiy to‘rtburchak va uchburchaklarga ajratib, ularning yuzalarini qo‘shish; 2) shaklni katta to‘g‘ri to‘rtburchakka to‘ldirib, bo‘yalmagan uchburchaklar yuzini ayirib tashlash.",
                            "Fazoviy jismning fazoda egallagan joyi miqdori uning hajmi (V) deyiladi (111-bet). Qirrasi 1 cm bo‘lgan kubning hajmi 1 kub santimetr (1 cm³), qirrasi 1 m bo‘lgan kubning hajmi esa 1 kub metr (1 m³) ga teng (120-bet).",
                            "Birlik kublardan terilgan fazoviy shakl hajmini topish uchun undagi barcha (ko‘rinib turgan va pastki qavatda tayanch bo‘lib turgan) birlik kublar soni qavatma-qavat sanab qo‘shiladi (112–119-betlar).",
                        ],
                        "key_rules": [
                            "Murakkab shakl yuzi = qism shakllar yuzalari yig‘indisi (yoki butun to‘rtburchak yuzi minus kesib olingan qism yuzi).",
                            "Hajm birliklari: 1 cm³ (qirrasi 1 cm kub hajmi), 1 m³ (qirrasi 1 m kub hajmi).",
                            "1 m³ = 100 cm × 100 cm × 100 cm = 1 000 000 cm³.",
                        ],
                        "examples": [
                            {"title": "Murakkab yuza (104-bet)", "text": "12×8 cm to‘g‘ri to‘rtburchakdan asosi 6 cm, balandligi 4 cm uchburchak qirqib olinsa: S = 96 − (6×4):2 = 96 − 12 = 84 cm²."},
                            {"title": "Kublar sanog‘i (113-bet)", "text": "1-qavatda 9 ta va 2-qavatda 4 ta 1 cm³ li kub bo‘lsa, jami hajm 13 cm³."},
                        ],
                        "quiz": [
                            q(
                                "Bo‘yi 10 cm va eni 8 cm bo‘lgan to‘g‘ri to‘rtburchak ustiga asosi 8 cm va balandligi 5 cm bo‘lgan uchburchak (uycha tomi kabi) qo‘yilgan. Hosil bo‘lgan shaklning umumiy yuzini toping.",
                                "100 cm²",
                                ["120 cm²", "80 cm²", "90 cm²"],
                                "To‘rtburchak yuzi: 10×8 = 80 cm². Uchburchak yuzi: (8×5):2 = 20 cm². Jami yuza: 80 + 20 = 100 cm².",
                            ),
                            q(
                                "Har birining hajmi 1 cm³ bo‘lgan 18 ta kubchadan yasalgan fazoviy jismning hajmi qancha (120-bet)?",
                                "18 cm³",
                                ["18 cm²", "54 cm³", "6 cm³"],
                                "Jism 18 ta 1 cm³ li birlik kubdan tuzilgani uchun uning hajmi 18 cm³ ga teng.",
                            ),
                            q(
                                "Tomoni 12 cm bo‘lgan kvadratning ichidan asosi 12 cm va balandligi 12 cm bo‘lgan bo‘yalgan uchburchak ajratildi. Bo‘yalmagan qismning yuzi necha cm²?",
                                "72 cm²",
                                ["144 cm²", "36 cm²", "96 cm²"],
                                "Kvadrat yuzi: 12×12 = 144 cm². Uchburchak yuzi: (12×12):2 = 72 cm². Bo‘yalmagan qism: 144 − 72 = 72 cm².",
                            ),
                        ],
                    },
                    {
                        "title": "Kuboid va kub hajmi hamda suyuqlik hajmini o‘lchash",
                        "summary": "V = a · b · c va V = a³ formulalari hamda litr, millilitr va kub santimetr orasidagi bog‘lanish.",
                        "book_page": "123–138-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "To‘g‘ri burchakli parallelepiped («AHA! Matematika»da kuboid deb yuritiladi) hajmini topish uchun uning bo‘yi (uzunligi — a), eni (kengligi — b) va balandligi (c) o‘zaro ko‘paytiriladi (123-bet): V = a · b · c.",
                            "Kubning barcha qirralari teng bo‘lgani uchun qirrasi a ga teng kubning hajmi V = a · a · a ga teng (masalan, qirrasi 5 cm kub hajmi 5 × 5 × 5 = 125 cm³).",
                            "Suyuqlik hajmini (akvariumdagi yoki idishdagi suvni) o‘lchashda litr (l) va millilitr (ml) birliklari cm³ bilan uzviy bog‘langan (129-bet): 1 ml = 1 cm³ hamda 1 l = 1 000 ml = 1 000 cm³!",
                        ],
                        "key_rules": [
                            "Kuboid (to‘g‘ri burchakli parallelepiped) hajmi: V = Uzunlik × Kenglik × Balandlik = a · b · c.",
                            "Kub hajmi: V = Qirra × Qirra × Qirra = a · a · a.",
                            "Suyuqlik hajmi munosabati: 1 ml = 1 cm³; 1 litr (l) = 1 000 ml = 1 000 cm³ (129-bet).",
                        ],
                        "examples": [
                            {"title": "Kuboid hajmi (124-bet)", "text": "O‘lchamlari 10 cm, 6 cm va 5 cm bo‘lgan qutining hajmi V = 10 × 6 × 5 = 300 cm³."},
                            {"title": "Akvarium masalasi (131-bet)", "text": "Uzunligi 50 cm, eni 20 cm akvariumga 15 cm balandlikda suv quyilsa: V = 50×20×15 = 15 000 cm³ = 15 litr suv."},
                        ],
                        "quiz": [
                            q(
                                "Uzunligi 12 cm, eni 5 cm va balandligi 8 cm bo‘lgan kuboidning hajmini toping (123-bet).",
                                "480 cm³",
                                ["25 cm³", "240 cm³", "460 cm³"],
                                "V = 12 × 5 × 8 = 60 × 8 = 480 cm³.",
                            ),
                            q(
                                "1 litr suyuqlik necha kub santimetrga (cm³) teng (129-bet)?",
                                "1 000 cm³",
                                ["100 cm³", "10 cm³", "10 000 cm³"],
                                "129-betga ko‘ra, 1 ml = 1 cm³ va 1 l = 1 000 ml = 1 000 cm³.",
                            ),
                            q(
                                "Uzunligi 40 cm va eni 25 cm bo‘lgan to‘g‘ri burchakli akvariumga 12 litr suv quyildi. Akvariumdagi suvning balandligi necha santimetr bo‘ladi (131-bet)?",
                                "12 cm",
                                ["10 cm", "15 cm", "120 cm"],
                                "12 litr = 12 000 cm³. Asos yuzi: 40 × 25 = 1 000 cm². Balandlik: h = 12 000 : 1 000 = 12 cm.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bob bo‘yicha Oraliq nazorat testi: Uchburchak yuzi va Hajm",
                "midterm_description": "Uchburchak va murakkab shakllar yuzi hamda kub-kuboid va suyuqlik hajmi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Qirrasi 6 cm bo‘lgan kubning hajmi necha kub santimetrga teng?",
                        "216 cm³",
                        ["18 cm³", "36 cm³", "126 cm³"],
                        "V = 6 × 6 × 6 = 36 × 6 = 216 cm³.",
                    ),
                    q(
                        "To‘g‘ri burchakli uchburchakning to‘g‘ri burchak hosil qiluvchi tomonlari (katetlari) 15 cm va 8 cm bo‘lsa, uning yuzini toping.",
                        "60 cm²",
                        ["120 cm²", "23 cm²", "46 cm²"],
                        "S = (15 × 8) : 2 = 120 : 2 = 60 cm².",
                    ),
                    q(
                        "3 litr 450 millilitr suv necha kub santimetrga (cm³) teng?",
                        "3 450 cm³",
                        ["345 cm³", "34 500 cm³", "3 045 cm³"],
                        "3 l = 3 000 cm³ va 450 ml = 450 cm³; jami 3 450 cm³.",
                    ),
                    q(
                        "Hajmi 360 cm³, uzunligi 10 cm va eni 4 cm bo‘lgan kuboidning balandligini toping.",
                        "9 cm",
                        ["14 cm", "8 cm", "36 cm"],
                        "h = 360 : (10 × 4) = 360 : 40 = 9 cm.",
                    ),
                ],
            },
            {
                "title": "4-bob. Nisbatlar va matnli masalalar",
                "description": "Nisbat tushunchasi, teng kuchli nisbatlar, eng sodda shakl hamda ikki va uch miqdor nisbatiga doir masalalar.",
                "page_range": "139–177-betlar",
                "lessons": [
                    {
                        "title": "Nisbat tushunchasi va teng kuchli nisbatlar",
                        "summary": "Ikki miqdorni nisbat orqali solishtirish, tartib ahamiyati va nisbatni eng sodda shaklga keltirish.",
                        "book_page": "140–154-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Bir xil birlikda ifodalangan ikki yoki undan ortiq miqdorni bir-biriga nisbatan solishtirish nisbat deb ataladi va ikki nuqta «:» belgisi bilan yoziladi (140-bet). Masalan, savatda 5 ta qizil va 8 ta yashil olma bo‘lsa, qizil olmalarning yashil olmalarga nisbati 5 : 8 («beshning sakkizga nisbati»), yashil olmalarning qizil olmalarga nisbati esa 8 : 5 dir — nisbatda tartib juda muhim!",
                            "Nisbatning har ikkala hadini bir xil nolmas songa ko‘paytirish yoki bo‘lish natijasida teng kuchli (ekvivalent) nisbatlar hosil bo‘ladi (146-bet): 12 : 18 = 6 : 9 = 2 : 3.",
                            "Hadlari 1 dan boshqa umumiy bo‘luvchiga ega bo‘lmagan nisbat eng sodda ko‘rinishdagi nisbat deyiladi (2 : 3). Muhim: nisbatda o‘lchov birligi yozilmaydi va nisbat tuzishdan avval miqdorlar bir xil o‘lchov birligiga keltirilishi shart (masalan, 40 cm va 1 m nisbati 40 : 1 emas, 40 : 100 = 2 : 5 dir!).",
                        ],
                        "key_rules": [
                            "a va b miqdorlar nisbati a : b ko‘rinishida yoziladi; a : b va b : a bir-biridan farq qiladi!",
                            "Nisbat hadlarini bir xil songa ko‘paytirish yoki bo‘lishdan teng kuchli nisbat hosil bo‘ladi.",
                            "Har xil birlikdagi miqdorlar nisbatini tuzishda avval ular bir xil birlikka o‘tkaziladi.",
                        ],
                        "examples": [
                            {"title": "Soddalashtirish (147-bet)", "text": "24 : 36 -> ikkala hadni 12 ga bo‘lamiz -> 2 : 3 (eng sodda shakl)."},
                            {"title": "Turmushda nisbat (5-bet)", "text": "1 ta tort uchun 5 piyola unga 2 bo‘lak sariyog‘ (5 : 2) ketsa, 3 ta tort uchun 15 : 6 kerak."},
                        ],
                        "quiz": [
                            q(
                                "«18 : 24» nisbatni eng sodda ko‘rinishga keltiring (146-bet).",
                                "3 : 4",
                                ["4 : 3", "9 : 12", "2 : 3"],
                                "18 va 24 ning eng katta umumiy bo‘luvchisi 6; har ikki hadni 6 ga bo‘lsak: 3 : 4.",
                            ),
                            q(
                                "60 santimetr uzunlikning 2 metr uzunlikka nisbatini eng sodda shaklda toping.",
                                "3 : 10",
                                ["30 : 1", "60 : 2", "3 : 2"],
                                "2 m = 200 cm. Nisbat: 60 : 200 -> 20 ga qisqartirsak 3 : 10.",
                            ),
                            q(
                                "«4 : 7 = ? : 35» teng kuchli nisbatdagi noma’lum sonni toping.",
                                "20",
                                ["28", "16", "25"],
                                "7 soni 5 ga ko‘paytirilib 35 bo‘lgan; demak birinchi had ham 5 ga ko‘paytiriladi: 4 × 5 = 20.",
                            ),
                        ],
                    },
                    {
                        "title": "Berilgan miqdor va nisbatga ko‘ra noma’lum qismlarni topish",
                        "summary": "Bir qism qiymati yoki jami yig‘indi va nisbat berilganda har bir miqdorni topish.",
                        "book_page": "155–164-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Nisbatga oid masalalarni «birlik qism» (bo‘laklar) usulida yechish juda oson va ravshan (155–157-betlar)! 1-holat: o‘g‘il va qiz bolalar nisbati 3 : 5 va o‘g‘il bolalar (3 qism) 12 nafar bo‘lsa, 1 qism = 12 : 3 = 4 nafar, qizlar (5 qism) esa 5 × 4 = 20 nafar.",
                            "2-holat: jami miqdor va nisbat berilgan bo‘lsa (masalan, 72 litr sharbat apelsin va olma sharbatidan 4 : 5 nisbatda tayyorlangan), jami qismlar soni 4 + 5 = 9 qism; 1 qism = 72 : 9 = 8 litr; apelsin 4×8=32 l, olma 5×8=40 l.",
                            "3-holat (177-betdagi «O‘ylab ko‘ring» masalasi!): Sohibdagi ingliz va o‘zbek tilidagi kitoblar nisbati 2 : 5 va o‘zbekcha kitoblar inglizchasidan 15 ta ko‘p bo‘lsa, qismlar farqi 5 − 2 = 3 qism = 15 ta -> 1 qism = 5 ta -> jami (2+5)×5 = 35 ta kitob!",
                        ],
                        "key_rules": [
                            "Jami miqdor ma’lum bo‘lsa: 1 qism = Jami miqdor : (nisbat hadlari yig‘indisi).",
                            "Farq ma’lum bo‘lsa: 1 qism = Miqdorlar farqi : (nisbat hadlari ayirmasi).",
                            "Topilgan 1 qism qiymati kerakli nisbat hadiga ko‘paytiriladi.",
                        ],
                        "examples": [
                            {"title": "Jami miqdordan topish (157-bet)", "text": "140 000 so‘m 3 : 4 nisbatda bo‘linsa: 3+4=7 qism, 1 qism = 20 000 so‘m -> 60 000 va 80 000 so‘m."},
                            {"title": "177-bet masalasi", "text": "Nisbat 2 : 5, farq 15 ta -> 5−2=3 qism=15 -> 1 qism=5 -> jami 7×5 = 35 ta kitob."},
                        ],
                        "quiz": [
                            q(
                                "Sohibda ingliz va o‘zbek tilidagi kitoblar soni nisbati 2 : 5 ga teng. Agar o‘zbek tilidagi kitoblar ingliz tilidagidan 15 ta ko‘p bo‘lsa, Sohibda jami nechta kitob bor (177-bet)?",
                                "35 ta",
                                ["25 ta", "30 ta", "45 ta"],
                                "Farq: 5 − 2 = 3 qism = 15 ta kitob -> 1 qism = 5 ta. Jami: 2 + 5 = 7 qism -> 7 × 5 = 35 ta kitob.",
                            ),
                            q(
                                "96 sm uzunlikdagi sim 3 : 5 nisbatda ikki bo‘lakka kesildi. Uzunroq bo‘lak necha santimetr?",
                                "60 sm",
                                ["36 sm", "48 sm", "64 sm"],
                                "Jami 3 + 5 = 8 qism = 96 sm -> 1 qism = 12 sm. Uzunroq bo‘lak (5 qism): 5 × 12 = 60 sm.",
                            ),
                            q(
                                "Bog‘dagi olma va nok daraxtlari nisbati 7 : 3 ga teng. Agar nok daraxtlari 21 tup bo‘lsa, olma daraxtlari necha tup?",
                                "49 tup",
                                ["35 tup", "42 tup", "70 tup"],
                                "3 qism = 21 tup -> 1 qism = 7 tup. Olma daraxtlari (7 qism): 7 × 7 = 49 tup.",
                            ),
                        ],
                    },
                    {
                        "title": "Uchta miqdorning nisbati va matnli masalalar",
                        "summary": "a : b : c ko‘rinishidagi uch miqdor nisbatini soddalashtirish va amaliy masalalarni yechish.",
                        "book_page": "165–177-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Nisbat yordamida uchta miqdorni ham bir vaqtda solishtirish mumkin: a : b : c (165-bet). Masalan, sement, qum va shag‘al 1 : 2 : 4 nisbatda aralashtirilsa, 1 qop sementga 2 qop qum va 4 qop shag‘al qo‘shiladi.",
                            "Uchta miqdor nisbatini eng sodda shaklga keltirish uchun uchala hadning ham umumiy bo‘luvchisiga bo‘lamiz: 12 : 18 : 30 = 2 : 3 : 5.",
                            "Uchburchak tomonlari yoki uch do‘st taqsimoti masalalarida uchala nisbat hadi qo‘shilib jami qismlar soni topiladi, so‘ng 1 qism hisoblanib har bir miqdor aniqlanadi.",
                        ],
                        "key_rules": [
                            "a : b : c nisbatini soddalashtirishda UCHALA had ham aynan bir xil songa bo‘linishi shart.",
                            "Jami miqdor M ni a : b : c nisbatda bo‘lishda 1 qism = M : (a + b + c).",
                            "Har bir miqdor topilgach, ularning yig‘indisi jami miqdorga tengligini tekshirib ko‘rish foydali.",
                        ],
                        "examples": [
                            {"title": "Soddalashtirish (166-bet)", "text": "15 : 25 : 40 -> 5 ga qisqartirsak -> 3 : 5 : 8."},
                            {"title": "Uchburchak perimetri (170-bet)", "text": "Perimetri 72 cm uchburchak tomonlari 3 : 4 : 5 nisbatda bo‘lsa: 3+4+5=12 qism, 1 qism=6 cm -> tomonlari 18 cm, 24 cm, 30 cm."},
                        ],
                        "quiz": [
                            q(
                                "«16 : 24 : 40» uch miqdor nisbatini eng sodda shaklga keltiring (165-bet).",
                                "2 : 3 : 5",
                                ["4 : 6 : 10", "2 : 4 : 5", "8 : 12 : 20"],
                                "16, 24 va 40 ning eng katta umumiy bo‘luvchisi 8; uchala hadni 8 ga bo‘lsak: 2 : 3 : 5.",
                            ),
                            q(
                                "Uchburchak tomonlarining uzunliklari 3 : 4 : 5 nisbatda va uning perimetri 60 cm ga teng. Uchburchakning eng uzun tomonini toping.",
                                "25 cm",
                                ["15 cm", "20 cm", "30 cm"],
                                "Jami qismlar: 3 + 4 + 5 = 12 qism = 60 cm -> 1 qism = 5 cm. Eng uzun tomon (5 qism): 5 × 5 = 25 cm.",
                            ),
                            q(
                                "Mevali ichimlik tayyorlash uchun suv, olma sharbati va gilos sharbati 6 : 3 : 1 nisbatda aralashtirildi. 5 litr (5 000 ml) shunday ichimlikda necha millilitr olma sharbati bor?",
                                "1 500 ml",
                                ["3 000 ml", "500 ml", "1 200 ml"],
                                "Jami 6 + 3 + 1 = 10 qism = 5 000 ml -> 1 qism = 500 ml. Olma sharbati (3 qism): 3 × 500 = 1 500 ml.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bob bo‘yicha Oraliq nazorat testi: Nisbatlar",
                "midterm_description": "Nisbat, teng kuchli nisbatlar hamda 2 va 3 miqdor nisbatiga doir masalalar bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "45 daqiqaning 2 soatga nisbatini eng sodda shaklda toping.",
                        "3 : 8",
                        ["45 : 2", "3 : 4", "9 : 20"],
                        "2 soat = 120 daqiqa. 45 : 120 ni 15 ga qisqartirsak: 3 : 8.",
                    ),
                    q(
                        "«6 : 9 : 15 = 10 : ? : 25» teng kuchli nisbatda so‘roq o‘rnidagi sonni toping.",
                        "15",
                        ["12", "18", "20"],
                        "6 : 9 : 15 ni 3 ga bo‘lsak eng sodda shakli 2 : 3 : 5. Uni 5 ga ko‘paytirsak 10 : 15 : 25 bo‘ladi, demak ? = 15.",
                    ),
                    q(
                        "To‘g‘ri to‘rtburchakning bo‘yi va eni 5 : 3 nisbatda, perimetri esa 64 cm. Uning yuzini toping!",
                        "240 cm²",
                        ["60 cm²", "960 cm²", "180 cm²"],
                        "Bo‘yi + eni = 64 : 2 = 32 cm. 5 + 3 = 8 qism = 32 cm -> 1 qism = 4 cm. Bo‘yi 20 cm, eni 12 cm; Yuzi S = 20 × 12 = 240 cm².",
                    ),
                    q(
                        "Akmal, Sardor va Robi 180 ta yong‘oqni 2 : 3 : 4 nisbatda bo‘lib olishdi. Robi Akmaldan nechta ko‘p yong‘oq oldi?",
                        "40 ta",
                        ["20 ta", "80 ta", "60 ta"],
                        "Jami 2+3+4=9 qism = 180 -> 1 qism = 20 ta. Robi bilan Akmal farqi: 4 − 2 = 2 qism -> 2 × 20 = 40 ta.",
                    ),
                ],
            },
        ],
        "final_title": "5-sinf «Matematika» fanidan Yakuniy nazorat testi",
        "final_description": "5-sinf «AHA! Matematika» (I qism) darsligining barcha boblari bo‘yicha 30 daqiqalik yakuniy imtihon.",
        "final_questions": [
            q(
                "8 050 400 soni so‘z bilan qaysi javobda to‘g‘ri ifodalangan?",
                "Sakkiz million ellik ming to‘rt yuz",
                ["Sakkiz million besh yuz ming to‘rt yuz", "Sakson besh million to‘rt yuz", "Sakkiz yuz besh ming to‘rt yuz"],
                "Millionlarda 8, minglarda 050 (ellik ming), birlarda 400 (to‘rt yuz).",
            ),
            q(
                "300 − (120 + 80 : 4) × 2 ifodaning qiymatini toping.",
                "20",
                ["200", "160", "60"],
                "Qavs ichi: 80 : 4 = 20; 120 + 20 = 140. Ko‘paytirish: 140 × 2 = 280. Ayirish: 300 − 280 = 20.",
            ),
            q(
                "3 1/3 × 1 4/5 ko‘paytmaning qiymatini hisoblang.",
                "6",
                ["3 4/15", "5", "4 1/2"],
                "Noto‘g‘ri kasrga o‘tamiz: 3 1/3 = 10/3 va 1 4/5 = 9/5. Ko‘paytma: (10/3) × (9/5) = 90/15 = 6.",
            ),
            q(
                "Asosi 20 cm, balandligi esa asosining 3/5 qismiga teng bo‘lgan uchburchakning yuzini toping.",
                "120 cm²",
                ["240 cm²", "60 cm²", "100 cm²"],
                "Balandlik h = 20 × (3/5) = 12 cm. Uchburchak yuzi S = (20 × 12) : 2 = 120 cm².",
            ),
            q(
                "O‘lchamlari 25 cm, 20 cm va 16 cm bo‘lgan idishning 3/4 qismi suv bilan to‘ldirilgan. Idishda necha LITR suv bor?",
                "6 litr",
                ["8 litr", "4 litr", "60 litr"],
                "Idish hajmi: 25 × 20 × 16 = 8 000 cm³ = 8 litr. Uning 3/4 qismi: 8 × (3/4) = 6 litr.",
            ),
            q(
                "Mis va rux qotishmasida misning ruxga nisbati 7 : 2 ga teng. 450 gramm shunday qotishmada necha gramm mis bor?",
                "350 gramm",
                ["100 gramm", "300 gramm", "250 gramm"],
                "Jami 7 + 2 = 9 qism = 450 g -> 1 qism = 50 g. Mis (7 qism): 7 × 50 = 350 g.",
            ),
            q(
                "Sayohatchi mo‘ljallangan yo‘lning 1/3 qismini poyezdda, qolgan yo‘lning 3/4 qismini avtobusda va oxirgi 15 km ni piyoda bosib o‘tdi. Butun yo‘l necha kilometr?",
                "90 km",
                ["60 km", "75 km", "120 km"],
                "Poyezddan keyin 2/3 qismi qoldi. Avtobusdan keyin qolganning 1/4 qismi, ya’ni butun yo‘lning (2/3)×(1/4) = 1/6 qismi qoldi. 1/6 qism = 15 km => butun yo‘l 15 × 6 = 90 km!",
            ),
        ],
    },
    # =========================================================================
    # 2. ONA TILI (5-sinf)
    # =========================================================================
    {
        "grade_number": 5,
        "name": "Ona tili",
        "slug": "5-sinf-ona-tili",
        "icon": "pen-tool",
        "color": "#4F46E5",
        "description": "5-sinf «Ona tili» (1-qism, K. Mavlonova va b.) darsligi asosida alifbo va fonetika, o‘z va ko‘chma ma’no, sinonim-antonim-omonim-paronimlar, iboralar va lug‘atshunoslik.",
        "pdf_source": "5-sinf/5-sinf 5-Sinf Ona tili (1-qism).pdf",
        "chapters": [
            {
                "title": "1-bo‘lim. O‘zbekiston — Vatanim manim! Alifbo va fonetika",
                "description": "Alifbo va alifbo tartibi, «Alifbo» bilan «Alifbe» farqi, joy nomlari imlosi hamda tasviriy matn yaratish.",
                "page_range": "3–39-betlar",
                "lessons": [
                    {
                        "title": "Alifbo va alifbo tartibi. «Alifbo» va «Alifbe» farqi",
                        "summary": "O‘zbek lotin alifbosi tarixi, harflar tartibi va lug‘atlarda alifbo tartibidan foydalanish.",
                        "book_page": "4–12-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Harflarning muayyan qat’iy tartibda joylashuvi alifbo deyiladi (5-bet). «Alifbo» so‘zi arab yozuvidagi birinchi va ikkinchi harflar — «alif» va «bo (be)» nomlarining qo‘shilishidan hosil bo‘lgan. 5-betdagi muhim eslatma: «alifbo»ni «Alifbe»dan farqlash kerak — «Alifbe» 1-sinfda savod chiqariladigan darslik kitobdir!",
                            "Hozirgi o‘zbek alifbosi lotin yozuviga asoslangan bo‘lib, unda 29 ta harf (oxirida O‘, G‘, Sh, Ch, Ng harflari joylashgan) hamda harf hisoblanmaydigan tutuq belgisi (’) bor.",
                            "Lug‘atlar, kutubxona kataloglari, sinf jurnali va viloyat-shaharlar ro‘yxatini tuzishda alifbo tartibiga tayaniladi. Agar ikki so‘zning birinchi harfi bir xil bo‘lsa, ularning ikkinchi (yoki uchinchi) harfi solishtiriladi (masalan: Andijon -> Buxoro -> Farg‘ona; yoki Samarqand -> Sirdaryo -> Surxondaryo).",
                        ],
                        "key_rules": [
                            "Alifbo — yozuvdagi harflarning belgilangan qat’iy tartibda joylashuvi; «Alifbe» — 1-sinf savod darsligi (5-bet).",
                            "O‘zbek lotin alifbosining oxirgi 5 ta harfi tartibi: ... Z, O‘, G‘, Sh, Ch, Ng.",
                            "Birinchi harflari bir xil so‘zlar ikkinchi va undan keyingi harflari bo‘yicha alifbo tartibiga qo‘yiladi.",
                        ],
                        "examples": [
                            {"title": "Hududlar tartibi (5-bet)", "text": "Andijon, Buxoro, Farg‘ona, Jizzax, Namangan, Navoiy, Qashqadaryo, Qoraqalpog‘iston, Samarqand, Sirdaryo, Surxondaryo, Toshkent, Xorazm."},
                            {"title": "So‘z oxiri tartibi", "text": "O‘rtasaroy -> G‘ijduvon -> Shahrisabz -> Chust (O‘, G‘, Sh, Ch tartibida!)."},
                        ],
                        "quiz": [
                            q(
                                "Darslikning 5-betiga ko‘ra, «alifbo» va «Alifbe» tushunchalari orasida qanday farq bor?",
                                "Alifbo — harflarning ma’lum tartibda joylashuvi; «Alifbe» esa 1-sinfda o‘qiladigan savod kitobi",
                                ["Ikkalasi ham 5-sinf lug‘ati nomi", "Alifbo — kitob nomi, Alifbe — harflar tartibi", "Ularning hech qanday farqi yo‘q"],
                                "5-betda: «Alifboni „Alifbe“dan farqlash kerak. „Alifbe“ — siz birinchi sinfda o‘qigan savod kitobi» deb tushuntirilgan.",
                            ),
                            q(
                                "Quyidagi shaharlarning qaysi qatori o‘zbek lotin ALIFBOSI tartibida to‘g‘ri joylashtirilgan (6-bet)?",
                                "O‘rtasaroy, G‘ijduvon, Shahrisabz, Chust",
                                ["Chust, Shahrisabz, G‘ijduvon, O‘rtasaroy", "Shahrisabz, O‘rtasaroy, Chust, G‘ijduvon", "G‘ijduvon, O‘rtasaroy, Chust, Shahrisabz"],
                                "O‘zbek lotin alifbosi oxirida harflar Z -> O‘ -> G‘ -> Sh -> Ch -> Ng tartibida keladi.",
                            ),
                            q(
                                "«Samarqand, Surxondaryo, Sirdaryo» so‘zlari alifbo tartibida to‘g‘ri terilgan javobni belgilang.",
                                "Samarqand, Sirdaryo, Surxondaryo",
                                ["Sirdaryo, Samarqand, Surxondaryo", "Surxondaryo, Sirdaryo, Samarqand", "Samarqand, Surxondaryo, Sirdaryo"],
                                "Birinchi harfi «S» teng bo‘lgani uchun ikkinchi harflarga qaraymiz: a -> i -> u (Samarqand, Sirdaryo, Surxondaryo).",
                            ),
                        ],
                    },
                    {
                        "title": "Unli va undosh tovushlar talaffuzi hamda joy nomlari imlosi",
                        "summary": "Fonetika asoslari, tovush va harf munosabati hamda qo‘shma geografik nomlarning yozilishi.",
                        "book_page": "13–29-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Nutq tovushlarining hosil bo‘lishi, o‘zgarishi va ohangini o‘rganadigan tilshunoslik bo‘limi fonetika deyiladi. Unli tovushlar sof ovozdan, jarangli undoshlar (b, v, g, d, z, j, y, l, m, n, ng, r, g‘) ovoz va shovqindan, jarangsiz undoshlar (p, f, k, t, s, ch, sh, q, x, h) esa faqat shovqindan hosil bo‘ladi.",
                            "Yurtimizdagi ko‘plab tarixiy shahar, tuman va qishloq nomlari ikki so‘z qo‘shilishidan yasalgan qo‘shma joy nomlaridir (6-bet): Yangiyo‘l, Do‘ngqishloq, Egizqum, Langartepa, O‘rtasaroy, Mingbuloq, Ellikqal’a, Shahrisabz, Qoraqalpog‘iston.",
                            "Bunday qo‘shma geografik nomlar qo‘shib va bosh harf bilan yoziladi; tarkibida tutuq belgisi bo‘lgan joy nomlarida (Ellikqal’a, Farg‘ona, Marg‘ilon, G‘ijduvon) harf va belgilar adabiy me’yorga qat’iy mos yozilishi shart.",
                        ],
                        "key_rules": [
                            "Fonetika — tilning tovush tizimini o‘rganuvchi bo‘lim.",
                            "Qo‘shma joy nomlari qo‘shib va bosh harf bilan yoziladi: Mingbuloq, Yangiyo‘l, Ellikqal’a, O‘rtasaroy.",
                            "Jarangli va jarangsiz juft undoshlar: b-p, v-f, g-k, d-t, z-s, j-ch (j-sh), g‘-q (g‘-x).",
                        ],
                        "examples": [
                            {"title": "Joy nomlari imlosi (6-bet)", "text": "Hazorasp, Izboskan, Kosonsoy, Rishton, Vobkent, Zarafshon, Ellikqal’a."},
                            {"title": "Tovush tahlili", "text": "«Mingbuloq» so‘zida «ng» bitta burun undoshi bo‘lgani uchun 9 ta harf, 8 ta tovush bor."},
                        ],
                        "quiz": [
                            q(
                                "Yurtimizdagi joy nomlarining barchasi imlo qoidasiga ko‘ra TO‘G‘RI yozilgan qatorni toping (6-bet).",
                                "Yangiyo‘l, Mingbuloq, Ellikqal’a, G‘ijduvon",
                                ["Yangi yo‘l, Ming buloq, Ellik qala, Gijduvon", "Yangiyol, Mingbuloq, Ellikqala, G‘ijduvon", "yangiYo‘l, mingbuloq, ellikqal’a"],
                                "6-betdagi jadvalga ko‘ra, ushbu qo‘shma joy nomlari qo‘shib, bosh harf va tegishli belgilari bilan yoziladi.",
                            ),
                            q(
                                "Quyidagi undoshlardan qaysi qatordagilari FAQAT JARANGSIZ undoshlardan iborat?",
                                "p, f, k, t, s, sh, ch, q, x, h",
                                ["b, d, g, z, l, m, n, r", "a, o, i, e, u, o‘", "v, y, g‘, ng, b, d"],
                                "Ovoz qatnashmay faqat shovqindan hosil bo‘ladigan undoshlar jarangsiz undoshlardir: p, f, k, t, s, sh, ch, q, x, h.",
                            ),
                            q(
                                "«Shahrisabz» va «Mingbuloq» so‘zlarining qaysi birida harflar soni tovushlar sonidan bittaga ko‘p?",
                                "«Mingbuloq»da (chunki «ng» harf birikmasi bitta tovushni bildiradi; «sh» ham «Shahrisabz»da bitta tovush -> ikkalasida ham!)",
                                ["Hech qaysisida harf birikmasi yo‘q", "Faqat «Rishton»da, «Mingbuloq»da emas", "Tovushlar harflardan ko‘p"],
                                "«Sh» (Shahrisabz: 10 belgi, 9 tovush) va «ng» (Mingbuloq: 9 belgi, 8 tovush) bitta tovushni ifodalovchi harf birikmalaridir.",
                            ),
                        ],
                    },
                    {
                        "title": "Tasviriy matn va milliy qadriyatlar ifodasi",
                        "summary": "Buyum, tabiat manzarasi yoki inson qiyofasini sifatlovchi so‘zlar yordamida tasvirlab matn yozish.",
                        "book_page": "25–39-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Narsa-buyum, tabiat manzarasi, hayvon yoki insonning tashqi ko‘rinishi, rangi, shakli, xususiyatlarini batafsil chizib ko‘rsatadigan matn turi tasviriy matn deyiladi (25, 36–37-betlar).",
                            "Masalan, 36-betda Boysun do‘ppisining ranglar uyg‘unligi, naqshlari va shakli tasvirlangan. Tasviriy matn «U qanday ko‘rinishga ega?» degan asosiy savolga javob beradi va unda belgi bildiruvchi sifatlar mo‘l qo‘llaniladi.",
                            "39-betdagi mashqda insonga xos fazilat va sifatlarni (odobli, bag‘rikeng, vatanparvar, ziyrak, kamtar, mehnatsevar) ham alifbo tartibida, ham nutqda o‘rinli qo‘llash orqali boy va ifodali tasvir yaratish o‘rgatiladi.",
                        ],
                        "key_rules": [
                            "Tasviriy matn — shaxs, buyum, joy yoki tabiat manzarasining belgi-xususiyatlarini tasvirlovchi matn (37-bet).",
                            "Hikoya matni «Nima bo‘ldi?», tasviriy matn «Qanday ko‘rinishda?», muhokama matni «Nima uchun?» so‘rog‘iga javob beradi.",
                            "Tasviriy matn kirish (umumiy tanishtiruv), asosiy qism (belgilar tafsiloti) va xulosadan (muallif taassuroti) tuziladi.",
                        ],
                        "examples": [
                            {"title": "Milliy hunarmandchilik tasviri (36-bet)", "text": "Boysun do‘ppisi — yorqin ranglarning noodatiy uyg‘unligi va qadimiy gulli kashtasi bilan ajralib turuvchi bosh kiyim."},
                            {"title": "Inson sifatlari (39-bet)", "text": "aqlli, bilimli, dono, ezgu, fidoyi, g‘ayratli, halol, intiluvchan."},
                        ],
                        "quiz": [
                            q(
                                "Biror buyum, milliy libos yoki tabiat manzarasining rangi, shakli va belgilarini so‘z bilan «chizib» beradigan matn turi qanday ataladi (37-bet)?",
                                "Tasviriy matn",
                                ["Buyruqnomalar ro‘yxati", "Telefon ma’lumotnomasi", "Jadval sarlavhasi"],
                                "25- va 37-betlarga ko‘ra, bunday matn tasviriy matn deb ataladi.",
                            ),
                            q(
                                "Tasviriy matnda eng ko‘p qaysi so‘roqqa javob bo‘luvchi so‘zlardan foydalaniladi?",
                                "Qanday? qanaqa? (belgi bildiruvchi so‘zlardan)",
                                ["Nechanchi yilda?", "Kim qayerga yugurdi?", "Nechaga ko‘paytirildi?"],
                                "Buyum va manzara belgilarini ko‘rsatish uchun tasviriy matnda sifatlovchi so‘zlar faol ishlatiladi.",
                            ),
                            q(
                                "Insonga xos ijobiy fazilatlar alifbo tartibida joylashtirilgan qatorni toping (39-bet).",
                                "adolatli, bag‘rikeng, dono, halol, kamtar",
                                ["kamtar, halol, dono, bag‘rikeng, adolatli", "bag‘rikeng, adolatli, kamtar, halol, dono", "halol, adolatli, dono, kamtar, bag‘rikeng"],
                                "Bosh harflari a -> b -> d -> h -> k alifbo tartibiga to‘liq mos keladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bo‘lim bo‘yicha Oraliq nazorat testi: Alifbo, fonetika va matn",
                "midterm_description": "Alifbo tartibi, tovushlar, joy nomlari imlosi va tasviriy matn yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "O‘zbekiston Respublikasi Davlat madhiyasi she’ri va musiqasi mualliflari to‘g‘ri ko‘rsatilgan javobni toping (4-bet).",
                        "Abdulla Oripov so‘zi, Mutal Burhonov musiqasi",
                        ["Erkin Vohidov so‘zi, Yunus Rajabiy musiqasi", "Zafar Diyor so‘zi, Muxtor Ashrafiy musiqasi", "Hamid Olimjon so‘zi, Sulaymon Yudakov musiqasi"],
                        "Darslikning 4-betida Davlat madhiyasi Abdulla Oripov so‘zi va Mutal Burhonov musiqasi bilan berilgan.",
                    ),
                    q(
                        "O‘zbek lotin alifbosining eng oxirgi harfi (harf birikmasi) qaysi?",
                        "Ng (ng)",
                        ["Ch (ch)", "Z (z)", "Ya"],
                        "O‘zbek lotin alifbosi ... O‘, G‘, Sh, Ch, Ng tartibida «Ng» harf birikmasi bilan yakunlanadi.",
                    ),
                    q(
                        "«Kitobxonlik, kutubxona, kitob, kalit» so‘zlaridan qaysi biri alifbo tartibida BIRINCHI keladi?",
                        "kalit",
                        ["kitob", "kitobxonlik", "kutubxona"],
                        "Birinchi harf «k» teng; ikkinchi harflarda «a» (kalit) «i» va «u» dan oldin turadi.",
                    ),
                    q(
                        "Qaysi so‘zda tutuq belgisi «s» va «h» harflarini «sh» tovushidan ajratib o‘qish vazifasini bajargan?",
                        "Is’hoq",
                        ["ma’no", "san’at", "ta’lim"],
                        "«Is’hoq» va «as’hob» so‘zlarida tutuq belgisi «s» va «h» alohida tovushlar bo‘lib o‘qilishini ta’minlaydi.",
                    ),
                ],
            },
            {
                "title": "2-bo‘lim. Fan va texnologiyalar: Leksikologiya va sinonimlar",
                "description": "O‘zlashma so‘zlarda unlilar talaffuzi, so‘zning o‘z va ko‘chma ma’nosi hamda sinonimlar qatori va asosiy so‘z.",
                "page_range": "40–79-betlar",
                "lessons": [
                    {
                        "title": "O‘zlashma so‘zlarda unlilar talaffuzi va imlosi",
                        "summary": "Ilm-fan atamalarida «o» unlisining «a» ga moyil eshitilishi, biroq asliga muvofiq «o» yozilishi.",
                        "book_page": "41–50-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Ilm-fan va texnologiya rivoji bilan tilimizga xalqaro so‘zlar kirib kelgan: kompyuter, okean, monitoring, omonim, teleskop, mikroskop, meridian, planeta, kosmonavt (42–50-betlar).",
                            "50-betdagi muhim fonetik-imloviy qoida: Yevropa tillaridan o‘zlashgan bunday so‘zlarning urg‘usiz bo‘g‘inidagi «o» unlisi og‘zaki nutqda «a» tovushiga yaqin («kampyuter, akean, manitoring, amonim») talaffuz qilinsa ham, yozuvda qat’iy ravishda «o» harfi yoziladi!",
                            "Shuningdek, buyuk ajdodimiz Muhammad al-Xorazmiy va Ahmad al-Farg‘oniyning Yer meridiani uzunligini o‘lchash hamda algoritm faniga asos solishdagi xizmatlari matnlarda faxr bilan o‘rganiladi (42-bet).",
                        ],
                        "key_rules": [
                            "O‘zlashma so‘zlarda urg‘usiz «o» unlisi «a» kabi eshitilsa ham, yozuvda «o» yoziladi: kompyuter, okean, monitoring, omonim (50-bet).",
                            "O‘zlashma atamalarda «i» va «u» unlilari tushirilmay yoziladi: direktor, universitet, institut, kalkulyator.",
                            "Atama (termin) — ilm-fan, texnika yoki kasb-hunarga oid aniq bir tushunchani ifodalovchi so‘z.",
                        ],
                        "examples": [
                            {"title": "50-bet qoidasi", "text": "Noto‘g‘ri: kampyuter, akean, manitor, labaratoriya. To‘g‘ri: kompyuter, okean, monitor, laboratoriya."},
                            {"title": "Fan tarixi (42–43-betlar)", "text": "Teleskop va mikroskop bir necha kattalashtiruvchi linzalardan iborat optik asboblardir."},
                        ],
                        "quiz": [
                            q(
                                "O‘zlashma so‘zlarning barchasi adabiy imlo me’yoriga mos TO‘G‘RI yozilgan qatorni toping (50-bet).",
                                "kompyuter, okean, monitoring, omonim",
                                ["kampyuter, akean, manitoring, amonim", "kompyuter, akean, monitoring, amonim", "kampyuter, okean, manitoring, omonim"],
                                "50-betdagi qoidaga ko‘ra, urg‘usiz «o» talaffuzda «a» ga moyil bo‘lsa ham, yozuvda «o» bilan yoziladi.",
                            ),
                            q(
                                "Nima uchun «okean» va «kompyuter» so‘zlarini yozishda o‘quvchilar ba’zan xatoga yo‘l qo‘yadilar?",
                                "Urg‘usiz bo‘g‘indagi «o» tovushi talaffuzda «a» ga yaqin aytilgani sababli eshitilganidek yozib yuboradilar",
                                ["Bu so‘zlarda unli harf yo‘qligi sababli", "Bu so‘zlar har doim bosh harf bilan yozilgani sababli", "Ularda tutuq belgisi borligi sababli"],
                                "50-betda «o» unlisining o‘zlashma so‘zlarda «a» kabi aytilishi, ammo yozuvda «o» saqlanishi tushuntirilgan.",
                            ),
                            q(
                                "Yerning 1 gradusli meridiani uzunligini o‘rta asrlardayoq yuksak aniqlikda hisoblagan buyuk ajdodimiz haqida qaysi bo‘limda so‘z boradi (42-bet)?",
                                "«Fan va texnologiyalar» bo‘limida (Xorazmiy va Farg‘oniy merosi)",
                                ["Faqat 1-sinf Alifbe ertagida", "Sport o‘yinlari qoidasida", "Oshxona jihozlari ro‘yxatida"],
                                "42-betdagi matnda alloma ajdodlarimizning meridian uzunligini o‘lchashdagi ilmiy yutuqlari yoritilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "So‘zning lug‘aviy ma’nosi: bosh (o‘z) va ko‘chma ma’no",
                        "summary": "Bir ma’noli va ko‘p ma’noli so‘zlar hamda o‘z ma’nodan ko‘chma ma’no hosil bo‘lishi.",
                        "book_page": "54–65-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "So‘zning borliqdagi narsa, belgi yoki harakat haqida bildiradigan tushunchasi uning lug‘aviy (leksik) ma’nosi deyiladi. Faqat bitta ma’noni bildiradigan so‘zlar bir ma’noli so‘zlar (kompyuter, chumchuq, traktor, meridiаn), bir necha bog‘liq ma’noni bildiradigan so‘zlar esa ko‘p ma’noli so‘zlar deyiladi.",
                            "Ko‘p ma’noli so‘zning dastlabki to‘g‘ri ma’nosi bosh (o‘z) ma’no, o‘xshashlik yoki aloqadorlik asosida hosil bo‘lgan ikkilamchi ma’nolari esa ko‘chma ma’no deyiladi (55, 127-betlar).",
                            "Masalan: «oltin uzuk» — oltin metallidan yasalgan (o‘z ma’no), «oltin kuz» yoki «oltin qo‘llar» — sarg‘aygan go‘zal kuz va mohir qo‘llar (ko‘chma ma’no); «odamning ko‘zi» (o‘z ma’no) — «uzukning ko‘zi», «bulog‘ning ko‘zi», «derazaning ko‘zi» (ko‘chma ma’no).",
                        ],
                        "key_rules": [
                            "So‘zning lug‘at boyligini o‘rganuvchi tilshunoslik bo‘limi leksikologiya deyiladi.",
                            "Ko‘p ma’noli so‘zning ma’nolari o‘zaro o‘xshashlik ipi bilan bog‘langan bo‘ladi (omonimlarda esa ma’nolar umuman bog‘lanmagan!).",
                            "Izohli lug‘atda avval so‘zning bosh (o‘z) ma’nosi, keyin ko‘chma ma’nolari keltiriladi (127-bet).",
                        ],
                        "examples": [
                            {"title": "O‘z va ko‘chma ma’no", "text": "shirin choy (ta’mi shirin — o‘z ma’no) -> shirin suhbat, shirin uyqu, shirin farzand (yoqimli — ko‘chma ma’no)."},
                            {"title": "Ko‘p ma’noli «bosh» so‘zi", "text": "bolaning boshi (o‘z) -> tog‘ning boshi, ko‘chaning boshi, ishning boshi (ko‘chma)."},
                        ],
                        "quiz": [
                            q(
                                "Qaysi birikmada ajratib ko‘rsatilgan sifat KO‘CHMA ma’noda qo‘llangan?",
                                "yumshoq muomala (va oltin kuz)",
                                ["yumshoq yostiq", "oltin zirak", "issiq non"],
                                "Yumshoq yostiq, oltin zirak, issiq non — o‘z ma’nosida; «yumshoq muomala» va «oltin kuz» esa ko‘chma ma’noda.",
                            ),
                            q(
                                "Quyidagi so‘zlardan qaysi biri BIR MA’NOLI ilmiy atama hisoblanadi?",
                                "mikroskop",
                                ["ko‘z", "bosh", "oyoq"],
                                "Ko‘z, bosh va oyoq ko‘p ma’noli so‘zlardir (stul oyog‘i, uzuk ko‘zi); mikroskop esa faqat bitta optik asbobni bildiradi.",
                            ),
                            q(
                                "Ko‘p ma’noli so‘z bilan omonim (shakldosh) so‘zning asosiy farqi nimada?",
                                "Ko‘p ma’noli so‘z ma’nolari o‘zaro o‘xshashlik asosida bog‘langan bo‘ladi, omonimlarda esa ma’nolar mutlaqo boshqa-boshqa bo‘ladi",
                                ["Ularning hech qanday farqi yo‘q", "Ko‘p ma’noli so‘z har xil yoziladi", "Omonim faqat bir ma’noga ega bo‘ladi"],
                                "Ko‘p ma’noli so‘z bitta so‘zning ma’no kengayishi bo‘lsa, omonimlar tasodifan shakli bir xil bo‘lib qolgan boshqa-boshqa so‘zlardir.",
                            ),
                        ],
                    },
                    {
                        "title": "Sinonim (ma’nodosh)lar qatori va asosiy (dominanta) so‘z",
                        "summary": "Sinonimlar qatorini tuzish, bosh (asosiy) so‘zni aniqlash va uslubiy farqlar.",
                        "book_page": "51–54 va 66–79-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "51-betdagi ta’rifga ko‘ra, sinonim (ma’nodosh)lar bir umumiy ma’noni ifodalaydi va ikki yoki undan ortiq sinonim so‘z birgalikda sinonimlar qatorini hosil qiladi (masalan: chiroyli, go‘zal, husndor, ko‘rkam, suluv, zebo, lobar).",
                            "Sinonimlar qatoridagi barchaga birdek tushunarli, badiiy bo‘yoqdan xoli va nutqda eng faol qo‘llanadigan yetakchi so‘z asosiy so‘z (bosh so‘z / dominanta) deyiladi (51-bet). Yuqoridagi qatorda asosiy so‘z — «chiroyli».",
                            "Qatordagi boshqa so‘zlar badiiy ko‘tarinkilik («suluv, jamol»), hurmat («tabassum qilmoq, chehra») yoki salbiy munosabat («irjaymoq, bashara») qo‘shimcha ma’no ottenkasi bilan bir-biridan farq qiladi.",
                        ],
                        "key_rules": [
                            "Sinonimlar qatori — bir umumiy ma’no atrofida birlashgan ma’nodosh so‘zlar guruhi (51-bet).",
                            "Sinonimlar qatoridagi hammaga tushunarli, neytral va nutqda eng faol so‘z asosiy (bosh) so‘z deyiladi.",
                            "Qirovning ikki turi («bulduruq» matni, 62-bet) kabi tabiiy tasvirlarda sinonimlar matn jozibasini oshiradi.",
                        ],
                        "examples": [
                            {"title": "Asosiy so‘zni topish (51–53-betlar)", "text": "katta (asosiy so‘z) — ulkan, bahaybat, yirik, azim; odam (asosiy so‘z) — inson, kishi, bashar."},
                            {"title": "Ma’no bo‘yog‘i", "text": "yuz (asosiy, neytral) — chehra, jamol (ijobiy) — turq, aft (salbiy)."},
                        ],
                        "quiz": [
                            q(
                                "Sinonimlar qatoridagi hammaga tushunarli, uslubiy neytral va nutqda eng faol qo‘llanadigan so‘z nima deb ataladi (51-bet)?",
                                "Asosiy (bosh) so‘z",
                                ["Zid ma’noli so‘z", "Ko‘chma ibora", "Qo‘shimcha"],
                                "51-betga ko‘ra, sinonimlar qatoridagi hammaga tushunarli va nutqda faol qo‘llanadigan so‘z asosiy so‘zdir.",
                            ),
                            q(
                                "«Katta, bahaybat, azim, ulkan, gigant» sinonimlar qatoridagi asosiy (bosh) so‘zni toping.",
                                "katta",
                                ["azim", "gigant", "bahaybat"],
                                "«Katta» so‘zi barcha uslublarda faol ishlatiladigan, qo‘shimcha bo‘yoqsiz asosiy so‘zdir.",
                            ),
                            q(
                                "62-betdagi tabiat matnida oq qirovning xalq tilidagi nomi nima deb atalgan?",
                                "Bulduruq",
                                ["To‘fon", "Kamalak", "Sراب"],
                                "62-betda «Bulduruq» deb ataladigan oq qirov va uning turlari haqida ma’lumot berilgan.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bo‘lim bo‘yicha Oraliq nazorat testi: Leksikologiya va sinonimlar",
                "midterm_description": "O‘zlashma so‘zlar imlosi, o‘z va ko‘chma ma’no hamda sinonimlar qatori bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Tilning lug‘at boyligini va so‘z ma’nolarini o‘rganuvchi bo‘lim qanday ataladi?",
                        "Leksikologiya",
                        ["Fonetika", "Punktuatsiya", "Husnixat"],
                        "Tovushlarni fonetika, so‘z ma’nolari va lug‘at tarkibini esa leksikologiya o‘rganadi.",
                    ),
                    q(
                        "«Buloqning ko‘zi», «stolning oyog‘i», «arraning tishi» birikmalaridagi ikkinchi so‘zlar qanday ma’noda qo‘llangan?",
                        "Ko‘chma ma’noda (tashqi va vazifaviy o‘xshashlik asosida)",
                        ["Bosh (o‘z) ma’noda", "Zid ma’noda", "Xato ma’noda"],
                        "Inson va jonivor tana a’zolari nomlari o‘xshashlik asosida jonsiz narsa qismlariga ko‘chirilgan.",
                    ),
                    q(
                        "«Kulmoq, tabassum qilmoq, jilmaymoq, xaxolamoq, irjaymoq» sinonimlar qatoridan ijobiy hurmat bo‘yog‘iga ega bo‘lganini toping.",
                        "tabassum qilmoq (va jilmaymoq)",
                        ["irjaymoq", "xaxolamoq", "tirjaymoq"],
                        "«Tabassum qilmoq» yoqimli ijobiy bo‘yoqqa, «irjaymoq» esa salbiy bo‘yoqqa ega.",
                    ),
                    q(
                        "Qaysi qatordagi barcha o‘zlashma so‘zlar XATOSIZ yozilgan?",
                        "laboratoriya, teleskop, direktor, universitet",
                        ["labaratoriya, tiliskop, direktur, unversitet", "lobaratoriya, teleskop, deriktor, universitet", "labaratoriya, teleskop, direktor, unversitet"],
                        "O‘zlashma so‘zlarda urg‘usiz «o» va «i» unlilari (laboratoriya, teleskop, direktor, universitet) to‘liq saqlanadi.",
                    ),
                ],
            },
            {
                "title": "3-bo‘lim. Til va dil: Yonma-yon unlilar, antonimlar va iboralar",
                "description": "Yonma-yon kelgan unlilar imlosi, antonim so‘zlar juftligi hamda nutq ko‘rki bo‘lgan maqol va iboralar.",
                "page_range": "80–109-betlar",
                "lessons": [
                    {
                        "title": "Yonma-yon kelgan unlilar talaffuzi va imlosi",
                        "summary": "Turli va bir xil unlilar yonma-yon kelgan so‘zlarda tovush tushishi va ortishidan saqlanish.",
                        "book_page": "81–91 va 107-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Tilimizda ham bir xil unlilar (matbaa, manfaat, mutolaa, taassurot, badiiy, tabiiy), ham har xil unlilar (tabiat, shariat, maorif, saodat, muammo, muallim, oila, doim, shoir, faol) yonma-yon keladigan so‘zlar keng uchraydi (88, 107-betlar).",
                            "Og‘zaki nutqda «oila, doim, shoir» so‘zlarida ikki unli orasiga «y» tovushi qo‘shilib («oyla, doyim, shoyir»), «manfaat, mutolaa, badiiy» so‘zlarida esa bitta unli cho‘zilib bittadek aytiladi.",
                            "Biroq adabiy yozuvda ikki unli orasiga «y» harfi qo‘shilmaydi va qo‘sh unlilardan biri tushirib qoldirilmaydi! Bo‘g‘in ko‘chirishda yonma-yon unlilar orasidan ajratilishi mumkin (ma-o-rif, sa-o-dat, mu-am-mo), faqat bitta yolg‘iz unli harf satr oxirida qoldirilmaydi va yangi satrga ko‘chirilmaydi (o-ila emas, oi-la!).",
                        ],
                        "key_rules": [
                            "«ia, io, oi, uo, ua, ao, aa, ii» yonma-yon unlili so‘zlar yozuvda asl holicha saqlanadi: tabiat, biologiya, muammo, badiiy, mutolaa.",
                            "Bo‘g‘in ko‘chirishda bitta harfdan iborat bo‘g‘inni satr oxirida qoldirib yoki keyingi satrga o‘tkazib bo‘lmaydi (o-i-la bo‘g‘inga bo‘linadi, lekin satrdan satrga oi-la deb ko‘chiriladi!).",
                            "«iiy» bilan tugaydigan nisbiy sifatlar ikki «i» va «y» bilan yoziladi: tabiiy, badiiy, ijtimoiy (ijtimo-iy da o+i+y!).",
                        ],
                        "examples": [
                            {"title": "To‘g‘ri imlo (88, 107-betlar)", "text": "muallif, muomala, matbuot, inshoot, taajjub, qiroat, maosh."},
                            {"title": "Diqqat qiling!", "text": "tabiiy va badiiy (ikki «i»), ammo ijtimoiy, siyosiy, ommaviy (bitta «i»)."},
                        ],
                        "quiz": [
                            q(
                                "Yonma-yon unlili so‘zlarning BARCHASI to‘g‘ri yozilgan qatorni toping (88, 107-betlar).",
                                "muammo, inshoot, badiiy, mutolaa, doim",
                                ["muamo, inshot, badiy, mutola, doyim", "muammo, inshoat, badiiy, mutola, doim", "muommo, inshoot, badiy, mutolaa, doyim"],
                                "Muammo, inshoot (oo), badiiy (iiy), mutolaa (aa) va doim («y» siz) yoziladi.",
                            ),
                            q(
                                "«Oila» so‘zida nechta bo‘g‘in bor va uni bir satrdan keyingi satrga qanday ko‘chirish mumkin?",
                                "3 ta bo‘g‘in (o-i-la), satrdan satrga esa faqat «oi-la» shaklida ko‘chiriladi",
                                ["2 ta bo‘g‘in, «o-ila» shaklida ko‘chiriladi", "1 ta bo‘g‘in, ko‘chirib bo‘lmaydi", "4 ta bo‘g‘in, «oil-a» shaklida ko‘chiriladi"],
                                "Bitta harfdan iborat «o» bo‘g‘ini satr oxirida yolg‘iz qoldirilmaydi, shuning uchun «oi-la» ko‘chiriladi.",
                            ),
                            q(
                                "Qaysi so‘zda IKKITA «i» unlisi yonma-yon yozilishi shart?",
                                "tabiiy",
                                ["ijtimoiy", "siyosiy", "ommaviy"],
                                "Asosi «tabiat» (arabcha «tabi’») bo‘lgan «tabiiy» va «badiiy» so‘zlarida ikkita «i» yonma-yon yoziladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Antonimlar — qarama-qarshi ma’noli so‘zlar",
                        "summary": "Antonim juftliklarni topish, ko‘p ma’noli so‘zning turli antonimlari va badiiy nutqda tazod.",
                        "book_page": "92–95 va 98, 110-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "94-betdagi ta’rifga ko‘ra, antonimlar o‘zaro qarama-qarshi ma’noli so‘zlardir (yunoncha «anti» — qarshi, «onima» — nom). Masalan: saxiylik — baxillik, obod — vayron, oydin — qorong‘i, yig‘lamoq — kulmoq, erta — kech.",
                            "Ko‘p ma’noli so‘z o‘zining har bir ma’nosiga qarab turli antonimlarga ega bo‘lishi mumkin! Masalan: «qattiq non»ning antonimi — «yumshoq non», ammo «qattiq sovuq»ning antonimi — «iliq / yengil», «qattiq (ziqna) odam»ning antonimi esa — «saxiy (qo‘li ochiq) odam»!",
                            "Adabiyotda va maqollarda antonimlarni yonma-yon keltirib badiiy san’at yaratish qarshilantirish (tazod) deyiladi: «Yaxshi bilan yursang — yetarsan murodga, yomon bilan yursang — qolarsan uyatga».",
                        ],
                        "key_rules": [
                            "Antonimlar — bir xil so‘z turkumiga mansub qarama-qarshi ma’noli so‘zlar juftligi (94-bet).",
                            "Ko‘p ma’noli so‘z qaysi birikmada kelganiga qarab har xil antonimga ega bo‘ladi.",
                            "Barcha so‘zlarning ham antonimi bo‘lavermaydi (masalan, daftar, ruchka, besh, Toshkent so‘zlarining antonimi yo‘q).",
                        ],
                        "examples": [
                            {"title": "Ko‘p ma’noli antonimlar", "text": "og‘ir yuk — yengil yuk; og‘ir masala — oson masala; og‘ir kasal — yengil betoblik."},
                            {"title": "Antonim juftlash (94, 110-betlar)", "text": "do‘st — g‘anim (dushman); arzon — qimmat; chaqqon — lapashang; botir — qo‘rqoq."},
                        ],
                        "quiz": [
                            q(
                                "«Yengil» so‘zi «yengil masala» va «yengil xalta» birikmalarida qaysi ikkita turli antonimga ega bo‘ladi?",
                                "«qiyin (murakkab) masala» va «og‘ir xalta»",
                                ["Ikkalasida ham «yumshoq»", "Ikkalasida ham «qattiq»", "«baland masala» va «past xalta»"],
                                "Ko‘p ma’noli «yengil» so‘zi masala uchun «qiyin/murakkab», yuk uchun esa «og‘ir» antonimini oladi.",
                            ),
                            q(
                                "Quyidagi so‘zlardan qaysi birining tilimizda ANTONIMI (zid ma’nosi) MAVJUD EMAS?",
                                "teleskop",
                                ["baland", "quvonch", "boshlamoq"],
                                "Aniq predmet va asbob nomlarini bildiruvchi otlarning (teleskop, qalam, stol) qarama-qarshi ma’nosi bo‘lmaydi.",
                            ),
                            q(
                                "«Obod» va «saxiy» so‘zlarining antonimlari to‘g‘ri berilgan javobni toping (94-bet).",
                                "vayron (xaroba) va baxil (xasis)",
                                ["ko‘rkam va mehribon", "chiroyli va qo‘li ochiq", "yangi va mard"],
                                "Obodning ziddi — vayron/xaroba; saxiyning ziddi — baxil/xasis.",
                            ),
                        ],
                    },
                    {
                        "title": "Nutqda maqol va iboralarning qo‘llanishi",
                        "summary": "Ko‘chma ma’noli turg‘un birikma — iboralar (frazeologizmlar) hamda maqollar farqi.",
                        "book_page": "95–109 va 128-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Ikki yoki undan ortiq so‘zdan tuzilib, yaxlit holda bitta ko‘chma ma’noni ifodalaydigan obrazli turg‘un birikma ibora deyiladi (95–97-betlar). Masalan, 97-betdagi hikoyada: «Qo‘ling gul bo‘lsin!» iborasi «mohir hunarmand bo‘lgin», «Boshing toshdan bo‘lsin!» iborasi esa «sog‘-omon, uzoq umr ko‘rgin» degan ma’noni bildiradi!",
                            "Agar iborani so‘zma-so‘z (o‘z ma’nosida) tushunsak, xuddi 97-betdagi ertak qahramonidek kulgili tushunmovchilik kelib chiqadi! Iboralarning ham o‘z sinonimi va antonimi bo‘ladi: «boshi ko‘kka yetdi» = «og‘zi qulog‘ida» (xursand bo‘ldi) <-> «tarvuzi qo‘ltig‘idan tushdi» (hafsalasi pir bo‘ldi).",
                            "Maqol esa xalqning ko‘p asrlik hayotiy tajribasidan tug‘ilgan tugallangan hikmatli gapdir («Mehnat — baxt keltirar», «Bilagi zo‘r birni yiqar, bilimi zo‘r — mingni»).",
                        ],
                        "key_rules": [
                            "Ibora — yaxlit ko‘chma ma’noga ega bo‘lgan obrazli turg‘un so‘z birikmasi, ko‘pincha bitta so‘zga teng bo‘ladi.",
                            "«Qo‘li gul» — mohir usta; «Boshi toshdan bo‘lsin» — sog‘-salomat bo‘lsin (97-bet); «Ko‘z qorachig‘idek asramoq» — avaylamoq.",
                            "Maqol — tugallangan ibratli fikr (gap); Ibora — yaxlit obrazli birikma.",
                        ],
                        "examples": [
                            {"title": "97-bet iboralari", "text": "Qo‘li gul (mohir), boshi toshdan bo‘lsin (omon bo‘lsin), ko‘ngli oq (samimiy), tili bir qarich (maqtanchoq/dadil)."},
                            {"title": "Sinonimi bilan almashtirish", "text": "qovog‘ini soldi = tumshaydi (xafa bo‘ldi); oyog‘ini qo‘liga olib = juda tez yugurib."},
                        ],
                        "quiz": [
                            q(
                                "97-betdagi matnda keltirilgan «Qo‘ling gul bo‘lsin!» va «Boshing toshdan bo‘lsin!» iboralarining ko‘chma ma’nolari qanday?",
                                "«Mohir usta, hunarmand bo‘lgin» va «Sog‘-salomat, umring uzoq bo‘lsin»",
                                ["«Qo‘lingga gul ushla» va «Boshingga tosh kiy»", "«Bog‘da gul ek» va «Tog‘dan tosh ter»", "«Tez yugur» va «Sekin gapir»"],
                                "97-betda bu ikki duo-ibora «hunar o‘rgangin, mohir bo‘l» hamda «salomat bo‘l» ma’nosini berishi tushuntirilgan.",
                            ),
                            q(
                                "«Juda xursand bo‘ldi, sevindi» ma’nosini bildiruvchi iborani toping.",
                                "Boshi ko‘kka yetdi",
                                ["Tarvuzi qo‘ltig‘idan tushdi", "Pashshadan fil yasadi", "Tepa sochi tikka bo‘ldi"],
                                "«Boshi ko‘kka yetdi» — behad quvondi; «tarvuzi qo‘ltig‘idan tushdi» — umidi puchga chiqib xafa bo‘ldi.",
                            ),
                            q(
                                "«Pashshadan fil yasamoq» iborasi qanday holatga nisbatan ishlatiladi?",
                                "Kichik bir gap yoki muammoni haddan tashqari bo‘rttirib, kattalashtirib ko‘rsatishga",
                                ["Hayvonot bog‘iga sayohat qilishga", "Plastilindan fil haykalchasini yasashga", "Hasharotlarni mikroskopda o‘rganishga"],
                                "Kichik narsani oshirib-bo‘rttirib yuborish «pashshadan fil yasamoq» iborasi bilan ifodalanadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bo‘lim bo‘yicha Oraliq nazorat testi: Yonma-yon unlilar, antonimlar va iboralar",
                "midterm_description": "Yonma-yon unlilar imlosi, antonimlar va xalq iboralari yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Quyidagi iboralarning qaysi jufti o‘zaro ANTONIM (qarama-qarshi ma’noli) iboralar hisoblanadi?",
                        "Ko‘ngli ko‘tarildi — tarvuzi qo‘ltig‘idan tushdi",
                        ["Boshi ko‘kka yetdi — og‘zi qulog‘ida", "Qo‘li gul — barmog‘idan dur to‘kiladi", "Yulduzni benarvon uradi — uddaburon"],
                        "Birinchisi quvonchni, ikkinchisi esa ranjish va tushkunlikni bildirgani uchun antonim iboralardir.",
                    ),
                    q(
                        "Xato yozilgan so‘z qatnashgan qatorni aniqlang.",
                        "shoyir, oyla, manfat",
                        ["shoir, oila, manfaat", "maorif, saodat, tabiat", "muammo, matbuot, taassurot"],
                        "«Shoir», «oila» so‘zlarida «y» yozilmaydi, «manfaat» so‘zida esa ikkita «a» yoziladi.",
                    ),
                    q(
                        "«Og‘ziga talqon solib olgandek» iborasi qanday ma’noni anglatadi?",
                        "Hech narsa demasdan jim, sukut saqlab turishni",
                        ["Tinmasdan tez-tez gapirishni", "Shirinlik yeb o‘tirishni", "Baland ovozda qo‘shiq aytishni"],
                        "Bu ibora lom-mim demasdan sukut saqlab turgan odamga nisbatan ishlatiladi.",
                    ),
                    q(
                        "128-betdagi qiziqarli til faktiga ko‘ra, «badbashara» (xunuk) so‘zi va shunga o‘xshash ifodalar tilimizda qanday shakllanadi?",
                        "So‘z va iboralarning tarixiy qo‘shilishi yoki ixchamlashishi natijasida",
                        ["Faqat raqamlarni harfga almashtirishdan", "Chet tilidagi texnika nomlaridan", "Tasodifiy harf terishdan"],
                        "128-betda tilimizdagi ayrim so‘z va iboralarning kelib chiqish hamda qisqarish tarixi tahlil qilingan.",
                    ),
                ],
            },
            {
                "title": "4-bo‘lim. So‘zlar tilsimi: Tovush o‘zgarishlari, omonim-paronimlar va lug‘atlar",
                "description": "Qo‘shimcha qo‘shilganda tovush o‘zgarishi, omonim va paronim so‘zlar hamda izohli va etimologik lug‘atlar.",
                "page_range": "110–145-betlar",
                "lessons": [
                    {
                        "title": "Qo‘shimchalar qo‘shilganda tovush o‘zgarishlari va boy leksika",
                        "summary": "Egalik va jo‘nalish kelishigida k/q hamda ng bilan tugagan so‘zlar imlosi va milliy so‘z boyligi.",
                        "book_page": "111–121-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "119-betdagi muhim imlo qoidasi: «k» yoki «q» undoshi bilan tugagan ko‘p bo‘g‘inli (va aksar bir bo‘g‘inli turkiy) so‘zlarga unli bilan boshlanuvchi egalik qo‘shimchasi (-im, -ing, -i, -imiz, -ingiz) qo‘shilsa, «k» undoshi «g» ga (tilak + im = tilagim, ko‘ylak + i = ko‘ylagi), «q» undoshi esa «g‘» ga (qishloq + im = qishlog‘im, bayroq + i = bayrog‘i) aylanib yoziladi.",
                            "Ikkinchi muhim qoida (119-bet): «ng» harf birikmasi bilan tugagan so‘zlarga (tong, ong, ming, ko‘ngil emas — jang, rang, ohang) jo‘nalish kelishigi «-ga» qo‘shilsa, asos oxiridagi «g» ham, qo‘shimchadagi «g» ham saqlanib ikkita «g» ketma-ket yoziladi: tong + ga = tongga, ohang + ga = ohangga, jang + ga = jangga!",
                            "115–116-betlarda uy hayvonlari va ularning bolalarini bildiruvchi sof o‘zbekcha boy so‘zlar ham o‘rganiladi: tuyaning yangi tug‘ilgan bolasi — bo‘taloq (kattarog‘i — bo‘ta), otning bolasi — qulun (toy; urg‘ochisi — biya), sigirning bolasi — buzoq (tanacha), qo‘yning bolasi — qo‘zichoq, echkining bolasi — uloqcha.",
                        ],
                        "key_rules": [
                            "Egalik qo‘shimchasi (-im, -ing, -i...) qo‘shilganda: k -> g (ertagim), q -> g‘ (o‘rtog‘im) (119-bet; istisno: nokim, tokim, ishtirokim, huquqim, zavqim).",
                            "«ng» bilan tugagan so‘zga «-ga» qo‘shilganda ikkita «g» yonma-yon yoziladi: tongga, rangga, ohangga (119-bet).",
                            "Xalq tilidagi jonivor bolalari: tuya -> bo‘taloq, ot -> qulun (toy), sigir -> buzoq, qo‘y -> qo‘zi, it -> kuchuk (115–116-betlar).",
                        ],
                        "examples": [
                            {"title": "119-bet imlosi", "text": "tong + ga = tongga; yang + i emas, ohang + ga = ohangga; kiyik + i = kiyigi; buloq + i = bulog‘i."},
                            {"title": "Istisno so‘zlar", "text": "Bir bo‘g‘inli va o‘zlashma ba’zi so‘zlarda k/q o‘zgarmaydi: o‘qi -> o‘qi, huquq + im = huquqim, nutq + i = nutqi, zavq + im = zavqim."},
                        ],
                        "quiz": [
                            q(
                                "119-betdagi qoidaga ko‘ra, «tong», «rang» va «ohang» so‘zlariga «-ga» qo‘shimchasi qo‘shilganda qanday yoziladi?",
                                "tongga, rangga, ohangga (ikkita «g» harfi bilan)",
                                ["tonga, ranga, ohanga (bitta «g» harfi bilan)", "tongka, rangka, ohangka", "tonqa, ranqa, ohanqa"],
                                "119-betga ko‘ra, «ng» bilan tugagan so‘zlarga «-ga» qo‘shilganda asos va qo‘shimchadagi har ikki «g» saqlanadi: tongga, rangga, ohangga.",
                            ),
                            q(
                                "115–116-betlardagi lug‘at boyligi mashqiga ko‘ra, tuyaning va otning bolasi o‘zbek tilida qanday ataladi?",
                                "Tuyaning bolasi — bo‘taloq, otning bir yoshgacha bolasi — qulun",
                                ["Tuyaning bolasi — buzoq, otning bolasi — uloqcha", "Tuyaning bolasi — qulun, otning bolasi — bo‘taloq", "Ikkalasi ham qo‘zichoq deyiladi"],
                                "115–116-betlarda: tuyaning bolasi — bo‘taloq (bo‘ta), otning bolasi — qulun (urg‘ochisi — biya) ekani keltirilgan.",
                            ),
                            q(
                                "Qaysi qatordagi BARCHA so‘zlarda egalik qo‘shimchasi imlosi to‘g‘ri yozilgan?",
                                "tilagim, qishlog‘imiz, huquqim, nutqi",
                                ["tilakim, qishloqimiz, huqug‘im, nutg‘i", "tilagim, qishloqimiz, huqug‘im, nutqi", "tilakim, qishlog‘imiz, huquqim, nutg‘i"],
                                "Turkiy «tilak» va «qishloq»da k->g, q->g‘ o‘zgaradi; arabcha o‘zlashma «huquq» va «nutq»da esa «q» o‘zgarmaydi.",
                            ),
                        ],
                    },
                    {
                        "title": "Omonim (shakldosh) va paronim (talaffuzdosh) so‘zlar",
                        "summary": "Omonim so‘zlarni ko‘p ma’noli so‘zdan va bitta harfi bilan farq qiluvchi paronimlardan ajratish.",
                        "book_page": "122–133-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Yozilishi va aytilishi bir xil, lekin ma’nolari o‘zaro bog‘lanmagan so‘zlar omonim (shakldosh) so‘zlar deyiladi (126-bet): masalan, «dam» (1. hordiq — dam olmoq; 2. nafas/lahza — bir dam; 3. pichoqning tig‘i — pichoq dami; 4. temirchi bosqoni), «g‘oz» (suv qushi va tik holat — g‘oz turmoq).",
                            "Aytilishi va yozilishi bir-biriga juda o‘xshash (ko‘pincha bitta harf yoki belgi bilan farq qiladigan), ammo ma’nosi boshqa-boshqa bo‘lgan so‘zlar paronimlar deyiladi (124-bet)!",
                            "Paronimlarni nutqda va yozuvda adashtirib yubormaslik juda muhim: asr (100 yil) — asir (tutqun); abzal (ot-ulov anjomi) — afzal (yaxshiroq, ustun); ahil (inoq) — ahl (bir soha yoki joy kishilari: mahalla ahli); yondashmoq (yaqinlashmoq, munosabatda bo‘lmoq) — yonlashmoq; ta’rif (tavsif) — tarif (narxlar jadvali).",
                        ],
                        "key_rules": [
                            "Omonimlar — yozilishi va talaffuzi bir xil, ma’nolari boshqa-boshqa so‘zlar (126-bet).",
                            "Paronimlar — talaffuzi o‘xshash, yozilishida bitta-ikkita tovush farqi bo‘lgan boshqa-boshqa ma’noli so‘zlar (124-bet).",
                            "Muhim paronimlar: abzal — afzal, asr — asir, ahil — ahl, bob — bop, xol — hol, sher — she’r, surat — sur’at.",
                        ],
                        "examples": [
                            {"title": "Paronimni to‘g‘ri tanlash", "text": "Sinfimiz o‘quvchilari juda ahil (inoq). Mahalla ahli (odamlari) hasharga chiqdi."},
                            {"title": "Afzal va abzal", "text": "Kitob o‘qish vaqtni bekorga o‘tkazishdan afzal. Chavandoz ot abzalini tuzatdi."},
                        ],
                        "quiz": [
                            q(
                                "Talaffuzi bir-biriga juda o‘xshash, ammo yozilishida bitta-ikkita harf bilan farq qiladigan va ma’nosi boshqa-boshqa so‘zlar (masalan: «afzal — abzal», «asr — asir») nima deb ataladi (124-bet)?",
                                "Paronimlar",
                                ["Sinonimlar", "Antonimlar", "Qo‘shimchalar"],
                                "124-betga ko‘ra, bunday talaffuzdosh so‘zlar paronimlar deyiladi.",
                            ),
                            q(
                                "Qaysi gapda paronim so‘zlar o‘z o‘rnida TO‘G‘RI qo‘llangan?",
                                "Yigirma birinchi asr — texnologiyalar davri, bizning sinfimiz esa juda ahil.",
                                ["Yigirma birinchi asir — texnologiyalar davri, bizning sinfimiz juda ahl.", "Piyoda yurish sog‘lik uchun abzal.", "Chavandoz otning afzalini taqdi."],
                                "100 yillik davr — «asr» (tutqun — «asir»), inoq ma’nosida — «ahil» (odamlar guruhi — «ahl»), ustun/yaxshi ma’nosida — «afzal».",
                            ),
                            q(
                                "Quyidagi juftliklardan qaysi biri paronim emas, balki OMONIM (shakldosh) hisoblanadi (126-bet)?",
                                " ko‘k (osmon) — ko‘k (yashil ko‘kat / havorang)",
                                ["xol — hol", "asr — asir", "ta’rif — tarif"],
                                "Xol-hol, asr-asir, ta’rif-tarif yozilishida farqlanuvchi paronimlardir; «ko‘k» esa yozilishi bir xil omonim so‘z.",
                            ),
                        ],
                    },
                    {
                        "title": "Lug‘atlar olami: izohli, imlo, etimologik va maxsus lug‘atlar",
                        "summary": "Turli lug‘at turlarining vazifasi va so‘zlarning kelib chiqish tarixi (etimologiya).",
                        "book_page": "124–145-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Lug‘atlar maqsadiga ko‘ra ikki katta guruhga: qomusiy (ensiklopedik — shaxslar, mamlakatlar, hodisalar haqida ma’lumot beruvchi) va lingvistik (tilshunoslik — so‘zlarning o‘zini o‘rganuvchi) lug‘atlarga bo‘linadi.",
                            "124- va 127-betlarga ko‘ra, lingvistik lug‘atlarning muhim turlari: 1) Imlo lug‘ati — so‘zlarning to‘g‘ri yozilishini ko‘rsatadi; 2) Izohli lug‘at — so‘zning bosh va ko‘chma ma’nolarini tushuntirib beradi; 3) Etimologik lug‘at — so‘zlarning qayerdan va qanday kelib chiqqanini izohlaydi; 4) Maxsus lug‘atlar — sinonimlar, antonimlar, omonimlar, paronimlar, iboralar va tarjima lug‘atlari.",
                            "Masalan, 138-betda «mastava» so‘zining etimologiyasi (kelib chiqishi) keltirilgan: u tojikcha «mast» (qatiq) va «oba» (suv, sho‘rva) qismlaridan kelib chiqib, «qatiqli sho‘rva» ma’nosini anglatgan!",
                        ],
                        "key_rules": [
                            "Izohli lug‘atda so‘zning bosh va ko‘chma ma’nolari misollar bilan sharhlanadi (127-bet).",
                            "Etimologik lug‘atda so‘zlarning tarixiy kelib chiqishi ko‘rsatiladi (124-bet).",
                            "Barcha lug‘atlarda so‘zlar qat’iy alifbo tartibida joylashtiriladi.",
                        ],
                        "examples": [
                            {"title": "So‘z etimologiyasi (138-bet)", "text": "Mastava — «mast» (qatiq) + «oba» (suv/sho‘rva) qismlaridan hosil bo‘lgan taom nomi."},
                            {"title": "Qaysi lug‘atga qaraymiz?", "text": "So‘z qanday yozilishini bilish uchun — Imlo lug‘atiga; ma’nosini bilish uchun — Izohli lug‘atga."},
                        ],
                        "quiz": [
                            q(
                                "So‘zlarning qadimgi tarixi va qanday kelib chiqqanini tushuntirib beradigan lug‘at turi qanday ataladi (124-bet)?",
                                "Etimologik lug‘at",
                                ["Imlo lug‘ati", "Talaffuz lug‘ati", "Chاپ etish jadvali"],
                                "124-betga ko‘ra, so‘zlarning kelib chiqishi ko‘rsatiladigan lug‘at etimologik lug‘at deyiladi.",
                            ),
                            q(
                                "So‘zning bosh va ko‘chma ma’nolari misollar bilan tushuntiriladigan lug‘at qaysi (127-bet)?",
                                "Izohli lug‘at",
                                ["Faqat imlo lug‘ati", "Telefon kitobi", "Matematik jadvallar"],
                                "127-betda: «Izohli lug‘atda so‘zning bosh va ko‘chma ma’nolari beriladi» deb ko‘rsatilgan.",
                            ),
                            q(
                                "138-betdagi qiziqarli etimologik ma’lumotga ko‘ra, milliy taomimiz «mastava» so‘zi dastlab qanday ikki qismdan tarkib topgan?",
                                "«qatiq» (mast) va «suv/sho‘rva» (oba) qismlaridan",
                                ["«guruch» va «sabzi» so‘zlaridan", "«non» va «choy» so‘zlaridan", "«yog‘» va «piyoz» so‘zlaridan"],
                                "138-betda «mastava» so‘zi «qatiq» ma’noli qism va «oba» (sho‘rva) qismidan iborat ekani tushuntirilgan.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bo‘lim bo‘yicha Oraliq nazorat testi: Tovush o‘zgarishi, paronimlar va lug‘atlar",
                "midterm_description": "Imlo o‘zgarishlari, omonim-paronimlar va lug‘at turlari bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Biror so‘zning to‘g‘ri yozilishida ikkilansangiz, birinchi navbatda qaysi lug‘atga murojaat qilasiz?",
                        "O‘zbek tilining imlo lug‘atiga",
                        ["Antonimlar lug‘atiga", "Geografik atlasga", "Musiqa lug‘atiga"],
                        "So‘zlarning to‘g‘ri yozilish me’yori imlo lug‘atida belgilab qo‘yiladi.",
                    ),
                    q(
                        "«Jang», «jarang» va «barg» so‘zlariga jo‘nalish kelishigi «-ga» qo‘shilganda qaysi qatorda TO‘G‘RI yozilgan?",
                        "jangga, jarangga, bargga",
                        ["janga, jaranga, barga", "jangka, jarangqa, bargka", "janga, jarangga, barga"],
                        "Asos «g» (yoki «ng») bilan tugagani va qo‘shimcha «-ga» bo‘lgani uchun har ikki «g» saqlanib yoziladi.",
                    ),
                    q(
                        "Otning urg‘ochisi o‘zbek tilida qanday ataladi (116, 145-betlar)?",
                        "Biya",
                        ["Bo‘taloq", "Tanacha", "Qo‘zi"],
                        "116- va 145-betlardagi lug‘at mashqlariga ko‘ra, otning urg‘ochisi «biya» deyiladi.",
                    ),
                    q(
                        "«Shoh asar yaratildi» va «Daraxtning shoxi egildi» gaplaridagi «shoh» va «shox» so‘zlari o‘zaro qanday munosabatda?",
                        "Paronim (talaffuzdosh) so‘zlar",
                        ["Sinonim so‘zlar", "Omonim so‘zlar", "Antonim so‘zlar"],
                        "«Shoh» (podshoh / eng sara) va «shox» (daraxt yoki hayvon shoxi) bitta harf bilan farq qiluvchi paronimlardir.",
                    ),
                ],
            },
        ],
        "final_title": "5-sinf «Ona tili» fanidan Yakuniy nazorat testi",
        "final_description": "5-sinf «Ona tili» (1-qism) darsligining barcha 4 bo‘limi yuzasidan 30 daqiqalik yakuniy imtihon.",
        "final_questions": [
            q(
                "Quyidagi qatorlarning qaysi birida barcha so‘zlar adabiy imlo qoidalariga ko‘ra BEKAMU KO‘ST TO‘G‘RI yozilgan?",
                "kompyuter, monitoring, inshoot, tongga, qishlog‘imiz, badiiy",
                ["kampyuter, manitoring, inshot, tonga, qishloqimiz, badiy", "kompyuter, monitoring, inshoat, tonga, qishlog‘imiz, badiiy", "kampyuter, monitoring, inshoot, tongga, qishloqimiz, badiy"],
                "5-sinf darsligidagi barcha asosiy imlo qoidalari birinchi qatorda bexato aks etgan.",
            ),
            q(
                "Tushunchalarni o‘z misoli bilan to‘g‘ri juftlang: 1) Sinonim; 2) Antonim; 3) Omonim; 4) Paronim.",
                "1: ko‘rkam — chiroyli; 2: obod — vayron; 3: o‘t (olov) — o‘t (maysa); 4: afzal — abzal",
                ["1: obod — vayron; 2: ko‘rkam — chiroyli; 3: afzal — abzal; 4: o‘t — o‘t", "1: afzal — abzal; 2: o‘t — o‘t; 3: obod — vayron; 4: ko‘rkam — chiroyli", "To‘rttalasi ham bir xil"],
                "Sinonim — ma’nodosh, antonim — zid ma’noli, omonim — shakldosh, paronim — talaffuzdosh so‘zlardir.",
            ),
            q(
                "«Yulduzni benarvon uradi» iborasi qanday insonga nisbatan ishlatiladi?",
                "Juda epchil, chaqqon, har qanday ishning uddasidan chiqadigan uddaburon insonga",
                ["Kechasi teleskopda yulduz sanaydigan kosmonavtga", "Narvon yasaydigan duradgorga", "Juda sekin yuradigan dangasa odamga"],
                "Bu xalq iborasi g‘oyat uddaburon va chaqqon kishilarga nisbatan ko‘chma ma’noda qo‘llanadi.",
            ),
            q(
                "«Yuz, chehra, jamol, bet, aft, bashara» sinonimlar qatoridagi ASOSIY (dominanta) so‘z qaysi?",
                "yuz",
                ["jamol", "bashara", "chehra"],
                "51-betdagi qoidaga ko‘ra, ijobiy yoki salbiy bo‘yoqqa ega bo‘lmagan eng faol neytral so‘z — «yuz».",
            ),
            q(
                "Quyidagi birikmalardan qaysi birida barcha so‘zlar O‘Z (BOSH) ma’nosida qo‘llangan?",
                "oltin uzuk, issiq choy, chuqur quduq",
                ["oltin kuz, issiq mehr, chuqur bilim", "temir intizom, shirin uyqu, tosh yurak", "ochiq ko‘ngil, sovuq xabar, baland parvoz"],
                "Oltin uzuk (metall), issiq choy (harorat), chuqur quduq (masofa) — barchasi to‘g‘ri (bosh) ma’noda.",
            ),
            q(
                "«Iboralarning ma’nosi va kelib chiqishini bilmoqchi bo‘lgan o‘quvchi» qaysi lug‘atdan foydalanishi kerak (124-bet)?",
                "Frazeologik (iboralar) izohli lug‘atidan",
                ["Orfografik (imlo) lug‘atdan", "Chappa lug‘atdan", "Geografik joy nomlari lug‘atidan"],
                "124-betga ko‘ra, iboralar maxsus iboralar (frazeologik) lug‘atida izohlanadi.",
            ),
            q(
                "Qaysi gapda «ahl» va «ahil» paronimlari xatosiz ishlatilgan?",
                "Mahalla ahli bog‘ yaratishda ahil bo‘lib mehnat qildi.",
                ["Mahalla ahili bog‘ yaratishda ahl bo‘lib mehnat qildi.", "Ilm ahili har doim ahl yashaydi.", "Sinfimiz juda ahl."],
                "Ahl — bir joy yoki soha kishilari (mahalla ahli, ilm ahli); ahil — inoq, hamjihat.",
            ),
        ],
    },
    # =========================================================================
    # 3. INFORMATIKA (5-sinf — Cambridge ICT Starters)
    # =========================================================================
    {
        "grade_number": 5,
        "name": "Informatika",
        "slug": "5-sinf-informatika",
        "icon": "cpu",
        "color": "#7C3AED",
        "description": "5-sinf «Informatika va axborot texnologiyalari» (Cambridge ICT Starters) darsligi asosida Word va Paint, diagrammalar, Scratch dasturlash, qidiruv tizimlari, elektron pochta va kiberxavfsizlik.",
        "pdf_source": "5-sinf/5-sinf 5-Sinf Informatika va AT.pdf",
        "chapters": [
            {
                "title": "1-modul. Matnli hujjat va tasvirlar bilan ishlash",
                "description": "Microsoft Word muhitida matn kiritish, tahrirlash, formatlash va saqlash hamda Microsoft Paintda grafik tasvirlar yaratish.",
                "page_range": "6–42-betlar",
                "lessons": [
                    {
                        "title": "Matnli hujjat yaratish, belgilash va tahrirlash",
                        "summary": "Microsoft Word muhiti, klaviatura qoidalari, matnni belgilash va formatlash usullari.",
                        "book_page": "6–16-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Kompyuterlar ixtiro qilinishidan avval odamlar yozuv mashinalaridan foydalangan bo‘lsalar, bugungi kunda Microsoft Word kabi matn protsessorlarida hujjatlarni oson yozish, o‘zgartirish (tahrirlash) va bezash (formatlash) mumkin (6-bet).",
                            "Matn kiritishda savodli yozuv qoidalariga amal qilinadi: so‘zlar orasiga faqat bitta probel (bo‘sh joy) qo‘yiladi; nuqta va vergul so‘zga yopishtirib yozilib, ulardan keyin probel tashlanadi; bosh harf yozish uchun «Shift» tugmasi bosib turiladi, yangi abzasga o‘tish uchun «Enter» bosiladi.",
                            "Yozilgan so‘z yoki jumlaning shrifti, o‘lchami, rangi yoki qalinligini (B — qalin, I — kursiv, U — tagi chizilgan) o‘zgartirish uchun avval o‘sha matn bo‘lagi sichqoncha yordamida tortib belgilanishi (ajratib olinishi) shart!",
                        ],
                        "key_rules": [
                            "Matn ustida formatlash amalini bajarishdan avval kerakli matn qismini belgilash (ajratish) kerak (6-bet).",
                            "Backspace — kursordan chapdagi belgini, Delete — kursordan o‘ngdagi (yoki belgilangan) matnni o‘chiradi.",
                            "Tinish belgisi (., !, ?, ,) oldingi so‘zga probelsiz yopishadi, tinish belgisidan keyin esa 1 ta probel qo‘yiladi.",
                        ],
                        "examples": [
                            {"title": "Tezkor tugmalar", "text": "Ctrl + C — nusxa olish, Ctrl + V — joylashtirish, Ctrl + Z — oxirgi amalni bekor qilish, Ctrl + S — saqlash."},
                            {"title": "Devoriy gazeta maqolasi (6-bet)", "text": "Sarlavha markazga tekislanib kattaroq va qalin (Bold) shriftda, asosiy matn esa oddiy shriftda yoziladi."},
                        ],
                        "quiz": [
                            q(
                                "Microsoft Word dasturida yozilgan sarlavhaning rangi yoki o‘lchamini o‘zgartirishdan oldin birinchi qanday amal bajariladi (6-bet)?",
                                "Sarlavha matni sichqoncha yoki klaviatura yordamida belgilanadi (ajratib olinadi)",
                                ["Kompyuter qayta o‘chirib yoqiladi", "Yangi bo‘sh hujjat ochiladi", "Printer ulanadi"],
                                "6–12-betlarga ko‘ra, dastur qaysi matnni o‘zgartirishni bilishi uchun avval u belgilanishi shart.",
                            ),
                            q(
                                "Matn terishda tinish belgilari va probel (bo‘sh joy) qanday qo‘yiladi?",
                                "Nuqta yoki vergul oldingi so‘zga yopishib yoziladi va undan keyin bitta probel qo‘yiladi",
                                ["Har bir harf orasiga probel qo‘yiladi", "Nuqtadan oldin uchta probel, keyin probelsiz yoziladi", "Gapda umuman probel ishlatilmaydi"],
                                "Elektron matn terish me’yoriga ko‘ra, tinish belgisi so‘zdan keyin darhol qo‘yilib, keyingi so‘zdan probel bilan ajratiladi.",
                            ),
                            q(
                                "Bexosdan o‘chirib yuborilgan jumlani bir zumda qayta tiklash (oxirgi amalni bekor qilish) uchun qaysi buyruq ishlatiladi?",
                                "«Bekor qilish» (Undo / Ctrl + Z)",
                                ["«Chop etish» (Print / Ctrl + P)", "«Yopish» (Alt + F4)", "«O‘chirish» (Delete)"],
                                "Undo (Ctrl + Z) buyrug‘i oxirgi bajarilgan xato amalni ortga qaytaradi.",
                            ),
                        ],
                    },
                    {
                        "title": "Hujjatlarni nomlash, saqlash, qayta ochish va tekshirish",
                        "summary": "Save va Save As farqi, tushunarli fayl nomi tanlash hamda imlo tekshiruvi.",
                        "book_page": "17–23-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Yaratilgan hujjat kompyuter o‘chirilganda yo‘qolib ketmasligi uchun uni xotira qurilmasiga mazmuniga mos, tushunarli nom bilan saqlash kerak (masalan, «123.docx» emas, balki «Maktab_gazetasi_maqola.docx» — 6, 18-betlar).",
                            "Hujjatni birinchi marta saqlashda yoki uning nusxasini yangi nom va boshqa papkaga saqlashda «Boshqa nom bilan saqlash» (Save As) buyrug‘idan, mavjud fayldagi yangi o‘zgarishlarni ustiga saqlab borishda esa «Saqlash» (Save) ikonkasidan foydalaniladi.",
                            "Yakuniy topshirish yoki printerda chop etishdan oldin matndagi imlo xatolarini ham avtomatik imlo tekshirgich (qizil to‘lqinli chiziq), ham diqqat bilan qayta o‘qib chiqish (proofreading) orqali tekshirish shart, chunki kompyuter paronim yoki ma’no xatosini sezmasligi mumkin!",
                        ],
                        "key_rules": [
                            "Fayl nomi hujjat mazmunini aniq aks ettirishi kerak, shunda uni keyin qayta topish oson bo‘ladi.",
                            "Save As — hujjatni yangi nom yoki yangi joyga saqlash; Save — joriy fayldagi o‘zgarishlarni saqlash.",
                            "Avtomatik imlo tekshiruvi bilan birga inson ko‘zi bilan o‘qib tekshirish (proofreading) ham zarur.",
                        ],
                        "examples": [
                            {"title": "To‘g‘ri nomlash", "text": "«5A_sinf_Aziza_tabiat_haqida_hisobot.docx» — tartibli va tushunarli fayl nomi."},
                            {"title": "Qizil to‘lqinli chiziq", "text": "Word imlo lug‘atida topilmagan yoki xato yozilgan so‘z ostiga qizil to‘lqinli chiziq chizib ogohlantiradi."},
                        ],
                        "quiz": [
                            q(
                                "Saqlangan hujjatning asl nusxasini saqlab qolgan holda, uni yangi nom bilan alohida fayl sifatida saqlash uchun qaysi buyruq tanlanadi?",
                                "«Boshqa nom bilan saqlash» (Save As)",
                                ["«Chop etish» (Print)", "«Nusxa olish» (Copy)", "«Yopish» (Shut down)"],
                                "«Save As» joriy hujjatning yangi nomli mustaqil nusxasini yaratib saqlaydi.",
                            ),
                            q(
                                "Nima uchun matnni faqat kompyuterning avtomatik imlo tekshirgichiga ishonib qoldirmasdan, o‘zimiz ham o‘qib tekshirishimiz kerak (6, 21-betlar)?",
                                "Chunki to‘g‘ri yozilgan, ammo gap mazmuniga mos bo‘lmagan boshqa so‘zni (masalan, «asr» o‘rniga «asir») dastur xato deb sezmasligi mumkin",
                                ["Chunki kompyuter faqat raqamlarni ko‘radi", "Chunki imlo tekshirgich matnni o‘chirib yuboradi", "Chunki ekranda harflar ko‘rinmaydi"],
                                "Imlo tekshirgich so‘z shaklini tekshiradi, gapdagi mantiqiy va uslubiy moslikni esa muallif o‘qib tekshiradi.",
                            ),
                            q(
                                "Maktab gazetasi uchun yozilgan maqolani saqlashda qaysi fayl nomi eng maqsadga muvofiq?",
                                "Maktab_gazetasi_ekologiya_maqolasi.docx",
                                ["asdfgh.docx", "Hujjat1.docx", "000.docx"],
                                "Mazmunli nomlangan faylni oylar o‘tib ham kerakli papkadan bir zumda topish mumkin.",
                            ),
                        ],
                    },
                    {
                        "title": "Tasvirlar bilan ishlash: Microsoft Paint grafik muharriri",
                        "summary": "Grafik uskunalar, yopiq konturni bo‘yash, nusxalash, burish va Masshtab (Zoom) uskunasi.",
                        "book_page": "24–42-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Microsoft Paint — kompyuterda rasm chizish va tayyor tasvirlarni tahrirlash uchun mo‘ljallangan rastrli grafik muharrirdir (24-bet). Unda Qalam, Mo‘yqalam, To‘g‘ri chiziq, Egri chiziq, Oval, Ko‘pburchak, O‘chirg‘ich va Matn uskunalari mavjud.",
                            "«Bo‘yoq quyish» (Fill with color — chelakcha) uskunasidan foydalanganda juda muhim qoida bor: bo‘yalayotgan shakl chegarasi (konturi) to‘liq yopiq bo‘lishi shart! Agar konturda mitti tirqish qolib ketsa, bo‘yoq butun ish maydoniga toshib ketadi.",
                            "Mayda detallarni aniq chizish va tahrirlash uchun tasvirni yaqinlashtiruvchi Zoom (Masshtab — lupa) uskunasidan (175-bet), bir xil elementlarni (masalan, daraxt yoki derazalarni) ko‘paytirish uchun esa Belgilash (Select) -> Nusxalash -> Joylashtirish va Burish (Rotate/Flip) amallaridan foydalaniladi.",
                        ],
                        "key_rules": [
                            "«Bo‘yoq quyish» (chelakcha) uskunasi faqat YOPiQ sohani bo‘yaydi; tirqish bo‘lsa bo‘yoq tashqariga tarqalib ketadi.",
                            "Shift tugmasini bosib turib Oval tortilsa — ideal doira, To‘rtburchak tortilsa — ideal kvadrat, Chiziq tortilsa — tekis to‘g‘ri chiziq chiziladi.",
                            "Zoom uskunasi — tasvir masshtabini kattalashtirish va kichraytirish uskunasi (175-bet).",
                        ],
                        "examples": [
                            {"title": "Takroriy obyektlar (32-bet)", "text": "Bitta chiroyli yulduzcha chizib, «Shaffof belgilash» (Transparent selection) bilan nusxalab tungi osmon tasvirini tez yaratamiz."},
                            {"title": "Fayl turlari", "text": "Tasvirlar odatda .png, .jpg (.jpeg) yoki .bmp formatlarida saqlanadi."},
                        ],
                        "quiz": [
                            q(
                                "Paint dasturida «Bo‘yoq quyish» (chelakcha) uskunasi bosilganda bo‘yoq shakl ichidagina qolmay, butun oq sahifaga yoyilib ketsa, bunga sabab nima?",
                                "Shaklning chegara chizig‘i (konturi) to‘liq yopilmay, kichik ochiq tirqish qolib ketgan",
                                ["Kompyuter xotirasi to‘lib qolgan", "Sichqoncha buzilgan", "Noto‘g‘ri rang tanlangan"],
                                "Konturda ochiq joy bo‘lsa, bo‘yoq o‘sha tirqish orqali tashqi fonga ham o‘tib ketadi; Zoom bilan tirqishni yopish kerak.",
                            ),
                            q(
                                "Tasvirning juda mayda detallarini aniq tahrirlash uchun uning masshtabini kattalashtiruvchi va kichraytiruvchi uskuna nima deb ataladi (175-bet)?",
                                "Zoom (Masshtab / Lupa) uskunasi",
                                ["O‘chirg‘ich uskunasi", "Qirqish uskunasi", "Matn uskunasi"],
                                "175-betdagi glossariyga ko‘ra, Zoom uskunasi tasvir masshtabini kattalashtirish va kichraytirish uchun xizmat qiladi.",
                            ),
                            q(
                                "Paintda ko‘chirib qo‘yilayotgan rasm bo‘lagining oq orqa foni asosiy manzarani to‘sib qo‘ymasligi uchun qaysi rejim yoqiladi?",
                                "«Shaffof belgilash» (Transparent selection)",
                                ["«Rasmni o‘chirish»", "«Oq-qora rejim»", "«Sahifani aylantirish»"],
                                "Shaffof belgilash rejimi ko‘chirilayotgan obyekt atrofidagi fon rangini ko‘rinmas qiladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-modul bo‘yicha Oraliq nazorat testi: Matn va tasvirlar",
                "midterm_description": "Microsoft Word va Paint dasturlarida ishlash ko‘nikmalari bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        " Paint muhitida «Shift» tugmasini bosib turgan holda «To‘g‘ri to‘rtburchak» va «Oval» uskunasi tortilsa qanday shakllar chiziladi?",
                        "Teng tomonli kvadrat va mukammal doira",
                        ["Uchburchak va yulduzcha", "Egri chiziq va nuqta", "Matn darchasi"],
                        "Shift tugmasi proporsiyani teng ushlab, kvadrat hamda doira chizishni ta’minlaydi.",
                    ),
                    q(
                        "Kompyuterni elektr tarmog‘idan o‘chirishga tayyorlash uchun barcha dasturlarni to‘g‘ri yopib yakunlash jarayoni glossariyda (174-bet) qanday nomlangan?",
                        "Yopish / Ishni yakunlash (Shut down)",
                        ["Yuklab olish (Download)", "Yangilash (Update)", "Kattalashtirish (Zoom)"],
                        "174-betga ko‘ra, Shut down — barcha dasturlarni yopib kompyuter quvvatini xavfsiz o‘chirish jarayoni.",
                    ),
                    q(
                        "Faylni siqishda barcha dastlabki ma’lumot va sifatni hech bir yo‘qotishsiz to‘liq saqlab qoluvchi usul qanday ataladi (174-bet)?",
                        "Yo‘qotishlarsiz siqish (Lossless)",
                        ["Yo‘qotishli siqish (Lossy)", "Zararli kod", "Xato (Error)"],
                        "174-betdagi glossariyda Lossless — barcha dastlabki ma’lumotni tiklashga imkon beruvchi yo‘qotishlarsiz siqish deb izohlangan.",
                    ),
                    q(
                        "Word hujjatida kursordan CHAPDAGI harfni bittadan o‘chiruvchi klaviatura tugmasi qaysi?",
                        "Backspace",
                        ["Caps Lock", "Shift", "Tab"],
                        "Backspace kursordan chapdagi belgini, Delete esa kursordan o‘ngdagi belgini o‘chiradi.",
                    ),
                ],
            },
            {
                "title": "2-modul. Diagrammalar va elektron jadvallar bilan ishlash",
                "description": "Ma’lumotlar jadvallari, x va y o‘qlari, ustunli, chiziqli va doiraviy diagrammalar yaratish hamda xulosa chiqarish.",
                "page_range": "43–72-betlar",
                "lessons": [
                    {
                        "title": "Jadval ma’lumotlari va diagramma turlari",
                        "summary": "Elektron jadval kataklari, ustunli, chiziqli va doiraviy diagrammalarni maqsadga qarab tanlash.",
                        "book_page": "43–53-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Raqamli ma’lumotlarni qator va ustunlardan iborat elektron jadvalda (masalan, Microsoft Excel) saqlash hisob-kitoblarni tezlashtiradi, ularni diagramma ko‘rinishiga o‘tkazish esa qonuniyat va farqlarni bir qarashda tushunish imkonini beradi (43-bet).",
                            "Har bir diagramma turining o‘z vazifasi bor: 1) Ustunli diagramma (Bar/Column chart) — turli toifalar miqdorini o‘zaro solishtirish uchun (masalan, sinflar yig‘gan kitoblar soni); 2) Chiziqli diagramma (Line graph) — ko‘rsatkichning vaqt davomida qanday o‘zgarganini ko‘rsatish uchun (harorat o‘zgarishi); 3) Doiraviy diagramma (Pie chart) — butunning qismlari (ulushlar va foizlar)ni ko‘rsatish uchun.",
                            "Jadvaldagi son o‘zgartirilsa, unga bog‘langan elektron diagramma ham avtomatik ravishda yangilanadi!",
                        ],
                        "key_rules": [
                            "Ustunli diagramma — miqdorlarni taqqoslash; Chiziqli diagramma — vaqt bo‘yicha o‘zgarish; Doiraviy diagramma — butunning ulushlari.",
                            "Elektron jadvalda katak manzili ustun harfi va satr raqamidan tuziladi (masalan: A1, B5, C10).",
                            "«What-If» tahlili — jadvaldagi qiymatlarni o‘zgartirib, kutiladigan natijani oldindan bashorat qilish (173-bet).",
                        ],
                        "examples": [
                            {"title": "To‘g‘ri turni tanlash (48-bet)", "text": "Oila byudjetining necha foizi oziq-ovqat, transport va ta’limga ketishini ko‘rsatish uchun — Doiraviy diagramma."},
                            {"title": "Harorat kuzatuvi", "text": "Soat 08:00 dan 20:00 gacha harorat ko‘tarilib-pasayishini tasvirlash uchun — Chiziqli diagramma."},
                        ],
                        "quiz": [
                            q(
                                "Sinf o‘quvchilarining sevimli fanlari butun sinfning qanday ULUSHINI (foizini) tashkil etishini ko‘rsatish uchun qaysi diagramma turi eng qulay?",
                                "Doiraviy diagramma (Pie chart)",
                                ["Matn muharriri", "Qidiruv satri", "Ovoz yozgich"],
                                "Butunning tarkibiy qismlari va foiz ulushlarini ko‘rsatish uchun doiraviy diagramma ishlatiladi.",
                            ),
                            q(
                                "Elektron jadvalda ma’lumotlar qiymatini o‘zgartirib, ehtimoliy natijalarni bashorat va tahlil qilish usuli glossariyda (173-bet) qanday ataladi?",
                                "«What-If» tahlili",
                                ["Wi-Fi tarmog‘i", "Zoom uskunasi", "Xatni birlashtirish"],
                                "173-betga ko‘ra, «What-If» tahlili jadvaldagi qiymatlarni o‘zgartirib natijalarni bashorat qilish imkonini beradi.",
                            ),
                            q(
                                "Elektron jadvalda «B» ustuni va «4»-satr kesishmasidagi katak manzili qanday yoziladi?",
                                "B4",
                                ["4B", "BB4", "B-4-A"],
                                "Katak manzilida avval ustun lotin harfi, keyin satr tartib raqami yoziladi: B4.",
                            ),
                        ],
                    },
                    {
                        "title": "x va y o‘qlari asosida diagramma yaratish va bezash",
                        "summary": "Gorizontal (x) va vertikal (y) o‘qlar, sarlavha va o‘q nomlarini to‘g‘ri belgilash.",
                        "book_page": "54–63 va 173–174-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Ustunli va chiziqli diagrammalar ikki asosiy o‘qqa tayanadi (173–174-betlar): gorizontal (chapdan o‘ngga yo‘nalgan) chiziq — x o‘qi bo‘lib, odatda toifalar yoki vaqt birliklari joylashtiriladi; vertikal (pastdan tepaga yo‘nalgan) chiziq — y o‘qi bo‘lib, unda sonli o‘lchov shkalasi joylashadi.",
                            "Diagramma har qanday o‘quvchiga tushunarli bo‘lishi uchun unda 3 ta muhim yozuv bo‘lishi shart: 1) Diagrammaning aniq sarlavhasi; 2) x va y o‘qlarining nomlari (o‘lchov birligi bilan, masalan «Masofa (km)», «Harorat (°C)»); 3) Bir nechta qator bo‘lsa, ranglar izohi — legenda (shartli belgilar).",
                            "Diagramma yaratishda jadvalning faqat kerakli ma’lumotli kataklari belgilanib, «Insert -> Chart» (Qo‘yish -> Diagramma) menyusidan mos shakl tanlanadi.",
                        ],
                        "key_rules": [
                            "x o‘qi — diagrammada gorizontal (chapdan o‘ngga) o‘tuvchi chiziq (173-bet).",
                            "y o‘qi — diagrammada vertikal (pastdan tepaga) o‘tadigan chiziq (174-bet).",
                            "Har bir to‘g‘ri tuzilgan diagrammada sarlavha va o‘qlar nomi aniq ko‘rsatilishi shart.",
                        ],
                        "examples": [
                            {"title": "O‘qlarni nomlash (58-bet)", "text": "«O‘simlikning o‘sishi» grafigida: x o‘qi — «Haftalar», y o‘qi — «Balandlik (cm)»."},
                            {"title": "Legenda vazifasi", "text": "Ko‘k ustun — 5-«A» sinf, yashil ustun — 5-«B» sinf natijasini ko‘rsatishi legendada izohlanadi."},
                        ],
                        "quiz": [
                            q(
                                "Diagrammada chapdan o‘ngga gorizontal yo‘nalgan o‘q va pastdan tepaga vertikal yo‘nalgan o‘q qanday nomlanadi (173–174-betlar)?",
                                "Gorizontal chiziq — x o‘qi, vertikal chiziq — y o‘qi",
                                ["Gorizontal chiziq — y o‘qi, vertikal chiziq — x o‘qi", "Ikkalasi ham z o‘qi", "Gorizontal chiziq — qator, vertikal chiziq — fayl"],
                                "173–174-betlardagi glossariyga ko‘ra, x o‘qi gorizontal, y o‘qi esa vertikal o‘tadigan chiziqdir.",
                            ),
                            q(
                                "Yaratilgan diagrammani boshqa odam ko‘rganda qaysi raqam nimani bildirishini tushunishi uchun diagrammada nimalar bo‘lishi shart?",
                                "Diagramma sarlavhasi, o‘qlar nomi (birliklari bilan) va shartli belgilar izohi (legenda)",
                                ["Faqat rangsiz bo‘sh kataklar", "Faqat fayl hajmi", "Musiqiy ovoz effekti"],
                                "Sarlavha va o‘q yorliqlari bo‘lmasa, diagrammadagi ustunlar qaysi miqdor va birlikka oidligini bilib bo‘lmaydi.",
                            ),
                            q(
                                "Jadvaldagi raqamli qiymat tahrirlab o‘zgartirilsa, elektron jadvalda tuzilgan diagrammada nima yuz beradi?",
                                "Diagramma yangi qiymatga mos ravishda avtomatik yangilanadi",
                                ["Diagramma butunlay o‘chib ketadi", "Kompyuter xato berib yopiladi", "Diagrammani qog‘ozda qayta chizishga to‘g‘ri keladi"],
                                "Elektron jadval diagrammasi manba kataklarga dinamik bog‘langan bo‘lib, son o‘zgarishi bilan darhol yangilanadi.",
                            ),
                        ],
                    },
                    {
                        "title": "Diagrammalarni tahlil qilish va ma’lumotlardan xulosa chiqarish",
                        "summary": "Diagramma savollariga javob topish, tendensiyani aniqlash va asosli xulosa (Conclusion) berish.",
                        "book_page": "64–72 va 174-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Diagramma qurishdan asosiy maqsad — ma’lumotlardan foydalanib to‘g‘ri qaror yoki asosli xulosa (Conclusion — 174-bet) chiqarishdir.",
                            "Tahlil jarayonida biz eng yuqori (maksimum) va eng past (minimum) ko‘rsatkichlarni, o‘sish yoki pasayish tamoyilini (trendni) hamda ikki davr orasidagi farqni aniqlaymiz.",
                            "Masalan, maktab oshxonasida hafta davomida sotilgan mevalar diagrammasini tahlil qilib, o‘quvchilar eng ko‘p olma va bananni tanlashini, shu bois keyingi haftada aynan shu mevalardan ko‘proq keltirish kerakligi haqida amaliy xulosa chiqaramiz.",
                        ],
                        "key_rules": [
                            "Xulosa (Conclusion) — to‘plangan va tasvirlangan ma’lumotlar asosida qabul qilingan asosli qaror yoki bayonot (174-bet).",
                            "Shkala qadamiga e’tibor bering: o‘q 0 dan boshlanganmi va har chiziq 2, 5, 10 yoki 100 birlikka tengmi!",
                            "Doiraviy diagrammada barcha sektorlar yig‘indisi 100% (1 butun doira = 360°) ni tashkil etadi.",
                        ],
                        "examples": [
                            {"title": "Doiraviy ulush hisobi", "text": "Doiraning yarmi (50%) bo‘yalgan bo‘lsa va jami 40 nafar o‘quvchi qatnashgan bo‘lsa, bu sektorga 20 nafar o‘quvchi mos keladi."},
                            {"title": "Xulosa yozish (70-bet)", "text": "May–iyul oylarida chiziq muntazam yuqoriga ko‘tarilgan — demak, suv sarfi yozgi issiq kunlarda ortgan."},
                        ],
                        "quiz": [
                            q(
                                "To‘plangan ma’lumotlar va diagramma tahlilidan foydalanib qabul qilingan yakuniy qaror yoki bayonot glossariyda (174-bet) nima deb ataladi?",
                                "Xulosa (Conclusion)",
                                ["Yozuv (Record)", "Xato (Error)", "Zaxira (Backup)"],
                                "174-betga ko‘ra, Xulosa (Conclusion) — ma’lumotlardan foydalanib qabul qilingan qaror yoki bayonot.",
                            ),
                            q(
                                "Doiraviy diagrammada 60 nafar o‘quvchining transport turlari tasvirlangan: chorak doira (25%) velosipedga to‘g‘ri kelsa, necha nafar o‘quvchi velosipedda keladi?",
                                "15 nafar",
                                ["25 nafar", "30 nafar", "20 nafar"],
                                "Chorak doira = 1/4 qism (25%). 60 : 4 = 15 nafar o‘quvchi.",
                            ),
                            q(
                                "Chiziqli grafik chapdan o‘ngga qarab muntazam pastga qiyalab tushib borayotgan bo‘lsa, bu nimani bildiradi?",
                                "Kuzatilayotgan ko‘rsatkich vaqt o‘tishi bilan kamayib borayotganini",
                                ["Ko‘rsatkich tez o‘sib borayotganini", "Ko‘rsatkich umuman o‘zgarmaganini", "Jadval bo‘sh ekanini"],
                                "Chiziqli grafikning pastga tushishi vaqt o‘tishi bilan miqdor pasayganini ko‘rsatadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-modul bo‘yicha Oraliq nazorat testi: Diagrammalar",
                "midterm_description": "Jadval, diagramma turlari, x va y o‘qlari hamda ma’lumotlar tahlili bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Doiraviy diagrammaning barcha bo‘laklari (sektorlari) foizda qo‘shilganda necha foizga teng bo‘ladi?",
                        "100%",
                        ["50%", "360%", "10%"],
                        "To‘liq doira butun ma’lumotlar to‘plamini, ya’ni 100% ni ifodalaydi.",
                    ),
                    q(
                        "Elektron jadvalda sarf qilinuvchi mablag‘ va chiqimlar miqdori glossariyda (173-bet) qaysi atama bilan berilgan?",
                        "Xarajatlar (Costs)",
                        ["Yuklash (Load)", "Zanjir (Chaining)", "Yopish tegi"],
                        "173-betga ko‘ra, Xarajatlar (Costs) — sarf qilinuvchi miqdor, mablag‘.",
                    ),
                    q(
                        "5 ta viloyatda yetishtirilgan paxta hosili miqdorini bir yil uchun yonma-yon solishtirishda qaysi diagramma eng qulay?",
                        "Ustunli diagramma",
                        ["Faqat bitta nuqta", "Elektron pochta", "Paint o‘chirg‘ichi"],
                        "Turli hududlar yoki obyektlar ko‘rsatkichini o‘zaro taqqoslash uchun ustunli diagramma eng qulaydir.",
                    ),
                    q(
                        "y o‘qidagi shkala 0, 20, 40, 60, 80 ko‘rinishida belgilangan. 60 va 80 chiziqlari qoq o‘rtasiga yetgan ustun qanday qiymatni bildiradi?",
                        "70",
                        ["65", "75", "140"],
                        "60 va 80 orasining qoq yarmi: (60 + 80) : 2 = 70.",
                    ),
                ],
            },
            {
                "title": "3-modul. Dasturlash asoslari va ssenariylar",
                "description": "Algoritm tuzish, Scratchda harakat va burilish burchaklari, sikllar hamda dasturdagi xatolarni tuzatish.",
                "page_range": "73–89-betlar",
                "lessons": [
                    {
                        "title": "Algoritm va ko‘rsatmalar zanjirini tuzish",
                        "summary": "Tartib (ketma-ketlik), ko‘rsatmalarni zanjir kabi ulash va ssenariy asosida algoritm yaratish.",
                        "book_page": "5 va 73–78-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "5-betdagi kirish va 4-modul maqsadlariga ko‘ra, dasturlashning birinchi qadami — masalani yechish uchun aniq ko‘rsatmalar ketma-ketligini (algoritmni) yaratish, ikkinchi qadami esa shu ketma-ketlik asosida dastur tuzishdir.",
                            "Glossariyda «Tartib» — predmet yoki amallarning joylashish ketma-ketligi (5-bet), «Zanjir» (Chaining — 174-bet) esa ko‘rsatmalarni bir-biriga ulab birlashtirish deb ta’riflanadi.",
                            "«Qasrdan qochish» yoki labirintdan chiqish kabi ssenariylarda (5, 76-betlar) qahramon to‘siqlarga urilmasdan marraga yetib borishi uchun har bir oldinga yurish masofasi va burilish yo‘nalishi oldindan rejalashtiriladi.",
                        ],
                        "key_rules": [
                            "Tartib — ko‘rsatmalarning bajarilish ketma-ketligi; Zanjir (Chaining) — ko‘rsatmalarni ketma-ket birlashtirish (174-bet).",
                            "Dastur kompyuter tushunadigan tilda yozilgan algoritmdir.",
                            "Labirint masalalarida buyruqlar qahramonning o‘zi qarab turgan yo‘nalishga nisbatan (oldinga, o‘ngga, chapga) beriladi.",
                        ],
                        "examples": [
                            {"title": "«Qasrdan qochish» ssenariysi (5, 77-betlar)", "text": "Yo‘lak bo‘ylab 100 qadam yur -> chapga 90° buril -> eshikkacha 60 qadam yur."},
                            {"title": "Qalam (Pen) kengaytmasi", "text": "Scratchda «Qalamni tushirish» (Pen down) buyrug‘i berilsa, Sprayt yurgan yo‘lida chiziq qoldirib shakl chizadi."},
                        ],
                        "quiz": [
                            q(
                                "Dasturlashda bir nechta ko‘rsatma bloklarini bir-biriga ketma-ket ulab birlashtirish glossariyda (174-bet) qanday ataladi?",
                                "Zanjir (Chaining)",
                                ["Zaxira nusxasi (Backup)", "Yuklab olish (Download)", "Xakerlik"],
                                "174-betga ko‘ra, Zanjir (Chaining) — ko‘rsatmalarni birlashtirishdir.",
                            ),
                            q(
                                "Scratchda Sprayt harakatlanganda o‘z ortidan chiziq qoldirib geometrik shakl chizishi uchun qaysi buyruq bloki ishlatiladi?",
                                "«Qalamni tushirish» (Pen down)",
                                ["«Ovozni o‘chirish»", "«Fonni almashtirish»", "«Yashirinish»"],
                                "Pen (Qalam) kengaytmasidagi «Qalamni tushirish» bloki Sprayt traektoriyasini sahnada chizib boradi.",
                            ),
                            q(
                                "5-betdagi «Bilasizmi?» ruknida dasturlashda aniq shakl chizish va yo‘nalishni o‘zgartirish uchun matematika fanidagi qaysi tushunchani bilish muhimligi ta’kidlangan?",
                                "Burchaklar haqida bilish (gradus o‘lchovi)",
                                ["Faqat Rim raqamlarini bilish", "Faqat og‘irlik birliklarini bilish", "Suyuqlik litrini bilish"],
                                "5-betda: «Burchaklar haqida bilish muhim, shuning uchun burchaklar matematika fanida ham o‘rganiladi» deb yozilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Scratchda burilish burchaklari va takrorlash bloklari",
                        "summary": "90°, 120°, 60° burilish burchaklari yordamida muntazam ko‘pburchaklar chizish va sikllar.",
                        "book_page": "79–85-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Scratchda Spraytni burishda tashqi burilish burchagi graduslarda (°) kiritiladi. To‘liq aylanish 360° ga teng! Shu sababli muntazam n-burchak chizish uchun Sprayt n marta «oldinga yur va (360° : n) gradusga buril» amalini takrorlaydi.",
                            "Masalan: kvadrat (4 tomon) uchun 360° : 4 = 90° dan 4 marta; muntazam uchburchak (3 tomon) uchun 360° : 3 = 120° dan 3 marta (60° emas, chunki Sprayt tashqi burchakka buriladi!); muntazam beshburchak uchun 360° : 5 = 72° dan 5 marta; oltiburchak uchun 360° : 6 = 60° dan 6 marta!",
                            "«Takrorlash (Repeat N)» bloki bir xil ko‘rsatmalarni qayta-qayta yozishdan xalos qiladi, ichma-ich sikllar esa chiroyli geometrik naqsh va gullar chizish imkonini beradi.",
                        ],
                        "key_rules": [
                            "To‘liq aylanish burchagi 360° ga teng.",
                            "Muntazam n-burchak chizish formulasi: «n marta takrorla: [a qadam yur, (360 : n)° ga buril]».",
                            "Teng tomonli uchburchak chizishda burilish burchagi 120°; kvadratda 90°; oltiburchakda 60° bo‘ladi.",
                        ],
                        "examples": [
                            {"title": "Teng tomonli uchburchak skripti (81-bet)", "text": "Qalamni tushir -> 3 marta takrorla: [100 qadam yur, 120° o‘ngga buril]."},
                            {"title": "Naqsh (ornament) chizish", "text": "«10 marta takrorla: [kvadrat chizish sikli, 36° buril]» (10 × 36° = 360°)."},
                        ],
                        "quiz": [
                            q(
                                "Scratchda Sprayt yopiq TENG TOMONLI UCHBURCHAK chizishi uchun «3 marta takrorla: [100 qadam yur, X gradusga buril]» blokida X nechaga teng bo‘lishi kerak?",
                                "120°",
                                ["60°", "90°", "180°"],
                                "Yopiq ko‘pburchakda tashqi burilishlar yig‘indisi 360° bo‘ladi: 360° : 3 = 120°.",
                            ),
                            q(
                                "Muntazam beshburchak chizish uchun «5 marta takrorla» sikli ichida necha gradusga burilish buyrug‘i beriladi?",
                                "72°",
                                ["60°", "90°", "50°"],
                                "360° : 5 = 72°.",
                            ),
                            q(
                                "Sprayt «8 marta takrorla: [50 qadam yur, 45° o‘ngga buril]» skriptini bajarsa qanday yopiq shakl chiziladi?",
                                "Muntazam sakkizburchak",
                                ["Kvadrat", "Uchburchak", "To‘g‘ri chiziq"],
                                "8 × 45° = 360° to‘liq aylanish bo‘lib, 8 ta teng tomondan iborat muntazam sakkizburchak hosil bo‘ladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Dasturni sinash va xatolarni (Error / Bug) bartaraf etish",
                        "summary": "Dasturdagi mantiqiy xatolarni aniqlash, sinovdan o‘tkazish va dasturni takomillashtirish.",
                        "book_page": "86–89 va 173–174-betlar",
                        "estimated_minutes": 17,
                        "paragraphs": [
                            "Muayyan jarayonda paydo bo‘lgan muammo yoki dasturning kutilganidek ishlamasligi glossariyda Xato (Error — 173-bet) deb ataladi. Masalan, kvadrat chizishda 90° o‘rniga 80° yozib qo‘yilsa, shakl oxiri tutashmay ochiq qolib ketadi.",
                            "Dasturni sinash va xatosini topishda skript natijasi kutilgan namuna bilan solishtiriladi, qaysi blok noto‘g‘ri parametrga egaligi aniqlanib tuzatiladi.",
                            "Mavjud dasturga yangi imkoniyatlar qo‘shib kengaytirish Yangilash (Update — 174-bet), dastur yoki kompyuter qurilmasining yanada mukammal yangi versiyasini o‘rnatish esa Yaxshilash (Upgrade — 174-bet) deyiladi.",
                        ],
                        "key_rules": [
                            "Xato (Error) — dasturda paydo bo‘lgan muammo yoki noto‘g‘ri ko‘rsatma natijasi (173-bet).",
                            "Yangilash (Update) — mavjud dasturiy ta’minot imkoniyatlarini kengaytirish va yangilash (174-bet).",
                            "Yaxshilash (Upgrade) — dasturiy ta’minotning yangi versiyasini yoki kuchliroq kompyuter qurilmasini o‘rnatish.",
                        ],
                        "examples": [
                            {"title": "Xatoni topish (87-bet)", "text": "Oltiburchak tutashmay qolsa: «5 marta takrorla [60°]» dagi takrorlash soni 5 dan 6 ga tuzatiladi."},
                            {"title": "Yakunlash (Closure)", "text": "Loyiha barcha testlardan muvaffaqiyatli o‘tgach saqlanadi va yakunlanadi."},
                        ],
                        "quiz": [
                            q(
                                "O‘quvchi muntazam oltiburchak chizish uchun «5 marta takrorla: [70 qadam yur, 60° buril]» deb yozdi va shaklning bitta tomoni chizilmay ochiq qoldi. Xatoni qanday tuzatish kerak?",
                                "Takrorlashlar sonini «5 marta» o‘rniga «6 marta» qilish kerak",
                                ["60° burchakni 0° ga o‘zgartirish kerak", "70 qadamni 0 qadam qilish kerak", "Qalamni ko‘tarib qo‘yish kerak"],
                                "Oltiburchakda 6 ta tomon bor (6 × 60° = 360°), 5 marta takrorlanganda 6-tomon chizilmay qoladi.",
                            ),
                            q(
                                "Mavjud dasturiy ta’minotga yangi imkoniyatlar qo‘shish bilan qurilmaning yangi kuchliroq versiyasini o‘rnatish glossariyda (174-bet) qanday nomlanadi?",
                                "Yangilash (Update) va Yaxshilash (Upgrade)",
                                ["Yopish (Shut down) va Yuklash (Load)", "Xato (Error) va Zanjir (Chaining)", "Zoom va Lossy"],
                                "174-betdagi glossariyga ko‘ra, Update — yangilash/imkoniyat qo‘shish, Upgrade — yangi versiya yoki yaxshiroq qurilma o‘rnatish.",
                            ),
                            q(
                                "Foydalanuvchidan javob kiritishni yoki reaksiya bildirishni so‘raydigan savol yoxud so‘rov darchasi glossariyda (174-bet) qanday ataladi?",
                                "Yordamchi savol (Prompt)",
                                ["Zaxira xotira", "Yulduz topologiyasi", "Widow qatori"],
                                "174-betga ko‘ra, Prompt (Yordamchi savol) — foydalanuvchi javobini talab qiluvchi savol yoki so‘rov.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-modul bo‘yicha Oraliq nazorat testi: Dasturlash",
                "midterm_description": "Algoritm, burilish burchaklari, sikllar va xatolarni tuzatish bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Sprayt «4 marta takrorla: [80 qadam yur, 90° o‘ngga buril]» skriptini bajarganda u jami qancha masofa (perimetr) bosib o‘tadi?",
                        "320 qadam",
                        ["80 qadam", "360 qadam", "170 qadam"],
                        "Kvadratning 4 ta tomoni 80 qadamdan: 4 × 80 = 320 qadam.",
                    ),
                    q(
                        "Muntazam o‘nburchak (10 tomonli ko‘pburchak) chizish uchun har qadamda necha gradusga burilish kerak?",
                        "36°",
                        ["10°", "60°", "45°"],
                        "360° : 10 = 36°.",
                    ),
                    q(
                        "Agar Sprayt oldingi chizgan chizig‘ini yangi loyiha boshida tozalab tashlashi kerak bo‘lsa, Qalam bo‘limidagi qaysi buyruq skript boshiga qo‘yiladi?",
                        "«Hammasini o‘chirish» (Erase all / Clear)",
                        ["«Qalam rangini o‘zgartirish»", "«10 soniya kutish»", "«Ovoz chiqarish»"],
                        "«Hammasini o‘chirish» (Erase all) bloki sahnadagi oldingi chiziqlarni tozalaydi.",
                    ),
                    q(
                        "Kompyuterga zarar yetkazish uchun ataylab yozilgan dastur kodi glossariyda (174-bet) nima deb ataladi?",
                        "Zararli kod (Malicious code)",
                        ["Foydali skript", "Yopish tegi", "Xulosa"],
                        "174-betga ko‘ra, Zararli kod — kompyuterga zarar yetkazish uchun mo‘ljallangan kod.",
                    ),
                ],
            },
            {
                "title": "4-modul. Qidirish tizimlari, elektron pochta va raqamli xavfsizlik",
                "description": "WWW va qidiruv tizimlarida kalit so‘zlar bilan ishlash, elektron pochta (Gmail) odobi va kiberxavfsizlik.",
                "page_range": "90–175-betlar",
                "lessons": [
                    {
                        "title": "Qidirish tizimlarida samarali ishlash va kalit so‘zlar",
                        "summary": "WWW, veb-brauzer, qidirish tizimlari, aniq kalit so‘zlar tanlash va manba ishonchliligini tekshirish.",
                        "book_page": "90–105 va 173-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "WWW (World Wide Web — Butunjahon o‘rgimchak to‘ri) internet orqali kirish mumkin bo‘lgan veb-sahifalar va veb-saytlar to‘plamidir (173-bet). Veb-saytlarni ochish (Yuklash / Load) uchun Google Chrome, Safari, Edge, Firefox kabi veb-brauzer dasturlaridan foydalaniladi.",
                            "Milliardlab sahifalar orasidan kerakli axborotni topishda Google, Bing kabi qidirish tizimlari (Search engines) yordam beradi (90-bet). 101-betdagi «Mening mamlakatim» tadqiqot ssenariysida ko‘rsatilganidek, juda umumiy so‘z («Osiyo») kiritilsa keraksiz natijalar ko‘payib ketadi; aniq kalit so‘zlar («O‘zbekiston iqlimi va aholisi») kiritilsa kerakli ma’lumot birinchi qatorlarda chiqadi!",
                            "Internetdagi har bir ma’lumot ham to‘g‘ri bo‘lavermaydi (masalan, Wikipedia ko‘pchilik tomonidan tahrirlanadigan ochiq ensiklopediya — 173-bet). Shu bois muhim faktlarni 2–3 ta rasmiy va ishonchli manba bilan solishtirib tekshirish hamda mualliflik huquqini hurmat qilish zarur.",
                        ],
                        "key_rules": [
                            "WWW (World Wide Web) — internet orqali ishlaydigan veb-sahifalar va saytlar axborot tizimi (173-bet).",
                            "Yuklab olish (Download) — internetdagi fayl yoki ma’lumotni o‘z kompyuteriga saqlab olish (174-bet).",
                            "Qidiruvda uzun gap o‘rniga mavzuga doir 2–4 ta aniq kalit so‘z kiritish eng aniq natijani beradi (101-bet).",
                        ],
                        "examples": [
                            {"title": "101-bet ssenariysi", "text": "Yomon qidiruv: «Osiyo». Yaxshi aniq qidiruv: «O‘zbekiston geografik joylashuvi va iqlimi»."},
                            {"title": "Simsiz ulanish (173-bet)", "text": "Wi-Fi — qurilmani radioto‘lqin orqali lokal tarmoqqa va internetga ulaydigan simsiz texnologiya."},
                        ],
                        "quiz": [
                            q(
                                "O‘zbekiston iqlimi haqida hisobot tayyorlayotgan o‘quvchi qidirish tizimiga qaysi kalit so‘zlarni kiritsa ENG ANIQ va foydali natija oladi (101-bet)?",
                                "«O‘zbekiston iqlimi va geografik joylashuvi»",
                                ["«Ob-havo»", "«Osiyo qit’asi»", "«Sayyora»"],
                                "101-betdagi «Mening mamlakatim» mashg‘ulotiga ko‘ra, mamlakat nomi va aniq mavzu kalit so‘zlari eng to‘g‘ri natijalarni chiqaradi.",
                            ),
                            q(
                                "Internetdagi barcha veb-sahifa va veb-saytlar to‘plamining qisqartma nomi nima (173-bet)?",
                                "WWW (World Wide Web)",
                                ["USB", "CPU", "BMP"],
                                "173-betdagi glossariyga ko‘ra, WWW — World Wide Web, internetdagi veb-sahifalar va saytlar tizimidir.",
                            ),
                            q(
                                "Qurilmani radioto‘lqin orqali simsiz ravishda mahalliy tarmoqqa va internetga ulovchi texnologiya qaysi (173-bet)?",
                                "Wi-Fi",
                                ["Zoom", "Paint", "Prompt"],
                                "173-betga ko‘ra, Wi-Fi — radioto‘lqin orqali internetga ulaydigan simsiz tarmoq texnologiyasi.",
                            ),
                        ],
                    },
                    {
                        "title": "Elektron pochtada (E-mail) ishlash qoidalari",
                        "summary": "Elektron pochta manzili tuzilishi, xat yozish maydonlari (To, Cc, Subject), ilova fayl va xat odobi.",
                        "book_page": "106–128-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "Elektron pochta (e-mail, masalan Gmail) — internet orqali bir necha soniya ichida matnli xabar va fayllarni almashish xizmatidir (106-bet). Elektron pochta manzili foydalanuvchi nomi, «@» («kuchukcha» / at) belgisi va pochta serveri domenidan tuziladi: `oquvchi@maktab.uz` (unda probel bo‘lmaydi!).",
                            "Yangi xat yuborish oynasidagi asosiy maydonlar: «Kimga» (To) — qabul qiluvchining e-mail manzili; «Nusxa» (Cc) — xat nusxasi boradigan qo‘shimcha kishilar; «Mavzu» (Subject) — xat mazmunini qisqa bildiruvchi sarlavha; qog‘oz qistirgich belgisi (Attachment) — xatga hujjat yoki rasm faylini biriktirish (ilova qilish).",
                            "Xat yozishda raqamli odobga (netiket) rioya qilinadi: «Mavzu» satri bo‘sh qoldirilmaydi, salomlashish bilan boshlanadi, BARCHA HARFLARNI KATTA QILIB YOZISH (baqirishdek ko‘rinadi!) ishlatilmaydi va oxirida imzo qo‘yiladi.",
                        ],
                        "key_rules": [
                            "Har qanday e-mail manzilida «@» belgisi bo‘ladi va bo‘sh joy (probel) ishlatilmaydi.",
                            "To (Kimga) — asosiy oluvchi; Subject (Mavzu) — xatning qisqa mavzusi; Attachment (qistirgich) — biriktirilgan fayl.",
                            "Javob qaytarish (Reply) — xat yuborgan kishiga javob yozish; Yo‘naltirish (Forward) — kelgan xatni boshqa kishiga yuborish.",
                        ],
                        "examples": [
                            {"title": "To‘g‘ri e-mail manzili", "text": "jasur.karimov@gmail.com (to‘g‘ri); jasur karimov#gmail (noto‘g‘ri)."},
                            {"title": "Ilova yuborish (118-bet)", "text": "Tayyorlangan Word hisobotini ustozga yuborishda «Biriktirish» (qistirgich) tugmasi bosilib fayl tanlanadi."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagilardan qaysi biri TO‘G‘RI yozilgan elektron pochta manzili hisoblanadi?",
                                "madina_5sinf@gmail.com",
                                ["madina 5sinf@gmail.com", "www.madina.uz", "madina#gmail"],
                                "Elektron pochta manzilida probel bo‘lmaydi, albatta «@» belgisi va domen nuqtasi (`.com`, `.uz`) qatnashadi.",
                            ),
                            q(
                                "Elektron xatga kompyuterdagi tayyor rasm yoki Word faylini qo‘shib yuborish uchun qaysi belgi bosiladi?",
                                "Qog‘oz qistirgich («Fayl biriktirish» / Attachment) belgisi",
                                ["Axlat savatchasi («O‘chirish») belgisi", "Yulduzcha belgisi", "Chiqish (Logout) tugmasi"],
                                "Elektron pochta tizimlarida fayl ilova qilish (Attachment) qog‘oz qistirgich ikonkasi bilan belgilanadi.",
                            ),
                            q(
                                "Elektron xat oynasidagi «Mavzu» (Subject) qatoriga nima yoziladi?",
                                "Xat nima haqida ekanini qisqa va aniq bildiruvchi sarlavha (masalan: «5-A sinf Informatika uy vazifasi»)",
                                ["Qabul qiluvchining paroli", "Butun 3 betlik maqola matni", "Foydalanuvchining uy manzili"],
                                "Subject (Mavzu) qabul qiluvchiga xatni ochmasdanoq u nima haqida ekanini tez tushunishga yordam beradi.",
                            ),
                        ],
                    },
                    {
                        "title": "Internet xavfsizligi, shaxsiy ma’lumotlar va zaxira nusxasi (Backup)",
                        "summary": "Shaxsiy ma’lumotlarni himoyalash, zararli dasturlar (Worm, Xaker) va ma’lumotlarni zaxiralash.",
                        "book_page": "5, 106–128 va 173–175-betlar",
                        "estimated_minutes": 18,
                        "paragraphs": [
                            "5-betdagi «Diqqat!» va «Ehtiyot bo‘ling!» eslatmalariga ko‘ra, internet qiziqarli ma’lumotlarga boy bo‘lishi bilan birga xavf-xatardan ham xoli emas! To‘liq ism-sharif, uy manzili, maktab raqami, telefon raqami va parollar shaxsiy ma’lumotlar bo‘lib, ularni internetda begonalarga oshkor qilmaslik va elektron pochta manziliga kiritmaslik kerak.",
                            "Notanish manzildan kelgan shubhali xatlar (spam/fishing) ichidagi havola va ilova fayllarni ochmaslik zarur, chunki ularda tarmoq orqali o‘z nusxasini tarqatadigan zararli dastur — Worm (tarmoq qurti — 173-bet) bo‘lishi yoki tizimni ruxsatsiz buzib kiruvchi xakerlar (173-bet) tuzog‘i yashiringan bo‘lishi mumkin.",
                            "Muhim hujjat va loyihalar kompyuter buzilganda yoki virus tushganda yo‘qolib ketmasligi uchun ularni alohida xotira qurilmasiga yoki bulutga nusxalab qo‘yish Zaxira nusxasi (Backup — 175-bet) deb ataladi.",
                        ],
                        "key_rules": [
                            "Parol, uy manzili, telefon raqami kabi shaxsiy ma’lumotlar internetda begonalarga berilmaydi (5-bet).",
                            "Xaker (Hacker) — kompyuter tizimini buzib kirib, ma’lumotlardan ruxsatsiz foydalanuvchi shaxs; Worm — tarmoq orqali o‘z nusxasini tarqatuvchi zararli dastur (173-bet).",
                            "Zaxira nusxasi (Backup) — asl fayl yo‘qolsa yoki zararlansa, qayta tiklash uchun alohida saqlab qo‘yilgan ma’lumot nusxasi (175-bet).",
                        ],
                        "examples": [
                            {"title": "Xavfsiz e-mail tanlash (5-bet)", "text": "O‘z uy manzili yoki tug‘ilgan sana o‘rniga xavfsiz login tanlash va murakkab parol qo‘yish."},
                            {"title": "Zaxiralash amaliyoti (175-bet)", "text": "Yillik loyiha faylini kompyuterdan tashqari USB xotira kartasida ham zaxira fayl sifatida saqlash."},
                        ],
                        "quiz": [
                            q(
                                "Asl ma’lumot yo‘qolgan yoki zararlangan taqdirda uni qayta tiklash uchun alohida saqlab qo‘yiladigan nusxa glossariyda (175-bet) nima deb ataladi?",
                                "Zaxira nusxasi (Backup)",
                                ["Tarmoq qurti (Worm)", "Veb-brauzer", "Yulduz topologiyasi"],
                                "175-betga ko‘ra, Zaxira nusxasi (Backup) — asl nusxa yo‘qolsa yoki zararlansa qayta tiklash imkonini beruvchi nusxa.",
                            ),
                            q(
                                "Notanish manzildan «Siz katta sovrin yutdingiz, parolingizni yozib ushbu faylni oching!» degan shubhali elektron xat kelsa qanday yo‘l tutish shart?",
                                "Fayl va havolani ochmaslik, parolni aslo yozmaslik va kattalar yoki ustozga xabar berish",
                                ["Darhol parol va uy manzilini yozib yuborish", "Faylni yuklab olib ishga tushirish", "Xatni barcha sinfdoshlarga tarqatish"],
                                "Shubhali xatlar zararli dastur (virus/worm) yoki parol o‘g‘irlovchi tuzoq bo‘ladi; ularni ochmaslik xavfsizlikning birinchi qoidasidir.",
                            ),
                            q(
                                "Tarmoq orqali o‘z nusxasini ko‘paytirib tarqatadigan zararli dastur turi glossariyda (173-bet) qanday nomlangan?",
                                "Worm (tarmoq qurti) zararli dasturi",
                                ["Wi-Fi texnologiyasi", "Wikipedia ensiklopediyasi", "What-If tahlili"],
                                "173-betdagi glossariyga ko‘ra, Worm — tarmoq orqali o‘z nusxasini tarqatadigan zararli dastur turi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-modul bo‘yicha Oraliq nazorat testi: Qidiruv, pochta va xavfsizlik",
                "midterm_description": "Qidirish tizimlari, elektron pochta va raqamli xavfsizlik bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Internetdagi fayl yoki ma’lumotni o‘z kompyuterimizga nusxalab saqlab olish jarayoni qanday ataladi (174-bet)?",
                        "Yuklab olish (Download)",
                        ["O‘chirish (Shut down)", "Siqish (Lossy)", "Chaining"],
                        "174-betdagi glossariyda Yuklab olish (Download) — internetdagi ma’lumotlarni kompyuterga nusxalash deb berilgan.",
                    ),
                    q(
                        "Kompyuter tizimi xavfsizligini buzib kirib, undagi ma’lumotlardan ruxsatsiz foydalanishga urinish nima deyiladi (173-bet)?",
                        "Xakerlik (Hacking)",
                        ["Zaxiralash (Backup)", "Tahrirlash (Editing)", "Formatlash"],
                        "173-betga ko‘ra, Xakerlik — tizim xavfsizligini buzib kirib ma’lumotlardan ruxsatsiz foydalanishga urinish.",
                    ),
                    q(
                        "Barcha kompyuterlarni bitta markaziy qurilmaga (komponentga) ulash orqali hosil qilinadigan tarmoq tuzilishi qanday ataladi (174-bet)?",
                        "Yulduz topologiyasi (Star topology)",
                        ["Doiraviy diagramma", "Siklik algoritm", "Ochiq pochta"],
                        "174-betga ko‘ra, Yulduz topologiyasi — barcha kompyuterlarni markaziy komponentga ulash orqali hosil qilinadigan tarmoq turi.",
                    ),
                    q(
                        "Umumiy maktab kompyuterida elektron pochtangizdan foydalanib bo‘lgach, ketishdan oldin albatta nima qilish kerak?",
                        "Hisobdan chiqish («Chiqish» / Sign out / Log out) tugmasini bosish",
                        ["Pochtani ochiq qoldirib ketish", "Parolni monitorga qog‘ozda yopishtirib qo‘yish", "Faqat monitor tugmasini bosib ketish"],
                        "Umumiy kompyuterda hisobdan chiqilmasa (Sign out), keyingi foydalanuvchi shaxsiy xatlaringizga kirib qolishi mumkin.",
                    ),
                ],
            },
        ],
        "final_title": "5-sinf «Informatika» fanidan Yakuniy nazorat testi",
        "final_description": "5-sinf «Informatika va axborot texnologiyalari» darsligining barcha 6 moduli va glossariysi bo‘yicha 30 daqiqalik yakuniy sinov.",
        "final_questions": [
            q(
                "Darslikdagi 6 ta modulni ularda qo‘llaniladigan asosiy dasturlar bilan to‘g‘ri moslashtiring.",
                "Matn — Microsoft Word; Tasvir — Paint; Dasturlash — Scratch; Elektron pochta — Gmail",
                ["Matn — Paint; Tasvir — Gmail; Dasturlash — Kalkulyator", "Matn — Antivirus; Tasvir — Brauzer; Pochta — Paint", "Barchasi faqat Paintda bajariladi"],
                "3-betdagi kirish qismiga ko‘ra, modullarda Microsoft Office (Word/Excel), Paint, Scratch, Gmail va veb-brauzerlardan foydalaniladi.",
            ),
            q(
                "Scratchda Sprayt «6 marta takrorla: [60 qadam yur, 60° o‘ngga buril]» skriptini bajarsa qanday shakl va qancha perimetr hosil bo‘ladi?",
                "Perimetri 360 qadam bo‘lgan muntazam oltiburchak",
                ["Perimetri 240 qadam bo‘lgan kvadrat", "Perimetri 180 qadam bo‘lgan uchburchak", "To‘g‘ri chiziq"],
                "6 × 60° = 360° (muntazam oltiburchak), perimetri: 6 × 60 = 360 qadam.",
            ),
            q(
                "Ma’lumotlar bazasida bitta obyekt yoki shaxs haqidagi ma’lumotlar bilan to‘ldirilgan maydonlar to‘plami glossariyda (174-bet) nima deb ataladi?",
                "Yozuv (Record)",
                ["Xaker (Hacker)", "Widow qatori", "Zoom uskunasi"],
                "174-betga ko‘ra, Yozuv (Record) — bir obyekt, predmet yoki shaxs haqidagi ma’lumotlar bilan to‘ldirilgan maydonlar to‘plami.",
            ),
            q(
                "LAN (mahalliy tarmoq) ning kabellarsiz, simsiz tashkil etilgan turi qaysi qisqartma bilan yuritiladi (173-bet)?",
                "WLAN (Wireless Local Area Network)",
                ["XML", "BMP", "CPU"],
                "173-betdagi glossariyga ko‘ra, WLAN — LAN tarmog‘ining simsiz tashkil etilgan turi.",
            ),
            q(
                "Turli insonlarga yuborish uchun bitta xat shablonining ko‘plab shaxsiylashtirilgan nusxalarini manba ro‘yxati bilan birlashtirib yaratish usuli nima deyiladi (173-bet)?",
                "Xatni birlashtirish (Mail merge)",
                ["Tarmoq qurti (Worm)", "Masshtablash (Zoom)", "Siqish (Lossy)"],
                "173-betga ko‘ra, Mail merge (Xatni birlashtirish) bir hujjatni ko‘p oluvchilar ma’lumoti bilan birlashtirib nusxalar yaratadi.",
            ),
            q(
                "Mustahkam va xavfsiz parol qanday bo‘lishi kerak?",
                "Katta-kichik lotin harflari, raqamlar va maxsus belgilardan iborat kamida 8–10 belgili hamda hech kimga aytilmaydigan",
                ["«123456» yoki o‘z ismingizdan iborat", "Barcha do‘stlarga aytilgan oddiy so‘z", "Faqat tug‘ilgan yildan iborat"],
                "Murakkab va maxfiy parol shaxsiy hisobni xakerlik urinishlaridan ishonchli himoya qiladi.",
            ),
            q(
                "Bir yil davomida har oyda yog‘gan yog‘ingarchilik o‘zgarishini tahlil qilish uchun qaysi vositadan foydalangan ma’qul?",
                "Elektron jadval asosida x o‘qiga oylarni, y o‘qiga yog‘in miqdorini qo‘yib tuzilgan ustunli yoki chiziqli diagrammadan",
                ["Faqat Paintdagi o‘chirg‘ichdan", "Bo‘sh elektron xatdan", "Ovoz kuchaytirgichdan"],
                "Oylar bo‘yicha miqdor o‘zgarishini ko‘rgazmali solishtirish uchun x va y o‘qli diagramma eng maqbul vositadir.",
            ),
        ],
    },
]
