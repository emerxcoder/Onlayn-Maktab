"""
3-sinf faol fanlari o‘quv kontenti:
1) Matematika (3-sinf/MATEM_3 (Uzbek).pdf — 1–8-boblar, 192 bet)
2) Ona tili (3-sinf/Ona tili_Darslik (3-sinf)_1-qism.pdf — 144 bet)
3) Tabiiy fanlar (3-sinf/Tabiiy fan_3 UZB.pdf — 1–12-boblar, 136 bet)
"""

from __future__ import annotations

from typing import Any

from scripts.curriculum.helpers import q

GRADE_3_SUBJECTS: list[dict[str, Any]] = [
    # =========================================================================
    # 1. MATEMATIKA (3-sinf)
    # =========================================================================
    {
        "grade_number": 3,
        "name": "Matematika",
        "slug": "3-sinf-matematika",
        "icon": "calculator",
        "color": "#2563EB",
        "description": "3-sinf «Matematika» darsligi (1–8-boblar) asosida uch xonali sonlar, 1000 ichida to‘rt amal, kasrlar, geometriya, o‘lchov birliklari va tenglamalar.",
        "pdf_source": "3-sinf/MATEM_3 (Uzbek).pdf",
        "chapters": [
            {
                "title": "1-bo‘lim. Uch xonali sonlar, minglik hamda qo‘shish va ayirish",
                "description": "Uch xonali sonlarning xona birliklari, 1000 soni, sonlarni taqqoslash hamda 1000 ichida qo‘shish va ayirish usullari.",
                "page_range": "7–54-betlar",
                "lessons": [
                    {
                        "title": "Uch xonali sonlar, minglik va xona birliklari yig‘indisi",
                        "summary": "Yuzlik, o‘nlik va birlik xonalari, 1000 soni hamda sonni xona qo‘shiluvchilari yig‘indisi ko‘rinishida yozish.",
                        "book_page": "13–24-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Uchta raqam bilan yoziladigan sonlar uch xonali sonlar deyiladi (100 dan 999 gacha). Uch xonali sonda o‘ngdan chapga qarab birliklar, o‘nliklar va yuzliklar xonasi joylashadi. Masalan, 475 sonida 4 ta yuzlik, 7 ta o‘nlik va 5 ta birlik bor.",
                            "10 ta birlik — 1 ta o‘nlik (10), 10 ta o‘nlik — 1 ta yuzlik (100), 10 ta yuzlik esa 1 ta minglikni (1000) tashkil etadi. 999 dan keyin keladigan eng kichik to‘rt xonali natural son 1000 dir.",
                            "Har qanday uch xonali sonni xona birliklari yig‘indisi shaklida yozish mumkin: 638 = 600 + 30 + 8 yoki 509 = 500 + 9 (chunki o‘nliklar xonasida 0 turibdi).",
                        ],
                        "key_rules": [
                            "1 o‘nlik = 10 birlik; 1 yuzlik = 10 o‘nlik = 100 birlik; 1 minglik = 10 yuzlik = 1000 birlik.",
                            "Eng kichik uch xonali son — 100, eng katta uch xonali son — 999.",
                            "Xona birliklari yig‘indisi: abc = 100·a + 10·b + c (masalan, 742 = 700 + 40 + 2).",
                        ],
                        "examples": [
                            {"title": "Xona tarkibi (21-bet)", "text": "836 = 800 + 30 + 6; 405 = 400 + 5; 1000 = 900 + 90 + 10."},
                            {"title": "Munosabat (27-bet)", "text": "700 sonida 7 ta yuzlik yoki 70 ta o‘nlik bor."},
                        ],
                        "quiz": [
                            q(
                                "5 ta yuzlik, 0 ta o‘nlik va 8 ta birlikdan iborat uch xonali sonni toping.",
                                "508",
                                ["580", "805", "58"],
                                "5 ta yuzlik = 500, 0 ta o‘nlik = 0, 8 ta birlik = 8; jami 500 + 8 = 508.",
                            ),
                            q(
                                "1 ta minglik (1000) nechta yuzlikdan tashkil topgan?",
                                "10 ta yuzlikdan",
                                ["100 ta yuzlikdan", "5 ta yuzlikdan", "20 ta yuzlikdan"],
                                "19–27-betlarga ko‘ra, 10 ta yuzlik (10 × 100) = 1000, ya’ni 1 ta minglikka teng.",
                            ),
                            q(
                                "«764» soni xona qo‘shiluvchilari yig‘indisi ko‘rinishida to‘g‘ri yozilgan javobni belgilang.",
                                "700 + 60 + 4",
                                ["70 + 60 + 4", "700 + 64 + 4", "7 + 6 + 4"],
                                "764 sonida 7 yuzlik (700), 6 o‘nlik (60) va 4 birlik (4) mavjud: 700 + 60 + 4.",
                            ),
                        ],
                    },
                    {
                        "title": "Uch xonali sonlarni taqqoslash va ketma-ketliklar",
                        "summary": "Uch xonali sonlarni yuzlik, o‘nlik va birlik xonalari bo‘yicha taqqoslash hamda sonli qonuniyatlar.",
                        "book_page": "25–28 va 52-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Ikki uch xonali sonni taqqoslash chapdagi eng katta xona — yuzliklar xonasidan boshlanadi: qaysi sonning yuzligi katta bo‘lsa, o‘sha son katta bo‘ladi (masalan, 612 > 598, chunki 6 yuzlik > 5 yuzlik).",
                            "Agar yuzliklar teng bo‘lsa, o‘nliklar xonasi solishtiriladi (473 > 459, chunki 7 > 5). Yuzlik va o‘nliklar teng bo‘lganda esa birliklar xonasiga qaraladi (824 < 829, chunki 4 < 9).",
                            "Sonlar ketma-ketligini davom ettirishda qo‘shni hadlar orasidagi qadam (qonuniyat) topiladi: masalan, 150, 200, 250, 300... qatorida har bir keyingi son 50 taga ortib bormoqda.",
                        ],
                        "key_rules": [
                            "Har qanday to‘rt xonali son uch xonali sondan katta (1000 > 999), uch xonali son esa ikki xonali sondan katta (100 > 99).",
                            "Uch xonali sonlar avval yuzliklar, so‘ng o‘nliklar, oxirida birliklar xonasi bo‘yicha taqqoslanadi.",
                            "Berilgan raqamlardan eng katta son tuzish uchun raqamlar kamayish tartibida yoziladi.",
                        ],
                        "examples": [
                            {"title": "Taqqoslash (25-bet)", "text": "740 > 704; 389 < 391; 600 + 50 = 650."},
                            {"title": "Mantiqiy qator (52-bet)", "text": "120, 230, 340, 450, 560 (har qadamda +110 qo‘shilmoqda)."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagi taqqoslashlardan qaysi biri TO‘G‘RI bajarilgan?",
                                "684 > 648",
                                ["509 > 590", "799 > 801", "1000 < 999"],
                                "684 va 648 sonlarida yuzliklar teng (6=6), o‘nliklarda esa 8 > 4 bo‘lgani uchun 684 > 648.",
                            ),
                            q(
                                "«3, 0, 8» raqamlaridan (raqamlarni takrorlamay) tuzish mumkin bo‘lgan eng kichik uch xonali son qaysi?",
                                "308",
                                ["038", "380", "830"],
                                "Uch xonali son 0 dan boshlanmaydi, shuning uchun yuzlikka 3, o‘nlikka 0, birlikka 8 qo‘yamiz: 308.",
                            ),
                            q(
                                "240, 280, 320, 360, ... sonlar ketma-ketligining keyingi hadini toping.",
                                "400",
                                ["380", "420", "390"],
                                "Har bir keyingi son 40 taga ortib bormoqda: 360 + 40 = 400.",
                            ),
                        ],
                    },
                    {
                        "title": "1000 ichida sonlarni qo‘shish va ayirish usullari",
                        "summary": "Og‘zaki va ustun shaklida qo‘shish-ayirish hamda ikki bosqichli matnli masalalar.",
                        "book_page": "29–51-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "1000 ichida sonlarni ustun shaklida qo‘shish va ayirishda birliklar birliklar ostiga, o‘nliklar o‘nliklar ostiga, yuzliklar esa yuzliklar ostiga yoziladi va hisoblash o‘ngdan — birliklar xonasidan boshlanadi.",
                            "Agar birliklar yig‘indisi 10 yoki undan katta chiqsa, 1 ta o‘nlik keyingi xonaga ko‘chiriladi (masalan, 367 + 258: 7+8=15, 5 yozilib 1 yodda; 6+5+1=12, 2 yozilib 1 yodda; 3+2+1=6; natija 625).",
                            "Ayirishda biror xonadagi raqam kichik bo‘lsa, chapdagi yuqori xonadan 1 birlik qarz olinadi (masalan, 700 − 246 = 454). Ayirishning to‘g‘riligi qo‘shish bilan tekshiriladi: 454 + 246 = 700.",
                        ],
                        "key_rules": [
                            "Ustun shaklida qo‘shish va ayirish har doim birliklar xonasidan boshlanadi.",
                            "Ayirishni tekshirish uchun ayirmaga ayriluvchi qo‘shiladi — natijada kamayuvchi chiqishi kerak.",
                            "«...ta ko‘p» deyilsa qo‘shish, «...ta kam» deyilsa ayirish amali bajariladi.",
                        ],
                        "examples": [
                            {"title": "Ustunli hisoblash (30–45-betlar)", "text": "456 + 379 = 835; 802 − 357 = 445 (tekshirish: 445 + 357 = 802)."},
                            {"title": "Masala (51-bet)", "text": "Kutubxonada 340 ta ertak kitob va undan 85 ta kam she’r kitob bor. Jami: 340 + (340 − 85) = 595 ta kitob."},
                        ],
                        "quiz": [
                            q(
                                "468 + 275 yig‘indining qiymatini hisoblang.",
                                "743",
                                ["733", "643", "753"],
                                "8+5=13 (3 yoziladi, 1 o‘nlik yodda); 6+7+1=14 (4 yoziladi, 1 yuzlik yodda); 4+2+1=7 -> 743.",
                            ),
                            q(
                                "800 − 364 ayirmaning qiymatini toping.",
                                "436",
                                ["446", "536", "426"],
                                "800 − 364 = 436. Tekshiramiz: 436 + 364 = 800.",
                            ),
                            q(
                                "Bog‘dan birinchi kuni 250 kg, ikkinchi kuni esa undan 70 kg ko‘p olma terildi. Ikki kunda jami necha kilogramm olma terilgan?",
                                "570 kg",
                                ["320 kg", "430 kg", "520 kg"],
                                "Ikkinchi kuni: 250 + 70 = 320 kg. Ikki kunda jami: 250 + 320 = 570 kg.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bo‘lim bo‘yicha Oraliq nazorat testi: 1000 ichida sonlar",
                "midterm_description": "Uch xonali sonlar, taqqoslash hamda 1000 ichida qo‘shish va ayirish yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Eng katta uch xonali son bilan eng kichik uch xonali sonning ayirmasi nechaga teng?",
                        "899",
                        ["900", "889", "998"],
                        "Eng katta uch xonali son 999, eng kichigi 100. Ularning ayirmasi: 999 − 100 = 899.",
                    ),
                    q(
                        "940 sonida jami nechta o‘nlik bor?",
                        "94 ta o‘nlik",
                        ["9 ta o‘nlik", "4 ta o‘nlik", "940 ta o‘nlik"],
                        "940 : 10 = 94, demak 940 soni 94 ta o‘nlikdan tashkil topgan.",
                    ),
                    q(
                        "Qaysi son 576 dan 189 taga katta?",
                        "765",
                        ["387", "755", "665"],
                        "576 + 189 = 765.",
                    ),
                    q(
                        "Do‘konga 900 dona daftar keltirildi. Tushgacha 345 dona, tushdan keyin 255 dona daftar sotildi. Necha dona daftar qoldi?",
                        "300 dona",
                        ["400 dona", "600 dona", "290 dona"],
                        "Sotilgan daftarlar: 345 + 255 = 600 dona. Qolgani: 900 − 600 = 300 dona.",
                    ),
                ],
            },
            {
                "title": "2-bo‘lim. Sonlarni ko‘paytirish, bo‘lish va qoldiqli bo‘lish",
                "description": "Ikki va uch xonali sonlarni ko‘paytirish va bo‘lish, amallarni tekshirish hamda qoldiqli bo‘lish qoidasi.",
                "page_range": "55–86-betlar",
                "lessons": [
                    {
                        "title": "Ikki va uch xonali sonni bir xonali songa ko‘paytirish",
                        "summary": "Yig‘indini songa ko‘paytirish xossasi va ustun shaklida ko‘paytirish.",
                        "book_page": "56–67-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ikki yoki uch xonali sonni bir xonali songa og‘zaki ko‘paytirishda son xona qo‘shiluvchilariga ajratiladi va har bir qo‘shiluvchi alohida ko‘paytirilib, natijalar qo‘shiladi: 24 × 3 = (20 + 4) × 3 = 60 + 12 = 72.",
                            "Ustun shaklida ko‘paytirish ham o‘ngdan — birliklar xonasidan boshlanadi. Masalan, 136 × 4: 6×4=24 (4 yozilib 2 yodda), 3×4+2=14 (4 yozilib 1 yodda), 1×4+1=5; ko‘paytma 544 ga teng.",
                            "Nol bilan tugaydigan yaxlit sonlarni ko‘paytirishda avval nollarsiz ko‘paytirib, so‘ng o‘ng tomonga shuncha nol yoziladi: 200 × 4 = 800, 150 × 3 = 450.",
                        ],
                        "key_rules": [
                            "Taqsimot xossasi: (a + b) × c = a × c + b × c.",
                            "Har qanday sonni 1 ga ko‘paytirsak o‘sha sonning o‘zi, 0 ga ko‘paytirsak 0 hosil bo‘ladi.",
                            "Sonni 10 ga ko‘paytirish uchun uning o‘ng tomoniga bitta 0, 100 ga ko‘paytirish uchun ikkita 0 yoziladi.",
                        ],
                        "examples": [
                            {"title": "Og‘zaki usul (56-bet)", "text": "36 × 4 = (30 + 6) × 4 = 120 + 24 = 144."},
                            {"title": "Uch xonali ko‘paytirish (62-bet)", "text": "218 × 3 = (200 + 10 + 8) × 3 = 600 + 30 + 24 = 654."},
                        ],
                        "quiz": [
                            q(
                                "45 × 6 ko‘paytmaning qiymatini toping.",
                                "270",
                                ["240", "260", "280"],
                                "(40 + 5) × 6 = 240 + 30 = 270.",
                            ),
                            q(
                                "145 × 4 ifodaning qiymati nechaga teng?",
                                "580",
                                ["560", "480", "590"],
                                "100×4 + 40×4 + 5×4 = 400 + 160 + 20 = 580.",
                            ),
                            q(
                                "Bitta qutida 125 dona qalam bor. Shunday 5 ta qutida jami nechta qalam bor?",
                                "625 dona",
                                ["525 dona", "605 dona", "650 dona"],
                                "125 × 5 = (100 + 20 + 5) × 5 = 500 + 100 + 25 = 625 dona.",
                            ),
                        ],
                    },
                    {
                        "title": "Ikki va uch xonali sonlarni bo‘lish va tekshirish",
                        "summary": "Yig‘indini songa bo‘lish, ikki xonali sonni ikki xonali songa bo‘lish va burchakli bo‘lish.",
                        "book_page": "68–83-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Bo‘lish — ko‘paytirishga teskari amaldir. Sonni bir xonali songa og‘zaki bo‘lishda bo‘linuvchi qulay qo‘shiluvchilarga ajratiladi: 84 : 6 = (60 + 24) : 6 = 10 + 4 = 14.",
                            "Ikki xonali sonni ikki xonali songa bo‘lishda tanlash (sinash) usulidan foydalanamiz: masalan, 96 : 16 ni topish uchun 16 ni nechaga ko‘paytirsak 96 chiqishini tekshiramiz — 16 × 6 = 96, demak 96 : 16 = 6.",
                            "Uch xonali sonni bir xonali songa burchak (ustun) usulida bo‘lish chapdagi eng yuqori xona — yuzliklardan boshlanadi (masalan, 738 : 3 = 246). Bo‘lish amali ko‘paytirish bilan tekshiriladi: 246 × 3 = 738.",
                        ],
                        "key_rules": [
                            "(a + b) : c = a : c + b : c (agar qo‘shiluvchilar c ga qoldiqsiz bo‘linsa).",
                            "0 ni har qanday nolmas songa bo‘lganda 0 chiqadi (0 : 8 = 0); sonni 0 ga bo‘lish mumkin emas!",
                            "Bo‘lishni tekshirish uchun bo‘linma bo‘luvchiga ko‘paytiriladi.",
                        ],
                        "examples": [
                            {"title": "Qulay ajratish (68–74-betlar)", "text": "91 : 7 = (70 + 21) : 7 = 13; 648 : 4 = 162."},
                            {"title": "Ikki xonaliga bo‘lish (71-bet)", "text": "85 : 17 = 5, chunki 17 × 5 = 85."},
                        ],
                        "quiz": [
                            q(
                                "96 : 16 bo‘linmaning qiymatini toping.",
                                "6",
                                ["5", "7", "8"],
                                "16 × 6 = 96 bo‘lgani uchun 96 : 16 = 6.",
                            ),
                            q(
                                "536 : 4 ifodaning qiymatini hisoblang.",
                                "134",
                                ["124", "144", "136"],
                                "536 = 400 + 120 + 16; har birini 4 ga bo‘lsak: 100 + 30 + 4 = 134.",
                            ),
                            q(
                                "«... marta kam» sharti berilgan masalada qaysi amal bajariladi?",
                                "Bo‘lish amali",
                                ["Ko‘paytirish amali", "Qo‘shish amali", "Darajaga ko‘tarish"],
                                "«...ta kam» bo‘lsa ayirish, «... marta kam» bo‘lsa bo‘lish amali bajariladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Qoldiqli bo‘lish va uning asosiy xossasi",
                        "summary": "Qoldiqli bo‘lishni bajarish, qoldiqning bo‘luvchidan kichik bo‘lish sharti va tekshirish.",
                        "book_page": "84–86-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Har doim ham bir son ikkinchi songa qoldiqsiz bo‘linavermaydi. Masalan, 17 ta olmani 5 ta likopchaga teng taqsimlasak, har bir likopchaga 3 tadan olma tushadi va 2 ta olma ortib qoladi: 17 : 5 = 3 (2 qoldiq).",
                            "Qoldiqli bo‘lishning eng muhim oltin qoidasi: qoldiq har doim bo‘luvchidan kichik bo‘lishi shart! Masalan, sonni 6 ga bo‘lganda qoldiq faqat 1, 2, 3, 4 yoki 5 bo‘lishi mumkin (6 yoki undan katta bo‘la olmaydi).",
                            "Qoldiqli bo‘lishni tekshirish uchun to‘liqsiz bo‘linmani bo‘luvchiga ko‘paytirib, natijaga qoldiqni qo‘shamiz: 3 × 5 + 2 = 17.",
                        ],
                        "key_rules": [
                            "Qoldiqli bo‘lishda qoldiq doimo bo‘luvchidan kichik bo‘ladi (qoldiq < bo‘luvchi).",
                            "Tekshirish formulasi: Bo‘linuvchi = Bo‘luvchi × Bo‘linma + Qoldiq.",
                            "Sonni n ga bo‘lganda chiqishi mumkin bo‘lgan eng katta qoldiq (n − 1) ga teng.",
                        ],
                        "examples": [
                            {"title": "Qoldiqli bo‘lish (84-bet)", "text": "38 : 7 = 5 (3 qoldiq), chunki 7 × 5 + 3 = 35 + 3 = 38 va 3 < 7."},
                            {"title": "Hayotiy masala", "text": "29 nafar yo‘lovchini 4 o‘rinli taksilarga o‘tqazish: 29 : 4 = 7 (1 qoldiq), demak hammasi ketishi uchun 8 ta taksi kerak."},
                        ],
                        "quiz": [
                            q(
                                "47 ni 8 ga bo‘lganda bo‘linma va qoldiq nechaga teng bo‘ladi?",
                                "5 (7 qoldiq)",
                                ["6 (1 qoldiq)", "5 (5 qoldiq)", "4 (15 qoldiq)"],
                                "8 × 5 = 40 va 47 − 40 = 7 (7 < 8). Demak, 47 : 8 = 5 (7 qoldiq).",
                            ),
                            q(
                                "Sonni 7 ga bo‘lganda chiqishi mumkin bo‘lgan ENG KATTA qoldiq nechaga teng?",
                                "6",
                                ["7", "8", "5"],
                                "Qoldiq bo‘luvchidan kichik bo‘lishi shart, 7 dan kichik eng katta butun qoldiq — 6.",
                            ),
                            q(
                                "Bo‘luvchi 9, to‘liqsiz bo‘linma 6 va qoldiq 4 bo‘lsa, bo‘linuvchi nechaga teng?",
                                "58",
                                ["54", "50", "64"],
                                "Bo‘linuvchi = 9 × 6 + 4 = 54 + 4 = 58.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bo‘lim bo‘yicha Oraliq nazorat testi: Ko‘paytirish va bo‘lish",
                "midterm_description": "Ikki va uch xonali sonlarni ko‘paytirish, bo‘lish va qoldiqli bo‘lish bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "208 × 4 ko‘paytmaning qiymatini toping.",
                        "832",
                        ["8032", "812", "842"],
                        "200 × 4 + 8 × 4 = 800 + 32 = 832.",
                    ),
                    q(
                        "816 : 8 bo‘linmaning qiymatini ehtiyotkorlik bilan hisoblang.",
                        "102",
                        ["12", "120", "112"],
                        "816 = 800 + 16; (800 : 8) + (16 : 8) = 100 + 2 = 102.",
                    ),
                    q(
                        "Quyidagi qoldiqli bo‘lishlardan qaysi biri XATO yozilgan?",
                        "31 : 5 = 5 (6 qoldiq)",
                        ["31 : 5 = 6 (1 qoldiq)", "26 : 4 = 6 (2 qoldiq)", "19 : 3 = 6 (1 qoldiq)"],
                        "«31 : 5 = 5 (6 qoldiq)» xato, chunki qoldiq (6) bo‘luvchidan (5) katta bo‘lib qolgan; to‘g‘risi 6 (1 qoldiq).",
                    ),
                    q(
                        "90 kg un 6 ta xaltaga teng solindi. Shunday 4 ta xaltada necha kilogramm un bor?",
                        "60 kg",
                        ["45 kg", "54 kg", "75 kg"],
                        "Bitta xaltada: 90 : 6 = 15 kg. 4 ta xaltada: 15 × 4 = 60 kg.",
                    ),
                ],
            },
            {
                "title": "3-bo‘lim. Kasrlar va geometrik shakllar",
                "description": "Oddiy kasrlar, bir xil maxrajli kasrlarni qo‘shish-ayirish va taqqoslash, parallel va perpendikulyar chiziqlar, simmetriya va fazoviy jismlar.",
                "page_range": "87–120-betlar",
                "lessons": [
                    {
                        "title": "Kasr haqida tushuncha va kasrlarni taqqoslash",
                        "summary": "Surat va maxraj ma’nosi hamda bir xil maxrajli kasrlarni taqqoslash.",
                        "book_page": "88–92 va 98–100-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Butun narsa teng bo‘laklarga bo‘linganda uning bir yoki bir necha teng bo‘lagi kasr son bilan ifodalanadi. Masalan, bitta pitssa teng 8 bo‘lakka bo‘linib, undan 3 bo‘lagi olinsa, bu 3/8 («sakkizdan uch») kasri bilan yoziladi.",
                            "Kasr chizig‘i ostidagi son maxraj deyiladi va butun nechta teng bo‘lakka bo‘linganini bildiradi. Kasr chizig‘i ustidagi son esa surat deyiladi va shunday bo‘laklardan nechtasi olinganini ko‘rsatadi.",
                            "Maxrajlari bir xil bo‘lgan ikki kasrdan qaysi birining surati katta bo‘lsa, o‘sha kasr katta bo‘ladi: 5/8 > 3/8. Suratlari 1 ga teng ulushlarda esa maxraji kichik bo‘lgan ulush kattaroq bo‘ladi: 1/2 > 1/4.",
                        ],
                        "key_rules": [
                            "Kasrning maxraji (pastki son) — nechta teng bo‘lakka bo‘linganini, surati (ustki son) — nechtasi olinganini bildiradi.",
                            "Bir xil maxrajli kasrlardan surati kattasi katta: 7/10 > 4/10.",
                            "Surat va maxraj o‘zaro teng bo‘lsa, kasr 1 butunga teng: 6/6 = 1.",
                        ],
                        "examples": [
                            {"title": "Ulushni topish (89-bet)", "text": "24 sm tasmaning 3/8 qismi: 24 : 8 × 3 = 3 × 3 = 9 sm."},
                            {"title": "Taqqoslash (98-bet)", "text": "5/9 > 2/9; 4/7 < 6/7; 8/8 = 1."},
                        ],
                        "quiz": [
                            q(
                                "«5/9» (to‘qqizdan besh) kasrida qaysi son maxraj, qaysi son surat hisoblanadi?",
                                "9 — maxraj, 5 — surat",
                                ["5 — maxraj, 9 — surat", "Ikkalasi ham surat", "14 — maxraj, 4 — surat"],
                                "88-betga ko‘ra, kasr chizig‘i ostidagi 9 — maxraj, ustidagi 5 — suratdir.",
                            ),
                            q(
                                "Quyidagi kasrlarni taqqoslashlardan qaysi biri TO‘G‘RI?",
                                "7/12 > 5/12",
                                ["3/10 > 8/10", "4/9 > 7/9", "2/5 > 4/5"],
                                "Maxrajlari bir xil (12) bo‘lgan kasrlardan surati kattasi (7 > 5) katta bo‘ladi.",
                            ),
                            q(
                                "30 ta olmaning 2/5 qismi necha dona olmaga teng?",
                                "12 dona",
                                ["6 dona", "15 dona", "20 dona"],
                                "Avval 1/5 ulushni topamiz: 30 : 5 = 6; so‘ng 2 ta shunday ulushni olamiz: 6 × 2 = 12 dona.",
                            ),
                        ],
                    },
                    {
                        "title": "Bir xil maxrajli kasrlarni qo‘shish va ayirish",
                        "summary": "Maxraji bir xil kasrlar yig‘indisi hamda ayirmasini hisoblash qoidasi.",
                        "book_page": "93–97-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Maxrajlari bir xil bo‘lgan kasrlarni qo‘shishda ularning suratlari qo‘shilib, suratga yoziladi, maxraji esa o‘zgarishsiz qoldiriladi: 2/7 + 3/7 = (2 + 3)/7 = 5/7.",
                            "Bir xil maxrajli kasrlarni ayirishda ham kamayuvchining suratidan ayriluvchining surati ayrilib, maxraji o‘zgarishsiz yoziladi: 8/11 − 3/11 = (8 − 3)/11 = 5/11.",
                            "Agar 1 butundan kasrni ayirish kerak bo‘lsa, 1 butunni o‘sha maxrajli kasr shaklida yozib olamiz: 1 − 3/8 = 8/8 − 3/8 = 5/8.",
                        ],
                        "key_rules": [
                            "Qo‘shish: a/c + b/c = (a + b)/c (maxraj qo‘shilmaydi, o‘zi qoladi!).",
                            "Ayirish: a/c − b/c = (a − b)/c.",
                            "1 butunni istalgan c maxraj bilan c/c ko‘rinishida yozish mumkin (1 = 9/9).",
                        ],
                        "examples": [
                            {"title": "Qo‘shish va ayirish (93–97-betlar)", "text": "3/10 + 4/10 = 7/10; 9/13 − 5/13 = 4/13."},
                            {"title": "Butundan ayirish", "text": "Tarvuzning 3/8 qismi yeyildi. Qolgan qismi: 1 − 3/8 = 8/8 − 3/8 = 5/8."},
                        ],
                        "quiz": [
                            q(
                                "3/11 + 6/11 ifodaning qiymatini toping.",
                                "9/11",
                                ["9/22", "3/11", "18/11"],
                                "Bir xil maxrajli kasrlarni qo‘shishda faqat suratlari qo‘shiladi (3+6=9), maxraj (11) o‘zgarmaydi: 9/11.",
                            ),
                            q(
                                "11/15 − 4/15 ayirmaning qiymati nechaga teng?",
                                "7/15",
                                ["7/0", "15/15", "7/30"],
                                "(11 − 4)/15 = 7/15.",
                            ),
                            q(
                                "Kitobning 5/9 qismi o‘qildi. Kitobning qancha qismi o‘qilmasdan qoldi?",
                                "4/9 qismi",
                                ["5/9 qismi", "1/9 qismi", "4/18 qismi"],
                                "Butun kitob 1 = 9/9. O‘qilmagan qismi: 9/9 − 5/9 = 4/9.",
                            ),
                        ],
                    },
                    {
                        "title": "Geometrik shakllar: to‘g‘ri chiziqlar, uchburchaklar, simmetriya va fazoviy jismlar",
                        "summary": "Parallel va perpendikulyar chiziqlar, uchburchak turlari, paletka, simmetriya va fazoviy shakllar.",
                        "book_page": "101–120-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "To‘g‘ri chiziqning boshi ham, oxiri ham yo‘q; nurning boshi bor, oxiri yo‘q; kesmaning esa ikki uchi ham chegaralangan. Bir tekislikda yotib, qancha davom ettirilsa ham kesishmaydigan to‘g‘ri chiziqlar parallel to‘g‘ri chiziqlar, to‘g‘ri burchak (90°) ostida kesishadigan to‘g‘ri chiziqlar esa perpendikulyar to‘g‘ri chiziqlar deyiladi.",
                            "Uchburchaklar tomonlariga ko‘ra teng tomonli (3 tomoni teng), teng yonli (2 tomoni teng) va turli tomonli bo‘ladi; burchaklariga ko‘ra esa o‘tkir burchakli, to‘g‘ri burchakli va o‘tmas burchakli turlarga ajraladi. Murakkab shakllar yuzi katakli shaffof plyonka — paletka yordamida taqribiy o‘lchanadi.",
                            "Buklanganda ikki yarmi ustma-ust tushadigan shakllar o‘qqa nisbatan simmetrik shakllardir (kapalak, yurakcha, kvadrat). Kub, parallelepiped, shar, silindr, konus va piramida esa tekis emas, balki fazoviy geometrik shakllardir.",
                        ],
                        "key_rules": [
                            "Parallel chiziqlar tekislikda kesishmaydi; perpendikulyar chiziqlar to‘g‘ri burchak hosil qilib kesishadi.",
                            "Paletka yordamida yuza: S ≈ to‘liq kataklar soni + (noto‘liq kataklar soni : 2).",
                            "Fazoviy jismlar: kub, to‘g‘ri burchakli parallelepiped, shar, silindr, konus, piramida.",
                        ],
                        "examples": [
                            {"title": "Hayotiy namuna (105–106-betlar)", "text": "Temiryo‘l relslari — parallel; daftar katagining tutash chiziqlari — perpendikulyar."},
                            {"title": "Kub xossasi (116-bet)", "text": "Kubning 6 ta kvadrat yog‘i, 12 ta qirrasi va 8 ta uchi bor."},
                        ],
                        "quiz": [
                            q(
                                "Bir tekislikda yotib, hech qachon kesishmaydigan ikki to‘g‘ri chiziq qanday ataladi?",
                                "Parallel to‘g‘ri chiziqlar",
                                ["Perpendikulyar to‘g‘ri chiziqlar", "Siniq chiziqlar", "Kesishuvchi nurlar"],
                                "105-betga ko‘ra, tekislikda kesishmaydigan to‘g‘ri chiziqlar parallel to‘g‘ri chiziqlar deyiladi.",
                            ),
                            q(
                                "Barcha uchala tomoni o‘zaro teng bo‘lgan uchburchak qanday nomlanadi?",
                                "Teng tomonli uchburchak",
                                ["Turli tomonli uchburchak", "To‘g‘ri burchakli to‘rtburchak", "Silindr"],
                                "109-betga ko‘ra, uchala tomoni teng uchburchak teng tomonli uchburchak deyiladi.",
                            ),
                            q(
                                "Quyidagi shakllardan qaysi biri FAZOVIY geometrik shakl hisoblanadi?",
                                "Silindr va kub",
                                ["Kesma", "Nuqta", "Burchak"],
                                "116-betga ko‘ra, kub, shar, konus, piramida va silindr fazoviy geometrik shakllardir.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bo‘lim bo‘yicha Oraliq nazorat testi: Kasrlar va geometriya",
                "midterm_description": "Oddiy kasrlar ustida amallar va geometrik shakllar yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "(4/13 + 7/13) − 5/13 ifodaning qiymatini hisoblang.",
                        "6/13",
                        ["6/39", "11/13", "2/13"],
                        "4/13 + 7/13 = 11/13; 11/13 − 5/13 = 6/13.",
                    ),
                    q(
                        "To‘g‘ri burchak ostida kesishuvchi ikki to‘g‘ri chiziq qanday ataladi?",
                        "Perpendikulyar to‘g‘ri chiziqlar",
                        ["Parallel to‘g‘ri chiziqlar", "Aylana yoylari", "Simmetrik nuqtalar"],
                        "106-betga ko‘ra, to‘g‘ri burchak hosil qilib kesishuvchi to‘g‘ri chiziqlar perpendikulyardir.",
                    ),
                    q(
                        "Paletkada shakl ichida 14 ta to‘liq katak va 8 ta noto‘liq katak bo‘lsa (har katak 1 cm²), shakl yuzi taqriban qancha?",
                        "18 cm²",
                        ["22 cm²", "14 cm²", "10 cm²"],
                        "111-bet qoidasiga ko‘ra: 14 + (8 : 2) = 14 + 4 = 18 cm².",
                    ),
                    q(
                        "Kubning nechta yog‘i va nechta uchi bor?",
                        "6 ta yog‘i va 8 ta uchi",
                        ["4 ta yog‘i va 4 ta uchi", "8 ta yog‘i va 6 ta uchi", "12 ta yog‘i va 10 ta uchi"],
                        "Kub 6 ta teng kvadrat yoqdan, 12 ta qirradan va 8 ta uchdan iborat.",
                    ),
                ],
            },
            {
                "title": "4-bo‘lim. O‘lchov birliklari, ifodalar, tenglamalar va ma’lumotlar",
                "description": "Uzunlik, massa, vaqt birliklari va Rim raqamlari; amallar tartibi va tenglamalar; shkalalar, koordinata burchagi va diagrammalar.",
                "page_range": "121–167-betlar",
                "lessons": [
                    {
                        "title": "Uzunlik, massa, vaqt o‘lchov birliklari va Rim raqamlari",
                        "summary": "Kilometr, kilogramm, tonna, soat-sekund munosabatlari va Rim raqamlarini o‘qish.",
                        "book_page": "122–137-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Kattaliklarni aniq o‘lchash uchun xalqaro birliklar qo‘llaniladi. Uzunlik birliklari: 1 cm = 10 mm, 1 dm = 10 cm, 1 m = 10 dm = 100 cm, 1 km = 1000 m. Massa birliklari: 1 kg = 1000 g, 1 sentner (q) = 100 kg, 1 tonna (t) = 1000 kg.",
                            "Vaqt birliklari: 1 yil = 12 oy (365 yoki kabisa yilida 366 sutka), 1 sutka = 24 soat, 1 soat = 60 daqiqa, 1 daqiqa = 60 soniya (sekund).",
                            "Asr, bob yoki soat siferblatlarini belgilashda Rim raqamlari ham ishlatiladi: I = 1, V = 5, X = 10, L = 50, C = 100. Kichik belgi kattasidan chapda tursa ayriladi (IV = 4, IX = 9, XL = 40), o‘ngda tursa qo‘shiladi (VI = 6, XII = 12, XXIV = 24).",
                        ],
                        "key_rules": [
                            "1 km = 1000 m; 1 m = 100 cm = 1000 mm; 1 kg = 1000 g; 1 t = 1000 kg.",
                            "1 sutka = 24 soat; 1 soat = 60 daqiqa; 1 daqiqa = 60 soniya.",
                            "Rim raqamlari: I=1, V=5, X=10, L=50, C=100 (IV=4, IX=9, XIV=14, XIX=19).",
                        ],
                        "examples": [
                            {"title": "Birliklarga o‘tkazish (122–126-betlar)", "text": "3 km 45 m = 3045 m; 2 soat 25 daqiqa = 145 daqiqa."},
                            {"title": "Rim yozuvi (131-bet)", "text": "XXI asr = 21-asr; XIX = 19; XXXV = 35."},
                        ],
                        "quiz": [
                            q(
                                "4 km 60 m necha metrga teng?",
                                "4060 m",
                                ["460 m", "4600 m", "4006 m"],
                                "1 km = 1000 m bo‘lgani uchun 4 km 60 m = 4000 + 60 = 4060 m.",
                            ),
                            q(
                                "2 soat 15 daqiqa necha daqiqaga teng?",
                                "135 daqiqa",
                                ["215 daqiqa", "125 daqiqa", "75 daqiqa"],
                                "1 soat = 60 daqiqa; 2 × 60 + 15 = 120 + 15 = 135 daqiqa.",
                            ),
                            q(
                                "Rim raqamlarida yozilgan «XIX» soni arab raqamlarida nechaga teng?",
                                "19",
                                ["21", "14", "16"],
                                "X = 10 va IX = 9; X + IX = 10 + 9 = 19.",
                            ),
                        ],
                    },
                    {
                        "title": "Amallarni bajarish tartibi, harfli ifodalar va tenglamalar",
                        "summary": "Qavsli va ko‘p amalli ifodalarni hisoblash hamda noma’lum qatnashgan tenglamalarni yechish.",
                        "book_page": "138–151-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Bir necha amal qatnashgan ifodalarda qat’iy tartibga amal qilinadi: 1) avval qavs ichidagi amallar bajariladi; 2) so‘ng chapdan o‘ngga ko‘paytirish va bo‘lish amallari bajariladi; 3) oxirida chapdan o‘ngga qo‘shish va ayirish amallari bajariladi.",
                            "Tarkibida harf qatnashgan ifoda harfli ifoda deyiladi (masalan, 4 · a + 15). Harf o‘rniga berilgan son qo‘yilib ifoda qiymati topiladi.",
                            "Noma’lum son (x, y) qatnashgan tenglik tenglama deyiladi. Noma’lum ko‘paytuvchini topish uchun ko‘paytma ma’lum ko‘paytuvchiga bo‘linadi (x · 6 = 84 => x = 14); noma’lum bo‘linuvchini topish uchun bo‘linma bo‘luvchiga ko‘paytiriladi (x : 5 = 27 => x = 135).",
                        ],
                        "key_rules": [
                            "Amallar tartibi: 1) Qavslar ichi -> 2) Ko‘paytirish va bo‘lish -> 3) Qo‘shish va ayirish.",
                            "Noma’lum ko‘paytuvchi: x · b = c  =>  x = c : b.",
                            "Noma’lum bo‘linuvchi: x : b = c  =>  x = c · b; noma’lum bo‘luvchi: a : x = c  =>  x = a : c.",
                        ],
                        "examples": [
                            {"title": "Amallar tartibi (139-bet)", "text": "120 − 15 × (24 : 4) = 120 − 15 × 6 = 120 − 90 = 30."},
                            {"title": "Tenglama (145-bet)", "text": "x : 7 = 42  =>  x = 42 × 7  =>  x = 294."},
                        ],
                        "quiz": [
                            q(
                                "100 − 12 × 5 + 20 ifodaning qiymatini amallar tartibiga ko‘ra hisoblang.",
                                "60",
                                ["460", "20", "440"],
                                "Avval ko‘paytirish: 12 × 5 = 60. Keyin chapdan o‘ngga: 100 − 60 + 20 = 40 + 20 = 60.",
                            ),
                            q(
                                "x · 8 = 104 tenglamadan x ning qiymatini toping.",
                                "13",
                                ["12", "14", "96"],
                                "Noma’lum ko‘paytuvchini topish uchun ko‘paytmani ma’lum ko‘paytuvchiga bo‘lamiz: x = 104 : 8 = 13.",
                            ),
                            q(
                                "a = 15 bo‘lganda «6 · a − 25» harfli ifodaning qiymati nechaga teng?",
                                "65",
                                ["75", "55", "115"],
                                "6 × 15 − 25 = 90 − 25 = 65.",
                            ),
                        ],
                    },
                    {
                        "title": "Shkalalar, koordinata burchagi va diagrammalar",
                        "summary": "Asbob shkalasi bo‘linmasini aniqlash, nuqta koordinatalari va ustunli diagrammalarni tahlil qilish.",
                        "book_page": "152–167-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Chizg‘ich, termometr, soat va tarozi yuzasidagi teng bo‘linmalar va sonlar tizimi shkala deb ataladi. Ikki qo‘shni chiziqcha orasidagi qiymatni (bo‘linma qiymatini) bilish ko‘rsatkichni xatosiz o‘qishga yordam beradi.",
                            "Tekislikda nuqta o‘rnini aniqlash uchun o‘zaro perpendikulyar ikki nur — gorizontal (x) va vertikal (y) nurlardan tuzilgan koordinata burchagi ishlatiladi. Nuqta koordinatasi (x; y) ko‘rinishida yoziladi: avval gorizontal o‘qdagi son, keyin vertikal o‘qdagi son aytiladi.",
                            "Jadvallar, piktogrammalar va ustunli yoki doiraviy diagrammalar ma’lumotlarni ko‘rgazmali taqqoslash imkonini beradi: eng baland ustun eng katta qiymatni, eng past ustun esa eng kichik qiymatni ifodalaydi.",
                        ],
                        "key_rules": [
                            "Shkala bo‘linmasi qiymati — ikki qo‘shni belgi orasidagi masofaga mos keluvchi miqdor.",
                            "Koordinata burchagida nuqta (x; y) juftligi bilan yoziladi: birinchi gorizontal, ikkinchi vertikal koordinata.",
                            "Ustunli diagrammada ustunlar balandligi miqdorlarni tez taqqoslashga xizmat qiladi.",
                        ],
                        "examples": [
                            {"title": "Koordinata (155-bet)", "text": "A(4; 2) nuqtani topish uchun o‘ngga 4 birlik, yuqoriga 2 birlik yuriladi."},
                            {"title": "Diagramma tahlili (159-bet)", "text": "Sinf to‘garaklarida: Shaxmat — 12 nafar, Suzish — 9 nafar, Rasm — 7 nafar; jami 28 o‘quvchi."},
                        ],
                        "quiz": [
                            q(
                                "Koordinata burchagida M(5; 3) nuqtaning birinchi va ikkinchi sonlari nimani bildiradi?",
                                "Gorizontal o‘q bo‘yicha 5 birlik o‘ngga, vertikal o‘q bo‘yicha 3 birlik yuqoriga",
                                ["Gorizontal o‘q bo‘yicha 3 birlik, vertikal o‘q bo‘yicha 5 birlik", "Ikkalasi ham pastga yurishni", "5 + 3 = 8 nuqtani"],
                                "155-betga ko‘ra, koordinata juftligida birinchi son gorizontal (x), ikkinchi son vertikal (y) o‘qdan olinadi.",
                            ),
                            q(
                                "Chizg‘ich, termometr va spidometrdagi sonli bo‘linmalar qatori nima deb ataladi?",
                                "Shkala",
                                ["Paletka", "Tenglama", "Kasr"],
                                "153-betga ko‘ra, o‘lchov asboblaridagi bo‘linmalar tizimi shkala deb ataladi.",
                            ),
                            q(
                                "Ustunli diagrammada sport to‘garagiga 15 ta, musiqa to‘garagiga 9 ta, rasm to‘garagiga 11 ta o‘quvchi qatnashishi tasvirlangan. Eng baland va eng past ustunlar orasidagi farq nechta?",
                                "6 ta",
                                ["4 ta", "2 ta", "24 ta"],
                                "Eng baland ustun — 15, eng past ustun — 9. Farqi: 15 − 9 = 6 ta.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bo‘lim bo‘yicha Oraliq nazorat testi: O‘lchovlar, tenglamalar va diagrammalar",
                "midterm_description": "Kattaliklar, Rim raqamlari, amallar tartibi, tenglamalar va ma’lumotlar bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "3 kg 250 g necha grammga teng?",
                        "3250 g",
                        ["325 g", "3025 g", "32500 g"],
                        "1 kg = 1000 g bo‘lgani uchun 3 kg 250 g = 3000 + 250 = 3250 g.",
                    ),
                    q(
                        "(72 + 28) : 4 + 15 × 3 ifodaning qiymatini toping.",
                        "70",
                        ["120", "65", "85"],
                        "(72+28)=100; 100:4=25; 15×3=45; 25+45=70.",
                    ),
                    q(
                        "y : 6 = 45 tenglamadan noma’lum y ni toping.",
                        "270",
                        ["240", "51", "260"],
                        "Noma’lum bo‘linuvchi y = 45 × 6 = 270.",
                    ),
                    q(
                        "Rim raqamlarida yozilgan «XXIV» soni nechaga teng?",
                        "24",
                        ["26", "14", "29"],
                        "XX = 20 va IV = 4; 20 + 4 = 24.",
                    ),
                ],
            },
        ],
        "final_title": "3-sinf «Matematika» fanidan Yakuniy nazorat testi",
        "final_description": "3-sinf «Matematika» darsligining barcha 8 bobi bo‘yicha 30 daqiqalik umumlashtiruvchi imtihon.",
        "final_questions": [
            q(
                "905 − 468 ayirmaning qiymatini hisoblang.",
                "437",
                ["447", "537", "427"],
                "905 − 468 = 437. Tekshirish: 437 + 468 = 905.",
            ),
            q(
                "135 × 6 ko‘paytma nechaga teng?",
                "810",
                ["780", "800", "710"],
                "100×6 + 30×6 + 5×6 = 600 + 180 + 30 = 810.",
            ),
            q(
                "735 : 7 bo‘linmani toping.",
                "105",
                ["15", "150", "115"],
                "735 = 700 + 35; (700 : 7) + (35 : 7) = 100 + 5 = 105.",
            ),
            q(
                "53 ni 6 ga bo‘lganda bo‘linma va qoldiq nechaga teng?",
                "8 (5 qoldiq)",
                ["9 (1 qoldiq)", "7 (11 qoldiq)", "8 (3 qoldiq)"],
                "6 × 8 = 48 va 53 − 48 = 5 (5 < 6). Demak, 8 (5 qoldiq).",
            ),
            q(
                "Tomonlari 14 cm va 9 cm bo‘lgan to‘g‘ri to‘rtburchakning perimetrini toping.",
                "46 cm",
                ["23 cm", "126 cm", "37 cm"],
                "P = 2 × (14 + 9) = 2 × 23 = 46 cm.",
            ),
            q(
                "42 metr matoning 3/7 qismidan ko‘ylak tikildi. Necha metr mato ishlatilgan?",
                "18 metr",
                ["14 metr", "24 metr", "6 metr"],
                "42 : 7 × 3 = 6 × 3 = 18 metr.",
            ),
            q(
                "180 − x = 45 × 2 tenglamadagi x ning qiymatini toping.",
                "90",
                ["135", "270", "80"],
                "45 × 2 = 90; 180 − x = 90  =>  x = 180 − 90 = 90.",
            ),
        ],
    },
    # =========================================================================
    # 2. ONA TILI (3-sinf)
    # =========================================================================
    {
        "grade_number": 3,
        "name": "Ona tili",
        "slug": "3-sinf-ona-tili",
        "icon": "pen-tool",
        "color": "#4F46E5",
        "description": "3-sinf «Ona tili va o‘qish savodxonligi» (1-qism) darsligi asosida imlo, matn tahlili, ma’nodosh so‘zlar, gap turlari va boy lug‘at.",
        "pdf_source": "3-sinf/Ona tili_Darslik (3-sinf)_1-qism.pdf",
        "chapters": [
            {
                "title": "1-bo‘lim. Yurtimiz ko‘rki, zukko bolalar va muloqot imlosi",
                "description": "Mustaqillik maydoni, atoqli otlar, qator undoshlar, «x» va «h» harflari, jamoat transporti va ma’nodosh so‘zlar.",
                "page_range": "5–37-betlar",
                "lessons": [
                    {
                        "title": "Mustaqillik maydoni va atoqli otlarning bosh harf bilan yozilishi",
                        "summary": "Toshkentdagi Mustaqillik maydoni obidalari hamda geografik va tarixiy joy nomlari imlosi.",
                        "book_page": "5–14-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Poytaxtimiz Toshkent shahrining markazida joylashgan Mustaqillik maydoni — yurtimiz ozodligi va tinchligi timsolidir. Maydonga Ezgulik arkasi orqali kiriladi; uning peshtoqida parvozga shaylangan laylaklar va bola ko‘targan Baxtiyor ona haykali (Mustaqillik va ezgulik monumenti) qad rostlagan.",
                            "Tarixiy shaxs yoki muhim voqeaga atab qurilgan yodgorlik monument, binolarni loyihalab bezatadigan usta esa me’mor deb ataladi. Binolarning old tomondagi baland bezakli qismi peshtoq deyiladi.",
                            "Mamlakat, shahar, daryo, maydon va bayram nomlarining birinchi so‘zi doimo bosh harf bilan yoziladi: O‘zbekiston, Toshkent, Zarafshon, Mustaqillik maydoni, Baxtiyor ona haykali.",
                        ],
                        "key_rules": [
                            "Shahar, daryo, maydon va tarixiy inshoot nomlari bosh harf bilan boshlanadi (Mustaqillik maydoni, Ezgulik arkasi).",
                            "Monument — muhim tarixiy voqea yoki shaxs sharafiga o‘rnatilgan muhtasham haykal yoxud inshoot (141-bet).",
                            "Me’mor — binolarni loyihalash va qurish bilan shug‘ullanadigan mutaxassis.",
                        ],
                        "examples": [
                            {"title": "Maydon inshootlari (6-bet)", "text": "Ezgulik arkasi, Mustaqillik va ezgulik monumenti, Senat binosi, Mangu olov."},
                            {"title": "Imlo mashqi (32–33-betlar)", "text": "Toshkent shahri, Zarafshon daryosi, Samarqand viloyati."},
                        ],
                        "quiz": [
                            q(
                                "Mustaqillik maydoniga kiraverishdagi oq ustunli va tepasida laylaklar tasvirlangan inshoot nima deb ataladi (6-bet)?",
                                "Ezgulik arkasi",
                                ["Ko‘hna qal’a darvozasi", "Shahar minorasi", "Koinot kemasi"],
                                "6-betdagi matnga ko‘ra, Mustaqillik maydonining kirish arkasi «Ezgulik arkasi» deb ataladi.",
                            ),
                            q(
                                "Darslik lug‘atiga (141-bet) ko‘ra, binolarni qurish va bezatish ishlari bilan shug‘ullanadigan kishi kim?",
                                "Me’mor",
                                ["Ofitsiant", "Astronom", "Tegirmonchi"],
                                "141-betda me’mor — binolarni qurish, bezatish ishlari bilan shug‘ullanadigan odam deb izohlangan.",
                            ),
                            q(
                                "Quyidagi qatorlarning qaysi birida joy nomlari imlo qoidasiga to‘liq mos yozilgan?",
                                "Toshkent shahri, Mustaqillik maydoni, Zarafshon daryosi",
                                ["toshkent shahri, mustaqillik maydoni, zarafshon daryosi", "Toshkent Shahri, mustaqillik Maydoni, zarafshon Daryosi", "toshkent Shahri, Mustaqillik Maydoni"],
                                "Shahar, maydon va daryo atoqli nomlarining birinchi so‘zi bosh harf bilan, turdosh so‘zlari (shahri, maydoni, daryosi) kichik harf bilan yoziladi.",
                            ),
                        ],
                    },
                    {
                        "title": "G‘aroyib bolalar: qator undoshli so‘zlar hamda «x» va «h» harflari imlosi",
                        "summary": "Vunderkind tushunchasi, bo‘g‘in oxiridagi qator undoshlar va «x» bilan «h» tovushlarini farqlash.",
                        "book_page": "15–22-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "O‘z iste’dodini juda kichik yoshidayoq namoyon etib, tengdoshlaridan tez o‘qiydigan, bir necha tilda so‘zlashadigan yoki murakkab masalalarni yechadigan iste’dodli bolani vunderkind deb atashadi (masalan, 16-betdagi 5 yoshida daqiqasiga 145 ta so‘z o‘qiydigan bolakay haqidagi matn).",
                            "Tilimizda bitta bo‘g‘in oxirida ikkita undosh yonma-yon keladigan qator undoshli so‘zlar ko‘p: do‘st, daraxt, baxt, go‘sht, farzand, baland, xursand. Talaffuzda oxirgi undosh tushib qolsa ham, yozuvda ikkala undosh to‘liq yoziladi!",
                            "Shuningdek, bo‘g‘izda yumshoq aytiladigan «h» (havo, hunar, haykal, mehnat, rahmat) va chuqurroq qattiq aytiladigan «x» (xarita, xazina, xursand, daraxt, tarix) harflarini to‘g‘ri farqlab yozish savodxonlik asosidir.",
                        ],
                        "key_rules": [
                            "Vunderkind — o‘z iste’dodini juda kichik yoshdayoq ko‘rsata boshlagan qobiliyatli bola (142-bet).",
                            "Qator undoshli so‘zlarda tushib qolishga moyil undosh yozuvda saqlanadi: daraxt, do‘st, farzand, g‘isht, baxt.",
                            "«h» va «x» ma’noni farqlaydi: xol (yuzdagi xol) — hol (ahvol); shox (daraxt shoxi) — shoh (podshoh).",
                        ],
                        "examples": [
                            {"title": "Qator undoshlar (16-bet)", "text": "do‘st-lik, da-raxt, xur-sand, ba-land, far-zand."},
                            {"title": "«x» va «h» imlosi (19-bet)", "text": "xushxabar, xazina, xarita (x bilan); mehribon, sayohat, mahorat (h bilan)."},
                        ],
                        "quiz": [
                            q(
                                "Iste’dodini juda kichik yoshidayoq ko‘rsata boshlagan bola darslik lug‘atida (142-bet) qanday ataladi?",
                                "Vunderkind",
                                ["Yo‘lovchi", "Chimxo‘r", "Yayov"],
                                "142-betga ko‘ra, vunderkind — iste’dodini juda kichik yoshdayoq ko‘rsata boshlagan bola.",
                            ),
                            q(
                                "Qator undoshli so‘zlarning barchasi TO‘G‘RI yozilgan javobni toping.",
                                "daraxt, do‘st, farzand, xursand",
                                ["darax, do‘s, farzan, xursan", "daraht, do‘st, farzant, hursand", "daraxt, dost, farzand, hursan"],
                                "Yozuvda so‘z oxiridagi qator undoshlar (xt, st, nd) tushirilmay yoziladi va «xursand» «x» bilan boshlanadi.",
                            ),
                            q(
                                "Qaysi qatordagi barcha so‘zlarda nuqtalar o‘rniga «h» harfi qo‘yiladi?",
                                "me...nat, ra...mat, sayo...at, ...unar",
                                ["...arita, ...azina, dara...t, tari...", "...ursand, ...at, ...abar, ...o‘roz", "sho... (daraxt shoxi), ...olva"],
                                "Mehnat, rahmat, sayohat, hunar so‘zlarining barchasi «h» harfi bilan yoziladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Jamoat transporti va Baraka daryosi: ma’nodosh so‘zlar",
                        "summary": "Metro va avtobus madaniyati, Zarafshon — baraka daryosi hamda ma’nodosh (sinonim) so‘zlar.",
                        "book_page": "23–37-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Avtobus, tramvay, trolleybus va yer ostida elektr toki bilan harakatlanadigan temiryo‘l — metro shahar aholisiga xizmat qiluvchi jamoat transportidir. Transportda chiqayotgan yo‘lovchiga avval yo‘l berish va kattalarga joy bo‘shatish yo‘lovchi madaniyatidir.",
                            "«Baraka daryosi» mavzusida yurtimizning qadimiy vohalariga hayot bag‘ishlovchi Zarafshon («oltin sochuvchi») daryosi, uning zilol suvi va to‘g‘onlari haqida so‘z boradi.",
                            "Shakli har xil bo‘lsa-da, bir xil yoki o‘zaro juda yaqin ma’noni bildiradigan so‘zlar ma’nodosh so‘zlar deyiladi: masalan, zilol — tiniq, yiroq — uzoq — olis, mamnun — xursand, yayov — piyoda, o‘lka — yurt — Vatan.",
                        ],
                        "key_rules": [
                            "Metro — yer ostiga qurilgan, elektr poyezdlari qatnaydigan shahar transporti (141-bet).",
                            "Ma’nodosh so‘zlar bir umumiy ma’noni turli bo‘yoqdorlik bilan ifodalab, nutqni boyitadi.",
                            "Zilol — juda tiniq; Mamnun — xursand, minnatdor; Yayov — piyoda (141–142-betlar).",
                        ],
                        "examples": [
                            {"title": "Ma’nodoshlar qatori (37-bet)", "text": "go‘zal — chiroyli — suluv — ko‘rkam; katta — ulkan — bahaybat."},
                            {"title": "Lug‘at ishi", "text": "To‘g‘on — suv oqimini boshqarish uchun xizmat qiladigan inshoot."},
                        ],
                        "quiz": [
                            q(
                                "«Mamnun» so‘zining ma’nodoshi (sinonimi) qaysi qatorda to‘g‘ri berilgan?",
                                "Xursand, minnatdor",
                                ["Xafa, g‘amgin", "Uzoq, yiroq", "Sekin, sust"],
                                "141-betga ko‘ra, mamnun — xursand, minnatdor ma’nosini bildiradi.",
                            ),
                            q(
                                "Yer ostiga qurilgan va elektr poyezdlari qatnaydigan jamoat transporti nima deb ataladi?",
                                "Metro",
                                ["Parovoz", "Yelkanli kema", "Raketa"],
                                "141-betdagi lug‘atda metro — yer ostiga qurilgan, elektr poyezdlari yuradigan temiryo‘l deb ta’riflangan.",
                            ),
                            q(
                                "«Yayov» va «zilol» so‘zlarining ma’nolari to‘g‘ri ko‘rsatilgan qatorni toping.",
                                "Yayov — piyoda; zilol — juda tiniq",
                                ["Yayov — otliq; zilol — loyqa", "Yayov — uchuvchi; zilol — sho‘r", "Yayov — suzuvchi; zilol — qorong‘i"],
                                "142-betga ko‘ra, yayov — piyoda, zilol — juda ham tiniq (suvga nisbatan).",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bo‘lim bo‘yicha Oraliq nazorat testi: Imlo va ma’nodosh so‘zlar",
                "midterm_description": "Atoqli otlar, qator undoshlar, «x»/«h» imlosi va ma’nodosh so‘zlar bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Madrasa, masjid yoki arkaning old tomonidagi serhasham baland qismi nima deyiladi (141-bet)?",
                        "Peshtoq",
                        ["Paluba", "Machta", "Vagon"],
                        "141-betga ko‘ra, peshtoq — binolarning old tomondagi serhasham yuqori qismidir.",
                    ),
                    q(
                        "Quyidagi so‘z juftliklarining qaysi biri MA’NODOSH (sinonim) so‘zlar emas?",
                        "Issiq — sovuq",
                        ["Sinchkov — kuzatuvchan", "Navqiron — yosh", "Poyonsiz — cheksiz"],
                        "«Issiq — sovuq» qarama-qarshi (zid) ma’noli so‘zlardir; qolgan uch juftlik ma’nodosh.",
                    ),
                    q(
                        "«Mangu olov» birikmasidagi «mangu» so‘zi qanday ma’noni anglatadi?",
                        "Abadiy, oxiri yo‘q",
                        ["Vaqtinchalik, bir kunlik", "Sovuq, muzlagan", "Kichkina, ko‘rinmas"],
                        "141-betdagi lug‘atga ko‘ra, mangu — abadiy, oxiri yo‘q.",
                    ),
                    q(
                        "Suv oqimini to‘sib va boshqarib turish uchun qurilgan maxsus inshoot nima deb ataladi?",
                        "To‘g‘on",
                        ["G‘alvir", "Tegirmon", "Qopqon"],
                        "142-betga ko‘ra, to‘g‘on — suv oqimini boshqarish uchun xizmat qiladigan qurilma.",
                    ),
                ],
            },
            {
                "title": "2-bo‘lim. Yer kurrasi mo‘jizalari va gap turlari",
                "description": "Antarktida va dunyo okeanlari, gapning maqsadga ko‘ra turlari, O‘zbekiston tabiati va salomatlik.",
                "page_range": "38–68-betlar",
                "lessons": [
                    {
                        "title": "Antarktida — muz saltanati va gapning ifoda maqsadiga ko‘ra turlari",
                        "summary": "Janubiy qutb tabiati hamda darak, so‘roq, buyruq va his-hayajon gaplar.",
                        "book_page": "38–43-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Antarktida — Yerning eng janubida joylashgan, qalin muz qalqoni bilan qoplangan sovuq materikdir. U yerda doimiy aholi yashamaydi, faqat turli mamlakat olimlari ilmiy stansiyalarda tabiat va iqlimni tadqiq etadilar.",
                            "Nutqimizdagi gaplar ifoda maqsadiga ko‘ra turlicha bo‘ladi: biror voqea-hodisa haqida xabar beruvchi gap darak gap deyiladi va oxiriga nuqta (.) qo‘yiladi («Antarktidada imperator pingvinlari yashaydi.»).",
                            "Javob olish maqsadida so‘ralgan gap so‘roq gap bo‘lib, oxiriga so‘roq belgisi (?) qo‘yiladi. Iltimos, maslahat yoki buyruqni bildirgan gap buyruq gap, kuchli hayrat yoki quvonch bilan aytilgan gap esa his-hayajon (undov) gap bo‘lib, oxiriga undov belgisi (!) qo‘yiladi.",
                        ],
                        "key_rules": [
                            "Darak gap oxiriga nuqta (.), so‘roq gap oxiriga so‘roq belgisi (?) qo‘yiladi.",
                            "Kuchli his-hayajon bilan aytilgan gaplar oxiriga undov belgisi (!) qo‘yiladi.",
                            "Har bir yangi gap bosh harf bilan boshlanadi.",
                        ],
                        "examples": [
                            {"title": "Gaplarni farqlash (35, 41-betlar)", "text": "Antarktida — eng sovuq qit’a. (darak) U yerda kimlar ishlaydi? (so‘roq) Tabiatimizni ko‘z qorachig‘idek asrang! (buyruq-xitob)."},
                            {"title": "Muzlik hayoti", "text": "Pingvinlar ucha olmaydi, ammo muzdek okean suvida juda mohir suzadi."},
                        ],
                        "quiz": [
                            q(
                                "«Antarktidada qaysi qushlar qahraton sovuqqa chidab yashaydi?» — bu gap ifoda maqsadiga ko‘ra qanday gap?",
                                "So‘roq gap",
                                ["Darak gap", "Buyruq gap", "So‘z birikmasi"],
                                "Noma’lum narsani bilish uchun so‘ralgan va oxiriga (?) qo‘yilgan gap so‘roq gapdir.",
                            ),
                            q(
                                "«Yurtimiz osmoni doimo musaffo bo‘lsin!» gapi oxiriga nima uchun undov belgisi qo‘yilgan?",
                                "Kuchli his-hayajon va ezgu tilak bilan aytilgani uchun",
                                ["Savol so‘ralayotgani uchun", "Gap hali tugamagani uchun", "Raqamlar qatnashgani uchun"],
                                "Kuchli his-hayajon, xitob va tilak bildirgan gaplar oxiriga undov belgisi (!) qo‘yiladi.",
                            ),
                            q(
                                "Antarktida materigi yuzasi asosan nima bilan qoplangan?",
                                "Qalin muzliklar bilan",
                                ["Tropik palma o‘rmonlari bilan", "Paxta dalalari bilan", "Qaynoq qum sahrolari bilan"],
                                "38–40-betlardagi «Antarktida – muz saltanati» matnida materik qalin muz bilan qoplangani bayon etilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Dunyo okeanlari hamda miqdor va hajm-o‘lchov so‘zlari",
                        "summary": "Tinch, Atlantika, Hind va Shimoliy Muz okeanlari, orol tushunchasi va sifatlovchi so‘zlar.",
                        "book_page": "44–52-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yer sharidagi eng ulkan suv havzasi okean deyiladi. Sayyoramizda Tinch okeani (eng kattasi va chuquri), Atlantika okeani, Hind okeani va Shimoliy Muz okeani (eng kichigi va sovug‘i) tutashib, Dunyo okeanini hosil qiladi (zamonaviy xaritalarda Janubiy okean ham ajratiladi).",
                            "Hamma tomoni okean, dengiz, daryo yoki ko‘l suvi bilan o‘ralgan quruqlik bo‘lagi orol deb ataladi. Kemaning taxta qoplangan ustki sahni paluba, yelkan va signal uchun o‘rnatilgan baland ustuni esa machta deyiladi.",
                            "Matnlarda narsaning hajmi, o‘lchami va belgisini bildiruvchi so‘zlar (ulkan, chuqur, poyonsiz, mayda, zilol, sho‘r) qanday? so‘rog‘iga javob bo‘lib, tasvirni aniq va jonli qiladi.",
                        ],
                        "key_rules": [
                            "Okean — Yer sharidagi eng katta suv havzasi; Orol — hamma tomoni suv bilan o‘ralgan quruqlik (141-bet).",
                            "Okean nomlari bosh harf bilan yoziladi: Tinch okeani, Atlantika okeani, Hind okeani, Shimoliy Muz okeani.",
                            "Narsaning belgi va hajm-o‘lchovini bildiruvchi so‘zlar «qanday?», «qanaqa?» so‘roqlariga javob bo‘ladi.",
                        ],
                        "examples": [
                            {"title": "Hajm-o‘lchov so‘zlari (48-bet)", "text": "poyonsiz okean, ulkan kit, chuqur botiq, mitti chig‘anoq."},
                            {"title": "Lug‘atdan (141-bet)", "text": "Mollyuska — chig‘anoq ichida yashaydigan umurtqasiz yumshoq tanli dengiz jonivori."},
                        ],
                        "quiz": [
                            q(
                                "Hamma tomoni okean, dengiz, daryo yoki ko‘l suvi bilan o‘ralgan quruqlik nima deb ataladi (141-bet)?",
                                "Orol",
                                ["Sahro", "Qoya", "To‘g‘on"],
                                "141-betga ko‘ra, orol — hamma tomoni suv bilan o‘ralgan quruqlikdir.",
                            ),
                            q(
                                "Yer yuzidagi eng katta okean qaysi?",
                                "Tinch okeani",
                                ["Shimoliy Muz okeani", "Orol dengizi", "Aydarko‘l"],
                                "Dunyo okeanlari ichida eng kattasi va eng chuquri Tinch okeanidir.",
                            ),
                            q(
                                "Kemaning qoq o‘rtasiga yelkan osish va signal berish uchun o‘rnatilgan baland ustun nima deyiladi?",
                                "Machta",
                                ["Vagon", "Tegirmon", "Peshtoq"],
                                "141-betdagi lug‘atga ko‘ra, kemaning markaziy yelkan ustuni machta deb ataladi.",
                            ),
                        ],
                    },
                    {
                        "title": "O‘zbekistonning o‘ziga xos tabiati va salomatlik garovi",
                        "summary": "Yurtimizning to‘rt fasli, tog‘-u cho‘llari hamda chiniqish va tozalik qoidalari.",
                        "book_page": "53–68-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "O‘zbekiston tabiati betakror va rang-barang: u yerda qorli Chimyon va Hisor tog‘lari, bepoyon Qizilqum sahrosi, yam-yashil Farg‘ona, Zarafshon va Xorazm vohalari mavjud. O‘simligi juda kam, suvsiz bepoyon dasht sahro (cho‘l), tik ko‘tarilgan qattiq tosh cho‘qqi esa qoya deyiladi.",
                            "«Salomatlik garovi» bo‘limida inson o‘z sog‘lig‘ini bolalikdan asrashi — ertalabki badantarbiya, toza havoda sayr qilish, me’yorida ovqatlanish va qo‘l-yuzni ozoda saqlash muhimligi tushuntiriladi.",
                            "Matn ustida ishlaganda har bir abzasdagi asosiy fikrni topish va notanish so‘zlar ma’nosini lug‘atdan aniqlash o‘qish savodxonligini yuksaltiradi.",
                        ],
                        "key_rules": [
                            "Sahro — o‘simligi juda kam, suvsiz bepoyon cho‘l; Qoya — qattiq jinslardan iborat tik cho‘qqi (141-bet).",
                            "Noyob — juda kam uchraydigan, bebaho va asrab-avaylanadigan narsa yoki jonivor.",
                            "Matndagi har bir yangi fikr xatboshi (abzas) bilan ajratib yoziladi.",
                        ],
                        "examples": [
                            {"title": "So‘z izohi (141-bet)", "text": "Qiyg‘os gullamoq — bog‘dagi daraxtlarning birdaniga avj olib gullashi."},
                            {"title": "Zid ma’noli juftliklar", "text": "issiq — sovuq, baland — past, sog‘lom — xasta, tezkor — sust."},
                        ],
                        "quiz": [
                            q(
                                "Darslik lug‘atida «bebaho, juda kam uchraydigan» ma’nosini bildiruvchi so‘z qaysi?",
                                "Noyob",
                                ["Qalbaki", "Rangpar", "Yayov"],
                                "141-betga ko‘ra, noyob — bebaho, kam uchraydigan degan ma’noni bildiradi.",
                            ),
                            q(
                                "Daraxt va gullarning bahorda hammasi birdaniga avj olib ochilishi qaysi so‘z bilan ifodalanadi?",
                                "Qiyg‘os",
                                ["To‘fon", "Rangpar", "Chimxo‘r"],
                                "141-betga ko‘ra, qiyg‘os — hammasi birdaniga, avj bilan (ko‘proq gullashga nisbatan).",
                            ),
                            q(
                                "O‘simligi juda kam, suvsiz bepoyon dasht va cho‘l nima deb ataladi?",
                                "Sahro",
                                ["Orol", "Qo‘riqxona", "Tomorqa"],
                                "141-betdagi lug‘atga ko‘ra, sahro — o‘simligi juda kam, suvsiz bepoyon dasht, cho‘l.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bo‘lim bo‘yicha Oraliq nazorat testi: Matn tahlili va gap turlari",
                "midterm_description": "Gapning maqsadga ko‘ra turlari, okeanlar, tabiat va lug‘at boyligi yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Chig‘anoq ichida yashaydigan yumshoq tanli umurtqasiz dengiz jonivori nima deb ataladi (141-bet)?",
                        "Mollyuska",
                        ["Burgut", "Jayron", "Kapalak"],
                        "141-betdagi lug‘atda mollyuska — chig‘anoq ichida bo‘ladigan umurtqasiz yumshoq tanli jonivor deb berilgan.",
                    ),
                    q(
                        "«Haqiqiy emas; soxta, yasama» ma’nosini anglatadigan so‘zni toping.",
                        "Qalbaki",
                        ["Noyob", "Mangu", "Zilol"],
                        "141-betga ko‘ra, qalbaki — haqiqiy emas, soxta, yasama.",
                    ),
                    q(
                        "Shiddatli bo‘ron va kuchli dovul bir so‘z bilan qanday nomlanadi (142-bet)?",
                        "To‘fon",
                        ["Shabada", "Qiyg‘os", "Ziyofat"],
                        "142-betga ko‘ra, to‘fon — shiddatli bo‘ron, dovul.",
                    ),
                    q(
                        "Quyidagi gaplardan qaysi biri DARAK gap hisoblanadi?",
                        "O‘zbekiston to‘rt fasli aniq namoyon bo‘ladigan serquyosh o‘lkadir.",
                        ["Siz Tinch okeani haqida nimalarni bilasiz?", "Suvni aslo isrof qilmang!", "Oh, tog‘ havosi qanday musaffo!"],
                        "Tinch ohangda xabar bildirib, oxiriga nuqta qo‘yilgan gap darak gapdir.",
                    ),
                ],
            },
            {
                "title": "3-bo‘lim. Sog‘lom hayot, ekologik madaniyat va tibbiy savodxonlik",
                "description": "Vitaminlar va oqsil, tabiatni asrash va qo‘riqxonalar, viruslar, vaksina va pandemiya tushunchalari.",
                "page_range": "69–101-betlar",
                "lessons": [
                    {
                        "title": "Vitaminlar, oqsil va foydali oziqlanish",
                        "summary": "A, B, C, D vitaminlarining vazifasi, oqsilga boy mahsulotlar va ovqatlanish odati.",
                        "book_page": "69–76-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Inson tanasi baquvvat bo‘lib o‘sishi uchun oqsil (go‘sht, tuxum, sut, tvorog, dukkaklilar) hamda turli vitaminlar zarur. A vitamini (sabzi, o‘rik) ko‘z nurini ravshan qiladi; C vitamini (na’matak, limon, bulg‘or qalampiri) shamollashdan himoyalaydi; D vitamini esa suyaklarni mustahkamlaydi.",
                            "Ovqatni juda kam va tanlab-tanlab oz-ozdan yeydigan bolani chimxo‘r deyishadi. Chimxo‘rlik yoki faqat gazli ichimlik va chipslar bilan cheklanish organizmni kuchsizlantiradi.",
                            "Sutdan tayyorlanadigan tvorog va qatiq suyak va tishlar uchun eng foydali mahsulotlardir; tez ayniydigan oziq-ovqatlar esa muzlatkich yoki sovitkichda saqlanadi.",
                        ],
                        "key_rules": [
                            "Oqsil — tana hujayralari va muskullari o‘sishi uchun eng muhim modda (141-bet).",
                            "Vitamin — inson va hayvon organizmi sog‘lom ishlashi uchun zarur moddalar (142-bet).",
                            "Chimxo‘r — ovqatni tanlab, juda oz-oz yeydigan kishi.",
                        ],
                        "examples": [
                            {"title": "Vitamin manbalari (70-bet)", "text": "Sabzi va qovoqda A vitamini, sitrus mevalar va na’matakda C vitamini mo‘l."},
                            {"title": "Imlo diqqati", "text": "tvo-rog, muz-lat-kich, so-vit-kich, vi-ta-min."},
                        ],
                        "quiz": [
                            q(
                                "Tana va muskullar o‘sishi uchun sut, tvorog, tuxum va go‘sht tarkibida bo‘ladigan eng zarur modda nima (141-bet)?",
                                "Oqsil",
                                ["Xlor", "Kunjara", "Ozon"],
                                "141-betdagi lug‘atda oqsil — tana uchun eng kerakli, muhim modda deb izohlangan.",
                            ),
                            q(
                                "Ovqatni tanlab, oz-ozdan yeydigan odat darslik lug‘atida (142-bet) qanday ataladi?",
                                "Chimxo‘r",
                                ["Tejamkor", "Tirishqoq", "Sinchkov"],
                                "142-betga ko‘ra, chimxo‘r — ovqatni tanlab, oz-oz yeydigan.",
                            ),
                            q(
                                "Tez ayniydigan oziq-ovqat mahsulotlarini past haroratda buzilmasdan saqlaydigan uy jihozi qaysi?",
                                "Muzlatkich (sovitkich)",
                                ["Tegirmon", "Moyjuvoz", "G‘alvir"],
                                "141-betga ko‘ra, muzlatkich — oziq-ovqatlarni past haroratda saqlaydigan qurilma.",
                            ),
                        ],
                    },
                    {
                        "title": "Tabiatni asraymiz: qo‘riqxonalar va ozon qatlami",
                        "summary": "Qo‘riqxona ahamiyati, noyob hayvon va o‘simliklarni himoyalash hamda toza havo.",
                        "book_page": "77–84-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Noyob o‘simlik va hayvon turlarini qirilib ketishdan saqlab qolish uchun davlat tomonidan alohida himoyaga olingan tabiiy hududlar — qo‘riqxonalar tashkil etiladi. Qo‘riqxonada ov qilish, daraxt kesish va tabiatga zarar yetkazish qat’iyan taqiqlanadi.",
                            "Yer atmosferasining yuqori qismida kislorodning o‘ziga xos ko‘rinishi bo‘lgan ozon qatlami mavjud bo‘lib, u Yerdagi barcha tirik jonzotlarni Quyoshning zararli nurlaridan qalqon kabi himoya qiladi.",
                            "Hech narsani e’tibordan qoldirmaydigan sinchkov o‘quvchi tabiatdagi har bir mitti nihol va qush uyasini avaylaydi, chunki tabiatni asrash — o‘z kelajagimizni asrashdir.",
                        ],
                        "key_rules": [
                            "Qo‘riqxona — davlat tomonidan ajratilgan, ilmiy va tabiiy ahamiyatga ega muhofaza qilinadigan hudud (141-bet).",
                            "Ozon — kislorodning bir ko‘rinishi bo‘lib, Yerni zararli nurlardan asrovchi qatlam hosil qiladi.",
                            "Qopqon — yovvoyi jonivorlarni tutish uchun qo‘yiladigan tuzoq (qo‘riqxonalarda qat’iyan taqiqlanadi).",
                        ],
                        "examples": [
                            {"title": "Yurtimiz qo‘riqxonalari", "text": "Zomin, Chatqol, Surxon va Hisor qo‘riqxonalarida qor qoploni, buxoro bug‘usi va archazorlar asraladi."},
                            {"title": "So‘z tarkibi", "text": "qo‘riq + xona = qo‘riqxona; tabiat + shunos = tabiatshunos."},
                        ],
                        "quiz": [
                            q(
                                "Davlat tomonidan ajratilgan va noyob o‘simlik-hayvonlari qat’iy muhofaza qilinadigan tabiiy hudud nima deb ataladi?",
                                "Qo‘riqxona",
                                ["Tegirmon", "Mirshabxona", "Tomorqa"],
                                "141-betga ko‘ra, qo‘riqxona — davlat tomonidan ajratilgan, muhofaza etiladigan tabiiy hudud.",
                            ),
                            q(
                                "Kislorodning bir ko‘rinishi bo‘lgan va o‘ziga xos hidli gaz (Yerni zararli nurlardan himoyalovchi qatlam) qanday nomlanadi?",
                                "Ozon",
                                ["Kunjara", "Tvorog", "Suli"],
                                "141-betdagi lug‘atga ko‘ra, ozon — kislorodning bir ko‘rinishi, o‘ziga xos hidi bo‘lgan gaz.",
                            ),
                            q(
                                "«Hech narsani e’tibordan qoldirmaydigan, kuzatuvchan» ma’nosini bildiruvchi so‘zni toping.",
                                "Sinchkov",
                                ["O‘yinqaroq", "Xasis", "Chimxo‘r"],
                                "141-betga ko‘ra, sinchkov — hech narsani e’tibordan qoldirmaydigan.",
                            ),
                        ],
                    },
                    {
                        "title": "Virus nima? Vaksina, pandemiya va gigiyena",
                        "summary": "Ko‘zga ko‘rinmas viruslar, vaksina orqali emlash hamda yuqumli kasalliklardan saqlanish.",
                        "book_page": "85–93-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Virus — oddiy ko‘z bilan ham, oddiy lupa bilan ham ko‘rib bo‘lmaydigan, faqat kuchli elektron mikroskopda ko‘rinadigan kasallik qo‘zg‘atuvchi juda mayda zarrachadir (masalan, gripp yoki COVID-19 virusi).",
                            "Yuqumli kasallikning bir necha mamlakat va qit’alarga yoppasiga tarqalishi pandemiya deb ataladi. Bunday kasalliklarning oldini olish va organizmda himoya hosil qilish uchun shifokorlar maxsus emdori — vaksina qo‘llaydilar.",
                            "Qo‘llarni tez-tez sovunlab yuvish, aksirganda og‘iz-burunni ro‘molcha yoki tirsak bilan to‘sish, xonani shamollatish va vitaminli ovqatlanish viruslardan himoyalanishning eng samarali yo‘lidir.",
                        ],
                        "key_rules": [
                            "Virus — ko‘zga ko‘rinmas, kasallik qo‘zg‘atuvchi mikroorganizm (142-bet).",
                            "Vaksina — yuqumli kasallikning oldini olishda ishlatiladigan emdori.",
                            "Pandemiya — yuqumli kasallikning ko‘plab mamlakat va qit’alarda keng tarqalishi (141-bet).",
                        ],
                        "examples": [
                            {"title": "Tibbiy atamalar (141–142-betlar)", "text": "Virus -> kasallik qo‘zg‘atuvchi; Vaksina -> emdori; Immunitet -> tana himoyasi."},
                            {"title": "Kundalik qoida", "text": "Maktab va jamoat joyidan uyga qaytgach, qo‘llarni sovunlab yuvish virus yuqishini keskin kamaytiradi."},
                        ],
                        "quiz": [
                            q(
                                "Yuqumli kasallikning oldini olish uchun qo‘llaniladigan maxsus emdori nima deb ataladi (142-bet)?",
                                "Vaksina",
                                ["Molekula", "Kunjara", "G‘alvir"],
                                "142-betga ko‘ra, vaksina — yuqumli kasallikning oldini olish va davolashda ishlatiladigan emdori.",
                            ),
                            q(
                                "Yuqumli kasallikning bir necha mamlakat yoki qit’ada yoppasiga tarqalishi nima deyiladi (141-bet)?",
                                "Pandemiya",
                                ["Poyga", "Ziyofat", "Qarorgoh"],
                                "141-betdagi lug‘atda pandemiya — yuqumli kasallikning bir necha mamlakat yoki qit’ada yoppasiga tarqalishi deb ko‘rsatilgan.",
                            ),
                            q(
                                "Viruslardan himoyalanishning eng to‘g‘ri kundalik qoidasi qaysi?",
                                "Qo‘llarni sovunlab yuvish, xonani shamollatish va aksirganda og‘iz-burunni to‘sish",
                                ["Yuvilmagan mevalarni yeyish", "Qishda ham muzdek suv ichish", "Xonani hech qachon shamollatmaslik"],
                                "Shaxsiy gigiyena va toza havo virusli kasalliklar yuqishining oldini oladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bo‘lim bo‘yicha Oraliq nazorat testi: Salomatlik va ekologiya",
                "midterm_description": "Vitaminlar, qo‘riqxonalar va tibbiy atamalar imlosi hamda ma’nosi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Moddaning kimyoviy xossalarini o‘zida saqlaydigan eng kichik zarrachasi lug‘atda (141-bet) nima deb atalgan?",
                        "Molekula",
                        ["Piramida", "Paluba", "Tegirmon"],
                        "141-betga ko‘ra, molekula — moddaning kimyoviy xossalarini namoyon qiladigan eng kichik zarrachasi.",
                    ),
                    q(
                        "Ko‘zga ko‘rinmas, kasallik qo‘zg‘atuvchi zarracha qanday nomlanadi?",
                        "Virus",
                        ["Vitamin", "Oqsil", "Sotix"],
                        "142-betga ko‘ra, virus — ko‘zga ko‘rinmas, kasallik qo‘zg‘atuvchi mikroorganizm.",
                    ),
                    q(
                        "«Chek qo‘ymoq» iborasining lug‘aviy ma’nosi nima (142-bet)?",
                        "Tugatmoq, to‘xtatmoq",
                        ["Boshlamoq, davom ettirmoq", "Uxlamoq", "Rasm chizmoq"],
                        "142-betdagi lug‘atga ko‘ra, chek qo‘ymoq — tugatmoq demakdir.",
                    ),
                    q(
                        "Qo‘riqxona hududida qaysi harakatga ruxsat berilmaydi?",
                        "Hayvonlarni ovlash va daraxtlarni kesishga",
                        ["Ilmiy kuzatish olib borishga", "Noyob turlarni ko‘paytirishga", "Tabiatni muhofaza qilishga"],
                        "Qo‘riqxona tabiat boyliklarini daxlsiz saqlash va ilmiy o‘rganish uchun tashkil etiladi.",
                    ),
                ],
            },
            {
                "title": "4-bo‘lim. Mehnatsevarlik, tejamkorlik va koinot sirlari",
                "description": "Dangasalikdan qochish, jamg‘arma va moliyaviy savodxonlik, tomorqa va yetti xazina hamda Qizil sayyora — Mars.",
                "page_range": "102–142-betlar",
                "lessons": [
                    {
                        "title": "Dangasalik — yomon illat va Jamg‘arma pullarim",
                        "summary": "Tirishqoqlik fazilati, tejamkorlik bilan xasislik farqi va jamg‘arma yig‘ish madaniyati.",
                        "book_page": "102–120-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Mehnatdan qochish va vaqtni faqat o‘yinqaroqlik bilan o‘tkazish — dangasalik bo‘lib, insonni maqsadidan uzoqlashtiradi. Aksincha, tirishqoq va tiyrak o‘quvchi har bir vazifani o‘z vaqtida puxta bajarib, ustoz va ota-onasining olqishiga («tasanno»siga) sazovor bo‘ladi.",
                            "«Jamg‘arma pullarim» mavzusi bolalarga ilk moliyaviy savodxonlikni o‘rgatadi: pul — xarid vaqtida mahsulot yoki xizmat evaziga beriladigan to‘lov vositasidir. Ota-ona bergan cho‘ntak pulini keraksiz narsalarga sarflamay, foydali kitob yoki kerakli buyum uchun yig‘ib borish tejamkorlik deyiladi.",
                            "Biroq tejamkorlikni xasislik (qizg‘anchiqlik) bilan adashtirmaslik kerak: tejamkor inson ne’matni isrof qilmaydi va muhtojga yordam beradi, xasis esa hech kimga hech narsa bergisi kelmaydigan ziqna kishidir.",
                        ],
                        "key_rules": [
                            "Tejamkor — narsani va mablag‘ni isrof qilmasdan oqilona ishlatadigan kishi (142-bet).",
                            "Xasis — birovga narsa yoki yordam bergisi kelmaydigan qizg‘anchiq, ziqna odam.",
                            "Tirishqoq — g‘ayratli, mehnatsevar; Tasanno — maqtov, olqish.",
                        ],
                        "examples": [
                            {"title": "Zid ma’noli sifatlar", "text": "mehnatkash — dangasa; saxiy — xasis; tejamkor — isrofgar."},
                            {"title": "So‘z tarkibi", "text": "jamg‘ar + ma = jamg‘arma; tejam + kor = tejamkor."},
                        ],
                        "quiz": [
                            q(
                                "Biror narsani uvol qilmasdan, o‘ylab va tejab ishlatadigan kishi qanday ataladi (142-bet)?",
                                "Tejamkor",
                                ["O‘yinqaroq", "Xasis", "Chimxo‘r"],
                                "142-betga ko‘ra, tejamkor — biror narsani tejab ishlatadigan aqlli kishi.",
                            ),
                            q(
                                "«Tasanno» so‘zining ma’nosi qaysi javobda to‘g‘ri ko‘rsatilgan?",
                                "Maqtov, olqish",
                                ["Jazo, tanbeh", "Topishmoq, jumboq", "Sovuq shamol"],
                                "142-betdagi lug‘atga ko‘ra, tasanno — maqtov, olqish.",
                            ),
                            q(
                                "Vaqtini dars o‘rniga faqat turli o‘yinlarga sarflaydigan bola lug‘atda qanday nomlangan?",
                                "O‘yinqaroq",
                                ["Tirishqoq", "Sinchkov", "Sardor"],
                                "142-betga ko‘ra, o‘yinqaroq — vaqtini turli o‘yinlar bilan o‘tkazadigan, o‘yinga berilgan bola.",
                            ),
                        ],
                    },
                    {
                        "title": "Tomorqa va Yetti xazina — ro‘zg‘or barakasi",
                        "summary": "Hovli tomorqasi, yer o‘lchov birliklari (sotix va tanob) hamda xalqimizning «yetti xazina» tushunchasi.",
                        "book_page": "121–130-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Hovli yonida joylashgan ekin maydoni tomorqa deyiladi. Qadimda ajdodlarimiz yer maydonini «tanob» bilan o‘lchagan bo‘lsalar, bugungi kunda «sotix» birligi qo‘llaniladi (142-bet). Mehnatkash oila kichik tomorqadan ham yil bo‘yi yangi ko‘kat, sabzavot va meva oladi.",
                            "Xalqimizda oilaga qut-baraka keltiradigan «yetti xazina» haqida ibratli tushuncha bor: sigir (sut-qatiq), asalari (shifobaxsh asal), ipak qurti (ipak), objuvoz/moyjuvoz (yog‘), tegirmon (un), o‘rmon-bog‘ (meva va yog‘och) hamda tovuq (tuxum).",
                            "G‘allani yanchib un qiladigan qurilma tegirmon, o‘simlik urug‘idan moy oladigan qurilma moyjuvoz, don elanadigan katta elak esa g‘alvir deb ataladi.",
                        ],
                        "key_rules": [
                            "Tomorqa — hovli yonidagi unumdor yer bo‘lagi; Sotix (qadimda tanob) — yer o‘lchov birligi (142-bet).",
                            "Tegirmon — donni yanchib un qiladigan moslama; Moyjuvoz — urug‘dan moy oladigan qurilma.",
                            "Xirmonga bosmoq — pishib yetilgan hosilni bir joyga yig‘ib to‘plamoq.",
                        ],
                        "examples": [
                            {"title": "Yetti xazina ne’matlari", "text": "Sigir — sut-qaymoq, tovuq — tuxum, asalari — asal, mevali daraxt — shirin hosil manbai."},
                            {"title": "Lug‘at ishi (141–142-betlar)", "text": "Kunjara — urug‘ yoki mag‘izning yog‘i siqib olinganidan keyingi to‘yimli qoldig‘i."},
                        ],
                        "quiz": [
                            q(
                                "G‘alla va donni yanchib un qiladigan moslama nima deb ataladi (142-bet)?",
                                "Tegirmon",
                                ["Muzlatkich", "To‘g‘on", "Raketa"],
                                "142-betga ko‘ra, tegirmon — g‘allani, donni yanchib un qiladigan moslama.",
                            ),
                            q(
                                "Yer maydonini o‘lchashda hozir «sotix» ishlatilsa, qadimda qaysi atama qo‘llanilgan (142-bet)?",
                                "Tanob",
                                ["Asr", "Marra", "Sath"],
                                "142-betdagi lug‘atda qadimda yer «tanob» birligida o‘lchangani tushuntirilgan.",
                            ),
                            q(
                                "O‘simlik urug‘idan moy olinadigan an’anaviy qurilma nima deyiladi?",
                                "Moyjuvoz",
                                ["Sovitkich", "Paluba", "Piramida"],
                                "141-betga ko‘ra, moyjuvoz — o‘simlik urug‘idan moy olinadigan qurilma.",
                            ),
                        ],
                    },
                    {
                        "title": "Qizil sayyora — Mars va kosmosga parvoz",
                        "summary": "Kosmos, raketa va Mars sayyorasi haqidagi ilmiy-ommabop matn tahlili.",
                        "book_page": "131–142-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Yer atrofidagi bepoyon fazo kosmos (koinot) deb ataladi. Kosmosga parvoz qilish uchun reaktiv kuch ta’sirida juda katta tezlikda harakatlanadigan uchuvchi apparat — raketalardan foydalaniladi.",
                            "Quyosh sistemasidagi to‘rtinchi sayyora — Mars o‘zining sirtidagi temir oksidi (zangsimon tuproq) tufayli qizg‘ish ko‘ringani uchun «Qizil sayyora» deb nom olgan. Olimlar Marsga maxsus robot-marsoxodlar yuborib, uning tog‘ jinslari va muzliklarini o‘rganmoqdalar.",
                            "Ilmiy-ommabop matnni o‘qiganda faktlarni (aniq ilmiy ma’lumotlarni) badiiy to‘qima va cho‘pchaklardan farqlay bilish o‘quvchining tanqidiy fikrlashini rivojlantiradi.",
                        ],
                        "key_rules": [
                            "Kosmos — Yer atrofidagi koinot fazosi; Raketa — reaktiv kuch ta’sirida uchuvchi apparat (141-bet).",
                            "Mars sayyorasi sirti qizg‘ish tusda bo‘lgani uchun «Qizil sayyora» deb ataladi.",
                            "Ilmiy matn aniq dalil va o‘lchovlarga, ertak esa badiiy xayolotga asoslanadi.",
                        ],
                        "examples": [
                            {"title": "Sayyora nomi imlosi", "text": "Quyosh, Yer, Oy, Mars, Yupiter, Saturn — astronomik atoqli nomlar bosh harf bilan yoziladi."},
                            {"title": "So‘z izohi (142-bet)", "text": "Cho‘pchak — topishmoq, ertaknamo jumboq."},
                        ],
                        "quiz": [
                            q(
                                "Qaysi sayyora yuzasining rangi tufayli «Qizil sayyora» deb ataladi (131-bet)?",
                                "Mars",
                                ["Yer", "Neptun", "Oy"],
                                "131-betdagi «Qizil sayyora» mavzusi Mars sayyorasiga bag‘ishlangan.",
                            ),
                            q(
                                "Reaktiv kuch ta’sirida kosmosga ko‘tariladigan uchuvchi apparat nima deb ataladi (141-bet)?",
                                "Raketa",
                                ["Parovoz", "Vagon", "Metro"],
                                "141-betga ko‘ra, raketa — reaktiv kuch ta’sirida harakatlanadigan uchuvchi apparat.",
                            ),
                            q(
                                "Yer atrofidagi cheksiz fazo darslik lug‘atida qaysi so‘z bilan ifodalangan?",
                                "Kosmos",
                                ["Qarorgoh", "Peshtoq", "Sahro"],
                                "141-betdagi birinchi lug‘at so‘zi: Kosmos — Yer atrofidagi fazo.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bo‘lim bo‘yicha Oraliq nazorat testi: Mehnat, tejamkorlik va koinot",
                "midterm_description": "Tejamkorlik, tomorqa, xalq xo‘jaligi so‘zlari va koinot mavzulari yuzasidan 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Birovning narsasini so‘roqsiz, bildirmay olish qanday yomon illat hisoblanadi (142-bet)?",
                        "O‘g‘rilik",
                        ["Tejamkorlik", "Tirishqoqlik", "Me’morlik"],
                        "142-betga ko‘ra, birovning narsasini so‘roqsiz olish — o‘g‘rilik bo‘lib, eng yomon illatlardandir.",
                    ),
                    q(
                        "Don elanadigan, siyrak to‘rli katta elak nima deb ataladi (142-bet)?",
                        "G‘alvir",
                        ["Qopqon", "Zina", "Machta"],
                        "142-betdagi lug‘atga ko‘ra, g‘alvir — don elanadigan, siyrak to‘rli katta elak.",
                    ),
                    q(
                        "Musobaqada bosib o‘tiladigan yo‘lning oxirgi nuqtasi qanday nomlanadi (141-bet)?",
                        "Marra",
                        ["Peshtoq", "To‘g‘on", "Sath"],
                        "141-betga ko‘ra, marra — musobaqada bosib o‘tiladigan yo‘lning oxirgi nuqtasi.",
                    ),
                    q(
                        "«So‘l tomon» iborasidagi «so‘l» so‘zi qaysi tomonni bildiradi (141-bet)?",
                        "Chap tomonni",
                        ["O‘ng tomonni", "Yuqori tomonni", "Orqa tomonni"],
                        "141-betga ko‘ra, so‘l — chap ma’nosini bildiruvchi ma’nodosh so‘zdir.",
                    ),
                ],
            },
        ],
        "final_title": "3-sinf «Ona tili» fanidan Yakuniy nazorat testi",
        "final_description": "3-sinf «Ona tili va o‘qish savodxonligi» darsligining barcha mavzulari, imlo qoidalari va lug‘ati bo‘yicha yakuniy imtihon.",
        "final_questions": [
            q(
                "Qaysi qatordagi barcha so‘zlar imlo qoidalariga ko‘ra BEKAMU KO‘ST TO‘G‘RI yozilgan?",
                "Mustaqillik maydoni, daraxt, xursand, mehribon, qo‘riqxona",
                ["mustaqillik maydoni, darax, hursand, mexribon, qoriqxona", "Mustaqillik Maydoni, daraht, xursan, mehribon, qo‘riqhona", "Mustaqillik maydoni, daraxt, hursand, mexribon, qo‘riqxona"],
                "Atoqli nom, qator undosh (daraxt, xursand) hamda x/h (xursand, mehribon, qo‘riqxona) imlosi birinchi variantda to‘liq to‘g‘ri.",
            ),
            q(
                "Quyidagi juftliklardan qaysi biri ZID MA’NOLI (qarama-qarshi) so‘zlar juftligi hisoblanadi?",
                "Tirishqoq — dangasa",
                ["Yiroq — olis", "Mamnun — xursand", "Yayov — piyoda"],
                "Yiroq-olis, mamnun-xursand, yayov-piyoda — ma’nodoshlar; tirishqoq-dangasa esa zid ma’noli so‘zlardir.",
            ),
            q(
                "Asosi ko‘pburchak, yon yoqlari umumiy uchga ega uchburchaklardan iborat inshoot (ehrom) nima deyiladi (141-bet)?",
                "Piramida",
                ["Paluba", "To‘g‘on", "Metro"],
                "141-betga ko‘ra, piramida (ehrom) — asosi ko‘pburchak, yon yoqlari uchburchaklardan iborat shakl.",
            ),
            q(
                "Yo‘lda birga ketayotgan hamroh inson lug‘atda qanday nomlanadi (142-bet)?",
                "Yo‘ldosh",
                ["Ofitsiant", "Me’mor", "Chimxo‘r"],
                "142-betdagi lug‘atga ko‘ra, yo‘ldosh — yo‘lda birga boruvchi, hamroh.",
            ),
            q(
                "«Serharakat; ziyrak, hushyor» ma’nosini anglatadigan so‘zni belgilang (142-bet).",
                "Tiyrak",
                ["Rangpar", "So‘qqabosh", "Xasis"],
                "142-betga ko‘ra, tiyrak — serharakat, ziyrak, hushyor.",
            ),
            q(
                "«Bolalar, bog‘dagi qush uyalariga aslo ozor bermang!» — ushbu gap qaysi gap turiga kiradi?",
                "His-hayajon bilan aytilgan buyruq-xitob gap",
                ["So‘roq gap", "Oddiy darak gap", "So‘zlar ro‘yxati"],
                "Murojaat va qat’iy da’vatni ifodalab, undov belgisi bilan tugagani uchun buyruq-xitob gapdir.",
            ),
            q(
                "Sath so‘zi darslik lug‘atida (141-bet) qanday izohlangan?",
                "Biror narsa-buyumning yoki joyning ustki, yuza tomoni",
                ["Kemaning yelkan ustuni", "Yer ostida yuradigan poyezd", "Don elanadigan elak"],
                "141-betga ko‘ra, sath — buyum yoki joyning ustki, yuza tomoni.",
            ),
        ],
    },
    # =========================================================================
    # 3. TABIIY FANLAR (3-sinf)
    # =========================================================================
    {
        "grade_number": 3,
        "name": "Tabiiy fanlar",
        "slug": "3-sinf-tabiiy-fanlar",
        "icon": "leaf",
        "color": "#059669",
        "description": "3-sinf «Tabiiy fanlar» darsligi (1–12-boblar) asosida sezgi organlari, tirik organizmlar, Yer tuzilishi, foydali qazilmalar, Quyosh sistemasi, energiya va ishqalanish kuchi.",
        "pdf_source": "3-sinf/Tabiiy fan_3 UZB.pdf",
        "chapters": [
            {
                "title": "1-bo‘lim. Tabiatni o‘rganish, tirik organizmlar va inson salomatligi",
                "description": "Sezgi organlari va retseptorlar, ochiq va yopiq urug‘li o‘simliklar, hasharotlar, organlar sistemasi va immunitet.",
                "page_range": "5–30-betlar",
                "lessons": [
                    {
                        "title": "Sezgi organlari va retseptorlar. Men tadqiqotchiman!",
                        "summary": "Besh sezgi organi, retseptorlar vazifasi va inson barmoq izlarining betakrorligi.",
                        "book_page": "6–12-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Inson tashqi olam haqidagi ma’lumotlarni 5 ta sezgi organi orqali qabul qiladi: ko‘z (ko‘rish), quloq (eshitish), burun (hid bilish), til (ta’m bilish) va teri (harorat, og‘riq va shaklni paypaslab sezish).",
                            "Sezgi organlarida sezishni ta’minlaydigan maxsus sezgir uchlari — retseptorlar joylashgan. Retseptor ma’lumotni qabul qilib, nervlar orqali bosh miyaga uzatadi (6–7-betlar). Masalan, qalam uchlarini bir ko‘z yumilgan holda birlashtirishdan ko‘ra ikkala ko‘z ochiq holda birlashtirish ancha oson va aniq chiqadi.",
                            "9-betdagi amaliy mashg‘ulotda o‘rganilganidek, har bir insonning barmoq uchidagi naqsh — barmoq izlari butunlay betakror bo‘lib, Yer yuzida barmoq izi bir xil bo‘lgan ikki kishi topilmaydi.",
                        ],
                        "key_rules": [
                            "5 ta sezgi organi: ko‘z, quloq, burun, til va teri.",
                            "Retseptor — sezgi organlarida tashqi ma’lumotni qabul qilib, bosh miyaga yetkazuvchi qism (6-bet).",
                            "Har bir insonning barmoq izlari o‘ziga xos va takrorlanmasdir.",
                        ],
                        "examples": [
                            {"title": "Ikki qalam tajribasi (6-bet)", "text": "Ikkala ko‘z bilan qaralganda buyumgacha bo‘lgan masofa aniqroq baholanadi."},
                            {"title": "Mevalarni o‘rganish (10-bet)", "text": "Olmaning rangini ko‘z bilan, hidini burun bilan, silliqligini teri bilan, shirinligini til bilan bilamiz."},
                        ],
                        "quiz": [
                            q(
                                "Sezgi organlarida joylashgan va tashqi ma’lumotni qabul qiluvchi sezgir qism nima deb ataladi (6-bet)?",
                                "Retseptor",
                                ["Mantiya", "Stetoskop", "Karyer"],
                                "6-betga ko‘ra, sezgi organlarida sezishni ta’minlovchi ma’lumot qabul qiluvchi qism retseptor deyiladi.",
                            ),
                            q(
                                "Buyumning issiq-sovuqligini va silliq yoki g‘adir-budirligini qaysi sezgi organi orqali aniqlaymiz?",
                                "Teri orqali",
                                ["Quloq orqali", "Burun orqali", "Tish emali orqali"],
                                "Teri retseptorlari harorat, bosim va buyum sirtini paypaslab sezishni ta’minlaydi.",
                            ),
                            q(
                                "Inson barmoq izlari haqida qaysi fikr TO‘G‘RI (9-bet)?",
                                "Har bir insonning barmoq izlari betakror bo‘lib, boshqa hech kimnikiga o‘xshamaydi",
                                ["Barcha bolalarning barmoq izi bir xil bo‘ladi", "Barmoq izi har kuni o‘zgarib turadi", "Faqat kattalarda barmoq izi bo‘ladi"],
                                "9-betdagi amaliy tadqiqot har bir inson barmoq izi betakror ekanini ko‘rsatadi.",
                            ),
                        ],
                    },
                    {
                        "title": "O‘simliklar va hayvonlar xilmaxilligi: urug‘li o‘simliklar va hasharotlar",
                        "summary": "Ochiq urug‘li va yopiq urug‘li o‘simliklar hamda hasharotlar tuzilishi va kapalak hayot sikli.",
                        "book_page": "13–20-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Urug‘li o‘simliklar ikki guruhga bo‘linadi (15–16-betlar): ochiq urug‘li o‘simliklar (archa, qarag‘ay, qoraqarag‘ay — ularda gul va sersuv meva bo‘lmaydi, urug‘lari qubbalar tangachalari orasida ochiq yetiladi) hamda yopiq urug‘li yoki gulli o‘simliklar (olma, o‘rik, rayhon, limon — gullaydi va urug‘i meva ichida himoyalangan holda pishadi).",
                            "Hasharotlar Yer yuzidagi eng ko‘p sonli umurtqasiz hayvonlar guruhidir. Har qanday voyaga yetgan hasharotning tanasi 3 qismdan (bosh, ko‘krak, qorin) iborat bo‘lib, 6 ta oyog‘i (3 juft) va boshida mo‘ylovlari bo‘ladi.",
                            "Kapalak rivojlanish davomida to‘liq o‘zgarishli hayot siklini bosib o‘tadi (19-bet): tuxum -> lichinka (qurt) -> g‘umbak -> voyaga yetgan kapalak.",
                        ],
                        "key_rules": [
                            "Ochiq urug‘li o‘simliklar: archa, qarag‘ay (urug‘i qubbada yetiladi).",
                            "Yopiq urug‘li (gulli) o‘simliklar: olma, pomidor, limon, rayhon (urug‘i meva ichida yopiq bo‘ladi).",
                            "Hasharotlar tanasi bosh, ko‘krak, qorindan tuzilgan va 6 ta oyog‘i bor; kapalak sikli: tuxum -> qurt -> g‘umbak -> kapalak.",
                        ],
                        "examples": [
                            {"title": "Dorivor o‘simliklar (17-bet)", "text": "Limon va rayhon yopiq urug‘li o‘simlik bo‘lib, vitamin va efir moylariga boy."},
                            {"title": "Oziq zanjirida hasharot (19-bet)", "text": "Suvo‘t -> chivin lichinkasi -> voyaga yetgan chivin -> baqa -> laylak."},
                        ],
                        "quiz": [
                            q(
                                "Urug‘i meva ichida emas, balki qubbalarda yetiladigan OCHIQ URUG‘LI o‘simlikni toping (15–16-betlar).",
                                "Archa va qarag‘ay",
                                ["Olma va nok", "Limon va rayhon", "Tarvuz va qovun"],
                                "15–16-betlarga ko‘ra, archa va qarag‘ay ochiq urug‘li o‘simliklardir.",
                            ),
                            q(
                                "Kapalakning rivojlanish (hayot sikli) bosqichlari to‘g‘ri tartibda berilgan qatorni belgilang (19-bet).",
                                "Tuxum -> qurt (lichinka) -> g‘umbak -> kapalak",
                                ["Kapalak -> baliq -> g‘umbak -> tuxum", "Urug‘ -> maysa -> g‘umbak -> kapalak", "Tuxum -> jo‘ja -> g‘umbak -> kapalak"],
                                "19-betda kapalakning tuxum -> qurt -> g‘umbak -> voyaga yetgan kapalak hayot sikli ko‘rsatilgan.",
                            ),
                            q(
                                "Voyaga yetgan hasharotlarda nechta oyoq bo‘ladi?",
                                "6 ta (3 juft)",
                                ["8 ta (4 juft)", "4 ta (2 juft)", "2 ta"],
                                "Hasharotlarning ko‘krak qismida 3 juft, ya’ni 6 ta oyog‘i bo‘ladi (8 oyoqlilar o‘rgimchaksimonlardir).",
                            ),
                        ],
                    },
                    {
                        "title": "Organ va organlar sistemasi, immunitet va oziq piramidasi",
                        "summary": "Tayanch-harakat, nafas olish, qon aylanish va ovqat hazm qilish sistemalari, immunitet va sog‘lom oziqlanish.",
                        "book_page": "21–30-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Odam organizmida o‘xshash vazifani birgalikda bajaruvchi organlar guruhi organlar sistemasini hosil qiladi (22–23-betlar): tayanch-harakat sistemasi (skelet va muskullar), nafas olish sistemasi (burun bo‘shlig‘i, hiqildoq, traxeya, bronxlar, o‘pkalar), qon aylanish sistemasi (yurak va qon tomirlari), ovqat hazm qilish hamda nerv sistemasi.",
                            "Nafas olganda o‘pkalar havodan kislorod yutib, karbonat angidrid gazini tashqariga chiqaradi. Organizmning bakteriya, virus va zaharli moddalardan himoyalanish xususiyati immunitet deyiladi (26-bet). Emlash (vaksina) va chiniqish immunitetni kuchaytiradi.",
                            "29-betdagi oziqlanish piramidasining eng pastki keng asosida kunlik ko‘proq iste’mol qilinadigan don, sabzavot va mevalar, eng yuqori uchida esa kam iste’mol qilinishi kerak bo‘lgan shirinlik va yog‘lar joylashgan.",
                        ],
                        "key_rules": [
                            "Tayanch-harakat sistemasi skelet va muskullardan iborat.",
                            "Nafas olish yo‘li: burun bo‘shlig‘i -> hiqildoq -> traxeya -> bronxlar -> o‘pkalar (23-bet).",
                            "Immunitet — organizmning bakteriya, virus va yot moddalardan himoyalanish qobiliyati (26-bet).",
                        ],
                        "examples": [
                            {"title": "Qo‘l modeli tajribasi (24-bet)", "text": "Karton, naychalar va iplardan yasalgan panja modeli pay va muskullar barmoqlarni qanday bukishini ko‘rsatadi."},
                            {"title": "Oziq piramidasi (29-bet)", "text": "Shirinlik va qovurilgan yog‘li yeguliklarni kamroq, sabzavot-meva va boshoqli mahsulotlarni ko‘proq iste’mol qilamiz."},
                        ],
                        "quiz": [
                            q(
                                "Skelet va muskullar birgalikda odamning qaysi organlar sistemasini tashkil etadi (22-bet)?",
                                "Tayanch-harakat sistemasini",
                                ["Nafas olish sistemasini", "Ovqat hazm qilish sistemasini", "Sezgi sistemasini"],
                                "22-betga ko‘ra, tayanch-harakat sistemasi skelet va muskullardan tashkil topgan.",
                            ),
                            q(
                                "Odam nafas olganda qaysi gazni yutib, qaysi gazni tashqariga chiqaradi (23-bet)?",
                                "Kislorod yutib, karbonat angidrid chiqaradi",
                                ["Karbonat angidrid yutib, kislorod chiqaradi", "Faqat suv bug‘ini yutadi", "Ozon yutib, oltin chiqaradi"],
                                "23-betga ko‘ra, odam nafas olganda kislorod yutib, karbonat angidrid chiqaradi.",
                            ),
                            q(
                                "29-betdagi «Oziqlanish piramidasi»ning eng yuqori uchida qanday mahsulotlar joylashgan?",
                                "Eng kam iste’mol qilinishi lozim bo‘lgan shirinlik va yog‘lar",
                                ["Eng ko‘p ichiladigan toza suv", "Sabzavot va ko‘katlar", "Mevalar va bug‘doy non"],
                                "29-betga ko‘ra, piramida asosida ko‘p iste’mol qilinadigan mahsulotlar, yuqori qismida esa kam iste’mol qilinadigan shirinliklar turadi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "1-bo‘lim bo‘yicha Oraliq nazorat testi: Sezgilar va tirik organizmlar",
                "midterm_description": "Sezgi organlari, o‘simlik va hasharotlar hamda inson organlar sistemasi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Nafas olish sistemasiga kiruvchi a’zolar to‘g‘ri ko‘rsatilgan qatorni toping (23-bet).",
                        "Burun bo‘shlig‘i, hiqildoq, traxeya, bronxlar va o‘pkalar",
                        ["Oshqozon, ichak va jigar", "Suyaklar, bo‘g‘imlar va tovon", "Ko‘z, quloq va tirnoq"],
                        "23-betda nafas olish sistemasi a’zolari aynan shu tartibda ko‘rsatilgan.",
                    ),
                    q(
                        "Organizmning bakteriya, viruslar va zaharli moddalardan himoyalanish xususiyati nima deyiladi (26-bet)?",
                        "Immunitet",
                        ["Fotosintez", "Relyef", "Orbita"],
                        "26-betga ko‘ra, bu himoya xususiyati immunitet hisoblanadi.",
                    ),
                    q(
                        "Urug‘i meva ichida yopiq holda yetiladigan o‘simliklar qatorini belgilang.",
                        "Limon, olma, o‘rik va pomidor",
                        ["Archa va qarag‘ay", "Qoraqarag‘ay va sarv", "Suvo‘t va mox"],
                        "Gulli va mevali o‘simliklar yopiq urug‘li o‘simliklar guruhiga kiradi.",
                    ),
                    q(
                        "Burun bo‘shlig‘idagi hid sezuvchi retseptorlar qabul qilgan ma’lumotni qayerga yuboradi (7-bet)?",
                        "Bosh miyaga",
                        ["Oshqozonga", "Tizzaga", "O‘pkaga"],
                        "7-betga ko‘ra, hid bilish retseptorlari ma’lumotni bosh miyaga yuboradi.",
                    ),
                ],
            },
            {
                "title": "2-bo‘lim. Hayotiy jarayonlar, yashash muhiti va Yerning tuzilishi",
                "description": "O‘simliklarda oziqlanish, changlanish va urug‘ tarqalishi; tabiiy va sun’iy yashash joylari; Yer po‘sti, mantiya, yadro va relyef.",
                "page_range": "31–58-betlar",
                "lessons": [
                    {
                        "title": "O‘simlik va hayvonlardagi hayotiy jarayonlar: changlanish va urug‘ unishi",
                        "summary": "Quyosh nuri yordamida oziq hosil bo‘lishi, changlanish, urug‘ tarqalishi va unish shartlari.",
                        "book_page": "32–40-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "O‘simlik ildizi tuproqdan suv va mineral moddalarni shimib oladi, barglari esa quyosh nuri va karbonat angidrid yordamida oziq modda hosil qilib, havoga toza kislorod ajratadi (32–33-betlar). O‘simlikning o‘zi ham sutka davomida nafas oladi.",
                            "Gulli o‘simlik meva va urug‘ tugishi uchun gul changlanishi zarur — bunga asalari, kapalak kabi hasharotlar hamda shamol yordam beradi. Pishgan meva va urug‘lar shamol (qoqio‘tning uchma urug‘i), suv va hayvonlar orqali yangi joylarga tarqaladi (34–35-betlar).",
                            "37-betga ko‘ra, urug‘ unib chiqishi uchun 3 ta asosiy omil shart: 1) suv (namlik), 2) havo (kislorod) va 3) qulay iliq harorat. Suvsiz quruq idishda, havosiz suv ostida yoki muzlatkichdagi sovuqda no‘xat urug‘i unib chiqmaydi!",
                        ],
                        "key_rules": [
                            "O‘simlik quyosh nuri yordamida oziq hosil qiladi va tirik jonzotlar nafas oladigan kislorodni ajratadi.",
                            "Qoqio‘tning patsimon yengil uchma mevasi shamol yordamida uzoqqa tarqaladi.",
                            "Urug‘ unib chiqishi uchun zarur 3 shart: suv, havo va iliq harorat (37-bet).",
                        ],
                        "examples": [
                            {"title": "No‘xat tajribasi (40-bet)", "text": "Quruq paxtada (suvsiz), og‘zigacha moyli suv quyilgan idishda (havosiz) va muzlatkichda (sovuqda) urug‘ unmaydi."},
                            {"title": "Tuxum tuzilishi (39-bet)", "text": "Qush tuxumi qattiq po‘choq bilan himoyalangan, ichidagi sariqlik rivojlanayotgan jo‘ja uchun oziq bo‘ladi."},
                        ],
                        "quiz": [
                            q(
                                "Urug‘ning unib chiqishi uchun qaysi uchta omil birgalikda zarur (37-bet)?",
                                "Suv (namlik), havo va iliq harorat",
                                ["Qorong‘ilik, muz va tuz", "Shamol, magnit va qum", "Faqat yorug‘ chiroq va quruq shisha"],
                                "37-betga ko‘ra, urug‘ unishi uchun suv, havo va qulay iliq harorat zarur.",
                            ),
                            q(
                                "Qoqio‘tning momiq parashyutsimon uchma mevasi tabiatda asosan nima yordamida tarqaladi (35-bet)?",
                                "Shamol yordamida",
                                ["Baliqlar yordamida", "Magnit yordamida", "Yer osti suvlari yordamida"],
                                "35-betda qoqio‘tning uchma mevasi shamol yordamida tarqalishi misol qilib berilgan.",
                            ),
                            q(
                                "Gulli o‘simliklarda meva va urug‘ hosil bo‘lishidan oldin gulda qanday jarayon kechishi shart (34-bet)?",
                                "Changlanish",
                                ["Muzlash", "Xazonrezgilik", "Bug‘lanish"],
                                "34-betga ko‘ra, gulli o‘simliklar ko‘payishi va meva tugishi uchun changlanishi zarur.",
                            ),
                        ],
                    },
                    {
                        "title": "Yashash joyining turlari, ekologik omillar va okeanlar",
                        "summary": "Tabiiy va sun’iy yashash muhitlari, sho‘rxoklar hosil bo‘lishi hamda okeanlar hayoti.",
                        "book_page": "41–48-betlar",
                        "estimated_minutes": 14,
                        "paragraphs": [
                            "Tirik organizmlar yashaydigan muhit ikki xil bo‘ladi (42-bet): tabiiy yashash joylari (o‘rmon, cho‘l, tog‘, daryo, okean) va inson barpo etgan sun’iy yashash joylari (akvarium, bog‘, gulzor, hayvonot bog‘i, suv ombori). Balandligi 500 metrdan yuqori bo‘lgan balandliklar tog‘lar deyiladi.",
                            "Yashash joyiga yorug‘lik, harorat, namlik va tuproq tarkibi ta’sir etadi. Yog‘in kam, havo issiq va yerosti suvlari yuzaga yaqin cho‘llarda suv bug‘lanib, yer betida oq tuz qatlami — sho‘rxoklar vujudga keladi (45-bet).",
                            "Okeanlarda suv to‘lqinlanib, oqimlar hosil qiladi va u yerda suvo‘tlar, marjon riflari, baliqlar, toshbaqalar va ulkan kitlar yashaydi. Okeanlarga neft va plastik chiqindilar tushishi dengiz jonzotlari hayotiga katta xavf tug‘diradi.",
                        ],
                        "key_rules": [
                            "Tabiiy yashash joyi — inson ishtirokisiz shakllangan muhit; Sun’iy yashash joyi — inson yaratgan muhit (akvarium, bog‘, ekinzor).",
                            "Tog‘lar — dengiz sathidan 500 metrdan baland bo‘lgan tabiiy balandliklar (43-bet).",
                            "Sho‘rxok — issiq va qurg‘oqchil joylarda yer yuzasida tuz to‘planishidan hosil bo‘lgan sho‘r yer.",
                        ],
                        "examples": [
                            {"title": "Muhitni ajratish (42-bet)", "text": "To‘qay va okean — tabiiy yashash joyi; akvarium va issiqxona — sun’iy yashash joyi."},
                            {"title": "To‘lqin tajribasi (47-bet)", "text": "Suvli idish yuzasiga puflaganda yoki toshcha tashlaganda to‘lqin tarqalishini kuzatamiz."},
                        ],
                        "quiz": [
                            q(
                                "Quyidagilardan qaysi biri inson tomonidan yaratilgan SUN’IY yashash joyi hisoblanadi (42-bet)?",
                                "Akvarium va mevazor bog‘",
                                ["Tinch okeani", "Qizilqum cho‘li", "Hisor tog‘lari"],
                                "42-betga ko‘ra, inson barpo etgan akvarium, bog‘ va suv omborlari sun’iy yashash muhitidir.",
                            ),
                            q(
                                "Qurg‘oqchil cho‘llarda yerosti suvi bug‘lanib, tuproq yuzasida tuz to‘planishidan qanday joylar vujudga keladi (45-bet)?",
                                "Sho‘rxoklar",
                                ["Muzliklar", "Archazorlar", "Sharsharalar"],
                                "45-betga ko‘ra, bunday tuzli maydonlar sho‘rxoklar deb ataladi.",
                            ),
                            q(
                                "Darslikning 43-betiga ko‘ra, tog‘lar necha metrdan baland bo‘lgan joylardir?",
                                "500 metrdan baland",
                                ["5 metrdan baland", "15 metrdan baland", "50 santimetrdan baland"],
                                "43-betda tog‘lar — 500 metrdan baland bo‘lgan joylar deb berilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Yerning ichki qismlari va Yer yuzasi relyefi",
                        "summary": "Yer po‘sti, mantiya va yadro hamda ichki-tashqi kuchlar ta’sirida relyef o‘zgarishi.",
                        "book_page": "49–58-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "50–51-betlarda sayyoramizning ichki tuzilishi kesilgan qaynatilgan tuxumga o‘xshatiladi: 1) Yer po‘sti — eng ustki yupqa va qattiq qobiq (tuxum po‘chog‘i kabi); 2) Mantiya — Yer po‘sti bilan yadro orasidagi eng qalin qaynoq qatlam (tuxum oqi kabi); 3) Yadro — Yerning qoq markazidagi juda issiq qism (tuxum sarig‘i kabi).",
                            "Yer yuzasidagi tog‘lar, tekisliklar, qirlar, vodiylar va botiqlar yig‘indisi relyef deb ataladi (52-bet).",
                            "Relyef doimo sekin yoki tez o‘zgarib turadi: ichki kuchlar (vulqon otilishi va zilzila) yangi tog‘ va yoriqlarni hosil qilsa, tashqi omillar (quyosh nuri, shamol, yog‘in va oqar suvlar) qoyalarni yemirib, cho‘lda qum barxanlari hamda g‘aroyib «tosh qo‘ziqorinlar»ni shakllantiradi (54–55-betlar).",
                        ],
                        "key_rules": [
                            "Yerning ichki qatlamlari (tashqaridan markazga): Yer po‘sti -> Mantiya (eng qalin qobiq) -> Yadro (markaz).",
                            "Relyef — Yer yuzasidagi barcha past-balandliklar (tog‘, qir, tekislik, jarliklar) majmuyi (52-bet).",
                            "Shamol cho‘lda qum barxanlari va «tosh qo‘ziqorinlar»ni hosil qiladi.",
                        ],
                        "examples": [
                            {"title": "Tuxum modeli (50-bet)", "text": "Po‘choq — Yer po‘sti, oqsil qatlami — mantiya, sariqlik — Yer yadrosi."},
                            {"title": "Maket yasash (56–57-betlar)", "text": "Plastilin yoki rangli qog‘ozdan baland tog‘lar (jigarrang) va tekisliklar (yashil) maketi yasaladi."},
                        ],
                        "quiz": [
                            q(
                                "Yerning tashqi yuzasidan markaziga qarab joylashgan uchta asosiy qatlami qaysi qatorda to‘g‘ri berilgan (51-bet)?",
                                "Yer po‘sti -> Mantiya -> Yadro",
                                ["Mantiya -> Suv -> Havo", "Yadro -> Bulut -> Qum", "Ozon -> Tuproq -> Cho‘l"],
                                "51-betga ko‘ra, Yer ustki qismda Yer po‘sti, o‘rtada mantiya va markazda yadrodan tuzilgan.",
                            ),
                            q(
                                "Yer po‘sti bilan yadro oralig‘ida joylashgan ENG QALIN qobiq nima deb ataladi (51-bet)?",
                                "Mantiya",
                                ["Tuproq", "Atmosfera", "Sho‘rxok"],
                                "51-betdagi ta’rifga ko‘ra, mantiya — Yer po‘sti va yadro oralig‘idagi eng qalin qobiq.",
                            ),
                            q(
                                "Yer yuzasidagi tog‘lar, qirlar, tekisliklar va botiqlar kabi barcha notekisliklar bir so‘z bilan nima deyiladi (52-bet)?",
                                "Relyef",
                                ["Orbita", "Immunitet", "Retseptor"],
                                "52-betga ko‘ra, Yer yuzasidagi notekisliklar relyef deb ataladi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "2-bo‘lim bo‘yicha Oraliq nazorat testi: Hayotiy jarayonlar va Yer tuzilishi",
                "midterm_description": "O‘simliklar ko‘payishi, yashash muhiti, Yer qatlamlari va relyef bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Cho‘l va qoyalarda shamol esishi natijasida qanday relyef shakllari paydo bo‘ladi (55-bet)?",
                        "Qum barxanlari va «tosh qo‘ziqorinlar»",
                        ["Muz tog‘lari va aysberglar", "Suv omborlari", "To‘qay o‘rmonlari"],
                        "55-betda shamol ta’sirida hosil bo‘lgan «tosh qo‘ziqorinlar» va qum barxanlari tasvirlangan.",
                    ),
                    q(
                        "Idishdagi no‘xat urug‘lari ustiga ko‘mguncha suv quyib qo‘yilsa, nima uchun urug‘ unib chiqmaydi (40-bet)?",
                        "Suv ostida urug‘ga yetarli havo (kislorod) yetib bormagani uchun",
                        ["Suv juda nam bo‘lgani uchun", "No‘xat yopiq urug‘li bo‘lgani uchun", "Idish shaffof bo‘lgani uchun"],
                        "Urug‘ nafas olishi uchun suv bilan birga havo ham zarur; butunlay suv ostida havo yetishmaydi.",
                    ),
                    q(
                        "Qush tuxumining ichidagi sariqlik qanday vazifani bajaradi (39-bet)?",
                        "Rivojlanayotgan jo‘ja uchun oziq bo‘lib xizmat qiladi",
                        ["Tuxumni sovitib turadi", "Jo‘jaga tovush chiqaradi", "Faqat rang berish uchun kerak"],
                        "39-betga ko‘ra, tuxumdagi sariqlik rivojlanayotgan jo‘ja uchun oziq manbaidir.",
                    ),
                    q(
                        "Yerning qoq markazida joylashgan eng issiq ichki qismi nima deb ataladi?",
                        "Yadro",
                        ["Yer po‘sti", "Relyef", "Karyer"],
                        "50–51-betlarga ko‘ra, sayyoramiz markazida yadro joylashgan.",
                    ),
                ],
            },
            {
                "title": "3-bo‘lim. Tabiiy boyliklar, ob-havo va Quyosh sistemasi",
                "description": "Qizil kitob, tog‘ jinslari va foydali qazilmalar (karyer, shaxta), tabiatda suv aylanishi hamda Yer, Oy va sayyoralar.",
                "page_range": "59–102-betlar",
                "lessons": [
                    {
                        "title": "Tabiat muhofazasi, Qizil kitob va foydali qazilmalar",
                        "summary": "Milliy bog‘ va Qizil kitob, magma, grafit, karyer va shaxta usulida qazilma olish.",
                        "book_page": "60–78-betlar",
                        "estimated_minutes": 16,
                        "paragraphs": [
                            "Yo‘qolib ketish xavfi ostidagi kamyob o‘simlik va hayvonlar (masalan, qor qoploni, jayron, xonqizi lolasi) maxsus davlat hujjati — «Qizil kitob»ga kiritilib muhofaza qilinadi (64–65-betlar). Tabiat yodgorliklari qo‘riqlanadigan va ma’lum qismiga sayyohlar kirishiga ruxsat beriladigan hudud milliy bog‘ deyiladi (63-bet).",
                            "Vulqon otilganda Yer qa’ridan chiqadigan qaynoq suyuq modda magma deb ataladi (68-bet); magma sovib qotishidan granit kabi mustahkam tog‘ jinslari hosil bo‘ladi. Oddiy qora qalam o‘zagi esa grafit mineralidan tayyorlanadi (69, 78-betlar).",
                            "Foydali qazilmalar yer yuzasiga yaqin bo‘lsa ochiq usulda — karyer qazib olinadi; chuqur yer ostida bo‘lsa yopiq usulda — shaxta yoki burg‘i quduqlari (neft va gaz uchun) orqali qazib olinadi (72–75-betlar). Ko‘mir va neft qadimgi o‘simlik va jonivor qoldiqlaridan million yillar davomida hosil bo‘lgan.",
                        ],
                        "key_rules": [
                            "Qizil kitob — kamayib va yo‘qolib borayotgan noyob o‘simlik hamda hayvonlar kiritiladigan muhofaza kitobi.",
                            "Magma — Yer ichki qismidan vulqon orqali otilib chiquvchi qaynoq suyuq modda (68-bet).",
                            "Karyer — foydali qazilmani ochiq usulda qazib olish joyi; Shaxta — yer ostidan yopiq usulda qazib olish inshooti (73-bet).",
                        ],
                        "examples": [
                            {"title": "O‘quv qurolidagi mineral (78-bet)", "text": "Oddiy qalamning yozadigan qora o‘zagi grafit foydali qazilmasidan yasaladi."},
                            {"title": "Suvni tejash (66-bet)", "text": "7 kishilik oilada har bir kishi tish yuvayotganda jo‘mrakni yopsa, kuniga o‘nlab litr toza suv tejaladi."},
                        ],
                        "quiz": [
                            q(
                                "Foydali qazilmalarni yer yuzasidan OCHIQ usulda qazib olish usuli nima deb ataladi (73-bet)?",
                                "Karyer usuli",
                                ["Orbita usuli", "Stetoskop usuli", "Fotosintez usuli"],
                                "73-betga ko‘ra, foydali qazilmani ochiq usulda qazib olish karyer usuli deb ataladi.",
                            ),
                            q(
                                "Biz rasm chizadigan va yozadigan oddiy qalam o‘zagi tarkibida qaysi mineral mavjud (69, 78-betlar)?",
                                "Grafit",
                                ["Osh tuzi", "Tabiiy gaz", "Muz"],
                                "78-betdagi topshiriqqa ko‘ra, oddiy qalam tarkibida grafit minerali mavjud.",
                            ),
                            q(
                                "Kamayib va yo‘qolib ketish xavfi ostidagi o‘simlik va hayvonlar qaysi maxsus kitobga kiritiladi (64-bet)?",
                                "Qizil kitobga",
                                ["Telefon daftarchasiga", "Oshxona retseptlar kitobiga", " Ertaklar to‘plamiga"],
                                "64–65-betlarga ko‘ra, noyob va yo‘qolib borayotgan turlar «Qizil kitob»ga kiritiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Ob-havo elementlari va tabiatda suvning aylanishi",
                        "summary": "Havo harorati, namligi, shamol va yog‘inlar, mahalliy belgilar hamda suvning aylanma harakati.",
                        "book_page": "79–92-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Ob-havo elementlariga havo harorati, havo namligi, bulutlilik, yog‘inlar va shamol kiradi (80–81-betlar). Havo tarkibida mavjud bo‘lgan suv bug‘lari miqdori havo namligi deyiladi (92-bet): havo qancha issiq bo‘lsa, o‘zida shuncha ko‘p suv bug‘ini tutib tura oladi.",
                            "Tabiatda suv to‘xtovsiz aylanib turadi (86-bet): Quyosh issiqligida okean, dengiz va daryo suvlari bug‘lanib yuqoriga ko‘tariladi -> yuqoridagi sovuq havoda bug‘ sovib mayda tomchilarga aylanadi va bulut hosil qiladi -> bulutlardan yomg‘ir, qor yoki do‘l bo‘lib yerga yog‘adi -> oqar suv va yerosti suvlari orqali yana dengiz-okeanlarga qaytadi.",
                            "Ob-havoni meteostansiyalarda asboblar yordamida, shuningdek xalqimizning ko‘p asrlik mahalliy belgilari orqali ham kuzatish mumkin: masalan, quyosh botishi oldidan kamalak chiqishi yoki tongda tuman tushishi kun ochiq va iliq bo‘lishidan darak beradi (85-bet).",
                        ],
                        "key_rules": [
                            "Havo namligi — havo tarkibidagi suv bug‘lari miqdori (81, 92-betlar).",
                            "Suvning tabiatda aylanishi: bug‘lanish -> bulut hosil bo‘lishi (kondensatsiya) -> yog‘in -> daryo va okeanlarga qaytish.",
                            "Meteorologik stansiyalar — ob-havo o‘zgarishlarini muntazam o‘lchab, ma’lumot yig‘adigan markazlar (88–89-betlar).",
                        ],
                        "examples": [
                            {"title": "Mahalliy belgi (85-bet)", "text": "Qaldirg‘ochlar yerga pastlab uchsa yomg‘ir yog‘ishi, balandlab uchsa havo ochiq bo‘lishi kutiladi."},
                            {"title": "92-bet savoli", "text": "Havo tarkibidagi suv bug‘lari miqdori — havo namligi deb ataladi."},
                        ],
                        "quiz": [
                            q(
                                "Havo tarkibida mavjud bo‘lgan suv bug‘lari miqdori nima deb ataladi (92-bet)?",
                                "Havo namligi",
                                ["Relyef balandligi", "Ishqalanish kuchi", "Yer po‘sti"],
                                "92-betdagi 1-test savoliga ko‘ra, havo tarkibidagi suv bug‘lari miqdori havo namligi deyiladi.",
                            ),
                            q(
                                "Tabiatda suvning aylanish jarayoni to‘g‘ri tartibda berilgan javobni toping (86-bet).",
                                "Suvning bug‘lanishi -> bulut hosil bo‘lishi -> yog‘in yog‘ishi -> suv havzalariga oqib qaytishi",
                                ["Toshning erishi -> magma chiqishi -> qor yog‘ishi", "Shamol esishi -> tuproq qurishi -> qum ko‘chishi", "Muzning sinishi -> soya tushishi -> aks-sado qaytishi"],
                                "86-betda suvning bug‘lanish, bulutga aylanish, yog‘in bo‘lib yog‘ish va havzalarga qaytish sikli tushuntirilgan.",
                            ),
                            q(
                                "85-betdagi mahalliy belgilarga ko‘ra, tongda tuman tushishi kun davomida ob-havo qanday bo‘lishini bildiradi?",
                                "Havo ochiq, issiq va quruq bo‘lishini",
                                ["Qattiq qor bo‘roni bo‘lishini", "Muzlik davri boshlanishini", "Zilzila bo‘lishini"],
                                "85-betda tongda tuman tushishi kun davomida havo issiq va quruq bo‘lishidan darak berishi ko‘rsatilgan.",
                            ),
                        ],
                    },
                    {
                        "title": "Yer va Oy orbitalari hamda Quyosh sistemasi sayyoralari",
                        "summary": "Orbita tushunchasi, Yer va Oy o‘lchamlarini taqqoslash hamda 8 ta sayyora xususiyatlari.",
                        "book_page": "93–102-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Osmon jismning boshqa jism atrofida harakatlanadigan yo‘li orbita deb ataladi (94–95-betlar). Yer Quyosh atrofini Yer orbitasi bo‘ylab taxminan 365 sutkada (1 yilda), Yerning yagona tabiiy yo‘ldoshi bo‘lgan Oy esa Yer atrofini Oy orbitasi bo‘ylab 27 sutkada bir marta aylanib chiqadi.",
                            "97-betga ko‘ra, Oy diametri Yerdan 4 marta kichik, massasi (og‘irligi) esa Yernikidan 81 marta kam! Oyda havo qobig‘i (atmosfera) yo‘qligi sababli uning kunduzgi tomoni juda qizib ketadi, tungi tomoni esa qattiq soviydi.",
                            "Quyosh sistemasida Quyosh atrofida 8 ta sayyora aylanadi: Merkuriy (Quyoshga eng yaqin, eng ko‘p energiya oladi), Venera, Yer, Mars, Yupiter (eng katta sayyora!), Saturn (atrofida ulkan halqasi bor, kattaligi bo‘yicha 2-o‘rinda), Uran va Neptun (98–101-betlar).",
                        ],
                        "key_rules": [
                            "Orbita — sayyora yoki yo‘ldoshning harakat yo‘li; Oy Yer atrofini 27 sutkada aylanib chiqadi (95-bet).",
                            "Oy Yerdan 4 marta kichik, og‘irligi esa Yernikidan 81 marta kam (97-bet).",
                            "Quyosh sistemasidagi 8 sayyora: Merkuriy, Venera, Yer, Mars, Yupiter (eng kattasi), Saturn (halqali), Uran, Neptun.",
                        ],
                        "examples": [
                            {"title": "Sayyoralar rekordi (99–101-betlar)", "text": "Eng yaqin — Merkuriy; eng katta — Yupiter (Mars va Saturn oralig‘ida); halqali gigant — Saturn."},
                            {"title": "Model yasash (100-bet)", "text": "Turli kattalikdagi sharlardan Quyosh va 8 sayyoraning tartibli maketi yasaladi."},
                        ],
                        "quiz": [
                            q(
                                "Oy Yer atrofini o‘z orbitasi bo‘ylab necha sutkada bir marta to‘liq aylanib chiqadi (95-bet)?",
                                "27 sutkada",
                                ["365 sutkada", "1 sutkada", "1000 sutkada"],
                                "95-betga ko‘ra, Oy Yer atrofini 27 sutkada bir marta aylanib chiqadi.",
                            ),
                            q(
                                "Quyosh sistemasidagi ENG KATTA sayyora va atrofida ulkan HALQASI bor sayyora qaysi qatorda to‘g‘ri juftlangan (99–101-betlar)?",
                                "Eng kattasi — Yupiter, ulkan halqalisi — Saturn",
                                ["Eng kattasi — Merkuriy, halqalisi — Oy", "Eng kattasi — Mars, halqalisi — Yer", "Eng kattasi — Venera, halqalisi — Quyosh"],
                                "99–101-betlarga ko‘ra, eng katta sayyora Yupiter, undan keyingi ikkinchi yirik va halqali sayyora Saturndir.",
                            ),
                            q(
                                "Darslikning 97-betiga ko‘ra, Oy o‘lchami Yerdan necha marta kichik?",
                                "4 marta kichik (og‘irligi esa 81 marta kam)",
                                ["100 marta katta", "Yer bilan mutlaqo bir xil", "1000 marta kichik"],
                                "97-betda: «Oy Yerdan to‘rt marta kichik, og‘irligi esa Yerning og‘irligidan 81 marta kam» deb yozilgan.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "3-bo‘lim bo‘yicha Oraliq nazorat testi: Boyliklar, ob-havo va koinot",
                "midterm_description": "Foydali qazilmalar, suv aylanishi va Quyosh sistemasi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Vulqon otilganda Yerning ichki qismidan yuzasiga tomon harakatlanuvchi qaynoq suyuq modda nima deyiladi (68-bet)?",
                        "Magma",
                        ["Grafit", "Sho‘rxok", "Ozon"],
                        "68-betga ko‘ra, bu qaynoq suyuq modda magma deb ataladi.",
                    ),
                    q(
                        "Quyoshga eng yaqin joylashgan va undan eng ko‘p issiqlik energiyasi oladigan sayyora qaysi (101-bet)?",
                        "Merkuriy",
                        ["Neptun", "Saturn", "Uran"],
                        "Quyoshga eng yaqin 1-sayyora Merkuriy bo‘lib, Quyoshdan eng ko‘p energiya oladi.",
                    ),
                    q(
                        "Davlat tomonidan tabiat yodgorliklari qo‘riqlanadigan, ammo ma’lum qismiga sayyohlar kirishiga ruxsat etiladigan hudud nima deyiladi (63-bet)?",
                        "Milliy bog‘",
                        ["Shaxta", "Karyer", "Meteopost"],
                        "63-betdagi ta’rifga ko‘ra, bunday muhofaza va sayyohlik hududi milliy bog‘ deyiladi.",
                    ),
                    q(
                        "Nima uchun meteorologik stansiyalar ko‘pincha shahar markazidan chetroq ochiq hududlarga joylashtiriladi (89-bet)?",
                        "Baland binolar va zavod issiqligi tabiiy shamol hamda haroratni buzib ko‘rsatmasligi uchun",
                        ["U yerda elektr yo‘qligi uchun", "Olimlar odamlardan yashirinishi uchun", "Faqat tog‘da yomg‘ir yog‘gani uchun"],
                        "Ochiq hududda shamol yo‘nalishi, harorat va yog‘in miqdori eng aniq tabiiy holatda o‘lchanadi.",
                    ),
                ],
            },
            {
                "title": "4-bo‘lim. Yorug‘lik, tovush, energiya, harakat va kuch",
                "description": "Shaffof va noshaffof jismlar, soya, aks-sado va stetoskop, energiya aylanishi, massa va ishqalanish kuchi.",
                "page_range": "103–134-betlar",
                "lessons": [
                    {
                        "title": "Soya hosil bo‘lishi, tovushni kuchaytirish va aks-sado",
                        "summary": "Shaffof va noshaffof jismlar, fonar masofasining soya o‘lchamiga ta’siri, aks-sado va stetoskop.",
                        "book_page": "104–111-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Yorug‘likni o‘zidan yaxshi o‘tkazadigan jismlar shaffof jismlar (toza shisha, tiniq suv, havo), yorug‘likni o‘tkazmaydigan jismlar esa noshaffof jismlar (kitob, yog‘och eshik, tosh, inson tanasi) deyiladi. Noshaffof jism yorug‘lik yo‘lini to‘sganda uning ortida soya hosil bo‘ladi (104–105-betlar). Yorug‘lik manbai (fonar) buyumga yaqinlashtirilsa soya kattalashadi, uzoqlashtirilsa kichrayadi.",
                            "Tovush to‘lqini tog‘ qoyasi, g‘or yoki bo‘sh katta zal devoriga urilib orqaga qaytib eshitilishi aks-sado deb ataladi (109-bet).",
                            "Past tovushlarni kuchaytirib eshitish uchun maxsus moslamalar qo‘llaniladi: shifokorlar bemorning yurak urishi va o‘pka nafasini tinglaydigan asbob stetoskop deyiladi (110–111-betlarda voronka, naycha va pufak yordamida stetoskop yasash o‘rgatilgan).",
                        ],
                        "key_rules": [
                            "Shaffof jism yorug‘likni o‘tkazadi; Noshaffof jism yorug‘likni to‘sib, soya hosil qiladi (105-bet).",
                            "Aks-sado — tovushning to‘siqqa (qoya, devor) urilib orqaga qaytib kelishi (109-bet).",
                            "Stetoskop — yurak va o‘pka tovushlarini kuchaytirib eshitishga yordam beruvchi tibbiy asbob (111-bet).",
                        ],
                        "examples": [
                            {"title": "Soya tajribasi (106–107-betlar)", "text": "Kitobga fonarni yaqin tutsak devordagi soya kattalashadi, uzoqroq tutsak soya kichrayadi."},
                            {"title": "Musiqa cholg‘ulari (109-bet)", "text": "Dutor, rubob va gitaraning ichi bo‘sh kosasi torlar tovushini kuchaytirib beradi."},
                        ],
                        "quiz": [
                            q(
                                "Tovushning qoya yoki baland devorga urilib, orqaga qaytib kelishi nima deb ataladi (109-bet)?",
                                "Aks-sado",
                                ["Soya", "Ishqalanish", "Orbita"],
                                "109-betga ko‘ra, aks-sado — jismlardan orqaga qaytib keladigan tovushdir.",
                            ),
                            q(
                                "Shifokorlar bemorning yurak va o‘pka tovushini kuchaytirib tinglashda qaysi asbobdan foydalanadi (111-bet)?",
                                "Stetoskopdan",
                                ["Termometrdan", "Tarozidan", "Kompasdan"],
                                "110–111-betlarga ko‘ra, stetoskop tovushni kuchaytiradi va kasalliklarni aniqlashda yordam beradi.",
                            ),
                            q(
                                "Quyidagi buyumlardan qaysi biri NOSHAFFOF jism bo‘lib, aniq qora soya hosil qiladi?",
                                "Qalin muqovali kitob va yog‘och taxta",
                                ["Toza deraza oynasi", "Tiniq havo", "Shaffof shisha stakan"],
                                "105-betga ko‘ra, kitob va yog‘och kabi noshaffof jismlar yorug‘lik o‘tishiga to‘sqinlik qilib soya hosil qiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Energiyaning bir turdan boshqa turga aylanishi va harakat",
                        "summary": "Elektr stansiyalari, energiya aylanishi tajribasi hamda harakatda masofa va vaqtni o‘lchash.",
                        "book_page": "112–124-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Tabiat va texnikada energiya yo‘qolib ketmaydi, balki bir turdan ikkinchi turga aylanadi (112–115-betlar): masalan, elektr lampochkasida elektr energiyasi yorug‘lik va issiqlik energiyasiga, dazmolda issiqlik energiyasiga, ventilyatorda harakat energiyasiga aylanadi.",
                            "Issiqlik elektr stansiyalarida (IES) tabiiy gaz va ko‘mirning yonish issiqligi elektr energiyasiga aylantirilsa, shamol va quyosh elektr stansiyalarida tabiiy shamol hamda quyosh nuri toza elektr energiyasiga aylantiriladi. 115-betdagi tajribada yoniq sham ustiga tutilgan qog‘oz spiral issiq havo ko‘tarilishi (issiqlik -> harakat energiyasi) hisobiga charxpalakdek aylanadi.",
                            "Jismning vaqt o‘tishi bilan boshqa jismlarga nisbatan vaziyatining o‘zgarishi harakat deyiladi (to‘g‘ri chiziqli, egri chiziqli, aylanma va tebranma harakat). Harakatni o‘rganishda bosib o‘tilgan masofa (m, cm) va vaqt (soniya, soat) o‘lchanadi (118–123-betlar).",
                        ],
                        "key_rules": [
                            "Energiya bir turdan boshqa turga aylanadi (masalan, dazmolda: elektr energiyasi -> issiqlik energiyasi).",
                            "Shamol va quyosh elektr stansiyalari havoni ifloslantirmaydigan ekologik toza elektr ishlab chiqaradi.",
                            "Harakat turlari: to‘g‘ri chiziqli, egri chiziqli, aylanma (charxpalak, soat mili) va tebranma (arg‘imchoq).",
                        ],
                        "examples": [
                            {"title": "Qog‘oz spiral tajribasi (114–115-betlar)", "text": "Shamdan chiqqan issiqlik energiyasi havo oqimini ko‘tarib, qog‘oz spiralni harakatga keltiradi."},
                            {"title": "Harakat o‘xshashligi (124-bet)", "text": "Arg‘imchoq va beshik tebranma harakat qiladi; g‘ildirak va parrak aylanma harakat qiladi."},
                        ],
                        "quiz": [
                            q(
                                "Kiyim dazmollaydigan elektr dazmol ishlaganda energiyaning qanday aylanishi yuz beradi?",
                                "Elektr energiyasi issiqlik energiyasiga aylanadi",
                                ["Tovush energiyasi magnitga aylanadi", "Qorong‘ilik yorug‘likka aylanadi", "Suv toshga aylanadi"],
                                "112–116-betlarga ko‘ra, dazmol elektr energiyasini issiqlik energiyasiga aylantirib beradi.",
                            ),
                            q(
                                "115-betdagi tajribada sham tepasida osilgan spiral qog‘oz tasmaning aylanishiga nima sabab bo‘ldi?",
                                "Shamdan chiqqan issiqlik energiyasining harakat energiyasiga aylanishi (issiq havoning ko‘tarilishi)",
                                ["Magnitning qog‘ozni tortishi", "Aks-sadoning urilishi", "Xona qorong‘i bo‘lishi"],
                                "115-betda: «Shamdan chiqqan issiqlik energiyasi spiral tasmani harakatga keltirdi» deb xulosa berilgan.",
                            ),
                            q(
                                "Bog‘dagi arg‘imchoqning oldinga-orqaga borib-kelishi harakatning qaysi turiga kiradi?",
                                "Tebranma harakatga",
                                ["Harakatsiz holatga", "Faqat to‘g‘ri chiziq bo‘ylab uzoqlashishga", "Bug‘lanishga"],
                                "122–124-betlarga ko‘ra, arg‘imchoq va soat mayatnigi tebranma harakat qiladi.",
                            ),
                        ],
                    },
                    {
                        "title": "Massa va uning birliklari, jismlarning o‘zaro ta’siri va ishqalanish kuchi",
                        "summary": "Tarozi va massa birliklari, elastik/plastik shakl o‘zgarishi hamda ishqalanish kuchining harakatga ta’siri.",
                        "book_page": "125–134-betlar",
                        "estimated_minutes": 15,
                        "paragraphs": [
                            "Jismning og‘ir-yengilligini ifodalovchi kattalik massa bo‘lib, u tarozi (pallali yoki elektron tarozi) yordamida gramm (g), kilogramm (kg) va tonna (t) birliklarida o‘lchanadi (126–128-betlar). Shaxmat o‘yinidagi o‘yinchi esa yog‘och «ot» va «fil» donalarini hech qiyinchiliksiz ko‘tarib joyini o‘zgartira oladi (129-betdagi topishmoq!).",
                            "Kuch ta’sirida ba’zi jismlar egilib yoki cho‘zilib, kuch to‘xtagach yana asl shakliga qaytadi (prujina, rezina koptok, shimgich), ba’zilari esa asl shakliga qaytmaydi (plastilin, loy, g‘ijimlangan qog‘oz — 130–131-betlar).",
                            "Bir jism ikkinchi jism sirti bo‘ylab sirpanganda harakatga qarshilik qiluvchi ishqalanish kuchi hosil bo‘ladi (132–134-betlar). G‘adir-budir sirtda (qumqog‘oz, gilam, qum) ishqalanish katta bo‘ladi; silliq sirtda (muz, plastmassa) esa ishqalanish kichik bo‘ladi. Muzda toyib yiqilmaslik uchun poyabzal tagcharmi va mashina shinalari naqshli g‘adir-budir qilib ishlanadi.",
                        ],
                        "key_rules": [
                            "Massa tarozi yordamida o‘lchanadi (1 kg = 1000 g, 1 t = 1000 kg).",
                            "Ishqalanish kuchi harakatga qarshilik qiladi: g‘adir-budir yuzada katta, silliq yuzada kichik bo‘ladi (133-bet).",
                            "Sirpanish ishqalanishini kamaytirish uchun g‘ildirak yoki g‘o‘lachalardan foydalaniladi.",
                        ],
                        "examples": [
                            {"title": "Gilam va g‘o‘lachalar tajribasi (133-bet)", "text": "Og‘ir taxtani gilam ustida sudrash qiyin, ostiga yumaloq g‘o‘lachalar qo‘yilsa ishqalanish kamayib oson siljiydi."},
                            {"title": "134-bet mantiqiy masalasi", "text": "Silliq stol ustida bir xil kuch bilan itarilsa, silliq plastmassa bo‘lagi g‘adir-budir qumqog‘ozdan ancha uzoqroqqa boradi."},
                        ],
                        "quiz": [
                            q(
                                "Jismlarning massasi qaysi asbob yordamida o‘lchanadi (127-bet)?",
                                "Tarozi yordamida",
                                ["Stetoskop yordamida", "Termometr yordamida", "Fonar yordamida"],
                                "127-betga ko‘ra, jismlarning massasi tarozi (jumladan elektron tarozi) yordamida o‘lchanadi.",
                            ),
                            q(
                                "Nima uchun qishki poyabzal tagcharmi hamda mashina va velosiped balonlari g‘adir-budir qilib ishlanadi (133-bet)?",
                                "Ishqalanish kuchini oshirib, silliq yo‘lda sirpanib ketmaslik uchun",
                                ["Faqat chiroyli ko‘rinishi uchun", "Tovushni kuchaytirish uchun", "Soya hosil qilish uchun"],
                                "133-betga ko‘ra, silliq sirtda yurish xavfli bo‘lgani uchun ishqalanishni oshirish maqsadida tagcharm va shinalar g‘adir-budir ishlanadi.",
                            ),
                            q(
                                "134-betdagi masalada silliq stol ustida bir xil kuch bilan itarilgan plastmassa va qumqog‘oz bo‘laklaridan qaysi biri uzoqroqqa boradi?",
                                "Plastmassa bo‘lagi, chunki uning sirti silliq va ishqalanish kuchi kam",
                                ["Qumqog‘oz bo‘lagi, chunki u juda g‘adir-budir", "Ikkalasi ham joyidan qimirlamaydi", "Qumqog‘oz uchib ketadi"],
                                "Silliq plastmassa bilan stol orasidagi ishqalanish kam bo‘lgani uchun u uzoqroqqa sirpanib boradi.",
                            ),
                        ],
                    },
                ],
                "midterm_title": "4-bo‘lim bo‘yicha Oraliq nazorat testi: Yorug‘lik, energiya va kuch",
                "midterm_description": "Soya, aks-sado, energiya aylanishi, massa va ishqalanish kuchi bo‘yicha 15 daqiqalik sinov.",
                "midterm_questions": [
                    q(
                        "Kuch bilan bosib qo‘yib yuborilgandan keyin yana DASTLABKI SHAKLIGA QAYTADIGAN jismni toping (131, 134-betlar).",
                        "Rezina koptok va po‘lat prujina",
                        ["Plastilin bo‘lagi", "Nam loy", "Yirtilgan qog‘oz"],
                        "Rezina koptok va prujina elastik bo‘lgani uchun kuch ta’siri to‘xtagach asl holatiga qaytadi.",
                    ),
                    q(
                        "Fonar kitobga yaqinlashtirilsa, devordagi kitob soyasining o‘lchami qanday o‘zgaradi (106–107-betlar)?",
                        "Soya kattalashadi",
                        ["Soya yo‘qolib ketadi", "Soya kichrayib nuqtaga aylanadi", "Soya kamalakka aylanadi"],
                        "Yorug‘lik manbai noshaffof jismga qancha yaqin kelsa, uning ortidagi soya shuncha kattalashadi.",
                    ),
                    q(
                        "Tirik baliqni qo‘lda ushlab turish qiyin bo‘lishiga sabab nima (131-bet)?",
                        "Baliq tanasi shilimshiq va silliq bo‘lgani uchun ishqalanish kuchi juda kamligidan sirpanib chiqib ketadi",
                        ["Baliq magnitdan tuzilgani uchun", "Baliq juda issiq bo‘lgani uchun", "Baliq shaffof bo‘lgani uchun"],
                        "Baliq sirti shilimshiq qoplam tufayli juda silliq bo‘lib, ishqalanish kamayadi va qo‘ldan oson sirg‘aladi.",
                    ),
                    q(
                        "Shamol elektr stansiyalarida qanday energiya aylanishi sodir bo‘ladi (113-bet)?",
                        "Shamolning harakat energiyasi elektr energiyasiga aylanadi",
                        ["Ko‘mir yondirilib tutun chiqariladi", "Tovush energiyasi suvga aylanadi", "Soya yorug‘likka aylanadi"],
                        "113-betga ko‘ra, shamol parraklarni aylantirib, harakat energiyasini toza elektr energiyasiga aylantiradi.",
                    ),
                ],
            },
        ],
        "final_title": "3-sinf «Tabiiy fanlar» fanidan Yakuniy nazorat testi",
        "final_description": "3-sinf «Tabiiy fanlar» darsligining barcha 12 bobi yuzasidan 30 daqiqalik yakuniy sinov.",
        "final_questions": [
            q(
                "Sezgi organlari bilan ularda joylashgan retseptorlar vazifasi haqida qaysi javob TO‘G‘RI?",
                "Retseptorlar yorug‘lik, tovush, hid, ta’m va harorat haqidagi ma’lumotni qabul qilib bosh miyaga uzatadi",
                ["Retseptorlar faqat suyaklarni harakatga keltiradi", "Retseptorlar qonni tozalaydi", "Retseptorlar ovqatni maydalaydi"],
                "6–7-betlarga ko‘ra, retseptorlar tashqi ta’sirni qabul qilib, bosh miyaga signal yuboradi.",
            ),
            q(
                "Archa bilan olma daraxtining urug‘ hosil qilishdagi asosiy farqi nimada?",
                "Archa — ochiq urug‘li (urug‘i qubbada), olma — yopiq urug‘li (urug‘i meva ichida)",
                ["Archa — yopiq urug‘li, olma — ochiq urug‘li", "Ikkalasida ham urug‘ bo‘lmaydi", "Archa suv ostida o‘sadi"],
                "15–16-betlarga ko‘ra, archa ochiq urug‘li, olma esa gulli yopiq urug‘li o‘simlikdir.",
            ),
            q(
                "Yerning ichki qatlamlaridan qaysi biri eng ustki yupqa va qattiq qobiq hisoblanadi?",
                "Yer po‘sti",
                ["Yadro", "Mantiya", "Orbita"],
                "51-betga ko‘ra, Yer po‘sti — Yerning eng ustki, yupqa va qattiq qobig‘idir.",
            ),
            q(
                "Foydali qazilmalarni yer ostidan chuqur yo‘laklar qazib YOPiQ usulda olish joyi nima deyiladi?",
                "Shaxta",
                ["Milliy bog‘", "Meteopost", "Akvarium"],
                "72–73-betlarga ko‘ra, ochiq usul — karyer, yer ostidan yopiq qazib olish joyi — shaxtadir.",
            ),
            q(
                "Yerning Quyosh atrofidagi va Oyning Yer atrofidagi harakat yo‘li nima deb ataladi?",
                "Orbita",
                ["Relyef", "Shkala", "Mantiya"],
                "94–95-betlarga ko‘ra, sayyora va yo‘ldoshning harakat yo‘li orbita deyiladi.",
            ),
            q(
                "Qaysi qatorda faqat EKOLOGIK TOZA (qayta tiklanuvchi) elektr stansiyalari ko‘rsatilgan?",
                "Quyosh va shamol elektr stansiyalari",
                ["Ko‘mir va mazut yoqadigan stansiyalar", "Benzin va dizel motorlari", "O‘tin yoqadigan pechlar"],
                "113-betga ko‘ra, shamol va quyosh elektr stansiyalari yoqilg‘i yoqmasdan toza elektr ishlab chiqaradi.",
            ),
            q(
                "Mushukning daraxt tanasiga sirpanmasdan oson tirmashib chiqishiga nima yordam beradi (133-bet)?",
                "O‘tkir tirnoqlari po‘stloqqa ilinib, ishqalanish va tiralish kuchini oshirgani",
                ["Daraxt tanasi muzdek silliq bo‘lgani", "Mushukning qanotlari borligi", "Magnit tortishi"],
                "133-betdagi 2-savolga ko‘ra, mushukning o‘tkir tirnoqlari va g‘adir-budir po‘stloq ishqalanishni oshirib tirmashishga imkon beradi.",
            ),
        ],
    },
]
